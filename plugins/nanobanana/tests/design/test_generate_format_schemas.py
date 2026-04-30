"""Tests for scripts/generate_format_schemas.py — D7-05 critical path tool.

Phase 7 generates the 432 references/formats/<ID>.schema.json files from the
parsed Visual DNA + Aspect Ratios + Composition rules in each <ID>.md.

Coverage:
  Task 1 (≥17 unit tests):
    - parser: F121/F127/C51 real files, family-default fallback, ambiguity-fail,
      tuple W-2 contract.
    - emitter: Draft 7 self-validity, top-level keys whitelist (no `_data`
      sidecars violating additionalProperties:false), idempotency.
    - CLI: --format / --all / --check / missing / ambiguity → exit codes 0/2/3.

  Task 3 (B-1):
    - test_all_432_formats_parse_clean (parametrized over iter_all_formats()):
      every .md parses and yields a populated composition for every supported
      AR.
    - test_golden_byte_stable (F121/F127/C51): sort_keys/indent stable
      serialization regression guard.
    - test_all_432_schemas_validate_with_draft7: after `--all` lands schemas
      on disk, every emitted schema passes Draft7Validator.check_schema.
"""
from __future__ import annotations

import io
import json
import sys
from contextlib import redirect_stderr
from pathlib import Path

import pytest
from jsonschema import Draft7Validator

# Make ``scripts.<module>`` and ``lib.<module>`` importable.
SKILL_ROOT = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(SKILL_ROOT) not in sys.path:
    sys.path.insert(0, str(SKILL_ROOT))

from scripts import generate_format_schemas as gfs  # noqa: E402

FORMATS_DIR = SKILL_ROOT / "references" / "formats"
F121_MD = FORMATS_DIR / "F121-price-drop-flash-card.md"
F127_MD = FORMATS_DIR / "F127-compare-at-price-msrp-anchor.md"
C51_MD = FORMATS_DIR / "C51-how-to-tutorial-carousel.md"

GOLDEN_DIR = Path(__file__).resolve().parent / "fixtures" / "format_schema_golden"


# ---------------------------------------------------------------------------
# Synthetic .md helpers (Task 1)
# ---------------------------------------------------------------------------

_MINIMAL_F1_NO_LAYOUT = """\
---
id: F199
template_version: 2.0
name: Synthetic F199 No Layout
ad_type: static
aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }
---

# F199 Synthetic

## Visual DNA

paleta: nada relevante para o parser

## Prompt Template

apenas prose — sem section ## Layout
"""


_AMBIGUOUS_LAYER_PRIORITY = """\
---
id: F198
template_version: 2.0
name: Synthetic F198 Ambiguous
ad_type: static
aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
---

# F198 Ambiguous

## Layout por Aspect Ratio

**1:1 (variação A):**
1. Produto
2. Headline
3. CTA

**1:1 (variação B):**
1. Headline
2. CTA
3. Produto
"""


_NO_FRONTMATTER = """\
# F197 missing frontmatter

## Layout por Aspect Ratio

**1:1:**
1. Produto
"""


_NO_AR_BLOCK = """\
---
id: F196
template_version: 2.0
name: Synthetic F196
ad_type: static
---

# F196 No AR block in frontmatter
"""


def _write(tmp_path: Path, name: str, content: str) -> Path:
    p = tmp_path / name
    p.write_text(content, encoding="utf-8")
    return p


# ---------------------------------------------------------------------------
# Parser tests (Task 1)
# ---------------------------------------------------------------------------


def test_parse_f121_aspect_ratios_block():
    """Real F121 sample → composition.4:5.layer_priority has ≥6 elements."""
    schema, data = gfs.parse_format(F121_MD)
    assert "composition" in data
    assert "4:5" in data["composition"]
    lp = data["composition"]["4:5"]["layer_priority"]
    assert isinstance(lp, list)
    assert len(lp) >= 6, f"expected ≥6 layer_priority items for F121@4:5, got {lp!r}"


def test_parse_f121_safe_zones_extracted_from_9_16():
    """Real F121 9:16 prose mentions 'top 250px' and 'bottom 250px'."""
    _, data = gfs.parse_format(F121_MD)
    c = data["composition"]["9:16"]
    assert c["safe_top_px"] == 250
    assert c["safe_bottom_px"] == 250


