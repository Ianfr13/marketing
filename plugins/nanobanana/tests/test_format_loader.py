from pathlib import Path
import pytest
from lib.format_loader import load_format, FormatNotFound, FormatParseError


REPO = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = REPO / "references" / "formats"


def test_load_format_returns_frontmatter_dict_and_body():
    fmt = load_format("C51", formats_dir=FORMATS_DIR)
    assert fmt.id == "C51"
    assert fmt.frontmatter["template_version"] == "2.0"
    assert fmt.frontmatter["name"] == "How-To Tutorial Carousel"
    assert "tofu" in fmt.frontmatter["funnel_stages"]
    assert isinstance(fmt.body_md, str)
    assert "Visual DNA" in fmt.body_md
    assert fmt.body_md.startswith("# How-To Tutorial Carousel")


def test_load_format_raises_when_id_unknown():
    with pytest.raises(FormatNotFound, match="Z999"):
        load_format("Z999", formats_dir=FORMATS_DIR)


def test_load_format_raises_when_frontmatter_missing():
    """A .md file without --- frontmatter is malformed."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        bad = Path(td) / "BAD-no-fm.md"
        bad.write_text("# Just markdown, no frontmatter\n\nbody")
        with pytest.raises(FormatParseError, match="frontmatter"):
            load_format("BAD-no-fm", formats_dir=Path(td))


def test_format_frontmatter_is_read_only():
    """Mutating fmt.frontmatter must raise — Format is a value object."""
    fmt = load_format("C51", formats_dir=FORMATS_DIR)
    with pytest.raises(TypeError):
        fmt.frontmatter["template_version"] = "3.0"


def test_format_recommended_aspect_ratio_picks_flagged_one():
    fmt = load_format("C51", formats_dir=FORMATS_DIR)
    # C51 frontmatter has "4:5": { ..., recommended: true }
    assert fmt.recommended_aspect_ratio() == "4:5"


def test_format_pixels_for_returns_string():
    fmt = load_format("C51", formats_dir=FORMATS_DIR)
    assert fmt.pixels_for("4:5") == "1080x1350"
    assert fmt.pixels_for("1:1") == "1080x1080"


def test_format_pixels_for_unknown_ar_raises():
    fmt = load_format("C51", formats_dir=FORMATS_DIR)
    with pytest.raises(KeyError, match="3:2"):
        fmt.pixels_for("3:2")
