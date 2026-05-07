"""Tests that validate the research mock clients themselves.

These exercise the conftest fixtures `mock_apify_client`, `mock_gemini_client`,
`sample_briefing`, and `mock_workspace`. They are the contract every downstream
plan (05/06/07/09) depends on — break these and every research test breaks.
"""
from __future__ import annotations

from decimal import Decimal

import pytest


def test_mock_apify_client_reddit_returns_fixture_items(mock_apify_client) -> None:
    run = mock_apify_client.actor("trudax/reddit-scraper").call({"subreddits": ["suplementos"]})
    assert run["status"] == "SUCCEEDED"
    assert "defaultDatasetId" in run
    assert isinstance(run["cost_usd"], Decimal)
    items = mock_apify_client.dataset(run["defaultDatasetId"]).list_items().items
    assert len(items) >= 30
    # Schema sanity for first item
    first = items[0]
    for key in ("id", "title", "selftext", "score", "author", "permalink", "created_utc"):
        assert key in first, f"missing key {key} in reddit item"


def test_mock_apify_client_unknown_actor_raises(mock_apify_client) -> None:
    with pytest.raises(ValueError, match="no fixture for actor"):
        mock_apify_client.actor("unknown/xxx").call({})


def test_mock_apify_client_charges_total_usd_accumulates(mock_apify_client) -> None:
    assert mock_apify_client.charged_total_usd == Decimal("0.0000")
    mock_apify_client.actor("trudax/reddit-scraper").call({})
    after_reddit = mock_apify_client.charged_total_usd
    assert after_reddit > Decimal("0")
    mock_apify_client.actor("apify/instagram-scraper").call({})
    after_ig = mock_apify_client.charged_total_usd
    assert after_ig > after_reddit
    # Also: per-call cost surfaced on run dict
    run = mock_apify_client.actor("viralanalyzer/reclameaqui-scraper").call({})
    assert run["cost_usd"] == Decimal("2.50")


def test_mock_apify_client_all_5_actors_have_fixtures(mock_apify_client) -> None:
    actors = [
        "trudax/reddit-scraper",
        "viralanalyzer/reclameaqui-scraper",
        "streamers/youtube-scraper",
        "epctex/mercadolibre-scraper",
        "apify/instagram-scraper",
    ]
    for actor_id in actors:
        run = mock_apify_client.actor(actor_id).call({})
        items = mock_apify_client.dataset(run["defaultDatasetId"]).list_items().items
        assert len(items) > 0, f"no items returned for {actor_id}"


def test_mock_gemini_embed_content_returns_768_dim_vector(mock_gemini_client) -> None:
    text = "Sinto que perdi quase metade da forca que tinha aos quarenta anos."
    out = mock_gemini_client.embed_content(model="models/embedding-001", content=text)
    assert "embedding" in out
    assert len(out["embedding"]) == 768
    assert all(isinstance(x, float) for x in out["embedding"])
    # Determinism: same input → same output
    out2 = mock_gemini_client.embed_content(model="models/embedding-001", content=text)
    assert out["embedding"] == out2["embedding"]


def test_mock_gemini_embed_content_unseen_text_still_returns_768(mock_gemini_client) -> None:
    """Fallback path for texts not in fixture: must still produce 768-dim deterministic vector."""
    out = mock_gemini_client.embed_content(model="models/embedding-001", content="texto totalmente novo")
    assert len(out["embedding"]) == 768
    out2 = mock_gemini_client.embed_content(model="models/embedding-001", content="texto totalmente novo")
    assert out["embedding"] == out2["embedding"]


def test_mock_gemini_classify_returns_one_of_5_buckets(mock_gemini_client) -> None:
    text = "Tenho medo de creatina sobrecarregar o rim depois dos 60."
    bucket = mock_gemini_client.classify(text)
    assert bucket in {"dor", "desejo", "objecao", "prova-social", "mito"}
    assert bucket == "objecao"  # Per fixture


def test_sample_briefing_matches_phase1_input_schema(sample_briefing) -> None:
    assert sample_briefing["nicho"]
    assert "produto" in sample_briefing
    assert sample_briefing["produto"]["nome"]
    assert sample_briefing["publico_alvo"]
    assert sample_briefing["profundidade"] in {"shallow", "standard", "deep"}
    assert sample_briefing["campanha_slug"] == "creatina-test"


def test_mock_workspace_has_pipeline_state(mock_workspace) -> None:
    assert mock_workspace.exists()
    assert (mock_workspace / "pipeline_state.json").exists()
    assert (mock_workspace / ".log").exists()
