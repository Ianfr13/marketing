#!/usr/bin/env python3
# plugins/nanobanana/skills/generate-ad/scripts/build_tasks.py
"""build_tasks: context.yaml → tasks.md (3 tasks per criativo).

Idempotent: re-running preserves existing [x]/[!] states; only missing tasks
are appended for new criativos.

Usage:
    python build_tasks.py --context CTX_PATH --workspace WS_PATH
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.atomic import atomic_write_text
from lib.tasks_md import Task, TaskStatus, parse_tasks_md, write_tasks_md


TASK_KINDS = ("build-prompt", "generate", "validate")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--context", type=Path, required=True)
    ap.add_argument("--workspace", type=Path, required=True)
    args = ap.parse_args()

    ctx = yaml.safe_load(args.context.read_text(encoding="utf-8"))
    criativos_raw = ctx.get("criativos") or []
    desired_ids: list[str] = []
    seen: set[str] = set()
    for c in criativos_raw:
        cid = c["id"]
        if cid in seen:
            print(f"[error] duplicate criativo id in context.yaml: {cid!r}",
                  file=sys.stderr)
            return 2
        seen.add(cid)
        desired_ids.append(cid)

    tasks_path = args.workspace / "tasks.md"
    existing: list[Task] = []
    if tasks_path.exists():
        existing = parse_tasks_md(tasks_path.read_text(encoding="utf-8"))

    desired_set = set(desired_ids)
    orphaned_completed = [
        t for t in existing
        if t.criativo_id not in desired_set and t.status != TaskStatus.PENDING
    ]
    for t in orphaned_completed:
        print(
            f"[build_tasks] WARNING: dropping {t.status.value} task "
            f"{t.kind}:{t.criativo_id} (no longer in context.yaml)",
            file=sys.stderr,
        )

    by_key = {(t.kind, t.criativo_id): t for t in existing}
    out: list[Task] = []
    for cid in desired_ids:
        for kind in TASK_KINDS:
            key = (kind, cid)
            if key in by_key:
                out.append(by_key[key])
            else:
                out.append(Task(kind=kind, criativo_id=cid, status=TaskStatus.PENDING))

    atomic_write_text(tasks_path, write_tasks_md(out))
    print(f"[build_tasks] wrote {len(out)} task(s) to {tasks_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
