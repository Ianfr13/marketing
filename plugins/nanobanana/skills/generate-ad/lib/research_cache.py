"""Cache global manager for `references/research_global/<slug>.yaml` (D5-13/D5-14).

This module is the SOLE writer for the global research cache directory. Every
save() runs FOUR gates (slug → cache_safe → schema → atomic write); every
load() additionally enforces a trust-root containment check that rejects
symlinks escaping `RESEARCH_GLOBAL_DIR` (D-041 reused from format_loader).

D5-13 — Hard gates on save():
  1. `assert_valid_slug(slug)` (campaign-slug regex)
  2. `data["cache_safe"] is True` (literal True, not truthy — protects from
     accidental coercion of `1`/`"true"`)
  3. JSON-Schema validation against research_global.schema.json BEFORE any
     disk touch; partial files are impossible
  4. `pipeline_version` mismatch invalidates is_valid() silently

D5-14 — Silent vencimento on read:
  is_valid() returns False when `cache_validade < today` with NO log/warn —
  the operator never learns the cache expired; the agent simply re-runs
  research. Cache is an internal implementation detail.

Symlink trust-root (D-041):
  load() resolves the path via .resolve() and confirms it stays inside
  `RESEARCH_GLOBAL_DIR`. A symlink pointing outside raises CacheTrustViolation
  (a FoundationError subclass) — same pattern Phase 4 format_loader uses.
"""

from __future__ import annotations

import functools
import json
from datetime import date
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

from .atomic import atomic_write_text
from .conventions import assert_valid_slug
from .errors import FoundationError


# ---------------------------------------------------------------------------
# Locations (computed once at import; tests monkeypatch these to tmp_path).
# ---------------------------------------------------------------------------

SKILL_ROOT: Path = Path(__file__).resolve().parents[1]
RESEARCH_GLOBAL_DIR: Path = SKILL_ROOT / "references" / "research_global"
SCHEMA_PATH: Path = SKILL_ROOT / "references" / "schemas" / "research_global.schema.json"

# Bump only when voz_cliente / research_global schema changes shape in a way
# that older cached entries can no longer satisfy. is_valid() checks equality.
PIPELINE_VERSION_CURRENT: str = "1.0"


# ---------------------------------------------------------------------------
# Exceptions
# ---------------------------------------------------------------------------


class CacheUnsafe(FoundationError):
    """Raised by save() when `cache_safe is not True` (D5-13 gate 2)."""


class CacheVencido(FoundationError):
    """Raised by load() when cache is missing, expired, or version-mismatched.

    Carries the same semantic as 'cache miss' from the agent's perspective:
    research must run fresh.
    """


class CacheCorrupted(FoundationError):
    """Raised when the YAML file is unparseable or its root is not a mapping."""


class CacheTrustViolation(FoundationError):
    """Raised when a path under RESEARCH_GLOBAL_DIR resolves outside the trust
    root — e.g. a symlink pointing to /etc/passwd or to another git worktree.
    """


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _cache_path(slug: str) -> Path:
    """Validate slug and return the canonical cache file path."""
    assert_valid_slug(slug)
    return RESEARCH_GLOBAL_DIR / f"{slug}.yaml"


def _resolve_under_trust(p: Path) -> Path:
    """Resolve `p` and assert it stays inside RESEARCH_GLOBAL_DIR.

    The trust root itself is .resolve()'d so symlinked cache directories
    (e.g. RESEARCH_GLOBAL_DIR is itself a symlink to a real path) work as
    long as the resolved file stays under the resolved trust root.
    """
    trust = RESEARCH_GLOBAL_DIR.resolve()
    rp = p.resolve()
    try:
        rp.relative_to(trust)
    except ValueError as e:
        raise CacheTrustViolation(
            f"path {p} resolves to {rp} which escapes trust root {trust}"
        ) from e
    return rp


@functools.lru_cache(maxsize=8)
def _load_schema_for(path_str: str, mtime_ns: int) -> dict[str, Any]:
    """Memoised schema load, keyed on (resolved path, mtime).

    Tests that monkeypatch SCHEMA_PATH still hit fresh disk on the first
    call after the patch (different path key). When the file on disk
    changes, the new mtime invalidates the cache transparently.
    """
    return json.loads(Path(path_str).read_text(encoding="utf-8"))


