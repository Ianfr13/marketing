"""Tests for lib.research_cache (Plan 05-04, D5-13/D5-14).

The cache manager is the SOLE writer for `references/research_global/<slug>.yaml`.
It enforces FOUR gates on every save():

  1. slug validation via `lib.conventions.assert_valid_slug`
  2. `cache_safe is True` (D5-13 hard gate; PII-tainted research never persists)
  3. JSON-Schema validation against research_global.schema.json BEFORE disk touch
  4. Trust-root containment on load (symlink escape rejected — D-041 reused)

Vencimento (`cache_validade < today`) is silent (D5-14): is_valid() returns False,
no log/warn — the operator never knows; the agent simply re-runs research.

Tests redirect RESEARCH_GLOBAL_DIR to tmp_path via monkeypatch to avoid touching
the real repo cache.
"""

from __future__ import annotations

import copy
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

import jsonschema
import pytest
import yaml

from lib import research_cache
from lib.errors import ConventionViolation, FoundationError


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def cache_dir(tmp_path, monkeypatch):
    """Redirect RESEARCH_GLOBAL_DIR + SCHEMA_PATH to tmp; copy real schema in."""
    target = tmp_path / "research_global"
    target.mkdir(parents=True, exist_ok=True)

    # Real schema (Plan 02 ships it under references/schemas/).
    real_schema = (
        Path(__file__).resolve().parent.parent.parent
        / "skills"
        / "generate-ad"
        / "references"
        / "schemas"
        / "research_global.schema.json"
    )
    assert real_schema.exists(), real_schema

    monkeypatch.setattr(research_cache, "RESEARCH_GLOBAL_DIR", target)
    monkeypatch.setattr(research_cache, "SCHEMA_PATH", real_schema)
    return target


@pytest.fixture
def valid_payload() -> dict:
    """Minimal valid research_global payload — schema-clean, cache_safe=true,
    cache_validade 60d in the future, current pipeline_version.
    """
    sentiments = ["dor", "desejo", "objecao", "prova-social", "mito"]
    quotes = []
    for bucket_idx, sent in enumerate(sentiments):
        for j in range(20):
            qid = f"Q{bucket_idx * 20 + j + 1:03d}"
            quotes.append({
                "id": qid,
                "texto": (
                    "Acordo cansado mesmo dormindo 8 horas e o corpo "
                    f"nao recupera direito ({sent} {j})"
                ),
                "autor_origem": "reddit/hashed_a3f2",
                "contexto": "thread r/suplementos sobre fadiga",
                "sentimento": sent,
                "tags": ["cansaco", "sono"],
                "uso_permitido": "verbatim",
                "verificavel": False,
                "engagement": 47,
                "score_qualidade": 0.82,
                "url_original": "https://reddit.com/r/.../comment/x",
            })
    return {
        "research_run_id": "VR-2026-04-25-creatina-douravita",
        "research_data": "2026-04-25",
        "pipeline_version": research_cache.PIPELINE_VERSION_CURRENT,
        "cache_safe": True,
        "cache_validade": (date.today() + timedelta(days=60)).isoformat(),
        "campanhas_anteriores": [],
        "fontes_pesquisadas": [
            {
                "canal": "reddit",
                "apify_actor": "trudax/reddit-scraper",
                "run_id": "abc123",
                "n_brutos": 1247,
                "n_aceitos": 312,
                "data": "2026-04-25T14:32:00Z",
                "cost_usd": 0.62,
                "cache_origem": None,
                "n_quotes_removidas_lgpd": 3,
            }
        ],
        "quotes_brutas": quotes,
        "vocabulario": {
            "in": [f"palavra-{i}" for i in range(10)],
            "out": ["hipertrofia", "performance"],
        },
        "metaforas_recorrentes": ["ficar pra trás dos amigos na trilha"],
        "objecoes_mapeadas": [
            {
                "id": "O01",
                "objecao": "Dá pedra no rim",
                "frequencia": 47,
                "fontes": ["reclame_aqui", "reddit"],
                "quotes_relacionadas": ["Q001", "Q002", "Q003"],
                "dificuldade_vencer": 3,
            }
        ],
        "competidores_atacaveis": [
            {
                "nome": "Growth Supplements",
                "rating_externo": 7.2,
                "pontos_fracos": [{"tema": "Atraso de entrega", "frequencia": 147}],
                "angulo_atacavel": "entrega rápida",
            }
        ],
    }


