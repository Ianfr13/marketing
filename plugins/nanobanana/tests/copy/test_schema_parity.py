"""Schema parity test — agent-tools.json#/copy_writer ↔ copy_candidate.schema.json.

Load-bearing regression guard (per 06-CONTEXT.md <specifics>):
  • agent-tools.json#/copy_writer/input_schema/properties/candidates/items
    is the LLM contract (Draft 2020-12, used by Anthropic Tool Use).
  • references/schemas/copy_candidate.schema.json is the Python validation
    mirror (Draft 7, jsonschema lib).
  • Drift between them is the single biggest risk surface for Phase 6.
  • Sync enforcement: every required list, enum, pattern, maxLength,
    minLength, additionalProperties:false at every nested object path
    must match 1:1.

When this test fails, fix the STALE side (do not loosen the assertions).
"""

from __future__ import annotations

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
CANDIDATE_SCHEMA_PATH = SCHEMA_DIR / "copy_candidate.schema.json"


# ---------------------------------------------------------------------------
# Loaders
# ---------------------------------------------------------------------------


def _load_agent_candidate_schema() -> dict:
    """Return agent-tools.json#/copy_writer/.../candidates/items (Draft 2020-12)."""
    raw = json.loads(AGENT_TOOLS_PATH.read_text(encoding="utf-8"))
    return raw["copy_writer"]["input_schema"]["properties"]["candidates"]["items"]


