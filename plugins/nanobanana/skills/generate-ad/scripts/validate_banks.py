"""Cross-bank validator for the ``validar`` subcommand — Phase 08.2-02.

Re-runs the 3 Python-pure external validators (validate_spec.py,
validate_copy_external.py, validate_design_external.py) against a workspace's
final artifacts AND cross-checks ``design_bank.yaml`` ``cell.copy_id``
references against ``copy_bank.yaml`` to ensure no design entry references
a missing or revoked copy. On the union of these checks:

  - all clean → exit 0, ``phase_4_validate.status = "completed"`` via
    ``PipelineState.transaction(holder_label='validar-orchestrator')``
  - any layer fails → exit 3, ``phase_4_validate.status = "failed"`` via the
    same transaction (atomic, sticky-started, rolling-ended).

Closes WIRING_GAP-6 (validar implements cross-bank validation) and the
validar half of WIRING_GAP-1 (phase_4_validate transition). Without this
script, ``/generate-ad gerar`` preflight blocks indefinitely.

Exit codes (mirror Phase 5/6/7/8.1 convention):
    0  EXIT_OK       — every layer clean
    1  EXIT_RUNTIME  — unhandled exception
    2  EXIT_MISSING  — workspace path missing or not a directory
    3  EXIT_FAIL     — ≥1 fail issue across the 4 layers

CLI shape:
    python scripts/validate_banks.py <workspace> [--json] [--trace-id <id>]

When --json is passed, stdout is a single JSON object:
    {"valid": bool, "failures": [{"category":"<cat>", "reason":"<text>", ...}]}

Categories: schema | copy_external | design_external | cross_ref
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

# Make ``lib.<module>`` importable when invoked as a script.
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

import yaml  # noqa: E402

from lib.conventions import now_iso  # noqa: E402
from lib.logger import log_event  # noqa: E402
from lib.pipeline_state import PipelineState  # noqa: E402
# Phase 8.3 closure: trace_id propagation via lib.trace_id.resolve_default — WIRING_GAP-7.
from lib.trace_id import _LEGACY_FALLBACK, resolve_default  # noqa: E402

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

EXIT_OK = 0
EXIT_RUNTIME = 1
EXIT_MISSING = 2
EXIT_FAIL = 3

VALIDATE_SPEC = SCRIPT_DIR / "validate_spec.py"
VALIDATE_COPY = SCRIPT_DIR / "validate_copy_external.py"
VALIDATE_DESIGN = SCRIPT_DIR / "validate_design_external.py"


# ---------------------------------------------------------------------------
# Subprocess helpers
# ---------------------------------------------------------------------------


def _run_validator(script_path: Path, *args: str) -> tuple[int, str, str]:
    """Invoke a sibling validator script via the same Python interpreter.

    Returns (returncode, stdout, stderr). Never raises — runtime errors are
    surfaced as non-zero exit codes through the wrapped script's own handlers.
    """
    cmd = [sys.executable, str(script_path), *args]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr


# ---------------------------------------------------------------------------
# Cross-bank check
# ---------------------------------------------------------------------------


def _check_cross_refs(workspace: Path) -> list[dict]:
    """Walk ``design_bank.yaml#/entries[*].cell.copy_id`` and verify each
    reference exists (and is not revoked) in ``copy_bank.yaml#/entries``.

    Returns a list of failure dicts (empty == pass). Each failure carries:
        {"category": "cross_ref", "design_id": <str>, "reason": <str>}

    Both bank files missing is treated as a pass at the cross-ref layer
    (the external validators surface their own missing-artifact failures
    via copy_external / design_external categories).
    """
    copy_path = workspace / "copy_bank.yaml"
    design_path = workspace / "design_bank.yaml"
    failures: list[dict] = []

    if not design_path.exists() or not copy_path.exists():
        return failures

    try:
        copy_bank = yaml.safe_load(copy_path.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError) as exc:
        return [{
            "category": "cross_ref",
            "reason": f"copy_bank.yaml unreadable: {exc}",
        }]
    try:
        design_bank = yaml.safe_load(design_path.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError) as exc:
        return [{
            "category": "cross_ref",
            "reason": f"design_bank.yaml unreadable: {exc}",
        }]

    copy_entries = copy_bank.get("entries") or []
    if not isinstance(copy_entries, list):
        return [{
            "category": "cross_ref",
            "reason": "copy_bank.entries is not a list",
        }]
    copy_ids: set[str] = {
        e["id"] for e in copy_entries
        if isinstance(e, dict) and isinstance(e.get("id"), str)
    }
    revoked: set[str] = {
        e["id"] for e in copy_entries
        if isinstance(e, dict)
        and isinstance(e.get("id"), str)
        and bool(e.get("revogado"))
    }

    design_entries = design_bank.get("entries") or []
    if not isinstance(design_entries, list):
        return [{
            "category": "cross_ref",
            "reason": "design_bank.entries is not a list",
        }]

    for d in design_entries:
        if not isinstance(d, dict):
            continue
        design_id = d.get("id") or "?"
        cell = d.get("cell") or {}
        if not isinstance(cell, dict):
            continue
        cid = cell.get("copy_id")
        if not isinstance(cid, str) or not cid:
            continue
        if cid not in copy_ids:
            failures.append({
                "category": "cross_ref",
                "design_id": design_id,
                "copy_id": cid,
                "reason": f"copy_id {cid!r} missing from copy_bank",
            })
        elif cid in revoked:
            failures.append({
                "category": "cross_ref",
                "design_id": design_id,
                "copy_id": cid,
                "reason": f"copy_id {cid!r} revogado in copy_bank",
            })
    return failures


# ---------------------------------------------------------------------------
# Phase-state mutation (mirror iniciar.py:296-322 pattern)
# ---------------------------------------------------------------------------


def _mutate_phase_4_validate(
    workspace: Path,
    *,
    rc_final: int,
    trace_id: str,
) -> None:
    """Mark phase_4_validate.status = 'completed' if rc_final==EXIT_OK, else
    'failed'. ONE PipelineState.transaction; ``started`` is sticky, ``ended``
    rolls forward each run.

    Wrapped in try/except so a state-corruption failure does not mask the
    validator outcome (mirrors iniciar.py:315-322).
    """
    try:
        with PipelineState.transaction(
            workspace, holder_label="validar-orchestrator"
        ) as txn:
            phases = txn.data.setdefault("phases", {})
            phase = phases.setdefault(
                "phase_4_validate", {"status": "pending"}
            )
            ts = now_iso()
            phase["status"] = (
                "completed" if rc_final == EXIT_OK else "failed"
            )
            phase.setdefault("started", ts)
            phase["ended"] = ts
    except Exception as e:  # noqa: BLE001 — never mask validator outcome
        log_event(
            workspace,
            phase="foundation",
            event="pipeline_state_mutation_failed",
            trace_id=trace_id,
            error=str(e),
            error_type=type(e).__name__,
            target="phase_4_validate",
        )


# ---------------------------------------------------------------------------
# Top-level entry
# ---------------------------------------------------------------------------


def _summarize_validator_stdout(category: str, rc: int, out: str) -> str:
    """Build a brief human-readable reason from a validator's stdout."""
    snippet = (out or "").strip().splitlines()
    head = snippet[0] if snippet else ""
    return f"{category} rc={rc}: {head[:200]}"


