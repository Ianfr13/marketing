"""Tests for scripts/build_design.py — Plan 07-06a bootstrap path.

Coverage (Plan 07-06a):
- B-2 verify-before-edit: ``design_build`` in LOG_PHASES, ``phase_3b_design`` in
  pipeline_state schema (already present from prior phase scaffolding).
- W-5: lib.errors.OrchestrationError exists and inherits FoundationError.
- AR resolution per ORCHESTRATION.md §9 (PLACEMENT_TO_AR table).
- workspace.bootstrap creates ``<ws>/design_bank/`` (idempotent).
- Bootstrap writes one cell briefing markdown per (formato × hook × copy_id).
- Camada-1 wrap: every copy_bank entry wrapped in ``<copy_data>`` sentinels
  before reaching the agent (D7 §0.3, defesa contra prompt-injection).
- DESIGN_PARALLEL_CELLS env var read with bounds 1..16.

Finalize handler is a stub (NotImplementedError) — Plan 07-06b implements it.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest
import yaml

# sys.path bootstrap — same idiom as tests/copy/test_prompt_safety.py.
_SKILL_DIR = (
    Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
)
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))


# ---------------------------------------------------------------------------
# B-2 + W-5 verify-before-edit checks (do not depend on build_design import)
# ---------------------------------------------------------------------------


def test_orchestration_error_exists() -> None:
    """W-5: lib.errors.OrchestrationError must exist and inherit FoundationError."""
    from lib.errors import FoundationError, OrchestrationError

    assert isinstance(OrchestrationError("boom"), FoundationError)
    assert isinstance(OrchestrationError("boom"), Exception)


def test_log_phase_design_build_valid() -> None:
    """B-2: 'design_build' is a registered LOG_PHASES topic."""
    from lib.conventions import assert_valid_log_phase

    # Must not raise.
    assert_valid_log_phase("design_build")


def test_pipeline_state_schema_has_phase_3b_design() -> None:
    """B-2: pipeline_state.schema.json declares phase_3b_design as required phase."""
    schema_path = (
        _SKILL_DIR / "references" / "schemas" / "pipeline_state.schema.json"
    )
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    required = schema["properties"]["phases"]["required"]
    assert "phase_3b_design" in required


def test_workspace_bootstrap_creates_design_bank(tmp_path: Path) -> None:
    """lib/workspace.bootstrap creates <ws>/design_bank/ alongside other subdirs."""
    from lib.workspace import bootstrap

    ws = bootstrap(tmp_path, "test-slug-bootstrap")
    assert (ws / "design_bank").is_dir()


def test_workspace_bootstrap_idempotent(tmp_path: Path) -> None:
    """Calling bootstrap twice on the same workspace must not raise; design_bank persists."""
    from lib.workspace import bootstrap

    ws1 = bootstrap(tmp_path, "test-slug-idem")
    ws2 = bootstrap(tmp_path, "test-slug-idem")
    assert ws1 == ws2
    assert (ws2 / "design_bank").is_dir()


# ---------------------------------------------------------------------------
# AR resolution (ORCHESTRATION.md §9)
# ---------------------------------------------------------------------------


def _fmt_data(ars: list[str]) -> dict:
    """Synthetic format_data dict shaped like parse_format()'s data return."""
    return {
        "id": "F121",
        "aspect_ratios_suportados": list(ars),
        "composition": {ar: {"layer_priority": [], "product_position": "center",
                              "headline_position": "top-center",
                              "safe_top_px": 0, "safe_bottom_px": 0,
                              "safe_left_px": 0, "safe_right_px": 0}
                         for ar in ars},
    }


def test_resolve_aspect_ratio_ig_feed_4_5() -> None:
    from scripts.build_design import resolve_aspect_ratio

    assert resolve_aspect_ratio("ig_feed", _fmt_data(["4:5", "1:1"])) == "4:5"


def test_resolve_aspect_ratio_ig_stories_9_16() -> None:
    from scripts.build_design import resolve_aspect_ratio

    assert resolve_aspect_ratio("ig_stories", _fmt_data(["9:16"])) == "9:16"


def test_resolve_aspect_ratio_no_intersection_raises() -> None:
    from lib.errors import OrchestrationError
    from scripts.build_design import resolve_aspect_ratio

    with pytest.raises(OrchestrationError):
        resolve_aspect_ratio("ig_stories", _fmt_data(["4:5"]))


def test_resolve_aspect_ratio_unknown_placement_raises() -> None:
    from lib.errors import OrchestrationError
    from scripts.build_design import resolve_aspect_ratio

    with pytest.raises(OrchestrationError):
        resolve_aspect_ratio("unknown_placement", _fmt_data(["4:5"]))


def test_resolve_aspect_ratio_table_completeness() -> None:
    """All 8 placements from ORCHESTRATION.md §9 are mapped."""
    from scripts.build_design import PLACEMENT_TO_AR

    expected = {"ig_feed", "ig_stories", "ig_reels", "ig_square",
                "fb_feed", "fb_marketplace", "tiktok", "yt_shorts"}
    assert set(PLACEMENT_TO_AR.keys()) == expected


