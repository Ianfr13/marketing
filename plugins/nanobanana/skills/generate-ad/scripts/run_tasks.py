#!/usr/bin/env python3
# plugins/nanobanana/skills/generate-ad/scripts/run_tasks.py
"""run_tasks: executor for tasks.md.

Reads <workspace>/tasks.md, executes pending generate tasks via the configured
provider, charges cost via SyncExternalGuard, writes [x] back atomically per task.

Resumable by re-reading tasks.md on each invocation.

Usage (production):
    python run_tasks.py --workspace WS --config external_guard_config.json

For tests, import `run_tasks(workspace, provider, config, provider_name)` directly.
"""
from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from jsonschema import ValidationError

from lib.atomic import atomic_write_text
from lib.conventions import now_iso
from lib.image_provider import ImageProvider, NanoBananaProvider
from lib.locks import WorkspaceBusyError, workspace_lock
from lib.logger import log_event
from lib.pipeline_state import PipelineState
from lib.tasks_md import Task, TaskStatus, parse_tasks_md, write_tasks_md
from lib.external_guard import SyncExternalGuard
from lib.errors import CircuitBreakerOpen
# Phase 8.3 closure: trace_id propagation via lib.trace_id.resolve_default — WIRING_GAP-7.
from lib.trace_id import _LEGACY_FALLBACK, resolve_default
from lib.validation import (
    assert_contained,
    assert_valid_criativo_id,
    validate_context_dict,
)


def _load_validated_context(workspace: Path, *, load_banks: bool = True
                            ) -> tuple[dict, dict | None, dict | None]:
    """Load + schema-validate context.yaml. Optionally load+validate banks.

    The trust root is `workspace.resolve()`. context.yaml MUST resolve to a
    path under that root — a symlink pointing outside the workspace is rejected
    so it cannot move the bank-ref base directory under attacker control.

    When `load_banks=False`, only context.yaml is parsed and validated. This
    keeps generate-only resume working when copy/design banks have been
    deleted after prompts/ was built.

    Raises FileNotFoundError, yaml.YAMLError, ValidationError, or ValueError
    (path-traversal). Caller maps these to clean exit-2 messages.
    """
    import yaml
    workspace_resolved = workspace.resolve()
    ctx_path = workspace / "context.yaml"
    if ctx_path.exists():
        assert_contained(ctx_path.resolve(), workspace_resolved, "context.yaml")
    ctx = yaml.safe_load(ctx_path.read_text(encoding="utf-8"))
    if ctx is None or not isinstance(ctx, dict):
        raise ValueError(f"context.yaml top level must be a mapping in {ctx_path}")
    if ctx.get("criativos") is None:
        ctx["criativos"] = []
    validate_context_dict(ctx)

    if not load_banks:
        return ctx, None, None

    # Anchor bank refs to workspace, NOT to ctx_path.resolve().parent — the
    # latter follows symlinks in context.yaml and would let an attacker shift
    # the trust root outside the workspace.
    copy_bank_path = (workspace_resolved / ctx["copy_bank_ref"]).resolve()
    design_bank_path = (workspace_resolved / ctx["design_bank_ref"]).resolve()
    assert_contained(copy_bank_path, workspace_resolved, "copy_bank_ref")
    assert_contained(design_bank_path, workspace_resolved, "design_bank_ref")

    copy_bank = yaml.safe_load(copy_bank_path.read_text(encoding="utf-8"))
    design_bank = yaml.safe_load(design_bank_path.read_text(encoding="utf-8"))
    return ctx, copy_bank, design_bank


def _load_prompt(workspace: Path, criativo_id: str) -> str:
    assert_valid_criativo_id(criativo_id)
    prompts_dir = (workspace / "prompts").resolve()
    p = (prompts_dir / f"{criativo_id}.txt").resolve()
    assert_contained(p, prompts_dir, f"prompt for criativo {criativo_id!r}")
    if not p.exists():
        raise FileNotFoundError(f"missing prompt for {criativo_id}: {p}")
    return p.read_text(encoding="utf-8")


