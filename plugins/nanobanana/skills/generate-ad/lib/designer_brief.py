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
