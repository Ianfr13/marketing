"""Testes do briefing v2 schema (D3 — campos narrativos opcionais)."""
from __future__ import annotations

import pytest

from scripts.skill import BriefingError, validate_briefing


def test_v1_briefing_still_accepted(briefing_v1_minimal: dict) -> None:
    # v1 deve passar sem nenhum campo novo
    validate_briefing(briefing_v1_minimal)


def test_v2_briefing_with_narrative_fields(briefing_v2_jose: dict) -> None:
    validate_briefing(briefing_v2_jose)


def test_v2_seedance_model_default_standard(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["camera_strategy"].pop("seedance_model", None)
    validate_briefing(briefing_v2_jose)  # default deve ser "standard" / aceitar ausência


def test_v2_seedance_model_invalid_value_aborts(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["camera_strategy"]["seedance_model"] = "ultra"
    with pytest.raises(BriefingError, match="seedance_model"):
        validate_briefing(briefing_v2_jose)


def test_v2_cenas_chave_requires_antes_depois(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["cenas_chave"] = [
        {"momento": "subir escada"}  # missing antes/depois
    ]
    with pytest.raises(BriefingError, match="cenas_chave"):
        validate_briefing(briefing_v2_jose)


def test_v2_voz_notes_must_be_list_of_strings(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["voz_notes"] = "string em vez de lista"
    with pytest.raises(BriefingError, match="voz_notes"):
        validate_briefing(briefing_v2_jose)


def test_v2_persona_descricao_string(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["persona_descricao"] = 123
    with pytest.raises(BriefingError, match="persona_descricao"):
        validate_briefing(briefing_v2_jose)
