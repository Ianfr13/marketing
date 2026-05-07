"""Deterministic prompt builder.

Phase 8.7-02 refactor: substitutes Jinja-style {VARIABLE} placeholders in the
template extracted by Plan 08.7-01 (``Format.template`` — only the
``​​nano-banana-template`` block, no docs / no example contamination)
using a vars dict derived from briefing + copy_entry + design_entry + criativo.

COPY_LOCK + DESIGN_LOCK live in an OVERRIDE block at the TOP of the prompt
(RC-3 fix from PROMPT-BUILDER-RC.md) so the model anchors to operator-locked
strings instead of the format's embedded examples. Output is validated to
contain zero raw ``{VARIABLE}`` tokens before return.

Determinism (Phase 3 invariant) is preserved: zero timestamps, zero randomness,
dict iteration order is insertion-stable on Python 3.7+.
"""

from __future__ import annotations

import re
from typing import Any

from .format_loader import Format


# Same regex used by the in-code post-render guard. Identifies any uppercase
# token wrapped in braces — drift catcher if a new template var sneaks in
# without a matching key in _build_vars_dict.
_PLACEHOLDER_RE = re.compile(r"\{([A-Z_][A-Z0-9_]*)\}")


class PromptBuildError(ValueError):
    """Raised when a criativo cannot be merged with its referenced copy/design entries."""


class MissingVariableError(PromptBuildError):
    """Raised when the template requires variables not present in the resolved vars dict.

    The aggregated ``missing`` list contains the FULL set of unresolved names
    (sorted), not just the first one ``str.format_map`` complained about — this
    keeps operator feedback actionable (one error message lists every gap).
    """

    def __init__(self, missing: list[str]):
        self.missing = sorted(missing)
        super().__init__(
            f"Template requires variables not provided: {self.missing}"
        )


def _build_vars_dict(
    *,
    briefing: dict[str, Any],
    copy_entry: dict[str, Any],
    design_entry: dict[str, Any],
    criativo: dict[str, Any],
) -> dict[str, str]:
    """Derive the 17 canonical Jinja-style variables from the four source artifacts.

    Single source of truth for every variable name the template surface knows
    about. Adding a new ``{VARIABLE}`` to a format file requires extending
    this dict (or build_prompt will raise MissingVariableError on render).
    """
    text_lock = copy_entry.get("text_lock", {}) or {}
    headline = text_lock.get("headline", "")
    cta = text_lock.get("cta_button") or text_lock.get("cta") or ""

    produto = briefing.get("produto", {}) or {}
    oferta = briefing.get("oferta", {}) or {}

    color_lock_raw = design_entry.get("color_lock", {})
    if isinstance(color_lock_raw, dict):
        brand_primary = color_lock_raw.get("texto_principal", "")
        brand_bg = color_lock_raw.get("fundo", "")
        brand_cta = color_lock_raw.get("cta_bg", "")
    else:
        # Legacy list shape (Phase 6) — back-compat, no per-role override.
        brand_primary = brand_bg = brand_cta = ""

    return {
        "PRODUCT_NAME":        produto.get("nome", ""),
        "PRODUCT_CATEGORY":    produto.get("categoria", ""),
        "PRODUCT_STYLE":       briefing.get("produto_style", "premium"),
        "PRODUCT_HERO_VISUAL": briefing.get(
            "produto_hero_visual",
            f"premium photorealistic {produto.get('categoria', 'product')} packaging",
        ),
        "LANGUAGE":            briefing.get("idioma", "Portuguese (Brazil)"),
        "HEADLINE":            headline,
        "CTA_TEXT":            cta,
        "TONE":                copy_entry.get("tone", "informative"),
        "ASPECT_RATIO":        criativo["aspect_ratio"],
        "OLD_PRICE":           str(oferta.get("preco_de", "")),
        "NEW_PRICE":           str(oferta.get("preco_por", "")),
        "DISCOUNT_PERCENT":    str(oferta.get("desconto_pct", "")),
        "CURRENCY_SYMBOL":     oferta.get("moeda", "R$"),
        "SCARCITY_TAG":        oferta.get("scarcity_tag", ""),
        "BRAND_PRIMARY":       brand_primary,
        "BRAND_BG":            brand_bg,
        "BRAND_CTA":           brand_cta,
    }


def _required_var_present(vars_dict: dict[str, str], name: str) -> bool:
    """A var is 'present' for required-checking when the dict has a non-empty entry.

    Empty strings count as absent (HEADLINE="" should still trip
    MissingVariableError — the model won't see literal ``""`` and paper over).
    """
    val = vars_dict.get(name)
    return bool(val)


def _validate_no_raw_placeholders(prompt: str) -> None:
    leftover = sorted(set(_PLACEHOLDER_RE.findall(prompt)))
    if leftover:
        raise MissingVariableError(leftover)


def _render_typography(typo: dict[str, Any]) -> str:
    """Render typography descriptor — legacy font-name shape OR Phase 7 descritor."""
    if "headline_font" in typo:
        return f"headline={typo['headline_font']}, body={typo.get('body_font','')}"
    h = typo.get("headline", {})
    sub = typo.get("sub_headline") or {}
    return (
        f"headline={h.get('role','primaria')} {h.get('weight','regular')} "
        f"{h.get('case','title')}; "
        f"sub={sub.get('role','secundaria')} {sub.get('weight','regular')} "
        f"{sub.get('case','sentence')}"
    ).strip()


