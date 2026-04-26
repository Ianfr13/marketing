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

from lib.atomic import atomic_write_text
from lib.image_provider import ImageProvider, NanoBananaProvider
from lib.tasks_md import Task, TaskStatus, parse_tasks_md, write_tasks_md
from lib.external_guard import SyncExternalGuard
from lib.errors import CircuitBreakerOpen


def _load_prompt(workspace: Path, criativo_id: str) -> str:
    p = workspace / "prompts" / f"{criativo_id}.txt"
    if not p.exists():
        raise FileNotFoundError(f"missing prompt for {criativo_id}: {p}")
    return p.read_text(encoding="utf-8")


def _aspect_ratio_for(workspace: Path, criativo_id: str) -> str:
    """Read context.yaml and return the aspect_ratio for the given criativo."""
    import yaml
    ctx = yaml.safe_load((workspace / "context.yaml").read_text(encoding="utf-8"))
    for c in ctx.get("criativos", []):
        if c["id"] == criativo_id:
            return c["aspect_ratio"]
    raise KeyError(f"criativo {criativo_id!r} not in context.yaml")


def _criativo_validation_inputs(workspace: Path, criativo_id: str) -> dict:
    """Resolve expected pixels + text substrings + palette for a criativo."""
    import yaml
    ctx = yaml.safe_load((workspace / "context.yaml").read_text(encoding="utf-8"))
    copy_bank = yaml.safe_load((workspace / ctx["copy_bank_ref"]).read_text(encoding="utf-8"))
    design_bank = yaml.safe_load((workspace / ctx["design_bank_ref"]).read_text(encoding="utf-8"))
    criativo = next(c for c in ctx["criativos"] if c["id"] == criativo_id)
    copy_e = next(e for e in copy_bank["entries"] if e["id"] == criativo["copy_id"])
    design_e = next(e for e in design_bank["entries"] if e["id"] == criativo["design_id"])

    from lib.format_loader import load_format
    fmt = load_format(criativo["formato"], formats_dir=SKILL_DIR / "references" / "formats")
    pixels = fmt.pixels_for(criativo["aspect_ratio"])
    text_substrings = [copy_e["text_lock"]["headline"], copy_e["text_lock"]["cta"]]
    return {"pixels": pixels, "text": text_substrings, "palette": list(design_e["color_lock"])}


def run_tasks(*, workspace: Path, provider: ImageProvider, config: dict[str, Any],
              provider_name: str, max_retries: int = 0,
              validate: bool = False) -> dict[str, int]:
    """Execute pending generate (and optionally validate) tasks."""
    workspace = Path(workspace)
    tasks_path = workspace / "tasks.md"
    tasks = parse_tasks_md(tasks_path.read_text(encoding="utf-8"))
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
            out_path = workspace / "output" / f"{t.criativo_id}.png"
            if out_path.exists():
                # Idempotency: PNG already on disk from a prior run.
                # Mark DONE without calling the provider or charging again.
                # Operator must delete the PNG to force regeneration.
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                status=TaskStatus.DONE)
                generated_skipped_already_exists += 1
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
            breaker_caused_exit = False
            prompt = _load_prompt(workspace, t.criativo_id)
            ar = _aspect_ratio_for(workspace, t.criativo_id)
            out_path = workspace / "output" / f"{t.criativo_id}.png"
            while attempts <= max_retries:
                attempts += 1
                try:
                    with guard.rate_limit_sync(provider_name):
                        result = provider.generate(prompt=prompt, aspect_ratio=ar, output=out_path)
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
                    try:
                        guard.report_failure(provider_name)
                    except CircuitBreakerOpen:
                        breaker_tripped = True
                    except Exception:
                        pass
            if last_err is not None:
                if breaker_caused_exit:
                    breaker_aborted += 1
                else:
                    tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                    status=TaskStatus.FAILED, error=last_err)
                    failed += 1
            atomic_write_text(tasks_path, write_tasks_md(tasks))

        elif t.kind == "validate":
            if not validate:
                continue  # leave PENDING when --validate not requested
            png = workspace / "output" / f"{t.criativo_id}.png"
            if not png.exists():
                tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                                status=TaskStatus.FAILED,
                                error=f"missing output PNG: {png}")
                validated_failed += 1
                atomic_write_text(tasks_path, write_tasks_md(tasks))
                continue
            try:
                expected = _criativo_validation_inputs(workspace, t.criativo_id)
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
    args = ap.parse_args()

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

    summary = run_tasks(workspace=args.workspace, provider=provider,
                        config=config, provider_name=provider_name,
                        max_retries=args.max_retries, validate=args.validate)
    print(
        f"[run_tasks] generated={summary['generated']} "
        f"skipped_already_exists={summary['generated_skipped_already_exists']} "
        f"failed={summary['failed']} "
        f"skipped={summary['skipped']} "
        f"breaker_aborted={summary['breaker_aborted']} "
        f"validated={summary['validated']} "
        f"validated_failed={summary['validated_failed']}"
    )
    if summary["failed"] > 0 or summary["validated_failed"] > 0:
        return 1
    if summary["breaker_aborted"] > 0:
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
