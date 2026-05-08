"""Phase 9.4 Plan 03 — migrate_hero_scene_placeholder.py tests.

The migration walks `references/formats/*.md` and for templates matching the
strict pattern `photorealistic hero shot of {PRODUCT_HERO_VISUAL}, ...`:
  1. Replaces the matched portion with `{HERO_SCENE}` (preserving bullet
     prefix `- <position>:`).
  2. Captures the OLD text into frontmatter `default_hero` for backwards
     compat with prompt_builder._resolve_hero_scene cascade.

Idempotent: skips templates already containing `{HERO_SCENE}` in body OR
already carrying `default_hero` frontmatter.
"""
from __future__ import annotations

from pathlib import Path

import pytest
import yaml

SCRIPT_MOD = "scripts.migrate_hero_scene_placeholder"


def _make_format_md(format_id: str, hero_line: str) -> str:
    """Synthesize a minimal format .md with one bulleted hero line."""
    return f"""---
id: {format_id}
template_version: 2.0
name: Test {format_id}
category: Test
funnel_stages: [bofu]
audience_temp: [warm]
ad_type: static
aspect_ratios:
  '4:5':
    pixels: 1080x1350
    recommended: true
template_color_defaults:
  BG_PRIMARY: '#000000'
---

# Test Format

## Visual DNA

Synthetic test format.

## Prompt Template Nano Banana Pro

```nano-banana-template
COMPOSITION:
{hero_line}
- Other element: stuff
```
"""


@pytest.fixture
def fake_formats_dir(tmp_path: Path) -> Path:
    fdir = tmp_path / "formats"
    fdir.mkdir()
    return fdir


def test_strict_pattern_replaces_with_hero_scene_placeholder(fake_formats_dir):
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    line = "- Left-center (40% width): photorealistic hero shot of {PRODUCT_HERO_VISUAL}, studio lighting hard key light from top-left at 45 degrees"
    (fake_formats_dir / "F300-test.md").write_text(
        _make_format_md("F300", line), encoding="utf-8",
    )

    rc = mod.main(["--formats-dir", str(fake_formats_dir)])
    assert rc == 0

    after = (fake_formats_dir / "F300-test.md").read_text(encoding="utf-8")
    # Body should contain the placeholder
    assert "{HERO_SCENE}" in after
    # Body should no longer contain the strict-pattern text
    assert "photorealistic hero shot of {PRODUCT_HERO_VISUAL}" not in after.split("---", 2)[2]
    # The bullet prefix is preserved
    assert "- Left-center (40% width): {HERO_SCENE}" in after


def test_default_hero_added_to_frontmatter_with_old_text(fake_formats_dir):
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    line = "- Center: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft diffused light"
    (fake_formats_dir / "F301-test.md").write_text(
        _make_format_md("F301", line), encoding="utf-8",
    )

    rc = mod.main(["--formats-dir", str(fake_formats_dir)])
    assert rc == 0

    txt = (fake_formats_dir / "F301-test.md").read_text(encoding="utf-8")
    fm_block = txt.split("---\n", 2)[1]
    fm = yaml.safe_load(fm_block)
    assert "default_hero" in fm
    # default_hero stores the OLD scene text (without the bullet prefix —
    # since prompt_builder substitutes the placeholder which already has
    # the prefix preserved in body).
    assert "photorealistic hero shot of {PRODUCT_HERO_VISUAL}" in fm["default_hero"]
    assert "soft diffused light" in fm["default_hero"]


def test_idempotent_skip_when_already_migrated(fake_formats_dir):
    """Already has {HERO_SCENE} in body → leave alone."""
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    body_with_placeholder = """---
id: F302
template_version: 2.0
name: Test F302
category: Test
funnel_stages: [bofu]
audience_temp: [warm]
ad_type: static
aspect_ratios:
  '4:5':
    pixels: 1080x1350
    recommended: true
template_color_defaults:
  BG_PRIMARY: '#000000'
default_hero: "old hero text"
---

## Prompt Template Nano Banana Pro

```nano-banana-template
- Center: {HERO_SCENE}
```
"""
    p = fake_formats_dir / "F302-test.md"
    p.write_text(body_with_placeholder, encoding="utf-8")
    before_mtime = p.stat().st_mtime

    rc = mod.main(["--formats-dir", str(fake_formats_dir)])
    assert rc == 0
    # File content unchanged.
    assert p.read_text(encoding="utf-8") == body_with_placeholder


