"""Phase 9.4 Plan 04 — backwards-compat shim for legacy design entries.

Existing design_bank cells (pre-09.4-04 — e.g. omega-3 Phase 9 acceptance run)
were emitted before `visual_concept` became mandatory in design_candidate.schema.json.
The shim auto-backfills a synthesized `visual_concept` from
`format.frontmatter.default_hero` (set by 9.4-03 migration) so:

  - validate_design_external can keep accepting legacy cells without rewriting
    the campaign data
  - prompt_builder cascade still resolves {HERO_SCENE} → default_hero (the
    synthesized scene_description is the same text)
  - operators get visibility via `deprecated_visual_concept_missing` audit
    events on the foundation channel

Scheduled for removal once Phase 9.5 lands and operators have re-emitted
design_bank entries with proper visual_concept (or the omega-3 run is
discarded). Track removal under Phase 9.5+ deferred items.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from .format_loader import Format


#: Minimal scene_description guaranteed to satisfy designer_brief schema's
#: minLength 30 / maxLength 1000 contract for fallback cases.
_FALLBACK_SCENE = (
    "Premium suplemento Douravita centro do frame com soft editorial light, "
    "drop shadow sutil 45 graus, fundo off-white limpo (legacy fallback)."
)


def ensure_visual_concept(
    entry: dict[str, Any],
    *,
    fmt: Format,
    ws: Path | None = None,
    trace_id: str | None = None,
) -> dict[str, Any]:
    """Return a copy of ``entry`` with `visual_concept` filled if missing.

    Idempotent: when ``entry`` already carries a `visual_concept` dict the
    return value is the same shape unmodified.

    When `visual_concept` is missing:
      - synthesizes hero_id="legacy-default" or "default-hero"
      - scene_description = fmt.frontmatter.default_hero or _FALLBACK_SCENE
      - supporting_elements_used = avoided = []
      - emits `deprecated_visual_concept_missing` audit event when ws given

    Does NOT validate the synthesized visual_concept against the schema —
    callers (validate_design_external) run validation post-shim.
    """
    if not isinstance(entry, dict):
        return entry  # caller will surface a different error

    if isinstance(entry.get("visual_concept"), dict):
        return entry  # already present, no-op

    # Build a new dict — DO NOT mutate input (defensive for callers that hold
    # references to the original).
    new_entry = dict(entry)

    fm = fmt.frontmatter or {}
    default_hero_text = fm.get("default_hero")

    if isinstance(default_hero_text, str) and default_hero_text.strip():
        scene = default_hero_text.strip()
        hero_id = "legacy-default"
    else:
        scene = _FALLBACK_SCENE
        hero_id = "default-hero"

    # Schema enforces min 30 chars on scene_description; pad if absurdly short.
    if len(scene) < 30:
        scene = scene + " " + _FALLBACK_SCENE
        scene = scene[:1000]

    new_entry["visual_concept"] = {
        "hero_id": hero_id,
        "scene_description": scene[:1000],
        "supporting_elements_used": [],
        "avoided": [],
    }

    if ws is not None:
        from .logger import log_event

        log_event(
            ws, phase="foundation",
            event="deprecated_visual_concept_missing",
            trace_id=trace_id,
            format_id=fmt.id,
            shim_hero_id=hero_id,
            scheduled_for_removal="Phase 9.5+",
        )

    return new_entry
