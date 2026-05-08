"""Phase 9.1 integration smoke: anti-F121-collapse end-to-end.

This smoke joins the format_router output with the format_loader to prove
that 5 distinct copy angles produce 5 loadable, distinct format files —
the original Phase 9 evidence (workspace/2026-05-07/omega-3/design_bank/
cell_F121_*.yaml) showed all five angles collapsed to F121. We now insist
on cardinality ≥ 4 distinct formats and zero F121 occurrences.
"""
from __future__ import annotations

from pathlib import Path

from lib.format_loader import load_format
from lib.format_router import (
    FALLBACK_FORMAT,
    derive_formatos_per_hook,
    resolve,
)


SKILL_ROOT = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILL_ROOT / "references" / "formats"


CANONICAL_FIVE_HOOKS = [
    "pas",
    "before-after",
    "social-proof",
    "us-vs-them",
    "curiosity-gap",
]


def test_smoke_five_angles_route_to_distinct_loadable_formats() -> None:
    """End-to-end: hook → router → format file actually loads."""
    derived = derive_formatos_per_hook(
        CANONICAL_FIVE_HOOKS, formats_dir=FORMATS_DIR
    )
    assert set(derived.keys()) == set(CANONICAL_FIVE_HOOKS)

    # Anti-collapse property: at least 4 distinct destinations.
    distinct = set(derived.values())
    assert len(distinct) >= 4, (
        f"router collapsed multiple angles to same format: {derived}"
    )
    assert FALLBACK_FORMAT not in distinct, (
        f"a known angle degraded to fallback {FALLBACK_FORMAT}: {derived}"
    )

    # Each derived id must actually load via format_loader (no 404).
    for hook, fmt_id in derived.items():
        fmt = load_format(fmt_id, formats_dir=FORMATS_DIR)
        assert fmt.id  # frontmatter id present
        assert fmt.frontmatter.get("aspect_ratios"), (
            f"{hook}→{fmt_id}: format frontmatter missing aspect_ratios"
        )


def test_smoke_resolve_round_trip_matches_load_format() -> None:
    """resolve() output must always be loadable (or be the explicit fallback)."""
    for hook in CANONICAL_FIVE_HOOKS:
        fmt_id, source = resolve(hook, formats_dir=FORMATS_DIR)
        assert source in {"router", "fallback"}
        # Loadable on disk.
        fmt = load_format(fmt_id, formats_dir=FORMATS_DIR)
        assert fmt.id
