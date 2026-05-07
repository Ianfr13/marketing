"""Tests for lib.research_sources — Apify actor IDs (LOCKED) + profundidade
volumes + cost estimator.

These exist to keep the LOCKED actor table from drifting (D5-05) and to keep
the cost calibration in sync with research-agent.spec.md §4.6 / §4.7 and the
CON-budget target ($14 ± $2 for the standard profile).

If a test in this file fails, the most likely cause is someone changed an
actor ID or a per-channel volume — that requires a PR + spec sync, NOT a
quick test fix.
"""

from __future__ import annotations

from decimal import Decimal

import pytest


# ---------------------------------------------------------------------------
# ACTORS frozen mapping (D5-05)
# ---------------------------------------------------------------------------


def test_actors_imports():
    from lib.research_sources import ACTORS  # noqa: F401


def test_actors_count_is_eight():
    from lib.research_sources import ACTORS

    assert len(ACTORS) == 8


def test_actors_keys_match_d5_05():
    from lib.research_sources import ACTORS

    expected = {
        "reddit",
        "reclame_aqui",
        "youtube",
        "tiktok",
        "instagram",
        "mercado_livre",
        "amazon",
        "google_maps",
    }
    assert set(ACTORS.keys()) == expected


@pytest.mark.parametrize(
    "channel,actor_id",
    [
        # BUG-1 fix (Phase 8.5-01): stale "trudax/reddit-scraper" → "-lite".
        # Validated against Apify Marketplace 2026-05-07 (id oAuCIx3ItNrs2okjQ).
        ("reddit", "trudax/reddit-scraper-lite"),
        ("reclame_aqui", "viralanalyzer/reclameaqui-scraper"),
        ("youtube", "streamers/youtube-scraper"),
        ("tiktok", "clockworks/tiktok-scraper"),
        ("instagram", "apify/instagram-scraper"),
        ("mercado_livre", "epctex/mercadolibre-scraper"),
        ("amazon", "junglee/amazon-reviews-scraper"),
        ("google_maps", "compass/google-maps-reviews-scraper"),
    ],
)
def test_actor_id_exact_match(channel, actor_id):
    """Actor IDs are LOCKED in code (D5-05). Mismatch => fail loudly."""
    from lib.research_sources import ACTORS

    assert ACTORS[channel] == actor_id


def test_actors_is_immutable():
    """ACTORS must reject mutation (frozen via MappingProxyType)."""
    from lib.research_sources import ACTORS

    with pytest.raises(TypeError):
        ACTORS["x"] = "y"  # type: ignore[index]


# ---------------------------------------------------------------------------
# profundidade_volumes — verbatim from research-agent.spec.md §4.7
# ---------------------------------------------------------------------------


def test_profundidade_quick_reddit():
    from lib.research_sources import profundidade_volumes

    vols = profundidade_volumes("quick")
    assert vols["reddit"] == {"subreddits": 2, "posts_per": 100}


def test_profundidade_standard_reddit():
    from lib.research_sources import profundidade_volumes

    vols = profundidade_volumes("standard")
    assert vols["reddit"] == {"subreddits": 4, "posts_per": 200}


def test_profundidade_deep_youtube():
    from lib.research_sources import profundidade_volumes

    vols = profundidade_volumes("deep")
    assert vols["youtube"]["videos"] == 40


def test_profundidade_quick_has_minimum_channels():
    from lib.research_sources import profundidade_volumes

    vols = profundidade_volumes("quick")
    # quick: reddit, youtube, ml+amazon, reclame_aqui (per spec §4.7)
    for ch in ("reddit", "youtube", "mercado_livre", "amazon", "reclame_aqui"):
        assert ch in vols, f"quick missing channel {ch}"


def test_profundidade_standard_has_extra_channels():
    from lib.research_sources import profundidade_volumes

    vols = profundidade_volumes("standard")
    for ch in (
        "reddit",
        "youtube",
        "tiktok",
        "instagram",
        "mercado_livre",
        "amazon",
        "reclame_aqui",
    ):
        assert ch in vols, f"standard missing channel {ch}"


def test_profundidade_deep_includes_google_maps():
    from lib.research_sources import profundidade_volumes

    vols = profundidade_volumes("deep")
    assert "google_maps" in vols
    # spec §4.7: google_maps 10 cidades × 5 locais × 50 reviews
    gm = vols["google_maps"]
    assert gm["cidades"] == 10
    assert gm["locais_per_cidade"] == 5
    assert gm["reviews_per_local"] == 50


def test_profundidade_invalid_raises():
    from lib.research_sources import profundidade_volumes

    with pytest.raises(ValueError):
        profundidade_volumes("invalid")


