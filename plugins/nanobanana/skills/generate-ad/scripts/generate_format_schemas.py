"""generate_format_schemas.py — emit 432 format schemas (P0.6 foundation, D7-05).

Reads each ``references/formats/<ID>.md``, parses the YAML frontmatter
(aspect_ratios block) + the ``## Layout por Aspect Ratio`` body section,
extracts ``layer_priority``, ``product_position``, ``headline_position`` and
``safe_*_px`` per AR, and emits ``references/formats/<ID>.schema.json``
(JSON Schema Draft 7).

W-2 SELF-CONSISTENCY
====================
The emitted schema's top level contains ONLY validation keys::

    $schema, $id, title, description, type, additionalProperties,
    required, properties

NO sidecar ``aspect_ratios_suportados_data`` or ``composition_data`` at
root — those would violate the schema's own ``additionalProperties:
false`` constraint, making the schema fail ``Draft7Validator.check_schema``
on its own document.

Parsed composition data lives ONLY in-process via ``parse_format()`` return
tuple.  Downstream consumers (``build_design.py`` / ``validate_design_external.py``)
re-call ``parse_format(md_path)`` to obtain the data dict.

PARSER STRICTNESS (D7-specifics)
================================
* Missing YAML frontmatter           → :class:`FormatParseError` (exit 3).
* Missing ``aspect_ratios`` block    → :class:`FormatParseError`.
* Conflicting ``layer_priority``     → :class:`FormatParseError`
  (two AR header blocks for the same AR yield different ordered lists).

Family-default fallbacks (D7-06) apply ONLY when a section is fully OMITTED
from the .md (e.g., no ``## Layout por Aspect Ratio`` at all, or an AR not
covered by any header inside it).  They are never used to disambiguate
conflicting data.

CLI
===
::

    python generate_format_schemas.py --format F121 [--workspace <skill-dir>]
    python generate_format_schemas.py --all       [--workspace <skill-dir>]
    python generate_format_schemas.py --all --check    # CI guard, exits 3 on drift

Exit codes::

    0  ok
    1  unexpected runtime error
    2  missing format file / formats dir
    3  validation / parse failure (CI gate)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft7Validator

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.atomic import atomic_write_text  # noqa: E402
from lib.conventions import assert_valid_relative_path  # noqa: E402

EXIT_OK = 0
EXIT_RUNTIME = 1
EXIT_MISSING = 2
EXIT_FAIL = 3


class FormatParseError(ValueError):
    """Raised when an .md file is structurally invalid or ambiguous.

    Strict parser policy (D7-specifics): we fail loud rather than silently
    fall back to defaults when the .md contains conflicting data.
    """

    def __init__(self, path: Path, line_no: int, msg: str) -> None:
        super().__init__(f"{path}:{line_no}: {msg}")
        self.path = path
        self.line_no = line_no


# Family defaults — applied ONLY when a section is fully OMITTED (D7-06).
# Each entry is the per-AR composition fragment.  Unknown families fall
# back to "F1".
FAMILY_DEFAULTS: dict[str, dict[str, dict]] = {
    "F1": {
        "1:1":  {"layer_priority": ["product", "headline", "cta"],
                 "product_position": "center", "headline_position": "top-center",
                 "safe_top_px": 0, "safe_bottom_px": 0,
                 "safe_left_px": 0, "safe_right_px": 0},
        "4:5":  {"layer_priority": ["product", "headline", "cta"],
                 "product_position": "center", "headline_position": "top-center",
                 "safe_top_px": 0, "safe_bottom_px": 0,
                 "safe_left_px": 0, "safe_right_px": 0},
        "9:16": {"layer_priority": ["product", "headline", "cta"],
                 "product_position": "center", "headline_position": "top-center",
                 "safe_top_px": 250, "safe_bottom_px": 250,
                 "safe_left_px": 0, "safe_right_px": 0},
        "16:9": {"layer_priority": ["product", "headline", "cta"],
                 "product_position": "center", "headline_position": "center",
                 "safe_top_px": 0, "safe_bottom_px": 0,
                 "safe_left_px": 0, "safe_right_px": 0},
    },
    "F2": {
        "1:1":  {"layer_priority": ["quote", "testimonial", "cta"],
                 "product_position": "right-center", "headline_position": "top-left",
                 "safe_top_px": 0, "safe_bottom_px": 0,
                 "safe_left_px": 0, "safe_right_px": 0},
        "4:5":  {"layer_priority": ["quote", "testimonial", "cta"],
                 "product_position": "right-center", "headline_position": "top-left",
                 "safe_top_px": 0, "safe_bottom_px": 0,
                 "safe_left_px": 0, "safe_right_px": 0},
        "9:16": {"layer_priority": ["quote", "testimonial", "cta"],
                 "product_position": "center", "headline_position": "top-center",
                 "safe_top_px": 250, "safe_bottom_px": 250,
                 "safe_left_px": 0, "safe_right_px": 0},
        "16:9": {"layer_priority": ["quote", "testimonial", "cta"],
                 "product_position": "right-center", "headline_position": "top-left",
                 "safe_top_px": 0, "safe_bottom_px": 0,
                 "safe_left_px": 0, "safe_right_px": 0},
    },
    "C": {
        "1:1":  {"layer_priority": ["slide_n", "headline", "body", "cta"],
                 "product_position": "center", "headline_position": "top-center",
                 "safe_top_px": 0, "safe_bottom_px": 0,
                 "safe_left_px": 0, "safe_right_px": 0},
        "4:5":  {"layer_priority": ["slide_n", "headline", "body", "cta"],
                 "product_position": "center", "headline_position": "top-center",
                 "safe_top_px": 0, "safe_bottom_px": 0,
                 "safe_left_px": 0, "safe_right_px": 0},
        "9:16": {"layer_priority": ["slide_n", "headline", "body", "cta"],
                 "product_position": "center", "headline_position": "top-center",
                 "safe_top_px": 250, "safe_bottom_px": 250,
                 "safe_left_px": 0, "safe_right_px": 0},
        "16:9": {"layer_priority": ["slide_n", "headline", "body", "cta"],
                 "product_position": "center", "headline_position": "center",
                 "safe_top_px": 0, "safe_bottom_px": 0,
                 "safe_left_px": 0, "safe_right_px": 0},
    },
}


# Token normalization for layer_priority items.  Longer keys checked first.
_TOKEN_NORMALIZE: dict[str, str] = {
    "produto hero":   "product",
    "produto":        "product",
    "preço novo":     "new_price",
    "preco novo":     "new_price",
    "preço antigo":   "old_price",
    "preco antigo":   "old_price",
    "preço":          "price",
    "preco":          "price",
    "selo circular":  "discount_badge",
    "selo":           "discount_badge",
    "headline":       "headline",
    "cta":            "cta",
    "scarcity_tag":   "scarcity",
    "scarcity":       "scarcity",
    "quote":          "quote",
    "testimonial":    "testimonial",
    "stat":           "stat",
    "step":           "step",
    "slide":          "slide",
    "número":         "step_number",
    "numero":         "step_number",
    "card":           "card",
    "tweet":          "tweet",
    "card do tweet":  "tweet",
    "label":          "label",
    "badge":          "badge",
    "produto hero":   "product",
}


_FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
_NUMBERED_LIST_RE = re.compile(r"^\s*\d+\.\s+(.+?)\s*$", re.MULTILINE)
_BULLET_LIST_RE = re.compile(r"^\s*[-*]\s+(.+?)\s*$", re.MULTILINE)
_SAFE_TOP_RE = re.compile(r"top\s+(\d+)\s*px", re.IGNORECASE)
_SAFE_BOTTOM_RE = re.compile(r"bottom\s+(\d+)\s*px", re.IGNORECASE)
_AR_REGEX = re.compile(r"\b(\d{1,2}:\d{1,2})\b")
# Matches one of the typical AR-section headers in our format .md files:
#   **1:1 / 4:5 (horizontal — ig_feed, ...):**
#   **9:16 (vertical — ig_stories, ...):**
#   **4:5 (1080x1350 — recomendado ig_feed/fb_feed):**
# Heuristic: line is fully a bold span (starts AND ends with ``**``) AND
# contains at least one AR pattern.
_BOLD_LINE_RE = re.compile(r"^\s*\*\*[^*\n]+\*\*\s*:?\s*$")


def _family_of(format_id: str) -> str:
    """Map ``F123 / F255 / C51 / G07 / I02 / M14 / T03`` → family key.

    We have explicit defaults for F1 / F2 / C.  Everything else falls back to
    F1 (a sensible neutral default — product/headline/cta with central
    composition).
    """
    if format_id.startswith("F1"):
        return "F1"
    if format_id.startswith("F2"):
        return "F2"
    if format_id.startswith("C"):
        return "C"
    return "F1"


def _normalize_token(s: str) -> str:
    """Normalize prose like ``"Produto hero"`` → ``"product"``.

    We strip non-letter/underscore characters (preserving Portuguese
    diacritics), lowercase, then look up the longest matching key in
    :data:`_TOKEN_NORMALIZE`.  Falls back to ``snake_case`` of the input
    when no key matches.
    """
    s_norm = re.sub(r"[^a-záéíóúâêôãõç_ ]+", " ", s.lower())
    s_norm = re.sub(r"\s+", " ", s_norm).strip()
    if not s_norm:
        return ""
    for key in sorted(_TOKEN_NORMALIZE, key=len, reverse=True):
        if key in s_norm:
            return _TOKEN_NORMALIZE[key]
    return re.sub(r"\s+", "_", s_norm)


def _extract_ars_from_header(line: str) -> tuple[str, ...]:
    """Return AR ratios mentioned in a fully-bold header line.

    Only digit:digit pairs that look like aspect ratios (1:1, 4:5, 9:16,
    16:9) — we filter to the canonical four to avoid catching stray
    numerics like timestamps.
    """
    found = _AR_REGEX.findall(line)
    canonical = {"1:1", "4:5", "9:16", "16:9"}
    return tuple(sorted({ar for ar in found if ar in canonical}))


def _parse_layout_section(body: str) -> list[tuple[tuple[str, ...], str]]:
    """Find ``## Layout por Aspect Ratio`` (or ``## Layout``) and split it
    into an ordered list of ``(ar_tuple, block_text)`` pairs — one entry
    per AR-header occurrence.

    Returns an empty list when no layout section is present (signal for
    family-default fallback).  Note: we deliberately keep duplicate
    ar_tuples as separate entries so the strict ambiguity check downstream
    can detect contradictory layer_priorities for the same AR.
    """
    body_lines = body.split("\n")
    layout_idx: int | None = None
    for i, line in enumerate(body_lines):
        stripped = line.strip().lower()
        if stripped.startswith("## layout") or "layout por aspect ratio" in stripped:
            layout_idx = i
            break
    if layout_idx is None:
        return []

    # Slice until the next ``## `` heading (any other top-level section).
    sub_lines: list[str] = []
    for j in range(layout_idx + 1, len(body_lines)):
        line = body_lines[j]
        if line.startswith("## ") and "layout" not in line.lower():
            break
        sub_lines.append(line)

    blocks: list[tuple[tuple[str, ...], list[str]]] = []
    current_key: tuple[str, ...] | None = None
    current_buf: list[str] = []

    for raw in sub_lines:
        if _BOLD_LINE_RE.match(raw):
            ars = _extract_ars_from_header(raw)
            if ars:
                if current_key is not None:
                    blocks.append((current_key, current_buf))
                current_key = ars
                current_buf = []
                continue
            # Bold line without AR (e.g., ``**Paleta:**``) — treat as body.
        if current_key is not None:
            current_buf.append(raw)
    if current_key is not None:
        blocks.append((current_key, current_buf))

    return [(k, "\n".join(v)) for k, v in blocks]


def _extract_layer_priority(block_text: str) -> list[str]:
    """Pull a layer priority list from a layout block.

    Strategy: prefer numbered list items; fall back to bullet items if no
    numbered list is found.  Each item is normalized via
    :func:`_normalize_token`; duplicates are removed (preserving first
    occurrence order).
    """
    raw_items = _NUMBERED_LIST_RE.findall(block_text)
    if not raw_items:
        raw_items = _BULLET_LIST_RE.findall(block_text)
    out: list[str] = []
    for item in raw_items:
        # Strip trailing parenthetical detail and hyphenated suffix to
        # focus on the head term.  ``(`` for English/PT parens, ``—`` for
        # em-dash sub-clauses.
        head = item.split("(")[0].split("—")[0].split(":")[0]
        tok = _normalize_token(head)
        if tok and tok not in out:
            out.append(tok)
    return out


def _detect_position(block_text: str, kind: str) -> str:
    """Detect ``product_position`` or ``headline_position`` from prose.

    Defaults to ``"center"`` / ``"top-center"`` respectively when the
    text is silent.  Order of checks matters — earlier matches win.
    """
    txt = block_text.lower()
    if kind == "product":
        for kw, val in (
            ("centro absoluto", "center"),
            ("centralizad", "center"),
            ("esquerda-centro", "left-center"),
            ("direita-centro", "right-center"),
            ("esquerda", "left-center"),
            ("direita", "right-center"),
            ("centro", "center"),
        ):
            if kw in txt:
                return val
        return "center"
    # headline
    if "top-left" in txt or "topo-esquerda" in txt:
        return "top-left"
    if "top-right" in txt or "topo-direita" in txt:
        return "top-right"
    if "centralizad" in txt or "centro absoluto" in txt:
        return "center"
    return "top-center"


def parse_format_md(md_path: Path) -> dict:
    """Parse one format .md → return the in-process data dict.

    See :func:`parse_format` for the W-2 (schema, data) tuple contract used
    by callers.
    """
    if not md_path.exists():
        raise FormatParseError(md_path, 0, "format file does not exist")

    text = md_path.read_text(encoding="utf-8")

    m = _FRONTMATTER_RE.search(text)
    if not m:
        raise FormatParseError(md_path, 1, "missing YAML frontmatter")
    try:
        frontmatter = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as e:
        raise FormatParseError(md_path, 1, f"YAML frontmatter parse error: {e}") from e

    aspect_ratios = frontmatter.get("aspect_ratios")
    if not isinstance(aspect_ratios, dict) or not aspect_ratios:
        raise FormatParseError(md_path, 1, "missing or empty 'aspect_ratios' block in frontmatter")

    supported: list[str] = []
    for ar, meta in aspect_ratios.items():
        if isinstance(meta, dict) and meta.get("supported") is False:
            continue
        supported.append(str(ar))

    body = text[m.end():]
    ar_blocks = _parse_layout_section(body)

    composition: dict[str, dict] = {}

    for ar_tuple, block_text in ar_blocks:
        layer_priority = _extract_layer_priority(block_text)
        safe_top_match = _SAFE_TOP_RE.search(block_text)
        safe_bottom_match = _SAFE_BOTTOM_RE.search(block_text)
        safe_top = int(safe_top_match.group(1)) if safe_top_match else 0
        safe_bottom = int(safe_bottom_match.group(1)) if safe_bottom_match else 0
        product_position = _detect_position(block_text, "product")
        headline_position = _detect_position(block_text, "headline")

        for ar in ar_tuple:
            if ar not in supported:
                continue
            entry = {
                "layer_priority": list(layer_priority),
                "product_position": product_position,
                "headline_position": headline_position,
                "safe_top_px": safe_top,
                "safe_bottom_px": safe_bottom,
                "safe_left_px": 0,
                "safe_right_px": 0,
            }
            existing = composition.get(ar)
            if existing is None:
                composition[ar] = entry
                continue
            # Strict ambiguity check: layer_priority differs across AR
            # header blocks for the same AR.  We allow the case where one
            # of the two is empty (regression fallback to family default).
            if (existing["layer_priority"] and entry["layer_priority"]
                    and existing["layer_priority"] != entry["layer_priority"]):
                raise FormatParseError(
                    md_path, 0,
                    f"ambiguous layer_priority for AR {ar}: "
                    f"{existing['layer_priority']!r} vs {entry['layer_priority']!r}",
                )
            # Merge: prefer non-empty layer_priority; first non-zero
            # safe_zone wins (we don't expect contradictory zones in the
            # same .md).
            if not existing["layer_priority"] and entry["layer_priority"]:
                existing["layer_priority"] = entry["layer_priority"]
            for k in ("safe_top_px", "safe_bottom_px"):
                if existing[k] == 0 and entry[k] > 0:
                    existing[k] = entry[k]

    fmt_id = str(frontmatter.get("id") or md_path.stem.split("-")[0])
    family = _family_of(fmt_id)
    family_table = FAMILY_DEFAULTS.get(family) or FAMILY_DEFAULTS["F1"]

    for ar in supported:
        default = family_table.get(ar)
        if default is None:
            # Unknown AR — pick the first family entry as a generic
            # fallback (rare; happens when frontmatter has a non-canonical
            # ratio).
            default = next(iter(family_table.values()))
        if ar not in composition:
            composition[ar] = {k: (list(v) if isinstance(v, list) else v) for k, v in default.items()}
            continue
        # Fill missing keys + recover empty layer_priority from family default.
        cur = composition[ar]
        for key, val in default.items():
            cur.setdefault(key, list(val) if isinstance(val, list) else val)
        if not cur.get("layer_priority"):
            cur["layer_priority"] = list(default["layer_priority"])

    return {
        "id": fmt_id,
        "aspect_ratios_suportados": supported,
        "composition": composition,
    }


def build_schema_object(fmt_id: str) -> dict:
    """Build the on-disk validation schema for one format.

    W-2 SELF-CONSISTENT: top-level keys are exactly the JSON Schema
    validation keys.  No sidecar ``*_data`` keys at root — those would
    violate the schema's own ``additionalProperties: false`` constraint.
    """
    return {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "$id": f"https://douravita.com.br/schemas/formats/{fmt_id}.schema.json",
        "title": f"{fmt_id} — format composition schema",
        "description": (
            "Validation schema for format composition.  Parsed data lives "
            "in-process via parse_format(md_path); the on-disk schema is "
            "for validation only (W-2 self-consistency)."
        ),
        "type": "object",
        "additionalProperties": False,
        "required": ["composition", "aspect_ratios_suportados"],
        "properties": {
            "aspect_ratios_suportados": {
                "type": "array",
                "items": {"type": "string", "enum": ["1:1", "4:5", "9:16", "16:9"]},
                "minItems": 1,
                "uniqueItems": True,
            },
            "composition": {
                "type": "object",
                "additionalProperties": False,
                "patternProperties": {
                    "^(1:1|4:5|9:16|16:9)$": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": [
                            "layer_priority", "product_position", "headline_position",
                            "safe_top_px", "safe_bottom_px",
                            "safe_left_px", "safe_right_px",
                        ],
                        "properties": {
                            "layer_priority": {
                                "type": "array",
                                "items": {"type": "string"},
                                "minItems": 1,
                            },
                            "product_position":  {"type": "string", "minLength": 1},
                            "headline_position": {"type": "string", "minLength": 1},
                            "safe_top_px":    {"type": "integer", "minimum": 0},
                            "safe_bottom_px": {"type": "integer", "minimum": 0},
                            "safe_left_px":   {"type": "integer", "minimum": 0},
                            "safe_right_px":  {"type": "integer", "minimum": 0},
                        },
                    }
                },
            },
        },
    }


def parse_format(md_path: Path) -> tuple[dict, dict]:
    """W-2 contract: return ``(schema_dict, data_dict)``.

    ``schema_dict`` is the on-disk Draft 7 validation schema.
    ``data_dict`` is the in-process composition data for downstream
    consumers (build_design, validate_design_external) which obtain it
    by re-calling :func:`parse_format`.
    """
    data = parse_format_md(md_path)
    schema = build_schema_object(data["id"])
    return schema, data


def emit_format_schema(format_id: str, schema_obj: dict, output_dir: Path,
                       *, check: bool = False) -> bool:
    """Emit one ``<format_id>.schema.json`` to ``output_dir``.

    Returns ``True`` when the file was changed (or, in ``check`` mode,
    would change), ``False`` when it was already in sync.

    The output path is validated via :func:`assert_valid_relative_path`
    against its parent's parent (``references/``) — preventing path
    traversal in an attacker-controlled ``format_id``.
    """
    out_path = output_dir / f"{format_id}.schema.json"
    rel = out_path.relative_to(output_dir.parent).as_posix()
    assert_valid_relative_path(rel)
    Draft7Validator.check_schema(schema_obj)  # always self-validate

    payload = json.dumps(schema_obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n"

    if check:
        if not out_path.exists():
            return True
        return out_path.read_text(encoding="utf-8") != payload

    if out_path.exists() and out_path.read_text(encoding="utf-8") == payload:
        return False
    atomic_write_text(out_path, payload)
    return True


def _process_one(md_path: Path, output_dir: Path, *, check: bool) -> bool:
    """Parse one .md and emit (or check) its schema.  Returns drift flag."""
    rel = md_path.relative_to(output_dir.parent).as_posix()
    assert_valid_relative_path(rel)
    schema, data = parse_format(md_path)
    return emit_format_schema(data["id"], schema, output_dir, check=check)


def _glob_format_mds(formats_dir: Path) -> list[Path]:
    return sorted(p for p in formats_dir.glob("*.md") if not p.name.startswith("_"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate format schemas (D7-05).")
    g = parser.add_mutually_exclusive_group(required=True)
    g.add_argument("--format", help="Single format ID (e.g., F121)")
    g.add_argument("--all", action="store_true", help="Process all formats in <workspace>/references/formats")
    parser.add_argument("--workspace", type=Path, default=SKILL_DIR,
                        help="Skill dir (defaults to plugin skill root)")
    parser.add_argument("--check", action="store_true",
                        help="Verify schemas on disk match parsed output (CI guard, exit 3 on drift)")
    args = parser.parse_args(argv)

    formats_dir: Path = args.workspace / "references" / "formats"
    if not formats_dir.exists():
        print(f"formats dir not found: {formats_dir}", file=sys.stderr)
        return EXIT_MISSING

    targets: list[Path]
    if args.format:
        candidates = (
            list(formats_dir.glob(f"{args.format}-*.md"))
            + list(formats_dir.glob(f"{args.format}.md"))
        )
        if not candidates:
            print(f"format file not found for ID {args.format}", file=sys.stderr)
            return EXIT_MISSING
        targets = candidates[:1]
    else:
        targets = _glob_format_mds(formats_dir)
        if not targets:
            print(f"no format .md files found under {formats_dir}", file=sys.stderr)
            return EXIT_MISSING

    drift_or_changes = 0
    try:
        for md_path in targets:
            if _process_one(md_path, formats_dir, check=args.check):
                drift_or_changes += 1
                if args.check:
                    print(f"DRIFT: {md_path.stem.split('-')[0]}.schema.json out of sync",
                          file=sys.stderr)
    except FormatParseError as e:
        print(f"parse error: {e}", file=sys.stderr)
        return EXIT_FAIL

    if args.check and drift_or_changes > 0:
        return EXIT_FAIL
    print(f"processed {len(targets)} format(s); changes={drift_or_changes}")
    return EXIT_OK


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
