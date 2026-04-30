"""Schema validation tests for design_bank.schema.json (consolidated bank).

design_bank.yaml is the consolidated artifact assembled by build_design.py from
per-cell cell_*.yaml outputs. UPGRADE from primitive Draft 2020-12 stub
(typography was strings) to full Draft 7 output schema with composition merged
per placement (D7-08, D7-04). One entry per (formato × hook × copy_id × placement).

Note: composition is PRESENT in this schema (post-merge artifact); composition is
PROHIBITED in design_candidate.schema.json (pre-merge agent output, P0.6/D7-11).
The two schemas are intentionally divergent — see test_schema_parity.py W-1 clause.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

import jsonschema
import pytest


SKILL_DIR = (
    Path(__file__).resolve().parent.parent.parent
    / "skills"
    / "generate-ad"
)
SCHEMA_PATH = SKILL_DIR / "references" / "schemas" / "design_bank.schema.json"


# ---------------------------------------------------------------------------
# Loaders + fixtures
# ---------------------------------------------------------------------------


def _load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


@pytest.fixture
def minimal_bank() -> dict:
    """Minimal bank with all top-level required fields and zero entries."""
    return {
        "design_run_id": "DW-2026-04-30-creatina-douravita",
        "research_data": "2026-04-30",
        "pipeline_version": "0.7.0",
        "entries": [],
        "celulas_problematicas": [],
        "fallbacks_pendentes": [],
    }


@pytest.fixture
def full_entry() -> dict:
    """Full valid entry with composition merged per placement."""
    return {
        "id": "DESIGN_F121_curiosity-gap_COPY_001_ig_feed",
        "cell": {
            "formato": "F121",
            "hook": "curiosity-gap",
            "copy_id": "COPY_001",
            "funnel_stage": "tofu",
            "placement": "ig_feed",
            "aspect_ratio": "1:1",
        },
        "color_lock": {
            "fundo": "#FFFFFF",
            "texto_principal": "#0A0A0A",
            "cta_bg": "#D32F2F",
            "cta_text": "#FFFFFF",
        },
        "typography": {
            "headline": {
                "role": "primaria",
                "weight": "bold",
                "case": "title",
                "size_relative": 0.12,
            },
            "cta_button": {},
        },
        "visual_anchors": ["halo dourado discreto"],
        "contrast_check": {
            "headline_vs_fundo": 18.5,
            "cta_text_vs_cta_bg": 5.6,
            "todos_passam": True,
            "nivel": "AA",
        },
        "rastreabilidade": {
            "paleta_origem": "produto.paleta.primaria",
            "tom_aplicado": "premium",
            "hook_origem": "curiosity-gap",
            "racional": "Paleta vermelha de CTA com fundo branco.",
        },
        "composition": {
            "layer_priority": ["bg", "product", "headline", "cta"],
            "product_position": "center",
            "headline_position": "top",
            "safe_top_px": 64,
            "safe_bottom_px": 96,
            "safe_left_px": 48,
            "safe_right_px": 48,
        },
        "aprovado": False,
        "manual_fallback": False,
    }


# ---------------------------------------------------------------------------
# Self-validation
# ---------------------------------------------------------------------------


def test_schema_self_valid():
    """design_bank.schema.json must be a valid Draft 7 schema."""
    schema = _load_schema()
    assert schema["$schema"] == "http://json-schema.org/draft-07/schema#"
    jsonschema.Draft7Validator.check_schema(schema)


def test_schema_uses_draft_7():
    """Sanity check: this is the Draft 7 upgrade (was Draft 2020-12 stub)."""
    schema = _load_schema()
    assert "draft-07" in schema["$schema"]


# ---------------------------------------------------------------------------
# Top-level validation
# ---------------------------------------------------------------------------


def test_minimal_valid_bank_passes(minimal_bank):
    """Empty entries[] but all top-level required keys → validates clean."""
    schema = _load_schema()
    jsonschema.Draft7Validator(schema).validate(minimal_bank)


def test_missing_top_level_required_fails(minimal_bank):
    """Removing 'design_run_id' must raise ValidationError."""
    schema = _load_schema()
    bad = copy.deepcopy(minimal_bank)
    del bad["design_run_id"]
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


def test_top_level_additional_properties_rejected(minimal_bank):
    """Top-level additionalProperties:false."""
    schema = _load_schema()
    bad = copy.deepcopy(minimal_bank)
    bad["random_extra"] = "x"
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


# ---------------------------------------------------------------------------
# Entry validation
# ---------------------------------------------------------------------------


def test_entry_required_fields(minimal_bank, full_entry):
    """Entry without 'cell' must raise ValidationError."""
    schema = _load_schema()
    bad = copy.deepcopy(minimal_bank)
    bad_entry = copy.deepcopy(full_entry)
    del bad_entry["cell"]
    bad["entries"] = [bad_entry]
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


def test_entry_with_composition_per_placement(minimal_bank, full_entry):
    """Entry with composition merged (D7-08) must validate clean — composition is PRESENT here."""
    schema = _load_schema()
    bank = copy.deepcopy(minimal_bank)
    bank["entries"] = [copy.deepcopy(full_entry)]
    jsonschema.Draft7Validator(schema).validate(bank)


def test_entry_id_pattern_valid(minimal_bank, full_entry):
    """id='DESIGN_F121_curiosity-gap_COPY_001_ig_feed' validates."""
    schema = _load_schema()
    bank = copy.deepcopy(minimal_bank)
    entry = copy.deepcopy(full_entry)
    entry["id"] = "DESIGN_F121_curiosity-gap_COPY_001_ig_feed"
    bank["entries"] = [entry]
    jsonschema.Draft7Validator(schema).validate(bank)


def test_entry_id_pattern_invalid(minimal_bank, full_entry):
    """id='design_001' (lowercase prefix) must raise ValidationError."""
    schema = _load_schema()
    bank = copy.deepcopy(minimal_bank)
    entry = copy.deepcopy(full_entry)
    entry["id"] = "design_001"
    bank["entries"] = [entry]
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bank)


def test_color_lock_required_roles_in_entry(minimal_bank, full_entry):
    """Entry color_lock missing 'cta_text' must raise ValidationError."""
    schema = _load_schema()
    bank = copy.deepcopy(minimal_bank)
    entry = copy.deepcopy(full_entry)
    del entry["color_lock"]["cta_text"]
    bank["entries"] = [entry]
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bank)


def test_color_lock_unknown_role_rejected(minimal_bank, full_entry):
    """color_lock additionalProperties:false — unknown roles rejected at bank-entry level too."""
    schema = _load_schema()
    bank = copy.deepcopy(minimal_bank)
    entry = copy.deepcopy(full_entry)
    entry["color_lock"]["border_color"] = "#123456"
    bank["entries"] = [entry]
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bank)


def test_aprovado_default_false(full_entry):
    """`aprovado` is required and defaults to false in fixture; spec §6.6 D6-25 pattern."""
    schema = _load_schema()
    # Required + present + false is OK.
    assert full_entry["aprovado"] is False
    # Schema declares `aprovado` in required so the field MUST be present.
    entry_schema = schema["properties"]["entries"]["items"]
    assert "aprovado" in entry_schema["required"], "aprovado must be required on bank entries"
    # Default annotation present (informational; jsonschema doesn't auto-fill defaults).
    assert entry_schema["properties"]["aprovado"].get("default") is False


# ---------------------------------------------------------------------------
# P0.6 cross-schema sanity: composition is the divergence point between
# design_bank.schema.json (HAS composition) and design_candidate.schema.json
# (FORBIDS composition). This test guards the divergence is intentional and
# stable.
# ---------------------------------------------------------------------------


def test_composition_present_in_bank_schema():
    """D7-08: composition MUST be in entries.items.properties (merged per placement)."""
    schema = _load_schema()
    entry_props = schema["properties"]["entries"]["items"]["properties"]
    assert "composition" in entry_props, (
        "design_bank entries must declare composition (merged per placement, D7-08)"
    )
    composition = entry_props["composition"]
    assert "layer_priority" in composition["required"]
    assert "product_position" in composition["required"]
    assert "headline_position" in composition["required"]


def test_candidate_schema_does_not_have_composition_property():
    """P0.6 (D7-11) cross-check: composition NOT in design_candidate.schema.json properties."""
    candidate_path = SKILL_DIR / "references" / "schemas" / "design_candidate.schema.json"
    candidate = json.loads(candidate_path.read_text(encoding="utf-8"))
    design_props = candidate["properties"]["design"]["properties"]
    assert "composition" not in design_props, (
        "design_candidate.schema.json design block must NOT have composition property "
        "— P0.6 enforcement (D7-11)."
    )
