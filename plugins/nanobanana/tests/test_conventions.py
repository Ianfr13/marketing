import pytest
from lib.conventions import (
    CAMPAIGN_SLUG_RE,
    CELL_ID_RE,
    COPY_ID_RE,
    DESIGN_ID_RE,
    CRIATIVO_ID_RE,
    TRACE_ID_RE,
    PIPELINE_VERSION_RE,
    assert_valid_slug,
    assert_valid_cell_id,
    assert_valid_relative_path,
)
from lib.errors import ConventionViolation


@pytest.mark.parametrize("slug", [
    "creatina-douravita",
    "abc123",
    "douravita-2026-launch",
])
def test_slug_accepts(slug):
    assert_valid_slug(slug)


@pytest.mark.parametrize("slug", [
    "",
    "ab",                      # too short
    "-creatina",               # leading hyphen
    "creatina-",               # trailing hyphen
    "creatina_douravita",      # underscore
    "Creatina",                # uppercase
    "x" * 51,                  # too long
])
def test_slug_rejects(slug):
    with pytest.raises(ConventionViolation):
        assert_valid_slug(slug)


def test_cell_id_accepts():
    cid = "p1_curiosity-gap_pas_f1xx-price_bofu_ig-feed"
    assert_valid_cell_id(cid)


@pytest.mark.parametrize("cid", [
    "p1_curiosity-gap_pas_f1xx-price_bofu",            # 5 dimensions, need 6
    "p1_curiosity-gap_pas_f1xx-price_bofu_ig-feed_x",  # 7 dimensions
    "P1_curiosity_pas_f1_bofu_ig",                     # uppercase
    "p1_curiosity_pas_f1_bofu_ig_",                    # trailing _
])
def test_cell_id_rejects(cid):
    with pytest.raises(ConventionViolation):
        assert_valid_cell_id(cid)


@pytest.mark.parametrize("path", [
    "copy_bank/cell_x.yaml",
    "prompts/abc12345-F121-v1.txt",
    "output/abc12345-F121-v1.png",
])
def test_relative_path_accepts(path):
    assert_valid_relative_path(path)


@pytest.mark.parametrize("path", [
    "/abs/path",
    "~/home",
    "../escape",
    "x/../y",
    "x\x00y",         # NUL byte
    "",
])
def test_relative_path_rejects(path):
    with pytest.raises(ConventionViolation):
        assert_valid_relative_path(path)


def test_trace_id_regex():
    assert TRACE_ID_RE.fullmatch("creatina-douravita-p1-curiosity-gap-pas-f1xx-price-bofu-ig-feed-1714058400")
    assert not TRACE_ID_RE.fullmatch("Creatina-X")
    assert not TRACE_ID_RE.fullmatch("a_b")  # underscore


def test_pipeline_state_schema_loads_and_validates_minimal():
    import json
    from pathlib import Path
    from jsonschema import Draft202012Validator

    schema_path = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "references" / "schemas" / "pipeline_state.schema.json"
    schema = json.loads(schema_path.read_text())
    Draft202012Validator.check_schema(schema)

    minimal = {
        "_warning": "Mutate ONLY via lib/pipeline_state.py. Direct edits invalidate _checksum_sha256 and abort next read.",
        "_checksum_sha256": "0" * 64,
        "campanha_slug": "creatina-douravita",
        "pipeline_version": "2.0",
        "context_hash": None,
        "trace_id_root": "creatina-douravita-2026-04-25T14:00:00",
        "created_at": "2026-04-25T14:00:00.000Z",
        "updated_at": "2026-04-25T14:00:00.000Z",
        "phases": {
            "phase_1_research": {"status": "pending"},
            "phase_2_briefing": {"status": "pending"},
            "phase_3_matriz":   {"status": "pending"},
            "phase_3a_copy":    {"status": "pending"},
            "phase_3b_design":  {"status": "pending"},
            "phase_4_validate": {"status": "pending"},
            "phase_5_generate": {"status": "pending"},
        },
        "celulas": {},
        "alerts": [],
    }
    Draft202012Validator(schema).validate(minimal)


def test_pipeline_state_schema_rejects_float_cost():
    import json
    from pathlib import Path
    from jsonschema import Draft202012Validator, ValidationError
    import pytest as _p

    schema_path = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "references" / "schemas" / "pipeline_state.schema.json"
    schema = json.loads(schema_path.read_text())

    bad = {
        "_warning": "x", "_checksum_sha256": "0"*64,
        "campanha_slug": "creatina-douravita", "pipeline_version": "2.0",
        "context_hash": None,
        "trace_id_root": "creatina-douravita-x",
        "created_at": "2026-04-25T14:00:00.000Z",
        "updated_at": "2026-04-25T14:00:00.000Z",
        "phases": {
            "phase_1_research": {"status": "completed", "cost_usd": 14.27},  # float, must be string
            "phase_2_briefing": {"status": "pending"}, "phase_3_matriz": {"status": "pending"},
            "phase_3a_copy": {"status": "pending"}, "phase_3b_design": {"status": "pending"},
            "phase_4_validate": {"status": "pending"}, "phase_5_generate": {"status": "pending"},
        },
        "celulas": {}, "alerts": [],
    }
    with _p.raises(ValidationError):
        Draft202012Validator(schema).validate(bad)


def test_pipeline_state_schema_rejects_extra_fields_on_phase():
    import json
    from pathlib import Path
    from jsonschema import Draft202012Validator, ValidationError
    import pytest as _p

    schema_path = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "references" / "schemas" / "pipeline_state.schema.json"
    schema = json.loads(schema_path.read_text())

    bad = {
        "_warning": "x", "_checksum_sha256": "0" * 64,
        "campanha_slug": "creatina-douravita", "pipeline_version": "2.0",
        "context_hash": None,
        "trace_id_root": "x",
        "created_at": "2026-04-25T14:00:00.000Z",
        "updated_at": "2026-04-25T14:00:00.000Z",
        "phases": {
            "phase_1_research": {"status": "pending", "float_backdoor": 0.1},
            "phase_2_briefing": {"status": "pending"}, "phase_3_matriz": {"status": "pending"},
            "phase_3a_copy": {"status": "pending"}, "phase_3b_design": {"status": "pending"},
            "phase_4_validate": {"status": "pending"}, "phase_5_generate": {"status": "pending"},
        },
        "celulas": {}, "alerts": [],
    }
    with _p.raises(ValidationError):
        Draft202012Validator(schema).validate(bad)
