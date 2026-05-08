"""TDD tests for filter_by_funnel_stage + format_router.resolve(stage_filter=...).

Phase 9.7-03: filter API consumes funnel_stage_primary written by Plan 9.7-02.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest


_NB_ROOT = Path(__file__).resolve().parents[1]
_SKILL_DIR = _NB_ROOT / "skills" / "generate-ad"
sys.path.insert(0, str(_SKILL_DIR))


# -----------------------------------------------------------------------------
# Synthetic format helper (frontmatter + minimal template fence)
# -----------------------------------------------------------------------------
def _write_format_md(
    *, dir_: Path, format_id: str,
    funnel_stages: list[str],
    funnel_stage_primary: str | None = None,
) -> Path:
    fs_lines = "\n".join(f"- {s}" for s in funnel_stages)
    primary_line = (
        f"funnel_stage_primary: {funnel_stage_primary}\n"
        if funnel_stage_primary else ""
    )
    fm = (
        "---\n"
        f"id: {format_id}\n"
        f"name: Test {format_id}\n"
        f"funnel_stages:\n{fs_lines}\n"
        f"{primary_line}"
        "aspect_ratios:\n"
        "  '1:1':\n"
        "    pixels: '1080x1080'\n"
        "    recommended: true\n"
        "---\n\n"
        "## Prompt Template Nano Banana Pro\n\n"
        "```nano-banana-template\n"
        "Render {PRODUCT_NAME} in {ASPECT_RATIO}.\n"
        "```\n"
    )
    p = dir_ / f"{format_id}-test.md"
    p.write_text(fm, encoding="utf-8")
    return p


# -----------------------------------------------------------------------------
# filter_by_funnel_stage
# -----------------------------------------------------------------------------
def test_filter_returns_only_matching_primary(tmp_path):
    from lib.format_loader import filter_by_funnel_stage  # type: ignore
    fmts = tmp_path / "formats"
    fmts.mkdir()
    _write_format_md(dir_=fmts, format_id="A01",
                     funnel_stages=["mofu", "bofu"],
                     funnel_stage_primary="bofu")
    _write_format_md(dir_=fmts, format_id="A02",
                     funnel_stages=["mofu"],
                     funnel_stage_primary="mofu")
    _write_format_md(dir_=fmts, format_id="A03",
                     funnel_stages=["tofu", "mofu"],
                     funnel_stage_primary="tofu")
    bofu = filter_by_funnel_stage("bofu", formats_dir=fmts)
    assert {f.id for f in bofu} == {"A01"}


def test_filter_skips_formats_without_primary_field(tmp_path):
    from lib.format_loader import filter_by_funnel_stage  # type: ignore
    fmts = tmp_path / "formats"
    fmts.mkdir()
    _write_format_md(dir_=fmts, format_id="B01",
                     funnel_stages=["mofu"], funnel_stage_primary="mofu")
    _write_format_md(dir_=fmts, format_id="B02",
                     funnel_stages=["mofu"])  # no primary
    res = filter_by_funnel_stage("mofu", formats_dir=fmts)
    assert {f.id for f in res} == {"B01"}


def test_filter_returns_sorted_by_id(tmp_path):
    from lib.format_loader import filter_by_funnel_stage  # type: ignore
    fmts = tmp_path / "formats"
    fmts.mkdir()
    for fid in ["C03", "C01", "C02"]:
        _write_format_md(dir_=fmts, format_id=fid,
                         funnel_stages=["bofu"], funnel_stage_primary="bofu")
    res = filter_by_funnel_stage("bofu", formats_dir=fmts)
    assert [f.id for f in res] == ["C01", "C02", "C03"]


def test_filter_invalid_stage_raises():
    from lib.format_loader import filter_by_funnel_stage  # type: ignore
    with pytest.raises(ValueError):
        filter_by_funnel_stage("middle", formats_dir=Path("/tmp/nonexistent"))


def test_filter_empty_when_no_match(tmp_path):
    from lib.format_loader import filter_by_funnel_stage  # type: ignore
    fmts = tmp_path / "formats"
    fmts.mkdir()
    _write_format_md(dir_=fmts, format_id="D01",
                     funnel_stages=["bofu"], funnel_stage_primary="bofu")
    res = filter_by_funnel_stage("tofu", formats_dir=fmts)
    assert res == []


# -----------------------------------------------------------------------------
# format_router.resolve(stage_filter=...)
# -----------------------------------------------------------------------------
def test_router_no_stage_filter_preserves_legacy(tmp_path):
    from lib.format_router import resolve, HOOK_TO_FORMAT_FAMILY  # type: ignore
    fmts = tmp_path / "formats"
    fmts.mkdir()
    # Create files matching the table for "pas"
    for fid in HOOK_TO_FORMAT_FAMILY["pas"]:
        _write_format_md(dir_=fmts, format_id=fid,
                         funnel_stages=["mofu"], funnel_stage_primary="mofu")
    fid, src = resolve("pas", formats_dir=fmts)
    assert fid == HOOK_TO_FORMAT_FAMILY["pas"][0]
    assert src == "router"


def test_router_with_stage_filter_picks_matching_candidate(tmp_path):
    from lib.format_router import resolve, HOOK_TO_FORMAT_FAMILY  # type: ignore
    fmts = tmp_path / "formats"
    fmts.mkdir()
    cands = HOOK_TO_FORMAT_FAMILY["pas"]
    # First candidate is mofu, second is bofu, third is tofu — stage_filter
    # should pick the bofu one.
    stages = ["mofu", "bofu", "tofu"]
    for fid, stage in zip(cands, stages):
        _write_format_md(dir_=fmts, format_id=fid,
                         funnel_stages=[stage], funnel_stage_primary=stage)
    # Need fallback present too
    _write_format_md(dir_=fmts, format_id="F121",
                     funnel_stages=["bofu"], funnel_stage_primary="bofu")
    fid, src = resolve("pas", formats_dir=fmts, stage_filter="bofu")
    assert fid == cands[1]
    assert src == "router"


def test_router_stage_filter_empty_candidates_falls_back(tmp_path):
    from lib.format_router import resolve, HOOK_TO_FORMAT_FAMILY, FALLBACK_FORMAT  # type: ignore
    fmts = tmp_path / "formats"
    fmts.mkdir()
    # Candidates exist but none match stage_filter.
    for fid in HOOK_TO_FORMAT_FAMILY["pas"]:
        _write_format_md(dir_=fmts, format_id=fid,
                         funnel_stages=["mofu"], funnel_stage_primary="mofu")
    # Fallback exists with bofu so test still resolves.
    _write_format_md(dir_=fmts, format_id="F121",
                     funnel_stages=["bofu"], funnel_stage_primary="bofu")
    fid, src = resolve("pas", formats_dir=fmts, stage_filter="bofu")
    assert fid == FALLBACK_FORMAT
    assert src == "fallback"


def test_router_invalid_stage_filter_raises(tmp_path):
    from lib.format_router import resolve  # type: ignore
    fmts = tmp_path / "formats"
    fmts.mkdir()
    with pytest.raises(ValueError):
        resolve("pas", formats_dir=fmts, stage_filter="middle")


def test_router_override_bypasses_stage_filter(tmp_path):
    """Explicit override always wins, even with stage_filter set."""
    from lib.format_router import resolve  # type: ignore
    fmts = tmp_path / "formats"
    fmts.mkdir()
    fid, src = resolve(
        "pas", formats_dir=fmts,
        override="F999", stage_filter="bofu",
    )
    assert fid == "F999"
    assert src == "override"


# -----------------------------------------------------------------------------
# Real-catalog smoke
# -----------------------------------------------------------------------------
@pytest.mark.slow
def test_filter_real_catalog_per_stage_counts():
    from lib.format_loader import filter_by_funnel_stage  # type: ignore
    real_fmts = (
        Path(__file__).resolve().parents[1]
        / "skills" / "generate-ad" / "references" / "formats"
    )
    tofu = filter_by_funnel_stage("tofu", formats_dir=real_fmts)
    mofu = filter_by_funnel_stage("mofu", formats_dir=real_fmts)
    bofu = filter_by_funnel_stage("bofu", formats_dir=real_fmts)
    # Each stage should be non-empty after migration
    assert len(tofu) > 0
    assert len(mofu) > 0
    assert len(bofu) > 0
    # And total of 376 (the 56 deferred have no primary, so excluded)
    assert len(tofu) + len(mofu) + len(bofu) == 376
