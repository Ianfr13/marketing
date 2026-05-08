#!/usr/bin/env python3
"""migrate_hero_scene_placeholder.py — `{HERO_SCENE}` migration (Phase 9.4-03).

For every `references/formats/<ID>-*.md` template matching the strict pattern

    - <position>: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, ...

we:
  1. Replace the matched portion with `{HERO_SCENE}`, preserving the bullet
     prefix `- <position>:`.
  2. Capture the OLD scene text into frontmatter `default_hero` so
     `prompt_builder._resolve_hero_scene` cascade still resolves to the
     legacy behavior when no design_writer-emitted visual_concept arrives.

Pre-flight survey (Plan 09.4-03 PLAN):
  - 52 strict-pattern matches → in-scope here.
  - 5 loose-pattern (no "photorealistic" prefix) → SKIPPED.
  - 99 templates with non-hero-block uses of {PRODUCT_HERO_VISUAL} → SKIPPED.
  - 276 templates with no {PRODUCT_HERO_VISUAL} → no-op.

Idempotent: skips templates already containing `{HERO_SCENE}` in body.

Exit codes:
  0 ok, 1 runtime, 2 missing inputs.
"""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.atomic import atomic_write_text  # noqa: E402

EXIT_OK = 0
EXIT_RUNTIME = 1
EXIT_MISSING = 2

#: Strict pattern. The matched content (group "scene") spans from
#: "photorealistic hero shot of {PRODUCT_HERO_VISUAL}" through end-of-line.
#: The bullet prefix (group "prefix") is captured separately so we can
#: preserve it in the body when emitting `{HERO_SCENE}`.
HERO_LINE_RE = re.compile(
    r"^(?P<prefix>- [^:\n]+:) "
    r"(?P<scene>photorealistic hero shot of \{PRODUCT_HERO_VISUAL\}[^\n]*)$",
    re.MULTILINE,
)


@dataclass
class MigrationResult:
    format_id: str
    path: Path
    status: str  # "migrated" | "skipped-already" | "skipped-no-pattern" | "skipped-loose-pattern" | "skipped-malformed"
    detail: str = ""


def _split_frontmatter(text: str) -> tuple[str, dict, str] | None:
    """Return (raw_fm_block, fm_dict, body) — or None on malformed file."""
    if not text.startswith("---\n"):
        return None
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        return None
    fm_raw = parts[1]
    body = parts[2]
    try:
        fm = yaml.safe_load(fm_raw) or {}
    except yaml.YAMLError:
        return None
    if not isinstance(fm, dict):
        return None
    return fm_raw, fm, body


def _format_id_from_path(path: Path) -> str:
    """`F121-price-drop.md` → `F121`."""
    stem = path.stem
    if stem.endswith("-designer-brief"):
        return ""
    parts = stem.split("-", 1)
    head = parts[0]
    if head and head[0].isalpha() and head[1:].isdigit():
        return head
    return ""


def _process_file(path: Path) -> MigrationResult:
    fid = _format_id_from_path(path)
    if not fid:
        return MigrationResult(
            format_id="?", path=path, status="skipped-malformed",
            detail="filename does not start with [A-Z]\\d+",
        )

    text = path.read_text(encoding="utf-8")

    # Idempotency: already migrated.
    if "{HERO_SCENE}" in text:
        return MigrationResult(
            format_id=fid, path=path, status="skipped-already",
            detail="body already contains {HERO_SCENE}",
        )

    parts = _split_frontmatter(text)
    if parts is None:
        return MigrationResult(
            format_id=fid, path=path, status="skipped-malformed",
            detail="missing/invalid YAML frontmatter",
        )
    fm_raw, fm, body = parts

    matches = list(HERO_LINE_RE.finditer(body))
    if not matches:
        # Detect loose pattern for reporting.
        if re.search(r"hero shot of \{PRODUCT_HERO_VISUAL\}", body):
            return MigrationResult(
                format_id=fid, path=path, status="skipped-loose-pattern",
                detail="loose 'hero shot of {PRODUCT_HERO_VISUAL}' (no 'photorealistic' prefix)",
            )
        return MigrationResult(
            format_id=fid, path=path, status="skipped-no-pattern",
            detail="no strict-pattern hero line",
        )

    if len(matches) > 1:
        return MigrationResult(
            format_id=fid, path=path, status="skipped-malformed",
            detail=f"multiple ({len(matches)}) strict-pattern matches in one body",
        )

    m = matches[0]
    scene_text = m.group("scene")
    prefix = m.group("prefix")

    # Mutate body: replace 'prefix scene' with 'prefix {HERO_SCENE}'.
    new_body = body[: m.start()] + f"{prefix} {{HERO_SCENE}}" + body[m.end() :]

    # Mutate frontmatter: add default_hero (preserve existing if present).
    if "default_hero" in fm and isinstance(fm["default_hero"], str) and fm["default_hero"].strip():
        # Already has a default_hero; keep operator's value, just migrate body.
        pass
    else:
        fm["default_hero"] = scene_text

    # Re-emit YAML frontmatter. Use safe_dump with sort_keys=False to keep
    # field order stable (mostly — PyYAML doesn't preserve original order).
    new_fm_block = yaml.safe_dump(fm, sort_keys=False, allow_unicode=True)
    new_text = "---\n" + new_fm_block + "---\n" + new_body
    return MigrationResult(
        format_id=fid, path=path, status="migrated",
        detail=f"replaced 1 strict-pattern hero line; default_hero set ({len(scene_text)} chars)",
    )


