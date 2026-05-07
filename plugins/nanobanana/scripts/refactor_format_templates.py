#!/usr/bin/env python
"""Refactor format files: tag base prompt block + extract creatina examples.

Phase 8.7-01 migration. For each .md in references/formats/:

1. Locate the section "## Prompt Template Nano Banana Pro" and tag the FIRST
   bare ``` fence inside it as ```nano-banana-template (closing fence stays
   bare). Subsequent variant blocks (e.g. "Override 9:16") are NOT tagged —
   format_loader extracts only the first base block.

2. Locate the section "## Exemplo Renderizado [...]" and extract its YAML
   code block into tests/fixtures/format-examples/<format-id>-creatina.yaml.
   Remove the section from the .md (heading + fenced YAML).

3. Scrub residual brand-specific tokens (R$ 89 / R$ 149 / R$ 60 /
   "Creatina Douravita") that appear *inside the just-tagged template block*.
   These are docs-style examples in 3 known formats (F456/G06/G12) — replace
   with neutral placeholder values so the audit (test_no_brand_contamination)
   is satisfied.

Idempotent: re-running is a no-op (skip if marker already present, skip if
fixture already extracted).

CLI:
    python scripts/refactor_format_templates.py [--formats-dir DIR]
                                                 [--fixtures-dir DIR]
                                                 [--dry-run]

Atomic writes via lib.atomic.atomic_write_text.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Allow running from repo root or plugins/nanobanana/.
HERE = Path(__file__).resolve()
SKILL_ROOT = HERE.parent.parent / "skills" / "generate-ad"
sys.path.insert(0, str(SKILL_ROOT))

from lib.atomic import atomic_write_text  # noqa: E402

DEFAULT_FORMATS_DIR = SKILL_ROOT / "references" / "formats"
DEFAULT_FIXTURES_DIR = HERE.parent.parent / "tests" / "fixtures" / "format-examples"

PROMPT_HEADING_RE = re.compile(
    r"^##[ \t]+Prompt Template Nano Banana Pro[ \t]*$",
    re.MULTILINE,
)
EXEMPLO_HEADING_RE = re.compile(
    r"^##[ \t]+Exemplo Renderizado[^\n]*$",
    re.MULTILINE,
)
NEXT_H2_RE = re.compile(r"^##[ \t]+(?!#)", re.MULTILINE)
ALREADY_TAGGED_RE = re.compile(r"^```nano-banana-template[ \t]*$", re.MULTILINE)

# Brand-specific scrub map applied INSIDE the freshly-tagged template block
# only — never to body_md or fixtures. These tokens must not survive into the
# operational prompt; the variables substitution path replaces them via the
# real {VARIABLES} placeholders driven by briefing.
BRAND_SCRUB = [
    # F456 docs example: micro-copy mention of original price.
    ('"depois volta a R$ 149"', '"depois volta a {CURRENCY_SYMBOL}{ORIGINAL_PRICE}"'),
    # G06 hint list: "R$ 89" example replaced with anonymous numeric token.
    ('"R$ 89"', '"R$ XX"'),
    # G12 vs-comparison hint: keep the structural shape, neutralize amounts.
    ('"R$ 89 vs R$ 159"', '"R$ XX vs R$ YY"'),
    # Defensive — covers any stray Creatina Douravita reference inside template
    # (none found in pre-migration audit; included for re-run safety).
    ("Creatina Douravita 300g", "{PRODUCT_NAME}"),
    ("Creatina Douravita", "{PRODUCT_NAME}"),
]


def find_section_bounds(text: str, heading_re: re.Pattern[str]) -> tuple[int, int] | None:
    """Return (start, end) byte offsets of the section text (excluding heading)."""
    m = heading_re.search(text)
    if not m:
        return None
    body_start = m.end()
    nxt = NEXT_H2_RE.search(text, pos=body_start)
    body_end = nxt.start() if nxt else len(text)
    return body_start, body_end


def tag_first_fence(section: str) -> tuple[str, bool]:
    """Replace first bare ``` opening fence with ```nano-banana-template.

    Returns (new_section, did_tag). Closing fence is left untouched.
    Subsequent fences in the section are NOT modified.
    """
    if ALREADY_TAGGED_RE.search(section):
        return section, False
    # Match opening fence: a line that is exactly ``` (no language tag).
    fence_re = re.compile(r"^```[ \t]*$", re.MULTILINE)
    m = fence_re.search(section)
    if not m:
        return section, False
    new = section[:m.start()] + "```nano-banana-template" + section[m.end():]
    return new, True


def extract_yaml_block(section: str) -> tuple[str, str] | None:
    """Find the first ```yaml ... ``` block in section.

    Returns (yaml_body, full_block_with_fences) or None.
    """
    m = re.search(r"^```yaml[ \t]*\n(.*?)\n```[ \t]*$", section, re.MULTILINE | re.DOTALL)
    if not m:
        return None
    return m.group(1).rstrip("\n") + "\n", m.group(0)


def remove_exemplo_section(text: str) -> tuple[str, str | None]:
    """Strip "## Exemplo Renderizado ..." section. Returns (new_text, yaml_body)."""
    m = EXEMPLO_HEADING_RE.search(text)
    if not m:
        return text, None
    section_start = m.start()
    body_start = m.end()
    nxt = NEXT_H2_RE.search(text, pos=body_start)
    section_end = nxt.start() if nxt else len(text)
    section = text[body_start:section_end]
    extracted = extract_yaml_block(section)
    if extracted is None:
        # Heading present but no YAML block — leave file alone, log skip.
        return text, None
    yaml_body, _block = extracted
    # Remove the heading + body up to (but not including) the next H2.
    new_text = text[:section_start] + text[section_end:]
    # Collapse any double-blank-line gap left at the seam.
    new_text = re.sub(r"\n\n\n+", "\n\n", new_text)
    return new_text, yaml_body


def scrub_template_block(text: str) -> tuple[str, int]:
    """Apply BRAND_SCRUB only to the contents of the nano-banana-template block."""
    block_re = re.compile(
        r"^(```nano-banana-template[ \t]*\n)(.*?)(\n```[ \t]*$)",
        re.MULTILINE | re.DOTALL,
    )
    m = block_re.search(text)
    if not m:
        return text, 0
    open_fence, body, close_fence = m.group(1), m.group(2), m.group(3)
    n_subs = 0
    for old, new in BRAND_SCRUB:
        if old in body:
            body = body.replace(old, new)
            n_subs += 1
    if n_subs == 0:
        return text, 0
    new_text = text[:m.start()] + open_fence + body + close_fence + text[m.end():]
    return new_text, n_subs


def process_file(
    md_path: Path,
    fixtures_dir: Path,
    *,
    dry_run: bool,
) -> dict[str, int | str]:
    """Process one .md. Returns counters (tagged, extracted, scrubbed, skipped).

    Idempotent: skip tagging if already done, skip extraction if fixture exists.
    """
    text = md_path.read_text(encoding="utf-8")
    original = text
    counters = {"tagged": 0, "extracted": 0, "scrubbed": 0, "note": ""}

    # 1. Tag the first bare fence in "## Prompt Template Nano Banana Pro".
    bounds = find_section_bounds(text, PROMPT_HEADING_RE)
    if bounds is None:
        counters["note"] = "no Prompt Template heading"
        return counters
    s, e = bounds
    section = text[s:e]
    new_section, did_tag = tag_first_fence(section)
    if did_tag:
        text = text[:s] + new_section + text[e:]
        counters["tagged"] = 1

    # 2. Extract "## Exemplo Renderizado" → fixture.
    fixture_path = fixtures_dir / f"{md_path.stem.split('-', 1)[0]}-creatina.yaml"
    if fixture_path.exists():
        # Already extracted — but heading might still be in .md if a previous
        # run wrote the fixture and then crashed. Re-run remove_exemplo_section
        # idempotently: it returns yaml_body but we discard since fixture is
        # already on disk.
        new_text, yaml_body = remove_exemplo_section(text)
        if yaml_body is not None:
            text = new_text
            counters["note"] = "fixture already existed; section removed"
    else:
        new_text, yaml_body = remove_exemplo_section(text)
        if yaml_body is not None:
            text = new_text
            counters["extracted"] = 1
            if not dry_run:
                atomic_write_text(fixture_path, yaml_body)

    # 3. Scrub residual brand strings inside the just-tagged template block.
    text, n_subs = scrub_template_block(text)
    counters["scrubbed"] = n_subs

    # Atomic write only if anything changed.
    if text != original and not dry_run:
        atomic_write_text(md_path, text)

    return counters


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Tag nano-banana-template fences + extract creatina examples."
    )
    parser.add_argument("--formats-dir", type=Path, default=DEFAULT_FORMATS_DIR)
    parser.add_argument("--fixtures-dir", type=Path, default=DEFAULT_FIXTURES_DIR)
    parser.add_argument("--dry-run", action="store_true",
                        help="Report what would change without writing.")
    args = parser.parse_args(argv)

    formats_dir: Path = args.formats_dir
    fixtures_dir: Path = args.fixtures_dir
    dry_run: bool = args.dry_run

    if not formats_dir.is_dir():
        print(f"[refactor] error: {formats_dir} is not a directory", file=sys.stderr)
        return 1

    if not dry_run:
        fixtures_dir.mkdir(parents=True, exist_ok=True)

    md_files = sorted(formats_dir.glob("*.md"))
    totals = {"processed": 0, "tagged": 0, "extracted": 0, "scrubbed": 0, "skipped": 0}
    for md in md_files:
        try:
            c = process_file(md, fixtures_dir, dry_run=dry_run)
        except Exception as e:
            print(f"[refactor] {md.name}: ERROR {type(e).__name__}: {e}", file=sys.stderr)
            return 1
        totals["processed"] += 1
        totals["tagged"] += int(c["tagged"])
        totals["extracted"] += int(c["extracted"])
        totals["scrubbed"] += int(c["scrubbed"])
        if c["tagged"] == 0 and c["extracted"] == 0:
            totals["skipped"] += 1

    print(
        f"[refactor] {totals['processed']} formats processed, "
        f"{totals['tagged']} fences tagged, "
        f"{totals['extracted']} examples extracted, "
        f"{totals['scrubbed']} brand scrubs, "
        f"{totals['skipped']} skipped (already migrated)",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
