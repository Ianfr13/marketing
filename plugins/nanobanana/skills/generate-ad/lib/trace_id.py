"""Trace ID — propagated end-to-end across all phases.

Format: <campaign_slug>-<persona>-<hook>-<framework>-<formato_familia>-<funnel>-<placement>-<unix_ts>
All tokens lowercase, separators '-' (kebab). See spec §5.
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path

from .conventions import (
    TRACE_ID_RE,
    assert_valid_slug,
    assert_valid_trace_id,
)
from .errors import ConventionViolation


def _normalize_token(token: str) -> str:
    """Lowercase + replace underscores with hyphens.

    Spec §5: tokens like 'P1', 'PAS', 'ig_feed' become 'p1', 'pas', 'ig-feed'.
    """
    if not isinstance(token, str) or not token:
        raise ConventionViolation("trace_id_token", str(token), "non-empty string required")
    out = token.lower().replace("_", "-")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", out):
        raise ConventionViolation("trace_id_token", token, f"normalized {out!r} not kebab-case")
    return out


@dataclass(frozen=True)
class TraceID:
    campaign_slug: str
    persona: str
    hook: str
    framework: str
    formato_familia: str
    funnel: str
    placement: str
    unix_ts: int

    @classmethod
    def from_cell(
        cls,
        campaign_slug: str,
        persona: str,
        hook: str,
        framework: str,
        formato_familia: str,
        funnel: str,
        placement: str,
        unix_ts: int,
    ) -> "TraceID":
        assert_valid_slug(campaign_slug)
        if not isinstance(unix_ts, int) or unix_ts < 0:
            raise ConventionViolation("unix_ts", str(unix_ts), "non-negative int required")
        return cls(
            campaign_slug=campaign_slug,
            persona=_normalize_token(persona),
            hook=_normalize_token(hook),
            framework=_normalize_token(framework),
            formato_familia=_normalize_token(formato_familia),
            funnel=_normalize_token(funnel),
            placement=_normalize_token(placement),
            unix_ts=unix_ts,
        )

    @classmethod
    def parse(cls, raw: str) -> "TraceID":
        assert_valid_trace_id(raw)
        # Last segment is unix_ts; rest of segments depend on slug containing hyphens.
        # We parse from right: ts is the last hyphen-segment of all-digits.
        m = re.fullmatch(r"(?P<rest>.+)-(?P<ts>\d+)", raw)
        if not m:
            raise ConventionViolation("trace_id", raw, "missing trailing -<unix_ts>")
        rest = m.group("rest")
        ts = int(m.group("ts"))
        # Last 6 hyphen-segments of rest are the 6 dimensions.
        # campaign_slug may itself contain hyphens, so peel from the right.
        segments = rest.split("-")
        if len(segments) < 7:
            raise ConventionViolation("trace_id", raw, "fewer than 7 segments before unix_ts")
        # Greedy: dimensions are kebab, may contain hyphens too. The 6-dimension assumption
        # at construction is the contract; on parse, we treat last 6 single-hyphen tokens as
        # dimensions and the prefix as slug.
        placement = segments[-1]
        funnel = segments[-2]
        formato_familia = segments[-3]
        framework = segments[-4]
        hook = segments[-5]
        persona = segments[-6]
        slug = "-".join(segments[:-6])
        return cls(
            campaign_slug=slug,
            persona=persona, hook=hook, framework=framework,
            formato_familia=formato_familia, funnel=funnel, placement=placement,
            unix_ts=ts,
        )

    def __str__(self) -> str:
        return "-".join([
            self.campaign_slug,
            self.persona, self.hook, self.framework,
            self.formato_familia, self.funnel, self.placement,
            str(self.unix_ts),
        ])

    def short(self) -> str:
        return hashlib.sha256(str(self).encode("utf-8")).hexdigest()[:8]


# ---------------------------------------------------------------------------
# resolve_default — Phase 8.3 / WIRING_GAP-7 closure
#
# Single source of truth for orchestrator-script `--trace-id` defaults.
# Pattern: argparse default=None → main() calls resolve_default(ws, "<tag>")
# post-parse. Returns `<trace_id_root>-<phase>` when readable, legacy literal
# otherwise. Never raises (except on invalid phase tag — programmer error).
# ---------------------------------------------------------------------------


_ALLOWED_PHASES: frozenset[str] = frozenset({
    "research", "copy", "design", "build",
    "generate", "validate", "validar", "iniciar",
})

# Legacy fallback strings — MUST match historical literals so workspaces
# without `trace_id_root` (legacy or pre-bootstrap) keep their existing
# log-event trace_id values byte-for-byte.
_LEGACY_FALLBACK: dict[str, str] = {
    "research": "research-orchestrator",
    "copy":     "copy-orchestrator",
    "design":   "design-orchestrator",
    "build":    "build-orchestrator",
    "generate": "gerar-orchestrator",      # run_tasks.py uses Portuguese "gerar"
    "validate": "validate-orchestrator",
    "validar":  "validar-orchestrator",    # validate_banks.py:DEFAULT_TRACE_ID
    "iniciar":  "iniciar-orchestrator",
}


def resolve_default(workspace: Path, phase: str) -> str:
    """Resolve the default trace_id for an orchestrator script.

    Returns ``f"{trace_id_root}-{phase}"`` when the workspace's
    ``pipeline_state.json`` is readable and carries a non-empty
    ``trace_id_root`` string. Otherwise returns the legacy literal
    ``_LEGACY_FALLBACK[phase]``.

    This function NEVER raises on I/O / state errors — it swallows every
    exception from :meth:`PipelineState.read` and falls back silently. Callers
    decide whether to surface the degraded state via audit events
    (e.g. ``log_event(event="trace_id_default_fallback", ...)``).

    Args:
        workspace: pathlib.Path pointing to the workspace directory.
        phase: short tag, MUST be one of ``_ALLOWED_PHASES``.

    Raises:
        ValueError: if ``phase`` is not one of the canonical short tags
            (programmer error — caught at script boot time).
    """
    if phase not in _ALLOWED_PHASES:
        raise ValueError(
            f"unknown phase tag: {phase!r}; "
            f"expected one of {sorted(_ALLOWED_PHASES)}"
        )
    legacy = _LEGACY_FALLBACK[phase]
    # Local import avoids a hard cycle: pipeline_state.py imports from
    # conventions.py which trace_id.py also depends on.
    try:
        from .pipeline_state import PipelineState  # noqa: WPS433
        state = PipelineState.read(workspace).data
    except Exception:  # noqa: BLE001 — corrupt/missing/version-mismatch must not crash
        return legacy
    root = state.get("trace_id_root")
    if not isinstance(root, str) or not root:
        return legacy
    return f"{root}-{phase}"
