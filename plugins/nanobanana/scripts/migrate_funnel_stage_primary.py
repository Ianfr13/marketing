#!/usr/bin/env python3
"""Inject ``funnel_stage_primary`` into format frontmatter (Phase 9.7-02).

Reads the audit CSV produced by Plan 9.7-01 (``audit_funnel_stages.py``)
and surgically appends ``funnel_stage_primary: <stage>`` to each format's
YAML frontmatter, preserving all other keys + the nano-banana-template
body block byte-for-byte.

Why a surgical text edit instead of YAML round-trip:
PyYAML does not preserve key order, comments, or block-style choices.
A naive ``yaml.safe_load → safe_dump`` round-trip rewrites the entire
frontmatter and breaks downstream tools that grep for specific lines.
We instead locate the ``funnel_stages:`` list block, find its end, and
splice the new line right after it. The ``--force`` path replaces an
existing ``funnel_stage_primary:`` line in place.

CLI:

    python plugins/nanobanana/scripts/migrate_funnel_stage_primary.py \\
        [--audit-csv PATH] [--formats-dir PATH] \\
        [--dry-run] [--force] [--low-confidence-threshold 0.5] [--summary]

Idempotent: re-running without ``--force`` is a no-op for any format
already carrying the field. Formats below the confidence threshold are
deferred (logged for human review) and re-attempted after future audit
runs that strengthen the signal.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass
from pathlib import Path


# -----------------------------------------------------------------------------
# Defaults — relative to this script's location.
# -----------------------------------------------------------------------------
_SKILL_DIR = (
    Path(__file__).resolve().parent.parent
    / "skills" / "generate-ad"
)
DEFAULT_FORMATS_DIR = _SKILL_DIR / "references" / "formats"
DEFAULT_AUDIT_CSV = _SKILL_DIR / "references" / "formats-funnel-audit.csv"


# -----------------------------------------------------------------------------
# Counts
# -----------------------------------------------------------------------------
@dataclass
class MigrationCounts:
    injected: int = 0
    skipped_already_present: int = 0
    skipped_low_confidence: int = 0
    skipped_no_file: int = 0
    forced_overwrite: int = 0


# -----------------------------------------------------------------------------
# Frontmatter helpers
# -----------------------------------------------------------------------------
_FENCE = "---\n"


def _split_frontmatter(text: str) -> tuple[str, str]:
    """Return ``(frontmatter_block, body_with_trailing_fence_stripped)``.

    The input must start with ``---\\n``. Output frontmatter does NOT include
    the wrapping ``---`` fences. Body is everything after the closing fence
    (no leading newline stripped).
    """
    if not text.startswith(_FENCE):
        raise ValueError("file does not start with frontmatter fence")
    parts = text.split(_FENCE, 2)
    # parts == ["", fm_block, body]
    if len(parts) < 3:
        raise ValueError("malformed frontmatter — missing closing fence")
    return parts[1], parts[2]


def _join_frontmatter(fm_block: str, body: str) -> str:
    return _FENCE + fm_block + _FENCE + body


_FUNNEL_STAGES_HEADER = re.compile(r"^funnel_stages\s*:\s*$", re.MULTILINE)
_LIST_ITEM = re.compile(r"^- ")
_PRIMARY_LINE = re.compile(
    r"^funnel_stage_primary\s*:\s*\S+\s*$", re.MULTILINE,
)


def inject_or_replace_primary(
    fm_block: str, primary: str, *, force: bool,
) -> tuple[str, str]:
    """Return ``(new_fm_block, action)`` where action is one of:

    * ``"injected"`` — field added (was absent).
    * ``"replaced"`` — field updated (force=True + was present).
    * ``"already_present"`` — field present and force=False (no-op).
    """
    primary_line = f"funnel_stage_primary: {primary}\n"

    existing_match = _PRIMARY_LINE.search(fm_block)
    if existing_match:
        if not force:
            return fm_block, "already_present"
        new_block = (
            fm_block[: existing_match.start()]
            + primary_line.rstrip("\n")
            + fm_block[existing_match.end():]
        )
        # Ensure trailing newline preserved exactly
        if not new_block.endswith("\n"):
            new_block += "\n"
        return new_block, "replaced"

    # Locate funnel_stages: header + walk to end of list
    header = _FUNNEL_STAGES_HEADER.search(fm_block)
    if not header:
        # No funnel_stages block — append at end (rare case)
        new_block = fm_block.rstrip("\n") + "\n" + primary_line
        return new_block, "injected"

    # Walk forward from the line after the header; collect contiguous "- ..."
    # lines (the YAML list items). The first non-list line is our insertion
    # point.
    cursor = fm_block.find("\n", header.end()) + 1
    while cursor < len(fm_block):
        next_nl = fm_block.find("\n", cursor)
        if next_nl == -1:
            line = fm_block[cursor:]
            line_end = len(fm_block)
        else:
            line = fm_block[cursor:next_nl]
            line_end = next_nl + 1
        if _LIST_ITEM.match(line):
            cursor = line_end
            continue
        break

    new_block = fm_block[:cursor] + primary_line + fm_block[cursor:]
    return new_block, "injected"


# -----------------------------------------------------------------------------
# CSV row processing
# -----------------------------------------------------------------------------
def _find_format_file(formats_dir: Path, fmt_id: str) -> Path | None:
    matches = sorted(formats_dir.glob(f"{fmt_id}-*.md"))
    if not matches:
        matches = sorted(formats_dir.glob(f"{fmt_id}.md"))
    return matches[0] if matches else None


def _confidence_float(raw: str) -> float:
    try:
        return float(raw)
    except (TypeError, ValueError):
        return 0.0


def _process_row(
    row: dict, *,
    formats_dir: Path,
    threshold: float,
    force: bool,
    dry_run: bool,
    counts: MigrationCounts,
    log: list[str],
) -> None:
    fmt_id = (row.get("format_id") or "").strip()
    primary = (row.get("primary_inferred") or "").strip()
    conf = _confidence_float(row.get("confidence", ""))

    if not fmt_id or primary not in {"tofu", "mofu", "bofu"}:
        log.append(f"skip {fmt_id}: invalid row (primary={primary!r})")
        return

    if conf < threshold:
        counts.skipped_low_confidence += 1
        log.append(
            f"deferred {fmt_id} (low_confidence conf={conf:.3f} < {threshold})"
        )
        return

    md_path = _find_format_file(formats_dir, fmt_id)
    if md_path is None:
        counts.skipped_no_file += 1
        log.append(f"warn {fmt_id}: no .md file found in {formats_dir}")
        return

    text = md_path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    try:
        fm_block, body = _split_frontmatter(text)
    except ValueError as e:
        log.append(f"warn {md_path.name}: {e}")
        return

    new_fm, action = inject_or_replace_primary(
        fm_block, primary, force=force,
    )

    if action == "already_present":
        counts.skipped_already_present += 1
        return

    if dry_run:
        log.append(f"(dry-run) {action} {fmt_id} → primary={primary}")
        return

    new_text = _join_frontmatter(new_fm, body)
    md_path.write_text(new_text, encoding="utf-8")
    if action == "replaced":
        counts.forced_overwrite += 1
    else:
        counts.injected += 1


# -----------------------------------------------------------------------------
# CLI
# -----------------------------------------------------------------------------
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Inject funnel_stage_primary into format frontmatter "
                    "from the audit CSV (Phase 9.7-02).",
    )
    parser.add_argument("--audit-csv", type=Path, default=DEFAULT_AUDIT_CSV)
    parser.add_argument("--formats-dir", type=Path, default=DEFAULT_FORMATS_DIR)
    parser.add_argument(
        "--dry-run", action="store_true",
        help="No writes; log the changes that would happen.",
    )
    parser.add_argument(
        "--force", action="store_true",
        help="Overwrite existing funnel_stage_primary entries.",
    )
    parser.add_argument(
        "--low-confidence-threshold", type=float, default=0.5,
        dest="threshold",
        help="Skip rows whose confidence < threshold (default 0.5).",
    )
    parser.add_argument(
        "--summary", action="store_true",
        help="Print injected/forced/deferred/no-file counts at end.",
    )
    parser.add_argument(
        "--verbose", "-v", action="store_true",
        help="Print every per-row decision.",
    )
    args = parser.parse_args(argv)

    if not args.audit_csv.is_file():
        print(f"migrate_funnel_stage_primary: audit CSV not found: "
              f"{args.audit_csv}", file=sys.stderr)
        return 2
    if not args.formats_dir.is_dir():
        print(f"migrate_funnel_stage_primary: formats-dir not found: "
              f"{args.formats_dir}", file=sys.stderr)
        return 2

    counts = MigrationCounts()
    log: list[str] = []

    with args.audit_csv.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            _process_row(
                row,
                formats_dir=args.formats_dir,
                threshold=args.threshold,
                force=args.force,
                dry_run=args.dry_run,
                counts=counts,
                log=log,
            )

    if args.verbose:
        for line in log:
            print(line)

    if args.summary:
        print(f"injected: {counts.injected}")
        print(f"forced_overwrite: {counts.forced_overwrite}")
        print(f"already_present: {counts.skipped_already_present}")
        print(f"deferred (low_confidence): {counts.skipped_low_confidence}")
        print(f"missing files: {counts.skipped_no_file}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
