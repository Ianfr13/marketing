"""Phase 9.6-04: render resolution kwarg + per-aspect dimension mapping.

Source: /tmp/designer-research-2026-05-08.md (GDELT empirical test —
"Increasing the rendering resolution from 1K to 2K or 4K appears to
resolve all of the textual rendering issues we have encountered to date.")

Locks the contract on `lib.image_provider`:

- ImageProvider.generate(resolution="2K") default.
- "1K" | "2K" | "4K" only — anything else → ValueError BEFORE provider
  spawns subprocess.
- pixels_for_resolution(aspect, res) returns (W, H) tuple per the canonical
  mapping (1:1 / 9:16 / 4:5 covered; other aspects raise KeyError).
- NanoBananaProvider threads `--resolution <code>` flag onto generate.py.
- MockImageProvider records last_resolution.
"""
from __future__ import annotations

import subprocess
from decimal import Decimal
from pathlib import Path

import pytest


# ---------------------------------------------------------------------------
# Default + recording
# ---------------------------------------------------------------------------
def test_default_resolution_is_2k(tmp_path: Path):
    from lib.image_provider import MockImageProvider
    prov = MockImageProvider()
    out = tmp_path / "out.png"
    prov.generate(prompt="x", aspect_ratio="1:1", output=out)
    assert getattr(prov, "last_resolution", None) == "2K", (
        "default resolution must be 2K (Phase 9.6-04)"
    )


def test_explicit_4k_recorded(tmp_path: Path):
    from lib.image_provider import MockImageProvider
    prov = MockImageProvider()
    out = tmp_path / "out.png"
    prov.generate(prompt="x", aspect_ratio="1:1", output=out, resolution="4K")
    assert prov.last_resolution == "4K"


def test_invalid_resolution_raises(tmp_path: Path):
    from lib.image_provider import MockImageProvider
    prov = MockImageProvider()
    out = tmp_path / "out.png"
    with pytest.raises(ValueError, match="resolution"):
        prov.generate(prompt="x", aspect_ratio="1:1", output=out, resolution="8K")


# ---------------------------------------------------------------------------
# Mapping
# ---------------------------------------------------------------------------
def test_resolution_mapping_1to1():
    from lib.image_provider import pixels_for_resolution
    assert pixels_for_resolution("1:1", "1K") == (1024, 1024)
    assert pixels_for_resolution("1:1", "2K") == (1920, 1920)
    assert pixels_for_resolution("1:1", "4K") == (2560, 2560)


def test_resolution_mapping_9to16():
    from lib.image_provider import pixels_for_resolution
    assert pixels_for_resolution("9:16", "1K") == (1080, 1920)
    assert pixels_for_resolution("9:16", "2K") == (1440, 2560)
    assert pixels_for_resolution("9:16", "4K") == (2160, 3840)


def test_resolution_mapping_4to5():
    from lib.image_provider import pixels_for_resolution
    assert pixels_for_resolution("4:5", "1K") == (1080, 1350)
    assert pixels_for_resolution("4:5", "2K") == (1620, 2025)
    assert pixels_for_resolution("4:5", "4K") == (2160, 2700)


def test_unknown_aspect_raises():
    from lib.image_provider import pixels_for_resolution
    with pytest.raises(KeyError):
        pixels_for_resolution("21:9", "2K")


# ---------------------------------------------------------------------------
# NanoBananaProvider — flag threading (avoid colliding with the existing
# pre-existing-broken test_nano_banana_provider_threads_refs_into_command).
# ---------------------------------------------------------------------------
class _FakeCompleted:
    returncode = 0
    stdout = ""
    stderr = ""


def test_nano_banana_provider_threads_resolution_flag(
    tmp_path: Path, monkeypatch
):
    from lib.image_provider import NanoBananaProvider

    captured_cmd: list[str] = []

    def fake_run(cmd, **kwargs):
        captured_cmd[:] = list(cmd)
        out_idx = cmd.index("--output") + 1
        Path(cmd[out_idx]).write_bytes(b"\x89PNG\r\n\x1a\n")
        return _FakeCompleted()

    monkeypatch.setattr(subprocess, "run", fake_run)

    prov = NanoBananaProvider(cost_per_call=Decimal("0.04"))
    out = tmp_path / "out.png"
    prov.generate(
        prompt="x", aspect_ratio="1:1", output=out, resolution="4K"
    )
    assert "--resolution" in captured_cmd
    idx = captured_cmd.index("--resolution")
    assert captured_cmd[idx + 1] == "4K"
