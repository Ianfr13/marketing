"""Testes dos helpers local_for_board / is_transition_board / next_local_for_board."""
from __future__ import annotations

import pytest

from scripts.briefing import (
    is_transition_board,
    local_for_board,
    next_local_for_board,
)


def _briefing_multi_local() -> dict:
    return {
        "local": {  # legacy field — should be ignored when locais[] present
            "tipo": "OLD",
            "paleta": "OLD",
            "ancoras_visuais": [],
            "hora_do_dia": "OLD",
        },
        "locais": [
            {
                "slug": "chacara",
                "tipo": "outdoor backyard",
                "paleta": "earthy greens",
                "ancoras_visuais": ["fence", "tree", "table"],
                "hora_do_dia": "noon",
                "boards": [1, 2, 3, 4],
            },
            {
                "slug": "cozinha",
                "tipo": "rustic kitchen",
                "paleta": "warm wood",
                "ancoras_visuais": ["stove", "garlic", "counter"],
                "hora_do_dia": "midday",
                "boards": [5, 6, 7, 8, 9],
            },
        ],
        "video": {"duration_s": 146},
    }


def test_local_for_board_legacy_returns_default(briefing_v1_minimal: dict) -> None:
    out = local_for_board(briefing_v1_minimal, 1)
    assert out["slug"] == "default"
    assert out["tipo"] == briefing_v1_minimal["local"]["tipo"]


def test_local_for_board_locais_resolves_correctly() -> None:
    b = _briefing_multi_local()
    assert local_for_board(b, 1)["slug"] == "chacara"
    assert local_for_board(b, 4)["slug"] == "chacara"
    assert local_for_board(b, 5)["slug"] == "cozinha"
    assert local_for_board(b, 9)["slug"] == "cozinha"


def test_local_for_board_not_found_raises() -> None:
    b = _briefing_multi_local()
    with pytest.raises(ValueError, match="board 99"):
        local_for_board(b, 99)


def test_is_transition_board_legacy_always_false(briefing_v1_minimal: dict) -> None:
    assert is_transition_board(briefing_v1_minimal, 1) is False
    assert is_transition_board(briefing_v1_minimal, 99) is False


def test_is_transition_board_true_at_boundary() -> None:
    b = _briefing_multi_local()
    # board 4 (chacara, last) → board 5 (cozinha) = transition
    assert is_transition_board(b, 4) is True
    # board 3 (chacara) → board 4 (chacara) = not transition
    assert is_transition_board(b, 3) is False
    # board 9 (cozinha, last) → no board 10 = not transition
    assert is_transition_board(b, 9) is False


def test_next_local_for_board() -> None:
    b = _briefing_multi_local()
    assert next_local_for_board(b, 4)["slug"] == "cozinha"
    assert next_local_for_board(b, 3)["slug"] == "chacara"
    assert next_local_for_board(b, 9) is None  # past end


def test_next_local_for_board_legacy(briefing_v1_minimal: dict) -> None:
    assert next_local_for_board(briefing_v1_minimal, 1) is None