def _load_reference_images(workspace: Path, criativo_id: str) -> list[Path]:
    """Read prompts/<criativo_id>.refs.json sidecar, return absolute Paths.

    Phase 9.2 (Plan 09.2-01): the sidecar is always written by build_prompts;
    a missing sidecar means an older workspace produced before 9.2 — return
    empty list for back-compat. Malformed JSON or non-list payload is fatal
    so silent drift can't occur.
    """
    import json as _json

    assert_valid_criativo_id(criativo_id)
    prompts_dir = (workspace / "prompts").resolve()
    p = (prompts_dir / f"{criativo_id}.refs.json").resolve()
    assert_contained(p, prompts_dir, f"refs sidecar for {criativo_id!r}")
    if not p.exists():
        return []
    payload = _json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"refs sidecar {p}: payload not a mapping")
    refs = payload.get("reference_images", [])
    if not isinstance(refs, list):
        raise ValueError(f"refs sidecar {p}: reference_images not a list")
    return [Path(r) for r in refs]


def _output_path(workspace: Path, criativo_id: str) -> Path:
    """Resolve output PNG path with traversal guard.

    The output directory is resolved (follows symlinks intentionally — operator
    may symlink workspace/output → fast-storage), but the file component is NOT
    resolved here so that `_is_complete_png` can lstat-detect symlinks and
    refuse to credit a F121.png → F122.png symlink as a complete generation.
    """
    assert_valid_criativo_id(criativo_id)
    output_dir = (workspace / "output").resolve()
    out = output_dir / f"{criativo_id}.png"
    return out


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
PNG_IEND = b"IEND\xAE\x42\x60\x82"
PNG_MIN_BYTES = 67  # smallest valid PNG (1x1 IDAT-compressed) is 67 bytes


def _is_complete_png(path: Path) -> bool:
    """Return True if `path` is a regular file that looks like a complete PNG.

    Used by the idempotency guard so a SIGKILLed half-written PNG does not get
    treated as a successful prior generation.
    """
    try:
        st = path.lstat()
    except FileNotFoundError:
        return False
    import stat as _stat
    if not _stat.S_ISREG(st.st_mode):
        return False  # symlink, directory, fifo, etc. — refuse to trust
    if st.st_size < PNG_MIN_BYTES:
        return False
    try:
        with path.open("rb") as fh:
            head = fh.read(8)
            fh.seek(-8, 2)
            tail = fh.read(8)
    except OSError:
        return False
    return head == PNG_MAGIC and tail == PNG_IEND


def _criativo_validation_inputs(*, ctx: dict, copy_bank: dict, design_bank: dict,
                                  criativo_id: str) -> dict:
    """Resolve expected pixels + text substrings + palette for a criativo."""
    criativo = next(c for c in ctx["criativos"] if c["id"] == criativo_id)
    copy_e = next(e for e in copy_bank["entries"] if e["id"] == criativo["copy_id"])
    design_e = next(e for e in design_bank["entries"] if e["id"] == criativo["design_id"])

    from lib.format_loader import load_format
    fmt = load_format(criativo["formato"], formats_dir=SKILL_DIR / "references" / "formats")
    pixels = fmt.pixels_for(criativo["aspect_ratio"])
    # Phase 6 (D6-04) renamed cta -> cta_button in the consolidated bank.
    # Accept both during the transition.
    _tl = copy_e["text_lock"]
    _cta = _tl.get("cta_button") or _tl.get("cta")
    text_substrings = [_tl["headline"], _cta]
    # Phase 7 (D7-04/D7-08): color_lock migrated from list to closed dict
    # (fundo/texto_principal/cta_bg/cta_text + 6 optional roles). Accept both.
    _cl = design_e["color_lock"]
    if isinstance(_cl, dict):
        palette = [_cl[k] for k in ("fundo", "texto_principal", "cta_bg", "cta_text")]
    else:
        palette = list(_cl)
    return {"pixels": pixels, "text": text_substrings, "palette": palette}


