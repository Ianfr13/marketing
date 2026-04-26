import json
from pathlib import Path
import pytest
from jsonschema import Draft202012Validator, ValidationError


SCHEMAS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "references" / "schemas"


def _load(name: str) -> dict:
    return json.loads((SCHEMAS / name).read_text())


def test_copy_bank_schema_accepts_minimal_valid_entry():
    schema = _load("copy_bank.schema.json")
    data = {"entries": [{
        "id": "COPY_001", "cell": "p1_h_pas_f1_bofu_ig-feed",
        "text_lock": {"headline": "Hello", "cta": "Click"},
        "placement": "ig-feed",
        "aprovado": True,
    }]}
    Draft202012Validator(schema).validate(data)


def test_copy_bank_schema_rejects_missing_text_lock_headline():
    schema = _load("copy_bank.schema.json")
    data = {"entries": [{
        "id": "COPY_001", "cell": "p1_h_pas_f1_bofu_ig-feed",
        "text_lock": {"cta": "Click"},  # missing headline
        "placement": "ig-feed",
        "aprovado": True,
    }]}
    with pytest.raises(ValidationError, match="headline"):
        Draft202012Validator(schema).validate(data)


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
