import json
from pathlib import Path
import pytest
from jsonschema import Draft202012Validator, Draft7Validator, ValidationError


SCHEMAS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "references" / "schemas"


def _load(name: str) -> dict:
    return json.loads((SCHEMAS / name).read_text())


def _minimal_copy_bank() -> dict:
    """Minimal valid consolidated copy_bank (Draft 7 shape — Phase 6, D6-04)."""
    return {
        "copy_run_id": "CW-2026-04-30-creatina-douravita",
        "research_data": "2026-04-25",
        "pipeline_version": "2.0",
        "celulas_problematicas": [],
        "fallbacks_pendentes": [],
        "entries": [
            {
                "id": "COPY_001",
                "cell": {
                    "persona": "P1",
                    "hook": "curiosity-gap",
                    "framework": "PAS",
                    "formato_familia": "static-square",
                    "funnel_stage": "bofu",
                    "placement": "ig_feed",
                },
                "text_lock": {"headline": "Hello", "cta_button": "Click"},
                "rastreabilidade": {
                    "vocabulario_in": ["energia"],
                    "template_usado": "pas-v1",
                    "racional": (
                        "Racional suficientemente longo para passar do "
                        "minLength 50 do schema."
                    ),
                },
                "score_aderencia": {
                    "valor": 0.9,
                    "modelo": "gemini-embedding-004",
                    "centroide_quotes": ["Q12"],
                },
                "confianca": "high",
                "aprovado": True,
                "manual_fallback": False,
            }
        ],
    }


def test_copy_bank_schema_accepts_minimal_valid_entry():
    schema = _load("copy_bank.schema.json")
    Draft7Validator(schema).validate(_minimal_copy_bank())


def test_copy_bank_schema_rejects_missing_top_level_required():
    """Top-level required keys: copy_run_id is one of them (D6-04 expansion)."""
    schema = _load("copy_bank.schema.json")
    data = _minimal_copy_bank()
    data.pop("copy_run_id")
    with pytest.raises(ValidationError, match="copy_run_id"):
        Draft7Validator(schema).validate(data)


def test_design_bank_schema_accepts_minimal_valid_entry():
    schema = _load("design_bank.schema.json")
    data = {"entries": [{
        "id": "DESIGN_001", "cell": "p1_h_pas_f1_bofu_ig-feed",
        "color_lock": ["#1A1A2E", "#E94560", "#F8F9FA"],
        "typography": {"headline_font": "Montserrat Black", "body_font": "Inter Regular"},
        "aprovado": True,
    }]}
    Draft202012Validator(schema).validate(data)


def test_design_bank_schema_rejects_color_not_hex():
    schema = _load("design_bank.schema.json")
    data = {"entries": [{
        "id": "DESIGN_001", "cell": "x",
        "color_lock": ["red"],  # not a hex string
        "typography": {"headline_font": "X", "body_font": "Y"},
        "aprovado": True,
    }]}
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate(data)