def run_tasks(*, workspace: Path, provider: ImageProvider, config: dict[str, Any],
              provider_name: str, max_retries: int = 0,
              validate: bool = False,
              trace_id: str | None = None) -> dict[str, int]:
    """Execute pending generate (and optionally validate) tasks.

    Acquires an exclusive workspace flock for the entire execution. Two concurrent
    run_tasks calls on the same workspace would both pass `_is_complete_png` and
    double-charge the provider; the lock makes that impossible. Raises
    WorkspaceBusyError if another process holds the lock.

    ``trace_id`` is propagated to ``_maybe_finalize_generate`` (Plan 08.3-02 —
    WIRING_GAP-7). When None, the finalize hook falls back to its legacy
    ``"gerar-orchestrator"`` literal for direct in-process callers.
    """
    workspace = Path(workspace)
    tasks_path = workspace / "tasks.md"
    if not tasks_path.exists():
        raise FileNotFoundError(f"tasks.md not found in workspace: {tasks_path}")
    with workspace_lock(workspace):
        summary = _run_tasks_locked(
            workspace=workspace, provider=provider, config=config,
            provider_name=provider_name, max_retries=max_retries, validate=validate,
        )
    # Finalize hook (Phase 8.2-03 — WIRING_GAP-1 gerar half).
    # Runs AFTER the workspace flock is released (PipelineState.transaction
    # acquires its own flock on pipeline_state.json). The promotion is
    # conditional on all cells being ``image_validated``, so a partial-success
    # run is correctly NOT promoted while a subsequent run that finishes the
    # remaining cells eventually flips the phase.
    _maybe_finalize_generate(workspace, trace_id=trace_id)
    return summary


def _run_tasks_locked(*, workspace: Path, provider: ImageProvider,
                      config: dict[str, Any], provider_name: str,
                      max_retries: int, validate: bool) -> dict[str, int]:
    tasks_path = workspace / "tasks.md"
    tasks = parse_tasks_md(tasks_path.read_text(encoding="utf-8"))
    # Banks are only needed for the validate phase. Generate-only resume must
    # keep working when banks were deleted after prompts/ was built.
    ctx, copy_bank, design_bank = _load_validated_context(workspace, load_banks=validate)
    criativo_by_id = {c["id"]: c for c in ctx["criativos"]}
    guard = SyncExternalGuard(workspace=workspace, config=config)

    generated = 0
    failed = 0
    skipped = 0
    breaker_aborted = 0
    breaker_tripped = False
    validated = 0
    validated_failed = 0
    generated_skipped_already_exists = 0

    for i, t in enumerate(tasks):
        if t.status != TaskStatus.PENDING:
            if t.kind in ("generate", "validate"):
                skipped += 1
            continue

        if t.kind == "generate":
            try:
                out_path = _output_path(workspace, t.criativo_id)
            except ValueError as e:
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                status=TaskStatus.FAILED, error=str(e)[:200])
                failed += 1
                atomic_write_text(tasks_path, write_tasks_md(tasks))
                continue
            if _is_complete_png(out_path):
                # Idempotency: a complete PNG is already on disk from a prior run.
                # Mark DONE without calling the provider or charging again.
                # Operator must delete the PNG to force regeneration.
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                status=TaskStatus.DONE)
                generated_skipped_already_exists += 1
                atomic_write_text(tasks_path, write_tasks_md(tasks))
                continue
            if out_path.exists():
                # File exists but is not a complete PNG (truncated/corrupt/
                # symlink/directory). Refuse to mark DONE; require operator action.
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                status=TaskStatus.FAILED,
                                error=f"output exists but is not a complete PNG: {out_path}")
                failed += 1
                atomic_write_text(tasks_path, write_tasks_md(tasks))
                continue
            if breaker_tripped:
                breaker_aborted += 1
                continue
            # Pre-flight breaker probe
            try:
                with guard.rate_limit_sync(provider_name):
                    pass
            except CircuitBreakerOpen:
                breaker_tripped = True
                breaker_aborted += 1
                continue
            attempts = 0
            last_err: str | None = None
            last_provider_err: str | None = None
            breaker_caused_exit = False
            prompt = _load_prompt(workspace, t.criativo_id)
            # Phase 9.2: load reference images sidecar (empty list if absent).
            try:
                ref_images = _load_reference_images(workspace, t.criativo_id)
            except (ValueError, OSError) as e:
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                status=TaskStatus.FAILED,
                                error=f"refs sidecar invalid: {e}")
                failed += 1
                atomic_write_text(tasks_path, write_tasks_md(tasks))
                continue
            criativo = criativo_by_id.get(t.criativo_id)
            if criativo is None:
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                status=TaskStatus.FAILED,
                                error=f"criativo {t.criativo_id!r} not in context.yaml")
                failed += 1
                atomic_write_text(tasks_path, write_tasks_md(tasks))
                continue
            ar = criativo["aspect_ratio"]
            while attempts <= max_retries:
                attempts += 1
                try:
                    with guard.rate_limit_sync(provider_name):
                        result = provider.generate(
                            prompt=prompt, aspect_ratio=ar, output=out_path,
                            reference_images=ref_images,
                        )
                    guard.charge(provider=provider_name, amount_usd=result.cost_usd,
                                 phase="phase_5_generate", trace_id=None)
                    tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id, status=TaskStatus.DONE)
                    generated += 1
                    last_err = None
                    break
                except CircuitBreakerOpen as e:
                    last_err = f"circuit breaker open: {e}"
                    breaker_tripped = True
                    breaker_caused_exit = True
                    break
                except Exception as e:
                    last_err = str(e)[:200]
                    last_provider_err = last_err
                    try:
                        guard.report_failure(provider_name)
                    except CircuitBreakerOpen:
                        breaker_tripped = True
                    except Exception:
                        pass
            if last_err is not None:
                if breaker_caused_exit:
                    breaker_aborted += 1
                    if last_provider_err is not None:
                        # Diagnostic: surface the original provider error so the
                        # operator knows why the breaker tripped, even though the
                        # task remains PENDING for retry after the breaker closes.
                        print(
                            f"[run_tasks] {t.criativo_id}: breaker aborted retry "
                            f"after provider error: {last_provider_err}",
                            file=sys.stderr,
                        )
                else:
                    tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                    status=TaskStatus.FAILED, error=last_err)
                    failed += 1
            atomic_write_text(tasks_path, write_tasks_md(tasks))

        elif t.kind == "validate":
            if not validate:
                continue  # leave PENDING when --validate not requested
            try:
                png = _output_path(workspace, t.criativo_id)
            except ValueError as e:
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                status=TaskStatus.FAILED, error=str(e)[:200])
                validated_failed += 1
                atomic_write_text(tasks_path, write_tasks_md(tasks))
                continue
            if not png.exists():
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                status=TaskStatus.FAILED,
                                error=f"missing output PNG: {png}")
                validated_failed += 1
                atomic_write_text(tasks_path, write_tasks_md(tasks))
                continue
            try:
                expected = _criativo_validation_inputs(
                    ctx=ctx, copy_bank=copy_bank, design_bank=design_bank,
                    criativo_id=t.criativo_id,
                )
            except Exception as e:
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                status=TaskStatus.FAILED,
                                error=f"validation setup error: {e}")
                validated_failed += 1
                atomic_write_text(tasks_path, write_tasks_md(tasks))
                continue
            from scripts.validate_image import validate_image
            res = validate_image(
                image_path=png, expected_pixels=expected["pixels"],
                expected_text=expected["text"], expected_palette=expected["palette"],
            )
            if res.ok:
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id, status=TaskStatus.DONE)
                validated += 1
            else:
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                status=TaskStatus.FAILED, error="; ".join(res.failures))
                validated_failed += 1
            atomic_write_text(tasks_path, write_tasks_md(tasks))

        else:
            # build-prompt is currently a no-op (build_prompts.py CLI handles it externally)
            continue

    return {
        "generated": generated, "failed": failed, "skipped": skipped,
        "breaker_aborted": breaker_aborted,
        "validated": validated, "validated_failed": validated_failed,
        "generated_skipped_already_exists": generated_skipped_already_exists,
    }


