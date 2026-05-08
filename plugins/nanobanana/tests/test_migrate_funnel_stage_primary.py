"""TDD tests for scripts/migrate_funnel_stage_primary.py — Phase 9.7-02.

Reads audit CSV from Plan 9.7-01 and injects `funnel_stage_primary: <inferred>`
into each format's frontmatter (additive, idempotent, with --dry-run, --force,
--low-confidence-threshold).
"""

from __future__ import annotations

import csv
import hashlib
import sys
import time
from pathlib import Path

import pytest
import yaml


_NB_ROOT = Path(__file__).resolve().parents[1]
_SCRIPTS_DIR = _NB_ROOT / "scripts"
sys.path.insert(0, str(_SCRIPTS_DIR))


def _import_migrate():
    import migrate_funnel_stage_primary  # type: ignore
    return migrate_funnel_stage_primary


# -----------------------------------------------------------------------------
# Helpers
# -----------------------------------------------------------------------------
def _write_csv(path: Path, rows: list[dict]) -> None:
    cols = [
        "format_id", "current_stages", "primary_inferred",
        "confidence", "evidence_keywords", "low_confidence",
    ]
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def _write_format_md(
    *, dir_: Path, format_id: str,
    name: str = "Test", category: str = "Cat",
    subcategory: str = "Sub",
    funnel_stages: list[str] | None = None,
    extra_frontmatter: str = "",
    body: str = "",
) -> Path:
    fs_lines = "\n".join(f"- {s}" for s in (funnel_stages or ["mofu"]))
    body = body or (
        "## Prompt Template Nano Banana Pro\n\n"
        "```nano-banana-template\n"
        "Render {PRODUCT_NAME} in {ASPECT_RATIO}.\n"
        "```\n"
    )
    fm = (
        "---\n"
        f"id: {format_id}\n"
        f"name: {name}\n"
        f"category: {category}\n"
        f"subcategory: {subcategory}\n"
        f"funnel_stages:\n{fs_lines}\n"
        f"{extra_frontmatter}"
        "aspect_ratios:\n"
        "  '1:1':\n"
        "    pixels: '1080x1080'\n"
        "    recommended: true\n"
        "---\n\n"
        f"{body}"
    )
    p = dir_ / f"{format_id}-test.md"
    p.write_text(fm, encoding="utf-8")
    return p


def _read_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    _, fm_block, _body = text.split("---\n", 2)
    return yaml.safe_load(fm_block) or {}


def _file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# -----------------------------------------------------------------------------
# Tests
# -----------------------------------------------------------------------------
def test_dry_run_does_not_write(tmp_path):
    mig = _import_migrate()
    fmts = tmp_path / "formats"
    fmts.mkdir()
    p = _write_format_md(dir_=fmts, format_id="A01", funnel_stages=["mofu", "bofu"])
    csv_path = tmp_path / "audit.csv"
    _write_csv(csv_path, [{
        "format_id": "A01", "current_stages": "mofu;bofu",
        "primary_inferred": "bofu", "confidence": "0.900",
        "evidence_keywords": "scarcity", "low_confidence": "false",
    }])
    before = _file_hash(p)
    rc = mig.main([
        "--audit-csv", str(csv_path),
        "--formats-dir", str(fmts),
        "--dry-run",
    ])
    assert rc == 0
    assert _file_hash(p) == before


def test_writes_funnel_stage_primary(tmp_path):
    mig = _import_migrate()
    fmts = tmp_path / "formats"
    fmts.mkdir()
    p = _write_format_md(dir_=fmts, format_id="A01", funnel_stages=["mofu", "bofu"])
    csv_path = tmp_path / "audit.csv"
    _write_csv(csv_path, [{
        "format_id": "A01", "current_stages": "mofu;bofu",
        "primary_inferred": "bofu", "confidence": "0.900",
        "evidence_keywords": "scarcity", "low_confidence": "false",
    }])
    rc = mig.main([
        "--audit-csv", str(csv_path),
        "--formats-dir", str(fmts),
    ])
    assert rc == 0
    fm = _read_frontmatter(p)
    assert fm["funnel_stage_primary"] == "bofu"