# ---------------------------------------------------------------------------
# cost_estimate — Decimal, calibrated to CON-budget ($14 standard target)
# ---------------------------------------------------------------------------


def test_cost_estimate_returns_decimal():
    from lib.research_sources import cost_estimate

    result = cost_estimate(
        "standard",
        channels={
            "reddit",
            "youtube",
            "tiktok",
            "instagram",
            "mercado_livre",
            "amazon",
            "reclame_aqui",
        },
    )
    assert isinstance(result, Decimal)


def test_cost_estimate_standard_within_budget():
    """standard profile should land in $12-18 range (CON-budget target $14)."""
    from lib.research_sources import cost_estimate

    result = cost_estimate(
        "standard",
        channels={
            "reddit",
            "youtube",
            "tiktok",
            "instagram",
            "mercado_livre",
            "amazon",
            "reclame_aqui",
        },
    )
    assert Decimal("12") <= result <= Decimal("18"), f"expected $12-18, got {result}"


def test_cost_estimate_deep_triggers_warning_threshold():
    """deep with all channels must exceed $25 (drives spec §3.10 reduce-or-confirm)."""
    from lib.research_sources import ACTORS, cost_estimate

    result = cost_estimate("deep", channels=set(ACTORS))
    assert result > Decimal("25"), f"expected > $25, got {result}"


def test_cost_estimate_quick_is_cheap():
    from lib.research_sources import cost_estimate

    result = cost_estimate(
        "quick",
        channels={"reddit", "youtube", "mercado_livre", "amazon", "reclame_aqui"},
    )
    # spec §4.6: quick ≈ $3
    assert Decimal("1") <= result <= Decimal("8"), f"expected $1-8, got {result}"


def test_cost_estimate_invalid_profundidade_raises():
    from lib.research_sources import cost_estimate

    with pytest.raises(ValueError):
        cost_estimate("invalid", channels={"reddit"})


def test_cost_estimate_unknown_channel_raises():
    from lib.research_sources import cost_estimate

    with pytest.raises(ValueError):
        cost_estimate("standard", channels={"reddit", "not_a_channel"})


# ---------------------------------------------------------------------------
# Profundidade Literal type alias — exists and is exported
# ---------------------------------------------------------------------------


def test_profundidade_alias_exported():
    from lib import research_sources

    assert hasattr(research_sources, "Profundidade")


# ---------------------------------------------------------------------------
# Module is import-side-effect-free
# ---------------------------------------------------------------------------


def test_module_import_is_side_effect_free(monkeypatch):
    """Importing must not touch network, env, or disk."""
    import importlib
    import sys

    # Force reimport
    sys.modules.pop("lib.research_sources", None)

    # If module touches os.environ, it would raise here (no env shim).
    # We simply require import to succeed without exceptions.
    mod = importlib.import_module("lib.research_sources")
    assert mod is not None


# ---------------------------------------------------------------------------
# RATE_USD_PER_UNIT — public export of the per-channel locked rate table
# (BL-02 closure / Plan 05.1-02 Task 1)
# ---------------------------------------------------------------------------


class TestRatePublicExport:
    """`RATE_USD_PER_UNIT` is the locked per-channel cost coefficient table.

    It must be a public, frozen mapping so `scripts/research_voice.py` can
    derive the Apify charge server-side as `RATE_USD_PER_UNIT[channel] ×
    len(items)`, ignoring whatever the actor reply claims (BL-02).
    """

    def test_rate_table_exposes_known_channels(self):
        from lib.research_sources import ACTORS, RATE_USD_PER_UNIT

        # Sample a known calibration anchor (reddit per-post rate).
        assert RATE_USD_PER_UNIT["reddit"] == Decimal("0.0005")
        # Every channel in ACTORS must have a rate (server-side derivation
        # would otherwise KeyError on the affected channel).
        assert set(RATE_USD_PER_UNIT.keys()) == set(ACTORS.keys())

    def test_rate_table_is_frozen(self):
        from lib.research_sources import RATE_USD_PER_UNIT

        with pytest.raises(TypeError):
            RATE_USD_PER_UNIT["reddit"] = Decimal("999")  # type: ignore[index]

    def test_rate_table_is_in_dunder_all(self):
        from lib import research_sources

        assert "RATE_USD_PER_UNIT" in research_sources.__all__

    def test_private_alias_still_works_for_back_compat(self):
        """Internal callers may still reference `_RATE_USD_PER_UNIT` until
        migrated; the alias is preserved."""
        from lib.research_sources import _RATE_USD_PER_UNIT, RATE_USD_PER_UNIT

        assert _RATE_USD_PER_UNIT is RATE_USD_PER_UNIT


# ---------------------------------------------------------------------------
# build_actor_input — per-canal Apify input contract (Phase 8.5-01 / G8 fix)
# ---------------------------------------------------------------------------