def _load_schema() -> dict[str, Any]:
    """Return the research_global JSON Schema, memoised by (path, mtime).

    WR-05: previously re-read the file on every save() — under the test
    suite this fired hundreds of times. The lru_cache key on resolved
    path + mtime preserves the monkeypatch-friendly behaviour while
    eliminating the redundant disk IO + JSON parse cost.
    """
    p = SCHEMA_PATH
    try:
        mtime_ns = p.stat().st_mtime_ns
    except OSError:
        # Fall back to fresh read if stat fails (preserves prior semantics).
        return json.loads(p.read_text(encoding="utf-8"))
    return _load_schema_for(str(p.resolve()), mtime_ns)


def _parse_yaml_strict(text: str) -> dict[str, Any]:
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as e:
        raise CacheCorrupted(f"invalid YAML: {e}") from e
    if not isinstance(data, dict):
        raise CacheCorrupted("cache root must be a YAML mapping")
    return data


def _coerce_validade(value: Any) -> date | None:
    """Best-effort parse of cache_validade. Returns None on bad input."""
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError:
            return None
    return None


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def is_valid(slug: str) -> bool:
    """Return True iff `<slug>.yaml` exists, parses, has the current
    pipeline_version, and `cache_validade >= today`.

    Silent failure mode (D5-14): never raises, never logs. A vencido or
    version-mismatched cache is indistinguishable from a cache miss.
    """
    try:
        p = _cache_path(slug)
    except FoundationError:
        return False
    if not p.exists():
        return False
    try:
        rp = _resolve_under_trust(p)
    except CacheTrustViolation:
        return False
    try:
        data = _parse_yaml_strict(rp.read_text(encoding="utf-8"))
    except CacheCorrupted:
        return False
    v_date = _coerce_validade(data.get("cache_validade"))
    if v_date is None or v_date < date.today():
        return False
    if data.get("pipeline_version") != PIPELINE_VERSION_CURRENT:
        return False
    return True


def load(slug: str) -> dict[str, Any]:
    """Read `<slug>.yaml` and return its parsed dict.

    Raises:
      CacheVencido: file missing, expired, or pipeline_version mismatch.
      CacheTrustViolation: path resolves outside RESEARCH_GLOBAL_DIR.
      CacheCorrupted: YAML unparseable or non-mapping root.
    """
    p = _cache_path(slug)
    if not p.exists():
        raise CacheVencido(f"no cache for slug {slug!r}")
    rp = _resolve_under_trust(p)  # raises CacheTrustViolation if escape
    data = _parse_yaml_strict(rp.read_text(encoding="utf-8"))
    if not is_valid(slug):
        raise CacheVencido(
            f"cache for {slug!r} vencido or pipeline_version mismatch"
        )
    return data


def save(slug: str, data: dict[str, Any]) -> Path:
    """Persist `data` to `<slug>.yaml`, enforcing all four D5-13 gates.

    Order is deliberate: cheaper gates run first so we fail fast and never
    touch disk on bad input.

    Raises:
      ConventionViolation: slug fails CAMPAIGN_SLUG_RE.
      CacheUnsafe: `data['cache_safe'] is not True` (literal True only).
      jsonschema.ValidationError: schema rejects payload.
    """
    # Gate 1: slug
    assert_valid_slug(slug)
    # Gate 2: cache_safe MUST be exactly True (D5-13). `is True` not truthy —
    # `1`, `"true"`, etc. are rejected to make accidental coercion impossible.
    if data.get("cache_safe") is not True:
        raise CacheUnsafe(
            f"refuse to save {slug!r}: cache_safe must be literal True, "
            f"got {data.get('cache_safe')!r}"
        )
    # Gate 3: schema validation BEFORE any disk touch — partial files impossible.
    schema = _load_schema()
    Draft202012Validator(schema).validate(data)
    # Gate 4: atomic write under trust root.
    p = _cache_path(slug)
    atomic_write_text(p, yaml.safe_dump(data, allow_unicode=True, sort_keys=False))
    return p
