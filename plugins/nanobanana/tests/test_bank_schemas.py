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


def _minimal_design_bank() -> dict:
    """Minimal valid consolidated design_bank (Draft 7 shape — Phase 7, D7-04/D7-08)."""
    return {
        "design_run_id": "DW-2026-04-30-creatina-douravita",
        "research_data": "2026-04-30",
        "pipeline_version": "2.0",
        "celulas_problematicas": [],
        "fallbacks_pendentes": [],
        "entries": [
            {
                "id": "DESIGN_001",
                "cell": {
                    "formato": "F121",
                    "hook": "curiosity-gap",
                    "copy_id": "COPY_001",
                    "funnel_stage": "bofu",
                    "placement": "ig_feed",
                    "aspect_ratio": "4:5",
                },
                "color_lock": {
                    "fundo": "#1A1A2E",
                    "texto_principal": "#F8F9FA",
                    "cta_bg": "#E94560",
                    "cta_text": "#FFFFFF",
                },
                "typography": {
                    "headline": {
                        "role": "primaria",
                        "weight": "black",
                        "case": "title",
                        "size_relative": 0.12,
                    }
                },
                "visual_anchors": [],
                "contrast_check": {},
                "rastreabilidade": {},
                "composition": {
                    "layer_priority": ["bg", "product", "headline", "cta"],
                    "product_position": "center",
                    "headline_position": "top",
                },
                "aprovado": True,
                "manual_fallback": False,
            }
        ],
    }


def test_design_bank_schema_accepts_minimal_valid_entry():
    """Phase 7 (D7-04): consolidated Draft 7 shape with composition merged per placement."""
    schema = _load("design_bank.schema.json")
    Draft7Validator(schema).validate(_minimal_design_bank())


def test_design_bank_schema_rejects_color_not_hex():
    """color_lock roles must match ^#[0-9A-Fa-f]{6}$."""
    schema = _load("design_bank.schema.json")
    data = _minimal_design_bank()
    data["entries"][0]["color_lock"]["fundo"] = "red"  # not a hex string
    with pytest.raises(ValidationError):
        Draft7Validator(schema).validate(data)


def test_design_bank_schema_rejects_missing_top_level_required():
    """Phase 7 (D7-04): top-level required keys include design_run_id."""
    schema = _load("design_bank.schema.json")
    data = _minimal_design_bank()
    data.pop("design_run_id")
    with pytest.raises(ValidationError, match="design_run_id"):
        Draft7Validator(schema).validate(data)