def _apply(path: Path, result: MigrationResult) -> None:
    """Write the migrated text. Caller must have done the mutation."""
    text = path.read_text(encoding="utf-8")
    parts = _split_frontmatter(text)
    if parts is None:
        return
    fm_raw, fm, body = parts
    matches = list(HERO_LINE_RE.finditer(body))
    if not matches:
        return
    m = matches[0]
    prefix = m.group("prefix")
    scene_text = m.group("scene")
    new_body = body[: m.start()] + f"{prefix} {{HERO_SCENE}}" + body[m.end() :]
    if not (
        "default_hero" in fm
        and isinstance(fm["default_hero"], str)
        and fm["default_hero"].strip()
    ):
        fm["default_hero"] = scene_text
    new_fm_block = yaml.safe_dump(fm, sort_keys=False, allow_unicode=True)
    new_text = "---\n" + new_fm_block + "---\n" + new_body
    atomic_write_text(path, new_text)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="migrate_hero_scene_placeholder")
    parser.add_argument("--formats-dir", type=Path, required=True)
    parser.add_argument("--only", default=None,
                        help="CSV of format IDs (e.g. F121,F122)")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--dry-run", action="store_true",
                        help="report what would change without writing")
    args = parser.parse_args(argv)

    if not args.formats_dir.exists() or not args.formats_dir.is_dir():
        print(f"missing formats dir: {args.formats_dir}", file=sys.stderr)
        return EXIT_MISSING

    files = sorted(args.formats_dir.glob("*.md"))
    files = [p for p in files if not p.stem.endswith("-designer-brief")]
    if args.only:
        only = {x.strip() for x in args.only.split(",") if x.strip()}
        files = [p for p in files if _format_id_from_path(p) in only]
    if args.limit is not None:
        files = files[: args.limit]

    counters: dict[str, int] = {
        "migrated": 0,
        "skipped-already": 0,
        "skipped-no-pattern": 0,
        "skipped-loose-pattern": 0,
        "skipped-malformed": 0,
    }
    loose_files: list[str] = []
    for p in files:
        result = _process_file(p)
        counters[result.status] = counters.get(result.status, 0) + 1
        if result.status == "skipped-loose-pattern":
            loose_files.append(p.name)
        # Report progress (one line per file).
        if result.status == "migrated":
            verb = "WOULD migrate" if args.dry_run else "migrated"
            print(f"{verb}: {result.format_id} ({result.path.name}) — {result.detail}")
        elif args.dry_run or result.status not in ("skipped-no-pattern",):
            print(f"skip: {result.format_id} ({result.path.name}) — "
                  f"{result.status}: {result.detail}")
        if result.status == "migrated" and not args.dry_run:
            _apply(p, result)

    # Summary.
    total = sum(counters.values())
    summary = (
        f"\nsummary (total={total}): "
        + " ".join(f"{k}={v}" for k, v in counters.items())
    )
    print(summary, file=sys.stderr)
    if loose_files:
        print(
            f"loose-pattern skipped (operator follow-up, "
            f"{len(loose_files)} files): {loose_files[:5]}"
            f"{'...' if len(loose_files) > 5 else ''}",
            file=sys.stderr,
        )
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