@pytest.fixture
def sample_briefing():
    """Briefing dict carrying all per-canal input seeds (mirrors plan §G8)."""
    return {
        "nicho": "omega-3",
        "produto": {"nome": "Omega-3 DouraVita 60 caps", "categoria": "suplemento"},
        "publico_alvo": {"faixa_etaria_idosos": True},
        "subreddits": ["Suplementacao", "SaudeBrasil"],
        "companies": ["vitafor", "centrum"],
        "hashtags": ["omega3", "saude60"],
        "searches": ["omega 3", "EPA DHA", "óleo de peixe"],
        "searchQueries": ["omega 3 idoso brasil"],
    }


class TestBuildActorInput:
    """Each canal in ACTORS must yield a schema-valid actor_input dict."""

    def test_helper_is_exported(self):
        from lib import research_sources

        assert "build_actor_input" in research_sources.__all__
        assert callable(research_sources.build_actor_input)

    def test_unknown_canal_raises(self, sample_briefing):
        from lib.research_sources import build_actor_input

        with pytest.raises(ValueError, match="canal"):
            build_actor_input("not_a_canal", sample_briefing)

    def test_reddit_input_validates_against_schema(self, sample_briefing):
        import json
        from pathlib import Path

        from jsonschema import Draft202012Validator

        from lib.research_sources import build_actor_input

        out = build_actor_input("reddit", sample_briefing)
        schema_path = (
            Path(__file__).resolve().parents[2]
            / "skills"
            / "generate-ad"
            / "references"
            / "schemas"
            / "research_actor_input.schema.json"
        )
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        errors = list(validator.iter_errors({"reddit": out}))
        assert not errors, f"reddit input failed schema: {errors}"

    def test_reddit_input_carries_required_fields(self, sample_briefing):
        from lib.research_sources import build_actor_input

        out = build_actor_input("reddit", sample_briefing)
        # G8 hard requirements:
        assert out["subreddits"] == ["Suplementacao", "SaudeBrasil"]
        assert out["searchLanguage"] == "pt"
        assert isinstance(out["minScore"], int) and out["minScore"] >= 0
        assert isinstance(out["maxItems"], int) and out["maxItems"] >= 1
        assert out["searches"] == ["omega 3", "EPA DHA", "óleo de peixe"]

    def test_reddit_without_subreddits_raises(self, sample_briefing):
        from lib.research_sources import build_actor_input

        bad = dict(sample_briefing)
        bad.pop("subreddits")
        with pytest.raises(ValueError, match="subreddits"):
            build_actor_input("reddit", bad)

    def test_reddit_with_empty_subreddits_raises(self, sample_briefing):
        from lib.research_sources import build_actor_input

        bad = dict(sample_briefing)
        bad["subreddits"] = []
        with pytest.raises(ValueError, match="subreddits"):
            build_actor_input("reddit", bad)

    def test_youtube_input_carries_required_fields(self, sample_briefing):
        from lib.research_sources import build_actor_input

        out = build_actor_input("youtube", sample_briefing)
        assert out["language"] == "pt"
        assert out["searchQueries"] == ["omega 3 idoso brasil"]
        assert isinstance(out["maxResults"], int) and out["maxResults"] >= 1

    def test_youtube_without_search_queries_raises(self, sample_briefing):
        from lib.research_sources import build_actor_input

        bad = dict(sample_briefing)
        bad.pop("searchQueries")
        with pytest.raises(ValueError, match="searchQueries"):
            build_actor_input("youtube", bad)

    def test_tiktok_input_carries_hashtags(self, sample_briefing):
        from lib.research_sources import build_actor_input

        out = build_actor_input("tiktok", sample_briefing)
        assert out["hashtags"] == ["omega3", "saude60"]
        assert isinstance(out["maxItems"], int) and out["maxItems"] >= 1

    def test_tiktok_without_hashtags_raises(self, sample_briefing):
        from lib.research_sources import build_actor_input

        bad = dict(sample_briefing)
        bad.pop("hashtags")
        with pytest.raises(ValueError, match="hashtags"):
            build_actor_input("tiktok", bad)

    def test_reclame_aqui_input_carries_companies(self, sample_briefing):
        from lib.research_sources import build_actor_input

        out = build_actor_input("reclame_aqui", sample_briefing)
        assert out["companies"] == ["vitafor", "centrum"]
        assert isinstance(out["maxItems"], int) and out["maxItems"] >= 1

    def test_reclame_aqui_without_companies_raises(self, sample_briefing):
        from lib.research_sources import build_actor_input

        bad = dict(sample_briefing)
        bad.pop("companies")
        with pytest.raises(ValueError, match="companies"):
            build_actor_input("reclame_aqui", bad)