def test_parse_normalizes_layer_priority_tokens():
    """Tokens like 'Produto', 'Preço novo', 'CTA' get normalized to canonical
    snake_case identifiers (D7-06 token normalization)."""
    _, data = gfs.parse_format(F121_MD)
    lp = data["composition"]["4:5"]["layer_priority"]
    # F121 has Produto hero, Preço novo, Preço antigo, Selo, Headline, CTA, scarcity_tag
    assert "product" in lp
    assert any(t in lp for t in ("new_price", "price"))
    assert "cta" in lp


def test_parse_aspect_ratios_suportados():
    """16:9 has supported:false → excluded; 1:1, 4:5, 9:16 included."""
    _, data = gfs.parse_format(F121_MD)
    ars = data["aspect_ratios_suportados"]
    assert "1:1" in ars
    assert "4:5" in ars
    assert "9:16" in ars
    assert "16:9" not in ars


def test_parse_carousel_format_extracts_per_slide():
    """C51 supports {1:1, 4:5} (9:16/16:9 are supported:false)."""
    _, data = gfs.parse_format(C51_MD)
    ars = data["aspect_ratios_suportados"]
    assert "1:1" in ars
    assert "4:5" in ars
    assert "9:16" not in ars
    for ar in ars:
        assert ar in data["composition"]
        assert isinstance(data["composition"][ar]["layer_priority"], list)
        assert len(data["composition"][ar]["layer_priority"]) >= 1


def test_parse_uses_family_default_when_section_omitted(tmp_path):
    """Synthetic .md with NO Layout section → family-F1 defaults applied."""
    md = _write(tmp_path, "F199-synthetic.md", _MINIMAL_F1_NO_LAYOUT)
    _, data = gfs.parse_format(md)
    # 1:1, 4:5, 9:16 are supported (16:9 supported:false)
    for ar in ("1:1", "4:5", "9:16"):
        assert ar in data["composition"], f"AR {ar} missing"
        c = data["composition"][ar]
        assert isinstance(c["layer_priority"], list)
        assert len(c["layer_priority"]) >= 1
        # F1 family defaults include "product" / "headline" / "cta"
        assert "product" in c["layer_priority"]
    # 9:16 has safe_top_px=250 per F1 family default
    assert data["composition"]["9:16"]["safe_top_px"] == 250


def test_parse_raises_on_ambiguous_layer_priority(tmp_path):
    """Two contradictory layer_priorities for same AR → FormatParseError."""
    md = _write(tmp_path, "F198-ambiguous.md", _AMBIGUOUS_LAYER_PRIORITY)
    with pytest.raises(gfs.FormatParseError) as ei:
        gfs.parse_format(md)
    assert str(md) in str(ei.value)
    assert "ambiguous" in str(ei.value).lower() or "1:1" in str(ei.value)


def test_parse_raises_on_missing_frontmatter(tmp_path):
    """No YAML frontmatter at all → FormatParseError."""
    md = _write(tmp_path, "F197-noframe.md", _NO_FRONTMATTER)
    with pytest.raises(gfs.FormatParseError):
        gfs.parse_format(md)


def test_parse_raises_on_missing_aspect_ratios_block(tmp_path):
    """Frontmatter present but no aspect_ratios key → FormatParseError."""
    md = _write(tmp_path, "F196-noar.md", _NO_AR_BLOCK)
    with pytest.raises(gfs.FormatParseError):
        gfs.parse_format(md)


def test_parse_returns_tuple_w2_contract():
    """parse_format(path) returns 2-tuple (schema_dict, data_dict).

    schema has $schema=draft-07; data has id+aspect_ratios_suportados+composition.
    """
    result = gfs.parse_format(F121_MD)
    assert isinstance(result, tuple) and len(result) == 2
    schema, data = result
    assert isinstance(schema, dict) and isinstance(data, dict)
    assert schema.get("$schema") == "http://json-schema.org/draft-07/schema#"
    for k in ("id", "aspect_ratios_suportados", "composition"):
        assert k in data, f"data missing key {k}"


# ---------------------------------------------------------------------------
# Emitter tests (Task 1) — W-2 self-consistency
# ---------------------------------------------------------------------------


def test_emit_format_schema_writes_draft7(tmp_path):
    """Emitter writes schema with $schema = draft-07."""
    schema = gfs.build_schema_object("F121")
    changed = gfs.emit_format_schema("F121", schema, tmp_path)
    assert changed is True
    out = tmp_path / "F121.schema.json"
    assert out.exists()
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["$schema"] == "http://json-schema.org/draft-07/schema#"


