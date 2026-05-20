"""Testes do wavespeed.submit_reference_clip (Decisão 14, multi-ref Seedance).

Não chama API real — só valida ValueError em inputs ruins. Smoke real fica
pra Phase G (MOCK) e validação posterior do Ian (REAL).
"""
from __future__ import annotations

import pytest

from scripts.api import wavespeed
from scripts.api.mock import MockWavespeedAPI


def test_invalid_model_variant_raises():
    with pytest.raises(ValueError, match="model_variant inválido"):
        wavespeed.submit_reference_clip(
            first_frame_url="https://x/board.png",
            reference_images=["https://x/r1.png"],
            prompt="...",
            model_variant="bogus/foo",
        )


def test_invalid_resolution_raises():
    with pytest.raises(ValueError, match="resolution inválida"):
        wavespeed.submit_reference_clip(
            first_frame_url="https://x/board.png",
            reference_images=["https://x/r1.png"],
            prompt="...",
            resolution="4k",
        )


def test_empty_reference_images_raises():
    with pytest.raises(ValueError, match="reference_images deve ser lista de 1 a 3"):
        wavespeed.submit_reference_clip(
            first_frame_url="https://x/board.png",
            reference_images=[],
            prompt="...",
        )


def test_too_many_reference_images_raises():
    with pytest.raises(ValueError, match="reference_images deve ser lista de 1 a 3"):
        wavespeed.submit_reference_clip(
            first_frame_url="https://x/board.png",
            reference_images=["https://x/r1.png"] * 4,
            prompt="...",
        )


def test_non_string_reference_image_raises():
    with pytest.raises(ValueError, match=r"reference_images\[1\] deve ser URL string"):
        wavespeed.submit_reference_clip(
            first_frame_url="https://x/board.png",
            reference_images=["https://x/r1.png", None],
            prompt="...",
        )


def test_mock_submit_reference_clip_returns_pred_id():
    pred_id = MockWavespeedAPI.submit_reference_clip(
        first_frame_url="https://x/board.png",
        reference_images=["https://x/r1.png", "https://x/r2.png"],
        prompt="...",
        duration=15,
    )
    assert pred_id.startswith("mock-ws-mref-")


def test_reference_to_video_in_valid_variants():
    assert "bytedance/seedance-2.0/reference-to-video" in wavespeed._VALID_VARIANTS
    assert "bytedance/seedance-2.0-fast/reference-to-video" in wavespeed._VALID_VARIANTS
