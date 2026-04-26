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

from jsonschema import ValidationError

from lib.atomic import atomic_write_text
from lib.locks import WorkspaceBusyError, workspace_lock
from lib.tasks_md import Task, TaskStatus, parse_tasks_md, write_tasks_md
from lib.validation import validate_context_dict


TASK_KINDS = ("build-prompt", "generate", "validate")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--context", type=Path, required=True)
    ap.add_argument("--workspace", type=Path, required=True)
    args = ap.parse_args()

    try:
        ctx_text = args.context.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"[error] context file not found: {args.context}", file=sys.stderr)
        return 2
    except OSError as e:
        print(f"[error] cannot read context: {e}", file=sys.stderr)
        return 2

    try:
        ctx = yaml.safe_load(ctx_text)
    except yaml.YAMLError as e:
        print(f"[error] YAML parse error in {args.context}: {e}", file=sys.stderr)
        return 2

    if not isinstance(ctx, dict):
        print(f"[error] context.yaml top level must be a mapping, got "
              f"{type(ctx).__name__}", file=sys.stderr)
        return 2

    # YAML "criativos: ~" parses as None — treat as empty list before validating.
    if ctx.get("criativos") is None:
        ctx["criativos"] = []

    try:
        validate_context_dict(ctx)
    except ValidationError as e:
        print(f"[error] context.yaml invalid: {e.message} (path={list(e.absolute_path)})",
              file=sys.stderr)
        return 2

    criativos_raw = ctx.get("criativos") or []
    if not isinstance(criativos_raw, list):
        print(f"[error] context.yaml: 'criativos' must be a list, got "
              f"{type(criativos_raw).__name__}", file=sys.stderr)
        return 2

    desired_ids: list[str] = []
    seen: set[str] = set()
    for c in criativos_raw:
        if not isinstance(c, dict) or "id" not in c:
            print(f"[error] context.yaml: criativo entry missing 'id': {c}",
                  file=sys.stderr)
            return 2
        cid = c["id"]
        if cid in seen:
            print(f"[error] duplicate criativo id in context.yaml: {cid!r}",
                  file=sys.stderr)
            return 2
        seen.add(cid)
        desired_ids.append(cid)

    tasks_path = args.workspace / "tasks.md"
    try:
        with workspace_lock(args.workspace):
            existing: list[Task] = []
            if tasks_path.exists():
                try:
                    existing = parse_tasks_md(tasks_path.read_text(encoding="utf-8"))
                except ValueError as e:
                    print(f"[error] malformed tasks.md: {e}", file=sys.stderr)
                    return 2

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
    except WorkspaceBusyError as e:
        print(f"[error] {e}", file=sys.stderr)
        return 4


if __name__ == "__main__":
    sys.exit(main())
