"""Tests for lib.design_render - Plan 07-08 render helpers."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

_SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))


def _composition() -> dict:
    return {
        "layer_priority": ["product", "headline", "cta"],
        "product_position": "center",
        "headline_position": "top-center",
        "safe_top_px": 0,
        "safe_bottom_px": 0,
        "safe_left_px": 0,
        "safe_right_px": 0,
    }


def _entry(**overrides) -> dict:
    entry = {
        "id": "DESIGN_F121_curiosity-gap_COPY_001_ig_feed",
        "cell": {
            "formato": "F121",
            "hook": "curiosity-gap",
            "copy_id": "COPY_001",
            "funnel_stage": "bofu",
            "placement": "ig_feed",
            "aspect_ratio": "4:5",
        },
        "color_lock": {
            "fundo": "#FFFFFF",
            "texto_principal": "#111111",
            "cta_bg": "#E63946",
            "cta_text": "#FFFFFF",
        },
        "typography": {
            "headline": {
                "role": "primaria",
                "weight": "bold",
                "case": "uppercase",
                "size_relative": 0.12,
            },
            "cta_button": {
                "role": "primaria",
                "weight": "bold",
                "case": "uppercase",
                "size_relative": 0.06,
            },
        },
        "visual_anchors": ["produto central com halo leve"],
        "contrast_check": {
            "headline_vs_fundo": 19.5,
            "cta_text_vs_cta_bg": 5.4,
            "todos_passam": True,
            "nivel": "AA",
        },
        "rastreabilidade": {
            "paleta_origem": "produto.paleta.primaria",
            "tom_aplicado": "urgente-promocional",
            "hook_origem": "curiosity-gap",
            "racional": "CTA quente com contraste AA.",
        },
        "composition": _composition(),
        "aprovado": False,
        "manual_fallback": False,
    }
    for key, value in overrides.items():
        if isinstance(value, dict) and isinstance(entry.get(key), dict):
            entry[key].update(value)
        else:
            entry[key] = value
    return entry


def test_render_swatch_line_basic() -> None:
    from lib.design_render import render_swatch_line

    line = render_swatch_line("fundo", "#1A2B5C")
    assert "██" in line
    assert "#1A2B5C" in line
    assert "fundo" in line


def test_render_swatch_line_uppercase_hex() -> None:
    from lib.design_render import render_swatch_line

    assert "#1A2B5C" in render_swatch_line("fundo", "#1a2b5c")


def test_render_swatch_line_invalid_hex_raises() -> None:
    from lib.design_render import render_swatch_line

    with pytest.raises(ValueError):
        render_swatch_line("fundo", "red")


def test_render_ascii_layout_4_5_box_dims() -> None:
    from lib.design_render import render_ascii_layout

    out = render_ascii_layout(_composition(), "4:5")
    lines = out.splitlines()
    assert len(lines) >= 6
    assert lines[0].startswith("┌")
    assert any(line.startswith("│") for line in lines[1:-1])


def test_render_ascii_layout_9_16_box_taller_than_4_5() -> None:
    from lib.design_render import render_ascii_layout

    tall = render_ascii_layout(_composition(), "9:16").splitlines()
    feed = render_ascii_layout(_composition(), "4:5").splitlines()
    assert len(tall) > len(feed)


def test_render_ascii_layout_1_1_box_square() -> None:
    from lib.design_render import BOX_WIDTH, render_ascii_layout

    lines = render_ascii_layout(_composition(), "1:1").splitlines()
    # Terminal cells are taller than they are wide, so rows are roughly half width.
    assert abs(len(lines) - (BOX_WIDTH // 3)) <= 4


def test_render_ascii_layout_marks_layers() -> None:
    from lib.design_render import render_ascii_layout

    out = render_ascii_layout(_composition(), "4:5").upper()
    assert "PRODUCT" in out
    assert "HEADLINE" in out
    assert "CTA" in out


def test_render_design_box_includes_label() -> None:
    from lib.design_render import render_design_box

    out = render_design_box(_entry(), None, "4:5")
    assert "DESIGN_F121_curiosity-gap_COPY_001_ig_feed" in out
    assert "F121" in out
    assert "4:5" in out


def test_render_design_box_includes_swatches_for_required_roles() -> None:
    from lib.design_render import render_design_box

    out = render_design_box(_entry(), None, "4:5")
    assert "██ #" in out
    for role in ("fundo", "texto_principal", "cta_bg", "cta_text"):
        assert role in out


def test_render_design_box_includes_optional_role_when_present() -> None:
    from lib.design_render import render_design_box

    entry = _entry(color_lock={"preco_destaque": "#0A7C66"})
    out = render_design_box(entry, None, "4:5")
    assert "preco_destaque" in out


def test_render_design_box_includes_contrast_level() -> None:
    from lib.design_render import render_design_box

    out = render_design_box(_entry(contrast_check={"nivel": "AA"}), None, "4:5")
    assert "AA" in out


def test_render_design_box_includes_hook_origem() -> None:
    from lib.design_render import render_design_box

    out = render_design_box(_entry(), None, "4:5")
    assert "curiosity-gap" in out


def test_render_design_box_includes_tom_aplicado() -> None:
    from lib.design_render import render_design_box

    out = render_design_box(_entry(), None, "4:5")
    assert "urgente-promocional" in out


def test_render_design_box_review_affordance() -> None:
    from lib.design_render import render_design_box

    out = render_design_box(_entry(), None, "4:5")
    assert "[✓ aprovar]" in out
    assert "[✗ descartar]" in out
    assert "[✎ editar]" in out
