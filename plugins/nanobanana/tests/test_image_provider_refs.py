"""Phase 9.2: image_provider reference_images kwarg (Plan 09.2-01).

Provider interface gains optional ``reference_images: list[Path] | None``:
- MockImageProvider records calls into ``last_refs`` for assertion (no I/O).
- NanoBananaProvider threads each path as ``--reference-image <path>`` to
  the ``generate.py`` subprocess command.
"""
from __future__ import annotations

import subprocess
from decimal import Decimal
from pathlib import Path

from lib.image_provider import (
    GenerationResult,
    MockImageProvider,
    NanoBananaProvider,
)


def test_mock_provider_accepts_reference_images_kwarg(tmp_path: Path) -> None:
    p = MockImageProvider(cost_per_call=Decimal("0.01"))
    refs = [tmp_path / "ref1.png", tmp_path / "ref2.jpg"]
    out = tmp_path / "out.png"
    res = p.generate(prompt="test", aspect_ratio="1:1", output=out,
                     reference_images=refs)
    assert isinstance(res, GenerationResult)
    assert p.last_refs == refs


def test_mock_provider_default_reference_images_none(tmp_path: Path) -> None:
    p = MockImageProvider(cost_per_call=Decimal("0.01"))
    out = tmp_path / "out.png"
    p.generate(prompt="test", aspect_ratio="1:1", output=out)
    # Default should be empty list (not None) for stable test assertions.
    assert p.last_refs == []


def test_mock_provider_explicit_none_treated_as_empty(tmp_path: Path) -> None:
    p = MockImageProvider(cost_per_call=Decimal("0.01"))
    out = tmp_path / "out.png"
    p.generate(prompt="test", aspect_ratio="1:1", output=out,
               reference_images=None)
    assert p.last_refs == []


def test_nano_banana_provider_threads_refs_into_command(
    tmp_path: Path, monkeypatch
) -> None:
    captured_cmd: list[str] = []

    class _FakeCompleted:
        returncode = 0
        stdout = ""
        stderr = ""

    def fake_run(cmd, *args, **kwargs):
        captured_cmd.extend(cmd)
        # Touch the output to satisfy contract
        out_idx = cmd.index("--output") + 1
        Path(cmd[out_idx]).write_bytes(b"\x89PNG\r\n\x1a\n")
        return _FakeCompleted()

    monkeypatch.setattr(subprocess, "run", fake_run)

    refs = [tmp_path / "ref-a.png", tmp_path / "ref-b.jpg"]
    for r in refs:
        r.write_bytes(b"\x89PNG\r\n\x1a\n")

    prov = NanoBananaProvider(cost_per_call=Decimal("0.04"))
    out = tmp_path / "out.png"
    prov.generate(prompt="x", aspect_ratio="1:1", output=out,
                  reference_images=refs)

    # Each ref must appear with --reference-image flag.
    assert captured_cmd.count("--reference-image") == 2
    for ref in refs:
        assert str(ref) in captured_cmd


def test_nano_banana_provider_no_refs_omits_flag(
    tmp_path: Path, monkeypatch
) -> None:
    captured_cmd: list[str] = []

    class _FakeCompleted:
        returncode = 0
        stdout = ""
        stderr = ""

    def fake_run(cmd, *args, **kwargs):
        captured_cmd.extend(cmd)
        out_idx = cmd.index("--output") + 1
        Path(cmd[out_idx]).write_bytes(b"\x89PNG\r\n\x1a\n")
        return _FakeCompleted()

    monkeypatch.setattr(subprocess, "run", fake_run)

    prov = NanoBananaProvider(cost_per_call=Decimal("0.04"))
    out = tmp_path / "out.png"
    prov.generate(prompt="x", aspect_ratio="1:1", output=out)
    assert "--reference-image" not in captured_cmd
