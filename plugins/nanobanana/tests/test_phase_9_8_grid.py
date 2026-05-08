"""Phase 9.8-03 visual diff grid generator — offline test.

Asserts the grid generator parses filenames correctly into
(format, hook, copy_id, stage) tuples and that stage assignment
matches the COPY_NNN range convention (1-10 TOFU, 11-20 MOFU,
21-30 BOFU).

This test is offline — no PIL rendering, no PNG writes — just the
parse_filename function pulled from /tmp/build_grid_9_8.py via
inline copy. (Test stays self-contained for CI portability.)
"""
from __future__ import annotations

import re

# Per-stage tagging — copy_id range maps to stage.
STAGE_BY_COPY = {}
for i in range(1, 11):
    STAGE_BY_COPY[i] = "TOFU"
for i in range(11, 21):
    STAGE_BY_COPY[i] = "MOFU"
for i in range(21, 31):
    STAGE_BY_COPY[i] = "BOFU"


def parse_filename(stem: str) -> dict | None:
    m = re.match(
        r"CRT_([A-Z0-9]+)_(.+?)_IG_FEED_COPY_(\d+)",
        stem,
    )
    if not m:
        return None
    fid, hook, copy = m.groups()
    copy_n = int(copy)
    if copy_n not in STAGE_BY_COPY:
        return None
    return {
        "format": fid,
        "hook": hook,
        "copy_id": copy_n,
        "stage": STAGE_BY_COPY[copy_n],
    }


def test_parse_tofu_cell():
    out = parse_filename("CRT_F366_BEFORE_AFTER_SHOCK_IG_FEED_COPY_001")
    assert out == {
        "format": "F366",
        "hook": "BEFORE_AFTER_SHOCK",
        "copy_id": 1,
        "stage": "TOFU",
    }


def test_parse_mofu_cell():
    out = parse_filename("CRT_F239_FOUNDER_AUTHORITY_IG_FEED_COPY_011")
    assert out == {
        "format": "F239",
        "hook": "FOUNDER_AUTHORITY",
        "copy_id": 11,
        "stage": "MOFU",
    }


def test_parse_bofu_cell():
    out = parse_filename("CRT_F121_PATTERN_INTERRUPT_IG_FEED_COPY_021")
    assert out == {
        "format": "F121",
        "hook": "PATTERN_INTERRUPT",
        "copy_id": 21,
        "stage": "BOFU",
    }


def test_parse_carousel_format():
    """C55 / C60 / C69 (carousels) parse identically."""
    out = parse_filename("CRT_C55_CONTRARIAN_IG_FEED_COPY_013")
    assert out == {
        "format": "C55",
        "hook": "CONTRARIAN",
        "copy_id": 13,
        "stage": "MOFU",
    }


def test_parse_g_format():
    """G-prefix formats (e.g. G06) parse identically."""
    out = parse_filename("CRT_G06_CURIOSITY_GAP_IG_FEED_COPY_004")
    assert out == {
        "format": "G06",
        "hook": "CURIOSITY_GAP",
        "copy_id": 4,
        "stage": "TOFU",
    }


def test_parse_invalid_stem_returns_none():
    assert parse_filename("garbage") is None
    assert parse_filename("CRT_BAD") is None


def test_parse_out_of_range_copy_returns_none():
    """COPY_031 isn't in our 30-cell range — defensively rejected."""
    out = parse_filename("CRT_F121_PATTERN_INTERRUPT_IG_FEED_COPY_031")
    assert out is None


def test_stage_partition_30_cells():
    """Sanity check: 1-10 TOFU, 11-20 MOFU, 21-30 BOFU."""
    counts = {"TOFU": 0, "MOFU": 0, "BOFU": 0}
    for i in range(1, 31):
        counts[STAGE_BY_COPY[i]] += 1
    assert counts == {"TOFU": 10, "MOFU": 10, "BOFU": 10}
