"""Schema-shape tests for `references/schemas/research_actor_input.schema.json`.

This is the contract that closes PESQUISAR-GAPS G8 part 1: every Apify actor
input dict produced by `lib.research_sources.build_actor_input` must validate
against this schema. Generic queries (no subreddit lock, no language filter)
become structurally impossible.

Strictness rules (mirror voz_cliente.schema.json conventions):
  - $schema = https://json-schema.org/draft/2020-12/schema
  - additionalProperties: false at every nested object
  - All array fields use minItems: 1 (no empty lists silently accepted)
  - Bounded ints carry an explicit `minimum` (e.g. minScore >= 0)
"""

from __future__ import annotations

import json
from pathlib import Path

import jsonschema
import pytest
from jsonschema import Draft202012Validator


SCHEMA_PATH = (
    Path(__file__).resolve().parents[2]
    / "skills"
    / "generate-ad"
    / "references"
    / "schemas"
    / "research_actor_input.schema.json"
)


# ---------------------------------------------------------------------------
# File existence + meta-schema sanity (Test 8)
# ---------------------------------------------------------------------------


def test_schema_file_exists():
    assert SCHEMA_PATH.is_file(), f"missing schema file: {SCHEMA_PATH}"


def test_schema_parses_as_json():
    with SCHEMA_PATH.open("r", encoding="utf-8") as fp:
        schema = json.load(fp)
    assert isinstance(schema, dict)


def test_schema_uses_draft_2020_12():
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    assert schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema"


def test_schema_is_meta_valid():
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)


# ---------------------------------------------------------------------------
# Per-canal contract (Tests 9-12)
# ---------------------------------------------------------------------------


@pytest.fixture(scope="module")
def schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def reddit_schema(schema) -> dict:
    return schema["properties"]["reddit"]


@pytest.fixture(scope="module")
def youtube_schema(schema) -> dict:
    return schema["properties"]["youtube"]


@pytest.fixture(scope="module")
def tiktok_schema(schema) -> dict:
    return schema["properties"]["tiktok"]


@pytest.fixture(scope="module")
def reclame_aqui_schema(schema) -> dict:
    return schema["properties"]["reclame_aqui"]


def test_reddit_required_fields(reddit_schema):
    required = set(reddit_schema["required"])
    assert {"searches", "subreddits", "searchLanguage", "minScore", "maxItems"} <= required


def test_reddit_subreddits_non_empty_array(reddit_schema):
    sub = reddit_schema["properties"]["subreddits"]
    assert sub["type"] == "array"
    assert sub["items"]["type"] == "string"
    assert sub["minItems"] >= 1


def test_reddit_search_language_const_pt(reddit_schema):
    lang = reddit_schema["properties"]["searchLanguage"]
    assert lang.get("const") == "pt"


def test_reddit_min_score_int_nonneg(reddit_schema):
    ms = reddit_schema["properties"]["minScore"]
    assert ms["type"] == "integer"
    assert ms.get("minimum", 0) >= 0


def test_reddit_max_items_bounded(reddit_schema):
    mi = reddit_schema["properties"]["maxItems"]
    assert mi["type"] == "integer"
    assert mi["minimum"] >= 1
    assert mi["maximum"] <= 10000


def test_youtube_required_fields(youtube_schema):
    required = set(youtube_schema["required"])
    assert {"searchQueries", "language", "maxResults"} <= required


def test_youtube_language_const_pt(youtube_schema):
    lang = youtube_schema["properties"]["language"]
    assert lang.get("const") == "pt"


def test_youtube_search_queries_non_empty(youtube_schema):
    sq = youtube_schema["properties"]["searchQueries"]
    assert sq["type"] == "array"
    assert sq["minItems"] >= 1
    assert sq["items"]["type"] == "string"


def test_youtube_max_results_min_one(youtube_schema):
    mr = youtube_schema["properties"]["maxResults"]
    assert mr["type"] == "integer"
    assert mr["minimum"] >= 1


def test_tiktok_required_fields(tiktok_schema):
    required = set(tiktok_schema["required"])
    assert {"hashtags", "maxItems"} <= required


