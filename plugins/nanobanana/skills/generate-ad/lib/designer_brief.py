"""Designer Brief loader (Phase 9.4, Plan 09.4-01).

Loads and validates ``references/formats/<FORMAT_ID>-designer-brief.yaml``
files against ``references/schemas/designer_brief.schema.json``. The brief
gives the design-writer agent format-aware constraints (mood, hero options,
forbidden patterns) so it can emit a meaningful ``visual_concept`` instead
of defaulting to the generic 'photorealistic hero shot' that produced the
F121-collapse + label hallucinations observed in Phase 9.

Public surface:

* :class:`DesignerBriefNotFound` / :class:`DesignerBriefInvalid`
* :func:`load_designer_brief` — locate + read + validate.
* :func:`validate_brief` — pure schema check on an already-loaded dict.

Bulk auto-generation of 432 briefs is deferred (see plan 09.4-02 / phase
9.4 deferred-items). This module supports any number of briefs from 0 (all
formats use prompt_builder fallback) to N (briefs progressively land).
"""
from __future__ import annotations

import functools
import json
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator, ValidationError


_SCHEMA_DEFAULT_PATH: Path = (
    Path(__file__).resolve().parent.parent
    / "references" / "schemas" / "designer_brief.schema.json"
)


class DesignerBriefNotFound(FileNotFoundError):
    """Raised when no <FORMAT_ID>-designer-brief.yaml exists for the format."""


class DesignerBriefInvalid(ValueError):
    """Raised when a brief file exists but fails schema validation.

    The string message names the first validation error path so the
    operator can fix the YAML directly without running an external tool.
    """


@functools.lru_cache(maxsize=1)
def _load_validator(schema_path: Path) -> Draft202012Validator:
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    return Draft202012Validator(schema)


def validate_brief(
    brief: dict[str, Any],
    *,
    schema_path: Path | None = None,
) -> None:
    """Raise :class:`DesignerBriefInvalid` if brief fails schema."""
    validator = _load_validator(schema_path or _SCHEMA_DEFAULT_PATH)
    errors = list(validator.iter_errors(brief))
    if errors:
        first = errors[0]
        path = "/".join(str(p) for p in first.absolute_path) or "<root>"
        raise DesignerBriefInvalid(
            f"designer_brief schema violation at {path}: {first.message}"
        )


def _brief_path(format_id: str, *, formats_dir: Path) -> Path:
    return formats_dir / f"{format_id}-designer-brief.yaml"


