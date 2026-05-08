"""Phase 9.6-03 wiring: build_prompt(text_lock_confirmed=...) injects
`Render the text "<value>" exactly as written.` directives into the
narrative head emitted by Phase 9.6-01/02.

Source: /tmp/designer-research-2026-05-08.md (help.apiyi.com two-step
text-rendering technique).
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from lib.format_loader import load_format
from lib.prompt_builder import build_prompt


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILLS / "references" / "formats"
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"


def _f121_inputs(scene: str = "Studio shot of jar") -> dict:
    return dict(
        criativo={"id": "F121-omg-001", "aspect_ratio": "4:5"},
        copy_entry={
            "id": "COPY_OMG_001",
            "text_lock": {
                "headline": "ÔMEGA-3 PURO TODO DIA",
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
            "typography": {
                "headline_font": "Inter Bold", "body_font": "Inter Regular",
            },
            "visual_concept": {"scene_description": scene},
        },
        briefing=json.loads(
            (FIXTURES_DIR / "briefing_omega3.json").read_text(encoding="utf-8")
        ),
    )


def test_text_lock_directives_present_in_narrative_when_confirmed_map_supplied():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    confirmed = {
        "headline": "ÔMEGA-3 PURO TODO DIA",
        "cta_button": "Quero o meu",
    }
    out = build_prompt(
        fmt=fmt,
        text_lock_confirmed=confirmed,
        **_f121_inputs(),
    )
    pre_format = out.split("FORMAT:", 1)[0]
    # Two directives — one per confirmed string. Use distinctive substring.
    assert 'Render the text "ÔMEGA-3 PURO TODO DIA"' in pre_format
    assert 'Render the text "Quero o meu"' in pre_format
    assert "exactly as written" in pre_format


def test_text_lock_directives_absent_when_no_confirmed_map():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_inputs())
    pre_format = out.split("FORMAT:", 1)[0]
    assert "Render the text" not in pre_format, (
        "narrative must not contain text-lock directives unless caller "
        "passes text_lock_confirmed"
    )