def test_emit_format_schema_self_valid():
    """Emitted schema passes Draft7Validator.check_schema."""
    schema = gfs.build_schema_object("F121")
    Draft7Validator.check_schema(schema)


def test_emit_format_schema_top_level_only_validation_keys(tmp_path):
    """W-2: top-level keys ⊆ {validation keys}; NO `_data` sidecars."""
    schema = gfs.build_schema_object("F121")
    gfs.emit_format_schema("F121", schema, tmp_path)
    data = json.loads((tmp_path / "F121.schema.json").read_text(encoding="utf-8"))
    allowed = {
        "$schema", "$id", "title", "description", "type",
        "additionalProperties", "required", "properties",
    }
    extra = set(data.keys()) - allowed
    assert not extra, f"unexpected top-level keys (W-2 violation): {extra}"
    assert "aspect_ratios_suportados_data" not in data
    assert "composition_data" not in data


def test_emit_format_schema_validates_self_against_instance():
    """Schema is internally consistent: a well-formed instance passes validation."""
    schema = gfs.build_schema_object("F121")
    instance = {
        "aspect_ratios_suportados": ["4:5"],
        "composition": {
            "4:5": {
                "layer_priority": ["product", "headline", "cta"],
                "product_position": "center",
                "headline_position": "top-center",
                "safe_top_px": 0,
                "safe_bottom_px": 0,
                "safe_left_px": 0,
                "safe_right_px": 0,
            }
        },
    }
    validator = Draft7Validator(schema)
    errors = list(validator.iter_errors(instance))
    assert not errors, f"schema rejected its own valid instance: {errors}"


def test_emit_idempotent(tmp_path):
    """Running emit_format_schema twice with same content → second call returns False (no rewrite)."""
    schema = gfs.build_schema_object("F121")
    first = gfs.emit_format_schema("F121", schema, tmp_path)
    assert first is True
    second = gfs.emit_format_schema("F121", schema, tmp_path)
    assert second is False, "second invocation must be a no-op when content unchanged"


# ---------------------------------------------------------------------------
# CLI tests (Task 1)
# ---------------------------------------------------------------------------


def _make_skill_dir_with_format(tmp_path: Path, src_md: Path) -> Path:
    """Create a tmp 'skill dir' with references/formats/<src>.md copied."""
    skill = tmp_path / "skill"
    formats = skill / "references" / "formats"
    formats.mkdir(parents=True)
    dst = formats / src_md.name
    dst.write_text(src_md.read_text(encoding="utf-8"), encoding="utf-8")
    return skill


def test_main_format_single_id(tmp_path):
    skill = _make_skill_dir_with_format(tmp_path, F121_MD)
    rc = gfs.main(["--format", "F121", "--workspace", str(skill)])
    assert rc == gfs.EXIT_OK
    assert (skill / "references" / "formats" / "F121.schema.json").exists()


def test_main_all_processes_every_md(tmp_path):
    skill = _make_skill_dir_with_format(tmp_path, F121_MD)
    _make_skill_dir_with_format  # noop, mirror copy below
    formats = skill / "references" / "formats"
    formats.joinpath(F127_MD.name).write_text(F127_MD.read_text(encoding="utf-8"), encoding="utf-8")
    formats.joinpath(C51_MD.name).write_text(C51_MD.read_text(encoding="utf-8"), encoding="utf-8")
    rc = gfs.main(["--all", "--workspace", str(skill)])
    assert rc == gfs.EXIT_OK
    assert (formats / "F121.schema.json").exists()
    assert (formats / "F127.schema.json").exists()
    assert (formats / "C51.schema.json").exists()


def test_main_check_passes_when_in_sync(tmp_path):
    skill = _make_skill_dir_with_format(tmp_path, F121_MD)
    assert gfs.main(["--all", "--workspace", str(skill)]) == gfs.EXIT_OK
    assert gfs.main(["--all", "--check", "--workspace", str(skill)]) == gfs.EXIT_OK


def test_main_check_fails_on_drift(tmp_path):
    skill = _make_skill_dir_with_format(tmp_path, F121_MD)
    assert gfs.main(["--all", "--workspace", str(skill)]) == gfs.EXIT_OK
    schema_path = skill / "references" / "formats" / "F121.schema.json"
    schema_path.write_text("{\n  \"drifted\": true\n}\n", encoding="utf-8")
    buf = io.StringIO()
    with redirect_stderr(buf):
        rc = gfs.main(["--all", "--check", "--workspace", str(skill)])
    assert rc == gfs.EXIT_FAIL
    assert "drift" in buf.getvalue().lower() or "F121" in buf.getvalue()