def _build_override_block(*, copy_entry: dict, design_entry: dict) -> str:
    """OVERRIDE section that sits at the TOP of the prompt — RC-3 fix.

    Operator-locked HEADLINE / CTA / palette / typography appear BEFORE any
    format-spec text, so the model anchors to the locks rather than to
    docs/examples baked into the format markdown.
    """
    text_lock = copy_entry.get("text_lock", {}) or {}
    headline = text_lock.get("headline", "")
    cta = text_lock.get("cta_button") or text_lock.get("cta") or ""
    subheadline = text_lock.get("sub_headline") or text_lock.get("subheadline")
    body = text_lock.get("body")

    color_lock_raw = design_entry.get("color_lock", {})
    if isinstance(color_lock_raw, dict):
        palette = ", ".join(
            color_lock_raw[k]
            for k in ("fundo", "texto_principal", "cta_bg", "cta_text")
            if k in color_lock_raw
        )
    else:
        palette = ", ".join(color_lock_raw)

    typo = design_entry.get("typography", {}) or {}
    typography = _render_typography(typo)

    lines = [
        "=== OVERRIDE (these values take priority over any defaults in the template below) ===",
        "COPY LOCK:",
        f'  HEADLINE (verbatim, mandatory): "{headline}"',
        f'  CTA (verbatim, mandatory): "{cta}"',
    ]
    if subheadline:
        lines.append(f'  SUBHEADLINE (verbatim): "{subheadline}"')
    if body:
        lines.append(f'  BODY (verbatim): "{body}"')
    lines.extend([
        "",
        "DESIGN LOCK:",
        f"  Palette (use these exact hex values, ignore any palette in the template below): {palette}",
        f"  Typography: {typography}",
        "=== END OVERRIDE ===",
        "",
    ])
    return "\n".join(lines)


def build_prompt(
    *,
    criativo: dict[str, Any],
    copy_entry: dict[str, Any],
    design_entry: dict[str, Any],
    fmt: Format,
    briefing: dict[str, Any] | None = None,
) -> str:
    """Return the final prompt text for one image.

    Output structure (Phase 8.7-02 ordering — RC-3):
      1. OVERRIDE block (COPY LOCK + DESIGN LOCK)  ← TOP
      2. FORMAT header (id, name, aspect_ratio, pixels)
      3. Rendered template (all {VARIABLES} substituted from vars_dict)

    The returned string is GUARANTEED to contain zero raw ``{VARIABLE}``
    placeholders — the post-render guard re-scans and raises
    MissingVariableError if anything slipped through.

    Args:
        briefing: required for full var substitution. None defaults to ``{}``;
            any template variable not derivable from copy/design/criativo
            then surfaces via MissingVariableError (better than silent
            cross-product contamination — see PROMPT-BUILDER-RC.md).
    """
    ar = criativo["aspect_ratio"]
    try:
        pixels = fmt.pixels_for(ar)
    except KeyError as e:
        raise PromptBuildError(
            f"criativo {criativo['id']!r}: aspect_ratio {ar!r} not supported by format {fmt.id}"
        ) from e

    briefing_dict = briefing or {}
    vars_dict = _build_vars_dict(
        briefing=briefing_dict,
        copy_entry=copy_entry,
        design_entry=design_entry,
        criativo=criativo,
    )

    # Pre-flight: catch required-but-empty vars BEFORE format_map renders an
    # ambiguous output. Without this, an empty HEADLINE would render as `""`
    # in the prompt and the post-render guard wouldn't catch it.
    required = set(_PLACEHOLDER_RE.findall(fmt.template))
    missing = sorted(
        name for name in required if not _required_var_present(vars_dict, name)
    )
    if missing:
        raise MissingVariableError(missing)

    # str.format_map (vs str.format) accepts arbitrary mappings — we use it
    # to swallow KeyError and aggregate every gap in one MissingVariableError.
    try:
        rendered_template = fmt.template.format_map(vars_dict)
    except KeyError as e:
        # All requireds passed pre-flight, yet format_map raised — a template
        # var is shaped weirdly (e.g. {weird} lower-case). Re-derive missing.
        all_required = set(_PLACEHOLDER_RE.findall(fmt.template))
        diff = sorted(all_required - set(vars_dict.keys()))
        if not diff:
            raise PromptBuildError(
                f"format {fmt.id}: template render KeyError {e!r} but all canonical vars present"
            ) from e
        raise MissingVariableError(diff) from e

    override_block = _build_override_block(
        copy_entry=copy_entry, design_entry=design_entry,
    )
    header = (
        f"FORMAT: {fmt.id} — {fmt.frontmatter.get('name', '')}\n"
        f"ASPECT_RATIO: {ar} ({pixels})\n"
    )

    prompt = override_block + header + "\n" + rendered_template

    # Final guard — zero {VARIABLE} raw, no exceptions.
    _validate_no_raw_placeholders(prompt)

    return prompt
