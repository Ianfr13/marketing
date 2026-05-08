"""Phase 9.4 Plan 04 — visual_concept schema contract.

Asserts visual_concept lands as a REQUIRED field in both:
  - references/agent-tools.json#/design_writer/input_schema (Draft 2020-12)
  - references/schemas/design_candidate.schema.json (Draft 7)

The schema parity walker `tests/design/test_schema_parity.py` enforces
nested-shape sync; these tests assert the visual_concept-specific contract:
required, additionalProperties:false, hero_id pattern, scene_description
length bounds, supporting_elements arrays.
"""
from __future__ import annotations

import json
from pathlib import Path

import jsonschema
import pytest


SKILL_DIR = (
    Path(__file__).resolve().parent.parent
    / "skills" / "generate-ad"
)
AGENT_TOOLS = SKILL_DIR / "references" / "agent-tools.json"
CANDIDATE = SKILL_DIR / "references" / "schemas" / "design_candidate.schema.json"


def _load_design_block_agent() -> dict:
    raw = json.loads(AGENT_TOOLS.read_text(encoding="utf-8"))
    return raw["design_writer"]["input_schema"]["properties"]["design"]


def _load_design_block_candidate() -> dict:
    raw = json.loads(CANDIDATE.read_text(encoding="utf-8"))
    return raw["properties"]["design"]


@pytest.mark.parametrize("loader", [_load_design_block_agent, _load_design_block_candidate])
def test_visual_concept_is_in_design_required(loader):
    block = loader()
    assert "visual_concept" in block.get("required", []), (
        "visual_concept must be in design.required (architectural mandate, Plan 09.4-04)"
    )


@pytest.mark.parametrize("loader", [_load_design_block_agent, _load_design_block_candidate])
def test_visual_concept_property_shape(loader):
    block = loader()
    vc = block["properties"]["visual_concept"]
    assert vc["type"] == "object"
    assert vc["additionalProperties"] is False
    assert sorted(vc["required"]) == sorted([
        "hero_id", "scene_description", "supporting_elements_used", "avoided",
    ])


@pytest.mark.parametrize("loader", [_load_design_block_agent, _load_design_block_candidate])
def test_visual_concept_hero_id_pattern(loader):
    block = loader()
    hero = block["properties"]["visual_concept"]["properties"]["hero_id"]
    assert hero["type"] == "string"
    # Matches designer_brief.schema.json hero_options[].id pattern
    assert hero["pattern"] == r"^[a-z][a-z0-9_-]*$"


@pytest.mark.parametrize("loader", [_load_design_block_agent, _load_design_block_candidate])
def test_visual_concept_scene_description_bounds(loader):
    block = loader()
    sd = block["properties"]["visual_concept"]["properties"]["scene_description"]
    assert sd["type"] == "string"
    assert sd["minLength"] == 30
    assert sd["maxLength"] == 1000


@pytest.mark.parametrize("loader", [_load_design_block_agent, _load_design_block_candidate])
def test_visual_concept_supporting_elements_used_array(loader):
    block = loader()
    sup = block["properties"]["visual_concept"]["properties"]["supporting_elements_used"]
    assert sup["type"] == "array"
    assert sup["items"]["type"] == "string"


@pytest.mark.parametrize("loader", [_load_design_block_agent, _load_design_block_candidate])
def test_visual_concept_avoided_array(loader):
    block = loader()
    av = block["properties"]["visual_concept"]["properties"]["avoided"]
    assert av["type"] == "array"
    assert av["items"]["type"] == "string"


