"""Phase 9.1: hook→format-family routing tests (Plan 09.1-01).

The router exists to break the F121-collapse: every angle of copy (PAS,
before-after, social-proof, us-vs-them, curiosity-gap) deserves an
appropriate format family rather than landing in the same price-drop card.

Resolution semantics:
- ``override`` argument bypasses the table (returns ``"override"`` source).
- Unknown hook → ``("F121", "fallback")`` plus a degradation audit-event.
- Known hook → first-existing candidate from ordered family list.

Tests below also assert *table completeness*: every format ID listed in
``HOOK_TO_FORMAT_FAMILY`` must exist under ``references/formats/`` at the
moment of import-time validation. Drift between the table and the catalog
is a hard failure.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from lib import format_router
from lib.format_router import (
    FALLBACK_FORMAT,
    HOOK_TO_FORMAT_FAMILY,
    derive_formatos_per_hook,
    resolve,
    resolve_and_log,
    validate_table,
)


SKILL_ROOT = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILL_ROOT / "references" / "formats"


# ---------------------------------------------------------------------------
# Task 1 — table + resolver
# ---------------------------------------------------------------------------


def test_table_completeness_every_listed_id_exists() -> None:
    """All format IDs declared in HOOK_TO_FORMAT_FAMILY must exist on disk."""
    validate_table(FORMATS_DIR)  # raises ValueError on drift


def test_table_covers_minimum_canonical_hooks() -> None:
    required = {
        "pas",
        "before-after",
        "social-proof",
        "testimonial",
        "us-vs-them",
        "comparison",
        "curiosity-gap",
        "curiosity-question",
    }
    missing = required - set(HOOK_TO_FORMAT_FAMILY.keys())
    assert not missing, f"router missing canonical hooks: {sorted(missing)}"


def test_resolve_returns_first_existing_candidate_for_pas() -> None:
    fmt_id, source = resolve("pas", formats_dir=FORMATS_DIR)
    assert source == "router"
    assert fmt_id in HOOK_TO_FORMAT_FAMILY["pas"]
    # First candidate exists, so deterministic on first.
    assert fmt_id == HOOK_TO_FORMAT_FAMILY["pas"][0]


def test_resolve_returns_distinct_formats_for_distinct_hooks() -> None:
    """Anti-F121-collapse: 5 different hooks must yield ≥4 distinct formats."""
    hooks = ["pas", "before-after", "social-proof", "us-vs-them", "curiosity-gap"]
    resolved = {h: resolve(h, formats_dir=FORMATS_DIR)[0] for h in hooks}
    assert len(set(resolved.values())) >= 4, (
        f"router collapsed multiple hooks to same format: {resolved}"
    )
    # Crucially, none should be F121 (the legacy collapse target).
    assert FALLBACK_FORMAT not in resolved.values(), (
        f"router resolved a known hook to fallback: {resolved}"
    )


def test_resolve_override_bypasses_table() -> None:
    fmt_id, source = resolve(
        "pas", override="F999", formats_dir=FORMATS_DIR
    )
    assert (fmt_id, source) == ("F999", "override")


def test_resolve_unknown_hook_falls_back_to_F121() -> None:
    fmt_id, source = resolve("nonexistent-hook", formats_dir=FORMATS_DIR)
    assert (fmt_id, source) == (FALLBACK_FORMAT, "fallback")


def test_resolve_returns_two_tuple_with_known_source_values() -> None:
    """source ∈ {'override','router','fallback'} — public contract."""
    valid = {"override", "router", "fallback"}
    for hook in ["pas", "before-after"]:
        _, source = resolve(hook, formats_dir=FORMATS_DIR)
        assert source in valid
    _, src_override = resolve("pas", override="F121", formats_dir=FORMATS_DIR)
    _, src_fallback = resolve("nope", formats_dir=FORMATS_DIR)
    assert src_override == "override"
    assert src_fallback == "fallback"


# ---------------------------------------------------------------------------
# Task 2 — audit-event emission via resolve_and_log
# ---------------------------------------------------------------------------


def _read_router_log(ws: Path) -> list[dict]:
    """Read merged foundation.jsonl from workspace .log/."""
    from lib.logger import merge

    merge(ws, phase="foundation")
    log_path = ws / ".log" / "foundation.jsonl"
    if not log_path.exists():
        return []
    return [
        json.loads(line)
        for line in log_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def test_resolve_and_log_emits_audit_event_router_path(workspace: Path) -> None:
    fmt_id, source = resolve_and_log(
        "pas", formats_dir=FORMATS_DIR, ws=workspace, trace_id="t1"
    )
    assert source == "router"
    events = [e for e in _read_router_log(workspace)
              if e.get("event") == "format_router_resolved"]
    assert len(events) == 1
    e = events[0]
    assert e["hook"] == "pas"
    assert e["resolved_format"] == fmt_id
    assert e["source"] == "router"
    assert e["override"] is None


def test_resolve_and_log_emits_audit_event_override_path(workspace: Path) -> None:
    resolve_and_log(
        "pas", override="F555", formats_dir=FORMATS_DIR,
        ws=workspace, trace_id="t2",
    )
    events = [e for e in _read_router_log(workspace)
              if e.get("event") == "format_router_resolved"]
    assert len(events) == 1
    assert events[0]["override"] == "F555"
    assert events[0]["source"] == "override"


def test_resolve_and_log_emits_audit_event_fallback_path(workspace: Path) -> None:
    resolve_and_log(
        "nonexistent-hook", formats_dir=FORMATS_DIR,
        ws=workspace, trace_id="t3",
    )
    events = [e for e in _read_router_log(workspace)
              if e.get("event") == "format_router_resolved"]
    assert len(events) == 1
    assert events[0]["source"] == "fallback"
    assert events[0]["resolved_format"] == FALLBACK_FORMAT


# ---------------------------------------------------------------------------
# Task 3 — derive_formatos_per_hook + iniciar integration
# ---------------------------------------------------------------------------


def test_derive_formatos_per_hook_returns_distinct_for_canonical_angles() -> None:
    hooks = ["pas", "before-after", "social-proof", "us-vs-them", "curiosity-gap"]
    out = derive_formatos_per_hook(hooks, formats_dir=FORMATS_DIR)
    assert set(out.keys()) == set(hooks)
    assert len(set(out.values())) >= 4
    assert FALLBACK_FORMAT not in out.values()


def test_expand_matriz_with_router_sentinel_produces_hook_specific_formats() -> None:
    """Sentinel formatos_familia=['__router__'] triggers per-hook routing.

    Each cell's formato_familia becomes the lowercased router-derived format
    id (e.g. F151 → 'f151') so MATRIZ_CELL_ID_RE accepts it. The router
    output (uppercase F-id) is preserved on the cell as ``formato_router``
    for downstream consumers (build_design.py etc.).
    """
    from lib.iniciar import expand_matriz

    cells = expand_matriz(
        personas=["p1"],
        hooks=["pas", "before-after", "social-proof"],
        frameworks=["aida"],
        formatos_familia=["__router__"],
        placements=["ig-feed"],
    )
    assert len(cells) == 3
    formato_router_values = {c.get("formato_router") for c in cells}
    # Distinct routing — proves no F121 collapse.
    assert len(formato_router_values) >= 2, (
        f"router collapsed multiple hooks: {formato_router_values}"
    )
    assert FALLBACK_FORMAT not in formato_router_values
    # formato_familia (lowercased) must satisfy cell-id regex
    for c in cells:
        assert c["formato_familia"].islower() or c["formato_familia"].isdigit() or "-" in c["formato_familia"]


def test_expand_matriz_explicit_formatos_keeps_override_behavior() -> None:
    """Operator-provided formatos_familia list must NOT be overridden by router."""
    from lib.iniciar import expand_matriz

    cells = expand_matriz(
        personas=["p1"],
        hooks=["pas", "before-after"],
        frameworks=["aida"],
        formatos_familia=["f121", "f122"],
        placements=["ig-feed"],
    )
    formatos = {c["formato_familia"] for c in cells}
    assert formatos == {"f121", "f122"}
