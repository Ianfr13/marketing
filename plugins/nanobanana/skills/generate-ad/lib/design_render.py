"""ASCII rendering helpers for ``design_bank.review.md``.

Pure functions only. The CLI layer in ``scripts/render_design_review.py`` owns
I/O and grouping; this module renders a single design-bank entry into a compact
operator-facing markdown block.
"""
from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from lib.design_color import HEX_RE

BOX_WIDTH: int = 42

REQUIRED_ROLES: tuple[str, ...] = (
    "fundo",
    "texto_principal",
    "cta_bg",
    "cta_text",
)
OPTIONAL_ROLES: tuple[str, ...] = (
    "preco_destaque",
    "acento_secundario",
    "headline_destaque",
    "split_left_bg",
    "split_right_bg",
    "stat_destaque",
)
ALL_ROLES: tuple[str, ...] = REQUIRED_ROLES + OPTIONAL_ROLES

_AR_TO_ROWS: dict[str, int] = {
    "1:1": 14,
    "4:5": 17,
    "9:16": 26,
    "16:9": 10,
}

_LAYER_LABELS: dict[str, str] = {
    "product": "PRODUCT",
    "headline": "HEADLINE",
    "cta": "[ CTA ]",
    "new_price": "PRICE NEW",
    "old_price": "PRICE OLD",
    "discount_badge": "[%]",
    "scarcity": "SCARCITY",
    "quote": "QUOTE",
    "testimonial": "TESTIMONIAL",
    "stat": "STAT",
    "step": "STEP",
}


def render_swatch_line(role: str, hex_str: str) -> str:
    """Render a color role as a simple text swatch.

    The block glyph gives the operator a quick visual anchor while keeping the
    artifact plain markdown. Hex is uppercased for deterministic diffs.
    """
    if not isinstance(hex_str, str) or HEX_RE.fullmatch(hex_str) is None:
        raise ValueError(f"invalid hex for role {role!r}: {hex_str!r}")
    return f"██ {hex_str.upper()}  {role}"


def _layer_to_label(token: object) -> str:
    key = str(token)
    return _LAYER_LABELS.get(key, key.upper())


def _row(content: str, *, width: int = BOX_WIDTH) -> str:
    if len(content) > width:
        content = content[:width]
    return "│" + content + " " * (width - len(content)) + "│"


def _align(text: str, position: str, *, width: int = BOX_WIDTH) -> str:
    if "left" in position:
        return " " + text
    if "right" in position:
        return (text + " ").rjust(width)
    return text.center(width)


def _blank_rows(count: int) -> list[str]:
    return [_row("") for _ in range(max(0, count))]


def _safe_int(value: Any) -> int:
    try:
        return int(value or 0)
    except (TypeError, ValueError):
        return 0


def render_ascii_layout(composition: Mapping[str, object], ar: str) -> str:
    """Render an approximate layout box for a composition/aspect-ratio pair."""
    rows = _AR_TO_ROWS.get(str(ar), _AR_TO_ROWS["1:1"])
    layer_priority = [str(x) for x in composition.get("layer_priority") or []]
    product_position = str(composition.get("product_position") or "center")
    headline_position = str(composition.get("headline_position") or "top-center")
    safe_top = _safe_int(composition.get("safe_top_px"))
    safe_bottom = _safe_int(composition.get("safe_bottom_px"))

    lines: list[str] = ["┌" + "─" * BOX_WIDTH + "┐"]

    if safe_top > 0:
        lines.append(_row(f"safe_top {safe_top}px".center(BOX_WIDTH)))
        rows -= 1

    band_top = max(2, rows // 5)
    band_bottom = max(2, rows // 6)
    band_middle = max(2, rows - band_top - band_bottom)

    if "headline" in layer_priority:
        for i in range(band_top):
            if i == band_top // 2:
                lines.append(_row(_align("HEADLINE", headline_position)))
            else:
                lines.append(_row(""))
    else:
        lines.extend(_blank_rows(band_top))

    middle_markers = [x for x in layer_priority if x not in {"headline", "cta"}]
    product_label = "[PRODUCT]"
    price_label = "PRICE NEW" if "new_price" in middle_markers else ""
    for i in range(band_middle):
        if i == band_middle // 2:
            lines.append(_row(_align(product_label, product_position)))
        elif price_label and i == min(band_middle - 1, band_middle // 2 + 2):
            lines.append(_row(price_label.center(BOX_WIDTH)))
        elif middle_markers and i == 0:
            labels = " / ".join(_layer_to_label(x) for x in middle_markers[:3])
            lines.append(_row(labels.center(BOX_WIDTH)))
        else:
            lines.append(_row(""))

    if "cta" in layer_priority:
        for i in range(band_bottom):
            if i == band_bottom // 2:
                lines.append(_row("[ CTA ]".center(BOX_WIDTH)))
            else:
                lines.append(_row(""))
    else:
        lines.extend(_blank_rows(band_bottom))

    if safe_bottom > 0:
        lines.append(_row(f"safe_bottom {safe_bottom}px".center(BOX_WIDTH)))

    lines.append("└" + "─" * BOX_WIDTH + "┘")
    return "\n".join(lines)


def _mapping(value: object) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def render_design_box(
    entry: Mapping[str, object],
    format_schema: Mapping[str, object] | None,
    ar: str | None = None,
) -> str:
    """Render one design-bank entry as markdown for human review."""
    del format_schema  # Reserved for richer labels once format schemas expose them.
    cell = _mapping(entry.get("cell"))
    color_lock = _mapping(entry.get("color_lock"))
    contrast_check = _mapping(entry.get("contrast_check"))
    rastreabilidade = _mapping(entry.get("rastreabilidade"))
    composition = _mapping(entry.get("composition"))

    formato = str(cell.get("formato", "?"))
    placement = str(cell.get("placement", "?"))
    copy_id = str(cell.get("copy_id", "?"))
    aspect_ratio = str(ar or cell.get("aspect_ratio", "?"))
    eid = str(entry.get("id", "DESIGN_?"))
    nivel = str(contrast_check.get("nivel", "?"))
    hook_origem = str(rastreabilidade.get("hook_origem", cell.get("hook", "?")))
    tom = str(rastreabilidade.get("tom_aplicado", "?"))

    lines: list[str] = [
        f"### {eid} · {formato} · {placement} · {aspect_ratio} · {copy_id}",
        "",
        f"- contraste: **{nivel}** · hook: **{hook_origem}** · tom: **{tom}**",
        "",
        "**color_lock:**",
        "```",
    ]
    for role in ALL_ROLES:
        value = color_lock.get(role)
        if isinstance(value, str):
            try:
                lines.append(render_swatch_line(role, value))
            except ValueError:
                lines.append(f"!! invalid hex for {role}: {value}")
    lines.extend([
        "```",
        "",
        "**layout:**",
        "```",
        render_ascii_layout(composition, aspect_ratio),
        "```",
        "",
        "[✓ aprovar] [✗ descartar] [✎ editar]",
        "",
    ])
    return "\n".join(lines)
