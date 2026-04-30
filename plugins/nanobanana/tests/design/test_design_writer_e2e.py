"""E2E coverage for the Phase 7 design-writer pipeline."""
from __future__ import annotations

import json
import sys
from copy import deepcopy
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft7Validator

_TEST_DIR = Path(__file__).resolve().parent
if str(_TEST_DIR) not in sys.path:
    sys.path.insert(0, str(_TEST_DIR))
_SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))

from conftest import (  # noqa: E402
    DEFAULT_COLOR_LOCK,
    INVERTED_COLOR_LOCK,
    SPLIT_COLOR_LOCK,
    MockTaskRunner,
    mock_design_yaml,
)
from lib.atomic import atomic_write_text  # noqa: E402
from lib.design_validation import AA_THRESHOLD, contrast_ratio  # noqa: E402


def _cell_id(cell: dict[str, Any]) -> str:
    return f"{cell['formato']}_{cell['hook']}_{cell['copy_id']}"


def _briefing_name(cell: dict[str, Any]) -> str:
    return f"cell_{_cell_id(cell)}.md"


def _clean_palettes() -> list[dict[str, str]]:
    return [DEFAULT_COLOR_LOCK, INVERTED_COLOR_LOCK, SPLIT_COLOR_LOCK]


def _stub_cells(
    runner: MockTaskRunner,
    cells: list[dict[str, Any]],
    palettes: list[dict[str, str]],
    *,
    overrides_by_cell: dict[str, dict[str, Any]] | None = None,
) -> None:
    overrides_by_cell = overrides_by_cell or {}
    for cell, palette in zip(cells, palettes):
        runner.stub_response(
            _briefing_name(cell),
            mock_design_yaml(
                cell,
                color_lock=palette,
                **overrides_by_cell.get(_cell_id(cell), {}),
            ),
        )


def _bootstrap_and_dispatch(
    workspace: Path,
    cells: list[dict[str, Any]],
    runner: MockTaskRunner,
    palettes: list[dict[str, str]],
    *,
    overrides_by_cell: dict[str, dict[str, Any]] | None = None,
) -> list[Path]:
    from scripts.build_design import EXIT_OK, main

    rc = main(["--mode", "bootstrap", "--workspace", str(workspace)])
    assert rc == EXIT_OK
    _stub_cells(
        runner,
        cells,
        palettes,
        overrides_by_cell=overrides_by_cell,
    )
    written = runner.dispatch_briefings(workspace)
    assert len(runner.calls) == len(cells)
    assert len(written) == len(cells)
    return written


def _run_external_validator(workspace: Path) -> int:
    from scripts import validate_design_external

    return validate_design_external.main(
        ["--workspace", str(workspace), "--trace-id", "e2e-external"]
    )


def _finalize_with_external(workspace: Path) -> int:
    from scripts.build_design import main

    return main(
        ["--mode", "finalize", "--workspace", str(workspace)],
        validator_runner=_run_external_validator,
    )


def _render_review(workspace: Path) -> int:
    from scripts import render_design_review

    return render_design_review.main(
        ["--workspace", str(workspace), "--slug", workspace.name]
    )


def _run_global_validator(workspace: Path) -> int:
    from scripts import validate_design_bank_global

    return validate_design_bank_global.main(
        ["--workspace", str(workspace), "--slug", workspace.name]
    )


def _load_bank(workspace: Path) -> dict[str, Any]:
    return yaml.safe_load((workspace / "design_bank.yaml").read_text("utf-8"))


def _write_bank(workspace: Path, bank: dict[str, Any]) -> None:
    atomic_write_text(
        workspace / "design_bank.yaml",
        yaml.safe_dump(bank, allow_unicode=True, sort_keys=False),
    )


def _load_schema(name: str) -> dict[str, Any]:
    path = _SKILL_DIR / "references" / "schemas" / name
    return json.loads(path.read_text("utf-8"))


def _assert_schema_valid(schema_name: str, payload: dict[str, Any]) -> None:
    validator = Draft7Validator(_load_schema(schema_name))
    errors = sorted(validator.iter_errors(payload), key=lambda e: list(e.path))
    assert not errors, [error.message for error in errors]


def _assert_cell_candidates_schema_valid(workspace: Path) -> None:
    for cell_path in sorted((workspace / "design_bank").glob("cell_*.yaml")):
        payload = yaml.safe_load(cell_path.read_text("utf-8"))
        _assert_schema_valid("design_candidate.schema.json", payload)


def _assert_wcag_aa(bank: dict[str, Any]) -> None:
    for entry in bank["entries"]:
        colors = entry["color_lock"]
        headline = contrast_ratio(colors["texto_principal"], colors["fundo"])
        cta = contrast_ratio(colors["cta_text"], colors["cta_bg"])
        assert headline >= AA_THRESHOLD
        assert cta >= AA_THRESHOLD