def _maybe_finalize_generate(workspace: Path, *, trace_id: str | None = None) -> None:
    """Promote phase_5_generate to ``completed`` iff every cell is image_validated.

    Closes the gerar half of WIRING_GAP-1 (Phase 8.2-03). Mirrors the atomic
    transition pattern from ``scripts/iniciar.py`` and ``scripts/validate_banks.py``:
    one ``PipelineState.transaction(holder_label='gerar-orchestrator')``, sticky
    ``started``, rolling ``ended``.

    Idempotent: re-running with phase already completed preserves ``started``
    and rolls ``ended`` forward.

    No-op when ``celulas`` is empty (avoid vacuous-truth promotion via
    ``all([])``). No-op when at least one cell is below ``image_validated``.

    ``DONE`` is treated as ≥image_validated per the canonical promotion order
    (drafted → built → generated → image_validated → DONE).

    Failures of the pipeline_state mutation are logged via ``log_event`` and
    swallowed so they never mask the executor's actual outcome (Phase 8.1
    invariant).
    """
    workspace = Path(workspace)
    try:
        with PipelineState.transaction(
            workspace, holder_label="gerar-orchestrator"
        ) as txn:
            celulas = txn.data.get("celulas") or {}
            # ``celulas`` is canonically a dict keyed by cell_id (schema), but
            # tolerate a list shape defensively for forward-compat.
            if isinstance(celulas, dict):
                cells_iter = celulas.values()
                empty = len(celulas) == 0
            else:
                cells_iter = celulas
                empty = len(celulas) == 0
            if empty:
                return
            all_validated = all(
                (c.get("status") if isinstance(c, dict) else None)
                in ("image_validated", "DONE")
                for c in cells_iter
            )
            if not all_validated:
                return
            phases = txn.data.setdefault("phases", {})
            phase = phases.setdefault("phase_5_generate", {"status": "pending"})
            ts = now_iso()
            phase["status"] = "completed"
            phase.setdefault("started", ts)
            phase["ended"] = ts
    except Exception as e:  # noqa: BLE001 — never mask executor outcome
        log_event(
            workspace,
            phase="foundation",
            event="pipeline_state_mutation_failed",
            trace_id=trace_id or "gerar-orchestrator",
            error=str(e),
            error_type=type(e).__name__,
            target="phase_5_generate",
        )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--workspace", type=Path, required=True)
    ap.add_argument("--config", type=Path, required=True,
                    help="JSON file with external_guard config (target_total_usd, ...)")
    ap.add_argument("--provider", default="nano-banana-pro",
                    choices=["nano-banana-pro", "mock"])
    ap.add_argument("--env-file", default=None)
    ap.add_argument("--max-retries", type=int, default=3)
    ap.add_argument("--validate", action="store_true",
                    help="Also run validate tasks after generate")
    ap.add_argument(
        "--trace-id", default=None,
        help="trace_id propagated into jsonl events; defaults to "
             "<pipeline_state.trace_id_root>-generate",
    )
    args = ap.parse_args()

    # Plan 08.3-02 (WIRING_GAP-7): resolve --trace-id default via the shared
    # lib.trace_id.resolve_default helper. Audit event only when the workspace
    # already exists (log_event would otherwise mkdir(parents=True) it).
    if args.trace_id is None:
        args.trace_id = resolve_default(args.workspace, "generate")
        if (
            args.trace_id == _LEGACY_FALLBACK["generate"]
            and args.workspace.exists()
        ):
            try:
                log_event(
                    args.workspace, phase="foundation",
                    event="trace_id_default_fallback",
                    trace_id=args.trace_id,
                    reason="pipeline_state_unreadable",
                )
            except Exception:  # noqa: BLE001
                pass

    try:
        config_text = args.config.read_text()
    except FileNotFoundError:
        print(f"[error] config file not found: {args.config}", file=sys.stderr)
        return 2

    try:
        config = json.loads(config_text)
    except json.JSONDecodeError as e:
        print(f"[error] invalid JSON in {args.config}: {e}", file=sys.stderr)
        return 2

    if args.provider == "mock":
        from lib.image_provider import MockImageProvider
        provider: ImageProvider = MockImageProvider()
        provider_name = "mock"
    else:
        provider = NanoBananaProvider(env_file=args.env_file)
        provider_name = "nano-banana-pro"

    try:
        summary = run_tasks(workspace=args.workspace, provider=provider,
                            config=config, provider_name=provider_name,
                            max_retries=args.max_retries, validate=args.validate,
                            trace_id=args.trace_id)
    except WorkspaceBusyError as e:
        print(f"[error] {e}", file=sys.stderr)
        return 4
    except FileNotFoundError as e:
        print(f"[error] {e}", file=sys.stderr)
        return 2
    except ValidationError as e:
        print(f"[error] context.yaml invalid: {e.message} (path={list(e.absolute_path)})",
              file=sys.stderr)
        return 2
    except ValueError as e:
        print(f"[error] {e}", file=sys.stderr)
        return 2
    print(
        f"[run_tasks] generated={summary['generated']} "
        f"skipped_already_exists={summary['generated_skipped_already_exists']} "
        f"failed={summary['failed']} "
        f"skipped={summary['skipped']} "
        f"breaker_aborted={summary['breaker_aborted']} "
        f"validated={summary['validated']} "
        f"validated_failed={summary['validated_failed']}"
    )
    # Breaker abort takes precedence over hard fail: it signals "transient,
    # retry after breaker closes". A caller that does `|| echo fail` should
    # distinguish that from a permanent task failure.
    if summary["breaker_aborted"] > 0:
        return 3
    if summary["failed"] > 0 or summary["validated_failed"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
