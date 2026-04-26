"""Regex constants and validators for paths, slugs, IDs.

Centralizes spec §11 conventions so every other module fails the same way
on bad input.
"""
from __future__ import annotations

import re

from .errors import ConventionViolation

CAMPAIGN_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,48}[a-z0-9]$")
# 6 dimensions separated by `_`, each dimension is kebab/digits
CELL_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*(_[a-z0-9][a-z0-9-]*){5}$")
COPY_ID_RE = re.compile(r"^COPY_\d{3,}$")
DESIGN_ID_RE = re.compile(r"^DESIGN_\d{3,}$")
CRIATIVO_ID_RE = re.compile(r"^[FCM]\d{1,3}-v\d+$")
TRACE_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
PIPELINE_VERSION_RE = re.compile(r"^\d+\.\d+(\.\d+)?$")
DAY_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def assert_valid_slug(slug: str) -> None:
    if not isinstance(slug, str) or not CAMPAIGN_SLUG_RE.fullmatch(slug):
        raise ConventionViolation("campaign-slug", str(slug), "must match ^[a-z0-9][a-z0-9-]{2,48}[a-z0-9]$")


def assert_valid_cell_id(cell_id: str) -> None:
    if not isinstance(cell_id, str) or not CELL_ID_RE.fullmatch(cell_id):
        raise ConventionViolation("cell_id", str(cell_id), "snake-of-kebab with exactly 6 dimensions separated by '_'")


def assert_valid_trace_id(trace_id: str) -> None:
    if not isinstance(trace_id, str) or not TRACE_ID_RE.fullmatch(trace_id):
        raise ConventionViolation("trace_id", str(trace_id), "lowercase kebab-case (no underscores, no uppercase)")


def assert_valid_relative_path(path: str) -> None:
    if not isinstance(path, str) or not path:
        raise ConventionViolation("path", str(path), "must be non-empty string")
    if "\x00" in path:
        raise ConventionViolation("path", path, "NUL byte not permitted")
    if path.startswith("/"):
        raise ConventionViolation("path", path, "absolute paths forbidden in pipeline_state")
    if path.startswith("~"):
        raise ConventionViolation("path", path, "home expansion forbidden")
    parts = path.split("/")
    if any(p in (".", "..") for p in parts):
        raise ConventionViolation("path", path, "'.' and '..' segments forbidden")
    if any(p == "" for p in parts):
        raise ConventionViolation("path", path, "empty segment ('//') forbidden")


def assert_valid_pipeline_version(v: str) -> None:
    if not isinstance(v, str) or not PIPELINE_VERSION_RE.fullmatch(v):
        raise ConventionViolation("pipeline_version", str(v), "must match semver-like ^\\d+\\.\\d+(\\.\\d+)?$")