def _load_candidate_schema() -> dict:
    """Return copy_candidate.schema.json (Draft 7)."""
    return json.loads(CANDIDATE_SCHEMA_PATH.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# Recursive walk — collects every (json-path, sub-schema-dict) pair
# ---------------------------------------------------------------------------


def _walk(node, path="$"):
    """Yield (path, dict) for every nested dict node in the schema tree.

    Walks both `properties` keys and structural keywords (items,
    patternProperties, anyOf/allOf/oneOf items, etc.).
    """
    if isinstance(node, dict):
        yield path, node
        for k, v in node.items():
            if isinstance(v, (dict, list)):
                yield from _walk(v, f"{path}.{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            if isinstance(v, (dict, list)):
                yield from _walk(v, f"{path}[{i}]")


def _index_by_path(schema: dict) -> dict[str, dict]:
    """Return {path: subschema-dict} for every nested dict in the schema."""
    return {path: node for path, node in _walk(schema)}


# ---------------------------------------------------------------------------
# Self-validation tests
# ---------------------------------------------------------------------------


def test_copy_candidate_self_valid():
    """copy_candidate.schema.json must be a valid Draft 7 schema."""
    schema = _load_candidate_schema()
    assert schema["$schema"] == "http://json-schema.org/draft-07/schema#"
    # Raises if schema is malformed.
    jsonschema.Draft7Validator.check_schema(schema)


def test_agent_tools_copy_writer_loads():
    """Sanity — agent-tools.json#/copy_writer/.../candidates/items exists."""
    items = _load_agent_candidate_schema()
    assert items["type"] == "object"
    assert items.get("additionalProperties") is False
    assert "properties" in items


# ---------------------------------------------------------------------------
# Parity assertions — recursive walk over both schemas
# ---------------------------------------------------------------------------


def test_required_lists_match():
    """Every nested object's `required` list must match between schemas."""
    agent = _index_by_path(_load_agent_candidate_schema())
    cand = _index_by_path(_load_candidate_schema())
    bad: list[str] = []
    for path, node in agent.items():
        if "required" not in node:
            continue
        if path not in cand:
            bad.append(f"{path}: missing in copy_candidate (agent has required={node['required']})")
            continue
        a_req = sorted(node.get("required", []))
        c_req = sorted(cand[path].get("required", []))
        if a_req != c_req:
            bad.append(f"{path}: agent.required={a_req} vs candidate.required={c_req}")
    assert not bad, "Required list drift:\n  " + "\n  ".join(bad)


def test_enums_match():
    """Every `enum` (as a set) at corresponding paths must be identical."""
    agent = _index_by_path(_load_agent_candidate_schema())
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
    agent = _index_by_path(_load_agent_candidate_schema())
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


def test_maxlength_match():
    """Every `maxLength` int at corresponding paths must be identical."""
    agent = _index_by_path(_load_agent_candidate_schema())
    cand = _index_by_path(_load_candidate_schema())
    bad: list[str] = []
    for path, node in agent.items():
        if "maxLength" not in node:
            continue
        if path not in cand or "maxLength" not in cand[path]:
            bad.append(f"{path}: agent.maxLength={node['maxLength']} but candidate has none")
            continue
        if node["maxLength"] != cand[path]["maxLength"]:
            bad.append(f"{path}: agent={node['maxLength']} vs candidate={cand[path]['maxLength']}")
    assert not bad, "maxLength drift:\n  " + "\n  ".join(bad)


def test_minlength_match():
    """Every `minLength` int at corresponding paths must be identical."""
    agent = _index_by_path(_load_agent_candidate_schema())
    cand = _index_by_path(_load_candidate_schema())
    bad: list[str] = []
    for path, node in agent.items():
        if "minLength" not in node:
            continue
        if path not in cand or "minLength" not in cand[path]:
            bad.append(f"{path}: agent.minLength={node['minLength']} but candidate has none")
            continue
        if node["minLength"] != cand[path]["minLength"]:
            bad.append(f"{path}: agent={node['minLength']} vs candidate={cand[path]['minLength']}")
    assert not bad, "minLength drift:\n  " + "\n  ".join(bad)


def _load_bank_entry_schema() -> dict:
    """Return copy_bank.schema.json#/properties/entries/items (Draft 7).

    WR-N2 (Phase 6 re-review): bank entry items must mirror every
    minItems/minLength/required constraint declared on the candidate
    schema (the bank is the published artifact and must enforce the
    stricter — never looser — constraint).
    """
    raw = json.loads(
        (SCHEMA_DIR / "copy_bank.schema.json").read_text(encoding="utf-8")
    )
    return raw["properties"]["entries"]["items"]


def test_minitems_parity_bank_vs_candidate():
    """WR-N2 (Phase 6 re-review): every STRICT `minItems` (>= 1) declared
    in copy_candidate.schema.json must be enforced — at any path — inside
    copy_bank.schema.json#/properties/entries/items.

    Catches drift like the historical missing minItems:1 on
    score_aderencia.centroide_quotes that prior reviews flagged. The
    bank is the published artifact and its constraint must be at least
    as strict as the per-candidate input contract.

    Implementation notes:
      * minItems: 0 is the implicit default — skipped (no real
        constraint, just documenting the array shape).
      * Path matching is by the LEAF property name + its STRICT minItems
        value because bank/candidate wrap the anyOf differently
        (bank gates anyOf on manual_fallback=false via if/then for the
        D6-25 §6.6 escape hatch). What matters is that the bank
        ENFORCES the same lower bound somewhere on that property.
    """
    cand_entries: list[tuple[str, int]] = []
    for path, node in _walk(_load_candidate_schema()):
        m = node.get("minItems")
        if isinstance(m, int) and m >= 1:
            # The leaf property name is the last "$.properties.X" segment.
            # Use the full path's terminal property name as the matching key.
            leaf = path.rsplit(".properties.", 1)[-1]
            cand_entries.append((leaf, m))

    bank_entries: list[tuple[str, int]] = []
    for path, node in _walk(_load_bank_entry_schema()):
        m = node.get("minItems")
        if isinstance(m, int) and m >= 1:
            leaf = path.rsplit(".properties.", 1)[-1]
            bank_entries.append((leaf, m))

    cand_set = set(cand_entries)
    bank_set = set(bank_entries)
    missing = cand_set - bank_set
    assert not missing, (
        "Bank entries.items lacks strict minItems present on candidate:\n  "
        + "\n  ".join(f"{leaf}: minItems>={m}" for leaf, m in sorted(missing))
    )


def test_additional_properties_false_preserved():
    """Every `additionalProperties: false` in agent-tools must also be set in copy_candidate."""
    agent = _index_by_path(_load_agent_candidate_schema())
    cand = _index_by_path(_load_candidate_schema())
    bad: list[str] = []
    for path, node in agent.items():
        if node.get("additionalProperties") is not False:
            continue
        if path not in cand:
            bad.append(f"{path}: agent has additionalProperties:false but path missing in candidate")
            continue
        if cand[path].get("additionalProperties") is not False:
            bad.append(f"{path}: agent has additionalProperties:false; candidate has {cand[path].get('additionalProperties')!r}")
    assert not bad, "additionalProperties:false drift:\n  " + "\n  ".join(bad)


def test_score_aderencia_modelo_const():
    """Caveat #6: score_aderencia.modelo must enforce const 'gemini-embedding-004' on BOTH sides."""
    agent = _load_agent_candidate_schema()
    cand = _load_candidate_schema()
    a_modelo = agent["properties"]["score_aderencia"]["properties"]["modelo"]
    c_modelo = cand["properties"]["score_aderencia"]["properties"]["modelo"]
    assert a_modelo.get("const") == "gemini-embedding-004", (
        f"agent-tools.json modelo missing const: {a_modelo}"
    )
    assert c_modelo.get("const") == "gemini-embedding-004", (
        f"copy_candidate modelo missing const: {c_modelo}"
    )


# ---------------------------------------------------------------------------
# Smoke: schema actually validates a sample candidate
# ---------------------------------------------------------------------------


@pytest.fixture
def candidate_minimal() -> dict:
    """Minimal valid candidate that should pass copy_candidate.schema.json."""
    return {
        "id_provisorio": "tmp-001",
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
                "Headline curta e específica casa com persona P1, "
                "ataca objeção de fadiga sem fazer claim médico proibido."
            ),
        },
        "self_validation": {
            "length_ok": True,
            "pt_br_ok": True,
            "no_proibidos": True,
            "vocabulary_present": True,
            "regex_match": True,
            "sofisticacao_compativel": True,
            "tone_match": True,
            "anti_redundancia_intra_celula": True,
            "placement_compatibility": "compatible",
        },
        "score_aderencia": {
            "valor": 0.91,
            "modelo": "gemini-embedding-004",
            "centroide_quotes": ["Q12", "Q43"],
        },
        "confianca": "high",
    }


def test_candidate_minimal_validates(candidate_minimal):
    schema = _load_candidate_schema()
    jsonschema.Draft7Validator(schema).validate(candidate_minimal)


def test_candidate_rejects_wrong_modelo(candidate_minimal):
    schema = _load_candidate_schema()
    bad = json.loads(json.dumps(candidate_minimal))
    bad["score_aderencia"]["modelo"] = "paraphrase-multilingual-MiniLM-L12-v2"
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


def test_candidate_rejects_missing_required(candidate_minimal):
    schema = _load_candidate_schema()
    bad = json.loads(json.dumps(candidate_minimal))
    bad.pop("confianca")
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


def test_candidate_rejects_self_validation_false(candidate_minimal):
    """All boolean self_validation flags are const true."""
    schema = _load_candidate_schema()
    bad = json.loads(json.dumps(candidate_minimal))
    bad["self_validation"]["length_ok"] = False
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)


def test_candidate_rejects_extra_properties(candidate_minimal):
    schema = _load_candidate_schema()
    bad = json.loads(json.dumps(candidate_minimal))
    bad["random_extra_field"] = "x"
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.Draft7Validator(schema).validate(bad)
