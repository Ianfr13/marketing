"""Apify actor IDs (LOCKED) + profundidade volume tables + cost estimator.

D5-05 (research-agent.spec.md §5.1): actor IDs are LOCKED in code (not config)
to prevent silent drift between campaigns. Changing an actor requires a PR
that also updates the spec.

Spec §4.6 gives target costs:
  quick    ≈ $3
  standard ≈ $14-15  (CON-budget hard target)
  deep     ≈ $45     (must trip §3.10 reduce-or-confirm)

Spec §4.7 gives the verbatim per-channel volume tables consumed here.

This module is import-side-effect-free: no network, no env reads, no disk I/O.
"""

from __future__ import annotations

import functools
import json
from decimal import Decimal
from pathlib import Path
from types import MappingProxyType
from typing import Any, Final, Literal, Mapping

# ---------------------------------------------------------------------------
# Profundidade type alias
# ---------------------------------------------------------------------------

Profundidade = Literal["quick", "standard", "deep"]

# ---------------------------------------------------------------------------
# LOCKED actor IDs (D5-05 / research-agent.spec.md §5.1)
# ---------------------------------------------------------------------------

_ACTORS_RAW: dict[str, str] = {
    # BUG-1 closure (Phase 8.5-01): "trudax/reddit-scraper" was stale and
    # returned 404 from Apify Marketplace. Replaced with the canonical
    # "-lite" variant validated 2026-05-07 (id oAuCIx3ItNrs2okjQ —
    # SUCCEEDED run gC8VH2zW37gWcClGw).
    "reddit":        "trudax/reddit-scraper-lite",
    "reclame_aqui":  "viralanalyzer/reclameaqui-scraper",
    "youtube":       "streamers/youtube-scraper",
    "tiktok":        "clockworks/tiktok-scraper",
    "instagram":     "apify/instagram-scraper",
    "mercado_livre": "epctex/mercadolibre-scraper",
    "amazon":        "junglee/amazon-reviews-scraper",
    "google_maps":   "compass/google-maps-reviews-scraper",
}

ACTORS: Final[Mapping[str, str]] = MappingProxyType(_ACTORS_RAW)
"""Frozen channel→actor_id mapping. Mutating raises TypeError (D5-05)."""


# ---------------------------------------------------------------------------
# Per-channel rough cost coefficients (USD per leaf unit)
# Calibrated against spec §4.6 cost reference points using §4.7 volumes.
# ---------------------------------------------------------------------------

RATE_USD_PER_UNIT: Final[Mapping[str, Decimal]] = MappingProxyType({
    # channel: cost per leaf unit (post / comment / review / complaint)
    "reddit":        Decimal("0.0005"),  # per post
    "youtube":       Decimal("0.001"),   # per comment
    "tiktok":        Decimal("0.01"),    # per post
    "instagram":     Decimal("0.001"),   # per comment
    "mercado_livre": Decimal("0.0005"),  # per review
    "amazon":        Decimal("0.0005"),  # per review
    "reclame_aqui":  Decimal("0.05"),    # per complaint (§4.1: "ouro caro")
    "google_maps":   Decimal("0.001"),   # per review
})
"""Public, frozen channel→USD-per-leaf-unit rate table.

This is the **only** authoritative source for billing the Apify side of the
research phase. `scripts/research_voice.py` derives the per-call charge as
``RATE_USD_PER_UNIT[channel] × len(items)`` and forwards that value to
``SyncExternalGuard.charge`` — the actor-reported ``run['cost_usd']`` is
treated as advisory only (drift signal). Closes BL-02.
"""

# Back-compat alias for internal callers that still reference the private
# name. Kept intentionally; do not delete without auditing the codebase.
_RATE_USD_PER_UNIT = RATE_USD_PER_UNIT


# ---------------------------------------------------------------------------
# Profundidade volume tables (verbatim research-agent.spec.md §4.7)
# Each leaf channel volume lives in a stable shape so cost_estimate can
# compute total leaf units deterministically.
# ---------------------------------------------------------------------------

_QUICK_VOLUMES: Final[Mapping[str, Mapping[str, int]]] = MappingProxyType({
    "reddit":        MappingProxyType({"subreddits": 2, "posts_per": 100}),
    "youtube":       MappingProxyType({"videos": 5, "comments_per": 100}),
    "mercado_livre": MappingProxyType({"produtos": 10, "reviews_per_produto": 1}),
    "amazon":        MappingProxyType({"produtos": 10, "reviews_per_produto": 1}),
    "reclame_aqui":  MappingProxyType({"concorrentes": 1, "complaints_per": 50}),
})

