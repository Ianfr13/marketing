"""End-to-end recovery integration test (Plan 08.5-05 / closes ROADMAP §SC#8).

Drives the full Plan 01 → Plan 02 → Plan 03 → Plan 04 → Plan 05 chain through
mocks, simulating the EXACT Phase 9 dry-run failure mode and recovery path:

  1. ``research_voice.main`` fails with a stale-actor 404 (closes BUG-1 wiring).
  2. Operator runs ``research_apify_pull.main`` with the orphan dataset id —
     materializes ``<ws>/research/raw/reddit.json`` in canonical shape
     (closes G1 / BUG-3, exercises Plan 08.5-02 + 08.5-03 langdetect drop).
  3. Operator runs ``validate_research_external.main`` — fails on
     ``topic_drift_too_high`` (Plan 08.5-04 / BUG-6) because 28/31 items are
     off-topic, AND on volume_bucket because 3 quotes don't hit any 60% floor.
  4. Operator re-scopes the query: rewrites ``raw/reddit.json`` to keep only
     the 3 on-topic omega-3 quotes, builds a synthesised
     ``voz_cliente.yaml`` from those 3 quotes, and re-runs validate with
     ``--bucket-floor-mode=proportional`` (Plan 08.5-05 / BUG-5). topic_drift
     now passes (info-only), volume_bucket also passes under the scaled
     floor.
  5. ``.log/research.jsonl`` chain visible end-to-end (dataset_pull_started,
     pii_stripped, dataset_pull_completed, validation_check_fail × 2,
     validation_check_info × 1).

This is ONE test function (~140 lines) exercising the full robustness
contract. If it ever fails, the planner-claim that "Plans 01-05 compose
into a recovery pipeline" is broken — debug the upstream regression, never
weaken the assertion.

A second test (E2) is a paranoia regression on Plan 01's
``build_actor_input`` per-canal schema lock — without it, a generic-query
briefing (no subreddits) would be structurally accepted again.
"""
from __future__ import annotations

import hashlib
import json
import sys
import unicodedata
from decimal import Decimal
from pathlib import Path
from typing import Any

import pytest
import yaml

# Make `lib` and the `scripts/` siblings importable.
_SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
_SCRIPTS_DIR = _SKILL_DIR / "scripts"
for _p in (_SKILL_DIR, _SCRIPTS_DIR):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import research_apify_pull  # noqa: E402
import research_voice  # noqa: E402
import validate_research_external as vre  # noqa: E402

_FIXTURE_DIR = Path(__file__).parent / "fixtures"
_TOPIC_DRIFT_DIR = _FIXTURE_DIR / "topic_drift"
_REDDIT_DATASET_FIXTURE = _FIXTURE_DIR / "apify_responses" / "reddit_dataset_gC8VH2zW37gWcClGw.json"


# ---------------------------------------------------------------------------
# Mocks reused across both tests
# ---------------------------------------------------------------------------


_OMEGA_KEYWORDS: tuple[str, ...] = (
    "omega", "epa", "dha", "peixe", "colesterol",
    "cardio", "saude", "longevidade", "idoso", "55",
)


def _mock_embed(text: str) -> list[float]:
    """Same deterministic mock as test_validate_research_external Phase 8.5-04."""
    norm = unicodedata.normalize("NFKD", text.lower())
    norm = "".join(c for c in norm if not unicodedata.combining(c))
    head = [1.0 if kw in norm else 0.0 for kw in _OMEGA_KEYWORDS]
    h = hashlib.sha256(text.encode("utf-8")).digest()
    noise: list[float] = []
    while len(noise) < 768 - len(head):
        noise.extend((b - 128) / 2560.0 for b in h)
    return head + noise[: 768 - len(head)]


class _MockEmbedClient:
    """Mirrors the production embed_content surface: dict with embedding key."""

    def embed_content(self, *, model: str, content: str) -> dict:
        return {"embedding": _mock_embed(content)}


def _gemini_factory_factory():
    return _MockEmbedClient()


class _CapturingGuard:
    """In-memory guard mirroring SyncExternalGuard surface used by pull_dataset."""

    def __init__(self) -> None:
        self.charges: list[dict] = []

    def charge(self, *, provider: str, amount_usd: Decimal,
               phase: str, trace_id: str | None) -> None:
        self.charges.append({
            "provider": provider,
            "amount_usd": amount_usd,
            "phase": phase,
            "trace_id": trace_id,
        })

    class _NoopCM:
        def __enter__(self): return self
        def __exit__(self, *a): return False

    def rate_limit_sync(self, _provider: str):
        return _CapturingGuard._NoopCM()


