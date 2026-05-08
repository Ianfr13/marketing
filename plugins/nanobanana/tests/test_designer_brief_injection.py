"""Phase 9.4 Plan 04 — designer_brief.inject_brief_into_prompt helper tests.

The helper renders a markdown-formatted block of brief information that the
orchestrator splices into the design-writer agent's system prompt before
generation. Operator-readable, schema-grounded.
"""
from __future__ import annotations

from pathlib import Path

import pytest


SKILL_DIR = (
    Path(__file__).resolve().parent.parent
    / "skills" / "generate-ad"
)
FORMATS_DIR = SKILL_DIR / "references" / "formats"


def test_inject_brief_into_prompt_renders_hero_options():
    from lib.designer_brief import inject_brief_into_prompt, load_designer_brief

    brief = load_designer_brief("F121", formats_dir=FORMATS_DIR)
    block = inject_brief_into_prompt(brief)
    assert "Format Designer Brief" in block
    # All hero ids surface
    for h in brief["hero_options"]:
        assert h["id"] in block
    # And labels
    for h in brief["hero_options"]:
        assert h["label"] in block


def test_inject_brief_includes_forbidden_and_avoid_examples():
    from lib.designer_brief import inject_brief_into_prompt, load_designer_brief

    brief = load_designer_brief("F121", formats_dir=FORMATS_DIR)
    block = inject_brief_into_prompt(brief)
    # Forbidden elements
    for fb in brief["supporting_elements"]["forbidden"]:
        assert fb in block
    # Examples to avoid
    for ex in brief["examples_to_avoid"]:
        assert ex in block


def test_inject_brief_includes_visual_concept_emission_contract():
    """Block must explain the agent's visual_concept emission contract."""
    from lib.designer_brief import inject_brief_into_prompt, load_designer_brief

    brief = load_designer_brief("F121", formats_dir=FORMATS_DIR)
    block = inject_brief_into_prompt(brief)
    # Mentions hero_id, scene_description, supporting_elements_used, avoided
    assert "hero_id" in block
    assert "scene_description" in block
    assert "supporting_elements_used" in block
    assert "avoided" in block


def test_inject_brief_handles_missing_brief_returns_empty_block(tmp_path):
    """When the format has no companion brief file, helper returns a short
    fallback block (so the agent doesn't see a blank section)."""
    from lib.designer_brief import inject_brief_into_prompt

    block = inject_brief_into_prompt(None)
    # Returns a non-error string with a clear "no brief available" marker
    assert isinstance(block, str)
    assert "no designer brief" in block.lower() or "no brief" in block.lower()


def test_inject_brief_includes_when_to_use_for_each_hero():
    from lib.designer_brief import inject_brief_into_prompt, load_designer_brief

    brief = load_designer_brief("F121", formats_dir=FORMATS_DIR)
    block = inject_brief_into_prompt(brief)
    for h in brief["hero_options"]:
        # The when_to_use guidance helps agent pick correct hero
        assert h["when_to_use"] in block


def test_inject_brief_includes_scene_constraints():
    from lib.designer_brief import inject_brief_into_prompt, load_designer_brief

    brief = load_designer_brief("F121", formats_dir=FORMATS_DIR)
    block = inject_brief_into_prompt(brief)
    sc = brief["scene_constraints"]
    # Must show product / photo realism / safe zones surface
    assert str(sc["must_show_product"]).lower() in block.lower() or "must_show_product" in block
    assert sc["photo_realism"] in block
