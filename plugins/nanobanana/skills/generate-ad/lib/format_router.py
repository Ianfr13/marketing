"""Hook→format-family routing (Phase 9.1, Plan 09.1-01).

The router exists to break the F121-collapse documented in
``.planning/DESIGNER-ARCHITECTURE.md`` §1: every angle of copy (PAS,
before-after, social-proof, us-vs-them, curiosity-gap) deserves an
appropriate format family rather than landing in the same price-drop card.

Design notes:

* The mapping is *static and version-controlled*, not data-driven. Mutation
  goes through PR review and code-search (``HOOK_TO_FORMAT_FAMILY``) so that
  a misrouted angle is debuggable from git history alone.
* Each hook maps to an *ordered* list of candidate format IDs. The first
  candidate that exists in ``references/formats/`` wins. This lets us prefer
  a niche format but degrade gracefully if the catalog drifts.
* Unknown hooks degrade to F121 with a degradation audit-event so that
  silent collapse never recurs unnoticed.
* The audit-event ``format_router_resolved`` carries
  ``{hook, override, resolved_format, source}`` and is written to the
  ``foundation`` log channel (the iniciar/matriz pipeline phase).

Public surface:

* :data:`HOOK_TO_FORMAT_FAMILY` — the table.
* :data:`FALLBACK_FORMAT` — the explicit collapse target.
* :func:`resolve` — pure resolver; returns ``(format_id, source)``.
* :func:`resolve_and_log` — resolver + audit-event emitter.
* :func:`validate_table` — startup-time drift check.
* :func:`derive_formatos_per_hook` — convenience for matriz expansion.
"""
from __future__ import annotations

from pathlib import Path
from typing import Iterable

from .logger import log_event


#: Static hook → ordered format-family candidate list. First existing wins.
#:
#: Hooks are kebab-case canonical strings used in copy_bank cells. New entries
#: must include format IDs that exist under ``references/formats/`` — enforced
#: by :func:`validate_table` at startup and by ``test_table_completeness``.
HOOK_TO_FORMAT_FAMILY: dict[str, list[str]] = {
    "pas":                  ["F151", "F162", "F156"],
    "before-after":         ["F156", "F236", "F151"],
    "social-proof":         ["F131", "F122", "F125"],
    "testimonial":          ["F122", "F131", "F125"],
    "us-vs-them":           ["F135", "F127", "F158"],
    "comparison":           ["F135", "F127", "F158"],
    "curiosity-gap":        ["F361", "F375", "F130"],
    "curiosity-question":   ["F361", "F375", "F130"],
}

#: Explicit fallback target. Used when a hook is unknown or when no candidate
#: in the table exists on disk. Emits a degradation audit-event so collapse is
#: never silent.
FALLBACK_FORMAT: str = "F121"


# Sentinel used by ``iniciar.expand_matriz`` to opt into per-hook routing.
ROUTER_SENTINEL: str = "__router__"


def _format_exists(format_id: str, formats_dir: Path) -> bool:
    """True iff ``references/formats/<format_id>-*.md`` (or .md) exists."""
    matches = list(formats_dir.glob(f"{format_id}-*.md"))
    if not matches:
        matches = list(formats_dir.glob(f"{format_id}.md"))
    return bool(matches)


def validate_table(formats_dir: Path) -> None:
    """Raise ``ValueError`` if any format ID in the table is missing on disk.

    Run at startup of any process that imports this module to surface drift
    immediately. Tests call it directly to enforce CI-time integrity.
    """
    missing: list[tuple[str, str]] = []
    for hook, candidates in HOOK_TO_FORMAT_FAMILY.items():
        for fmt_id in candidates:
            if not _format_exists(fmt_id, formats_dir):
                missing.append((hook, fmt_id))
    if not _format_exists(FALLBACK_FORMAT, formats_dir):
        missing.append(("__fallback__", FALLBACK_FORMAT))
    if missing:
        details = ", ".join(f"{h}→{f}" for h, f in missing)
        raise ValueError(
            f"format_router table drift: missing format files in "
            f"{formats_dir}: {details}"
        )


def resolve(
    hook: str,
    *,
    override: str | None = None,
    formats_dir: Path,
) -> tuple[str, str]:
    """Resolve a hook to a concrete format ID.

    Returns ``(format_id, source)`` where ``source`` is one of:

    * ``"override"`` — caller supplied an explicit format id; table bypassed.
    * ``"router"`` — table lookup found an existing candidate.
    * ``"fallback"`` — hook unknown OR no candidate exists; degraded to
      :data:`FALLBACK_FORMAT`.
    """
    if override is not None:
        return override, "override"
    candidates = HOOK_TO_FORMAT_FAMILY.get(hook)
    if not candidates:
        return FALLBACK_FORMAT, "fallback"
    for fmt_id in candidates:
        if _format_exists(fmt_id, formats_dir):
            return fmt_id, "router"
    return FALLBACK_FORMAT, "fallback"


def resolve_and_log(
    hook: str,
    *,
    override: str | None = None,
    formats_dir: Path,
    ws: Path,
    trace_id: str | None = None,
    phase: str = "foundation",
) -> tuple[str, str]:
    """Resolve and emit a ``format_router_resolved`` audit-event.

    The event payload always includes the four keys
    ``hook``, ``override``, ``resolved_format``, ``source``. The ``override``
    field is ``None`` when the caller did not provide one — never omitted —
    so that downstream JSONL consumers can rely on a stable schema.
    """
    fmt_id, source = resolve(hook, override=override, formats_dir=formats_dir)
    log_event(
        ws,
        phase=phase,
        event="format_router_resolved",
        trace_id=trace_id,
        hook=hook,
        override=override,
        resolved_format=fmt_id,
        source=source,
    )
    return fmt_id, source


def derive_formatos_per_hook(
    hooks: Iterable[str],
    *,
    formats_dir: Path,
    ws: Path | None = None,
    trace_id: str | None = None,
) -> dict[str, str]:
    """Return ``{hook: format_id}`` for the supplied hooks.

    When ``ws`` is provided, emits one ``format_router_resolved`` audit-event
    per hook. Otherwise, no logging is performed (suitable for unit tests
    and pure offline derivation).
    """
    out: dict[str, str] = {}
    for hook in hooks:
        if ws is not None:
            fmt_id, _src = resolve_and_log(
                hook, formats_dir=formats_dir, ws=ws, trace_id=trace_id,
            )
        else:
            fmt_id, _src = resolve(hook, formats_dir=formats_dir)
        out[hook] = fmt_id
    return out