def test_tiktok_hashtags_non_empty(tiktok_schema):
    h = tiktok_schema["properties"]["hashtags"]
    assert h["type"] == "array"
    assert h["minItems"] >= 1
    assert h["items"]["type"] == "string"


def test_tiktok_max_items_min_one(tiktok_schema):
    mi = tiktok_schema["properties"]["maxItems"]
    assert mi["type"] == "integer"
    assert mi["minimum"] >= 1


def test_reclame_aqui_required_fields(reclame_aqui_schema):
    required = set(reclame_aqui_schema["required"])
    assert {"companies", "maxItems"} <= required


def test_reclame_aqui_companies_non_empty(reclame_aqui_schema):
    c = reclame_aqui_schema["properties"]["companies"]
    assert c["type"] == "array"
    assert c["minItems"] >= 1
    assert c["items"]["type"] == "string"


# ---------------------------------------------------------------------------
# additionalProperties:false at every nested level (Test 13)
# ---------------------------------------------------------------------------


def test_root_additional_properties_false(schema):
    assert schema.get("additionalProperties") is False


def test_each_canal_additional_properties_false(schema):
    for canal in ("reddit", "youtube", "tiktok", "reclame_aqui"):
        node = schema["properties"][canal]
        assert node.get("additionalProperties") is False, (
            f"{canal} schema must declare additionalProperties:false"
        )


def test_reddit_extra_property_rejected(schema):
    """A reddit input with an unknown property must fail validation."""
    validator = Draft202012Validator(schema)
    bad = {
        "reddit": {
            "searches": ["omega 3"],
            "subreddits": ["Suplementacao"],
            "searchLanguage": "pt",
            "minScore": 1,
            "maxItems": 200,
            "evil_extra": "boom",
        }
    }
    errors = list(validator.iter_errors(bad))
    assert errors, "schema must reject unknown reddit property"


# ---------------------------------------------------------------------------
# Reddit input — empty subreddits and missing subreddits both fail (Test 14)
# ---------------------------------------------------------------------------


def test_reddit_missing_subreddits_fails(schema):
    validator = Draft202012Validator(schema)
    bad = {
        "reddit": {
            "searches": ["omega 3"],
            "searchLanguage": "pt",
            "minScore": 1,
            "maxItems": 200,
        }
    }
    errors = list(validator.iter_errors(bad))
    assert errors, "missing subreddits must fail validation"


def test_reddit_empty_subreddits_fails(schema):
    validator = Draft202012Validator(schema)
    bad = {
        "reddit": {
            "searches": ["omega 3"],
            "subreddits": [],
            "searchLanguage": "pt",
            "minScore": 1,
            "maxItems": 200,
        }
    }
    errors = list(validator.iter_errors(bad))
    assert errors, "empty subreddits must fail (minItems:1)"


def test_youtube_missing_search_queries_fails(schema):
    validator = Draft202012Validator(schema)
    bad = {
        "youtube": {
            "language": "pt",
            "maxResults": 50,
        }
    }
    errors = list(validator.iter_errors(bad))
    assert errors


def test_tiktok_empty_hashtags_fails(schema):
    validator = Draft202012Validator(schema)
    bad = {
        "tiktok": {
            "hashtags": [],
            "maxItems": 100,
        }
    }
    errors = list(validator.iter_errors(bad))
    assert errors


# ---------------------------------------------------------------------------
# Happy-path validation
# ---------------------------------------------------------------------------


def test_reddit_valid_input_accepted(schema):
    validator = Draft202012Validator(schema)
    good = {
        "reddit": {
            "searches": ["omega 3", "EPA DHA", "óleo de peixe"],
            "subreddits": ["Suplementacao", "SaudeBrasil"],
            "searchLanguage": "pt",
            "minScore": 1,
            "maxItems": 200,
        }
    }
    errors = list(validator.iter_errors(good))
    assert not errors, f"valid reddit input rejected: {errors}"


def test_youtube_valid_input_accepted(schema):
    validator = Draft202012Validator(schema)
    good = {
        "youtube": {
            "searchQueries": ["omega 3 idoso brasil"],
            "language": "pt",
            "maxResults": 50,
        }
    }
    errors = list(validator.iter_errors(good))
    assert not errors, f"valid youtube input rejected: {errors}"
