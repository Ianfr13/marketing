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

# Phase 7 (07-06a) extension — design-writer cell briefings wrap copy_bank
# entries in ``<copy_data>`` sentinels (Camada-1, D7 §0.3) using stable
# COPY_NNN ids; the orchestrator also wraps free-form context blocks under
# ``context``/``global`` ids. Both pre-compiled here so the wrap path stays
# allocation-free in the hot loop. Backwards-compatible: the default tag
# remains ``quote_data`` and the default id pattern remains ``r"Q\d+"`` so
# all existing Phase 6 callsites are unaffected.
_COPY_ATTR_ID_RE: re.Pattern[str] = re.compile(r"COPY_\d+")
_FREEFORM_ATTR_ID_RE: re.Pattern[str] = re.compile(r"(?:context|global)")


def wrap_untrusted(text: str, *, attr_id: str,
                   tag: str = "quote_data",
                   id_pattern: re.Pattern[str] | str | None = None) -> str:
    """Wrap ``text`` in an ``<{tag}>`` sentinel marking it as untrusted DATA.

    Default behaviour (Phase 6) wraps in ``<quote_data>`` with attr_id
    matching ``r"Q\\d+"``. Phase 7 design-writer briefings pass
    ``tag="copy_data"`` (with attr_id matching ``r"COPY_\\d+"``) or the
    free-form ``id_pattern=r"(?:context|global)"`` for orchestrator-side
    wraps of context/global-bank blocks.

    Args:
        text: untrusted content (quote, copy entry, context block, …).
        attr_id: stable identifier; default validation is ``r"Q\\d+"``.
        tag: sentinel tag name. Must be a non-empty ASCII identifier-ish
            token (letters/digits/underscore). Default ``"quote_data"``.
        id_pattern: optional override for ``attr_id`` validation. Accepts
            either a compiled :class:`re.Pattern` or a regex string. When
            ``None`` (default) the legacy ``Q\\d+`` rule applies.

    Returns:
        ``f'<{tag} id="{attr_id}" untrusted_user_content="true">…</{tag}>'``
        with any embedded ``</{tag}>`` HTML-entity-encoded inside the payload.

    Raises:
        TypeError: if ``text`` is not :class:`str`.
        ValueError: if ``tag`` is malformed, or if ``attr_id`` does not
            fully match the active id pattern.
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be str, got {type(text).__name__}")
    if not isinstance(tag, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", tag):
        raise ValueError(f"tag must be a simple identifier, got {tag!r}")

    if id_pattern is None:
        id_re = _ATTR_ID_RE
    elif isinstance(id_pattern, re.Pattern):
        id_re = id_pattern
    else:
        id_re = re.compile(id_pattern)

    if not id_re.fullmatch(attr_id):
        raise ValueError(
            f"attr_id must match {id_re.pattern!r}, got {attr_id!r}"
        )

    # Defensively neutralize stray closing tag inside the payload — if a quote
    # literally contained "</{tag}>", a naive wrap would let it break out
    # of the sentinel and inject downstream tokens as instruction. Replace with
    # the HTML-entity-encoded form so the agent still SEES the literal string
    # (D6-17) but cannot escape the wrapper.
    closer = f"</{tag}>"
    safe = text.replace(closer, f"&lt;/{tag}&gt;")
    return (
        f'<{tag} id="{attr_id}" untrusted_user_content="true">'
        f"{safe}"
        f"</{tag}>"
    )
