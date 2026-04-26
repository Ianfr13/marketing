"""Trace ID — propagated end-to-end across all phases.

Format: <campaign_slug>-<persona>-<hook>-<framework>-<formato_familia>-<funnel>-<placement>-<unix_ts>
All tokens lowercase, separators '-' (kebab). See spec §5.
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass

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
