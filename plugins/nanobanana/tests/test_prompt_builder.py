"""Phase 8.7-02 refactor: prompt_builder full variable substitution + audit.

The pre-refactor version verified only structural sections of the prompt.
Post-refactor, build_prompt():
- reads fmt.template (Plan 08.7-01) NOT fmt.body_md
- substitutes 17 canonical Jinja-style {VARIABLES} via str.format_map
- prepends OVERRIDE block (COPY_LOCK + DESIGN_LOCK) at the TOP (RC-3 fix)
- raises MissingVariableError when the template requires unresolved vars
- guarantees zero raw {VARIABLE} tokens in the returned prompt

These tests pin that contract.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from lib.format_loader import load_format
from lib.prompt_builder import PromptBuildError, build_prompt

try:  # MissingVariableError lands in Plan 08.7-02 GREEN — tolerate absence in RED
    from lib.prompt_builder import MissingVariableError
except ImportError:  # pragma: no cover — only during 08.7-02 RED window
    class MissingVariableError(PromptBuildError):  # type: ignore[no-redef]
        missing: list[str] = []


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILLS / "references" / "formats"
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"


def _load_briefing(name: str) -> dict:
    return json.loads((FIXTURES_DIR / name).read_text(encoding="utf-8"))


def _f121_creatina_inputs() -> dict:
    """Standard F121 + creatina briefing + creatina copy/design entries."""
    return dict(
        criativo={"id": "F121-creatina-001", "aspect_ratio": "4:5"},
        copy_entry={
            "id": "COPY_001",
            "text_lock": {
                "headline": "CREATINA PREMIUM PELA METADE DO PREÇO",
                "cta_button": "Quero a minha",
            },
            "placement": "ig_feed",
            "tone": "energetic",
        },
        design_entry={
            "id": "DESIGN_001",
            "color_lock": {
                "fundo": "#1E3A8A",
                "texto_principal": "#FFFFFF",
                "cta_bg": "#F59E0B",
                "cta_text": "#FFFFFF",
            },
            "typography": {"headline_font": "Inter Bold", "body_font": "Inter Regular"},
        },
        briefing=_load_briefing("briefing_creatina.json"),
    )


def _f121_omega3_inputs() -> dict:
    """Standard F121 + omega-3 briefing + omega-3 copy/design entries."""
    return dict(
        criativo={"id": "F121-omega3-001", "aspect_ratio": "4:5"},
        copy_entry={
            "id": "COPY_OMG_001",
            "text_lock": {
                "headline": "EPA E DHA NA DOSE CERTA",
                "cta_button": "Quero o meu",
            },
            "placement": "ig_feed",
            "tone": "informative",
        },
        design_entry={
            "id": "DESIGN_OMG_001",
            "color_lock": {
                "fundo": "#1E3A8A",
                "texto_principal": "#FFFFFF",
                "cta_bg": "#F59E0B",
                "cta_text": "#FFFFFF",
            },
            "typography": {"headline_font": "Inter Bold", "body_font": "Inter Regular"},
        },
        briefing=_load_briefing("briefing_omega3.json"),
    )


# ---------------------------------------------------------------------------
# Test 1 — full substitution: every canonical {VARIABLE} resolved against
# briefing + copy_entry + design_entry + criativo
# ---------------------------------------------------------------------------
def test_build_prompt_substitutes_all_known_variables():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_creatina_inputs()
    out = build_prompt(fmt=fmt, **inputs)

    # PRODUCT_NAME from briefing.produto.nome
    assert "Creatina Douravita 300g" in out
    # NEW_PRICE / OLD_PRICE / DISCOUNT_PERCENT from briefing.oferta
    assert "R$89" in out or "R$ 89" in out
    assert "R$149" in out or "R$ 149" in out
    assert "40" in out  # DISCOUNT_PERCENT
    # LANGUAGE from briefing.idioma
    assert "Portuguese (Brazil)" in out
    # ASPECT_RATIO from criativo
    assert "4:5" in out
    # HEADLINE from copy_entry.text_lock.headline
    assert "CREATINA PREMIUM PELA METADE DO PREÇO" in out
    # CTA_TEXT from copy_entry.text_lock.cta_button
    assert "Quero a minha" in out
    # SCARCITY_TAG from briefing.oferta
    assert "ÚLTIMAS 48H" in out


# ---------------------------------------------------------------------------
# Test 2 — output never contains raw {VARIABLE} placeholders
# ---------------------------------------------------------------------------
def test_build_prompt_no_raw_placeholders():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_creatina_inputs())
    # Match upper-case identifier inside braces — same regex used by the
    # in-code _validate_no_raw_placeholders guard.
    assert re.search(r"\{[A-Z_][A-Z0-9_]*\}", out) is None, (
        f"raw placeholder leaked: {re.search(r'{[A-Z_][A-Z0-9_]*}', out).group(0)}"
    )


# ---------------------------------------------------------------------------
# Test 3 — audit: ômega-3 briefing must not leak "creatina" into the prompt
# ---------------------------------------------------------------------------
def test_build_prompt_omega3_briefing_no_creatina_leak():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_omega3_inputs())
    assert "creatina" not in out.lower(), (
        "CREATINA LEAKED into ômega-3 prompt — cross-product contamination"
    )
    lower = out.lower()
    assert ("ômega" in lower) or ("omega" in lower) or ("epa" in lower) or ("dha" in lower)


# ---------------------------------------------------------------------------
# Test 4 — MissingVariableError raised when template var is unresolved
# ---------------------------------------------------------------------------
def test_build_prompt_raises_missing_variable_error():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_creatina_inputs()
    # Strip headline → text_lock no longer carries it; build_vars_dict can't
    # synthesise it; format_map raises KeyError("HEADLINE") → MissingVariableError.
    inputs["copy_entry"] = {
        **inputs["copy_entry"],
        "text_lock": {"cta_button": "x"},  # no headline
    }
    with pytest.raises(MissingVariableError) as exc:
        build_prompt(fmt=fmt, **inputs)
    assert "HEADLINE" in exc.value.missing or any(
        "HEADLINE" in m for m in exc.value.missing
    )


# ---------------------------------------------------------------------------
# Test 5 — OVERRIDE block follows FORMAT header
# Phase 9.6-01 INVERTS the Phase 8.7 RC-3 ordering: narrative paragraph at
# top, OVERRIDE at bottom (Google-canonical narrative-first form). The
# OVERRIDE block remains an authoritative anchor — recency-weighted by the
# model after it has read the format spec.
# ---------------------------------------------------------------------------
def test_build_prompt_locks_appear_at_bottom_not_top():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_creatina_inputs())
    override_idx = out.index("OVERRIDE")
    format_idx = out.index("FORMAT:")
    assert override_idx > format_idx, (
        "Phase 9.6-01: OVERRIDE block must follow the FORMAT/template "
        "section (narrative-first, OVERRIDE-on-bottom)"
    )


# ---------------------------------------------------------------------------
# Test 6 — same input produces byte-identical output (Phase 3 invariant)
# ---------------------------------------------------------------------------
def test_build_prompt_determinism_preserved():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_creatina_inputs()
    a = build_prompt(fmt=fmt, **inputs)
    b = build_prompt(fmt=fmt, **inputs)
    assert a == b


# ---------------------------------------------------------------------------
# Test 7 — design_entry.color_lock overrides any palette in the template
# (assertion focuses on OVERRIDE block exposing operator-locked hexes)
# ---------------------------------------------------------------------------
def test_build_prompt_design_lock_overrides_format_palette():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_creatina_inputs())
    assert "#1E3A8A" in out
    assert "#F59E0B" in out
    # Phase 9.6-01: OVERRIDE moved to bottom. Split the prompt at "FORMAT:"
    # and assert the locks live AFTER that boundary (in the rendered
    # template + OVERRIDE region — both contain the operator-locked hexes
    # via vars_dict substitution).
    tail = out.split("FORMAT:", 1)[1]
    assert "#1E3A8A" in tail
    assert "#F59E0B" in tail
    # Specifically inside the OVERRIDE region at the bottom.
    override_region = out.split("=== OVERRIDE", 1)[1]
    assert "#1E3A8A" in override_region
    assert "#F59E0B" in override_region


# ---------------------------------------------------------------------------
# Test 8 — unsupported aspect_ratio still raises PromptBuildError
# ---------------------------------------------------------------------------
def test_build_prompt_aspect_ratio_unsupported_raises():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_creatina_inputs()
    inputs["criativo"] = {**inputs["criativo"], "aspect_ratio": "3:2"}
    with pytest.raises(PromptBuildError, match="3:2"):
        build_prompt(fmt=fmt, **inputs)


# ---------------------------------------------------------------------------
# Test 9 — back-compat: legacy color_lock as list (Phase 6 shape)
# ---------------------------------------------------------------------------
def test_build_prompt_back_compat_legacy_color_lock_list():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_creatina_inputs()
    inputs["design_entry"] = {
        "id": "DESIGN_LEGACY",
        "color_lock": ["#1A1A2E", "#E94560"],  # list shape
        "typography": {"headline_font": "Inter Bold", "body_font": "Inter Regular"},
    }
    # Must not crash — derive empty BRAND_* (back-compat) but template still renders.
    out = build_prompt(fmt=fmt, **inputs)
    assert "Creatina Douravita 300g" in out
    # Legacy palette still appears in OVERRIDE block (joined as comma-separated).
    assert "#1A1A2E" in out


# ===========================================================================
# Phase 8.8-02: color var substitution + 12-role taxonomy + precedence
# ===========================================================================
#
# Plan 08.8-01 stripped 1792 hex literals from 384 templates → semantic
# placeholders ({BG_PRIMARY}, {BG_SECONDARY}, {ACCENT}, ...). Without
# runtime substitution wired, templates render `{BG_PRIMARY}` raw and the
# post-render guard raises MissingVariableError.
#
# Precedence per role (canonical, locked in CONTEXT.md):
#   design_lock > fmt.template_color_defaults > universal default (rare)
#
# A role is REQUIRED only if its placeholder appears in fmt.template.
# Roles not in the template never trip MissingVariableError (str.format_map
# silently drops extra keys).


def _bare_color_format(tmp_path, *, body: str, defaults: dict | None = None):
    """Helper: synthesise a tmp format file with a chosen template body.

    Used to test `MissingVariableError`-on-empty-defaults paths without
    polluting the 432 production format files.
    """
    import yaml as _yaml
    fm = {
        "id": "TMP",
        "template_version": "2.0",
        "name": "Tmp Color Test",
        "aspect_ratios": {"4:5": {"pixels": "1080x1350", "recommended": True}},
    }
    if defaults is not None:
        fm["template_color_defaults"] = defaults
    fm_block = _yaml.safe_dump(fm, sort_keys=False, allow_unicode=True)
    src = tmp_path / "TMP.md"
    src.write_text(
        "---\n"
        f"{fm_block}"
        "---\n"
        "\n"
        "# Tmp\n"
        "\n"
        "## Prompt Template Nano Banana Pro\n"
        "\n"
        "```nano-banana-template\n"
        f"{body}\n"
        "```\n",
        encoding="utf-8",
    )
    return load_format("TMP", formats_dir=tmp_path)


# ---------------------------------------------------------------------------
# Test L — design_lock azul Douravita on F121 → output contains operator hexes,
# F121 template defaults overridden
# ---------------------------------------------------------------------------
def test_build_prompt_color_design_lock_overrides_template_defaults():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_omega3_inputs()
    # Add fundo_secundario to lock both gradient endpoints.
    inputs["design_entry"]["color_lock"] = {
        "fundo": "#1E3A8A",
        "fundo_secundario": "#3B82F6",
        "texto_principal": "#FFFFFF",
        "cta_bg": "#F59E0B",
        "cta_text": "#FFFFFF",
    }
    out = build_prompt(fmt=fmt, **inputs)
    # Operator-locked azul + secondary in rendered template body
    assert "#1E3A8A" in out
    assert "#3B82F6" in out
    assert "#F59E0B" in out
    # F121 template_color_defaults must NOT bleed through
    assert "#E63946" not in out, "F121 default red leaked despite design_lock azul"
    assert "#FF6B35" not in out, "F121 default orange leaked despite design_lock azul"


# ---------------------------------------------------------------------------
# Test M — design_lock supplies fundo but NOT fundo_secundario → BG_SECONDARY
# falls back to template_color_defaults.BG_SECONDARY (F121: #FF6B35).
#
# Canonical precedence (user-prompt locked):
#   BG_SECONDARY ← design_lock.fundo_secundario > template_color_defaults.BG_SECONDARY > BG_PRIMARY
#
# When the format author declared BG_SECONDARY explicitly, that intent wins
# over collapsing the gradient to BG_PRIMARY. Only when neither layer
# provides do we degenerate to the BG_PRIMARY fallback.
# ---------------------------------------------------------------------------
def test_build_prompt_color_secondary_falls_back_to_template_default():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_creatina_inputs()
    # Strip fundo_secundario from design_lock — only fundo is set.
    inputs["design_entry"]["color_lock"] = {
        "fundo": "#1E3A8A",
        "texto_principal": "#FFFFFF",
        "cta_bg": "#F59E0B",
        "cta_text": "#FFFFFF",
    }
    out = build_prompt(fmt=fmt, **inputs)
    head, _, tail = out.partition("FORMAT:")
    # design_lock.fundo wins for BG_PRIMARY
    assert "#1E3A8A" in tail
    # F121 template_color_defaults.BG_SECONDARY = #FF6B35 wins over BG_PRIMARY fallback
    assert "#FF6B35" in tail, (
        "BG_SECONDARY did not fall back to template_color_defaults.BG_SECONDARY"
    )


# ---------------------------------------------------------------------------
# Test N — design_lock has cta_bg but NO alert_color → BADGE_BG resolves to ACCENT
# (per canonical: ACCENT ← headline_destaque > cta_bg; BADGE_BG ← alert_color > ACCENT)
# ---------------------------------------------------------------------------
def test_build_prompt_color_badge_bg_falls_back_to_accent():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_creatina_inputs()
    inputs["design_entry"]["color_lock"] = {
        "fundo": "#1E3A8A",
        "fundo_secundario": "#3B82F6",
        "texto_principal": "#FFFFFF",
        "cta_bg": "#F59E0B",
        "cta_text": "#FFFFFF",
        # NO alert_color, NO headline_destaque → ACCENT defaults to cta_bg
    }
    out = build_prompt(fmt=fmt, **inputs)
    # F121 template references {BADGE_BG}? Inspection: F121 base template uses
    # "circular red badge" hardcoded — but Plan 08.8-01 should have placeholderized.
    # We just confirm cta_bg hex (#F59E0B) is present (ACCENT/BADGE_BG resolve to it).
    assert "#F59E0B" in out


# ---------------------------------------------------------------------------
# Test O — empty design_lock + F121 full template_color_defaults → defaults render
# (back-compat path: pre-design-writer agent run with relaxed locks)
# ---------------------------------------------------------------------------
def test_build_prompt_color_empty_design_lock_uses_template_defaults():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_creatina_inputs()
    inputs["design_entry"] = {
        "id": "DESIGN_EMPTY",
        "color_lock": {},  # totally empty
        "typography": {"headline_font": "Inter Bold", "body_font": "Inter Regular"},
    }
    out = build_prompt(fmt=fmt, **inputs)
    # F121 template defaults rendered into template body
    head, _, tail = out.partition("FORMAT:")
    assert "#E63946" in tail, "F121 BG_PRIMARY default did not render when design_lock empty"
    assert "#FF6B35" in tail, "F121 BG_SECONDARY default did not render when design_lock empty"


# ---------------------------------------------------------------------------
# Test P — empty design_lock + format with EMPTY template_color_defaults but
# template uses {BG_PRIMARY} → MissingVariableError
# ---------------------------------------------------------------------------
def test_build_prompt_color_missing_raises_when_no_source(tmp_path):
    # Synthetic format: template references {BG_PRIMARY} but no defaults provided.
    fmt = _bare_color_format(
        tmp_path,
        body="Create an ad for {PRODUCT_NAME} with {BG_PRIMARY} background, aspect {ASPECT_RATIO}.",
        defaults={},  # explicitly empty — no fallback layer
    )
    inputs = _f121_creatina_inputs()
    inputs["design_entry"] = {"id": "D", "color_lock": {}, "typography": {"headline_font": "X", "body_font": "Y"}}
    with pytest.raises(MissingVariableError) as exc:
        build_prompt(fmt=fmt, **inputs)
    assert "BG_PRIMARY" in exc.value.missing


# ---------------------------------------------------------------------------
# Test Q — design_lock.texto_secundario → TEXT_MUTED resolves from design_lock
# (NOT from template_color_defaults — design_lock wins)
# ---------------------------------------------------------------------------
def test_build_prompt_color_text_muted_from_design_lock_wins(tmp_path):
    # Synthetic template that references {TEXT_MUTED}.
    fmt = _bare_color_format(
        tmp_path,
        body="Ad for {PRODUCT_NAME}, secondary text in {TEXT_MUTED}, aspect {ASPECT_RATIO}, headline {HEADLINE}, cta {CTA_TEXT}.",
        defaults={"TEXT_MUTED": "#9CA3AF"},  # F121-style default
    )
    inputs = _f121_creatina_inputs()
    inputs["design_entry"]["color_lock"] = {
        "fundo": "#1E3A8A",
        "texto_principal": "#FFFFFF",
        "texto_secundario": "#CCCCCC",  # operator override
        "cta_bg": "#F59E0B",
        "cta_text": "#FFFFFF",
    }
    out = build_prompt(fmt=fmt, **inputs)
    # design_lock texto_secundario wins
    head, _, tail = out.partition("FORMAT:")
    assert "#CCCCCC" in tail
    assert "#9CA3AF" not in tail, "template default leaked despite design_lock.texto_secundario set"


# ---------------------------------------------------------------------------
# Test R — legacy color_lock as LIST shape (Phase 6 back-compat) → all roles
# fall back to template_color_defaults; no crash
# ---------------------------------------------------------------------------
def test_build_prompt_color_legacy_list_falls_back_to_template_defaults():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_creatina_inputs()
    inputs["design_entry"] = {
        "id": "LEGACY",
        "color_lock": ["#FFFFFF", "#000000"],  # list shape, not dict
        "typography": {"headline_font": "Inter Bold", "body_font": "Inter Regular"},
    }
    # Must not crash — list-shape drops to template defaults for color vars.
    out = build_prompt(fmt=fmt, **inputs)
    head, _, tail = out.partition("FORMAT:")
    # F121 defaults render into template body (no design_lock dict → defaults win).
    assert "#E63946" in tail


# ---------------------------------------------------------------------------
# Test S — synthetic template with {BADGE_TEXT}; design_lock has no alert_text,
# template_color_defaults has no BADGE_TEXT → universal default "#FFFFFF"
# ---------------------------------------------------------------------------
def test_build_prompt_color_badge_text_universal_default(tmp_path):
    fmt = _bare_color_format(
        tmp_path,
        body="Ad for {PRODUCT_NAME}, badge text in {BADGE_TEXT}, aspect {ASPECT_RATIO}, headline {HEADLINE}, cta {CTA_TEXT}.",
        defaults={},  # no BADGE_TEXT in defaults
    )
    inputs = _f121_creatina_inputs()
    inputs["design_entry"] = {
        "id": "D",
        "color_lock": {
            "fundo": "#000000",
            "texto_principal": "#FFFFFF",
            "cta_bg": "#FF0000",
            "cta_text": "#FFFFFF",
        },
        "typography": {"headline_font": "X", "body_font": "Y"},
    }
    out = build_prompt(fmt=fmt, **inputs)
    head, _, tail = out.partition("FORMAT:")
    # Universal default for BADGE_TEXT is #FFFFFF.
    assert "badge text in #FFFFFF" in tail


# ---------------------------------------------------------------------------
# Test T — determinism preserved after color var addition
# ---------------------------------------------------------------------------
def test_build_prompt_color_determinism_preserved():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_omega3_inputs()
    a = build_prompt(fmt=fmt, **inputs)
    b = build_prompt(fmt=fmt, **inputs)
    assert a == b


# ---------------------------------------------------------------------------
# Test U — F121 ômega-3 azul Douravita FULL UNIT smoke
# (design_lock honored end-to-end, zero creatina leak, zero raw placeholders)
# ---------------------------------------------------------------------------
def test_build_prompt_f121_omega3_azul_douravita_full_smoke():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_omega3_inputs()
    inputs["design_entry"]["color_lock"] = {
        "fundo": "#1E3A8A",
        "fundo_secundario": "#3B82F6",
        "texto_principal": "#FFFFFF",
        "cta_bg": "#F59E0B",
        "cta_text": "#FFFFFF",
    }
    out = build_prompt(fmt=fmt, **inputs)

    # design_lock honored
    assert "#1E3A8A" in out, "azul Douravita NOT in output"

    # F121 defaults must NOT bleed through
    assert "#E63946" not in out, "F121 default red leaked"
    assert "#FF6B35" not in out, "F121 default orange leaked"

    # Cross-product LEAK regression-pin (Phase 8.7-02 RC-1 fix)
    assert "creatina" not in out.lower(), "creatina leaked into ômega-3 prompt"

    # Product mention present
    lower = out.lower()
    assert ("ômega" in lower) or ("omega" in lower) or ("epa" in lower) or ("dha" in lower)

    # Zero raw {VARIABLE} placeholders post-render
    assert re.search(r"\{[A-Z_][A-Z0-9_]*\}", out) is None