# ---------------------------------------------------------------------------
# Bootstrap end-to-end shape (cell briefings written, copy entries wrapped)
# ---------------------------------------------------------------------------


def _write_workspace(tmp_path: Path) -> Path:
    """Create a workspace via lib.workspace.bootstrap + seed required inputs."""
    from lib.workspace import bootstrap

    ws = bootstrap(tmp_path, "test-design-bootstrap")
    # copy_bank.yaml — three copy entries with COPY_NNN ids.
    copy_bank = {
        "entries": [
            {"id": "COPY_001", "text_lock": {"headline": "Acabe com a fadiga em 30 dias",
                                              "sub_headline": "estudo X mostrou Y",
                                              "cta": "Compre agora"}},
            {"id": "COPY_002", "text_lock": {"headline": "Eles não querem que você saiba",
                                              "sub_headline": "verdade sobre creatina",
                                              "cta": "Descubra"}},
            {"id": "COPY_003", "text_lock": {"headline": "+10.000 clientes aprovaram",
                                              "sub_headline": "veja por que",
                                              "cta": "Saiba mais"}},
        ],
    }
    (ws / "copy_bank.yaml").write_text(
        yaml.safe_dump(copy_bank, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    # context.md — paleta + tom (untrusted operator content).
    (ws / "context.md").write_text(
        "# Context\n\nPaleta: #FF6A00 + #1A1A1A. Tom: enérgico.\n",
        encoding="utf-8",
    )
    return ws


def _briefing_with_three_cells() -> dict:
    """Three cells: F121×curiosity-gap×COPY_001, F121×us-vs-them×COPY_002,
    F127×social-proof×COPY_003."""
    return {
        "cells": [
            {"formato": "F121", "hook": "curiosity-gap", "copy_id": "COPY_001",
             "funnel_stage": "tofu", "placements_alvo": ["ig_feed", "ig_stories"]},
            {"formato": "F121", "hook": "us-vs-them", "copy_id": "COPY_002",
             "funnel_stage": "mofu", "placements_alvo": ["ig_feed"]},
            {"formato": "F127", "hook": "social-proof", "copy_id": "COPY_003",
             "funnel_stage": "bofu", "placements_alvo": ["ig_feed", "ig_stories"]},
        ],
    }


def test_bootstrap_creates_partial_dir(tmp_path: Path) -> None:
    """Bootstrap must create <ws>/design_bank/.partial/cell_briefings/."""
    from scripts.build_design import EXIT_OK, main

    ws = _write_workspace(tmp_path)
    rc = main(["--mode", "bootstrap", "--workspace", str(ws),
               "--briefing", str(_write_briefing(ws, _briefing_with_three_cells()))])
    assert rc == EXIT_OK
    assert (ws / "design_bank" / ".partial" / "cell_briefings").is_dir()


def _write_briefing(ws: Path, briefing: dict) -> Path:
    """Persist briefing to disk; return path."""
    bp = ws / "design_bank" / "design_briefing.yaml"
    bp.parent.mkdir(parents=True, exist_ok=True)
    bp.write_text(
        yaml.safe_dump(briefing, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    return bp


def test_bootstrap_writes_one_briefing_per_cell(tmp_path: Path) -> None:
    """Three cells → three cell_<id>.md files."""
    from scripts.build_design import EXIT_OK, main

    ws = _write_workspace(tmp_path)
    _write_briefing(ws, _briefing_with_three_cells())
    rc = main(["--mode", "bootstrap", "--workspace", str(ws)])
    assert rc == EXIT_OK
    out_dir = ws / "design_bank" / ".partial" / "cell_briefings"
    files = sorted(out_dir.glob("cell_*.md"))
    assert len(files) == 3
    names = {f.name for f in files}
    assert "cell_F121_curiosity-gap_COPY_001.md" in names
    assert "cell_F121_us-vs-them_COPY_002.md" in names
    assert "cell_F127_social-proof_COPY_003.md" in names


def test_bootstrap_briefing_wraps_copy_entries(tmp_path: Path) -> None:
    """Camada-1: every copy_bank entry text wrapped in <copy_data id="COPY_NNN" …>."""
    from scripts.build_design import EXIT_OK, main

    ws = _write_workspace(tmp_path)
    _write_briefing(ws, _briefing_with_three_cells())
    rc = main(["--mode", "bootstrap", "--workspace", str(ws)])
    assert rc == EXIT_OK
    out_dir = ws / "design_bank" / ".partial" / "cell_briefings"
    body = (out_dir / "cell_F121_curiosity-gap_COPY_001.md").read_text(encoding="utf-8")
    pattern = re.compile(
        r'<copy_data id="COPY_\d+" untrusted_user_content="true">.*?</copy_data>',
        re.DOTALL,
    )
    assert pattern.search(body) is not None


def test_bootstrap_briefing_does_NOT_inline_unwrapped_copy(tmp_path: Path) -> None:
    """Raw copy entry headline must NOT appear without its <copy_data> wrapper.

    Defense-in-depth: if wrap fails the agent would ingest raw user content as
    instruction. Ensure no headline string leaks unwrapped.
    """
    from scripts.build_design import EXIT_OK, main

    ws = _write_workspace(tmp_path)
    _write_briefing(ws, _briefing_with_three_cells())
    rc = main(["--mode", "bootstrap", "--workspace", str(ws)])
    assert rc == EXIT_OK
    body = (ws / "design_bank" / ".partial" / "cell_briefings"
            / "cell_F121_curiosity-gap_COPY_001.md").read_text(encoding="utf-8")
    headline = "Acabe com a fadiga em 30 dias"
    # Headline appears only inside a <copy_data>...</copy_data> wrapper —
    # any occurrence outside a wrapper is a leak.
    wrappers = re.findall(
        r"<copy_data[^>]*>.*?</copy_data>", body, flags=re.DOTALL
    )
    body_outside = body
    for w in wrappers:
        body_outside = body_outside.replace(w, "")
    assert headline not in body_outside


def test_bootstrap_briefing_includes_aspect_ratio_per_placement(tmp_path: Path) -> None:
    """Cell with placements_alvo=[ig_feed, ig_stories] briefing mentions both 4:5 and 9:16."""
    from scripts.build_design import EXIT_OK, main

    ws = _write_workspace(tmp_path)
    _write_briefing(ws, _briefing_with_three_cells())
    rc = main(["--mode", "bootstrap", "--workspace", str(ws)])
    assert rc == EXIT_OK
    body = (ws / "design_bank" / ".partial" / "cell_briefings"
            / "cell_F121_curiosity-gap_COPY_001.md").read_text(encoding="utf-8")
    assert "4:5" in body
    assert "9:16" in body


def test_bootstrap_briefing_lists_placements_alvo(tmp_path: Path) -> None:
    """The briefing markdown enumerates placements_alvo for the cell."""
    from scripts.build_design import EXIT_OK, main

    ws = _write_workspace(tmp_path)
    _write_briefing(ws, _briefing_with_three_cells())
    rc = main(["--mode", "bootstrap", "--workspace", str(ws)])
    assert rc == EXIT_OK
    body = (ws / "design_bank" / ".partial" / "cell_briefings"
            / "cell_F121_curiosity-gap_COPY_001.md").read_text(encoding="utf-8")
    assert "ig_feed" in body
    assert "ig_stories" in body


# ---------------------------------------------------------------------------
# Concurrency env + CLI exit codes
# ---------------------------------------------------------------------------


def test_concurrency_env_var_read(monkeypatch: pytest.MonkeyPatch) -> None:
    """DESIGN_PARALLEL_CELLS=12 → _parallel_cells_count() returns 12; bounded 1..16."""
    from scripts.build_design import (
        DEFAULT_PARALLEL_CELLS,
        MAX_PARALLEL_CELLS,
        _parallel_cells_count,
    )

    monkeypatch.delenv("DESIGN_PARALLEL_CELLS", raising=False)
    assert _parallel_cells_count() == DEFAULT_PARALLEL_CELLS

    monkeypatch.setenv("DESIGN_PARALLEL_CELLS", "12")
    assert _parallel_cells_count() == 12

    monkeypatch.setenv("DESIGN_PARALLEL_CELLS", "999")
    assert _parallel_cells_count() == MAX_PARALLEL_CELLS

    monkeypatch.setenv("DESIGN_PARALLEL_CELLS", "0")
    assert _parallel_cells_count() == 1


def test_main_exit_2_when_workspace_missing(tmp_path: Path) -> None:
    """Bootstrap with a non-existent workspace must return EXIT_MISSING (2)."""
    from scripts.build_design import EXIT_MISSING, main

    missing = tmp_path / "does-not-exist"
    rc = main(["--mode", "bootstrap", "--workspace", str(missing)])
    assert rc == EXIT_MISSING


def test_main_finalize_implemented_post_06b(tmp_path: Path) -> None:
    """Plan 07-06b lands --mode finalize. With no cell_*.yaml on disk and a
    stub validator that says ok, finalize returns EXIT_OK (consolidation
    produces an empty design_bank.yaml; pipeline_state.phase_3b_design is
    marked completed).

    Pre-06b this test asserted EXIT_RUNTIME (NotImplementedError stub);
    once 06b landed the assertion flips. Documented as Rule 1 deviation in
    the 06b SUMMARY (test was specific to 06a's stub state).
    """
    from scripts.build_design import EXIT_OK, main

    ws = _write_workspace(tmp_path)
    # Inject a stub validator so we don't shell out to the real
    # validate_design_external.py — keeps the test hermetic.
    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == EXIT_OK
