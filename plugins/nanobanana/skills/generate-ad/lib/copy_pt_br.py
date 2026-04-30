"""PT-BR charset gate — manual whitelist loader + EN-word detector (C12).

Implements the C12 hard constraint of copy-agent.spec.md §3 (PT-BR-only output
with manual EN exceptions for substance/supplement nomenclature). Both the
copy-writer subagent and the external validator (validate_copy_external.py,
Plan 04 of Phase 6) call detect_en_words(headline + sub) — a match means the
candidate is flagged for revision.

D6-Caveat #4 (load-bearing): detect_en_words MUST NOT flag PT-accented words
(mágico, infalível, créatina) as EN. The accent test in
tests/copy/test_copy_pt_br.py is the regression guard.

Whitelist policy (D6 specifics block + this module's contract):
  Maintained MANUALLY. No auto-update. Auto-update would create a silent
  jargon backdoor — humans add legitimate EN supplement terms via PR review.

Public API:
  - load_exceptions() -> frozenset[str]   (memoised lru_cache)
  - detect_en_words(text: str) -> list[str]
  - EN_HINTS: tuple[str, ...]
  - EXCEPTIONS_PATH: pathlib.Path
"""
from __future__ import annotations

import functools
import re
from pathlib import Path

# References/schemas/pt-br-exceptions.txt — file is two parents up from
# this lib/ module (skills/generate-ad/lib/copy_pt_br.py →
# skills/generate-ad/references/schemas/pt-br-exceptions.txt).
EXCEPTIONS_PATH: Path = (
    Path(__file__).resolve().parent.parent
    / "references" / "schemas" / "pt-br-exceptions.txt"
)

# Common EN function words / DR-marketing markers — small constant tuple,
# no fuzzy matching. Membership in EN_HINTS is the PRIMARY positive signal
# for detect_en_words; the length+ASCII heuristic is a secondary filter.
#
# Keep this list small and high-precision. False positives in DR copy are
# expensive (rejecting legit PT). When in doubt, prefer adding the EN term
# to pt-br-exceptions.txt rather than expanding EN_HINTS.
EN_HINTS: tuple[str, ...] = (
    # function words
    "the", "and", "you", "your", "with", "this", "that", "have",
    "for", "from", "into", "they", "them", "their",
    "we", "us", "our",
    # DR-marketing markers
    "best", "amazing", "incredible", "results", "guarantee", "guaranteed",
    "boost", "burn", "fast", "easy", "now", "today", "lose", "gain",
    "free", "instant", "proven", "secret", "trick",
)


@functools.lru_cache(maxsize=1)
def load_exceptions() -> frozenset[str]:
    """Read pt-br-exceptions.txt manual whitelist. Memoised — single read per process.

    File format:
      - one term per line (lowercased on load to make membership case-insensitive)
      - lines starting with '#' (after strip) are treated as comments and ignored
      - blank lines (after strip) are ignored
      - multi-word entries (e.g. "amino acid") are stored as single keys
        and matched as token n-grams by ``detect_en_words`` (WR-03 fix).

    Returns frozenset[str] of lowercased entries.
    """
    text = EXCEPTIONS_PATH.read_text(encoding="utf-8")
    out: set[str] = set()
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        out.add(s.lower())
    return frozenset(out)


@functools.lru_cache(maxsize=1)
def _multiword_exceptions() -> frozenset[str]:
    """Subset of load_exceptions() that contain at least one whitespace.

    Cached separately so detect_en_words doesn't re-scan the full set on
    every call. Memoised; cleared together with load_exceptions when tests
    monkeypatch EXCEPTIONS_PATH.
    """
    return frozenset(e for e in load_exceptions() if " " in e)


@functools.lru_cache(maxsize=1)
def _max_ngram_size() -> int:
    """Largest N (in tokens) across multi-word whitelist entries — drives
    the lookahead window in detect_en_words. Today all entries are bigrams
    (N=2) so this is 2; if someone adds a trigram entry the function still
    works without code changes.
    """
    mw = _multiword_exceptions()
    if not mw:
        return 1
    return max(len(e.split()) for e in mw)


# Token boundary: any run of ASCII letters or Latin-1 supplement letters
# (À-ÿ covers PT accented chars: á é í ó ú ã õ ç â ê ô etc.).
_TOKEN_RE = re.compile(r"[A-Za-zÀ-ÿ]+")

# Accent test: matches if any char in the Latin-1 supplement letters block.
# A token containing any such char is presumed PT (not EN) and skipped.
_ACCENT_RE = re.compile(r"[À-ÿ]")


def _is_ascii_alpha(token: str) -> bool:
    """True iff `token` is alpha and contains no PT-accented chars.

    Used as a "could plausibly be EN" filter — PT-accented tokens are
    guaranteed PT (regression guard for mágico/infalível/créatina).
    """
    if not token:
        return False
    if not token.isalpha():
        return False
    return _ACCENT_RE.search(token) is None


def detect_en_words(text: str) -> list[str]:
    """Return suspect EN tokens in `text` that are not in the manual whitelist.

    Heuristic (in order, per WR-03 fix):
      1. Tokenize with [A-Za-zÀ-ÿ]+
      2. At each position, FIRST scan a multi-word lookahead window of
         size up to ``_max_ngram_size()`` against the multi-word
         whitelist. If a 2..N-gram matches, consume those tokens (skip).
      3. Single-token whitelist exemption (substance/supplement nomenclature).
      4. PT-accented char → accept (skip; assume PT).
      5. EN_HINTS → flag.

    Multi-word whitelist support is needed because tokens are individual
    alpha runs — a whitelist entry like "amino acid" never matches the
    unigram path. The bigram pass at step 2 fixes that.

    Returns suspects in input order. Duplicates are preserved (each
    occurrence flagged separately) — caller may dedup.

    Raises:
        TypeError: if `text` is not a str.
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be str, got {type(text).__name__}")
    whitelist = load_exceptions()
    multiword = _multiword_exceptions()
    max_n = _max_ngram_size()
    tokens = _TOKEN_RE.findall(text)
    n = len(tokens)
    suspects: list[str] = []
    i = 0
    while i < n:
        # WR-03: multi-word lookahead first. Try the largest possible
        # n-gram and shrink — first hit wins so entries like "best seller"
        # take precedence over the unigram "best" being flagged.
        consumed = False
        if multiword:
            upper = min(max_n, n - i)
            for size in range(upper, 1, -1):
                phrase = " ".join(tokens[i : i + size]).lower()
                if phrase in multiword:
                    i += size
                    consumed = True
                    break
        if consumed:
            continue

        tok = tokens[i]
        low = tok.lower()
        # Whitelist exemption (substance / supplement nomenclature)
        if low in whitelist:
            i += 1
            continue
        # Has PT accent → assume PT (mágico, infalível, créatina, etc.)
        if not _is_ascii_alpha(tok):
            i += 1
            continue
        # Explicit EN marker — flag.
        if low in EN_HINTS:
            suspects.append(low)
        i += 1
    return suspects
