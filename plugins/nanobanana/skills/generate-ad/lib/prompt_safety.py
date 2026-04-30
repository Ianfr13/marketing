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
    # Defensively neutralize stray closing tag inside the payload — if a quote
    # literally contained "</quote_data>", a naive wrap would let it break out
    # of the sentinel and inject downstream tokens as instruction. Replace with
    # the HTML-entity-encoded form so the agent still SEES the literal string
    # (D6-17) but cannot escape the wrapper.
    safe = text.replace("</quote_data>", "&lt;/quote_data&gt;")
    return (
        f'<quote_data id="{attr_id}" untrusted_user_content="true">'
        f"{safe}"
        "</quote_data>"
    )