_STANDARD_VOLUMES: Final[Mapping[str, Mapping[str, int]]] = MappingProxyType({
    "reddit":        MappingProxyType({"subreddits": 4, "posts_per": 200}),
    "youtube":       MappingProxyType({"videos": 20, "comments_per": 200}),
    "tiktok":        MappingProxyType({"posts": 30}),
    "instagram":     MappingProxyType({"perfis": 3, "comments_per": 100}),
    "mercado_livre": MappingProxyType({"produtos": 30, "reviews_per_produto": 10}),
    "amazon":        MappingProxyType({"produtos": 30, "reviews_per_produto": 10}),
    "reclame_aqui":  MappingProxyType({"concorrentes": 4, "complaints_per": 50}),
})

_DEEP_VOLUMES: Final[Mapping[str, Mapping[str, int]]] = MappingProxyType({
    "reddit":        MappingProxyType({"subreddits": 8, "posts_per": 500}),
    "youtube":       MappingProxyType({"videos": 40, "comments_per": 300}),
    "tiktok":        MappingProxyType({"posts": 100}),
    "instagram":     MappingProxyType({"perfis": 30, "comments_per": 100}),
    "mercado_livre": MappingProxyType({"produtos": 100, "reviews_per_produto": 10}),
    "amazon":        MappingProxyType({"produtos": 100, "reviews_per_produto": 10}),
    "reclame_aqui":  MappingProxyType({"concorrentes": 6, "complaints_per": 100}),
    "google_maps":   MappingProxyType({"cidades": 10, "locais_per_cidade": 5, "reviews_per_local": 50}),
})

_VOLUMES_BY_PROFILE: Final[Mapping[str, Mapping[str, Mapping[str, int]]]] = MappingProxyType({
    "quick":    _QUICK_VOLUMES,
    "standard": _STANDARD_VOLUMES,
    "deep":     _DEEP_VOLUMES,
})


def profundidade_volumes(level: str) -> Mapping[str, Mapping[str, int]]:
    """Return per-channel volume table for ``level`` (quick|standard|deep).

    Mirrors research-agent.spec.md §4.7 verbatim. Raises ValueError for
    unknown levels — callers must whitelist via ``Profundidade``.
    """
    if level not in _VOLUMES_BY_PROFILE:
        raise ValueError(
            f"unknown profundidade {level!r}; expected one of "
            f"{sorted(_VOLUMES_BY_PROFILE)}"
        )
    return _VOLUMES_BY_PROFILE[level]


# ---------------------------------------------------------------------------
# Leaf-unit count per channel (to feed cost_estimate)
# ---------------------------------------------------------------------------


def _leaf_units(channel: str, vol: Mapping[str, int]) -> int:
    """Convert a per-channel volume dict into total billable leaf units."""
    if channel == "reddit":
        return int(vol["subreddits"]) * int(vol["posts_per"])
    if channel == "youtube":
        return int(vol["videos"]) * int(vol["comments_per"])
    if channel == "tiktok":
        return int(vol["posts"])
    if channel == "instagram":
        return int(vol["perfis"]) * int(vol["comments_per"])
    if channel in ("mercado_livre", "amazon"):
        return int(vol["produtos"]) * int(vol["reviews_per_produto"])
    if channel == "reclame_aqui":
        return int(vol["concorrentes"]) * int(vol["complaints_per"])
    if channel == "google_maps":
        return (
            int(vol["cidades"])
            * int(vol["locais_per_cidade"])
            * int(vol["reviews_per_local"])
        )
    raise ValueError(f"unknown channel {channel!r}")


# ---------------------------------------------------------------------------
# cost_estimate
# ---------------------------------------------------------------------------


def cost_estimate(profundidade: str, channels: set[str]) -> Decimal:
    """Estimate Apify cost (USD) for ``channels`` at ``profundidade``.

    Uses Decimal end-to-end (no float). Channels not present in the
    profundidade's volume table are silently skipped (a channel may simply
    not be active at that depth — e.g. tiktok at quick).

    Raises ValueError on unknown profundidade or unknown channel name.
    """
    if profundidade not in _VOLUMES_BY_PROFILE:
        raise ValueError(
            f"unknown profundidade {profundidade!r}; expected one of "
            f"{sorted(_VOLUMES_BY_PROFILE)}"
        )
    unknown = channels - set(ACTORS)
    if unknown:
        raise ValueError(f"unknown channels: {sorted(unknown)}")

    table = _VOLUMES_BY_PROFILE[profundidade]
    total = Decimal("0")
    for channel in channels:
        if channel not in table:
            # Channel not configured at this depth (e.g. tiktok at quick).
            continue
        units = _leaf_units(channel, table[channel])
        rate = _RATE_USD_PER_UNIT[channel]
        total += Decimal(units) * rate
    return total


# ---------------------------------------------------------------------------
# build_actor_input — per-canal Apify run_input contract
# (Phase 8.5-01 / closes PESQUISAR-GAPS G8 part 1)
# ---------------------------------------------------------------------------


