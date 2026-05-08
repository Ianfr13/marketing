"""Parity tests: agent-tools.json#/design_writer ↔ design_candidate.schema.json.

SCOPE (W-1 explicit):
  - agent-tools.json#/design_writer (Draft 2020-12, Anthropic Tool Use contract)
  - references/schemas/design_candidate.schema.json (Draft 7, Python local validation)

Does NOT walk references/schemas/design_bank.schema.json. The design_bank schema is
the consolidated post-merge schema (composition merged per placement); it is NOT
the agent's output schema and is intentionally a superset. Walking it here would
produce false-positive parity failures.

Load-bearing regression guard (D7-26): drift between the two schemas above breaks
runtime silently — `agent-tools.json#/design_writer` is the LLM Tool Use contract
(Anthropic enforces) while `design_candidate.schema.json` is the Python validation
mirror (jsonschema lib, used by `validate_design_external.py`). Sync enforcement:
every required list, enum, pattern, maxLength, minLength, minimum, maximum, const,
and `additionalProperties: false` at every nested object path must match 1:1.

Additionally enforces P0.6 (D7-11): the literal key `composition` MUST NOT appear
anywhere inside the agent output schema (design block has additionalProperties:false
plus no composition property). composition is determinística and merged by the
orchestrator from `<formato>.schema.json#/composition.<AR>` post-build.

When this test fails, fix the STALE side. Do NOT loosen the assertions.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path

import jsonschema
import pytest


SKILL_DIR = (
    Path(__file__).resolve().parent.parent.parent
    / "skills"
    / "generate-ad"
)
SCHEMA_DIR = SKILL_DIR / "references" / "schemas"
AGENT_TOOLS_PATH = SKILL_DIR / "references" / "agent-tools.json"
CANDIDATE_SCHEMA_PATH = SCHEMA_DIR / "design_candidate.schema.json"


# ---------------------------------------------------------------------------
# Loaders
# ---------------------------------------------------------------------------


def _load_agent_design_input_schema() -> dict:
    """Return agent-tools.json#/design_writer/input_schema (Draft 2020-12)."""
    raw = json.loads(AGENT_TOOLS_PATH.read_text(encoding="utf-8"))
    return raw["design_writer"]["input_schema"]


