"""Tests for copy_bank.schema.json (Draft 7, consolidated bank).

Migration: was Draft 2020-12 stub (35 lines), now Draft 7 + expanded
to consolidated bank shape per D6-04, Caveat #3, spec §11.

Required top-level keys:
  copy_run_id, research_data, pipeline_version, entries,
  celulas_problematicas, fallbacks_pendentes

Each entry mirrors the copy_candidate shape (cell, text_lock,
rastreabilidade, score_aderencia, confianca) plus the bank-only
fields aprovado:bool and manual_fallback:bool (D6-25 spec §6.6).

manual_fallback: true bypasses the rastreabilidade vocabulario_in/
quotes_inspiradoras anyOf (humano edita YAML direto sem precisar de
rastreabilidade automática).
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

import jsonschema
import pytest


SCHEMA_DIR = (
    Path(__file__).resolve().parent.parent.parent
    / "skills"
    / "generate-ad"
    / "references"
    / "schemas"
)
SCHEMA_PATH = SCHEMA_DIR / "copy_bank.schema.json"


def _load() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def empty_bank() -> dict:
    """Minimal valid consolidated bank — all 6 required top-level keys + empty arrays."""
    return {
        "copy_run_id": "CW-2026-04-30-creatina-douravita",
        "research_data": "2026-04-25",
        "pipeline_version": "1.0",
        "entries": [],
        "celulas_problematicas": [],
        "fallbacks_pendentes": [],
    }


@pytest.fixture
def good_entry() -> dict:
    """Single well-formed entry mirroring a copy_candidate."""
    return {
        "id": "COPY_001",
        "cell": {
            "persona": "P1",
            "hook": "curiosity-gap",
            "framework": "PAS",
            "formato_familia": "static-square",
            "funnel_stage": "tofu",
            "placement": "ig_feed",
        },
        "formato_compativel": ["F121"],
        "text_lock": {
            "headline": "Energia de volta aos 55",
            "cta_button": "Como assim?",
        },
        "rastreabilidade": {
            "vocabulario_in": ["energia"],
            "quotes_inspiradoras": ["Q12"],
            "template_usado": "curiosity-gap-v1",
            "racional": (
                "Headline curta e específica casa com persona P1, ataca "
                "objeção de fadiga sem fazer claim médico proibido."
            ),
        },
        "score_aderencia": {
            "valor": 0.91,
            "modelo": "gemini-embedding-004",
            "centroide_quotes": ["Q12", "Q43"],
        },
        "confianca": "high",
        "aprovado": False,
        "manual_fallback": False,
    }


@pytest.fixture
def bank_with_entry(empty_bank, good_entry) -> dict:
    bank = copy.deepcopy(empty_bank)
    bank["entries"] = [good_entry]
    return bank


# ---------------------------------------------------------------------------
# Schema integrity
# ---------------------------------------------------------------------------


def test_schema_self_valid():
    schema = _load()
    assert schema["$schema"] == "http://json-schema.org/draft-07/schema#"
    jsonschema.Draft7Validator.check_schema(schema)


def test_schema_top_level_required():
    schema = _load()
    assert sorted(schema["required"]) == sorted([
        "copy_run_id",
        "research_data",
        "pipeline_version",
        "entries",
        "celulas_problematicas",
        "fallbacks_pendentes",
    ])


# ---------------------------------------------------------------------------
# Top-level acceptance / rejection
# ---------------------------------------------------------------------------


def test_minimal_valid_bank_passes(empty_bank):
    schema = _load()
    jsonschema.Draft7Validator(schema).validate(empty_bank)


def test_missing_top_level_required_fails(empty_bank):
    schema = _load()
    bad = copy.deepcopy(empty_bank)
    bad.pop("pipeline_version")
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


def test_copy_run_id_pattern_enforced(empty_bank):
    schema = _load()
    bad = copy.deepcopy(empty_bank)
    bad["copy_run_id"] = "not-a-valid-id"
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


# ---------------------------------------------------------------------------
# Entry-level acceptance / rejection
# ---------------------------------------------------------------------------


def test_well_formed_entry_passes(bank_with_entry):
    schema = _load()
    jsonschema.Draft7Validator(schema).validate(bank_with_entry)


def test_entry_required_fields(bank_with_entry):
    """Entry without 'cell' must fail."""
    schema = _load()
    bad = copy.deepcopy(bank_with_entry)
    bad["entries"][0].pop("cell")
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


def test_invalid_id_pattern(bank_with_entry):
    """entry id='invalid' (not COPY_xxx) must fail."""
    schema = _load()
    bad = copy.deepcopy(bank_with_entry)
    bad["entries"][0]["id"] = "invalid"
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


def test_centroide_quotes_minitems_one(bank_with_entry):
    """WR-02 (Phase 6 review): empty centroide_quotes must fail.

    Parity with copy_candidate.schema.json (which requires minItems: 1).
    Was missing in copy_bank.schema.json — drift in load-bearing constraint.
    """
    schema = _load()
    bad = copy.deepcopy(bank_with_entry)
    bad["entries"][0]["score_aderencia"]["centroide_quotes"] = []
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


def test_entry_with_manual_fallback_true_bypasses_rastreabilidade(bank_with_entry):
    """D6-25 spec §6.6: manual_fallback=true means humano editou,
    rastreabilidade não precisa de vocabulario_in nem quotes_inspiradoras."""
    schema = _load()
    fallback = copy.deepcopy(bank_with_entry)
    entry = fallback["entries"][0]
    entry["manual_fallback"] = True
    # Strip vocabulario_in and quotes_inspiradoras from rastreabilidade.
    entry["rastreabilidade"] = {
        "template_usado": "manual-edit",
        "racional": (
            "Operador humano editou esta cópia diretamente após 3 falhas "
            "do agente — manual_fallback ativo, rastreabilidade automática dispensada."
        ),
    }
    jsonschema.Draft7Validator(schema).validate(fallback)


def test_entry_without_manual_fallback_requires_rastreabilidade(bank_with_entry):
    """manual_fallback=false (default) — entry needs vocabulario_in OR
    quotes_inspiradoras with at least one item."""
    schema = _load()
    bad = copy.deepcopy(bank_with_entry)
    entry = bad["entries"][0]
    entry["manual_fallback"] = False
    entry["rastreabilidade"] = {
        "vocabulario_in": [],
        "quotes_inspiradoras": [],
        "template_usado": "x",
        "racional": (
            "Racional suficientemente longo para passar do minLength 50 "
            "mas faltando rastreabilidade efetiva."
        ),
    }
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


# ---------------------------------------------------------------------------
# Top-level array shapes
# ---------------------------------------------------------------------------


def test_celulas_problematicas_empty_passes(empty_bank):
    schema = _load()
    jsonschema.Draft7Validator(schema).validate(empty_bank)


def test_celulas_problematicas_well_formed_passes(empty_bank):
    schema = _load()
    bank = copy.deepcopy(empty_bank)
    bank["celulas_problematicas"] = [
        {
            "cell_id": "P1_curiosity-gap_PAS_static-square_ig_feed",
            "motivo": "Apenas 2 quotes específicas para essa persona — vocab insuficiente.",
            "sugestao_orquestrador": "Adicionar quotes sobre 'creatina + idoso' antes de re-rodar.",
        }
    ]
    jsonschema.Draft7Validator(schema).validate(bank)


def test_fallbacks_pendentes_well_formed_passes(empty_bank):
    schema = _load()
    bank = copy.deepcopy(empty_bank)
    bank["fallbacks_pendentes"] = [
        {"cell_id": "P1_curiosity-gap_PAS_static-square_ig_feed", "tentativas": 3}
    ]
    jsonschema.Draft7Validator(schema).validate(bank)
