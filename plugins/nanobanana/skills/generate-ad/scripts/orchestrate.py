"""CLI wrapper for generate-ad orchestration preflight/status/resume."""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.orchestration import (  # noqa: E402
    check_preconditions,
    fallback_summary,
    resume_target,
    status_table,
)

EXIT_OK = 0
EXIT_RUNTIME = 1
EXIT_MISSING = 2
EXIT_BLOCKED = 3


def _print_json(payload: Any) -> None:
    print(json.dumps(payload, ensure_ascii=False, sort_keys=True))


def _workspace_or_missing(workspace: Path) -> bool:
    return workspace.exists() and (workspace / "pipeline_state.json").exists()


def _render_table(rows: list[dict[str, object]]) -> str:
    headers = ["phase", "subcommand", "status", "done", "failed", "pending", "fallback", "cost_usd"]
    widths = {
        header: max(len(header), *(len(str(row.get(header, ""))) for row in rows))
        for header in headers
    }
    sep = " | "
    lines = [sep.join(header.ljust(widths[header]) for header in headers)]
    lines.append(sep.join("-" * widths[header] for header in headers))
    for row in rows:
        lines.append(sep.join(str(row.get(header, "")).ljust(widths[header]) for header in headers))
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="orchestrate")
    sub = parser.add_subparsers(dest="cmd", required=True)

    preflight = sub.add_parser("preflight")
    preflight.add_argument("--workspace", required=True, type=Path)
    preflight.add_argument("--subcommand", required=True)
    preflight.add_argument("--skip-review", action="store_true")

    status = sub.add_parser("status")
    status.add_argument("--workspace", required=True, type=Path)

    retomar = sub.add_parser("retomar")
    retomar.add_argument("--workspace", required=True, type=Path)

    fallback = sub.add_parser("fallback-report")
    fallback.add_argument("--workspace", required=True, type=Path)

    args = parser.parse_args(argv)
    workspace: Path = args.workspace
    if not _workspace_or_missing(workspace):
        print(f"workspace missing or invalid: {workspace}", file=sys.stderr)
        return EXIT_MISSING

    if args.cmd == "preflight":
        result = check_preconditions(
            workspace,
            args.subcommand,
            skip_review=bool(args.skip_review),
        )
        _print_json(asdict(result))
        return EXIT_OK if result.ok else EXIT_BLOCKED

    if args.cmd == "status":
        print(_render_table(status_table(workspace)))
        return EXIT_OK

    if args.cmd == "retomar":
        _print_json(asdict(resume_target(workspace)))
        return EXIT_OK

    if args.cmd == "fallback-report":
        summary = fallback_summary(workspace)
        _print_json(summary)
        return EXIT_BLOCKED if summary["copy"].get("human_alert") else EXIT_OK

    return EXIT_RUNTIME


if __name__ == "__main__":
    raise SystemExit(main())
