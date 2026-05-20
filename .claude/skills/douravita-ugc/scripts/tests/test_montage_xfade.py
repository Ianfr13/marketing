"""Testes da montage xfade chain builder (Decisão 15)."""
from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

import pytest

from scripts.steps import montage


def test_xfade_default_constant():
    # Pode variar via env XFADE_DURATION_S, mas default é 0.3.
    assert montage.XFADE_DEFAULT_S >= 0.0


def test_xfade_cmd_builds_filter_chain_with_correct_offsets(tmp_path):
    # Cria 3 paths fake (não vamos executar ffmpeg, só verificar a chain)
    clips = [tmp_path / f"clip_{i}.mp4" for i in range(1, 4)]
    for c in clips:
        c.touch()

    # Mock _probe_duration_s pra retornar valores conhecidos
    with patch.object(montage, "_probe_duration_s", side_effect=[9.0, 8.0, 7.0]):
        cmd, expected = montage._xfade_cmd(clips, tmp_path / "out.mp4", xfade_d=0.3)

    # 2 xfades + 2 acrossfades = 4 filtros, separados por ';'
    filter_idx = cmd.index("-filter_complex") + 1
    filter_complex = cmd[filter_idx]
    assert filter_complex.count("xfade=") == 2
    assert filter_complex.count("acrossfade=") == 2
    # offset_1 = 9.0 - 0.3 = 8.7
    assert "offset=8.700" in filter_complex
    # prev_total após 1: 9.0 + 8.0 - 0.3 = 16.7. offset_2 = 16.7 - 0.3 = 16.4
    assert "offset=16.400" in filter_complex
    # Expected: 9+8+7 - 2*0.3 = 23.4
    assert abs(expected - 23.4) < 0.01


def test_xfade_cmd_uses_ffmpeg_bin(tmp_path):
    clips = [tmp_path / f"clip_{i}.mp4" for i in range(1, 3)]
    for c in clips:
        c.touch()
    with patch.object(montage, "_probe_duration_s", side_effect=[8.0, 8.0]):
        cmd, _ = montage._xfade_cmd(clips, tmp_path / "out.mp4", xfade_d=0.3)
    # Primeiro argumento é o binário
    assert cmd[0] == montage.FFMPEG_BIN


def test_xfade_cmd_uses_canonical_codec(tmp_path):
    clips = [tmp_path / f"clip_{i}.mp4" for i in range(1, 3)]
    for c in clips:
        c.touch()
    with patch.object(montage, "_probe_duration_s", side_effect=[8.0, 8.0]):
        cmd, _ = montage._xfade_cmd(clips, tmp_path / "out.mp4", xfade_d=0.3)
    assert montage.CANONICAL_VIDEO_CODEC in cmd
    assert montage.CANONICAL_AUDIO_CODEC in cmd
    assert "+faststart" in cmd


def test_detect_xfade_support_cached():
    # Cache deve evitar segundo subprocess. Reset + chama 2x.
    montage._xfade_support_cache = None
    with patch.object(montage.subprocess, "run") as mock_run:
        mock_run.return_value.stdout = " xfade            VV->V  Cross fade...\n"
        assert montage._detect_xfade_support() is True
        # Segunda chamada não deve invocar subprocess de novo
        assert montage._detect_xfade_support() is True
        assert mock_run.call_count == 1


def test_detect_xfade_support_false_when_missing():
    montage._xfade_support_cache = None
    with patch.object(montage.subprocess, "run") as mock_run:
        mock_run.return_value.stdout = " fade             V->V   Fade in/out...\n"
        assert montage._detect_xfade_support() is False
    montage._xfade_support_cache = None  # cleanup


def test_concat_clips_xfade_zero_disables(tmp_path):
    """xfade_duration_s=0 → mode != 'xfade' mesmo com suporte."""
    # Não vamos rodar ffmpeg de verdade; mockamos o subprocess + verify_clip
    clip = tmp_path / "c1.mp4"
    clip.touch()
    with patch.object(montage, "_detect_xfade_support", return_value=True), \
         patch.object(montage, "detect_codec_mismatch", return_value=(True, {"per_clip": [{"duration_s": 8.0}]})), \
         patch.object(montage.subprocess, "run") as mock_run, \
         patch.object(montage, "verify_clip", return_value=(True, {"duration_s": 8.0, "size_mb": 1.0})):
        mock_run.return_value.returncode = 0
        mock_run.return_value.stderr = ""
        result = montage.concat_clips([clip], tmp_path / "out.mp4", xfade_duration_s=0.0)
        assert result["mode"] != "xfade"
