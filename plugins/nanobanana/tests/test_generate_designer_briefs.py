"""Phase 9.4 Plan 02 — generate_designer_briefs.py orchestrator tests.

The script extracts format inputs (visual DNA + frontmatter), renders a
meta-prompt, then calls a pluggable `brief_generator` callable (mocked here)
to produce designer-brief YAMLs that validate against the schema before
write. Default brief_generator raises NotImplementedError — actual LLM calls
are operator-driven (Skill Task() dispatch or hand-curation).

Architectural deviation from `deferred-items.md` (which proposed direct
Claude SDK calls inside the script): documented in 09.4-02-PLAN.md.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
import yaml

# Importable as scripts.generate_designer_briefs by adding skills/generate-ad
# to sys.path through conftest.
SCRIPT_MOD = "scripts.generate_designer_briefs"


@pytest.fixture
def fake_formats_dir(tmp_path: Path) -> Path:
    """Build a tiny formats dir with two synthetic formats and one schema dir."""
    fdir = tmp_path / "formats"
    fdir.mkdir()
    # Minimal valid format .md (mirrors format_loader's required shape).
    f121_md = """---
id: F121
template_version: 2.0
name: Price-Drop Flash Card
category: E-Commerce & DTC
funnel_stages: [bofu]
audience_temp: [warm, hot]
ad_type: static
aspect_ratios:
  '4:5':
    pixels: 1080x1350
    recommended: true
template_color_defaults:
  BG_PRIMARY: '#E63946'
---

# Price-Drop Flash Card

## Visual DNA

Saturated red→orange gradient, white headlines, bold price overlay.

## Prompt Template Nano Banana Pro

```nano-banana-template
Create a Price-Drop Flash Card in {ASPECT_RATIO} for {PRODUCT_NAME}.
Headline {HEADLINE}.
```
"""
    (fdir / "F121-price-drop.md").write_text(f121_md, encoding="utf-8")

    f200_md = """---
id: F200
template_version: 2.0
name: Test Format Two
category: Test
funnel_stages: [tofu]
audience_temp: [cold]
ad_type: static
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    recommended: true
template_color_defaults:
  BG_PRIMARY: '#000000'
---

# Test Format Two

## Visual DNA

Clean minimalist black-on-white.

## Prompt Template Nano Banana Pro

