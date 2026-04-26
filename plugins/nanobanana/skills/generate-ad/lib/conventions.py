"""Regex constants and validators for paths, slugs, IDs.

Centralizes spec §11 conventions so every other module fails the same way
on bad input.
"""
from __future__ import annotations

import re
from datetime import datetime, timezone

from .errors import ConventionViolation

def now_iso() -> str:
    """ISO 8601 UTC with millisecond precision (shared helper)."""
    now = datetime.now(timezone.utc)
    return now.strftime("%Y-%m-%dT%H:%M:%S.") + f"{now.microsecond // 1000:03d}Z"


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


# ---------------------------------------------------------------------------
# Pipeline phase-key namespace
# ---------------------------------------------------------------------------
# There are two parallel, intentionally different namespaces:
#
# 1. pipeline_state phase keys (this module) — lifecycle states written to
#    pipeline_state.json.  Keys follow the pattern phase_N[a|b]_<name>.
#    Used as the `phase` argument to external_guard.charge().
#
# 2. logger phase topics (lib/metrics.py PHASES) — event channels passed
#    as `phase=` to log_event().  Short names such as "research",
#    "copy_build", "generation", "foundation", etc.
#
# Do NOT mix the two.  See lib/README.md for the full namespace separation.
# ---------------------------------------------------------------------------

PIPELINE_PHASE_KEYS: frozenset[str] = frozenset({
    "phase_1_research",
    "phase_2_briefing",
    "phase_3_matriz",
    "phase_3a_copy",
    "phase_3b_design",
    "phase_4_validate",
    "phase_5_generate",
})


def assert_valid_pipeline_phase(phase: str) -> None:
    """Validate a pipeline_state phase key (NOT a logger topic).

    pipeline_state phase keys: phase_1_research, phase_3a_copy, ... (lifecycle)
    logger phase topics:        research, copy_build, generation, ... (event channel)
    See lib/README.md for the namespace separation.
    """
    if not isinstance(phase, str) or phase not in PIPELINE_PHASE_KEYS:
        raise ConventionViolation("pipeline_phase", str(phase),
                                  f"must be one of {sorted(PIPELINE_PHASE_KEYS)}")


LOG_PHASES: frozenset[str] = frozenset({
    "research",
    "copy_build",
    "design_build",
    "prompt_build",
    "generation",
    "foundation",
})


def assert_valid_log_phase(phase: str) -> None:
    """Validate a logger phase topic. NOT a pipeline_state phase key.

    Logger phases are .jsonl topic channels (.log/research.jsonl, .log/copy-build.jsonl, ...).
    Pipeline_state phase keys are lifecycle states (phase_1_research, phase_3a_copy, ...).
    See PIPELINE_PHASE_KEYS for the latter.
    """
    if not isinstance(phase, str) or phase not in LOG_PHASES:
        raise ConventionViolation("log_phase", str(phase),
                                  f"must be one of {sorted(LOG_PHASES)}")
