#!/usr/bin/env python3
"""generate_designer_briefs.py — batch orchestrator for designer-brief YAMLs.

Phase 9.4 Plan 02. For each format `.md` in `references/formats/`, render
the meta-prompt from DESIGNER-ARCHITECTURE.md §3, call a pluggable
`brief_generator` callable, schema-validate, and write
`<FORMAT_ID>-designer-brief.yaml` next to the source `.md`.

Architectural deviation from `deferred-items.md` (which proposed direct
`anthropic` SDK calls inside the script): documented in 09.4-02-PLAN.md.
The codebase invariant — research/copy/design subagent script bodies do NOT
import `anthropic` / `claude_agent_sdk` — is honored. The default
brief_generator raises NotImplementedError so accidental live runs without
a wired generator fail loudly. Tests inject mocks; the operator-facing
"live" path is a Skill-Task() dispatch driven by the parent Claude Code
session (same pattern as research-agent / copy-writer / design-writer).

Idempotency layers (cheapest first):
  1. `--only F121,F122` filter restricts the candidate set up-front.
  2. Skip when `human_reviewed: true` (default) unless `--force`.
  3. Skip when existing brief carries `source_hash` matching the source `.md`.

Exit codes:
  0  ok
  1  runtime error (cannot read formats dir, etc.)
  2  missing inputs (formats dir empty, schema missing)
  3  one or more briefs failed schema validation (no YAML written for those)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Callable, Iterable

import yaml
from jsonschema import Draft202012Validator

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.atomic import atomic_write_text  # noqa: E402
from lib.designer_brief import (  # noqa: E402
    DesignerBriefInvalid,
    validate_brief,
)
from lib.format_loader import FormatParseError, load_format  # noqa: E402

EXIT_OK = 0
EXIT_RUNTIME = 1
EXIT_MISSING = 2
EXIT_VALIDATION = 3


# ---------------------------------------------------------------------------
# Hashing — used for source_hash idempotency
# ---------------------------------------------------------------------------

#: Increment when the meta-prompt or schema shape changes in a way that
#: invalidates previously generated briefs.
META_PROMPT_VERSION = "v1"


def _compute_source_hash(format_md_text: str) -> str:
    """Stable 16-hex-char hash of source .md + meta-prompt version.

    16 hex chars (64 bits) is plenty for de-duplication of 432 templates
    while keeping the YAML readable.
    """
    h = hashlib.sha256()
    h.update(META_PROMPT_VERSION.encode("utf-8"))
    h.update(b"\x00")
    h.update(format_md_text.encode("utf-8"))
    return h.hexdigest()[:16]


# ---------------------------------------------------------------------------
# Meta-prompt rendering
# ---------------------------------------------------------------------------

#: Meta-prompt template. Mirrors DESIGNER-ARCHITECTURE.md §3 verbatim with
#: format-specific slots filled in. The schema block is appended so the
#: generator emits structurally valid YAML on the first attempt.
META_PROMPT_TEMPLATE = """You are reviewing format spec {format_id}: {name}.
Format category: {category}
Funnel stages: {funnel_stages}
Audience temp: {audience_temp}

Visual DNA from spec:
{visual_dna}

Layout from spec:
{layout}

Generate a Designer Brief for this format covering:

1. mood: 2-3 adjectives capturing the emotional/aesthetic tone
2. hero_options: 4-6 distinct scene archetypes that fit this format
   (NOT generic — specific enough that two different cells produce
    visually different outputs while staying on-format)
3. supporting_elements:
   - optional: 5-8 elements that COULD appear (props, hands, contexts)
   - forbidden: 3-5 elements that violate format intent
4. scene_constraints:
   - must_show_product (true/false based on format intent)
   - photo_realism (photo / stylized / illustrative / hybrid)
   - text_overlay_max_pct (% of image text-occupied)
   - safe_zones_locked (boolean)
5. examples_to_avoid:
   - 2-3 cliché scenes that previous gens defaulted to
     (THIS IS CRITICAL — break the cookie-cutter pattern)

Phase 9 anti-patterns the brief MUST forbid (from prior live runs):
  - gibberish-bottle-label
  - hallucinated-product-name
  - mercado-livre-aesthetic
  - neon-yellow-explosion
  - cartoon-3d-cgi-render
  - temu-flash-sale-explosion

Output strict YAML matching this schema:
{schema_excerpt}