```nano-banana-template
Test format prompt for {PRODUCT_NAME}.
```
"""
    (fdir / "F200-test-two.md").write_text(f200_md, encoding="utf-8")
    return fdir


@pytest.fixture
def real_schema_path() -> Path:
    return (
        Path(__file__).resolve().parent.parent
        / "skills" / "generate-ad" / "references"
        / "schemas" / "designer_brief.schema.json"
    )


def _valid_brief(format_id: str, *, human_reviewed: bool = False) -> dict[str, Any]:
    return {
        "format_id": format_id,
        "human_reviewed": human_reviewed,
        "generated_by": "test:mock-generator",
        "mood": ["test"],
        "hero_options": [
            {"id": "test-hero", "label": "Test", "when_to_use": "test cases"}
        ],
        "supporting_elements": {
            "optional": ["product"],
            "forbidden": ["gibberish-bottle-label"],
        },
        "scene_constraints": {
            "must_show_product": True,
            "photo_realism": "photo",
            "text_overlay_max_pct": 30,
            "safe_zones_locked": True,
        },
        "examples_to_avoid": ["mercado-livre aesthetic"],
    }


# ---------------------------------------------------------------------------


def test_meta_prompt_renders_with_visual_dna_and_frontmatter(fake_formats_dir, real_schema_path):
    """The script extracts visual DNA + frontmatter from format .md and
    bakes them into the meta-prompt sent to the generator callable."""
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    captured: list[dict] = []

    def stub_gen(*, format_id, meta_prompt):
        captured.append({"format_id": format_id, "meta_prompt": meta_prompt})
        return _valid_brief(format_id)

    rc = mod.main([
        "--formats-dir", str(fake_formats_dir),
        "--schema", str(real_schema_path),
        "--only", "F121",
    ], brief_generator=stub_gen)
    assert rc == 0
    assert len(captured) == 1
    assert captured[0]["format_id"] == "F121"
    mp = captured[0]["meta_prompt"]
    # Meta-prompt must include the format DNA so the generator has context.
    assert "F121" in mp
    assert "Visual DNA" in mp or "visual DNA" in mp.lower()
    assert "Saturated red" in mp  # the actual visual prose
    # And include format identity hint (name / category / funnel) per architecture §3.
    assert "Price-Drop Flash Card" in mp
    assert "bofu" in mp


def test_writes_yaml_validating_against_schema(fake_formats_dir, real_schema_path):
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    def gen(*, format_id, meta_prompt):
        return _valid_brief(format_id)

    rc = mod.main([
        "--formats-dir", str(fake_formats_dir),
        "--schema", str(real_schema_path),
        "--only", "F121,F200",
    ], brief_generator=gen)
    assert rc == 0
    p1 = fake_formats_dir / "F121-designer-brief.yaml"
    p2 = fake_formats_dir / "F200-designer-brief.yaml"
    assert p1.exists() and p2.exists()
    # Validate via the loader (round-trip).
    from lib.designer_brief import load_designer_brief
    b1 = load_designer_brief("F121", formats_dir=fake_formats_dir, schema_path=real_schema_path)
    assert b1["format_id"] == "F121"


def test_idempotent_skip_when_human_reviewed_and_not_force(fake_formats_dir, real_schema_path):
    """If a brief already exists with human_reviewed=true, default skip."""
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    # Pre-seed an existing reviewed brief.
    existing = _valid_brief("F121", human_reviewed=True)
    existing["mood"] = ["pre-existing-mood"]
    (fake_formats_dir / "F121-designer-brief.yaml").write_text(
        yaml.safe_dump(existing), encoding="utf-8",
    )

    def gen(*, format_id, meta_prompt):  # pragma: no cover - must NOT be called for F121
        if format_id == "F121":
            raise AssertionError("Generator must not be called for human_reviewed F121")
        return _valid_brief(format_id)

    rc = mod.main([
        "--formats-dir", str(fake_formats_dir),
        "--schema", str(real_schema_path),
        "--only", "F121,F200",
    ], brief_generator=gen)
    assert rc == 0
    # F121 unchanged
    after = yaml.safe_load((fake_formats_dir / "F121-designer-brief.yaml").read_text())
    assert after["mood"] == ["pre-existing-mood"]


def test_force_overwrites_human_reviewed(fake_formats_dir, real_schema_path):
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    existing = _valid_brief("F121", human_reviewed=True)
    existing["mood"] = ["pre-existing-mood"]
    (fake_formats_dir / "F121-designer-brief.yaml").write_text(
        yaml.safe_dump(existing), encoding="utf-8",
    )

    def gen(*, format_id, meta_prompt):
        b = _valid_brief(format_id)
        b["mood"] = ["forced-new-mood"]
        return b

    rc = mod.main([
        "--formats-dir", str(fake_formats_dir),
        "--schema", str(real_schema_path),
        "--only", "F121",
        "--force",
    ], brief_generator=gen)
    assert rc == 0
    after = yaml.safe_load((fake_formats_dir / "F121-designer-brief.yaml").read_text())
    assert after["mood"] == ["forced-new-mood"]


def test_dry_run_writes_nothing(fake_formats_dir, real_schema_path):
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    def gen(*, format_id, meta_prompt):
        return _valid_brief(format_id)

    rc = mod.main([
        "--formats-dir", str(fake_formats_dir),
        "--schema", str(real_schema_path),
        "--dry-run",
    ], brief_generator=gen)
    assert rc == 0
    assert not (fake_formats_dir / "F121-designer-brief.yaml").exists()
    assert not (fake_formats_dir / "F200-designer-brief.yaml").exists()


def test_limit_caps_output_count(fake_formats_dir, real_schema_path):
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    calls: list[str] = []

    def gen(*, format_id, meta_prompt):
        calls.append(format_id)
        return _valid_brief(format_id)

    rc = mod.main([
        "--formats-dir", str(fake_formats_dir),
        "--schema", str(real_schema_path),
        "--limit", "1",
    ], brief_generator=gen)
    assert rc == 0
    assert len(calls) == 1


def test_only_filter_restricts_processing(fake_formats_dir, real_schema_path):
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    calls: list[str] = []

    def gen(*, format_id, meta_prompt):
        calls.append(format_id)
        return _valid_brief(format_id)

    rc = mod.main([
        "--formats-dir", str(fake_formats_dir),
        "--schema", str(real_schema_path),
        "--only", "F200",
    ], brief_generator=gen)
    assert rc == 0
    assert calls == ["F200"]


def test_invalid_brief_from_generator_rejected_before_write(fake_formats_dir, real_schema_path):
    """Generator returning bad data → no YAML written; exit code 3."""
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    def bad_gen(*, format_id, meta_prompt):
        return {"format_id": format_id, "human_reviewed": False}  # missing fields

    rc = mod.main([
        "--formats-dir", str(fake_formats_dir),
        "--schema", str(real_schema_path),
        "--only", "F121",
    ], brief_generator=bad_gen)
    assert rc == 3
    assert not (fake_formats_dir / "F121-designer-brief.yaml").exists()


def test_default_brief_generator_raises_not_implemented():
    """The default generator raises so accidental live runs without
    a generator wired don't silently call into the void."""
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)
    with pytest.raises(NotImplementedError):
        mod._default_brief_generator(format_id="F121", meta_prompt="x")


def test_no_anthropic_sdk_in_script_body():
    """Invariant: no `import anthropic` or `import claude_agent_sdk` —
    consistent with research/copy/design subagent script bodies."""
    from importlib import import_module, util
    spec = util.find_spec(SCRIPT_MOD)
    assert spec and spec.origin
    src = Path(spec.origin).read_text(encoding="utf-8")
    assert "import anthropic" not in src
    assert "from anthropic" not in src
    assert "import claude_agent_sdk" not in src
    assert "from claude_agent_sdk" not in src


def test_source_hash_skip_when_unchanged(fake_formats_dir, real_schema_path):
    """Phase 9.4-02 idempotency: if existing brief carries source_hash matching
    the source .md, skip regeneration even when human_reviewed=false."""
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    # Write a non-reviewed brief that carries the matching source_hash.
    f121_md_path = fake_formats_dir / "F121-price-drop.md"
    h = mod._compute_source_hash(f121_md_path.read_text(encoding="utf-8"))
    existing = _valid_brief("F121", human_reviewed=False)
    existing["source_hash"] = h
    existing["mood"] = ["hash-skip-mood"]
    (fake_formats_dir / "F121-designer-brief.yaml").write_text(
        yaml.safe_dump(existing), encoding="utf-8",
    )

    def gen(*, format_id, meta_prompt):  # pragma: no cover
        if format_id == "F121":
            raise AssertionError("Generator must not be called when source_hash matches")
        return _valid_brief(format_id)

    rc = mod.main([
        "--formats-dir", str(fake_formats_dir),
        "--schema", str(real_schema_path),
        "--only", "F121,F200",
    ], brief_generator=gen)
    assert rc == 0
    after = yaml.safe_load((fake_formats_dir / "F121-designer-brief.yaml").read_text())
    assert after["mood"] == ["hash-skip-mood"]