# ---------------------------------------------------------------------------
# Public API surface
# ---------------------------------------------------------------------------


def test_public_exports():
    """All names listed in plan must be importable from lib.research_cache."""
    from lib.research_cache import (  # noqa: F401
        is_valid,
        load,
        save,
        CacheUnsafe,
        CacheVencido,
        RESEARCH_GLOBAL_DIR,
    )


def test_pipeline_version_matches_semver_pattern():
    from lib.conventions import assert_valid_pipeline_version
    assert_valid_pipeline_version(research_cache.PIPELINE_VERSION_CURRENT)


# ---------------------------------------------------------------------------
# is_valid: cache miss / hit / vencimento / version mismatch
# ---------------------------------------------------------------------------


def test_is_valid_returns_false_for_missing_slug(cache_dir):
    assert research_cache.is_valid("creatina-50plus") is False


def test_save_then_is_valid_returns_true(cache_dir, valid_payload):
    research_cache.save("creatina-50plus", valid_payload)
    assert research_cache.is_valid("creatina-50plus") is True


def test_is_valid_false_when_vencido_silent(cache_dir, valid_payload):
    """D5-14: vencido cache returns False silently — no warning emitted."""
    payload = copy.deepcopy(valid_payload)
    payload["cache_validade"] = (date.today() - timedelta(days=1)).isoformat()
    # Schema accepts past dates (just an ISO date); only is_valid() checks vs today.
    # Bypass save() (which would re-validate cache_validade only via schema, ok).
    research_cache.save("creatina-vencido", payload)
    # Now flip is_valid to False because cache_validade < today.
    assert research_cache.is_valid("creatina-vencido") is False


def test_is_valid_false_on_pipeline_version_mismatch(cache_dir, valid_payload):
    """D5-13: stored pipeline_version != current → invalidate transparently."""
    payload = copy.deepcopy(valid_payload)
    research_cache.save("creatina-vmatch", payload)
    # Tamper file on disk to simulate older version.
    p = cache_dir / "creatina-vmatch.yaml"
    raw = yaml.safe_load(p.read_text(encoding="utf-8"))
    raw["pipeline_version"] = "0.9"
    p.write_text(yaml.safe_dump(raw, allow_unicode=True), encoding="utf-8")
    assert research_cache.is_valid("creatina-vmatch") is False


def test_is_valid_false_on_corrupted_yaml(cache_dir):
    p = cache_dir / "broken.yaml"
    p.write_text("not: [valid: yaml", encoding="utf-8")
    assert research_cache.is_valid("broken") is False


# ---------------------------------------------------------------------------
# save: 4 gates
# ---------------------------------------------------------------------------


def test_save_rejects_cache_safe_false(cache_dir, valid_payload):
    """D5-13: save() refuses to write when cache_safe is not exactly True."""
    payload = copy.deepcopy(valid_payload)
    payload["cache_safe"] = False
    with pytest.raises(research_cache.CacheUnsafe):
        research_cache.save("creatina-pii", payload)
    assert not (cache_dir / "creatina-pii.yaml").exists()


def test_save_rejects_cache_safe_missing(cache_dir, valid_payload):
    payload = copy.deepcopy(valid_payload)
    del payload["cache_safe"]
    with pytest.raises(research_cache.CacheUnsafe):
        research_cache.save("creatina-nosafe", payload)
    assert not (cache_dir / "creatina-nosafe.yaml").exists()