def test_loose_pattern_skipped_with_audit_log(fake_formats_dir, capsys):
    """`hero shot of {PRODUCT_HERO_VISUAL}` (no 'photorealistic') is OUT OF SCOPE.
    Migration must skip and report. No body / frontmatter mutation."""
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    line = "- Center: hero shot of {PRODUCT_HERO_VISUAL} with soft light"
    p = fake_formats_dir / "F303-test.md"
    p.write_text(_make_format_md("F303", line), encoding="utf-8")
    original = p.read_text(encoding="utf-8")

    rc = mod.main(["--formats-dir", str(fake_formats_dir)])
    assert rc == 0
    # Body unchanged.
    assert p.read_text(encoding="utf-8") == original


def test_dry_run_writes_nothing(fake_formats_dir):
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    line = "- Center: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, lighting"
    p = fake_formats_dir / "F304-test.md"
    p.write_text(_make_format_md("F304", line), encoding="utf-8")
    original = p.read_text(encoding="utf-8")

    rc = mod.main(["--formats-dir", str(fake_formats_dir), "--dry-run"])
    assert rc == 0
    assert p.read_text(encoding="utf-8") == original


def test_only_filter_restricts_processing(fake_formats_dir):
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    line = "- Center: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, lighting"
    p1 = fake_formats_dir / "F305-test.md"
    p2 = fake_formats_dir / "F306-test.md"
    p1.write_text(_make_format_md("F305", line), encoding="utf-8")
    p2.write_text(_make_format_md("F306", line), encoding="utf-8")
    p2_original = p2.read_text(encoding="utf-8")

    rc = mod.main([
        "--formats-dir", str(fake_formats_dir),
        "--only", "F305",
    ])
    assert rc == 0
    assert "{HERO_SCENE}" in p1.read_text(encoding="utf-8")
    # F306 untouched
    assert p2.read_text(encoding="utf-8") == p2_original


def test_format_with_no_product_hero_visual_skipped(fake_formats_dir):
    """Format with no PRODUCT_HERO_VISUAL placeholder at all → no-op."""
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)

    body = """---
id: F307
template_version: 2.0
name: Carousel format
category: Test
funnel_stages: [tofu]
audience_temp: [cold]
ad_type: carousel
aspect_ratios:
  '4:5':
    pixels: 1080x1350
    recommended: true
template_color_defaults:
  BG_PRIMARY: '#000000'
---

## Prompt Template Nano Banana Pro

```nano-banana-template
- Slide 1: text only carousel
```
"""
    p = fake_formats_dir / "F307-test.md"
    p.write_text(body, encoding="utf-8")
    rc = mod.main(["--formats-dir", str(fake_formats_dir)])
    assert rc == 0
    # File unchanged.
    assert p.read_text(encoding="utf-8") == body


def test_format_loader_still_loads_after_migration(fake_formats_dir):
    """Frontmatter mutation must produce valid YAML that format_loader can parse."""
    from importlib import import_module
    mod = import_module(SCRIPT_MOD)
    from lib.format_loader import load_format

    line = "- Left (40%): photorealistic hero shot of {PRODUCT_HERO_VISUAL}, hard key light, drop shadow at 45 degrees"
    p = fake_formats_dir / "F308-test.md"
    p.write_text(_make_format_md("F308", line), encoding="utf-8")

    rc = mod.main(["--formats-dir", str(fake_formats_dir)])
    assert rc == 0

    fmt = load_format("F308", formats_dir=fake_formats_dir)
    assert fmt.id == "F308"
    assert fmt.frontmatter.get("default_hero") is not None
    assert "{HERO_SCENE}" in fmt.template


def test_no_anthropic_sdk_in_script_body():
    from importlib import import_module, util
    spec = util.find_spec(SCRIPT_MOD)
    assert spec and spec.origin
    src = Path(spec.origin).read_text(encoding="utf-8")
    assert "import anthropic" not in src
    assert "import claude_agent_sdk" not in src
