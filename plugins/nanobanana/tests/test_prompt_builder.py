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
# Test 5 — OVERRIDE block precedes FORMAT header (RC-3 fix — locks at top)
# ---------------------------------------------------------------------------
def test_build_prompt_locks_appear_at_top_not_bottom():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_creatina_inputs())
    override_idx = out.index("OVERRIDE")
    format_idx = out.index("FORMAT:")
    assert override_idx < format_idx, (
        "OVERRIDE block must precede FORMAT header — RC-3 fix violated"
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
    # Both hexes appear in the OVERRIDE block at the top — split the prompt
    # at "FORMAT:" and assert the locks live before that boundary.
    head = out.split("FORMAT:", 1)[0]
    assert "#1E3A8A" in head
    assert "#F59E0B" in head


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
