#!/usr/bin/env python3
"""iniciar.py — CLI entry point of the ``iniciar`` subcommand.

Plan 08.1-03 (Wave 2). Closes WIRING_GAP-3 (iniciar executable) and the
second half of WIRING_GAP-1 (phase status transition for briefing + matriz).

Lifecycle:
  1. Read operator-confirmed inputs from CLI flags OR a ``--from-template``
     YAML payload (the two modes are mutually exclusive).
  2. Refuse to proceed if ``phases.phase_1_research.status`` is not
     ``completed`` — operator must run /generate-ad pesquisar first.
  3. Build ``lib.iniciar.IniciarInput`` from the payload.
  4. ``render_context_md`` → atomic-write ``<workspace>/context.md``.
  5. ``expand_matriz`` → atomic-write ``<workspace>/matriz_teste.yaml``.
     Dimension values are normalised from snake_case (operator-friendly,
     mirrors platform-API form ``ig_feed_static``) to kebab-case (matriz
     cell-id contract — underscore is reserved as the segment separator).
  6. Invoke ``scripts/validate_spec.py --json`` as a subprocess. Exit codes
     mirror the validator: 0 OK, 1 RUNTIME, 2 MISSING, 3 FAIL.
  7. ON validator pass (rc=0): mark BOTH ``phase_2_briefing`` AND
     ``phase_3_matriz`` to ``completed`` inside ONE
     ``PipelineState.transaction`` — atomic, both or neither.
  8. ON validator fail (rc=3): mark ``phase_2_briefing.status="failed"`` in
     a separate transaction; leave ``phase_3_matriz`` untouched.

D-023 invariant: this script does NOT call any LLM API. It is a pure I/O +
schema-validation orchestrator.

Exit codes:
  0 — ok (context.md + matriz_teste.yaml written; both phases completed)
  1 — runtime error
  2 — missing workspace, missing required flag, or research not yet completed
  3 — validator failed (context.md/matriz written but phases NOT advanced;
      phase_2_briefing left as 'failed', phase_3_matriz unchanged)
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

# ---------------------------------------------------------------------------
# sys.path bootstrap — let ``lib.*`` imports work regardless of how the script
# is invoked (mirror of run_research_agent.py:53-56 / build_copy.py:71-75).
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

import yaml  # noqa: E402

from lib.atomic import atomic_write_text  # noqa: E402
from lib.conventions import now_iso  # noqa: E402
from lib.iniciar import IniciarInput, expand_matriz, render_context_md  # noqa: E402
from lib.logger import log_event  # noqa: E402
from lib.pipeline_state import PipelineState  # noqa: E402
# Phase 8.3 closure: trace_id propagation via lib.trace_id.resolve_default — WIRING_GAP-7.
from lib.trace_id import _LEGACY_FALLBACK, resolve_default  # noqa: E402

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

EXIT_OK: int = 0
EXIT_RUNTIME: int = 1
EXIT_MISSING: int = 2
EXIT_FAIL: int = 3

VALIDATOR_SCRIPT: Path = SCRIPT_DIR / "validate_spec.py"

#: Mandatory CLI flags in flag-mode (string-valued; lists are split on commas).
_REQUIRED_FLAG_NAMES: tuple[str, ...] = (
    "slug", "funnel", "persona", "oferta",
    "placements", "hooks", "frameworks", "formatos",
    "big_idea",
)

#: Mandatory keys in template-mode YAML payload.
_REQUIRED_TEMPLATE_KEYS: frozenset[str] = frozenset(_REQUIRED_FLAG_NAMES)


# ---------------------------------------------------------------------------
# CLI parser
# ---------------------------------------------------------------------------


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="iniciar",
        description=(
            "Render context.md + matriz_teste.yaml from operator-confirmed "
            "inputs, validate via validate_spec.py, and atomically advance "
            "phase_2_briefing + phase_3_matriz to 'completed' in pipeline_state."
        ),
    )
    p.add_argument("--workspace", type=Path, required=True,
                   help="path to the campaign workspace (workspace_root/<day>/<slug>/)")
    p.add_argument("--from-template", type=Path, default=None,
                   help="YAML payload with the same keys as the flag set "
                        "(mutually exclusive with the per-field flags)")

    # Per-field flags. None means the operator must use --from-template OR
    # provide the flag explicitly. We don't mark them required at the argparse
    # level so that --from-template alone is also valid.
    p.add_argument("--slug", default=None)
    p.add_argument("--funnel", default=None, choices=("tofu", "mofu", "bofu"))
    p.add_argument("--persona", default=None)
    p.add_argument("--oferta", default=None)
    p.add_argument("--placements", default=None,
                   help="comma-separated placement list (e.g. 'ig-feed-square,ig-stories')")
    p.add_argument("--hooks", default=None, help="comma-separated hook list")
    p.add_argument("--frameworks", default=None, help="comma-separated framework list")
    p.add_argument("--formatos", default=None,
                   help="comma-separated formato_familia list (e.g. 'F121,F122')")
    p.add_argument("--big-idea", default=None,
                   help="single-sentence big idea (may include URL for evidence)")
    p.add_argument("--mecanismo-unico", default=None,
                   help="JSON dict with mecanismo_unico fields; defaults to "
                        "{'descricao': <big_idea>}")
    p.add_argument("--severidade", default=None, choices=("hard", "warn", "off"),
                   help="severity for tunable rules (defaults.severidade_validacao); "
                        "default: warn")
    p.add_argument("--pipeline-version", default=None,
                   help="pipeline_version frontmatter value; default: 1.0")
    p.add_argument("--copy-bank-ref", default=None,
                   help="relative path to copy_bank.yaml; default: copy_bank.yaml")
    p.add_argument("--design-bank-ref", default=None,
                   help="relative path to design_bank.yaml; default: design_bank.yaml")
    p.add_argument("--verify-evidence", action="store_true",
                   help="forward to validate_spec.py: enable C20 evidence-link verification (D-014)")
    p.add_argument("--trace-id", default=None,
                   help="trace_id propagated into jsonl events; defaults to "
                        "<pipeline_state.trace_id_root>-iniciar")
    return p


# ---------------------------------------------------------------------------
# Input assembly — flag mode + template mode
# ---------------------------------------------------------------------------


def _split_csv(raw: str | None) -> list[str]:
    if raw is None:
        return []
    return [x.strip() for x in raw.split(",") if x.strip()]


def _normalise_kebab(items: Sequence[str]) -> list[str]:
    """Normalise to kebab-lowercase for matriz dimension values.

    The matriz cell-id regex (``MATRIZ_CELL_ID_RE`` in lib.iniciar) reserves
    underscore as the segment separator and accepts only ``[a-z0-9-]+`` per
    segment. Operators commonly type ``ig_feed_static`` (the platform-API
    form) or ``AIDA`` (framework acronym) — normalise both to kebab-lower
    before passing down. The acronym character casing is purely cosmetic at
    cell-id level; downstream renderers can re-display the operator's
    original casing where useful.
    """
    return [x.replace("_", "-").lower() for x in items]


def _from_args(args: argparse.Namespace) -> dict[str, Any]:
    """Collect raw payload from per-field CLI flags."""
    return {
        "slug": args.slug,
        "funnel": args.funnel,
        "persona": args.persona,
        "oferta": args.oferta,
        "placements": _split_csv(args.placements),
        "hooks": _split_csv(args.hooks),
        "frameworks": _split_csv(args.frameworks),
        "formatos": _split_csv(args.formatos),
        "big_idea": args.big_idea,
        "mecanismo_unico": (
            json.loads(args.mecanismo_unico) if args.mecanismo_unico else None
        ),
        "severidade": args.severidade,
        "pipeline_version": args.pipeline_version,
        "copy_bank_ref": args.copy_bank_ref,
        "design_bank_ref": args.design_bank_ref,
    }


def _from_template(path: Path) -> dict[str, Any]:
    """Load + sanity-check a --from-template YAML payload.

    Accepts either ``formatos`` (preferred — matches the CLI flag) or
    ``formatos_familia`` (matches the IniciarInput field name) for the
    formato dimension. Lists may already be lists or comma-separated strings.
    """
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, Mapping):
        raise ValueError(f"--from-template must contain a YAML mapping; got {type(raw).__name__}")

    def _list(key_a: str, key_b: str | None = None) -> list[str]:
        value = raw.get(key_a)
        if value is None and key_b:
            value = raw.get(key_b)
        if value is None:
            return []
        if isinstance(value, str):
            return _split_csv(value)
        if isinstance(value, list):
            return [str(x) for x in value]
        raise ValueError(f"{key_a!r} must be list or comma-separated string")

    payload: dict[str, Any] = {
        "slug": raw.get("slug"),
        "funnel": raw.get("funnel"),
        "persona": raw.get("persona"),
        "oferta": raw.get("oferta"),
        "placements": _list("placements"),
        "hooks": _list("hooks"),
        "frameworks": _list("frameworks"),
        "formatos": _list("formatos", "formatos_familia"),
        "big_idea": raw.get("big_idea"),
        "mecanismo_unico": raw.get("mecanismo_unico"),
        "severidade": (raw.get("defaults") or {}).get("severidade_validacao")
                      if isinstance(raw.get("defaults"), Mapping)
                      else raw.get("severidade"),
        "pipeline_version": raw.get("pipeline_version"),
        "copy_bank_ref": raw.get("copy_bank_ref"),
        "design_bank_ref": raw.get("design_bank_ref"),
    }
    return payload


def _validate_required(payload: Mapping[str, Any]) -> list[str]:
    """Return names of required keys missing/empty in the payload."""
    missing: list[str] = []
    for key in _REQUIRED_FLAG_NAMES:
        value = payload.get(key)
        if value in (None, "", [], ()):
            missing.append(key)
    return missing


def _to_iniciar_input(payload: Mapping[str, Any]) -> IniciarInput:
    """Convert the assembled payload dict into a frozen IniciarInput."""
    big_idea = payload["big_idea"]
    mecanismo = payload.get("mecanismo_unico")
    if mecanismo is None:
        mecanismo = {"descricao": big_idea}
    if not isinstance(mecanismo, Mapping):
        raise ValueError("mecanismo_unico must be a mapping")

    severidade = payload.get("severidade") or "warn"

    return IniciarInput(
        slug=payload["slug"],
        funnel=payload["funnel"],
        persona=payload["persona"],
        oferta=payload["oferta"],
        placements=_normalise_kebab(payload["placements"]),
        hooks=_normalise_kebab(payload["hooks"]),
        frameworks=_normalise_kebab(payload["frameworks"]),
        formatos_familia=_normalise_kebab(payload["formatos"]),
        big_idea=big_idea,
        mecanismo_unico=dict(mecanismo),
        pipeline_version=payload.get("pipeline_version") or "1.0",
        defaults={"severidade_validacao": severidade},
        copy_bank_ref=payload.get("copy_bank_ref") or "copy_bank.yaml",
        design_bank_ref=payload.get("design_bank_ref") or "design_bank.yaml",
    )


# ---------------------------------------------------------------------------
# Validator gate
# ---------------------------------------------------------------------------


def _run_validator(
    context_path: Path,
    matriz_path: Path,
    *,
    verify_evidence: bool,
) -> tuple[int, str, str]:
    """Invoke validate_spec.py --json. Returns (rc, stdout, stderr)."""
    cmd = [
        sys.executable, str(VALIDATOR_SCRIPT), str(context_path),
        "--matriz", str(matriz_path),
        "--json",
    ]
    if verify_evidence:
        cmd.append("--verify-evidence")
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr


# ---------------------------------------------------------------------------
# Pipeline-state mutations
# ---------------------------------------------------------------------------


def _mutate_phases_completed(ws: Path, *, trace_id: str) -> None:
    """Atomically mark BOTH phase_2_briefing AND phase_3_matriz as completed.

    ONE PipelineState.transaction — both or neither. ``started`` timestamps
    are sticky (set once on first run, preserved across idempotent re-runs);
    ``ended`` timestamps roll forward each run.
    """
    try:
        with PipelineState.transaction(ws, holder_label="iniciar-orchestrator") as txn:
            phases = txn.data.setdefault("phases", {})
            p2 = phases.setdefault("phase_2_briefing", {"status": "pending"})
            p3 = phases.setdefault("phase_3_matriz", {"status": "pending"})
            ts = now_iso()
            p2["status"] = "completed"
            p3["status"] = "completed"
            p2.setdefault("started", ts)
            p3.setdefault("started", ts)
            p2["ended"] = ts
            p3["ended"] = ts
    except Exception as e:  # noqa: BLE001 — never mask validator outcome
        log_event(
            ws, phase="foundation",
            event="pipeline_state_mutation_failed",
            trace_id=trace_id, error=str(e),
            error_type=type(e).__name__,
            target="phase_2_briefing+phase_3_matriz",
        )


def _mutate_phase_2_failed(ws: Path, *, trace_id: str) -> None:
    """Mark ONLY phase_2_briefing as failed; leave phase_3_matriz untouched."""
    try:
        with PipelineState.transaction(ws, holder_label="iniciar-orchestrator") as txn:
            phases = txn.data.setdefault("phases", {})
            p2 = phases.setdefault("phase_2_briefing", {"status": "pending"})
            ts = now_iso()
            p2["status"] = "failed"
            p2.setdefault("started", ts)
            p2["ended"] = ts
    except Exception as e:  # noqa: BLE001
        log_event(
            ws, phase="foundation",
            event="pipeline_state_mutation_failed",
            trace_id=trace_id, error=str(e),
            error_type=type(e).__name__,
            target="phase_2_briefing(failed)",
        )


def _phase_1_research_completed(ws: Path) -> bool:
    try:
        state = PipelineState.read(ws)
    except Exception:  # noqa: BLE001 — preflight should be robust
        return False
    phases = state.data.get("phases") or {}
    p1 = phases.get("phase_1_research") if isinstance(phases, Mapping) else None
    return isinstance(p1, Mapping) and str(p1.get("status")) == "completed"


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)

    ws: Path = args.workspace

    # Plan 08.3-02 (WIRING_GAP-7): resolve --trace-id default via the shared
    # lib.trace_id.resolve_default helper. The audit event is ONLY emitted
    # when the workspace dir already exists — log_event would otherwise
    # mkdir(parents=True) it, masking a missing-workspace EXIT_MISSING below.
    if args.trace_id is None:
        args.trace_id = resolve_default(ws, "iniciar")
        if (
            args.trace_id == _LEGACY_FALLBACK["iniciar"]
            and ws.exists()
        ):
            try:
                log_event(
                    ws, phase="foundation",
                    event="trace_id_default_fallback",
                    trace_id=args.trace_id,
                    reason="pipeline_state_unreadable",
                )
            except Exception:  # noqa: BLE001
                pass

    if not ws.exists() or not (ws / "pipeline_state.json").exists():
        print(
            f"missing workspace or pipeline_state.json: {ws}",
            file=sys.stderr,
        )
        return EXIT_MISSING

    if not _phase_1_research_completed(ws):
        print(
            "phase_1_research is not 'completed' in pipeline_state.json — "
            "run /generate-ad pesquisar first",
            file=sys.stderr,
        )
        return EXIT_MISSING

    # --- assemble payload ---------------------------------------------------
    template_path: Path | None = args.from_template
    flag_mode_used = any(
        getattr(args, k) is not None for k in _REQUIRED_FLAG_NAMES
    )
    if template_path is not None and flag_mode_used:
        print(
            "--from-template is mutually exclusive with per-field flags "
            "(--slug, --funnel, --persona, --oferta, --placements, --hooks, "
            "--frameworks, --formatos, --big-idea)",
            file=sys.stderr,
        )
        return EXIT_MISSING

    try:
        if template_path is not None:
            if not template_path.exists():
                print(f"missing template: {template_path}", file=sys.stderr)
                return EXIT_MISSING
            payload = _from_template(template_path)
        else:
            payload = _from_args(args)
    except (yaml.YAMLError, ValueError) as e:
        print(f"runtime: failed to assemble payload: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    missing = _validate_required(payload)
    if missing:
        print(
            f"missing required input(s): {missing}. "
            f"Provide via per-field flags or --from-template.",
            file=sys.stderr,
        )
        return EXIT_MISSING

    # --- render artifacts ---------------------------------------------------
    try:
        spec = _to_iniciar_input(payload)
        rendered_md = render_context_md(spec)
        cells = expand_matriz(
            personas=[spec.persona],
            hooks=spec.hooks,
            frameworks=spec.frameworks,
            formatos_familia=spec.formatos_familia,
            placements=spec.placements,
        )
        matriz_doc = {"cells": cells}
        matriz_yaml = yaml.safe_dump(
            matriz_doc, allow_unicode=True, sort_keys=False
        )
    except (ValueError, TypeError) as e:
        print(f"runtime: render failed: {e}", file=sys.stderr)
        log_event(
            ws, phase="foundation", event="render_failed",
            trace_id=args.trace_id, error=str(e), error_type=type(e).__name__,
        )
        return EXIT_RUNTIME

    context_path = ws / "context.md"
    matriz_path = ws / "matriz_teste.yaml"
    try:
        atomic_write_text(context_path, rendered_md)
        atomic_write_text(matriz_path, matriz_yaml)
    except OSError as e:
        print(f"runtime: atomic write failed: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    log_event(
        ws, phase="foundation", event="artifacts_written",
        trace_id=args.trace_id,
        context_md=str(context_path), matriz_yaml=str(matriz_path),
        n_cells=len(cells),
    )

    # --- validator gate -----------------------------------------------------
    rc, vstdout, vstderr = _run_validator(
        context_path, matriz_path, verify_evidence=args.verify_evidence,
    )
    # Surface validator output to operator (JSON line on stdout; stderr on stderr).
    if vstdout:
        sys.stdout.write(vstdout)
        if not vstdout.endswith("\n"):
            sys.stdout.write("\n")
    if vstderr:
        sys.stderr.write(vstderr)

    if rc == EXIT_OK:
        _mutate_phases_completed(ws, trace_id=args.trace_id)
        log_event(
            ws, phase="foundation", event="phases_completed",
            trace_id=args.trace_id,
            phase_2_briefing="completed", phase_3_matriz="completed",
        )
        return EXIT_OK

    if rc == EXIT_FAIL:
        _mutate_phase_2_failed(ws, trace_id=args.trace_id)
        log_event(
            ws, phase="foundation", event="validator_failed",
            trace_id=args.trace_id, validator_rc=rc,
        )
        return EXIT_FAIL

    # rc in {EXIT_RUNTIME, EXIT_MISSING} — propagate without mutating phases.
    log_event(
        ws, phase="foundation", event="validator_runtime_or_missing",
        trace_id=args.trace_id, validator_rc=rc,
    )
    return rc


if __name__ == "__main__":
    sys.exit(main())
