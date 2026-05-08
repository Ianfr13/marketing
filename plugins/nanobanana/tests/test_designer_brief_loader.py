"""Phase 9.4: designer_brief loader + schema tests (Plan 09.4-01)."""
from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

from lib.designer_brief import (
    DesignerBriefInvalid,
    DesignerBriefNotFound,
    has_designer_brief,
    load_designer_brief,
    validate_brief,
)


SKILL_ROOT = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILL_ROOT / "references" / "formats"
SCHEMA_PATH = SKILL_ROOT / "references" / "schemas" / "designer_brief.schema.json"


def test_schema_file_exists_and_is_draft_2020_12() -> None:
    assert SCHEMA_PATH.exists()
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert schema["additionalProperties"] is False


def test_schema_required_top_level_fields() -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    required = set(schema["required"])
    assert required == {
        "format_id", "human_reviewed", "mood",
        "hero_options", "supporting_elements",
        "scene_constraints", "examples_to_avoid",
    }


def test_load_designer_brief_for_F121() -> None:
    brief = load_designer_brief("F121", formats_dir=FORMATS_DIR)
    assert brief["format_id"] == "F121"
    assert brief["human_reviewed"] is True
    assert len(brief["hero_options"]) >= 3
    # F121 brief must explicitly forbid the Phase 9 anti-patterns
    forbidden = brief["supporting_elements"]["forbidden"]
    assert any("gibberish" in f for f in forbidden)
    assert any("mercado-livre" in f.lower() or "neon" in f.lower() for f in forbidden)


def test_load_designer_brief_missing_raises_not_found(tmp_path: Path) -> None:
    with pytest.raises(DesignerBriefNotFound, match="no designer brief"):
        load_designer_brief("F999", formats_dir=tmp_path)


def test_has_designer_brief_predicate() -> None:
    assert has_designer_brief("F121", formats_dir=FORMATS_DIR) is True
    assert has_designer_brief("F999-fake", formats_dir=FORMATS_DIR) is False


def test_load_designer_brief_format_id_mismatch_raises(tmp_path: Path) -> None:
    """Filename stem must match payload format_id (D-040 cousin)."""
    brief = {
        "format_id": "F999",
        "human_reviewed": False,
        "mood": ["test"],
        "hero_options": [{"id": "x", "label": "X", "when_to_use": "test"}],
        "supporting_elements": {"optional": [], "forbidden": []},
        "scene_constraints": {
            "must_show_product": True,
            "photo_realism": "photo",
            "text_overlay_max_pct": 30,
            "safe_zones_locked": True,
        },
        "examples_to_avoid": [],
    }
    p = tmp_path / "F121-designer-brief.yaml"
    p.write_text(yaml.safe_dump(brief))
    with pytest.raises(DesignerBriefInvalid, match="does not match filename"):
        load_designer_brief("F121", formats_dir=tmp_path)


def test_validate_brief_rejects_missing_required(tmp_path: Path) -> None:
    incomplete = {"format_id": "F121", "human_reviewed": True}
    with pytest.raises(DesignerBriefInvalid):
        validate_brief(incomplete)


def test_validate_brief_rejects_extra_property() -> None:
    """additionalProperties:false enforcement."""
    extra = {
        "format_id": "F121",
        "human_reviewed": True,
        "mood": ["x"],
        "hero_options": [{"id": "h", "label": "H", "when_to_use": "x"}],
        "supporting_elements": {"optional": [], "forbidden": []},
        "scene_constraints": {
            "must_show_product": True,
            "photo_realism": "photo",
            "text_overlay_max_pct": 30,
            "safe_zones_locked": True,
        },
        "examples_to_avoid": [],
        "rogue_field": "should be rejected",
    }
    with pytest.raises(DesignerBriefInvalid):
        validate_brief(extra)


def test_validate_brief_rejects_invalid_format_id_pattern() -> None:
    bad = {
        "format_id": "lowercase-bad",  # must match ^[A-Z]\d+$
        "human_reviewed": True,
        "mood": ["x"],
        "hero_options": [{"id": "h", "label": "H", "when_to_use": "x"}],
        "supporting_elements": {"optional": [], "forbidden": []},
        "scene_constraints": {
            "must_show_product": True,
            "photo_realism": "photo",
            "text_overlay_max_pct": 30,
            "safe_zones_locked": True,
        },
        "examples_to_avoid": [],
    }
    with pytest.raises(DesignerBriefInvalid):
        validate_brief(bad)


def test_validate_brief_rejects_invalid_photo_realism_enum() -> None:
    bad = {
        "format_id": "F121",
        "human_reviewed": True,
        "mood": ["x"],
        "hero_options": [{"id": "h", "label": "H", "when_to_use": "x"}],
        "supporting_elements": {"optional": [], "forbidden": []},
        "scene_constraints": {
            "must_show_product": True,
            "photo_realism": "bogus-value",
            "text_overlay_max_pct": 30,
            "safe_zones_locked": True,
        },
        "examples_to_avoid": [],
    }
    with pytest.raises(DesignerBriefInvalid):
        validate_brief(bad)


def test_validate_brief_rejects_text_overlay_out_of_range() -> None:
    bad = {
        "format_id": "F121",
        "human_reviewed": True,
        "mood": ["x"],
        "hero_options": [{"id": "h", "label": "H", "when_to_use": "x"}],
        "supporting_elements": {"optional": [], "forbidden": []},
        "scene_constraints": {
            "must_show_product": True,
            "photo_realism": "photo",
            "text_overlay_max_pct": 250,  # > 100
            "safe_zones_locked": True,
        },
        "examples_to_avoid": [],
    }
    with pytest.raises(DesignerBriefInvalid):
        validate_brief(bad)


def test_F121_brief_validates_against_schema() -> None:
    """Direct-load — round-trip happy path."""
    p = FORMATS_DIR / "F121-designer-brief.yaml"
    brief = yaml.safe_load(p.read_text(encoding="utf-8"))
    validate_brief(brief)  # no exception
