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

from lib.tasks_md import Task, TaskStatus, parse_tasks_md, write_tasks_md


TASK_KINDS = ("build-prompt", "generate", "validate")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--context", type=Path, required=True)
    ap.add_argument("--workspace", type=Path, required=True)
    args = ap.parse_args()

    ctx = yaml.safe_load(args.context.read_text(encoding="utf-8"))
    desired_ids = [c["id"] for c in ctx.get("criativos", [])]

    tasks_path = args.workspace / "tasks.md"
    existing: list[Task] = []
    if tasks_path.exists():
        existing = parse_tasks_md(tasks_path.read_text(encoding="utf-8"))

    by_key = {(t.kind, t.criativo_id): t for t in existing}
    out: list[Task] = []
    for cid in desired_ids:
        for kind in TASK_KINDS:
            key = (kind, cid)
            if key in by_key:
                out.append(by_key[key])
            else:
                out.append(Task(kind=kind, criativo_id=cid, status=TaskStatus.PENDING))

    tasks_path.parent.mkdir(parents=True, exist_ok=True)
    tasks_path.write_text(write_tasks_md(out), encoding="utf-8")
    print(f"[build_tasks] wrote {len(out)} task(s) to {tasks_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
