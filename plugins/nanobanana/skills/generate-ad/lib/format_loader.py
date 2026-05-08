"""Parse references/formats/<ID>.md into frontmatter dict + body markdown.

Format files are markdown with YAML frontmatter delimited by `---`. The frontmatter
declares format metadata (id, name, aspect_ratios, placements, palette hints) and
the body describes the visual DNA in prose. Both are needed downstream:
- prompt_builder consumes palette hints from frontmatter
- validate_image consumes aspect_ratios for AR check
- humans read the body to understand the format
"""

from __future__ import annotations

import re
import types
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping

import yaml


class FormatNotFound(FileNotFoundError):
    """Raised when no .md file matches the requested format id (prefix match)."""


class FormatParseError(ValueError):
    """Raised when the .md file exists but lacks valid YAML frontmatter."""


# The opening fence ```nano-banana-template ... closing fence ``` delimits the
# operational template block prompt_builder substitutes against. Phase 8.7-01
# refactor (Plan 08.7-01) tagged the first base block in every format file with
# this marker so Format.template can be extracted without dragging human docs
# or brand-specific examples into the model prompt (RC-2 of PROMPT-BUILDER-RC).
_TEMPLATE_RE = re.compile(
    r"^```nano-banana-template[ \t]*\n(.*?)\n```[ \t]*$",
    re.MULTILINE | re.DOTALL,
)


@dataclass(frozen=True)
class Format:
    id: str
    frontmatter: Mapping[str, Any]   # read-only view
    body_md: str
    template: str                    # contents of ```nano-banana-template block
    template_color_defaults: Mapping[str, str]  # frozen view of frontmatter['template_color_defaults'] or {}
    source_path: Path

    def recommended_aspect_ratio(self) -> str:
        """The AR flagged 'recommended: true' in frontmatter, or the first key."""
        ars = self.frontmatter.get("aspect_ratios") or {}
        for ar, meta in ars.items():
            if isinstance(meta, dict) and meta.get("recommended"):
                return ar
        if ars:
            return next(iter(ars))
        raise KeyError(f"{self.id}: no aspect_ratios declared in frontmatter")

    def pixels_for(self, aspect_ratio: str) -> str:
        """Pixel dimensions string (e.g. '1080x1350') for a declared AR."""
        ars = self.frontmatter.get("aspect_ratios") or {}
        meta = ars.get(aspect_ratio)
        if not isinstance(meta, dict):
            raise KeyError(f"{self.id}: aspect_ratio {aspect_ratio!r} not declared")
        px = meta.get("pixels")
        if not isinstance(px, str):
            raise KeyError(f"{self.id}: aspect_ratio {aspect_ratio!r} missing 'pixels'")
        return px


_VALID_STAGES = ("tofu", "mofu", "bofu")


def filter_by_funnel_stage(stage: str, *, formats_dir: Path) -> list[Format]:
    """Return all formats whose ``funnel_stage_primary`` matches ``stage``.

    The result is sorted by canonical id ascending. Formats lacking the
    ``funnel_stage_primary`` frontmatter key (the 56 deferred low-confidence
    entries from Plan 9.7-01) are silently skipped — operator review will
    re-tag them in a future audit pass.

    Raises ``ValueError`` for stages outside ``{"tofu", "mofu", "bofu"}``.
    """
    if stage not in _VALID_STAGES:
        raise ValueError(
            f"funnel stage must be one of {_VALID_STAGES!r}, got {stage!r}"
        )
    out: list[Format] = []
    for md_path in sorted(formats_dir.glob("*.md")):
        try:
            fmt = load_format(md_path.stem, formats_dir=formats_dir)
        except (FormatNotFound, FormatParseError):
            continue
        primary = fmt.frontmatter.get("funnel_stage_primary")
        if isinstance(primary, str) and primary.strip().lower() == stage:
            out.append(fmt)
    out.sort(key=lambda f: f.id)
    return out


def load_format(format_id: str, *, formats_dir: Path) -> Format:
    """Load a format template by id.

    The id may match either the full filename stem (e.g. "C51-how-to-tutorial-carousel")
    or its leading code (e.g. "C51"). Prefix match is used.
    """
    matches = sorted(formats_dir.glob(f"{format_id}*.md"))
    if not matches:
        raise FormatNotFound(f"No format file matching id={format_id!r} in {formats_dir}")
    src = matches[0]
    text = src.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        raise FormatParseError(f"{src}: missing leading '---' frontmatter delimiter")
    try:
        _, fm_block, body_md = text.split("---\n", 2)
    except ValueError as e:
        raise FormatParseError(f"{src}: malformed frontmatter delimiters") from e
    try:
        fm = yaml.safe_load(fm_block) or {}
    except yaml.YAMLError as e:
        raise FormatParseError(f"{src}: invalid YAML in frontmatter ({e})") from e
    if not isinstance(fm, dict):
        raise FormatParseError(f"{src}: frontmatter is not a YAML mapping")
    # Normalize version field: YAML parses bare "2.0" as float; callers expect str.
    if "template_version" in fm:
        fm["template_version"] = str(fm["template_version"])
    canonical_id = fm.get("id") or format_id
    body_clean = body_md.lstrip("\n")
    match = _TEMPLATE_RE.search(body_clean)
    if not match:
        raise FormatParseError(
            f"{src}: missing required code fence ```nano-banana-template ... ``` "
            f"(prompt_builder requires explicit template marker — see Phase 8.7 RC-2)"
        )
    template = match.group(1).strip()
    # Phase 8.8-02: extract template_color_defaults frontmatter key written by
    # Plan 08.8-01's refactor_format_hex.py migration. Empty dict for any
    # non-migrated format (back-compat). Validation of hex shape is deferred
    # to prompt_builder — format_loader stays neutral so audit tooling can
    # read the value as-is.
    tcd_raw = fm.get("template_color_defaults") or {}
    if not isinstance(tcd_raw, dict):
        raise FormatParseError(
            f"{src}: template_color_defaults must be a YAML mapping (got {type(tcd_raw).__name__})"
        )
    template_color_defaults = types.MappingProxyType(dict(tcd_raw))
    return Format(
        id=canonical_id,
        frontmatter=types.MappingProxyType(fm),
        body_md=body_clean,
        template=template,
        template_color_defaults=template_color_defaults,
        source_path=src,
    )