def test_main_missing_format_file(tmp_path):
    skill = _make_skill_dir_with_format(tmp_path, F121_MD)
    buf = io.StringIO()
    with redirect_stderr(buf):
        rc = gfs.main(["--format", "F999", "--workspace", str(skill)])
    assert rc == gfs.EXIT_MISSING


def test_main_ambiguous_md_exits_3(tmp_path):
    skill = tmp_path / "skill"
    formats = skill / "references" / "formats"
    formats.mkdir(parents=True)
    (formats / "F198-ambiguous.md").write_text(_AMBIGUOUS_LAYER_PRIORITY, encoding="utf-8")
    buf = io.StringIO()
    with redirect_stderr(buf):
        rc = gfs.main(["--format", "F198", "--workspace", str(skill)])
    assert rc == gfs.EXIT_FAIL
    assert "FormatParseError" in buf.getvalue() or "parse error" in buf.getvalue().lower() \
        or "ambiguous" in buf.getvalue().lower()


# ---------------------------------------------------------------------------
# Task 3 (B-1): 432-format coverage + golden files + all-432-self-validate
# ---------------------------------------------------------------------------


def iter_all_formats():
    """Walk references/formats/*.md (excluding files starting with '_')."""
    for p in sorted(FORMATS_DIR.glob("*.md")):
        if p.name.startswith("_"):
            continue
        fmt_id = p.stem.split("-")[0]
        yield fmt_id, p


_ALL_FORMATS = list(iter_all_formats())


@pytest.mark.parametrize("fmt_id,md_path", _ALL_FORMATS,
                         ids=[fid for fid, _ in _ALL_FORMATS])
def test_all_432_formats_parse_clean(fmt_id, md_path):
    """B-1: every format .md parses cleanly with non-empty composition per AR."""
    schema, data = gfs.parse_format(md_path)
    ars = data["aspect_ratios_suportados"]
    assert len(ars) >= 1, f"{fmt_id}: aspect_ratios_suportados is empty"
    composition = data["composition"]
    for ar in ars:
        assert ar in composition, f"{fmt_id}: AR {ar} missing from composition"
        c = composition[ar]
        lp = c.get("layer_priority")
        assert isinstance(lp, list) and len(lp) >= 1, \
            f"{fmt_id}@{ar}: layer_priority empty or non-list ({lp!r})"
        for k in ("safe_top_px", "safe_bottom_px", "safe_left_px", "safe_right_px"):
            v = c.get(k)
            assert isinstance(v, int) and v >= 0, f"{fmt_id}@{ar}: {k}={v!r} invalid"
        pp = c.get("product_position")
        assert isinstance(pp, str) and pp, f"{fmt_id}@{ar}: product_position missing"


@pytest.mark.parametrize("fmt_id", ["F121", "F127", "C51"])
def test_golden_byte_stable(fmt_id):
    """B-1 golden files: byte-stable serialization regression guard."""
    matches = list(FORMATS_DIR.glob(f"{fmt_id}-*.md")) + list(FORMATS_DIR.glob(f"{fmt_id}.md"))
    assert matches, f"{fmt_id}.md missing under {FORMATS_DIR}"
    schema, _data = gfs.parse_format(matches[0])
    actual = json.dumps(schema, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    expected_path = GOLDEN_DIR / f"{fmt_id}.expected.json"
    assert expected_path.exists(), (
        f"missing golden file {expected_path} — regenerate via the bootstrap "
        f"script in Task 3 of plan 07-04."
    )
    expected = expected_path.read_text(encoding="utf-8")
    assert actual == expected, f"{fmt_id} schema serialization drift"


def test_all_432_schemas_validate_with_draft7():
    """B-1: after --all run, every emitted schema is Draft 7 self-valid."""
    schema_paths = sorted(FORMATS_DIR.glob("*.schema.json"))
    assert len(schema_paths) >= 432, (
        f"only {len(schema_paths)} schemas on disk — run "
        f"`python plugins/nanobanana/skills/generate-ad/scripts/generate_format_schemas.py --all` first"
    )
    for p in schema_paths:
        s = json.loads(p.read_text(encoding="utf-8"))
        try:
            Draft7Validator.check_schema(s)
        except Exception as e:  # pragma: no cover — failure path
            pytest.fail(f"{p.name}: Draft 7 self-validation failed: {e}")