def _read_cells_failed(workspace: Path) -> list[str]:
    path = workspace / "design_bank" / ".partial" / "cells_failed.json"
    return json.loads(path.read_text("utf-8"))


def _retry_path(workspace: Path, cell_id: str) -> Path:
    return workspace / "design_bank" / ".partial" / f"retry_count_{cell_id}.txt"


def _read_design_build_events(workspace: Path) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    log_dir = workspace / ".log"
    if not log_dir.exists():
        return events
    for frag in sorted(log_dir.glob("design-build.jsonl*")):
        if frag.name.endswith(".merge.tmp") or not frag.is_file():
            continue
        for line in frag.read_text("utf-8").splitlines():
            if line.strip():
                events.append(json.loads(line))
    return events


def _prepare_clean_cells(
    workspace: Path,
    cells: list[dict[str, Any]],
    runner: MockTaskRunner,
) -> None:
    _bootstrap_and_dispatch(workspace, cells, runner, _clean_palettes())


def _run_clean_e2e(
    workspace: Path,
    cells: list[dict[str, Any]],
    runner: MockTaskRunner,
) -> dict[str, Any]:
    from lib.pipeline_state import PipelineState
    from scripts.build_design import EXIT_OK as BUILD_OK
    from scripts.render_design_review import EXIT_OK as RENDER_OK
    from scripts.validate_design_bank_global import EXIT_OK as GLOBAL_OK
    from scripts.validate_design_external import EXIT_OK as EXTERNAL_OK

    _prepare_clean_cells(workspace, cells, runner)
    assert _finalize_with_external(workspace) == BUILD_OK
    assert _run_external_validator(workspace) == EXTERNAL_OK
    assert _render_review(workspace) == RENDER_OK
    assert _run_global_validator(workspace) == GLOBAL_OK

    bank = _load_bank(workspace)
    state = PipelineState.read(workspace).data["phases"]["phase_3b_design"]
    assert state["status"] == "completed"
    assert state["n_done"] == len(bank["entries"])
    return bank


def test_mock_task_runner_writes_all_bootstrapped_cells(
    design_workspace: Path,
    design_cells: list[dict[str, Any]],
    mock_task_runner: MockTaskRunner,
) -> None:
    written = _bootstrap_and_dispatch(
        design_workspace,
        design_cells,
        mock_task_runner,
        _clean_palettes(),
    )

    assert {path.name for path in written} == {
        f"cell_{_cell_id(cell)}.yaml" for cell in design_cells
    }
    assert {path.name for path in mock_task_runner.calls} == {
        _briefing_name(cell) for cell in design_cells
    }


def test_e2e_happy_path_consolidates_validates_renders_and_updates_state(
    design_workspace: Path,
    design_cells: list[dict[str, Any]],
    mock_task_runner: MockTaskRunner,
) -> None:
    bank = _run_clean_e2e(design_workspace, design_cells, mock_task_runner)

    expected_entries = sum(len(cell["placements_alvo"]) for cell in design_cells)
    assert len(bank["entries"]) == expected_entries == 5
    assert bank["fallbacks_pendentes"] == []
    assert _read_cells_failed(design_workspace) == []
    _assert_schema_valid("design_bank.schema.json", bank)
    _assert_cell_candidates_schema_valid(design_workspace)
    _assert_wcag_aa(bank)
    assert all(entry.get("composition") for entry in bank["entries"])


def test_e2e_review_contains_swatch_ascii_boxes_and_carousel_slides(
    design_workspace: Path,
    design_cells: list[dict[str, Any]],
    mock_task_runner: MockTaskRunner,
) -> None:
    _run_clean_e2e(design_workspace, design_cells, mock_task_runner)
    review = (design_workspace / "design_bank.review.md").read_text("utf-8")

    assert "paleta compartilhada" in review
    assert "fundo" in review and "#FFFFFF" in review
    assert "**layout:**" in review
    assert "safe_top" in review and "safe_bottom" in review
    assert "## C51" in review and "how-to" in review and "COPY_003" in review
    assert "slide 1/2" in review
    assert "slide 2/2" in review


def test_e2e_retry_path_bumps_only_failed_cell(
    design_workspace: Path,
    design_cells: list[dict[str, Any]],
    mock_task_runner: MockTaskRunner,
) -> None:
    from scripts.build_design import EXIT_RETRY

    failed_cell = _cell_id(design_cells[0])
    palettes = [dict(DEFAULT_COLOR_LOCK), INVERTED_COLOR_LOCK, SPLIT_COLOR_LOCK]
    palettes[0]["fundo"] = "#FF00FF"
    _bootstrap_and_dispatch(design_workspace, design_cells, mock_task_runner, palettes)

    assert _finalize_with_external(design_workspace) == EXIT_RETRY
    assert _read_cells_failed(design_workspace) == [failed_cell]
    assert _retry_path(design_workspace, failed_cell).read_text("utf-8") == "1"
    for healthy in design_cells[1:]:
        assert not _retry_path(design_workspace, _cell_id(healthy)).exists()


