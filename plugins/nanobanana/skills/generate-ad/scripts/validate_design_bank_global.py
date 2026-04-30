"""Cross-batch anti-redundancy validator for ``design_bank.yaml``.

D7-19 lazy cross-batch: after design finalize, compare distinct design cells by
palette similarity and surface visually redundant pairs for human review.

W-7 ordering is load-bearing: intra-cell coherence runs first. If P0.6 is
broken inside a cell, cross-batch results would be misleading, so the validator
logs the coherence failures and exits runtime before computing pair conflicts.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import yaml

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.design_validation import REDUNDANCY_THRESHOLD, palette_similarity  # noqa: E402
from lib.logger import log_event  # noqa: E402

EXIT_OK: int = 0
EXIT_RUNTIME: int = 1
EXIT_MISSING: int = 2
EXIT_CONFLICTS: int = 3


@dataclass(frozen=True)
class Issue:
    check: str
    severity: str
    message: str
    cell_id: str = ""


def _cell(entry: Mapping[str, object]) -> Mapping[str, Any]:
    value = entry.get("cell")
    return value if isinstance(value, Mapping) else {}


def _cell_key(entry: Mapping[str, object]) -> tuple[str, str, str]:
    cell = _cell(entry)
    return (
        str(cell.get("formato", "?")),
        str(cell.get("hook", "?")),
        str(cell.get("copy_id", "?")),
    )


def _key_to_id(key: tuple[str, str, str]) -> str:
    return "_".join(key)


def _entries_from_bank(bank: Mapping[str, object]) -> list[Mapping[str, object]]:
    raw = bank.get("entries") or []
    if not isinstance(raw, list):
        return []
    return [entry for entry in raw if isinstance(entry, Mapping)]


def _first_palette_by_cell(
    entries: list[Mapping[str, object]]
) -> dict[tuple[str, str, str], Mapping[str, str]]:
    grouped: dict[tuple[str, str, str], Mapping[str, str]] = {}
    for entry in entries:
        key = _cell_key(entry)
        palette = entry.get("color_lock")
        if key not in grouped:
            grouped[key] = palette if isinstance(palette, Mapping) else {}
    return grouped


def find_cross_batch_conflicts(
    entries: list[Mapping[str, object]]
) -> list[tuple[float, str, str]]:
    """Return conflicts sorted by similarity descending.

    Distinctness is by P0.6 cell key: ``(formato, hook, copy_id)``. Multiple
    placements for the same cell are intentionally ignored because their palette
    should be byte-identical and is validated by ``check_intra_cell_coherence``.
    """
    grouped = _first_palette_by_cell(entries)
    keys = sorted(grouped)
    conflicts: list[tuple[float, str, str]] = []
    for index, key_a in enumerate(keys):
        for key_b in keys[index + 1:]:
            score = palette_similarity(grouped[key_a], grouped[key_b])
            if score > REDUNDANCY_THRESHOLD:
                conflicts.append((score, _key_to_id(key_a), _key_to_id(key_b)))
    conflicts.sort(key=lambda row: row[0], reverse=True)
    return conflicts


def _group_entries(
    entries: list[Mapping[str, object]]
) -> dict[tuple[str, str, str], list[Mapping[str, object]]]:
    grouped: dict[tuple[str, str, str], list[Mapping[str, object]]] = defaultdict(list)
    for entry in entries:
        grouped[_cell_key(entry)].append(entry)
    return grouped


def check_intra_cell_coherence(
    entries: list[Mapping[str, object]]
) -> list[Issue]:
    """Validate P0.6: same cell key means identical color_lock + typography."""
    issues: list[Issue] = []
    grouped = _group_entries(entries)
    for key, cell_entries in sorted(grouped.items()):
        if len(cell_entries) <= 1:
            continue
        first = cell_entries[0]
        first_color = first.get("color_lock")
        first_typography = first.get("typography")
        for other in cell_entries[1:]:
            cell_id = _key_to_id(key)
            placement = _cell(other).get("placement", "?")
            if other.get("color_lock") != first_color:
                issues.append(
                    Issue(
                        check="intra_cell_coherence",
                        severity="fail",
                        cell_id=cell_id,
                        message=(
                            f"{cell_id} placement {placement}: color_lock diverges "
                            "across per-placement entries"
                        ),
                    )
                )
            if other.get("typography") != first_typography:
                issues.append(
                    Issue(
                        check="intra_cell_coherence",
                        severity="fail",
                        cell_id=cell_id,
                        message=(
                            f"{cell_id} placement {placement}: typography diverges "
                            "across per-placement entries"
                        ),
                    )
                )
    return issues


def _load_bank(workspace: Path) -> Mapping[str, object] | None:
    bank_path = workspace / "design_bank.yaml"
    if not workspace.exists() or not bank_path.exists():
        return None
    data = yaml.safe_load(bank_path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, Mapping):
        raise ValueError("design_bank.yaml must contain a mapping")
    return data


def _log_coherence_violations(workspace: Path, trace_id: str, issues: list[Issue]) -> None:
    for issue in issues:
        log_event(
            workspace,
            phase="design_build",
            event="intra_cell_coherence_violation",
            trace_id=trace_id,
            **asdict(issue),
        )
    log_event(
        workspace,
        phase="design_build",
        event="cross_batch_skipped_due_to_coherence_violations",
        trace_id=trace_id,
        n_coherence_violations=len(issues),
    )


def _log_conflicts(
    workspace: Path,
    trace_id: str,
    conflicts: list[tuple[float, str, str]],
) -> None:
    for score, cell_a, cell_b in conflicts:
        log_event(
            workspace,
            phase="design_build",
            event="cosine_conflict_palette",
            trace_id=trace_id,
            cell_a=cell_a,
            cell_b=cell_b,
            similarity=round(score, 6),
        )


def _print_summary(summary: Mapping[str, object]) -> None:
    print(json.dumps(dict(summary), ensure_ascii=False, sort_keys=True))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate global design-bank palette redundancy"
    )
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--slug", default="")
    parser.add_argument("--trace-id", default="design-bank-global")
    args = parser.parse_args(argv)

    try:
        bank = _load_bank(args.workspace)
        if bank is None:
            print("design_bank.yaml missing", file=sys.stderr)
            return EXIT_MISSING
        entries = _entries_from_bank(bank)
        coherence_issues = check_intra_cell_coherence(entries)
        if coherence_issues:
            _log_coherence_violations(args.workspace, args.trace_id, coherence_issues)
            summary = {
                "n_entries": len(entries),
                "n_conflicts": 0,
                "n_coherence_violations": len(coherence_issues),
                "threshold": REDUNDANCY_THRESHOLD,
                "cross_batch_skipped": True,
            }
            log_event(
                args.workspace,
                phase="design_build",
                event="cross_batch_summary",
                trace_id=args.trace_id,
                **summary,
            )
            _print_summary(summary)
            return EXIT_RUNTIME

        conflicts = find_cross_batch_conflicts(entries)
        _log_conflicts(args.workspace, args.trace_id, conflicts)
        summary = {
            "n_entries": len(entries),
            "n_conflicts": len(conflicts),
            "n_coherence_violations": 0,
            "threshold": REDUNDANCY_THRESHOLD,
            "cross_batch_skipped": False,
        }
        log_event(
            args.workspace,
            phase="design_build",
            event="cross_batch_summary",
            trace_id=args.trace_id,
            **summary,
        )
        _print_summary(summary)
        return EXIT_CONFLICTS if conflicts else EXIT_OK
    except Exception as exc:  # noqa: BLE001 - CLI boundary maps to runtime.
        print(f"runtime: {exc}", file=sys.stderr)
        return EXIT_RUNTIME


if __name__ == "__main__":
    raise SystemExit(main())