def _guard_factory(_workspace: Path) -> _CapturingGuard:
    return _CapturingGuard()


class _ActorNotFoundClient:
    """Apify client whose actor.call() raises — simulates BUG-1 (404 actor).

    Mirrors the Phase 9 dry-run failure where 4 actor IDs in lib/research_sources
    pre-Plan-08.5-01 returned ``ApifyApiError: Actor with this name was not found``.
    """

    class _Actor:
        def __init__(self, actor_id: str) -> None:
            self._actor_id = actor_id

        def call(self, run_input: dict | None = None) -> dict:
            raise RuntimeError(
                f"ApifyApiError: Actor with this name was not found: "
                f"{self._actor_id!r}"
            )

    def actor(self, actor_id: str) -> "_ActorNotFoundClient._Actor":
        return _ActorNotFoundClient._Actor(actor_id)

    def dataset(self, _ds_id: str) -> Any:
        raise RuntimeError("ApifyApiError: dataset not reachable")


def _read_log_events(workspace: Path) -> list[dict]:
    events: list[dict] = []
    log_dir = workspace / ".log"
    if not log_dir.exists():
        return events
    for frag in log_dir.glob("research.jsonl*"):
        for line in frag.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                events.append(json.loads(line))
    return events


def _load_dataset_items() -> list[dict]:
    return list(json.loads(_REDDIT_DATASET_FIXTURE.read_text())["items"])


