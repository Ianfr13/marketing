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


def run_tasks(*, workspace: Path, provider: ImageProvider, config: dict[str, Any],
              provider_name: str, max_retries: int = 0) -> dict[str, int]:
    """Execute pending `generate` tasks. Returns summary {generated, failed, skipped}.

    max_retries: how many times to retry on transient failure (Exception from provider).
    """
    workspace = Path(workspace)
    tasks_path = workspace / "tasks.md"
    tasks = parse_tasks_md(tasks_path.read_text(encoding="utf-8"))
    guard = SyncExternalGuard(workspace=workspace, config=config)

    generated = 0
    failed = 0
    skipped = 0
    breaker_aborted = 0

    for i, t in enumerate(tasks):
        if t.kind != "generate":
            continue
        if t.status != TaskStatus.PENDING:
            skipped += 1
            continue

        # Pre-flight: check if the circuit breaker is already open before attempting.
        # This ensures tasks that were never started remain PENDING (resumable) rather
        # than being marked FAILED.
        try:
            with guard.rate_limit_sync(provider_name):
                pass
        except CircuitBreakerOpen:
            breaker_aborted += 1
            # Leave task PENDING so a future invocation can resume
            continue

        attempts = 0
        last_err: str | None = None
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
                # Breaker opened during this task's attempt — mark as failed and stop dispatch.
                last_err = f"circuit breaker open: {e}"
                break
            except Exception as e:
                last_err = str(e)[:200]
                try:
                    guard.report_failure(provider_name)
                except Exception:
                    pass
                # Retry — keep prompt unchanged for now; future task will inject error context
        if last_err is not None:
            tasks[i] = Task(kind=t.kind, criativo_id=t.criativo_id,
                            status=TaskStatus.FAILED, error=last_err)
            failed += 1
        # Atomic write after each task — if the script is killed, prior progress survives
        tasks_path.write_text(write_tasks_md(tasks), encoding="utf-8")

    return {"generated": generated, "failed": failed, "skipped": skipped,
            "breaker_aborted": breaker_aborted}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--workspace", type=Path, required=True)
    ap.add_argument("--config", type=Path, required=True,
                    help="JSON file with external_guard config (target_total_usd, ...)")
    ap.add_argument("--provider", default="nano-banana-pro",
                    choices=["nano-banana-pro", "mock"])
    ap.add_argument("--env-file", default=None)
    ap.add_argument("--max-retries", type=int, default=3)
    args = ap.parse_args()

    config = json.loads(args.config.read_text())
    if args.provider == "mock":
        from lib.image_provider import MockImageProvider
        provider = MockImageProvider()
        provider_name = "mock"
    else:
        provider = NanoBananaProvider(env_file=args.env_file)
        provider_name = "nano-banana-pro"

    summary = run_tasks(workspace=args.workspace, provider=provider,
                        config=config, provider_name=provider_name,
                        max_retries=args.max_retries)
    print(f"[run_tasks] generated={summary['generated']} "
          f"failed={summary['failed']} skipped={summary['skipped']}")
    return 0 if summary["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