def load_designer_brief(
    format_id: str,
    *,
    formats_dir: Path,
    schema_path: Path | None = None,
) -> dict[str, Any]:
    """Load and validate the designer-brief YAML for ``format_id``.

    Raises :class:`DesignerBriefNotFound` when no brief file exists for the
    format (caller should fall back to prompt_builder default_hero), or
    :class:`DesignerBriefInvalid` when the file exists but doesn't satisfy
    the schema.
    """
    p = _brief_path(format_id, formats_dir=formats_dir)
    if not p.exists():
        raise DesignerBriefNotFound(
            f"no designer brief for format {format_id!r} at {p}"
        )
    try:
        data = yaml.safe_load(p.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        raise DesignerBriefInvalid(
            f"designer brief {p}: YAML parse error: {e}"
        ) from e
    if not isinstance(data, dict):
        raise DesignerBriefInvalid(
            f"designer brief {p}: top-level YAML must be a mapping"
        )
    validate_brief(data, schema_path=schema_path)
    if data["format_id"] != format_id:
        raise DesignerBriefInvalid(
            f"designer brief {p}: format_id {data['format_id']!r} "
            f"does not match filename stem {format_id!r}"
        )
    return data


def has_designer_brief(format_id: str, *, formats_dir: Path) -> bool:
    """Cheap existence check — does NOT validate. For caller branching."""
    return _brief_path(format_id, formats_dir=formats_dir).exists()


# ---------------------------------------------------------------------------
# Phase 9.4 (Plan 09.4-04) — brief → agent-prompt injection helper
# ---------------------------------------------------------------------------


def inject_brief_into_prompt(brief: dict[str, Any] | None) -> str:
    """Render a markdown block describing the format brief for the design-writer
    agent's prompt. The orchestrator splices this into the agent's system prompt
    before generation so the agent can choose a hero_id from hero_options[].id
    that matches the cell's hook + headline, then emit a specific
    scene_description grounded in the brief's mood + supporting_elements.

    Returns a non-empty string even when brief is None — operators can splice
    unconditionally without branching.
    """
    if brief is None:
        return (
            "## Format Designer Brief\n"
            "\n"
            "_no designer brief available for this format_ — fall back to format\n"
            "frontmatter `default_hero` (or generic photographic principles when\n"
            "default_hero is also absent).\n"
            "\n"
            "Even without a brief you MUST emit a `visual_concept` object with\n"
            "fields `hero_id` (kebab-snake), `scene_description` (1-3 sentences,\n"
            "30-1000 chars), `supporting_elements_used` (list), `avoided` (list).\n"
        )

    lines: list[str] = ["## Format Designer Brief", ""]
    fid = brief.get("format_id", "?")
    lines.append(f"Format ID: **{fid}**")
    lines.append("")

    mood = brief.get("mood") or []
    if mood:
        lines.append("**Mood:** " + ", ".join(str(m) for m in mood))
        lines.append("")

    lines.append("### hero_options")
    lines.append("")
    lines.append("Pick `visual_concept.hero_id` from one of these `id`s based on")
    lines.append("the cell's hook + headline (use `when_to_use` as guidance):")
    lines.append("")
    for h in brief.get("hero_options") or []:
        lines.append(f"- **`{h.get('id', '?')}`** — {h.get('label', '')}")
        lines.append(f"  - when_to_use: {h.get('when_to_use', '')}")
    lines.append("")

    se = brief.get("supporting_elements") or {}
    optional = se.get("optional") or []
    forbidden = se.get("forbidden") or []
    lines.append("### supporting_elements (optional)")
    lines.append("")
    lines.append("Use a subset of these in `supporting_elements_used`:")
    for o in optional:
        lines.append(f"- {o}")
    lines.append("")
    lines.append("### supporting_elements (forbidden)")
    lines.append("")
    lines.append("These MUST stay out of the scene. Confirm absence in `avoided`:")
    for f in forbidden:
        lines.append(f"- {f}")
    lines.append("")

    sc = brief.get("scene_constraints") or {}
    lines.append("### scene_constraints")
    lines.append("")
    lines.append(f"- must_show_product: {sc.get('must_show_product')}")
    lines.append(f"- photo_realism: {sc.get('photo_realism')}")
    lines.append(f"- text_overlay_max_pct: {sc.get('text_overlay_max_pct')}")
    lines.append(f"- safe_zones_locked: {sc.get('safe_zones_locked')}")
    lines.append("")

    examples = brief.get("examples_to_avoid") or []
    if examples:
        lines.append("### examples_to_avoid (cookie-cutter scenes)")
        lines.append("")
        for e in examples:
            lines.append(f"- {e}")
        lines.append("")

    lines.append("### Emission contract — MANDATORY")
    lines.append("")
    lines.append(
        "You MUST emit a `visual_concept` object inside `design` with:"
    )
    lines.append(
        "- `hero_id` — exactly one of the `id`s above (kebab-snake)"
    )
    lines.append(
        "- `scene_description` — 1-3 specific sentences (30-1000 chars)"
        " rendering the chosen hero for THIS particular cell"
    )
    lines.append(
        "- `supporting_elements_used` — subset of optional you actually used"
    )
    lines.append(
        "- `avoided` — subset of forbidden you confirmed you kept out"
    )
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Phase 9.6-05: scene_description anti-AI-directive soft-validator
# Source: /tmp/designer-research-2026-05-08.md (miraflow.ai + promptaa.com).
# ---------------------------------------------------------------------------
import re as _re

# Camera-body / lens markers. We require ANY ONE of:
#   "shot on", "captured on/with", or a known body name (Sony, Canon, ...)
# AND a focal-length marker like "50mm", "35 mm", "85mm".
_RE_CAMERA_BODY = _re.compile(
    r"\b(shot on|captured (?:on|with)|sony|canon|nikon|fuji[a-z]*|leica|hasselblad)\b",
    _re.IGNORECASE,
)
_RE_LENS_FOCAL = _re.compile(r"\b\d{2,3}\s*mm\b", _re.IGNORECASE)

# Aperture (f/X.X or f / X) AND ISO number.
_RE_APERTURE = _re.compile(r"\bf\s*/\s*\d", _re.IGNORECASE)
_RE_ISO = _re.compile(r"\bISO\s*\d+", _re.IGNORECASE)

# Mid-action / imperfection / asymmetry markers.
_RE_MID_ACTION = _re.compile(
    r"\b(mid[- ]action|mid[- ]stride|environmental imperfection|"
    r"slight asymmetry|imperfect|imperfection|asymmetr[a-z]*)\b",
    _re.IGNORECASE,
)

# Negative-aesthetic suffix — "Avoid:" clause with at least one anti-pattern
# keyword. We accept any of a small list since operators may abbreviate.
_RE_AVOID_CLAUSE = _re.compile(r"\bAvoid:\s*", _re.IGNORECASE)
_AVOID_KEYWORDS = (
    "perfect", "flawless", "well-lit", "well lit",
    "gradient overlay", "rounded", "motivational", "beautiful",
)


def validate_scene_description(scene: str) -> list[str]:
    """Phase 9.6-05: soft-validator for anti-AI directives in scene_description.

    Returns a list of warning messages — one per missing directive
    category. Empty list means the scene includes all 4 anti-AI categories.

    Categories:
        1. Camera + lens (e.g. "shot on Sony A7IV with 50mm prime")
        2. Aperture + ISO (e.g. "f/1.4, ISO 400")
        3. Mid-action + imperfection (e.g. "mid-stride, slight asymmetry")
        4. Negative-aesthetic suffix (e.g. "Avoid: perfect, flawless,
           gradient overlay, motivational poster aesthetic.")

    Pure function. Soft gate (warnings only) — caller decides whether to
    log them or block. The design pipeline never raises on missing
    directives during rollout — Phase 9.6-05 is documentation + visibility.
    """
    s = scene or ""
    warnings: list[str] = []

    if not (_RE_CAMERA_BODY.search(s) and _RE_LENS_FOCAL.search(s)):
        warnings.append(
            "missing camera+lens directive (e.g. 'shot on Sony A7IV with "
            "50mm f/1.4 prime')"
        )
    if not (_RE_APERTURE.search(s) and _RE_ISO.search(s)):
        warnings.append(
            "missing aperture+ISO directive (e.g. 'f/1.4, ISO 400, slight "
            "grain')"
        )
    if not _RE_MID_ACTION.search(s):
        warnings.append(
            "missing mid-action / imperfection directive (e.g. "
            "'subject mid-action, environmental imperfection, slight asymmetry')"
        )

    avoid_match = _RE_AVOID_CLAUSE.search(s)
    if not avoid_match:
        warnings.append(
            "missing negative-aesthetic 'Avoid:' suffix (e.g. 'Avoid: perfect, "
            "flawless, well-lit, generic gradient overlays, rounded UI cards, "
            "motivational poster aesthetic.')"
        )
    else:
        # Sanity check: Avoid: clause must mention at least one of the canonical
        # anti-pattern keywords; otherwise it's a stub.
        tail = s[avoid_match.end():].lower()
        if not any(kw in tail for kw in _AVOID_KEYWORDS):
            warnings.append(
                "negative-aesthetic 'Avoid:' clause present but missing "
                f"anti-pattern keywords ({list(_AVOID_KEYWORDS)})"
            )

    return warnings
