"""Shared validation helpers used by build_prompts, build_tasks, and run_tasks."""

from __future__ import annotations

import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

SKILL_DIR = Path(__file__).resolve().parent.parent
SCHEMAS_DIR = SKILL_DIR / "references" / "schemas"

# Mirror of context.schema.json criativos.items.properties.id pattern.
# Defense-in-depth: even if the schema is bypassed, callers can validate.
CRIATIVO_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")


def load_context_schema() -> dict:
    return json.loads((SCHEMAS_DIR / "context.schema.json").read_text())


def validate_context_dict(ctx: dict) -> None:
    """Validate ctx against context.schema.json. Raises ValidationError on miss."""
    Draft202012Validator(load_context_schema()).validate(ctx)


def assert_contained(child: Path, parent: Path, label: str) -> None:
    """Raise ValueError if `child` resolves outside `parent`."""
    child_resolved = child.resolve()
    parent_resolved = parent.resolve()
    try:
        child_resolved.relative_to(parent_resolved)
    except ValueError as e:
        raise ValueError(
            f"{label} resolves outside expected directory "
            f"(got {child_resolved}, must be under {parent_resolved})"
        ) from e


def assert_valid_criativo_id(cid: str, *, label: str = "criativo id") -> None:
    """Raise ValueError if cid contains anything outside the allowed pattern."""
    if not isinstance(cid, str) or not CRIATIVO_ID_RE.match(cid):
        raise ValueError(
            f"{label} {cid!r} invalid — must match {CRIATIVO_ID_RE.pattern}"
        )
