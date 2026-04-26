from pathlib import Path
import pytest
from lib.format_loader import load_format
from lib.prompt_builder import build_prompt, PromptBuildError


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILLS / "references" / "formats"


def test_build_prompt_includes_text_lock_headline_and_cta():
    fmt = load_format("C57", formats_dir=FORMATS_DIR)
    criativo = {"id": "F121-v1", "aspect_ratio": "4:5"}
    copy_entry = {
        "id": "COPY_001",
        "text_lock": {"headline": "Hello headline", "cta": "Click me"},
        "placement": "ig-feed",
    }
    design_entry = {
        "id": "DESIGN_001",
        "color_lock": ["#1A1A2E", "#E94560"],
        "typography": {"headline_font": "Montserrat Black", "body_font": "Inter Regular"},
    }
    out = build_prompt(criativo=criativo, copy_entry=copy_entry,
                       design_entry=design_entry, fmt=fmt)
    assert "Hello headline" in out
    assert "Click me" in out
    assert "#1A1A2E" in out
    assert "#E94560" in out
    assert "Montserrat Black" in out
    assert "1080x1350" in out  # pixels for 4:5 in C57's frontmatter
    assert "4:5" in out


def test_build_prompt_raises_when_aspect_ratio_unknown():
    fmt = load_format("C57", formats_dir=FORMATS_DIR)
    criativo = {"id": "F121-v1", "aspect_ratio": "3:2"}  # not in C57
    with pytest.raises(PromptBuildError, match="3:2"):
        build_prompt(
            criativo=criativo,
            copy_entry={"id": "COPY_X", "text_lock": {"headline": "x", "cta": "y"}, "placement": "p"},
            design_entry={"id": "DESIGN_X", "color_lock": ["#000000"],
                          "typography": {"headline_font": "F", "body_font": "G"}},
            fmt=fmt,
        )


def test_build_prompt_output_is_deterministic():
    """Same inputs produce byte-identical output (no timestamps, no randomness)."""
    fmt = load_format("C57", formats_dir=FORMATS_DIR)
    inputs = dict(
        criativo={"id": "F1", "aspect_ratio": "4:5"},
        copy_entry={"id": "C", "text_lock": {"headline": "h", "cta": "c"}, "placement": "p"},
        design_entry={"id": "D", "color_lock": ["#111111"],
                      "typography": {"headline_font": "F", "body_font": "G"}},
        fmt=fmt,
    )
    a = build_prompt(**inputs)
    b = build_prompt(**inputs)
    assert a == b
