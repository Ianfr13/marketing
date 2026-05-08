"""Deterministic prompt builder.

Phase 8.7-02 refactor: substitutes Jinja-style {VARIABLE} placeholders in the
template extracted by Plan 08.7-01 (``Format.template`` — only the
``​​nano-banana-template`` block, no docs / no example contamination)
using a vars dict derived from briefing + copy_entry + design_entry + criativo.

Phase 9.6-01 reorder (anti-AI-look initiative — Google Developers Blog,
Schmid/Kilpatrick/Fortin canonical narrative-paragraph form):

  1. NARRATIVE PARAGRAPH (when visual_concept.scene_description is set)
  2. FORMAT header
  3. Rendered template (post-format_map)
  4. OVERRIDE block — COPY LOCK + DESIGN LOCK + ANTI-PATTERNS

OVERRIDE moved from TOP (Phase 8.7 RC-3) to BOTTOM (Phase 9.6) — the model
treats narrative as the scene anchor and OVERRIDE as the most-recent
instruction, which improves text-rendering fidelity and anti-AI aesthetic.
ANTI-PATTERNS block (Phase 9.6 NEW) is mandatory and lists 6 visual cliches
to avoid (rounded corners, Figma mockup, pastel, motivational poster
lighting, perfect symmetry, watermarks, footer bars).

Output is validated to contain zero raw ``{VARIABLE}`` tokens before return.

Determinism (Phase 3 invariant) is preserved: zero timestamps, zero randomness,
dict iteration order is insertion-stable on Python 3.7+.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from .conventions import assert_valid_relative_path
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


# ---------------------------------------------------------------------------
# Phase 9.4 (Plan 09.4-01) — {HERO_SCENE} placeholder
# Phase 9.4 (Plan 09.4-03) — audit-event when cascade falls back
# ---------------------------------------------------------------------------
def _resolve_hero_scene(
    *,
    design_entry: dict[str, Any],
    fmt: Format,
    ws: Path | None = None,
    trace_id: str | None = None,
) -> str:
    """Phase 9.4 cascade for the {HERO_SCENE} placeholder.

    Precedence:
      1. design_entry.visual_concept.scene_description (designer agent emission)
      2. fmt.frontmatter.default_hero (format-author fallback)
      3. empty string (post-render guard surfaces if template uses HERO_SCENE)

    Defensively typed — visual_concept is *not* required by the design_candidate
    schema (Plan 09.4-01 deferred that change to coordinate with agent-tools.json
    parity). Reading defensively means existing design_bank entries continue to
    work unmodified.

    When ``ws`` is provided AND the cascade falls back to default_hero
    (signaling the design-writer agent didn't emit a visual_concept for this
    cell), emits a ``hero_scene_fallback_to_default`` audit event on the
    foundation log channel. This gives operators visibility into how often
    the new architecture is bypassed vs exercised. Plan 09.4-03 hook.
    """
    vc = design_entry.get("visual_concept") if isinstance(design_entry, dict) else None
    if isinstance(vc, dict):
        scene = vc.get("scene_description")
        if isinstance(scene, str) and scene.strip():
            return scene
    fm = fmt.frontmatter or {}
    default = fm.get("default_hero")
    if isinstance(default, str) and default.strip():
        if ws is not None:
            from .logger import log_event
            log_event(
                ws, phase="foundation",
                event="hero_scene_fallback_to_default",
                trace_id=trace_id,
                format_id=fmt.id,
            )
        return default
    return ""


# ---------------------------------------------------------------------------
# Phase 8.8-02: 12-role color taxonomy (canonical, locked in CONTEXT.md).
# Universal defaults exist only for roles that have a sane fallback regardless
# of palette: BADGE_TEXT (always #FFFFFF on darker badges), SHADOW (#000000
# with opacity controlled separately).
# ---------------------------------------------------------------------------
_BADGE_TEXT_DEFAULT = "#FFFFFF"
_SHADOW_DEFAULT = "#000000"


def _build_color_vars(
    *,
    design_entry: dict[str, Any],
    fmt: Format,
    hook: str | None = None,
) -> dict[str, str]:
    """Map design_lock + palette + fmt.template_color_defaults into 12 semantic color placeholders.

    Precedence per role (Phase 9.3 cascade extending 08.8-CONTEXT.md):
      1. design_lock.color_lock (operator/agent override)
      2. named palette via format.frontmatter.tone
      3. named palette via hook heuristic (Phase 9.3)
      4. fmt.template_color_defaults (format author / Phase 8.8 inline)
      5. universal default (only BADGE_TEXT, SHADOW have one)

    The ``hook`` kwarg is OPTIONAL: callers (legacy build_prompt path) that
    don't supply a hook get exact Phase 8.8 behavior — design_lock > inline
    defaults — preserving back-compat for every existing format.

    Roles whose source value is empty/missing at every level are returned as
    empty strings — the post-render guard in build_prompt() catches them
    when the template ACTUALLY uses that placeholder. Roles unused in the
    template never trip the guard (str.format_map ignores extra keys).

    Legacy color_lock list-shape (Phase 6 back-compat) → drops to fmt defaults
    for ALL roles (no per-role override extractable from a flat list).
    """
    cl_raw = design_entry.get("color_lock") or {}
    cl: dict[str, str] = cl_raw if isinstance(cl_raw, dict) else {}

    # Phase 9.3: layer named palette between design_lock and inline defaults.
    # Only consulted when tone or hook produces a resolvable name AND the
    # caller passed a hook (back-compat: hook=None and no tone → skip).
    palette: dict[str, str] = {}
    tone = (fmt.frontmatter or {}).get("tone")
    if tone is not None or hook is not None:
        from .palette_selector import (
            get_palette_colors,
            load_palettes,
            select_palette,
        )

        try:
            available = load_palettes()
            palette_name = select_palette(
                hook=hook, tone=tone, palettes=available
            )
            palette = get_palette_colors(palette_name, palettes=available)
        except (FileNotFoundError, KeyError, ValueError):
            # Drift / missing yaml — fall through to inline defaults so an
            # unrelated palette outage never breaks render of stable formats.
            palette = {}

    defaults = fmt.template_color_defaults or {}

    def pick(*sources: str) -> str:
        """Return first non-empty hex among sources (treating '' as missing)."""
        for v in sources:
            if v:
                return v
        return ""

    # Phase 9.3: palette layer sits between design_lock (cl) and inline
    # template_color_defaults. When palette is empty (no hook + no tone),
    # behavior collapses to Phase 8.8 cascade — full back-compat.
    bg_primary    = pick(cl.get("fundo", ""),
                         palette.get("BG_PRIMARY", ""),
                         defaults.get("BG_PRIMARY", ""))
    # BG_SECONDARY precedence (user-prompt canonical): design_lock.fundo_secundario
    # > palette > template_color_defaults.BG_SECONDARY > bg_primary.
    bg_secondary  = pick(cl.get("fundo_secundario", ""),
                         palette.get("BG_SECONDARY", ""),
                         defaults.get("BG_SECONDARY", ""),
                         bg_primary)
    text_primary  = pick(cl.get("texto_principal", ""),
                         palette.get("TEXT_PRIMARY", ""),
                         defaults.get("TEXT_PRIMARY", ""))
    text_muted    = pick(cl.get("texto_secundario", ""),
                         palette.get("TEXT_MUTED", ""),
                         defaults.get("TEXT_MUTED", ""))
    cta_bg        = pick(cl.get("cta_bg", ""),
                         palette.get("CTA_BG", ""),
                         defaults.get("CTA_BG", ""))
    cta_text      = pick(cl.get("cta_text", ""),
                         palette.get("CTA_TEXT", ""),
                         defaults.get("CTA_TEXT", ""))
    accent        = pick(cl.get("headline_destaque", ""),
                         palette.get("ACCENT", ""),
                         cta_bg,
                         defaults.get("ACCENT", ""))
    border        = pick(cl.get("divisor", ""),
                         palette.get("BORDER", ""),
                         defaults.get("BORDER", ""))
    badge_bg      = pick(cl.get("alert_color", ""),
                         palette.get("BADGE_BG", ""),
                         accent,
                         defaults.get("BADGE_BG", ""))
    badge_text    = pick(cl.get("badge_text", ""),
                         palette.get("BADGE_TEXT", ""),
                         defaults.get("BADGE_TEXT", ""),
                         _BADGE_TEXT_DEFAULT)
    shadow        = pick(defaults.get("SHADOW", ""), _SHADOW_DEFAULT)
    highlight     = pick(palette.get("HIGHLIGHT_BURST", ""),
                         defaults.get("HIGHLIGHT_BURST", ""),
                         accent)

    return {
        "BG_PRIMARY":      bg_primary,
        "BG_SECONDARY":    bg_secondary,
        "TEXT_PRIMARY":    text_primary,
        "TEXT_MUTED":      text_muted,
        "ACCENT":          accent,
        "CTA_BG":          cta_bg,
        "CTA_TEXT":        cta_text,
        "BORDER":          border,
        "BADGE_BG":        badge_bg,
        "BADGE_TEXT":      badge_text,
        "SHADOW":          shadow,
        "HIGHLIGHT_BURST": highlight,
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


# ---------------------------------------------------------------------------
# Phase 9.6-01: ANTI-PATTERNS block (anti-AI-look initiative)
# Source: /tmp/designer-research-2026-05-08.md — practitioner anti-AI
# directives (miraflow.ai, promptaa.com) + CONTEXT lock-in.
# ---------------------------------------------------------------------------
_ANTI_PATTERNS_TEXT = (
    "ANTI-PATTERNS: Avoid: rounded corners on all elements (Figma mockup look), "
    "pastel colors, generic motivational-poster lighting, perfect symmetry, "
    "watermarks, footer bars."
)


def _render_narrative_paragraph(hero_scene: str) -> str:
    """Phase 9.6-01: Google-canonical narrative paragraph opener.

    When ``hero_scene`` (resolved from design_entry.visual_concept.scene_description
    or fmt.frontmatter.default_hero) is non-empty, returns it as a single
    paragraph terminated by a period — the prompt's first anchor before
    FORMAT header / template / OVERRIDE.

    Empty scene → empty string → caller skips emitting a narrative section.

    Plan 9.6-05 will enrich the narrative via design-writer agent emitting
    camera/aperture/ISO/anti-AI directives directly inside scene_description.
    This builder stays minimal & deterministic.
    """
    s = (hero_scene or "").strip()
    if not s:
        return ""
    if not s.endswith((".", "!", "?")):
        s = s + "."
    return s


def _build_override_block(*, copy_entry: dict, design_entry: dict) -> str:
    """OVERRIDE section — Phase 9.6-01 moves it to BOTTOM (inverts Phase 8.7
    RC-3 top-placement).

    Operator-locked HEADLINE / CTA / palette / typography + new ANTI-PATTERNS
    block. Recency-weighted: living at the prompt tail anchors the model on
    the locks AFTER it has read narrative + format spec.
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
        "=== OVERRIDE (these values take priority over any defaults above) ===",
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
        f"  Palette (use these exact hex values, ignore any palette above): {palette}",
        f"  Typography: {typography}",
        "",
        _ANTI_PATTERNS_TEXT,
        "=== END OVERRIDE ===",
    ])
    return "\n".join(lines)


