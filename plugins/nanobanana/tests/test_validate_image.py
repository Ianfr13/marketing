import sys
from pathlib import Path
import pytest


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
sys.path.insert(0, str(SKILLS))


def _make_png(path: Path, width: int, height: int) -> None:
    from PIL import Image
    Image.new("RGB", (width, height), (255, 255, 255)).save(path, "PNG")


def test_validate_image_accepts_correct_dimensions(tmp_path: Path):
    from scripts.validate_image import validate_image
    p = tmp_path / "ok.png"
    _make_png(p, 1080, 1350)
    result = validate_image(image_path=p, expected_pixels="1080x1350", expected_text=None)
    assert result.ok is True
    assert result.failures == []


def test_validate_image_rejects_wrong_dimensions(tmp_path: Path):
    from scripts.validate_image import validate_image
    p = tmp_path / "bad.png"
    _make_png(p, 1024, 1024)
    result = validate_image(image_path=p, expected_pixels="1080x1350", expected_text=None)
    assert result.ok is False
    assert any("dimensions" in f.lower() for f in result.failures)


def test_validate_image_reports_clear_dimension_diff(tmp_path: Path):
    from scripts.validate_image import validate_image
    p = tmp_path / "bad.png"
    _make_png(p, 1024, 1024)
    result = validate_image(image_path=p, expected_pixels="1080x1350", expected_text=None)
    msg = " ".join(result.failures)
    assert "1024x1024" in msg
    assert "1080x1350" in msg


def test_validate_image_text_check_passes_when_substrings_present(tmp_path: Path, monkeypatch):
    from scripts.validate_image import validate_image
    import scripts.validate_image as vi
    monkeypatch.setattr(vi, "_ocr_text", lambda p: "Hello world this is a CTA Click here friend")
    p = tmp_path / "ok.png"
    _make_png(p, 1080, 1350)
    res = validate_image(image_path=p, expected_pixels="1080x1350",
                         expected_text=["Hello world", "Click here"])
    assert res.ok is True


def test_validate_image_text_check_fails_when_substring_missing(tmp_path: Path, monkeypatch):
    from scripts.validate_image import validate_image
    import scripts.validate_image as vi
    monkeypatch.setattr(vi, "_ocr_text", lambda p: "Only headline rendered")
    p = tmp_path / "ok.png"
    _make_png(p, 1080, 1350)
    res = validate_image(image_path=p, expected_pixels="1080x1350",
                         expected_text=["Only headline rendered", "Click here"])
    assert res.ok is False
    assert any("Click here" in f for f in res.failures)


def test_validate_image_palette_passes_when_colors_match(tmp_path: Path):
    """Solid-color image whose color is in the palette must pass."""
    from scripts.validate_image import validate_image
    p = tmp_path / "red.png"
    from PIL import Image
    Image.new("RGB", (1080, 1350), (233, 69, 96)).save(p, "PNG")  # #E94560 (in fixture palette)
    res = validate_image(image_path=p, expected_pixels="1080x1350", expected_text=None,
                         expected_palette=["#E94560", "#1A1A2E", "#F8F9FA"])
    assert res.ok is True


def test_validate_image_palette_fails_when_dominant_far_from_lock(tmp_path: Path):
    from scripts.validate_image import validate_image
    p = tmp_path / "wrongcolor.png"
    from PIL import Image
    Image.new("RGB", (1080, 1350), (0, 255, 0)).save(p, "PNG")  # green, not in palette
    res = validate_image(image_path=p, expected_pixels="1080x1350", expected_text=None,
                         expected_palette=["#E94560", "#1A1A2E", "#F8F9FA"])
    assert res.ok is False
    assert any("palette" in f.lower() for f in res.failures)
