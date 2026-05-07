"""TDD tests for scripts/audit_formats.py — cross-format brand contamination scanner.

Phase 8.7-03: scans every format file under references/formats/, extracts the
nano-banana-template block via lib.format_loader.load_format, and reports any
match against brand-specific regex patterns (Creatina, Douravita, R$ NN, etc).

Tests A-D use synthetic .md fixtures in tmp_path; Test E asserts the audit
runs clean against the real formats dir post-Plan-08.7-01 migration.
"""

from __future__ import annotations

import io
import json
import sys
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

import pytest


# Locate audit_formats.py under plugins/nanobanana/scripts/
# Test file lives at marketing/plugins/nanobanana/tests/test_audit_formats.py
# parents: [0]=tests, [1]=nanobanana, [2]=plugins, [3]=marketing
_NB_ROOT = Path(__file__).resolve().parents[1]  # plugins/nanobanana/
_AUDIT_PATH = _NB_ROOT / "scripts"
sys.path.insert(0, str(_AUDIT_PATH))


def _import_audit():
    """Lazy import so collection doesn't fail before the script exists."""
    import audit_formats  # type: ignore
    return audit_formats


def _write_format_md(
    *, dir_: Path, format_id: str, template: str,
    aspect_ratio: str = "1:1", pixels: str = "1080x1080",
) -> Path:
    """Write a minimally-valid format .md with frontmatter + template block."""
    fm = (
        "---\n"
        f"id: {format_id}\n"
        f"name: Test {format_id}\n"
        "aspect_ratios:\n"
        f"  '{aspect_ratio}':\n"
        f"    pixels: '{pixels}'\n"
        "    recommended: true\n"
        "---\n\n"
        "## Prompt Template Nano Banana Pro\n\n"
        "```nano-banana-template\n"
        f"{template}\n"
        "```\n"
    )
    p = dir_ / f"{format_id}-test.md"
    p.write_text(fm, encoding="utf-8")
    return p


# -----------------------------------------------------------------------------
# Test A: 2 clean + 1 contaminated → exit 1, 1 violation reported
# -----------------------------------------------------------------------------
def test_audit_detects_creatina_contamination(tmp_path):
    audit = _import_audit()
    formats_dir = tmp_path / "formats"
    formats_dir.mkdir()
    _write_format_md(
        dir_=formats_dir, format_id="X01",
        template="Create an ad for {PRODUCT_NAME} in {ASPECT_RATIO}.",
    )
    _write_format_md(
        dir_=formats_dir, format_id="X02",
        template="Render {PRODUCT_NAME} {HEADLINE} with {CTA_TEXT}.",
    )
    _write_format_md(
        dir_=formats_dir, format_id="X03",
        # Contaminated — literal Creatina Douravita
        template="Showcase Creatina Douravita 300g for R$ 89 only.",
    )

    rc = audit.main(["--formats-dir", str(formats_dir), "--json"])

    assert rc == 1, "should exit 1 when contamination found"


# -----------------------------------------------------------------------------
# Test B: 3 clean → exit 0, JSON has clean: true
# -----------------------------------------------------------------------------
def test_audit_clean_returns_zero_exit(tmp_path, capsys):
    audit = _import_audit()
    formats_dir = tmp_path / "formats"
    formats_dir.mkdir()
    for i in (1, 2, 3):
        _write_format_md(
            dir_=formats_dir, format_id=f"Y0{i}",
            template=(
                f"Create an ad for {{PRODUCT_NAME}} in {{ASPECT_RATIO}}. "
                f"Use {{HEADLINE}} and {{CTA_TEXT}}."
            ),
        )
    rc = audit.main(["--formats-dir", str(formats_dir), "--json"])
    assert rc == 0
    out = capsys.readouterr().out
    payload = json.loads(out)
    assert payload["clean"] is True
    assert payload["formats_scanned"] == 3
    assert payload["violations"] == []


# -----------------------------------------------------------------------------
# Test C: --json output shape
# -----------------------------------------------------------------------------
def test_audit_json_output_shape(tmp_path, capsys):
    audit = _import_audit()
    formats_dir = tmp_path / "formats"
    formats_dir.mkdir()
    _write_format_md(
        dir_=formats_dir, format_id="Z01",
        template="Buy now Creatina premium for R$ 149 special discount.",
    )
    rc = audit.main(["--formats-dir", str(formats_dir), "--json"])
    assert rc == 1
    payload = json.loads(capsys.readouterr().out)
    assert isinstance(payload["formats_scanned"], int)
    assert isinstance(payload["violations"], list)
    assert isinstance(payload["clean"], bool)
    assert payload["clean"] is False
    assert len(payload["violations"]) >= 1
    v = payload["violations"][0]
    # Each violation must carry format_id + (pattern + match) OR error
    assert "format_id" in v
    assert ("pattern" in v and "match" in v) or "error" in v


