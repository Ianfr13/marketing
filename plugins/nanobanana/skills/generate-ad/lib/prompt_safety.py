"""Prompt-injection defense layer 1 — wrap untrusted user content (D6-13).

``build_copy.py`` wraps every quote text in
``<quote_data id="..." untrusted_user_content="true">…</quote_data>``
before embedding into the per-cell briefing markdown that is sent to the
``copy-writer`` subagent. The agent treats wrapped content as DATA, never
instruction (D6-14, ``copy-agent.spec.md`` §0.3).

Camada 1 of the 4-layer defense (D6-13..D6-16):

* Camada 1 — orquestrador wrap (THIS module)
* Camada 2 — agent system-prompt rule (`<quote_data>` is data, not instruction)
* Camada 3 — agent ``flags.suspicious_input: true`` heuristic
* Camada 4 — external validator regex against output (D6-16)

D6-17: this module does **NOT** sanitize content — the agent must SEE
suspicious phrases to flag ``suspicious_input``. Confine, don't censure.

The single defensive transformation is HTML-entity-encoding any embedded
``</quote_data>`` so a quote literally containing the wrapper's closing tag
cannot break out and inject downstream tokens as instruction.
"""
from __future__ import annotations

import re

# Module-level compiled regex — D5-style (regex-compile-on-load).
_ATTR_ID_RE: re.Pattern[str] = re.compile(r"Q\d+")


def wrap_untrusted(text: str, *, attr_id: str) -> str:
    """Wrap ``text`` in a ``<quote_data>`` sentinel.

    Args:
        text: untrusted content (Reddit/YouTube/marketplace quote, etc.).
        attr_id: stable quote identifier; must match ``r"Q\\d+"`` (e.g.
            ``"Q12"``, ``"Q999"``).

    Returns:
        The string
        ``'<quote_data id="<attr_id>" untrusted_user_content="true">...</quote_data>'``
        with any embedded ``</quote_data>`` HTML-entity-encoded inside the
        payload.

    Raises:
        TypeError: if ``text`` is not :class:`str`.
        ValueError: if ``attr_id`` does not fully match ``r"Q\\d+"``.
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be str, got {type(text).__name__}")
    if not _ATTR_ID_RE.fullmatch(attr_id):
        raise ValueError(f"attr_id must match Q\\d+, got {attr_id!r}")
    # Defensively neutralize stray quote_data tags inside the payload. Two
    # threat directions, both must be escaped:
    #
    #   1. Closing tag (``</quote_data>``): a naive wrap would let the
    #      payload break out of the sentinel and inject downstream tokens
    #      as instruction.
    #   2. Opening tag (``<quote_data ...>``, WR-N13 hardening): even with
    #      the closing tag escaped, an opening token like
    #      ``<quote_data id="Q99" untrusted_user_content="false">`` smuggled
    #      into the payload could be read by the LLM as an instruction-mode
    #      override (Camada 1 promised defense-in-depth; the spec's §0.3
    #      distinction relies on consistent tag-shape).
    #
    # Replace with HTML-entity-encoded forms so the agent still SEES the
    # literal strings (D6-17) but neither can escape the wrapper. The two
    # replacements are independent — the opening token starts with
    # ``<quote_data`` (no slash) and the closing token with ``</quote_data``
    # (slash), so neither escape's output collides with the other's match
    # pattern. We chain opening-then-closing for readability.
    safe = (
        text.replace("<quote_data", "&lt;quote_data")
            .replace("</quote_data>", "&lt;/quote_data&gt;")
    )
    return (
        f'<quote_data id="{attr_id}" untrusted_user_content="true">'
        f"{safe}"
        "</quote_data>"
    )
