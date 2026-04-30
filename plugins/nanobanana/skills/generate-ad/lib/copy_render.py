"""ASCII mockup rendering for copy review (D6-18, copy-agent.spec.md §11.1).

Renders a single copy candidate as a 42-col unicode box matching the
canonical layout in spec §11.1::

    ┌──────────────────────────────────────────┐
    │   ENERGIA DE VOLTA AOS 55                │
    │                                          │
    │   Não foi academia.                      │
    │                                          │
    │         [ Como assim? ]                  │
    └──────────────────────────────────────────┘
       ↑ COPY_001 · F121 · P1 × curiosity-gap × PAS
       ↑ score 0.91 · vocab [energia, voltar] · quotes [Q12, Q43]

       [✓ aprovar]  [✗ descartar]  [✎ editar]

Box width is fixed at 42 cols (interior 40 + 2 borders) so two boxes fit
side-by-side in a standard 80-col terminal. Unicode box-drawing chars are
BMP, so :func:`len` equals the visible cell width.

The renderer is consumed by :mod:`scripts.render_copy_review` (Wave 2). It
is intentionally pure (stdlib only, no I/O) so the layout is unit-testable
in isolation.
"""
from __future__ import annotations

import textwrap
from typing import Sequence

# Public layout constants — exported for tests and downstream callers.
BOX_WIDTH: int = 42  # total cols including the two ``│`` border chars
INNER_WIDTH: int = BOX_WIDTH - 2  # cols strictly between the borders
INNER_PAD: int = 3  # left padding inside the box, mirrors spec §11.1 example


def _pad_line(content: str) -> str:
    """Render one interior line: ``│`` + padded content + ``│``.

    ``content`` is left-padded by :data:`INNER_PAD` spaces and right-padded
    with spaces to fill :data:`INNER_WIDTH`. If the padded body is longer
    than :data:`INNER_WIDTH`, it is truncated to keep the right border
    aligned (callers wrap upstream so this is a defensive guard).
    """
    body = (" " * INNER_PAD) + content
    if len(body) > INNER_WIDTH:
        body = body[:INNER_WIDTH]
    return "│" + body.ljust(INNER_WIDTH) + "│"


def render_box(
    *,
    headline: str,
    sub_headline: str,
    cta_button: str,
    copy_id: str,
    formato: str,
    label: str,
    score: float,
    vocab: Sequence[str],
    quotes: Sequence[str],
) -> str:
    """Return the multiline ASCII block for one copy candidate.

    Args:
        headline: top text inside the box.
        sub_headline: middle text inside the box.
        cta_button: button label rendered between brackets and centered.
        copy_id: stable copy identifier (e.g. ``"001"``).
        formato: format ID (e.g. ``"F121"``).
        label: free-form descriptor for the cell (e.g.
            ``"P1 × curiosity-gap × PAS"``).
        score: aderência score, formatted with two decimals.
        vocab: vocabulary tokens echoed into the score line.
        quotes: quote IDs echoed into the score line.

    Returns:
        Multi-line string ending with the action line. No trailing
        newline.
    """
    top = "┌" + ("─" * INNER_WIDTH) + "┐"
    bottom = "└" + ("─" * INNER_WIDTH) + "┘"

    # Wrap headline / sub_headline at INNER_WIDTH minus left pad minus a
    # one-char trailing breathing space so they fit comfortably between the
    # borders even when textwrap.wrap chooses long words.
    wrap_w = INNER_WIDTH - INNER_PAD - 1
    headline_lines = textwrap.wrap(headline, width=wrap_w) or [""]
    sub_lines = textwrap.wrap(sub_headline, width=wrap_w) or [""]

    interior: list[str] = []
    for hl in headline_lines:
        interior.append(_pad_line(hl))
    interior.append(_pad_line(""))  # blank spacer
    for sl in sub_lines:
        interior.append(_pad_line(sl))
    interior.append(_pad_line(""))  # blank spacer

    cta_text = f"[ {cta_button} ]"
    # Centre within the INNER_WIDTH-2 channel (leaves 1 col pad each side
    # against the border) then re-pad to fill the channel exactly.
    cta_centered = cta_text.center(INNER_WIDTH - 2).rstrip()
    cta_line = "│ " + cta_centered.ljust(INNER_WIDTH - 2) + " │"
    interior.append(cta_line)

    lines: list[str] = [top, *interior, bottom]
    lines.append(f"   ↑ COPY_{copy_id} · {formato} · {label}")
    vocab_str = ", ".join(vocab)
    quotes_str = ", ".join(quotes)
    lines.append(
        f"   ↑ score {score:.2f} · vocab [{vocab_str}] · quotes [{quotes_str}]"
    )
    lines.append("")
    lines.append("   [✓ aprovar]  [✗ descartar]  [✎ editar]")
    return "\n".join(lines)