def build_prompt(
    *,
    criativo: dict[str, Any],
    copy_entry: dict[str, Any],
    design_entry: dict[str, Any],
    fmt: Format,
    briefing: dict[str, Any] | None = None,
    ws: Path | None = None,
    trace_id: str | None = None,
    reference_images: list[dict[str, str]] | None = None,
    text_lock_confirmed: dict[str, str] | None = None,
) -> str:
    """Return the final prompt text for one image.

    Output structure (Phase 9.6-01 ordering — Google-canonical):
      1. NARRATIVE PARAGRAPH (when hero_scene resolves non-empty) ← TOP
      2. FORMAT header (id, name, aspect_ratio, pixels)
      3. Rendered template (all {VARIABLES} substituted from vars_dict)
      4. OVERRIDE block (COPY LOCK + DESIGN LOCK + ANTI-PATTERNS) ← BOTTOM

    Inverts Phase 8.7 RC-3 (which kept OVERRIDE at TOP). The narrative-first
    layout matches Google Developers Blog canonical guidance and the OVERRIDE
    at the tail is recency-weighted by the model.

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
    # Phase 8.8-02: merge 12-role color taxonomy. design_lock wins over
    # fmt.template_color_defaults (operator > format author). Color vars are
    # ADDITIVE under the canonical 17 vars — when a name collides (e.g. the
    # historical {CTA_TEXT} that maps to the copy CTA STRING in some legacy
    # F121-style templates), the copy/briefing-derived value wins to preserve
    # Phase 8.7-02 back-compat. Plan 08.8-01 SUMMARY documents this collision
    # and chose the "sensible fallback" merge order (canonical vars > color).
    # Phase 9.3: extract hook from copy_entry (set by upstream copy/iniciar
    # pipeline). When absent, palette resolution is bypassed → Phase 8.8
    # cascade preserved.
    hook = copy_entry.get("hook") if isinstance(copy_entry, dict) else None
    color_vars = _build_color_vars(design_entry=design_entry, fmt=fmt, hook=hook)
    vars_dict = {**color_vars, **vars_dict}

    # Phase 9.5 hotfix: pass through ALL template_color_defaults keys, even
    # those outside the 12-role canonical taxonomy (e.g. BG_PRIMARY_2,
    # ACCENT_2..7, BRAND_PRODUCT_VISUAL). The canonical _build_color_vars
    # only emits the 12 standard roles; format authors who declare extra
    # numbered/bespoke color slots in template_color_defaults expect them
    # to surface in the rendered prompt. Canonical roles already merged
    # above win — extras are additive last-resort fallbacks.
    color_defaults_raw = (fmt.frontmatter or {}).get("template_color_defaults") or {}
    if isinstance(color_defaults_raw, dict):
        for k, v in color_defaults_raw.items():
            if k not in vars_dict or not vars_dict.get(k):
                vars_dict[k] = "" if v is None else str(v)

    # Phase 9.5 hotfix (closes 9.4-04 wiring gap for routed formats):
    # honour ``template_text_defaults`` from format frontmatter so format
    # authors can declare canonical fallback values for bespoke text vars
    # (HEADLINE_WORKFLOW, BEFORE_METRIC, OPEN_LOOP_TEXT, etc.) that aren't
    # part of the 17-variable canonical contract. Operator/copy-derived
    # values still win — text_defaults are LAST-resort fallbacks. Each
    # value is coerced to str defensively. Empty/missing block → no-op.
    text_defaults_raw = (fmt.frontmatter or {}).get("template_text_defaults") or {}
    if isinstance(text_defaults_raw, dict):
        for k, v in text_defaults_raw.items():
            if k not in vars_dict or not vars_dict.get(k):
                vars_dict[k] = "" if v is None else str(v)

    # Phase 9.4: HERO_SCENE cascade — design_entry.visual_concept >
    # fmt.frontmatter.default_hero > empty (post-render guard surfaces if used).
    # Plan 09.4-03: pass ws/trace_id to surface fallback audit events.
    hero_scene_raw = _resolve_hero_scene(
        design_entry=design_entry, fmt=fmt, ws=ws, trace_id=trace_id,
    )
    # Plan 09.4-03 fix: hero_scene strings may themselves embed canonical
    # template variables (e.g. default_hero captured pre-migration contains
    # `{PRODUCT_HERO_VISUAL}`). Substitute those nested placeholders BEFORE
    # the outer format_map pass so the rendered prompt has zero unresolved
    # tokens. We do tolerant per-placeholder substitution (only keys present
    # in vars_dict) — leftover unknown tokens propagate to the outer guard.
    if hero_scene_raw and "{" in hero_scene_raw:
        def _sub(match: "re.Match") -> str:
            name = match.group(1)
            val = vars_dict.get(name)
            return val if isinstance(val, str) and val else match.group(0)
        hero_scene_raw = _PLACEHOLDER_RE.sub(_sub, hero_scene_raw)
    vars_dict["HERO_SCENE"] = hero_scene_raw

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

    # Phase 9.6-01: narrative paragraph rendered from the same hero_scene
    # that already feeds {HERO_SCENE}. Empty scene → no narrative section
    # (output starts with FORMAT header — Phase 8.7 back-compat path).
    narrative = _render_narrative_paragraph(vars_dict.get("HERO_SCENE", ""))

    # Phase 9.6-02: caption refs (if any) inside the same narrative head so
    # the model binds each input image to its semantic role before reading
    # the format spec.
    refs_caption = _render_reference_captions(reference_images)

    # Phase 9.6-03: text-lock directives — confirmed PT-BR strings injected
    # as `Render the text "..." exactly as written.` lines. Caller (typically
    # build_prompts.py wiring copy_lock_confirmer output) hands in a flat
    # role→string map; builder is pure.
    text_directives = _render_text_lock_directives(text_lock_confirmed)

    narrative_pieces = [p for p in (narrative, refs_caption, text_directives) if p]
    narrative_section = ("\n\n".join(narrative_pieces) + "\n\n") if narrative_pieces else ""

    prompt = (
        narrative_section
        + header
        + "\n"
        + rendered_template
        + "\n\n"
        + override_block
    )

    # Final guard — zero {VARIABLE} raw, no exceptions.
    _validate_no_raw_placeholders(prompt)

    return prompt


# ---------------------------------------------------------------------------
# Phase 9.2 — reference image injection (Plan 09.2-01)
# ---------------------------------------------------------------------------

# Allowed extensions for reference images (Nano Banana Pro accepts these).
_REFERENCE_IMAGE_EXTS: frozenset[str] = frozenset({".png", ".jpg", ".jpeg", ".webp"})

# Phase 9.2: legacy foto_referencia/fotos_referencia kept the conservative
# cap of 4 — preserved for back-compat with the Phase 9.2 sidecar tests.
_REFERENCE_IMAGE_MAX: int = 4

# Phase 9.6-02: NB2 documented per-call ceiling for reference images is 14.
_REFERENCE_IMAGE_MAX_V2: int = 14

# Phase 9.6-02: canonical role taxonomy. Closed enum — unknown role raises
# PromptBuildError so operator typos surface immediately.
_REFERENCE_ROLES: frozenset[str] = frozenset({
    "product",
    "brand_style",
    "talent",
    "lifestyle_context",
    "competitor_anchor",
})

# Phase 9.6-02: relative locations the auto-discovery walker scans, by role.
# Walked relative to ``project_root`` with ``produto.slug`` (or slugified
# ``produto.nome``) plugged in.
_AUTO_DISCOVERY_RULES: tuple[tuple[str, str], ...] = (
    # (role, relative-folder-template)
    ("product", "brand/{slug}"),
    ("brand_style", "briefing/meta-ads/criativos-drive/{slug}"),
)


def _slugify_produto(produto: dict[str, Any]) -> str:
    """Phase 9.6-02: derive a folder slug from produto.slug or produto.nome.

    Slug rules: lowercased, ASCII-fold the obvious diacritics we use in
    PT-BR product names (Ô/ô/é/í/ç/ã/etc.), spaces → hyphens, drop other
    non [a-z0-9-] chars. Empty → "".
    """
    raw = produto.get("slug") or produto.get("nome") or ""
    if not isinstance(raw, str):
        return ""
    s = raw.strip().lower()
    folds = str.maketrans({
        "á": "a", "à": "a", "â": "a", "ã": "a",
        "é": "e", "ê": "e",
        "í": "i",
        "ó": "o", "ô": "o", "õ": "o",
        "ú": "u",
        "ç": "c",
    })
    s = s.translate(folds)
    out_chars: list[str] = []
    for ch in s:
        if ch.isalnum():
            out_chars.append(ch)
        elif ch in (" ", "_", "-"):
            out_chars.append("-")
    slug = "".join(out_chars)
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug.strip("-")


def extract_reference_images_v2(
    briefing: dict[str, Any],
    *,
    project_root: Path,
) -> list[dict[str, str]]:
    """Phase 9.6-02 v2 reference resolver — returns role-tagged entries.

    Sources merged (in this order, dedup by resolved absolute path; the
    LATER entry in the merged list wins on conflict so manual overrides
    auto-discovery):

    1. Auto-discovery from ``brand/<slug>/*.{png,jpg,jpeg,webp}`` →
       role=``product``.
    2. Auto-discovery from ``briefing/meta-ads/criativos-drive/<slug>/*.*``
       → role=``brand_style``.
    3. Manual ``produto.referencias_visuais`` entries (operator-curated).

    Cap: 14 entries (NB2 limit). Exceeded → PromptBuildError.

    Each entry is ``{"path": <absolute path string>, "role": <role>}`` so
    callers (build_prompt captioning, sidecar serializer) can stay typed
    without re-resolving.

    Returns ``[]`` when neither schema field nor auto-discovery finds
    anything — back-compat default.
    """
    produto = briefing.get("produto") or {}
    if not isinstance(produto, dict):
        return []

    slug = _slugify_produto(produto)

    # Step 1+2: auto-discovery walks. Skip silently when the folder doesn't
    # exist (operator hasn't curated brand assets yet — back-compat).
    auto: list[dict[str, str]] = []
    if slug:
        for role, tmpl in _AUTO_DISCOVERY_RULES:
            folder = (project_root / tmpl.format(slug=slug)).resolve()
            if not folder.is_dir():
                continue
            for child in sorted(folder.iterdir()):
                if not child.is_file():
                    continue
                if child.suffix.lower() not in _REFERENCE_IMAGE_EXTS:
                    continue
                auto.append({"path": str(child.resolve()), "role": role})

    # Step 3: manual entries. Validate shape + role enum + path traversal +
    # extension + existence (mirror Phase 9.2 contract).
    manual_raw = produto.get("referencias_visuais") or []
    manual: list[dict[str, str]] = []
    if manual_raw:
        if not isinstance(manual_raw, list):
            raise PromptBuildError(
                "produto.referencias_visuais must be a list of {path, role} entries"
            )
        for i, entry in enumerate(manual_raw):
            if not isinstance(entry, dict):
                raise PromptBuildError(
                    f"produto.referencias_visuais[{i}] must be a dict with "
                    f"keys path+role, got {type(entry).__name__}"
                )
            rel_path = entry.get("path")
            role = entry.get("role")
            if not isinstance(rel_path, str) or not rel_path:
                raise PromptBuildError(
                    f"produto.referencias_visuais[{i}].path must be a non-empty string"
                )
            if role not in _REFERENCE_ROLES:
                raise PromptBuildError(
                    f"produto.referencias_visuais[{i}].role={role!r} not in "
                    f"{sorted(_REFERENCE_ROLES)}"
                )
            assert_valid_relative_path(rel_path)
            ext = Path(rel_path).suffix.lower()
            if ext not in _REFERENCE_IMAGE_EXTS:
                raise PromptBuildError(
                    f"produto.referencias_visuais[{i}] extension {ext!r} "
                    f"not in {sorted(_REFERENCE_IMAGE_EXTS)}"
                )
            abs_path = (project_root / rel_path).resolve()
            if not abs_path.exists():
                raise PromptBuildError(
                    f"produto.referencias_visuais[{i}] {rel_path!r}: "
                    f"not found on disk at {abs_path}"
                )
            manual.append({"path": str(abs_path), "role": role})

    # Merge auto then manual. Dedup by resolved absolute path; manual wins
    # on collision (operator override beats auto-discovery).
    merged: dict[str, dict[str, str]] = {}
    for ent in auto:
        merged[ent["path"]] = ent
    for ent in manual:
        merged[ent["path"]] = ent  # overrides auto on duplicate path

    if len(merged) > _REFERENCE_IMAGE_MAX_V2:
        raise PromptBuildError(
            f"reference image cap: max {_REFERENCE_IMAGE_MAX_V2} entries "
            f"(NB2 limit), got {len(merged)}"
        )

    return list(merged.values())


# ---------------------------------------------------------------------------
# Phase 9.6-02: caption refs in the narrative paragraph emitted by Phase 9.6-01
# ---------------------------------------------------------------------------
_ROLE_CAPTION_LABELS: dict[str, str] = {
    "product": "PRODUCT REFERENCE",
    "brand_style": "STYLE REFERENCE",
    "talent": "TALENT REFERENCE",
    "lifestyle_context": "LIFESTYLE REFERENCE",
    "competitor_anchor": "COMPETITOR REFERENCE",
}


def _render_text_lock_directives(
    confirmed: dict[str, str] | None,
) -> str:
    """Phase 9.6-03: render `Render the text "<v>" exactly as written.` lines.

    ``confirmed`` is a flat str→str map of copy-role → diacritic-confirmed
    string (typically headline / cta_button / sub_headline / body). Empty
    or None map → empty output. Roles are emitted in dict-insertion order
    so the operator can prioritize visually.
    """
    if not confirmed:
        return ""
    lines: list[str] = []
    for _role, value in confirmed.items():
        if not isinstance(value, str) or not value:
            continue
        lines.append(f'Render the text "{value}" exactly as written.')
    return "\n".join(lines)


def _render_reference_captions(refs: list[dict[str, str]] | None) -> str:
    """Phase 9.6-02: render the captioning paragraph that the model parses to
    bind each input image to its semantic role.

    Output format (verbatim Google DeepMind multi-image guidance):

      PRODUCT REFERENCE: bottle in image 1.
      STYLE REFERENCE: lighting/mood from image 2.
      LIFESTYLE REFERENCE: body language from image 3.

    Returns empty string when no refs — narrative emits nothing.
    """
    if not refs:
        return ""
    lines: list[str] = []
    for i, ref in enumerate(refs, start=1):
        role = ref.get("role", "")
        label = _ROLE_CAPTION_LABELS.get(role, "REFERENCE")
        lines.append(f"{label}: see image {i}.")
    return "\n".join(lines)


def extract_reference_images(
    briefing: dict[str, Any],
    *,
    project_root: Path,
    ws: Path | None = None,
    trace_id: str | None = None,
) -> list[Path]:
    """Resolve briefing.produto.foto[s]_referencia into absolute Path objects.

    Contract:
    - ``foto_referencia`` (str) is shorthand for one-element ``fotos_referencia``.
    - Both keys present simultaneously → :class:`PromptBuildError`.
    - Each path passes :func:`lib.conventions.assert_valid_relative_path`
      (D-040 traversal protection).
    - Extension must be one of png/jpg/jpeg/webp (case-insensitive).
    - File must exist on disk under ``project_root``.
    - Max 4 entries (Nano Banana Pro cap).
    - When ``ws`` is supplied, emits one ``reference_images_extracted``
      audit-event on the ``foundation`` log channel with ``{count, paths}``.

    Returns: list of resolved absolute Path objects (order-preserving). Empty
    list when no reference fields are present — back-compat default.
    """
    produto = briefing.get("produto") or {}
    if not isinstance(produto, dict):
        return []

    singular = produto.get("foto_referencia")
    plural = produto.get("fotos_referencia")

    if singular is not None and plural is not None:
        raise PromptBuildError(
            "produto.foto_referencia and produto.fotos_referencia cannot coexist"
        )

    raw_paths: list[str]
    if singular is not None:
        if not isinstance(singular, str):
            raise PromptBuildError(
                f"produto.foto_referencia must be a string, got {type(singular).__name__}"
            )
        raw_paths = [singular]
    elif plural is not None:
        if not isinstance(plural, list) or not all(isinstance(p, str) for p in plural):
            raise PromptBuildError(
                "produto.fotos_referencia must be a list of strings"
            )
        raw_paths = list(plural)
    else:
        return []

    if len(raw_paths) > _REFERENCE_IMAGE_MAX:
        raise PromptBuildError(
            f"reference image cap: max {_REFERENCE_IMAGE_MAX} entries, "
            f"got {len(raw_paths)}"
        )

    resolved: list[Path] = []
    for rel in raw_paths:
        # D-040 path traversal guard. Raises ConventionViolation on absolute /
        # parent-traversing paths.
        assert_valid_relative_path(rel)

        ext = Path(rel).suffix.lower()
        if ext not in _REFERENCE_IMAGE_EXTS:
            raise PromptBuildError(
                f"reference image {rel!r}: extension {ext!r} not in "
                f"{sorted(_REFERENCE_IMAGE_EXTS)}"
            )

        abs_path = (project_root / rel).resolve()
        if not abs_path.exists():
            raise PromptBuildError(
                f"reference image {rel!r}: not found on disk at {abs_path}"
            )
        resolved.append(abs_path)

    if ws is not None:
        from .logger import log_event

        log_event(
            ws,
            phase="foundation",
            event="reference_images_extracted",
            trace_id=trace_id,
            count=len(resolved),
            paths=[str(p) for p in resolved],
        )

    return resolved