def test_save_rejects_cache_safe_truthy_non_bool(cache_dir, valid_payload):
    """`is True` not just truthy — protects against accidental coercion."""
    payload = copy.deepcopy(valid_payload)
    payload["cache_safe"] = 1  # truthy but not literal True
    with pytest.raises(research_cache.CacheUnsafe):
        research_cache.save("creatina-coerce", payload)


def test_save_rejects_invalid_schema_no_partial_file(cache_dir, valid_payload):
    """Schema validation runs BEFORE disk write — missing required field
    raises and leaves NO partial file behind."""
    payload = copy.deepcopy(valid_payload)
    del payload["quotes_brutas"]  # required field
    with pytest.raises(jsonschema.ValidationError):
        research_cache.save("creatina-broken", payload)
    assert not (cache_dir / "creatina-broken.yaml").exists()


def test_save_rejects_bad_slug(cache_dir, valid_payload):
    for bad in ("UPPER", "..", "with space", "ab", ""):
        with pytest.raises(ConventionViolation):
            research_cache.save(bad, valid_payload)


def test_save_uses_atomic_write(cache_dir, valid_payload):
    with patch("lib.research_cache.atomic_write_text") as mock_write:
        research_cache.save("creatina-atomic", valid_payload)
        assert mock_write.call_count == 1
        called_path, called_content = mock_write.call_args[0][:2]
        assert called_path == cache_dir / "creatina-atomic.yaml"
        # Content is YAML-dumped; round-trip must equal payload.
        assert yaml.safe_load(called_content) == valid_payload


# ---------------------------------------------------------------------------
# load: trust-root + vencimento
# ---------------------------------------------------------------------------


def test_load_returns_dict_when_valid(cache_dir, valid_payload):
    research_cache.save("creatina-load", valid_payload)
    out = research_cache.load("creatina-load")
    assert isinstance(out, dict)
    assert out["research_run_id"] == valid_payload["research_run_id"]
    assert out["cache_safe"] is True
    assert len(out["quotes_brutas"]) == 100


def test_load_raises_vencido_when_missing(cache_dir):
    with pytest.raises(research_cache.CacheVencido):
        research_cache.load("nao-existe")


def test_load_raises_vencido_after_expiry(cache_dir, valid_payload):
    payload = copy.deepcopy(valid_payload)
    payload["cache_validade"] = (date.today() - timedelta(days=1)).isoformat()
    research_cache.save("expired", payload)
    with pytest.raises(research_cache.CacheVencido):
        research_cache.load("expired")


def test_load_rejects_symlink_escape(cache_dir, tmp_path, valid_payload):
    """D-041 reused: a symlink in research_global/ pointing OUTSIDE the trust
    root must raise FoundationError. We simulate by creating an evil file
    outside cache_dir and a symlink inside cache_dir pointing to it."""
    evil_dir = tmp_path / "evil"
    evil_dir.mkdir()
    evil_file = evil_dir / "creatina-evil.yaml"
    evil_file.write_text(
        yaml.safe_dump(valid_payload, allow_unicode=True), encoding="utf-8"
    )
    link = cache_dir / "creatina-evil.yaml"
    link.symlink_to(evil_file)

    with pytest.raises(FoundationError):
        research_cache.load("creatina-evil")


def test_load_rejects_corrupted_yaml(cache_dir):
    p = cache_dir / "broken.yaml"
    p.write_text("not: [valid: yaml", encoding="utf-8")
    with pytest.raises(FoundationError):
        research_cache.load("broken")


# ---------------------------------------------------------------------------
# RESEARCH_GLOBAL_DIR placement (sanity: production path is the canonical one)
# ---------------------------------------------------------------------------


def test_research_global_dir_lives_under_skill_references(monkeypatch):
    # Reset the monkeypatched value: re-import to inspect default.
    import importlib
    importlib.reload(research_cache)
    expected_tail = ("references", "research_global")
    assert research_cache.RESEARCH_GLOBAL_DIR.parts[-2:] == expected_tail
    assert research_cache.SCHEMA_PATH.name == "research_global.schema.json"
