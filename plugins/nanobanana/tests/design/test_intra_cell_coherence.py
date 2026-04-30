"""P0.6 intra-cell coherence tests - Plan 07-09."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))
_SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))

from test_validate_design_bank_global import entry, palette_a, palette_b, typography, write_bank


def read_events(ws: Path) -> list[dict]:
    events: list[dict] = []
    for path in sorted((ws / ".log").glob("design-build.jsonl*")):
        if not path.is_file():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                events.append(json.loads(line))
    return events


def test_check_intra_cell_coherence_passes_identical_entries() -> None:
    from scripts.validate_design_bank_global import check_intra_cell_coherence

    entries = [
        entry("F121", "curiosity-gap", "COPY_001", colors=palette_a(), placement="ig_feed"),
        entry("F121", "curiosity-gap", "COPY_001", colors=palette_a(), placement="ig_stories"),
    ]
    assert check_intra_cell_coherence(entries) == []


def test_check_intra_cell_coherence_flags_color_divergence() -> None:
    from scripts.validate_design_bank_global import check_intra_cell_coherence

    entries = [
        entry("F121", "curiosity-gap", "COPY_001", colors=palette_a(), placement="ig_feed"),
        entry("F121", "curiosity-gap", "COPY_001", colors=palette_b(), placement="ig_stories"),
    ]
    issues = check_intra_cell_coherence(entries)
    assert issues
    assert issues[0].check == "intra_cell_coherence"
    assert issues[0].severity == "fail"


def test_check_intra_cell_coherence_flags_typography_divergence() -> None:
    from scripts.validate_design_bank_global import check_intra_cell_coherence

    first = entry("F121", "curiosity-gap", "COPY_001", colors=palette_a(), placement="ig_feed")
    second = entry("F121", "curiosity-gap", "COPY_001", colors=palette_a(), placement="ig_stories")
    second["typography"] = typography() | {"badge": {"role": "secundaria", "weight": "regular", "case": "title", "size_relative": 0.04}}
    issues = check_intra_cell_coherence([first, second])
    assert issues
    assert "typography" in issues[0].message


def test_build_design_consolidate_preserves_color_and_typography(tmp_path: Path) -> None:
    from scripts.build_design import consolidate_bank
    from test_build_design_consolidation import _seed_one_valid_cell
    from scripts.validate_design_bank_global import check_intra_cell_coherence

    ws = _seed_one_valid_cell(tmp_path)
    bank = consolidate_bank(ws, design_run_id="DW-2026-04-30-test", research_data="2026-04-30", trace_id="t")
    entries = bank["entries"]
    assert len(entries) == 2
    assert check_intra_cell_coherence(entries) == []


def test_main_skips_cross_batch_when_coherence_fails(tmp_path: Path) -> None:
    from scripts.validate_design_bank_global import EXIT_RUNTIME, main

    ws = tmp_path / "campaign"
    divergent = [
        entry("F121", "curiosity-gap", "COPY_001", colors=palette_a(), placement="ig_feed"),
        entry("F121", "curiosity-gap", "COPY_001", colors=palette_b(), placement="ig_stories"),
        entry("F127", "social-proof", "COPY_002", colors=palette_a(), placement="ig_feed"),
    ]
    write_bank(ws, divergent)
    assert main(["--workspace", str(ws), "--trace-id", "t-w7"]) == EXIT_RUNTIME
    events = read_events(ws)
    assert any(e.get("event") == "intra_cell_coherence_violation" for e in events)
    assert any(e.get("event") == "cross_batch_skipped_due_to_coherence_violations" for e in events)
    assert not any(e.get("event") == "cosine_conflict_palette" for e in events)