def test_idempotent_skip_when_field_present(tmp_path):
    mig = _import_migrate()
    fmts = tmp_path / "formats"
    fmts.mkdir()
    p = _write_format_md(
        dir_=fmts, format_id="A01", funnel_stages=["mofu", "bofu"],
        extra_frontmatter="funnel_stage_primary: mofu\n",
    )
    csv_path = tmp_path / "audit.csv"
    _write_csv(csv_path, [{
        "format_id": "A01", "current_stages": "mofu;bofu",
        "primary_inferred": "bofu", "confidence": "0.900",
        "evidence_keywords": "scarcity", "low_confidence": "false",
    }])
    before = _file_hash(p)
    rc = mig.main([
        "--audit-csv", str(csv_path),
        "--formats-dir", str(fmts),
    ])
    assert rc == 0
    assert _file_hash(p) == before
    fm = _read_frontmatter(p)
    assert fm["funnel_stage_primary"] == "mofu"


def test_force_overrides_existing(tmp_path):
    mig = _import_migrate()
    fmts = tmp_path / "formats"
    fmts.mkdir()
    p = _write_format_md(
        dir_=fmts, format_id="A01", funnel_stages=["mofu", "bofu"],
        extra_frontmatter="funnel_stage_primary: mofu\n",
    )
    csv_path = tmp_path / "audit.csv"
    _write_csv(csv_path, [{
        "format_id": "A01", "current_stages": "mofu;bofu",
        "primary_inferred": "bofu", "confidence": "0.900",
        "evidence_keywords": "scarcity", "low_confidence": "false",
    }])
    rc = mig.main([
        "--audit-csv", str(csv_path),
        "--formats-dir", str(fmts),
        "--force",
    ])
    assert rc == 0
    fm = _read_frontmatter(p)
    assert fm["funnel_stage_primary"] == "bofu"


def test_low_confidence_skipped_below_threshold(tmp_path):
    mig = _import_migrate()
    fmts = tmp_path / "formats"
    fmts.mkdir()
    p = _write_format_md(dir_=fmts, format_id="A01", funnel_stages=["mofu"])
    csv_path = tmp_path / "audit.csv"
    _write_csv(csv_path, [{
        "format_id": "A01", "current_stages": "mofu",
        "primary_inferred": "mofu", "confidence": "0.300",
        "evidence_keywords": "", "low_confidence": "true",
    }])
    rc = mig.main([
        "--audit-csv", str(csv_path),
        "--formats-dir", str(fmts),
    ])
    assert rc == 0
    fm = _read_frontmatter(p)
    assert "funnel_stage_primary" not in fm


def test_low_confidence_threshold_override(tmp_path):
    mig = _import_migrate()
    fmts = tmp_path / "formats"
    fmts.mkdir()
    p = _write_format_md(dir_=fmts, format_id="A01", funnel_stages=["mofu"])
    csv_path = tmp_path / "audit.csv"
    _write_csv(csv_path, [{
        "format_id": "A01", "current_stages": "mofu",
        "primary_inferred": "mofu", "confidence": "0.300",
        "evidence_keywords": "", "low_confidence": "true",
    }])
    rc = mig.main([
        "--audit-csv", str(csv_path),
        "--formats-dir", str(fmts),
        "--low-confidence-threshold", "0.2",
    ])
    assert rc == 0
    fm = _read_frontmatter(p)
    assert fm["funnel_stage_primary"] == "mofu"


def test_preserves_other_frontmatter_keys(tmp_path):
    mig = _import_migrate()
    fmts = tmp_path / "formats"
    fmts.mkdir()
    p = _write_format_md(
        dir_=fmts, format_id="A01",
        name="My Format", category="Cat A", subcategory="Sub B",
        funnel_stages=["mofu", "bofu"],
    )
    csv_path = tmp_path / "audit.csv"
    _write_csv(csv_path, [{
        "format_id": "A01", "current_stages": "mofu;bofu",
        "primary_inferred": "bofu", "confidence": "0.900",
        "evidence_keywords": "", "low_confidence": "false",
    }])
    rc = mig.main([
        "--audit-csv", str(csv_path),
        "--formats-dir", str(fmts),
    ])
    assert rc == 0
    fm = _read_frontmatter(p)
    assert fm["id"] == "A01"
    assert fm["name"] == "My Format"
    assert fm["category"] == "Cat A"
    assert fm["subcategory"] == "Sub B"
    assert fm["funnel_stages"] == ["mofu", "bofu"]
    assert fm["funnel_stage_primary"] == "bofu"
    assert "aspect_ratios" in fm


