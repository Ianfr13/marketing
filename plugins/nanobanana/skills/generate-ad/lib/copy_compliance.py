"""Copy compliance — hardcoded BR blacklist + product-specific union (D6-21..D6-23).

Single source of truth for forbidden claims in BR DR copy. Both the
copy-writer subagent (via Read of copy-agent.spec.md §3.1) and
validate_copy_external.py (Wave 2) call claims_proibidos_efetivos(produto).
A drift between these two consumers would break the validator-as-honesty
barrier per P0.5 (copy-agent.spec.md §0.2).

Public API:
  - HARDCODED_BLACKLIST_BR: tuple[str, ...]            (D6-21)
  - claims_proibidos_efetivos(produto) -> frozenset    (D6-22)
  - contains_proibido(text, blacklist) -> (bool, str)  (D6-23)

Pure stdlib (re only) — no LLM, no network, no external deps. Idempotent.
"""
from __future__ import annotations

import re

# D6-21 — espelho literal de copy-agent.spec.md §3.1 (linhas 211-213).
# Tupla imutável; mutação é AttributeError em runtime.
HARDCODED_BLACKLIST_BR: tuple[str, ...] = (
    "cura",
    "previne",
    "trata",
    "100% garantido",
    "sem efeito colateral",
    "milagre",
    "milagroso",
    "mágico",
    "infalível",
    "comprovadamente cura",
    "elimina permanentemente",
    "para sempre",
)


def _compile(termo: str) -> re.Pattern[str]:
    r"""Word-boundary, case-insensitive compile.

    D6-23: 'curativo' must NOT match 'cura' — \b after 'a' fails when next
    char is also a word char ('t'), so the boundary anchor does its job.

    Caveat #4 (06-PATTERNS.md) inspection: '100% garantido' contains '%'
    (non-word char). re.escape produces '100%\\ garantido'. The leading \b
    anchors against the digit '1' (word char) and the trailing \b anchors
    against 'o' (word char) — both edges are alphanumeric so the naive
    \b...\b strategy actually works. Multi-word terms with internal spaces
    are likewise fine because re.escape escapes the space and \b only
    needs anchoring at the outer term edges. This was verified empirically
    against the test fixture before adopting this implementation.
    """
    escaped = re.escape(termo)
    return re.compile(rf"\b{escaped}\b", re.IGNORECASE)


# Compile-on-load: cache patterns for the 12 baseline terms so contains_proibido
# does not re-compile on every call. Mirrors lib/pii_filter.PII_PATTERNS idiom.
_BASELINE_PATTERNS: dict[str, re.Pattern[str]] = {
    t: _compile(t) for t in HARDCODED_BLACKLIST_BR
}


def claims_proibidos_efetivos(produto: dict) -> frozenset[str]:
    """D6-22: union HARDCODED_BLACKLIST_BR with produto.compliance.claims_proibidos.

    Returns lowercased frozenset for stable case-insensitive lookups.

    Defensive against malformed produto dicts:
      - missing 'compliance' key      -> only baseline
      - compliance.claims_proibidos None -> only baseline
      - non-string entries in extras  -> silently skipped
      - empty/whitespace-only entries -> silently skipped
    """
    extras_raw = (produto.get("compliance") or {}).get("claims_proibidos") or []
    extras = {
        t.lower() for t in extras_raw if isinstance(t, str) and t.strip()
    }
    baseline = {t.lower() for t in HARDCODED_BLACKLIST_BR}
    return frozenset(baseline | extras)


def contains_proibido(
    text: str, blacklist: frozenset[str]
) -> tuple[bool, str | None]:
    """Return (matched, term). Word-boundary, case-insensitive.

    D6-23 anti-false-positive: 'curativo' must not match 'cura'.

    First-match-wins: iterates the blacklist in arbitrary frozenset order
    (no determinism guaranteed — callers that need stable term reporting
    should pass a sorted iterable as the blacklist source-of-truth). The
    matched term is returned lowercased exactly as it appears in the
    blacklist set.

    Raises:
        TypeError: if `text` is not a str (defensive against dict/None
        leaking from upstream YAML loads).
    """
    if not isinstance(text, str):
        raise TypeError(
            f"contains_proibido expects str, got {type(text).__name__}"
        )
    for term in blacklist:
        # Use cached pattern when the term is one of the 12 baseline entries
        # (hot path); otherwise compile on demand for produto extras.
        pattern = _BASELINE_PATTERNS.get(term) or _compile(term)
        if pattern.search(text):
            return True, term
    return False, None