def test_candidate_schema_rejects_missing_visual_concept():
    """jsonschema validation: a candidate without visual_concept is rejected."""
    schema = json.loads(CANDIDATE.read_text(encoding="utf-8"))
    bad = {
        "cell_processada": {
            "formato": "F121",
            "hook": "social-proof",
            "copy_id": "COPY_001",
            "funnel_stage": "bofu",
            "placements_alvo": ["ig_feed"],
        },
        "design": {
            "color_lock": {
                "fundo": "#000000",
                "texto_principal": "#FFFFFF",
                "cta_bg": "#FF0000",
                "cta_text": "#FFFFFF",
            },
            "typography": {
                "headline": {"role": "primaria", "weight": "bold", "case": "uppercase", "size_relative": 0.1},
                "cta_button": {},
            },
            "visual_anchors": ["halo central"],
            "contrast_check": {
                "headline_vs_fundo": 5.0,
                "cta_text_vs_cta_bg": 5.0,
                "todos_passam": True,
                "nivel": "AA",
            },
            "rastreabilidade": {
                "paleta_origem": "x", "tom_aplicado": "y", "hook_origem": "z",
                "racional": "x" * 100,
            },
            "self_validation": {
                "paleta_dentro_do_permitido": True, "paleta_evita_proibidas": True,
                "contraste_minimo_AA": True, "schema_formato_respeitado": True,
                "safe_zones_aplicadas": True, "composition_AR_correto": True,
                "anti_redundancia_intra_campanha": True,
            },
            "confianca": "high",
            # visual_concept omitted — must be rejected
        },
        "diagnostico": {
            "tempo_gerar_segundos": 5,
            "tentativas_internas": 1,
            "contraste_minimo": "5.2",
        },
    }
    validator = jsonschema.Draft7Validator(schema)
    errors = list(validator.iter_errors(bad))
    assert errors, "Candidate without visual_concept must be rejected"
    # Specifically: design.required violation
    assert any("visual_concept" in str(e.message) for e in errors)


def test_candidate_schema_accepts_well_formed_visual_concept():
    schema = json.loads(CANDIDATE.read_text(encoding="utf-8"))
    good = {
        "cell_processada": {
            "formato": "F121",
            "hook": "social-proof",
            "copy_id": "COPY_001",
            "funnel_stage": "bofu",
            "placements_alvo": ["ig_feed"],
        },
        "design": {
            "color_lock": {
                "fundo": "#000000",
                "texto_principal": "#FFFFFF",
                "cta_bg": "#FF0000",
                "cta_text": "#FFFFFF",
            },
            "typography": {
                "headline": {"role": "primaria", "weight": "bold", "case": "uppercase", "size_relative": 0.1},
                "cta_button": {},
            },
            "visual_anchors": ["halo central"],
            "contrast_check": {
                "headline_vs_fundo": 5.0,
                "cta_text_vs_cta_bg": 5.0,
                "todos_passam": True,
                "nivel": "AA",
            },
            "rastreabilidade": {
                "paleta_origem": "x", "tom_aplicado": "y", "hook_origem": "z",
                "racional": "x" * 100,
            },
            "self_validation": {
                "paleta_dentro_do_permitido": True, "paleta_evita_proibidas": True,
                "contraste_minimo_AA": True, "schema_formato_respeitado": True,
                "safe_zones_aplicadas": True, "composition_AR_correto": True,
                "anti_redundancia_intra_campanha": True,
            },
            "confianca": "high",
            "visual_concept": {
                "hero_id": "price-drop",
                "scene_description": "Pote Douravita centro-esquerda em studio com luz hard 45° e preço novo gigante à direita.",
                "supporting_elements_used": ["price-tag-strikethrough"],
                "avoided": ["gibberish-bottle-label", "neon-yellow-explosion"],
            },
        },
        "diagnostico": {
            "tempo_gerar_segundos": 5,
            "tentativas_internas": 1,
            "contraste_minimo": "5.2",
        },
    }
    validator = jsonschema.Draft7Validator(schema)
    errors = list(validator.iter_errors(good))
    assert not errors, f"Well-formed candidate rejected: {[e.message for e in errors]}"


def test_visual_concept_rejects_extra_property():
    schema = json.loads(CANDIDATE.read_text(encoding="utf-8"))
    bad_vc = {
        "hero_id": "price-drop",
        "scene_description": "x" * 50,
        "supporting_elements_used": [],
        "avoided": [],
        "rogue_field": "should be rejected",
    }
    # Validate just the visual_concept subschema
    vc_schema = schema["properties"]["design"]["properties"]["visual_concept"]
    validator = jsonschema.Draft7Validator(vc_schema)
    errors = list(validator.iter_errors(bad_vc))
    assert errors, "additionalProperties:false should reject rogue_field"