def test_preserves_template_block(tmp_path):
    mig = _import_migrate()
    fmts = tmp_path / "formats"
    fmts.mkdir()
    body = (
        "## Prompt Template Nano Banana Pro\n\n"
        "```nano-banana-template\n"
        "Render {PRODUCT_NAME} in {ASPECT_RATIO}.\n"
        "Multi-line.\n"
        "    Indented.\n"
        "```\n\n"
        "## Visual DNA\n"
        "- Color: red.\n"
    )
    p = _write_format_md(
        dir_=fmts, format_id="A01",
        funnel_stages=["mofu", "bofu"], body=body,
    )
    csv_path = tmp_path / "audit.csv"
    _write_csv(csv_path, [{
        "format_id": "A01", "current_stages": "mofu;bofu",
        "primary_inferred": "bofu", "confidence": "0.900",
        "evidence_keywords": "", "low_confidence": "false",
    }])
    rc = mig.main([
        "--audit-csv", str(csv_path),
        "--formats-dir", str(fmts),
    ])
    assert rc == 0
    text = p.read_text(encoding="utf-8")
    _, _fm, body_after = text.split("---\n", 2)
    assert body_after.lstrip("\n") == body


def test_csv_row_missing_format_id_is_skipped_with_warning(tmp_path, capsys):
    mig = _import_migrate()
    fmts = tmp_path / "formats"
    fmts.mkdir()
    # NO file written for A01
    csv_path = tmp_path / "audit.csv"
    _write_csv(csv_path, [{
        "format_id": "A01", "current_stages": "mofu",
        "primary_inferred": "mofu", "confidence": "0.900",
        "evidence_keywords": "", "low_confidence": "false",
    }])
    rc = mig.main([
        "--audit-csv", str(csv_path),
        "--formats-dir", str(fmts),
    ])
    assert rc == 0


def test_summary_counts(tmp_path, capsys):
    mig = _import_migrate()
    fmts = tmp_path / "formats"
    fmts.mkdir()
    _write_format_md(dir_=fmts, format_id="A01", funnel_stages=["bofu"])
    _write_format_md(dir_=fmts, format_id="A02", funnel_stages=["mofu"])
    csv_path = tmp_path / "audit.csv"
    _write_csv(csv_path, [
        {
            "format_id": "A01", "current_stages": "bofu",
            "primary_inferred": "bofu", "confidence": "0.900",
            "evidence_keywords": "", "low_confidence": "false",
        },
        {
            "format_id": "A02", "current_stages": "mofu",
            "primary_inferred": "mofu", "confidence": "0.300",
            "evidence_keywords": "", "low_confidence": "true",
        },
    ])
    rc = mig.main([
        "--audit-csv", str(csv_path),
        "--formats-dir", str(fmts),
        "--summary",
    ])
    assert rc == 0
    out = capsys.readouterr().out
    assert "injected" in out.lower()
    assert "deferred" in out.lower() or "low_confidence" in out.lower()


@pytest.mark.slow
def test_real_catalog_dry_run_round_trips():
    mig = _import_migrate()
    real_fmts = (
        Path(__file__).resolve().parents[1]
        / "skills" / "generate-ad" / "references" / "formats"
    )
    real_csv = real_fmts.parent / "formats-funnel-audit.csv"
    if not real_csv.exists():
        pytest.skip("audit CSV not present")
    sample_files = sorted(real_fmts.glob("F*.md"))[:30]
    snapshots = {p: _file_hash(p) for p in sample_files}
    rc = mig.main([
        "--audit-csv", str(real_csv),
        "--formats-dir", str(real_fmts),
        "--dry-run",
    ])
    assert rc == 0
    for p, h in snapshots.items():
        assert _file_hash(p) == h, f"{p.name} changed under --dry-run"