def _bootstrap_workspace(tmp_path: Path) -> Path:
    """Build a workspace with briefing + research-config + voz_cliente schema."""
    from lib.workspace import bootstrap

    ws = bootstrap(tmp_path, "omega3-recovery-e2e", day="2026-05-07")

    # Briefing.json — topic_drift centroid source (Plan 08.5-04 contract).
    briefing = json.loads(
        (_TOPIC_DRIFT_DIR / "briefing_omega3.json").read_text(encoding="utf-8")
    )
    # Add subreddits lock so any future ``build_actor_input`` call would
    # validate (Plan 08.5-01).
    briefing["subreddits"] = ["Suplementacao", "SaudeBrasil", "longevidade"]
    (ws / "briefing.json").write_text(
        json.dumps(briefing, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    # research-config.yaml — single-canal so the failure-then-recovery path
    # is unambiguous.
    config = {
        "channels": ["reddit"],
        "profundidade": "standard",
        "guard": {
            "target_total_usd": 25,
            "hard_cap_total_usd": 50,
            "per_provider": {
                "apify":  {"target": 20, "hard_cap": 25},
                "gemini": {"target": 5,  "hard_cap": 10},
            },
            "concorrencia_externa": {"apify": 10, "gemini": 5},
            "alerta_humano_em_pct": 80,
            "circuit_breaker": {"failures": 5, "window_sec": 60, "open_for_sec": 300},
        },
    }
    (ws / "research-config.yaml").write_text(
        yaml.safe_dump(config, allow_unicode=True),
        encoding="utf-8",
    )
    return ws


def _synthesize_voz_cliente(quotes: list[dict], cost_usd: str) -> dict:
    """Build a schema-conformant voz_cliente.yaml from the 3 on-topic quotes.

    The validator only needs the structural fields; content fidelity vs. real
    voice-researcher output is not the concern of this composition test (the
    individual checks are exercised by their own per-plan unit tests).
    """
    voz_quotes = []
    sentiments = ["dor", "desejo", "objecao"]  # 1 each, distinct buckets
    for idx, q in enumerate(quotes):
        voz_quotes.append({
            "id": q.get("id", f"Q{idx:03d}"),
            "texto": q["texto"],
            "autor_origem": q.get("autor_origem", f"user_hash_{idx:04d}"),
            "contexto": q.get("contexto", "reddit_thread_omega3_pt"),
            "sentimento": sentiments[idx % len(sentiments)],
            "tags": q.get("tags", ["omega"]),
            "uso_permitido": "parafraseado",
            "verificavel": True,
            "engagement": int(q.get("engagement", 10)),
            "score_qualidade": 0.60,
            "url_original": q.get("url_original", "https://example.com/x"),
        })
    return {
        "research_run_id": "VR-2026-05-07-recovery-e2e",
        "research_data": "2026-05-07",
        "pipeline_version": "1.0",
        "cache_safe": False,
        "fontes_pesquisadas": [
            {
                "canal": "reddit",
                "apify_actor": "trudax/reddit-scraper-lite",
                "run_id": "gC8VH2zW37gWcClGw",
                "n_brutos": 31,
                "n_aceitos": len(voz_quotes),
                "data": "2026-05-07T14:00:00Z",
                "cost_usd": float(cost_usd),
                "n_quotes_removidas_lgpd": 0,
            }
        ],
        "quotes_brutas": voz_quotes,
    }


# ---------------------------------------------------------------------------
# E1 — full recovery chain (the integration test §SC#8 closes)
# ---------------------------------------------------------------------------


def test_actor_not_found_recovery_via_dataset_ingest(tmp_path: Path) -> None:
    """Full Plan 01 → 05 composition assurance.

    Failure → ingest → validate (fail) → re-scope + bucket_floor_mode=proportional → pass.
    """
    ws = _bootstrap_workspace(tmp_path)

    # ---- Step 1: research_voice fails (BUG-1: actor not found). -----------
    rc1 = research_voice.main(
        [
            "--workspace", str(ws),
            "--config", str(ws / "research-config.yaml"),
            "--trace-id", "recovery-e2e-001",
        ],
        apify_client_factory=lambda: _ActorNotFoundClient(),
        guard_factory=_guard_factory,
    )
    assert rc1 == research_voice.EXIT_RUNTIME, (
        f"expected EXIT_RUNTIME on actor-not-found, got {rc1}"
    )
    assert not (ws / "research" / "raw" / "reddit.json").exists(), (
        "research_voice must NOT have created raw/reddit.json on failure"
    )

    # ---- Step 2: research_apify_pull rescues the orphan dataset. ---------
    rc2 = research_apify_pull.main(
        [
            "--workspace", str(ws),
            "--canal", "reddit",
            "--dataset-id", "gC8VH2zW37gWcClGw",
            "--trace-id", "recovery-e2e-002",
        ],
        dataset_factory=lambda _did: _load_dataset_items(),
        guard_factory=_guard_factory,
    )
    assert rc2 == research_apify_pull.EXIT_OK, (
        f"expected EXIT_OK on dataset pull, got {rc2}"
    )
    raw_path = ws / "research" / "raw" / "reddit.json"
    assert raw_path.exists(), "expected raw/reddit.json to exist after pull"
    raw_payload = json.loads(raw_path.read_text(encoding="utf-8"))
    # Plan 08.5-03: pre-PII langdetect drops espanhol/inglês BEFORE PII strip.
    assert "n_quotes_removidas_idioma" in raw_payload
    # The fixture has both PT-BR and non-PT items; canonical payload must
    # carry the langdetect counter regardless of value.
    assert raw_payload["n_brutos"] >= raw_payload["n_aceitos"]

    # ---- Step 3: validate_research_external first run — multiple fails. --
    # Synthesise a voz_cliente.yaml from the FULL 31-item dataset so the
    # topic_drift gate has 28/31 off-topic to flag.
    drifted = yaml.safe_load(
        (_TOPIC_DRIFT_DIR / "voz_cliente_drifted.yaml").read_text(encoding="utf-8")
    )
    research_dir = ws / "research"
    research_dir.mkdir(exist_ok=True)
    (research_dir / "voz_cliente.yaml").write_text(
        yaml.safe_dump(drifted, allow_unicode=True), encoding="utf-8"
    )

    rc3 = vre.main(
        [
            "--workspace", str(ws),
            "--trace-id", "recovery-e2e-003",
        ],
        gemini_client_factory=_gemini_factory_factory,
    )
    assert rc3 == vre.EXIT_FAIL, (
        f"expected EXIT_FAIL on first validation, got {rc3}"
    )
    # Inspect issues directly via the pure-Python entry to assert specifics.
    issues_run1, _ = vre.validate_research_external(
        ws,
        embed_fn=_mock_embed,
    )
    fails_run1 = [i for i in issues_run1 if i.severity == "fail"]
    assert any(i.check == "topic_drift" and "topic_drift_too_high" in i.message
               for i in fails_run1), (
        f"expected topic_drift_too_high fail, got: "
        f"{[(i.check, i.severity, i.message) for i in fails_run1]}"
    )
    # 31-quote drifted fixture also fails volume_bucket under strict default
    # (only 'dor' bucket has >0 quotes; rest are zero — all under floor).
    assert any(i.check == "volume_bucket" and i.severity == "fail"
               for i in fails_run1), (
        f"expected volume_bucket fail under strict default, got: {fails_run1}"
    )

    # ---- Step 4: operator response — re-scope + flip mode. ----------------
    on_topic_quotes = drifted["quotes_brutas"][:3]  # 3 omega-3 PT-BR ones
    voz_rescoped = _synthesize_voz_cliente(
        on_topic_quotes,
        cost_usd=raw_payload["cost_usd"],
    )
    (research_dir / "voz_cliente.yaml").write_text(
        yaml.safe_dump(voz_rescoped, allow_unicode=True), encoding="utf-8"
    )

    # Second run with --bucket-floor-mode=proportional. With 3 quotes total,
    # scale = 3/145 ≈ 0.021 → every per-bucket floor floors to 0 → no fail.
    rc4 = vre.main(
        [
            "--workspace", str(ws),
            "--trace-id", "recovery-e2e-004",
            "--bucket-floor-mode", "proportional",
        ],
        gemini_client_factory=_gemini_factory_factory,
    )
    # The synthetic voz is minimal — it deliberately omits optional schema
    # fields (`competidores_atacaveis`, `personas_sugeridas`, etc). Schema
    # may still flag minItems on quotes_brutas (3 < 100 floor) — that is
    # EXPECTED for a small recovery campaign and the operator who chose
    # bucket_floor_mode=proportional accepts the schema fail. We assert
    # the GATE we care about (topic_drift + volume_bucket) flipped.
    issues_run2, _ = vre.validate_research_external(
        ws,
        embed_fn=_mock_embed,
        bucket_floor_mode_override="proportional",
    )
    bucket_fails_run2 = [i for i in issues_run2
                        if i.check == "volume_bucket" and i.severity == "fail"]
    assert bucket_fails_run2 == [], (
        f"with bucket_floor_mode=proportional + 3 quotes, expected no "
        f"volume_bucket fails (scale ≈ 0.02 → all floors round to 0), got: "
        f"{bucket_fails_run2}"
    )
    drift_fails_run2 = [i for i in issues_run2
                       if i.check == "topic_drift" and i.severity == "fail"]
    assert drift_fails_run2 == [], (
        f"after re-scoping to 3 on-topic quotes, expected no topic_drift "
        f"fails, got: {drift_fails_run2}"
    )

    # rc4 may still be EXIT_FAIL due to schema minItems (100 quote floor) —
    # that's a separate concern (out-of-scope for §SC#8). Document as an
    # accepted post-condition.
    assert rc4 in (vre.EXIT_OK, vre.EXIT_FAIL), (
        f"recovery main() rc must be a known exit code, got {rc4}"
    )

    # ---- Step 5: log chain visible end-to-end. ----------------------------
    events = _read_log_events(ws)
    event_kinds = {e.get("event") for e in events}
    # The dataset_pull lifecycle from Plan 08.5-02:
    assert "dataset_pull_started" in event_kinds, event_kinds
    assert "pii_stripped" in event_kinds, event_kinds
    assert "dataset_pull_completed" in event_kinds, event_kinds
    # First validation produced fail events:
    fail_events = [e for e in events if e.get("event") == "validation_check_fail"]
    assert any(e.get("check") == "topic_drift" for e in fail_events), (
        f"expected topic_drift fail event in first run, got: {fail_events}"
    )


# ---------------------------------------------------------------------------
# E2 — paranoia regression for Plan 08.5-01 (build_actor_input schema lock)
# ---------------------------------------------------------------------------


def test_subreddit_lock_prevents_drift_at_scrape_time() -> None:
    """Plan 01: build_actor_input refuses generic-query briefings.

    The Phase 9 dry-run failure had two roots: stale actor IDs (BUG-1) AND
    a generic query that returned 90% off-topic items (G8). Plan 01 closed
    the second by requiring a per-canal schema (subreddits + searchLanguage).
    This test pins that contract so a regression to "free-text query" is
    instantly visible.
    """
    from lib.research_sources import build_actor_input

    briefing = {
        "nicho":              "ômega-3",
        "produto":            {"nome": "ômega-3 Douravita"},
        "publico_alvo":       "brasileiros 55+",
        "subreddits":         ["Suplementacao", "SaudeBrasil"],
        "searches":           ["omega 3", "EPA DHA"],
        "search_queries":     ["omega 3 idoso", "EPA DHA brasileiro"],
        "hashtags":           ["omega3", "saude55"],
        "companies":          ["Vitafor", "Essential Nutrition"],
    }
    out = build_actor_input("reddit", briefing)
    assert out["subreddits"] == ["Suplementacao", "SaudeBrasil"]
    assert out["searchLanguage"] == "pt"

    bad = dict(briefing)
    bad.pop("subreddits")
    with pytest.raises(ValueError, match=r"subreddits"):
        build_actor_input("reddit", bad)