def test_e2e_fallback_path_marks_cell_after_third_retry(
    design_workspace: Path,
    design_cells: list[dict[str, Any]],
    mock_task_runner: MockTaskRunner,
) -> None:
    from scripts.build_design import EXIT_FAIL

    failed_cell = _cell_id(design_cells[0])
    palettes = [dict(DEFAULT_COLOR_LOCK), INVERTED_COLOR_LOCK, SPLIT_COLOR_LOCK]
    palettes[0]["fundo"] = "#FF00FF"
    _bootstrap_and_dispatch(design_workspace, design_cells, mock_task_runner, palettes)
    retry_path = _retry_path(design_workspace, failed_cell)
    retry_path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(retry_path, "2")

    assert _finalize_with_external(design_workspace) == EXIT_FAIL
    bank = _load_bank(design_workspace)
    fallback_ids = {item["cell_id"] for item in bank["fallbacks_pendentes"]}
    entry_cell_ids = {"_".join(entry["cell"][k] for k in ("formato", "hook", "copy_id")) for entry in bank["entries"]}
    assert fallback_ids == {failed_cell}
    assert failed_cell not in entry_cell_ids
    assert retry_path.read_text("utf-8") == "3"
    assert any(
        event.get("event") == "cell_fallback_pendente"
        and event.get("cell_id") == failed_cell
        for event in _read_design_build_events(design_workspace)
    )


def test_e2e_cross_batch_conflict_detected_for_duplicate_palette(
    design_workspace: Path,
    design_cells: list[dict[str, Any]],
    mock_task_runner: MockTaskRunner,
) -> None:
    from scripts.build_design import EXIT_OK as BUILD_OK
    from scripts.validate_design_bank_global import EXIT_CONFLICTS

    duplicate_palettes = [DEFAULT_COLOR_LOCK, DEFAULT_COLOR_LOCK, SPLIT_COLOR_LOCK]
    _bootstrap_and_dispatch(
        design_workspace,
        design_cells,
        mock_task_runner,
        duplicate_palettes,
    )
    assert _finalize_with_external(design_workspace) == BUILD_OK
    assert _run_global_validator(design_workspace) == EXIT_CONFLICTS

    events = _read_design_build_events(design_workspace)
    assert any(event.get("event") == "cosine_conflict_palette" for event in events)
    assert any(
        event.get("event") == "cross_batch_summary"
        and event.get("n_conflicts", 0) >= 1
        for event in events
    )


def test_e2e_intra_cell_coherence_blocks_cross_batch(
    design_workspace: Path,
    design_cells: list[dict[str, Any]],
    mock_task_runner: MockTaskRunner,
) -> None:
    from scripts.validate_design_bank_global import EXIT_RUNTIME

    _prepare_clean_cells(design_workspace, design_cells, mock_task_runner)
    assert _finalize_with_external(design_workspace) == 0
    bank = _load_bank(design_workspace)
    f121_entries = [
        entry for entry in bank["entries"]
        if entry["cell"]["formato"] == "F121"
        and entry["cell"]["copy_id"] == "COPY_001"
    ]
    assert len(f121_entries) == 2
    f121_entries[1]["color_lock"] = deepcopy(INVERTED_COLOR_LOCK)
    _write_bank(design_workspace, bank)

    assert _run_global_validator(design_workspace) == EXIT_RUNTIME
    events = _read_design_build_events(design_workspace)
    assert any(
        event.get("event") == "intra_cell_coherence_violation"
        for event in events
    )
    assert any(
        event.get("event") == "cross_batch_skipped_due_to_coherence_violations"
        for event in events
    )


def test_e2e_log_events_use_design_build_phase(
    design_workspace: Path,
    design_cells: list[dict[str, Any]],
    mock_task_runner: MockTaskRunner,
) -> None:
    _run_clean_e2e(design_workspace, design_cells, mock_task_runner)
    events = _read_design_build_events(design_workspace)

    assert events
    assert all(event.get("phase") != "design-build" for event in events)
    assert all(event.get("phase") == "design_build" for event in events if "phase" in event)


def test_format_schemas_dir_fixture_contains_expected_formats(format_schemas_dir: Path) -> None:
    assert {path.name for path in format_schemas_dir.glob("*.schema.json")} == {
        "F121.schema.json",
        "F127.schema.json",
        "C51.schema.json",
    }
