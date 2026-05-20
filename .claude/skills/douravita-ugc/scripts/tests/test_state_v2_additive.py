"""Testes do state.py — additive v2 (extra_refs pool + warnings + board/clip opts)."""
from __future__ import annotations

from decimal import Decimal

import pytest

from scripts.state import PipelineState


def _new(tmp_path):
    return PipelineState.new(tmp_path / "s.json")


def test_defaults_have_extra_refs_and_warnings(tmp_path) -> None:
    s = _new(tmp_path)
    assert s.state["extra_refs"] == {}
    assert s.state["warnings"] == []


def test_set_and_get_extra_ref(tmp_path) -> None:
    s = _new(tmp_path)
    s.set_extra_ref("leitao", "/tmp/leitao.jpg", "https://files.catbox.moe/abc.jpg")
    assert s.get_extra_ref_url("leitao") == "https://files.catbox.moe/abc.jpg"
    assert s.get_extra_ref_url("missing") is None


def test_get_extra_refs_for_board_empty_when_no_overrides(tmp_path) -> None:
    s = _new(tmp_path)
    assert s.get_extra_refs_for_board({}, 1) == []


def test_get_extra_refs_for_board_returns_urls_in_order(tmp_path) -> None:
    s = _new(tmp_path)
    s.set_extra_ref("leitao", "/tmp/leitao.jpg", "https://catbox/leitao.jpg")
    s.set_extra_ref("faca", "/tmp/faca.jpg", "https://catbox/faca.jpg")
    briefing = {
        "boards_overrides": {
            1: {
                "extra_refs": [
                    {"name": "leitao", "role": "object", "path": "/tmp/leitao.jpg"},
                    {"name": "faca", "role": "object", "path": "/tmp/faca.jpg"},
                ]
            }
        }
    }
    assert s.get_extra_refs_for_board(briefing, 1) == [
        "https://catbox/leitao.jpg",
        "https://catbox/faca.jpg",
    ]


def test_set_board_with_v2_optional_fields(tmp_path) -> None:
    s = _new(tmp_path)
    s.set_board(
        idx=4,
        gen_id="gen_x",
        provider="wavespeed",
        local_path="/out/b4.png",
        public_url="https://catbox/b4.png",
        cost_usd=Decimal("0.12"),
        arc_role="REVEAL",
        local_slug="chacara_externa",
        extra_ref_names=["leitao"],
        is_transition_board=True,
    )
    b = s.state["boards"]["4"]
    assert b["local_slug"] == "chacara_externa"
    assert b["extra_ref_names"] == ["leitao"]
    assert b["is_transition_board"] is True


def test_set_board_legacy_skips_optional_fields(tmp_path) -> None:
    """Quando opts não passados, board entry NÃO carrega os campos novos."""
    s = _new(tmp_path)
    s.set_board(
        idx=1, gen_id="gen_y", provider="wavespeed", local_path="/p",
        public_url="https://u", cost_usd=Decimal("0.10"), arc_role="HOOK",
    )
    b = s.state["boards"]["1"]
    assert "local_slug" not in b
    assert "extra_ref_names" not in b
    assert "is_transition_board" not in b


def test_set_clip_with_endpoint_used(tmp_path) -> None:
    s = _new(tmp_path)
    s.set_clip(
        idx=2, gen_id="gen_c", provider="wavespeed",
        local_path="/c.mp4", public_url=None, cost_usd=Decimal("0.30"),
        endpoint_used="reference-to-video",
    )
    assert s.state["clips"]["2"]["endpoint_used"] == "reference-to-video"


def test_log_warning(tmp_path) -> None:
    s = _new(tmp_path)
    s.log_warning("clips", 4, "multiref_fallback", "endpoint 404, fell back to i2v")
    w = s.state["warnings"]
    assert len(w) == 1
    assert w[0]["code"] == "multiref_fallback"
    assert w[0]["item_id"] == 4