# -----------------------------------------------------------------------------
# Test D: violation includes line snippet for context
# -----------------------------------------------------------------------------
def test_audit_violation_includes_snippet(tmp_path, capsys):
    audit = _import_audit()
    formats_dir = tmp_path / "formats"
    formats_dir.mkdir()
    contaminated_line = "Featured product: Creatina Douravita 300g (R$ 89)"
    template = (
        "Create an ad for {PRODUCT_NAME}.\n"
        f"{contaminated_line}\n"
        "Use {HEADLINE} as title."
    )
    _write_format_md(dir_=formats_dir, format_id="W01", template=template)
    rc = audit.main(["--formats-dir", str(formats_dir), "--json"])
    assert rc == 1
    payload = json.loads(capsys.readouterr().out)
    snippets = [v.get("snippet", "") for v in payload["violations"] if "snippet" in v]
    # At least one snippet must include the contaminated line text
    assert any("Creatina" in s or "Douravita" in s or "R$" in s for s in snippets), (
        f"no violation snippet contains expected substrings: {snippets}"
    )


# -----------------------------------------------------------------------------
# Test E: real formats dir post-Plan-01 migration must be CLEAN (exit 0)
# -----------------------------------------------------------------------------
def test_audit_real_formats_dir_is_clean(capsys):
    audit = _import_audit()
    real_dir = (
        _NB_ROOT / "skills" / "generate-ad" / "references" / "formats"
    )
    if not real_dir.is_dir():
        pytest.skip(f"real formats dir not present: {real_dir}")
    rc = audit.main(["--formats-dir", str(real_dir), "--json"])
    payload = json.loads(capsys.readouterr().out)
    # Must scan ~432 formats
    assert payload["formats_scanned"] >= 400, (
        f"expected ~432 formats, scanned {payload['formats_scanned']}"
    )
    if rc != 0:
        # Print first 10 violations for debugging
        for v in payload["violations"][:10]:
            print(f"  VIOLATION: {v}")
    assert rc == 0, (
        f"audit found {len(payload['violations'])} violations in real formats dir; "
        f"first: {payload['violations'][:3]}"
    )
    assert payload["clean"] is True


# -----------------------------------------------------------------------------
# Test F (Phase 8.8): synthetic format with hex literal in template → violation
# -----------------------------------------------------------------------------
def test_audit_detects_hex_literal_in_template(tmp_path, capsys):
    """`--check-hex` (default ON) must flag any #RRGGBB inside a template block."""
    audit = _import_audit()
    formats_dir = tmp_path / "formats"
    formats_dir.mkdir()
    _write_format_md(
        dir_=formats_dir, format_id="H01",
        # Hex literal #FF0000 inside the template — Phase 8.8 invariant violation.
        template=(
            "Create an ad for {PRODUCT_NAME}.\n"
            "- Background: solid red #FF0000 fill.\n"
            "- CTA: {CTA_TEXT}"
        ),
    )
    rc = audit.main(["--formats-dir", str(formats_dir), "--json"])
    assert rc == 1, "audit must exit 1 when hex literal found in template"
    payload = json.loads(capsys.readouterr().out)
    assert payload["clean"] is False
    hex_violations = [
        v for v in payload["violations"] if v.get("kind") == "hex_literal"
    ]
    assert len(hex_violations) >= 1, (
        f"expected at least 1 hex_literal violation; got: {payload['violations']}"
    )
    v = hex_violations[0]
    assert v["match"].upper() == "#FF0000"
    assert v["format_id"] == "H01"
    assert "line_no" in v
    assert "snippet" in v


# -----------------------------------------------------------------------------
# Test G (Phase 8.8): real formats dir post-08.8-01 migration → zero hex
# -----------------------------------------------------------------------------
def test_audit_real_formats_dir_zero_hex(capsys):
    """Post-Plan-08.8-01 migration: 432/432 templates have zero hex literals."""
    audit = _import_audit()
    real_dir = (
        _NB_ROOT / "skills" / "generate-ad" / "references" / "formats"
    )
    if not real_dir.is_dir():
        pytest.skip(f"real formats dir not present: {real_dir}")
    rc = audit.main(["--formats-dir", str(real_dir), "--check-hex", "--json"])
    payload = json.loads(capsys.readouterr().out)
    assert payload["formats_scanned"] >= 400, (
        f"expected ~432 formats, scanned {payload['formats_scanned']}"
    )
    hex_violations = [
        v for v in payload["violations"] if v.get("kind") == "hex_literal"
    ]
    if hex_violations:
        for v in hex_violations[:10]:
            print(f"  HEX VIOLATION: {v}")
    assert hex_violations == [], (
        f"audit found {len(hex_violations)} residual hex literals in real formats "
        f"dir post-Plan-08.8-01; first: {hex_violations[:3]}"
    )
    assert rc == 0
    assert payload["clean"] is True
