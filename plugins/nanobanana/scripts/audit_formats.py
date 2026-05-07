#!/usr/bin/env python3
"""Audit cross-format brand-specific contamination in operational templates.

Phase 8.7 Plan 03: scans every `.md` under `references/formats/`, extracts
the operational prompt template via `lib.format_loader.load_format(...).template`
(only the ```nano-banana-template ... ``` block — Plan 08.7-01 marker), and
matches against regex patterns for hardcoded brand/product/price tokens.

Default patterns target the contamination identified in PROMPT-BUILDER-RC.md:
"Creatina", "Douravita", "R$ NN", and Douravita-adjacent hex literals that
historically leaked into the model prompt before Plan 08.7-01.

Exit codes:
  0  — clean (zero violations)
  1  — ≥1 format has a template-level match
  2  — usage / runtime (e.g. formats-dir not found)

Usage:
  python plugins/nanobanana/scripts/audit_formats.py
  python plugins/nanobanana/scripts/audit_formats.py --json
  python plugins/nanobanana/scripts/audit_formats.py \
      --formats-dir <path> --patterns "Creatina,Douravita"
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# sys.path bootstrap — let `lib.format_loader` import resolve when running as a script.
_SCRIPT_DIR = Path(__file__).resolve().parent
_SKILL_DIR = _SCRIPT_DIR.parent / "skills" / "generate-ad"
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))

from lib.format_loader import (  # noqa: E402
    FormatNotFound,
    FormatParseError,
    load_format,
)


# Default contamination patterns — calibrated to PROMPT-BUILDER-RC.md findings.
# Order matters only for stability of `--json` output (first match wins per line).
#
# Patterns are PIPE-separated (not comma) because regex quantifiers like
# ``\d{2,4}`` legitimately contain commas. The `;` is also free of regex
# semantics. For audit purposes we keep the high-signal brand+product literals
# only — "R$ NN" example annotations were dropped after Plan-08.7-03
# calibration ("R$ 150,00" formatting demos are template guidance).
# OVERRIDE block (Plan 08.7-02) anchors design_lock palette/text on top.
#
# Phase 8.8 introduces semantic color placeholders ({BG_PRIMARY}, {CTA_BG},
# etc.). Templates with hex literals indicate either incomplete migration or
# new format added without going through refactor_format_hex.py first — flag
# via --check-hex (default ON for Phase 8.8+).
DEFAULT_PATTERNS = [
    r"Creatina\s+Douravita",
    r"\bCreatina\b",
    r"\bDouravita\b",
]

# Phase 8.8: hex literal regex (6-digit #RRGGBB). Templates post-migration
# must substitute every hex with a semantic placeholder ({BG_PRIMARY},
# {CTA_BG}, {ACCENT}, ...). Documentation hex (Visual DNA, Compliance
# sections OUTSIDE the template block) is intentional and not scanned —
# we only inspect Format.template, never body_md.
_HEX_LITERAL_RE = re.compile(r"#[0-9A-Fa-f]{6}")
# Separator for --patterns CLI flag. Regex bodies may contain commas (e.g.
# ``\d{2,4}``) so a pipe avoids the obvious split bug.
PATTERN_SEP = "|||"

DEFAULT_FORMATS_DIR = (
    Path(__file__).resolve().parent.parent
    / "skills" / "generate-ad" / "references" / "formats"
)


def _scan_template(template: str, patterns: list[re.Pattern]) -> list[dict]:
    """Return one dict per (line, pattern) hit inside the template body."""
    hits: list[dict] = []
    for line_no, line in enumerate(template.splitlines(), start=1):
        for pat in patterns:
            m = pat.search(line)
            if m:
                hits.append({
                    "pattern": pat.pattern,
                    "line_no": line_no,
                    "match": m.group(0),
                    "snippet": line.strip()[:160],
                })
    return hits


def _scan_template_for_hex(template: str) -> list[dict]:
    """Return one dict per hex-literal hit inside the template body.

    Phase 8.8 invariant: zero `#[0-9A-Fa-f]{6}` should remain in any operational
    nano-banana-template block. Each violation carries `kind: "hex_literal"`
    so callers can distinguish from brand-pattern violations.
    """
    hits: list[dict] = []
    for line_no, line in enumerate(template.splitlines(), start=1):
        for m in _HEX_LITERAL_RE.finditer(line):
            hits.append({
                "kind": "hex_literal",
                "line_no": line_no,
                "match": m.group(0),
                "snippet": line.strip()[:160],
            })
    return hits


def _format_id_from_filename(md_path: Path) -> str:
    """The filename leading code (e.g. F121-... → F121, G06-... → G06)."""
    return md_path.stem.split("-", 1)[0]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit format files for brand-specific contamination "
                    "in their nano-banana-template blocks.",
    )
    parser.add_argument(
        "--formats-dir", type=Path, default=DEFAULT_FORMATS_DIR,
        help="Directory containing format .md files (default: real formats dir)",
    )
    parser.add_argument(
        "--patterns", default=PATTERN_SEP.join(DEFAULT_PATTERNS),
        help=(
            f"{PATTERN_SEP!r}-separated regex patterns to flag "
            f"(default: Creatina/Douravita literals; pipe-separator avoids "
            f"the comma-in-quantifier ambiguity, e.g. '\\d{{2,4}}')"
        ),
    )
    parser.add_argument(
        "--json", action="store_true",
        help="Emit machine-readable JSON to stdout (for CI integration)",
    )
    parser.add_argument(
        "--check-hex", action="store_true", default=True,
        help=(
            "Phase 8.8: also scan templates for residual hex literals "
            "(`#[0-9A-Fa-f]{6}`). Default ON — disable with --no-check-hex."
        ),
    )
    parser.add_argument(
        "--no-check-hex", dest="check_hex", action="store_false",
        help="Disable hex-literal scan (Phase 8.7 brand-only behavior).",
    )
    args = parser.parse_args(argv)

    if not args.formats_dir.is_dir():
        print(
            f"audit_formats: formats-dir not found: {args.formats_dir}",
            file=sys.stderr,
        )
        return 2

    try:
        patterns = [re.compile(p) for p in args.patterns.split(PATTERN_SEP) if p]
    except re.error as e:
        print(f"audit_formats: invalid regex pattern: {e}", file=sys.stderr)
        return 2

    md_files = sorted(args.formats_dir.glob("*.md"))
    violations: list[dict] = []

    for md in md_files:
        format_id = _format_id_from_filename(md)
        try:
            fmt = load_format(format_id, formats_dir=args.formats_dir)
        except (FormatNotFound, FormatParseError) as e:
            # Structural issue (no nano-banana-template marker, malformed
            # frontmatter, etc.) — still a contamination concern: a format
            # missing its marker would let prompt_builder fall back to
            # body_md, which is exactly the pre-Plan-01 leak path.
            violations.append({
                "format_id": format_id,
                "source": str(md),
                "error": f"parse-error: {e}",
            })
            continue
        for hit in _scan_template(fmt.template, patterns):
            violations.append({
                "format_id": fmt.id,
                "source": str(md),
                **hit,
            })
        if args.check_hex:
            for hit in _scan_template_for_hex(fmt.template):
                violations.append({
                    "format_id": fmt.id,
                    "source": str(md),
                    **hit,
                })

    result = {
        "formats_scanned": len(md_files),
        "violations": violations,
        "clean": len(violations) == 0,
    }

    if args.json:
        json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    else:
        print(f"audit_formats: scanned {len(md_files)} formats")
        if violations:
            print(
                f"audit_formats: {len(violations)} violations",
                file=sys.stderr,
            )
            for v in violations[:20]:
                detail = v.get("match") or v.get("error", "?")
                line = v.get("line_no", "?")
                print(
                    f"  {v['format_id']}: {detail} (line {line})",
                    file=sys.stderr,
                )
            if len(violations) > 20:
                print(
                    f"  ... and {len(violations) - 20} more",
                    file=sys.stderr,
                )
        else:
            print("audit_formats: clean")

    return 0 if result["clean"] else 1


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
