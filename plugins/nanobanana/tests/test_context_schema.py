import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator, ValidationError


SCHEMAS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "references" / "schemas"


def _load_schema():
    return json.loads((SCHEMAS / "context.schema.json").read_text())


def test_context_schema_accepts_minimal_valid_context():
    schema = _load_schema()
    data = {
        "campanha_slug": "creatina-douravita",
        "pipeline_version": "2.0",
        "copy_bank_ref": "copy_bank.yaml",
        "design_bank_ref": "design_bank.yaml",
        "criativos": [
            {"id": "F121-v1", "formato": "C57", "aspect_ratio": "4:5",
             "copy_id": "COPY_001", "design_id": "DESIGN_001"},
        ],
    }
    Draft202012Validator(schema).validate(data)


def test_context_schema_rejects_missing_copy_bank_ref():
    schema = _load_schema()
    data = {
        "campanha_slug": "x", "pipeline_version": "2.0",
        "design_bank_ref": "design_bank.yaml",
        "criativos": [],
    }
    with pytest.raises(ValidationError, match="copy_bank_ref"):
        Draft202012Validator(schema).validate(data)


def test_context_schema_rejects_criativo_missing_id():
    schema = _load_schema()
    data = {
        "campanha_slug": "x", "pipeline_version": "2.0",
        "copy_bank_ref": "x.yaml", "design_bank_ref": "y.yaml",
        "criativos": [{"formato": "C57", "aspect_ratio": "4:5",
                        "copy_id": "C", "design_id": "D"}],
    }
    with pytest.raises(ValidationError, match="id"):
        Draft202012Validator(schema).validate(data)


def test_context_schema_rejects_criativo_with_path_traversal_in_id():
    schema = _load_schema()
    data = {
        "campanha_slug": "x", "pipeline_version": "2.0",
        "copy_bank_ref": "x.yaml", "design_bank_ref": "y.yaml",
        "criativos": [{"id": "../escape", "formato": "C57", "aspect_ratio": "4:5",
                        "copy_id": "C", "design_id": "D"}],
    }
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate(data)


def test_context_schema_rejects_bank_ref_with_traversal():
    schema = _load_schema()
    data = {
        "campanha_slug": "x", "pipeline_version": "2.0",
        "copy_bank_ref": "../../etc/passwd",
        "design_bank_ref": "design_bank.yaml",
        "criativos": [],
    }
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate(data)


def test_context_schema_rejects_bank_ref_absolute_path():
    schema = _load_schema()
    data = {
        "campanha_slug": "x", "pipeline_version": "2.0",
        "copy_bank_ref": "/etc/passwd",
        "design_bank_ref": "design_bank.yaml",
        "criativos": [],
    }
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate(data)


def test_context_schema_rejects_aspect_ratio_zero():
    schema = _load_schema()
    data = {
        "campanha_slug": "x", "pipeline_version": "2.0",
        "copy_bank_ref": "x.yaml", "design_bank_ref": "y.yaml",
        "criativos": [{"id": "F1", "formato": "C57", "aspect_ratio": "0:0",
                        "copy_id": "COPY_X", "design_id": "DESIGN_X"}],
    }
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate(data)


def test_context_schema_rejects_exact_duplicate_criativos():
    schema = _load_schema()
    c = {"id": "F1", "formato": "C57", "aspect_ratio": "4:5",
         "copy_id": "COPY_X", "design_id": "DESIGN_X"}
    data = {
        "campanha_slug": "x", "pipeline_version": "2.0",
        "copy_bank_ref": "x.yaml", "design_bank_ref": "y.yaml",
        "criativos": [c, dict(c)],
    }
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate(data)


def test_context_schema_rejects_typo_at_root():
    """Typos like pipeline_verison must be rejected, not silently ignored."""
    schema = _load_schema()
    data = {
        "campanha_slug": "x", "pipeline_version": "2.0",
        "pipeline_verison": "2.0",  # typo
        "copy_bank_ref": "x.yaml", "design_bank_ref": "y.yaml",
        "criativos": [],
    }
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate(data)


def test_context_schema_rejects_typo_in_criativo():
    """Typos in criativo fields must be rejected."""
    schema = _load_schema()
    data = {
        "campanha_slug": "x", "pipeline_version": "2.0",
        "copy_bank_ref": "x.yaml", "design_bank_ref": "y.yaml",
        "criativos": [{
            "id": "F1", "formato": "C57", "aspect_ratio": "4:5",
            "copy_id": "COPY_X", "design_id": "DESIGN_X",
            "asppect_ratio": "9:16",  # typo
        }],
    }
    with pytest.raises(ValidationError):
        Draft202012Validator(schema).validate(data)