def _load_candidate_schema() -> dict:
    """Return design_candidate.schema.json (Draft 7)."""
    return json.loads(CANDIDATE_SCHEMA_PATH.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# Recursive walk — collects every (json-path, sub-schema-dict) pair
# ---------------------------------------------------------------------------


def _walk_objects(node, path="$"):
    """Yield (path, dict) for every nested dict node in the schema tree.

    Walks both `properties` keys and structural keywords (items,
    patternProperties, anyOf/allOf/oneOf items, etc.).
    """
    if isinstance(node, dict):
        yield path, node
        for k, v in node.items():
            if isinstance(v, (dict, list)):
                yield from _walk_objects(v, f"{path}.{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            if isinstance(v, (dict, list)):
                yield from _walk_objects(v, f"{path}[{i}]")


def _index_by_path(schema: dict) -> dict[str, dict]:
    """Return {path: subschema-dict} for every nested dict in the schema."""
    return {path: node for path, node in _walk_objects(schema)}


# ---------------------------------------------------------------------------
# Self-validation tests
# ---------------------------------------------------------------------------


def test_design_candidate_self_valid():
    """design_candidate.schema.json must be a valid Draft 7 schema."""
    schema = _load_candidate_schema()
    assert schema["$schema"] == "http://json-schema.org/draft-07/schema#"
    # Raises SchemaError if schema is malformed.
    jsonschema.Draft7Validator.check_schema(schema)


def test_agent_tools_design_writer_loads():
    """Sanity — agent-tools.json#/design_writer/input_schema exists with expected shape."""
    s = _load_agent_design_input_schema()
    assert s["type"] == "object"
    assert s.get("additionalProperties") is False
    assert "properties" in s
    assert set(s["required"]) == {"cell_processada", "design", "diagnostico"}


# ---------------------------------------------------------------------------
# Parity assertions — recursive walk over both schemas
# ---------------------------------------------------------------------------


def test_required_lists_match():
    """Every nested object's `required` list must match between schemas."""
    agent = _index_by_path(_load_agent_design_input_schema())
    cand = _index_by_path(_load_candidate_schema())
    bad: list[str] = []
    for path, node in agent.items():
        if "required" not in node:
            continue
        if path not in cand:
            bad.append(f"{path}: missing in design_candidate (agent has required={node['required']})")
            continue
        a_req = sorted(node.get("required", []))
        c_req = sorted(cand[path].get("required", []))
        if a_req != c_req:
            bad.append(f"{path}: agent.required={a_req} vs candidate.required={c_req}")
    assert not bad, "Required list drift:\n  " + "\n  ".join(bad)


def test_enums_match():
    """Every `enum` (as a set) at corresponding paths must be identical."""
    agent = _index_by_path(_load_agent_design_input_schema())
    cand = _index_by_path(_load_candidate_schema())
    bad: list[str] = []
    for path, node in agent.items():
        if "enum" not in node:
            continue
        if path not in cand or "enum" not in cand[path]:
            bad.append(f"{path}: agent has enum={node['enum']} but candidate is missing enum")
            continue
        a_enum = set(node["enum"])
        c_enum = set(cand[path]["enum"])
        if a_enum != c_enum:
            bad.append(f"{path}: agent={sorted(a_enum)} vs candidate={sorted(c_enum)}")
    assert not bad, "Enum drift:\n  " + "\n  ".join(bad)


def test_patterns_match():
    """Every `pattern` string at corresponding paths must be identical."""
    agent = _index_by_path(_load_agent_design_input_schema())
    cand = _index_by_path(_load_candidate_schema())
    bad: list[str] = []
    for path, node in agent.items():
        if "pattern" not in node:
            continue
        if path not in cand or "pattern" not in cand[path]:
            bad.append(f"{path}: agent.pattern={node['pattern']!r} but candidate has none")
            continue
        if node["pattern"] != cand[path]["pattern"]:
            bad.append(f"{path}: agent={node['pattern']!r} vs candidate={cand[path]['pattern']!r}")
    assert not bad, "Pattern drift:\n  " + "\n  ".join(bad)


def test_maxlength_minlength_match():
    """Every maxLength/minLength int at corresponding paths must be identical."""
    agent = _index_by_path(_load_agent_design_input_schema())
    cand = _index_by_path(_load_candidate_schema())
    bad: list[str] = []
    for keyword in ("maxLength", "minLength"):
        for path, node in agent.items():
            if keyword not in node:
                continue
            if path not in cand or keyword not in cand[path]:
                bad.append(f"{path}: agent.{keyword}={node[keyword]} but candidate has none")
                continue
            if node[keyword] != cand[path][keyword]:
                bad.append(f"{path}: agent.{keyword}={node[keyword]} vs candidate.{keyword}={cand[path][keyword]}")
    assert not bad, "maxLength/minLength drift:\n  " + "\n  ".join(bad)


def test_minimum_maximum_match():
    """Every minimum/maximum number at corresponding paths must be identical."""
    agent = _index_by_path(_load_agent_design_input_schema())
    cand = _index_by_path(_load_candidate_schema())
    bad: list[str] = []
    for keyword in ("minimum", "maximum"):
        for path, node in agent.items():
            if keyword not in node:
                continue
            if path not in cand or keyword not in cand[path]:
                bad.append(f"{path}: agent.{keyword}={node[keyword]} but candidate has none")
                continue
            if node[keyword] != cand[path][keyword]:
                bad.append(f"{path}: agent.{keyword}={node[keyword]} vs candidate.{keyword}={cand[path][keyword]}")
    assert not bad, "minimum/maximum drift:\n  " + "\n  ".join(bad)


def test_const_values_match():
    """Every `const` value at corresponding paths must be identical."""
    agent = _index_by_path(_load_agent_design_input_schema())
    cand = _index_by_path(_load_candidate_schema())
    bad: list[str] = []
    for path, node in agent.items():
        if "const" not in node:
            continue
        if path not in cand or "const" not in cand[path]:
            bad.append(f"{path}: agent.const={node['const']!r} but candidate has none")
            continue
        if node["const"] != cand[path]["const"]:
            bad.append(f"{path}: agent.const={node['const']!r} vs candidate.const={cand[path]['const']!r}")
    assert not bad, "const drift:\n  " + "\n  ".join(bad)


def test_additionalproperties_false_preserved():
    """Every `additionalProperties: false` in agent-tools must also be set in candidate."""
    agent = _index_by_path(_load_agent_design_input_schema())
    cand = _index_by_path(_load_candidate_schema())
    bad: list[str] = []
    for path, node in agent.items():
        if node.get("additionalProperties") is not False:
            continue
        if path not in cand:
            bad.append(f"{path}: agent has additionalProperties:false but path missing in candidate")
            continue
        if cand[path].get("additionalProperties") is not False:
            bad.append(
                f"{path}: agent has additionalProperties:false; candidate has "
                f"{cand[path].get('additionalProperties')!r}"
            )
    assert not bad, "additionalProperties:false drift:\n  " + "\n  ".join(bad)


# ---------------------------------------------------------------------------
# P0.6 enforcement (D7-11) — composition is PROHIBITED in the agent schema
# ---------------------------------------------------------------------------


def test_no_composition_anywhere_in_design_block():
    """D7-11: composition is PROHIBITED in the agent output schema.

    Walks the entire candidate schema and asserts that no `properties` dict
    contains the key 'composition' and no `required` list mentions it. The
    `design` block has additionalProperties:false, so a runtime emission of
    composition would already be rejected by jsonschema, but this test guards
    against a future editor inadvertently adding `composition` to properties.
    """
    schema = _load_candidate_schema()
    bad: list[str] = []
    for path, node in _walk_objects(schema):
        if not isinstance(node, dict):
            continue
        props = node.get("properties")
        if isinstance(props, dict) and "composition" in props:
            bad.append(f"{path}.properties.composition: P0.6 violation (D7-11)")
        req = node.get("required")
        if isinstance(req, list) and "composition" in req:
            bad.append(f"{path}.required: includes 'composition' — P0.6 violation")
    assert not bad, (
        "composition appears in design_candidate.schema.json — P0.6 (D7-11) violation:\n  "
        + "\n  ".join(bad)
    )


def test_color_lock_required_4_optional_6():
    """color_lock has exactly 4 required roles + 6 optional roles, additionalProperties:false."""
    schema = _load_candidate_schema()
    color_lock = schema["properties"]["design"]["properties"]["color_lock"]
    assert color_lock.get("additionalProperties") is False, "color_lock must lock unknown roles"
    required = sorted(color_lock["required"])
    assert required == sorted(["fundo", "texto_principal", "cta_bg", "cta_text"]), (
        f"color_lock.required drift: {required}"
    )
    props_keys = set(color_lock["properties"].keys())
    expected = set(required) | {
        "preco_destaque",
        "acento_secundario",
        "headline_destaque",
        "split_left_bg",
        "split_right_bg",
        "stat_destaque",
    }
    assert props_keys == expected, (
        f"color_lock.properties drift. Got {sorted(props_keys)}, want {sorted(expected)}"
    )
    # Every role pattern is hex 6-char.
    for role, sub in color_lock["properties"].items():
        assert sub.get("pattern") == r"^#[0-9A-Fa-f]{6}$", (
            f"color_lock.{role} missing/bad hex pattern: {sub}"
        )


def test_self_validation_const_true_on_six_keys():
    """self_validation has const:true on the 6 hard checks (anti_redundancia is plain bool)."""
    schema = _load_candidate_schema()
    sv = schema["properties"]["design"]["properties"]["self_validation"]["properties"]
    const_true_keys = {
        "paleta_dentro_do_permitido",
        "paleta_evita_proibidas",
        "contraste_minimo_AA",
        "schema_formato_respeitado",
        "safe_zones_aplicadas",
        "composition_AR_correto",
    }
    for k in const_true_keys:
        assert sv[k].get("const") is True, f"self_validation.{k} must be const:true; got {sv[k]}"
    # anti_redundancia_intra_campanha is plain boolean (no const).
    assert "const" not in sv["anti_redundancia_intra_campanha"], (
        "anti_redundancia_intra_campanha must NOT be const (plain boolean)"
    )


def test_contrast_minimums():
    """contrast_check headline/cta minima 4.5; nivel enum [AA, AAA]; todos_passam const:true."""
    schema = _load_candidate_schema()
    cc = schema["properties"]["design"]["properties"]["contrast_check"]["properties"]
    assert cc["headline_vs_fundo"]["minimum"] == 4.5
    assert cc["cta_text_vs_cta_bg"]["minimum"] == 4.5
    assert sorted(cc["nivel"]["enum"]) == ["AA", "AAA"]
    assert cc["todos_passam"].get("const") is True


def test_rastreabilidade_racional_minlength_80():
    """rastreabilidade.racional must require minLength 80."""
    schema = _load_candidate_schema()
    racional = (
        schema["properties"]["design"]
        ["properties"]["rastreabilidade"]
        ["properties"]["racional"]
    )
    assert racional.get("minLength") == 80, f"racional minLength drift: {racional}"


# ---------------------------------------------------------------------------
# W-1 scope clarity — module docstring must contain "Does NOT walk"
# ---------------------------------------------------------------------------


def test_module_docstring_states_scope_explicitly():
    """W-1: file docstring must contain the literal 'Does NOT walk' clause so future
    editors don't accidentally extend the walker to design_bank.schema.json.

    Uses ast.parse on this file's source so the test does NOT depend on the
    `tests.design` package being importable (07-01 owns __init__.py).
    """
    src = Path(__file__).read_text(encoding="utf-8")
    module = ast.parse(src)
    doc = ast.get_docstring(module) or ""
    assert "Does NOT walk" in doc, (
        "Parity scope clarity: module docstring must contain literal 'Does NOT walk' "
        "to bound parity to agent-tools ↔ design_candidate (W-1)."
    )


# ---------------------------------------------------------------------------
# Smoke: schema actually validates a sample candidate
# ---------------------------------------------------------------------------


@pytest.fixture
def candidate_minimal() -> dict:
    """Minimal valid design candidate that should pass design_candidate.schema.json."""
    return {
        "cell_processada": {
            "formato": "F121",
            "hook": "curiosity-gap",
            "copy_id": "COPY_001",
            "funnel_stage": "tofu",
            "placements_alvo": ["ig_feed", "ig_stories"],
        },
        "design": {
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
            "visual_anchors": ["halo dourado discreto sobre o produto"],
            "contrast_check": {
                "headline_vs_fundo": 18.5,
                "cta_text_vs_cta_bg": 5.6,
                "todos_passam": True,
                "nivel": "AA",
            },
            "rastreabilidade": {
                "paleta_origem": "produto.paleta.primaria",
                "tom_aplicado": "premium-cientifico",
                "hook_origem": "curiosity-gap",
                "racional": (
                    "Paleta vermelha de CTA com fundo branco maximiza contraste "
                    "(>4.5) e mantém alinhamento com voz premium-cientifica do produto."
                ),
            },
            "self_validation": {
                "paleta_dentro_do_permitido": True,
                "paleta_evita_proibidas": True,
                "contraste_minimo_AA": True,
                "schema_formato_respeitado": True,
                "safe_zones_aplicadas": True,
                "composition_AR_correto": True,
                "anti_redundancia_intra_campanha": True,
            },
            "confianca": "high",
            "visual_concept": {
                "hero_id": "default-hero",
                "scene_description": (
                    "Premium suplemento Douravita centro do frame com soft "
                    "diffused light editorial e drop shadow sutil 45 graus."
                ),
                "supporting_elements_used": [],
                "avoided": [],
            },
        },
        "diagnostico": {
            "tempo_gerar_segundos": 12,
            "tentativas_internas": 1,
            "contraste_minimo": "AA",
        },
    }


def test_candidate_minimal_validates(candidate_minimal):
    schema = _load_candidate_schema()
    jsonschema.Draft7Validator(schema).validate(candidate_minimal)


def test_candidate_rejects_extra_properties_in_design(candidate_minimal):
    """design block has additionalProperties:false — extra fields must be rejected."""
    schema = _load_candidate_schema()
    bad = json.loads(json.dumps(candidate_minimal))
    bad["design"]["composition"] = {"layer_priority": ["bg", "fg"]}
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


def test_candidate_rejects_unknown_color_role(candidate_minimal):
    """color_lock additionalProperties:false — unknown roles must be rejected."""
    schema = _load_candidate_schema()
    bad = json.loads(json.dumps(candidate_minimal))
    bad["design"]["color_lock"]["border_color"] = "#123456"
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


def test_candidate_rejects_self_validation_false(candidate_minimal):
    """The 6 hard self_validation flags are const:true."""
    schema = _load_candidate_schema()
    bad = json.loads(json.dumps(candidate_minimal))
    bad["design"]["self_validation"]["paleta_dentro_do_permitido"] = False
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)
