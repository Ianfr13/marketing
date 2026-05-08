"""Phase 9.4 Plan 04 — design-writer.md agent prompt contract tests.

The agent prompt must include a Format Designer Brief Injection section
explaining the visual_concept emission contract. Mirrors the
`test_voice_researcher_agent.py` / `test_copy_writer_agent.py` shape:
the agent .md is split into header + body and inspected.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest


AGENT_PATH = (
    Path(__file__).resolve().parent.parent
    / "skills" / "generate-ad" / "agents" / "design-writer.md"
)


@pytest.fixture(scope="module")
def agent_text() -> str:
    return AGENT_PATH.read_text(encoding="utf-8")


def test_agent_has_format_designer_brief_section(agent_text):
    """Plan 09.4-04 contract: a section explaining brief injection must exist."""
    assert "Format Designer Brief" in agent_text or "designer brief" in agent_text.lower()


def test_agent_explains_visual_concept_emission(agent_text):
    """The prompt must instruct the agent to emit the four visual_concept fields."""
    # Concrete signals — the agent must know what to emit
    assert "visual_concept" in agent_text
    assert "hero_id" in agent_text
    assert "scene_description" in agent_text
    assert "supporting_elements_used" in agent_text
    assert "avoided" in agent_text


def test_agent_references_hero_options_picking(agent_text):
    """The prompt must explain that hero_id is picked from brief.hero_options[].id."""
    # Look for at least one of: "hero_options", "from the brief"
    assert "hero_options" in agent_text


def test_agent_explains_brief_injection_input_schema(agent_text):
    """The prompt should reference the brief's input fields the agent reads."""
    # forbidden / examples_to_avoid surface in the prompt
    assert "forbidden" in agent_text or "supporting_elements" in agent_text


def test_no_anthropic_sdk_call_in_agent_md(agent_text):
    """Invariant: no anthropic SDK call sites in the agent body. Negation
    phrases ('Não usa `import anthropic`') are OK because they DOCUMENT
    the constraint rather than violate it. Mirrors the precedent in
    test_copy_writer_agent.py / test_voice_researcher_agent.py."""
    # No actual SDK call sites
    assert re.search(r"anthropic\.(?:messages\.create|Anthropic)\s*\(", agent_text) is None, \
        "agent body calls anthropic.messages.create / anthropic.Anthropic"
    # No top-of-file `import anthropic` (only the negated docstring is allowed).
    # Look for an unindented import statement specifically.
    assert re.search(r"^\s*import\s+anthropic\b", agent_text, re.MULTILINE) is None or \
        "Não usa" in agent_text or "NÃO usa" in agent_text or "não usa" in agent_text


def test_agent_visual_concept_required_field(agent_text):
    """Plan 09.4-04: visual_concept becomes mandatory — prompt must say so."""
    # Look for an "obrigatório" / "mandatory" / "required" near visual_concept
    pattern = re.compile(
        r"visual_concept[^\n]{0,300}(obrigatório|mandatory|required)",
        re.IGNORECASE | re.DOTALL,
    )
    pattern2 = re.compile(
        r"(obrigatório|mandatory|required)[^\n]{0,300}visual_concept",
        re.IGNORECASE | re.DOTALL,
    )
    assert pattern.search(agent_text) or pattern2.search(agent_text), (
        "agent prompt must explicitly mark visual_concept as mandatory/required/obrigatório"
    )