def run_validate_banks(
    workspace: Path,
    *,
    json_output: bool = False,
    trace_id: str | None = None,
) -> int:
    """Execute the 4-layer validation cascade against ``workspace``.

    Returns a process exit code. Always mutates ``phase_4_validate`` to
    ``"completed"`` (rc==EXIT_OK) or ``"failed"`` (otherwise) inside ONE
    PipelineState transaction — except when the workspace is missing
    (rc==EXIT_MISSING), where no transaction is attempted.
    """
    # Plan 08.3-02 (WIRING_GAP-7): replace the literal DEFAULT_TRACE_ID with
    # lib.trace_id.resolve_default; legacy fallback "validar-orchestrator"
    # is sourced from _LEGACY_FALLBACK["validar"] (drift-proof). Audit event
    # only when workspace already exists (log_event would otherwise mkdir
    # parents=True it, masking a missing-workspace EXIT_MISSING).
    if trace_id is not None:
        trace = trace_id
    else:
        trace = resolve_default(workspace, "validar")
        if (
            trace == _LEGACY_FALLBACK["validar"]
            and workspace.exists()
        ):
            try:
                log_event(
                    workspace, phase="foundation",
                    event="trace_id_default_fallback",
                    trace_id=trace,
                    reason="pipeline_state_unreadable",
                )
            except Exception:  # noqa: BLE001
                pass
    if not workspace.is_dir():
        return EXIT_MISSING

    failures: list[dict[str, Any]] = []
    try:
        # Layer 1 — context.md schema + C-rule layer.
        rc_spec, out_spec, _err_spec = _run_validator(
            VALIDATE_SPEC,
            str(workspace / "context.md"),
            "--matriz", str(workspace / "matriz_teste.yaml"),
            "--json",
        )
        if rc_spec != 0:
            failures.append({
                "category": "schema",
                "rc": rc_spec,
                "reason": _summarize_validator_stdout("schema", rc_spec, out_spec),
            })

        # Layer 2 — copy candidates (cell_*.yaml under copy_bank/).
        rc_copy, out_copy, _err_copy = _run_validator(
            VALIDATE_COPY,
            "--workspace", str(workspace),
            "--trace-id", f"{trace}-copy",
        )
        if rc_copy != 0:
            failures.append({
                "category": "copy_external",
                "rc": rc_copy,
                "reason": _summarize_validator_stdout(
                    "copy_external", rc_copy, out_copy
                ),
            })

        # Layer 3 — design candidates (cell_*.yaml under design_bank/).
        rc_design, out_design, _err_design = _run_validator(
            VALIDATE_DESIGN,
            "--workspace", str(workspace),
            "--trace-id", f"{trace}-design",
        )
        if rc_design != 0:
            failures.append({
                "category": "design_external",
                "rc": rc_design,
                "reason": _summarize_validator_stdout(
                    "design_external", rc_design, out_design
                ),
            })

        # Layer 4 — cross-bank reference check (ours).
        failures.extend(_check_cross_refs(workspace))
    except Exception as e:  # noqa: BLE001 — top-level surface
        # Still attempt to mutate phase_4_validate to 'failed' so callers
        # don't see indefinite 'pending'.
        _mutate_phase_4_validate(
            workspace, rc_final=EXIT_RUNTIME, trace_id=trace,
        )
        if json_output:
            print(json.dumps({
                "valid": False,
                "failures": [{
                    "category": "runtime",
                    "reason": f"unhandled: {type(e).__name__}: {e}",
                }],
            }, indent=2))
        else:
            print(f"runtime error: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    rc_final = EXIT_OK if not failures else EXIT_FAIL

    # Atomic phase_4_validate transition (mirrors iniciar.py:296-322).
    _mutate_phase_4_validate(
        workspace, rc_final=rc_final, trace_id=trace,
    )

    payload = {"valid": rc_final == EXIT_OK, "failures": failures}
    if json_output:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        if rc_final == EXIT_OK:
            print("validate_banks: OK — phase_4_validate marked completed")
        else:
            print(
                f"validate_banks: FAIL — {len(failures)} issue(s) across "
                f"{sorted({f['category'] for f in failures})}",
                file=sys.stderr,
            )
            for f in failures:
                print(
                    f"  [{f.get('category', '?')}] {f.get('reason', '')}",
                    file=sys.stderr,
                )
    return rc_final


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="validate_banks",
        description=(
            "Cross-bank validator for the validar subcommand "
            "(Plan 08.2-02). Re-runs the 3 external validators + cross-ref "
            "check, then atomically transitions phase_4_validate."
        ),
    )
    parser.add_argument(
        "workspace",
        type=Path,
        help="campaign workspace dir containing context.md + matriz_teste.yaml + copy_bank.yaml + design_bank.yaml",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="emit a structured JSON summary on stdout",
    )
    parser.add_argument(
        "--trace-id",
        default=None,
        help=(
            "trace_id propagated into pipeline_state mutations + sub-validator "
            "invocations; defaults to <pipeline_state.trace_id_root>-validar"
        ),
    )
    args = parser.parse_args(argv)
    return run_validate_banks(
        args.workspace,
        json_output=args.json,
        trace_id=args.trace_id,
    )


if __name__ == "__main__":
    sys.exit(main())
