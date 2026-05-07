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
    # 08.2-01: canonical prefix "AR EXPLICIT:" replaced legacy "dimensions mismatch:"
    assert any(f.startswith("AR EXPLICIT:") for f in result.failures)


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


# --- 08.2-01: canonical injection-message regression tests ---


def test_validate_image_dimension_failure_uses_AR_EXPLICIT_prefix(tmp_path: Path):
    """Phase 8.2 SC#1 — dim mismatch must emit canonical 'AR EXPLICIT:' prefix."""
    from scripts.validate_image import validate_image
    p = tmp_path / "square.png"
    _make_png(p, 1080, 1080)
    result = validate_image(image_path=p, expected_pixels="1080x1350", expected_text=None)
    assert result.ok is False
    assert any(f.startswith("AR EXPLICIT:") for f in result.failures), result.failures
    msg = " ".join(result.failures)
    assert "1080x1080" in msg
    assert "1080x1350" in msg


def test_validate_image_text_failure_uses_SPELLING_ERROR_prefix(tmp_path: Path, monkeypatch):
    """Phase 8.2 SC#1 — OCR mismatch must emit canonical 'SPELLING ERROR:' prefix."""
    import re
    from scripts.validate_image import validate_image
    import scripts.validate_image as vi
    monkeypatch.setattr(vi, "_ocr_text", lambda _p: "força masculina")
    p = tmp_path / "ocr.png"
    _make_png(p, 1080, 1350)
    result = validate_image(image_path=p, expected_pixels="1080x1350",
                            expected_text=["VITALIDADE"])
    assert result.ok is False
    pat = re.compile(r"^SPELLING ERROR: rendered '.*', expected 'VITALIDADE'$")
    assert any(pat.match(f) for f in result.failures), result.failures


def test_validate_image_palette_failure_uses_COLOR_DRIFT_prefix(tmp_path: Path):
    """Phase 8.2 SC#1 — palette mismatch must emit canonical 'COLOR DRIFT:' prefix."""
    from scripts.validate_image import validate_image
    from PIL import Image
    p = tmp_path / "red.png"
    Image.new("RGB", (1080, 1350), (255, 0, 0)).save(p, "PNG")  # red, far from #0000FF
    result = validate_image(image_path=p, expected_pixels="1080x1350", expected_text=None,
                            expected_palette=["#0000FF"])
    assert result.ok is False
    assert any(f.startswith("COLOR DRIFT:") for f in result.failures), result.failures
    msg = " ".join(result.failures)
    assert "threshold" in msg
    assert "50" in msg


def test_validate_image_passes_emits_no_failures(tmp_path: Path, monkeypatch):
    """Regression — happy path stays clean under canonical-message format."""
    from scripts.validate_image import validate_image
    import scripts.validate_image as vi
    from PIL import Image
    monkeypatch.setattr(vi, "_ocr_text", lambda _p: "VITALIDADE")
    p = tmp_path / "ok.png"
    Image.new("RGB", (1080, 1350), (233, 69, 96)).save(p, "PNG")  # #E94560
    result = validate_image(image_path=p, expected_pixels="1080x1350",
                            expected_text=["VITALIDADE"],
                            expected_palette=["#E94560", "#1A1A2E", "#F8F9FA"])
    assert result.ok is True
    assert result.failures == []


def test_validate_image_multi_failure_independence(tmp_path: Path, monkeypatch):
    """Independent additive checks — a single image with dim+text problems emits BOTH prefixes."""
    from scripts.validate_image import validate_image
    import scripts.validate_image as vi
    monkeypatch.setattr(vi, "_ocr_text", lambda _p: "wrong text")
    p = tmp_path / "multi.png"
    _make_png(p, 1080, 1080)  # dim mismatch
    result = validate_image(image_path=p, expected_pixels="1080x1350",
                            expected_text=["VITALIDADE"])
    assert result.ok is False
    assert any(f.startswith("AR EXPLICIT:") for f in result.failures), result.failures
    assert any(f.startswith("SPELLING ERROR:") for f in result.failures), result.failures


def test_validate_image_cli_emits_canonical_messages_to_stderr(tmp_path: Path):
    """CLI integration — main() must surface canonical prefixes to stderr; exit=1 on mismatch."""
    import subprocess
    p = tmp_path / "square.png"
    _make_png(p, 1080, 1080)
    script = SKILLS / "scripts" / "validate_image.py"
    proc = subprocess.run(
        [sys.executable, str(script), "--image", str(p), "--expected-pixels", "1080x1350"],
        capture_output=True, text=True,
    )
    assert proc.returncode == 1, proc.stderr
    assert "AR EXPLICIT:" in proc.stderr, proc.stderr
