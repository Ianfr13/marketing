#!/usr/bin/env python3
"""Phase 9.7-04: router-level integration smoke (no live API spend).

Iterates all hooks in ``HOOK_TO_FORMAT_FAMILY`` × {tofu, mofu, bofu} and
calls ``format_router.resolve(hook, formats_dir, stage_filter=stage)``.
Writes a markdown report to stdout (or ``--out PATH``) showing every
(hook, stage) pair, the resolved format ID, the source, and the actual
``funnel_stage_primary`` of the resolved format from disk.

Asserts the semantic invariant:

* When ``source == "router"``: the resolved format's primary stage MUST
  equal the requested ``stage_filter`` (otherwise the filter is broken).
* When ``source == "fallback"``: the F121 fallback is BOFU, so the
  invariant only holds for ``stage_filter == "bofu"``; for other stages
  fallback signals "no router candidate satisfies stage_filter".

Exit codes:
  0 — all (hook, stage) cells resolved consistently.
  1 — at least one router-source resolution returned a stage mismatch
      (architectural bug — would have signalled the catalog drift before
      Phase 9.7 migration).
"""

from __future__ import annotations

import argparse
import sys
from io import StringIO
from pathlib import Path

import yaml

# sys.path bootstrap
_SCRIPT_DIR = Path(__file__).resolve().parent
_SKILL_DIR = _SCRIPT_DIR.parent / "skills" / "generate-ad"
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))

from lib.format_router import (  # noqa: E402
    HOOK_TO_FORMAT_FAMILY,
    FALLBACK_FORMAT,
    resolve,
)


_STAGES = ("tofu", "mofu", "bofu")
DEFAULT_FORMATS_DIR = _SKILL_DIR / "references" / "formats"


def _primary_of(fmt_id: str, formats_dir: Path) -> str | None:
    matches = list(formats_dir.glob(f"{fmt_id}-*.md"))
    if not matches:
        matches = list(formats_dir.glob(f"{fmt_id}.md"))
    if not matches:
        return None
    text = matches[0].read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return None
    try:
        _, fm_block, _body = text.split("---\n", 2)
    except ValueError:
        return None
    fm = yaml.safe_load(fm_block) or {}
    if isinstance(fm, dict):
        v = fm.get("funnel_stage_primary")
        if isinstance(v, str):
            return v.strip().lower()
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Router-level integration smoke for funnel stage filter.",
    )
    parser.add_argument(
        "--formats-dir", type=Path, default=DEFAULT_FORMATS_DIR,
    )
    parser.add_argument(
        "--out", type=Path, default=None,
        help="Write report markdown to this path (default: stdout).",
    )
    args = parser.parse_args(argv)

    if not args.formats_dir.is_dir():
        print(f"smoke_funnel_router: formats-dir not found: "
              f"{args.formats_dir}", file=sys.stderr)
        return 2

    out = StringIO()
    print("# Phase 9.7-04: Router Stage-Filter Integration Smoke", file=out)
    print("", file=out)
    print(f"Formats dir: `{args.formats_dir}`", file=out)
    print("", file=out)
    print("| Hook | Stage filter | Resolved | Source | Resolved Primary | OK? |",
          file=out)
    print("| --- | --- | --- | --- | --- | --- |", file=out)

    fallback_primary = _primary_of(FALLBACK_FORMAT, args.formats_dir)
    bugs = 0
    total = 0

    hooks = sorted(HOOK_TO_FORMAT_FAMILY.keys())
    for hook in hooks:
        for stage in _STAGES:
            total += 1
            fmt_id, source = resolve(
                hook, formats_dir=args.formats_dir, stage_filter=stage,
            )
            primary = _primary_of(fmt_id, args.formats_dir)
            ok = True
            note = "OK"
            if source == "router":
                if primary != stage:
                    ok = False
                    bugs += 1
                    note = f"BUG: primary={primary} != stage_filter={stage}"
            elif source == "fallback":
                # F121 is BOFU; fallback for non-bofu stages signals
                # "no router candidate matches the filter" — expected.
                if stage == fallback_primary and fmt_id == FALLBACK_FORMAT:
                    note = "fallback (F121 BOFU primary == filter)"
                else:
                    note = "fallback (no router candidate matches)"
            print(
                f"| {hook} | {stage} | {fmt_id} | {source} | {primary} | {note} |",
                file=out,
            )

    print("", file=out)
    print(f"**Total cells:** {total}  ", file=out)
    print(f"**Architectural bugs (router source + stage mismatch):** {bugs}",
          file=out)

    text = out.getvalue()
    if args.out:
        args.out.write_text(text, encoding="utf-8")
        print(f"smoke_funnel_router: wrote report → {args.out}", file=sys.stderr)
    else:
        print(text)

    return 0 if bugs == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
