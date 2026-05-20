"""Smoke MOCK parcial — valida Etapas 0+2 do v2 (briefing → upload + extra_refs).

Bypassa Etapa 4 (monologue mock chunks pre-existing breakage) e valida o que
Phase D introduziu: extra_refs deduped no state, briefing snapshot com locais,
upload pra catbox mock retornando URLs.
"""
from __future__ import annotations

import os
from pathlib import Path

from scripts.briefing import (
    is_transition_board,
    load_briefing,
    local_for_board,
    n_clips_for,
    resolve_clip_mode,
)
from scripts.state import PipelineState
from scripts.steps import product as product_step


SKILL_ROOT = Path(__file__).resolve().parent.parent.parent
BRIEFING_PATH = SKILL_ROOT / "briefings" / "dona-rosa-leitao-feijoada.yaml"


def test_dona_rosa_briefing_schema_valid():
    """Briefing v2 com locais[] + boards_overrides + tracking_shot valida."""
    b = load_briefing(BRIEFING_PATH, mock_mode=True)
    assert b["briefing_version"] == 2
    assert b["slug"] == "dona-rosa-leitao-feijoada"
    assert b["video"]["duration_s"] == 146
    assert b["camera_strategy"]["clip_mode"] == "tracking_shot"
    assert "locais" in b
    assert len(b["locais"]) == 2
    assert "boards_overrides" in b


def test_dona_rosa_coverage_disjoint():
    """N=18, locais cobrem [1..18] disjuntos."""
    b = load_briefing(BRIEFING_PATH, mock_mode=True)
    assert n_clips_for(b["video"]["duration_s"]) == 18
    all_boards = []
    for local in b["locais"]:
        all_boards.extend(local["boards"])
    assert sorted(all_boards) == list(range(1, 19))


def test_dona_rosa_local_for_board_resolves():
    b = load_briefing(BRIEFING_PATH, mock_mode=True)
    assert local_for_board(b, 1)["slug"] == "chacara-externa"
    assert local_for_board(b, 7)["slug"] == "chacara-externa"
    assert local_for_board(b, 8)["slug"] == "cozinha-rustica"
    assert local_for_board(b, 18)["slug"] == "cozinha-rustica"


def test_dona_rosa_transition_at_board_7():
    b = load_briefing(BRIEFING_PATH, mock_mode=True)
    # Board 7 último de chacara, 8 primeiro de cozinha
    assert is_transition_board(b, 7) is True
    assert is_transition_board(b, 6) is False
    assert is_transition_board(b, 18) is False


def test_dona_rosa_resolve_clip_mode_tracking():
    b = load_briefing(BRIEFING_PATH, mock_mode=True)
    assert resolve_clip_mode(b) == "tracking_shot"


def test_dona_rosa_extra_refs_paths_resolved_absolute():
    b = load_briefing(BRIEFING_PATH, mock_mode=True)
    for k, ov in b["boards_overrides"].items():
        for ref in ov["extra_refs"]:
            assert Path(ref["path"]).is_absolute(), f"board {k} path not abs: {ref['path']}"


def test_dona_rosa_product_step_uploads_extras(tmp_path, monkeypatch):
    """Etapa 2 com MOCK_MODE: upload do produto + dedupe dos extra_refs."""
    monkeypatch.setenv("MOCK_MODE", "true")

    b = load_briefing(BRIEFING_PATH, mock_mode=True)
    state = PipelineState.new(tmp_path / "state.json")
    state.set_briefing(b)

    # Etapa 2 com mock (skill.py orchestrator não é necessário)
    product_path = Path(b["produto"]["imagem"])
    assert product_path.exists()
    product_step.run(state, product_path)

    # state.product populado
    assert state.get_product_url() is not None
    assert state.get_product_url().startswith("https://files.catbox.moe/mock-")

    # state.extra_refs dedupado por name — "leitao" aparece 9× nos overrides
    # mas só 1 entrada no pool (dedupe por name funcionou).
    assert "leitao" in state.state["extra_refs"]
    assert len(state.state["extra_refs"]) == 1
    assert state.get_extra_ref_url("leitao") is not None
    assert state.state["extra_refs"]["leitao"]["public_url"].startswith(
        "https://files.catbox.moe/mock-"
    )


def test_dona_rosa_extra_refs_for_board_lookup(tmp_path):
    """state.get_extra_refs_for_board retorna URLs corretas pros boards 1-9."""
    b = load_briefing(BRIEFING_PATH, mock_mode=True)
    state = PipelineState.new(tmp_path / "state.json")
    state.set_briefing(b)
    state.set_extra_ref("leitao", "/tmp/x.jpg", "https://catbox/leitao.jpg")

    # Boards 1-9 têm extra_ref leitão
    for k in range(1, 10):
        urls = state.get_extra_refs_for_board(b, k)
        assert urls == ["https://catbox/leitao.jpg"], f"board {k}: {urls}"
    # Boards 10-18 não têm extras
    for k in range(10, 19):
        urls = state.get_extra_refs_for_board(b, k)
        assert urls == [], f"board {k} deveria ser vazio: {urls}"


def test_state_briefing_snapshot_contains_v2_fields(tmp_path):
    b = load_briefing(BRIEFING_PATH, mock_mode=True)
    state = PipelineState.new(tmp_path / "state.json")
    state.set_briefing(b)
    snap = state.state["briefing"]
    assert "locais" in snap
    assert "boards_overrides" in snap
    assert snap["camera_strategy"]["clip_mode"] == "tracking_shot"