_SCHEMA_PATH: Final[Path] = (
    Path(__file__).resolve().parents[1]
    / "references"
    / "schemas"
    / "research_actor_input.schema.json"
)


# Per-canal default integer bounds. Briefing values, when present, win.
_DEFAULTS: Final[Mapping[str, Mapping[str, int]]] = MappingProxyType({
    "reddit":       MappingProxyType({"minScore": 1, "maxItems": 200}),
    "youtube":      MappingProxyType({"maxResults": 50}),
    "tiktok":       MappingProxyType({"maxItems": 100}),
    "reclame_aqui": MappingProxyType({"maxItems": 50}),
})


@functools.lru_cache(maxsize=1)
def _validator():
    """Lazy-load the schema and return a Draft202012Validator (cached).

    Local jsonschema import keeps `lib.research_sources` import-side-effect-
    free at module load (D5-05) — the validator is only built on first call
    to `build_actor_input`.
    """
    from jsonschema import Draft202012Validator  # type: ignore[import-not-found]

    schema = json.loads(_SCHEMA_PATH.read_text(encoding="utf-8"))
    return Draft202012Validator(schema)


def _require_non_empty_list(briefing: Mapping[str, Any], key: str) -> list[str]:
    """Pull a non-empty list-of-strings field from briefing or raise."""
    value = briefing.get(key)
    if not isinstance(value, list) or not value:
        raise ValueError(
            f"build_actor_input: briefing missing or empty required field "
            f"{key!r} (must be a non-empty list of strings)"
        )
    if not all(isinstance(s, str) and s for s in value):
        raise ValueError(
            f"build_actor_input: briefing field {key!r} must contain only "
            f"non-empty strings"
        )
    return list(value)


def build_actor_input(canal: str, briefing: Mapping[str, Any]) -> dict[str, Any]:
    """Assemble + validate the Apify run_input dict for ``canal``.

    Uses :data:`ACTORS` to gate ``canal``; raises ``ValueError`` if unknown.
    Pulls per-canal seed fields from ``briefing`` and applies the per-canal
    default integer bounds (overridable via the briefing). The assembled
    dict is then validated against the JSON schema at
    ``references/schemas/research_actor_input.schema.json`` (Draft 2020-12,
    additionalProperties:false everywhere). Any validator failure is
    surfaced as ``ValueError`` carrying the first error path.

    Returned dict is ready to feed::

        client.actor(ACTORS[canal]).call(run_input=build_actor_input(canal, b))

    Closes PESQUISAR-GAPS G8 part 1 (off-topic Reddit dump caused by missing
    subreddit lock + missing searchLanguage filter) and locks the Phase 9
    research surface against generic-query drift.
    """
    if canal not in ACTORS:
        raise ValueError(
            f"build_actor_input: unknown canal {canal!r}; expected one of "
            f"{sorted(ACTORS)}"
        )
    if canal not in _DEFAULTS:
        raise ValueError(
            f"build_actor_input: canal {canal!r} has no input contract yet; "
            f"supported: {sorted(_DEFAULTS)}"
        )

    defaults = _DEFAULTS[canal]
    payload: dict[str, Any]

    if canal == "reddit":
        payload = {
            "searches":       _require_non_empty_list(briefing, "searches"),
            "subreddits":     _require_non_empty_list(briefing, "subreddits"),
            "searchLanguage": "pt",
            "minScore":       int(briefing.get("minScore", defaults["minScore"])),
            "maxItems":       int(briefing.get("maxItems", defaults["maxItems"])),
        }
    elif canal == "youtube":
        payload = {
            "searchQueries": _require_non_empty_list(briefing, "searchQueries"),
            "language":      "pt",
            "maxResults":    int(briefing.get("maxResults", defaults["maxResults"])),
        }
    elif canal == "tiktok":
        payload = {
            "hashtags": _require_non_empty_list(briefing, "hashtags"),
            "maxItems": int(briefing.get("maxItems", defaults["maxItems"])),
        }
    elif canal == "reclame_aqui":
        payload = {
            "companies": _require_non_empty_list(briefing, "companies"),
            "maxItems":  int(briefing.get("maxItems", defaults["maxItems"])),
        }
    else:  # pragma: no cover — guarded by the _DEFAULTS membership check above
        raise ValueError(f"build_actor_input: no branch for canal {canal!r}")

    validator = _validator()
    errors = list(validator.iter_errors({canal: payload}))
    if errors:
        first = errors[0]
        path = "/".join(str(p) for p in first.absolute_path)
        raise ValueError(
            f"build_actor_input: schema validation failed for canal {canal!r} "
            f"at {path or '<root>'}: {first.message}"
        )
    return payload


__all__ = [
    "ACTORS",
    "Profundidade",
    "RATE_USD_PER_UNIT",
    "build_actor_input",
    "cost_estimate",
    "profundidade_volumes",
]