Set human_reviewed: false (operator will toggle after review).
Set generated_by: "auto:claude-{model}" or "human:<operator-id>" when curated.
"""


def _section_between_headings(body_md: str, heading: str) -> str:
    """Extract the prose between '## <heading>' and the next '## ' heading.

    Forgiving — if the heading isn't found, returns empty string. The format
    .md files differ in their exact heading text; callers can fall back to
    the full body if no specific section is found.
    """
    needle = f"## {heading}"
    start = body_md.find(needle)
    if start == -1:
        # Try title variants (some files use 'Visual DNA', some 'Visual Dna').
        return ""
    start += len(needle)
    # Find the next '##' that isn't '###'.
    pos = start
    while True:
        next_h = body_md.find("\n## ", pos)
        if next_h == -1:
            return body_md[start:].strip()
        # Make sure it's '## ' not '### ' (handled by '\n## ').
        return body_md[start:next_h].strip()


def _build_meta_prompt(*, fmt: Any, schema_text: str) -> str:
    """Render the meta-prompt for one format using its loaded Format object."""
    fm = fmt.frontmatter or {}
    name = fm.get("name", fmt.id)
    category = fm.get("category", "")
    funnel_stages = ", ".join(fm.get("funnel_stages", []) or []) or "?"
    audience_temp = ", ".join(fm.get("audience_temp", []) or []) or "?"

    visual_dna = _section_between_headings(fmt.body_md, "Visual DNA") or "(see full body below)"
    layout = (
        _section_between_headings(fmt.body_md, "Layout por Aspect Ratio")
        or _section_between_headings(fmt.body_md, "Layout")
        or "(see full body below)"
    )

    return META_PROMPT_TEMPLATE.format(
        format_id=fmt.id,
        name=name,
        category=category,
        funnel_stages=funnel_stages,
        audience_temp=audience_temp,
        visual_dna=visual_dna,
        layout=layout,
        schema_excerpt=schema_text,
        model="opus-4-7",
    )


# ---------------------------------------------------------------------------
# brief_generator API
# ---------------------------------------------------------------------------


def _default_brief_generator(*, format_id: str, meta_prompt: str) -> dict[str, Any]:
    """Default generator — refuses to fabricate. Tests inject a mock.

    Live operation: the parent Skill (Claude Code session) reads each
    `.partial/<FORMAT_ID>-designer-brief.prompt.md` and dispatches Task()
    to a subagent that returns the YAML, OR the operator hand-curates
    priority briefs by writing the YAML directly. Either path bypasses
    this default.
    """
    raise NotImplementedError(
        f"generate_designer_briefs: no brief_generator wired for {format_id}. "
        f"Inject a callable via main(brief_generator=...) or hand-curate the "
        f"YAML directly. The script will refuse to fabricate."
    )


# ---------------------------------------------------------------------------
# Format discovery
# ---------------------------------------------------------------------------


def _discover_format_ids(formats_dir: Path) -> list[str]:
    """Return sorted format IDs from `<ID>-*.md` files (companion YAMLs excluded)."""
    out: list[str] = []
    for p in sorted(formats_dir.glob("*.md")):
        stem = p.stem
        # skip companion designer-brief stems (none should match — but defensive)
        if stem.endswith("-designer-brief"):
            continue
        # Format ID is the leading [A-Z]\d+ chunk.
        m = stem.split("-", 1)[0]
        if m and m[0].isalpha() and m[1:].isdigit():
            out.append(m)
    return out


def _existing_brief_path(format_id: str, formats_dir: Path) -> Path:
    return formats_dir / f"{format_id}-designer-brief.yaml"


def _read_existing_brief(format_id: str, formats_dir: Path) -> dict[str, Any] | None:
    p = _existing_brief_path(format_id, formats_dir)
    if not p.exists():
        return None
    try:
        return yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        return None


def _format_md_text(format_id: str, formats_dir: Path) -> str:
    matches = sorted(formats_dir.glob(f"{format_id}-*.md"))
    if not matches:
        return ""
    return matches[0].read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# Per-format processing
# ---------------------------------------------------------------------------


def _should_skip(
    *,
    format_id: str,
    formats_dir: Path,
    force: bool,
    md_text: str,
    current_hash: str,
) -> tuple[bool, str]:
    existing = _read_existing_brief(format_id, formats_dir)
    if existing is None:
        return False, "no-existing"
    if force:
        return False, "force"
    if existing.get("human_reviewed") is True:
        return True, "human_reviewed"
    if existing.get("source_hash") == current_hash:
        return True, "source_hash_match"
    return False, "stale"


def _process_one(
    *,
    format_id: str,
    formats_dir: Path,
    schema_validator: Draft202012Validator,
    schema_text: str,
    brief_generator: Callable[..., dict[str, Any]],
    force: bool,
    dry_run: bool,
) -> tuple[str, str | None]:
    """Process one format. Returns (status, error_message).

    status ∈ {"written", "skipped", "dry-run", "validation-error", "format-error"}.
    """
    # Load source .md
    try:
        fmt = load_format(format_id, formats_dir=formats_dir)
    except (FormatParseError, FileNotFoundError) as e:
        return ("format-error", f"{format_id}: cannot load format: {e}")

    md_text = _format_md_text(format_id, formats_dir)
    current_hash = _compute_source_hash(md_text)

    skip, reason = _should_skip(
        format_id=format_id,
        formats_dir=formats_dir,
        force=force,
        md_text=md_text,
        current_hash=current_hash,
    )
    if skip:
        return ("skipped", f"{format_id}: skip ({reason})")

    meta_prompt = _build_meta_prompt(fmt=fmt, schema_text=schema_text)

    if dry_run:
        return ("dry-run", f"{format_id}: would generate (dry-run)")

    # Call generator (mock in tests; default raises).
    brief = brief_generator(format_id=format_id, meta_prompt=meta_prompt)
    if not isinstance(brief, dict):
        return ("validation-error", f"{format_id}: generator did not return a dict")

    # Stamp source_hash for next-run idempotency. The generator may have
    # already supplied one; we authoritatively overwrite with the current
    # source-derived hash (regenerated brief MUST track current source).
    brief = dict(brief)
    brief["source_hash"] = current_hash

    # Schema validate BEFORE write.
    try:
        validate_brief(brief)
    except DesignerBriefInvalid as e:
        return ("validation-error", f"{format_id}: schema validation failed: {e}")

    if brief["format_id"] != format_id:
        return ("validation-error",
                f"{format_id}: brief format_id={brief['format_id']!r} does not match")

    out_path = _existing_brief_path(format_id, formats_dir)
    yaml_text = yaml.safe_dump(brief, sort_keys=False, allow_unicode=True)
    atomic_write_text(out_path, yaml_text)
    return ("written", f"{format_id}: written ({out_path.name})")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main(
    argv: list[str] | None = None,
    *,
    brief_generator: Callable[..., dict[str, Any]] | None = None,
) -> int:
    parser = argparse.ArgumentParser(prog="generate_designer_briefs")
    parser.add_argument("--formats-dir", type=Path, required=True,
                        help="references/formats/ directory")
    parser.add_argument("--schema", type=Path, default=None,
                        help="path to designer_brief.schema.json (default: relative to script)")
    parser.add_argument("--only", default=None,
                        help="CSV of format IDs to process (e.g. F121,F122)")
    parser.add_argument("--limit", type=int, default=None,
                        help="cap on number of formats processed (after --only filter)")
    parser.add_argument("--force", action="store_true",
                        help="overwrite even when human_reviewed=true / source_hash matches")
    parser.add_argument("--dry-run", action="store_true",
                        help="print what would be generated without writing")
    args = parser.parse_args(argv)

    if brief_generator is None:
        brief_generator = _default_brief_generator

    if not args.formats_dir.exists() or not args.formats_dir.is_dir():
        print(f"missing formats dir: {args.formats_dir}", file=sys.stderr)
        return EXIT_MISSING

    schema_path: Path = args.schema or (
        SKILL_DIR / "references" / "schemas" / "designer_brief.schema.json"
    )
    if not schema_path.exists():
        print(f"missing schema: {schema_path}", file=sys.stderr)
        return EXIT_MISSING

    schema_text = schema_path.read_text(encoding="utf-8")
    try:
        schema_obj = json.loads(schema_text)
    except json.JSONDecodeError as e:
        print(f"runtime: schema JSON invalid: {e}", file=sys.stderr)
        return EXIT_RUNTIME
    schema_validator = Draft202012Validator(schema_obj)

    candidate_ids = _discover_format_ids(args.formats_dir)
    if args.only:
        only_set = {x.strip() for x in args.only.split(",") if x.strip()}
        candidate_ids = [f for f in candidate_ids if f in only_set]
    if args.limit is not None:
        candidate_ids = candidate_ids[: args.limit]

    if not candidate_ids:
        print("no candidate formats matched", file=sys.stderr)
        return EXIT_OK  # not an error — just an empty filter

    statuses: dict[str, list[str]] = {
        "written": [],
        "skipped": [],
        "dry-run": [],
        "validation-error": [],
        "format-error": [],
    }

    any_validation_error = False
    for fid in candidate_ids:
        try:
            status, msg = _process_one(
                format_id=fid,
                formats_dir=args.formats_dir,
                schema_validator=schema_validator,
                schema_text=schema_text,
                brief_generator=brief_generator,
                force=args.force,
                dry_run=args.dry_run,
            )
        except NotImplementedError as e:
            # Default generator path — operator-driven. Surface clearly.
            print(f"{fid}: brief_generator not wired — {e}", file=sys.stderr)
            return EXIT_VALIDATION
        statuses[status].append(msg or fid)
        if status == "validation-error":
            any_validation_error = True
        # Print progress.
        print(msg or fid)

    # Summary.
    print(
        f"\nsummary: written={len(statuses['written'])} "
        f"skipped={len(statuses['skipped'])} "
        f"dry-run={len(statuses['dry-run'])} "
        f"validation-error={len(statuses['validation-error'])} "
        f"format-error={len(statuses['format-error'])}",
        file=sys.stderr,
    )

    if any_validation_error or statuses["format-error"]:
        return EXIT_VALIDATION
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
