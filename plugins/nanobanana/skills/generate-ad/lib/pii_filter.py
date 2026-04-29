"""LGPD PII detection for research quotes (D5-10/D5-11).

Compiled regex (one-shot at module load) for the four PII categories the spec
calls out in research-agent.spec.md §3.1:

  - CPF (Brazilian taxpayer ID)
  - Email
  - Telefone BR (Brazilian phone, with or without area-code parens)
  - RG (Brazilian state ID, format varies but D5-10 fixes a baseline)

Per D5-11, any quote with a single PII match is dropped ENTIRELY — never
partial-stripped — to eliminate the risk of leaking residual PII that the
regex did not anchor cleanly.

Public API:
  - contains_pii(text: str) -> bool
  - scrub_quotes(quotes: list[dict]) -> tuple[list[dict], int]
  - PII_PATTERNS: dict[str, re.Pattern]
"""
from __future__ import annotations

import re
from typing import Tuple

# D5-10 baseline patterns. Word boundaries (\b) are added on the numeric
# patterns to prevent runaway matches that grab characters from neighbouring
# words (e.g. "9h" in "às 9h da manhã" must not look like the start of a
# phone number — the regex still needs ≥10 digits, so a lone "9" cannot
# match, but \b makes intent explicit).
PII_PATTERNS: dict[str, re.Pattern[str]] = {
    "cpf": re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b"),
    "email": re.compile(r"[\w._-]+@[\w.-]+\.\w{2,}"),
    # Phone (BL-01): explicit alternation to cover
    #   (a) E.164 with optional +55 country code,
    #   (b) DDD+9+8 mobile (modern 11-digit BR mobile),
    #   (c) DDD+8 landline,
    # with or without parens/space/hyphen separators. Negative lookahead
    # `(?!\d)` refuses trailing digits so 13+-digit numeric runs don't get
    # silently truncated and matched on a sub-window.
    "phone": re.compile(
        r"(?<!\d)"                  # no leading digit (avoid mid-number match)
        r"(?:\+?55[\s-]?)?"         # optional country code +55 / 55
        r"\(?\d{2}\)?[\s-]?"        # DDD with optional parens/space/hyphen
        r"9?\d{4}[\s-]?\d{4}"       # 9-prefix optional, then 8 digits
        r"(?!\d)"                   # no trailing digit
    ),
    # RG (BL-01): require dotted form; reject if preceding char is a digit
    # (avoids overlap-driven false-positives where the regex eats only part
    # of an 11-digit run that does not actually look like an RG).
    "rg": re.compile(r"(?<!\d)\d{1,2}\.\d{3}\.\d{3}-?[\dXx]\b"),
}


def contains_pii(text: str) -> bool:
    """Return True iff `text` matches any compiled PII pattern.

    Uses re.search (any position). Patterns above are anchored on word
    boundaries to keep false positives off plain numeric noise (times,
    counts, etc.).
    """
    if not isinstance(text, str):
        raise TypeError(f"contains_pii expects str, got {type(text).__name__}")
    for pattern in PII_PATTERNS.values():
        if pattern.search(text):
            return True
    return False


def scrub_quotes(quotes: list[dict]) -> Tuple[list[dict], int]:
    """Drop any quote whose `texto` field matches a PII pattern.

    Per D5-11 the entire quote is removed — we do NOT attempt partial
    stripping (which risks leaving anchored fragments around the redaction).

    Args:
        quotes: list of dicts each containing at minimum a "texto" key.

    Returns:
        (kept_quotes, removed_count) where removed_count is the number of
        quotes dropped because of PII.

    Raises:
        ValueError: if any quote dict lacks the required "texto" key.
    """
    kept: list[dict] = []
    removed = 0
    for i, q in enumerate(quotes):
        if "texto" not in q:
            raise ValueError(f"quote at index {i} missing required 'texto' key: {q!r}")
        if contains_pii(q["texto"]):
            removed += 1
            continue
        kept.append(q)
    return kept, removed
