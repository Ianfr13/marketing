"""Tests for scripts/research_voice.py — Apify orchestrator (Plan 05-05).

Coverage (D5-04 / D5-11 / D5-12 / D5-03):
  1. test_loads_config_from_yaml          — YAML parse + bad YAML → exit 2
  2. test_missing_apify_token_exit_2      — env unset → exit 2 with helpful msg
  3. test_calls_each_channel_actor        — actor IDs from ACTORS used
  4. test_pii_strip_applied_to_each_channel — quote with CPF dropped, removed counted
  5. test_hash_username_for_anonymous_channels — reddit author hashed (D5-12)
  6. test_keep_public_nickname_for_marketplaces — Mercado Livre author kept literal
  7. test_cost_charged_through_sync_external_guard — pipeline_state cost_usd matches
  8. test_circuit_breaker_blocks_after_threshold — exit 3 + breaker_open log
  9. test_atomic_write_per_channel_output — one .json per canal
 10. test_log_events_emitted              — scrape_started/scrape_completed seen
 11. test_resume_skips_completed_channels — pre-existing file → cache_hit_local
 12. test_parallel_concurrency_capped     — ThreadPoolExecutor max_workers ≤ 10

All tests use the fixtures `mock_apify_client` + `mock_workspace` from
tests/research/conftest.py. No network. No real env vars needed (token is
injected via monkeypatch + DI).
"""
from __future__ import annotations

import json
import sys
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

import pytest
import yaml

# Make scripts/ + lib/ importable.
SKILL_DIR = Path(__file__).resolve().parent.parent.parent / "skills" / "generate-ad"
SCRIPTS_DIR = SKILL_DIR / "scripts"
for p in (str(SKILL_DIR), str(SCRIPTS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

import research_voice  # noqa: E402
from lib.api_secrets import hash_username  # noqa: E402


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

GUARD_CONFIG = {
    "target_total_usd": 25,
    "hard_cap_total_usd": 50,
    "per_provider": {
        "apify":  {"target": 20, "hard_cap": 25},
        "gemini": {"target": 5,  "hard_cap": 10},
    },
    "concorrencia_externa": {"apify": 10, "gemini": 5},
    "alerta_humano_em_pct": 80,
    "circuit_breaker": {"failures": 5, "window_sec": 60, "open_for_sec": 300},
}


def _write_config(workspace: Path, channels: list[str], profundidade: str = "standard") -> Path:
    """Write a research-config.yaml for the given channels and return its path."""
    cfg_path = workspace / "research-config.yaml"
    cfg = {
        "channels": channels,
        "profundidade": profundidade,
        "guard": GUARD_CONFIG,
    }
    cfg_path.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    return cfg_path


def _make_guard_factory():
    """Return a guard_factory that builds SyncExternalGuard with GUARD_CONFIG."""
    from lib.external_guard import SyncExternalGuard

    def _factory(ws: Path):
        return SyncExternalGuard(workspace=ws, config=GUARD_CONFIG)

    return _factory


# ---------------------------------------------------------------------------
# Test 1: YAML parse / config validation
# ---------------------------------------------------------------------------


def test_loads_config_from_yaml(mock_workspace, mock_apify_client, monkeypatch):
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-001"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )

    assert rc == 0


def test_bad_yaml_returns_exit_2(mock_workspace, mock_apify_client, monkeypatch):
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = mock_workspace / "research-config.yaml"
    cfg.write_text("not: valid: yaml: [unterminated", encoding="utf-8")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-002"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )
    assert rc == research_voice.EXIT_MISSING


def test_missing_config_file_returns_exit_2(mock_workspace, mock_apify_client, monkeypatch):
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    rc = research_voice.main(
        ["--workspace", str(mock_workspace),
         "--config", str(mock_workspace / "does-not-exist.yaml"),
         "--trace-id", "test-trace-003"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )
    assert rc == research_voice.EXIT_MISSING


# ---------------------------------------------------------------------------
# Test 2: APIFY_TOKEN missing → exit 2 (production path; no DI factory)
# ---------------------------------------------------------------------------


def test_missing_apify_token_exit_2(mock_workspace, monkeypatch, capsys):
    monkeypatch.delenv("APIFY_TOKEN", raising=False)
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-004"],
        # No apify_client_factory → falls into require_env path.
        guard_factory=_make_guard_factory(),
    )

    assert rc == research_voice.EXIT_MISSING
    err = capsys.readouterr().err
    assert "APIFY_TOKEN" in err
    assert "Infisical" in err


# ---------------------------------------------------------------------------
# Test 3: each channel actor invoked
# ---------------------------------------------------------------------------


def test_calls_each_channel_actor(mock_workspace, mock_apify_client, monkeypatch):
    from lib.research_sources import ACTORS

    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    channels = ["reddit", "youtube"]
    cfg = _write_config(mock_workspace, channels, "quick")

    called_actor_ids: list[str] = []
    real_actor = mock_apify_client.actor

    def _spy_actor(actor_id):
        called_actor_ids.append(actor_id)
        return real_actor(actor_id)

    mock_apify_client.actor = _spy_actor  # type: ignore[assignment]

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-005"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )

    assert rc == 0
    assert set(called_actor_ids) == {ACTORS["reddit"], ACTORS["youtube"]}


# ---------------------------------------------------------------------------
# Test 4: PII strip drops the entire quote, counter incremented
# ---------------------------------------------------------------------------


def test_pii_strip_applied_to_each_channel(mock_workspace, mock_apify_client, monkeypatch):
    """Inject a CPF-bearing item into the dataset returned by the mock and
    assert it is dropped from the per-canal output."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    # Patch _MockActor.call to inject a CPF-bearing item alongside fixture items.
    from tests.research.conftest import MockApifyClient as _MAC  # type: ignore

    real_call = mock_apify_client.actor("trudax/reddit-scraper").__class__.call

    def _patched_call(self, run_input=None):
        result = real_call(self, run_input)
        # Append a malicious item directly to the dataset already stored.
        ds_id = result["defaultDatasetId"]
        self._parent._datasets[ds_id].append({
            "id": "rd_pii_001",
            "title": "Compartilhando meu CPF",
            "selftext": "Me adicionem no whatsapp pelo numero do CPF 123.456.789-00 obrigado",
            "score": 5,
            "author": "user_pii_test",
            "permalink": "/r/x",
        })
        return result

    with patch.object(_MAC.actor.__wrapped__ if hasattr(_MAC.actor, '__wrapped__') else
                      type(mock_apify_client.actor("x")), "call", _patched_call):
        rc = research_voice.main(
            ["--workspace", str(mock_workspace), "--config", str(cfg),
             "--trace-id", "test-trace-006"],
            apify_client_factory=lambda: mock_apify_client,
            guard_factory=_make_guard_factory(),
        )

    assert rc == 0
    out = json.loads((mock_workspace / "research" / "raw" / "reddit.json").read_text())
    assert out["n_quotes_removidas_lgpd"] >= 1
    # No quote in the output should contain the CPF.
    for q in out["quotes"]:
        assert "123.456.789-00" not in q["texto"]


# ---------------------------------------------------------------------------
# Test 5: hash author for anonymous channels (D5-12)
# ---------------------------------------------------------------------------


def test_hash_username_for_anonymous_channels(
    mock_workspace, mock_apify_client, monkeypatch
):
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-007"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )

    assert rc == 0
    out = json.loads((mock_workspace / "research" / "raw" / "reddit.json").read_text())
    # Pick a known fixture author from reddit/standard_subreddit.json.
    expected_hash = hash_username("reddit", "user_anon_a1")
    target = next(
        (q for q in out["quotes"] if q["raw_id"] == "rd_001"), None
    )
    assert target is not None
    assert target["autor_origem"] == f"reddit/{expected_hash}"
    assert "user_anon_a1" not in target["autor_origem"]


# ---------------------------------------------------------------------------
# Test 6: keep public nickname for marketplaces (D5-12)
# ---------------------------------------------------------------------------


def test_keep_public_nickname_for_marketplaces(
    mock_workspace, mock_apify_client, monkeypatch
):
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["mercado_livre"], "quick")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-008"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )

    assert rc == 0
    out = json.loads(
        (mock_workspace / "research" / "raw" / "mercado_livre.json").read_text()
    )
    # Pick a known fixture nickname.
    target = next((q for q in out["quotes"] if q["raw_id"] == "ml_006"), None)
    assert target is not None
    assert target["autor_origem"] == "mercado_livre/comprador_anon_ff"


# ---------------------------------------------------------------------------
# Test 7: cost charged through SyncExternalGuard → pipeline_state mirrors total
# ---------------------------------------------------------------------------


def test_cost_charged_through_sync_external_guard(
    mock_workspace, mock_apify_client, monkeypatch
):
    """Plan 05.1-02 migration: cost recorded in pipeline_state is the
    server-derived value (RATE_USD_PER_UNIT × len(items)), NOT the
    actor-reported `run['cost_usd']` from _APIFY_COST_MAP. With the
    standard reddit fixture (30 items) and mercado_livre fixture (15
    items) at quick rates ($0.0005/unit each), expected total is
    0.0150 + 0.0075 = 0.0225."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit", "mercado_livre"], "quick")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-009"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )

    assert rc == 0
    state = json.loads((mock_workspace / "pipeline_state.json").read_text())
    cost_str = state["phases"]["phase_1_research"]["cost_usd"]
    # 4-decimal Decimal-string format expected by D5-03 / external_guard.
    import re
    assert re.fullmatch(r"\d+\.\d{4}", cost_str), cost_str
    cost = Decimal(cost_str)
    # Server-derived: 0.0005 × 30 (reddit) + 0.0005 × 15 (mercado_livre).
    assert cost == Decimal("0.0225")


# ---------------------------------------------------------------------------
# Test 8: circuit breaker blocks after threshold → exit 3 + breaker_open log
# ---------------------------------------------------------------------------


def test_circuit_breaker_blocks_after_threshold(
    mock_workspace, mock_apify_client, monkeypatch
):
    """Pre-open the breaker on disk; first charge attempt should raise
    CircuitBreakerOpen → exit 3 + breaker_open log event."""
    from lib.external_guard import SyncExternalGuard

    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    # Pre-open the breaker by recording 5 failures (the configured threshold).
    g = SyncExternalGuard(workspace=mock_workspace, config=GUARD_CONFIG)
    for _ in range(5):
        g.report_failure("apify")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-010"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )

    assert rc == research_voice.EXIT_BUDGET

    # breaker_open event must be in the research log.
    from lib.logger import tail
    events = tail(mock_workspace, phase="research")
    assert any(e["event"] == "breaker_open" for e in events), \
        f"no breaker_open event in {[e['event'] for e in events]}"


# ---------------------------------------------------------------------------
# Test 9: atomic_write per channel
# ---------------------------------------------------------------------------


def test_atomic_write_per_channel_output(
    mock_workspace, mock_apify_client, monkeypatch
):
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    channels = ["reddit", "mercado_livre", "youtube"]
    cfg = _write_config(mock_workspace, channels, "quick")

    paths_seen: list[Path] = []
    real = research_voice.atomic_write_text

    def _spy(path, content, **kw):
        paths_seen.append(Path(path))
        return real(path, content, **kw)

    monkeypatch.setattr(research_voice, "atomic_write_text", _spy)

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-011"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )
    assert rc == 0
    expected = {
        mock_workspace / "research" / "raw" / f"{c}.json" for c in channels
    }
    written = {p for p in paths_seen if p.parent.name == "raw"}
    assert expected == written


# ---------------------------------------------------------------------------
# Test 10: log events with same trace_id
# ---------------------------------------------------------------------------


def test_log_events_emitted(mock_workspace, mock_apify_client, monkeypatch):
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-012"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )
    assert rc == 0
    from lib.logger import tail
    events = tail(mock_workspace, phase="research")
    names = [e["event"] for e in events]
    assert "scrape_started" in names
    assert "scrape_completed" in names
    # All research events for this run share the same trace_id.
    research_events = [e for e in events if e["event"] in
                       ("scrape_started", "scrape_completed", "pii_stripped")]
    assert all(e.get("trace_id") == "test-trace-012" for e in research_events)


# ---------------------------------------------------------------------------
# Test 11: resume — second invocation skips completed channels
# ---------------------------------------------------------------------------


def test_resume_skips_completed_channels(
    mock_workspace, mock_apify_client, monkeypatch
):
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit", "mercado_livre"], "quick")

    # First run.
    rc1 = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-013a"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )
    assert rc1 == 0
    cost_after_first = mock_apify_client.charged_total_usd

    # Second run: nothing new should be charged (both files exist).
    rc2 = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-013b"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )
    assert rc2 == 0
    assert mock_apify_client.charged_total_usd == cost_after_first

    from lib.logger import tail
    events = tail(mock_workspace, phase="research")
    cache_hits = [e for e in events if e["event"] == "cache_hit_local"]
    canal_hits = {e.get("canal") for e in cache_hits}
    assert canal_hits == {"reddit", "mercado_livre"}


# ---------------------------------------------------------------------------
# Test 12: ThreadPoolExecutor max_workers ≤ 10 (CON-circuit-breaker apify cap)
# ---------------------------------------------------------------------------


def test_parallel_concurrency_capped(
    mock_workspace, mock_apify_client, monkeypatch
):
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    # Use 5 channels — fewer than the 10 cap, so max_workers must be min(10, 5) = 5.
    channels = ["reddit", "mercado_livre", "youtube", "instagram", "reclame_aqui"]
    cfg = _write_config(mock_workspace, channels, "quick")

    captured: dict[str, int] = {}
    real_pool = research_voice.ThreadPoolExecutor

    class _SpyPool(real_pool):
        def __init__(self, max_workers=None, *args, **kwargs):
            captured["max_workers"] = max_workers
            super().__init__(max_workers=max_workers, *args, **kwargs)

    monkeypatch.setattr(research_voice, "ThreadPoolExecutor", _SpyPool)

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-014"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )
    assert rc == 0
    assert captured["max_workers"] is not None
    assert captured["max_workers"] <= 10
    assert captured["max_workers"] == min(10, len(channels))


# ---------------------------------------------------------------------------
# BL-02 regression: cost_usd outside [0, SINGLE_CALL_MAX_USD] is refused
# ---------------------------------------------------------------------------


class _SpoofingApifyClient:
    """Apify mock that lets the test override cost_usd per actor call."""

    def __init__(self, base, override_cost):
        self._base = base
        self._override = override_cost
        self.charged_total_usd = base.charged_total_usd
        self._datasets = base._datasets

    def actor(self, actor_id):
        real = self._base.actor(actor_id)
        outer = self

        class _A:
            def call(self, run_input=None):
                run = real.call(run_input)
                run["cost_usd"] = outer._override
                return run

        return _A()

    def dataset(self, dataset_id):
        return self._base.dataset(dataset_id)


def test_negative_actor_cost_is_ignored_server_derives(
    mock_workspace, mock_apify_client, monkeypatch
):
    """Plan 05.1-02 migration of BL-02 sanity-ceiling test: a negative
    actor-reported `cost_usd` is now IGNORED — the run succeeds with the
    server-derived value (RATE_USD_PER_UNIT × len(items)). A negative
    actor reply cannot credit the budget because the actor reply never
    reaches `guard.charge` in the new policy."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    spoof = _SpoofingApifyClient(mock_apify_client, Decimal("-5.00"))

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-bl02-neg"],
        apify_client_factory=lambda: spoof,
        guard_factory=_make_guard_factory(),
    )

    # Server-derived value is sub-ceiling, run succeeds.
    assert rc == 0
    out = json.loads(
        (mock_workspace / "research" / "raw" / "reddit.json").read_text()
    )
    # 30 reddit fixture items × 0.0005 = 0.0150
    assert out["cost_usd"] == "0.0150"

    state = json.loads((mock_workspace / "pipeline_state.json").read_text())
    recorded = Decimal(state["phases"]["phase_1_research"]["cost_usd"])
    assert recorded == Decimal("0.0150")
    assert recorded > 0, "negative actor reply must not credit the budget"


def test_inflated_actor_cost_is_ignored_server_derives(
    mock_workspace, mock_apify_client, monkeypatch
):
    """Plan 05.1-02 migration: an actor-reported $999.99 (would exceed the
    $10 SINGLE_CALL_MAX_USD if billed) is IGNORED entirely. The recorded
    charge is the server-derived value (rate × items), which is bounded by
    construction. A `cost_drift_detected` audit event is emitted because
    the actor diverges sharply from the server value."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    spoof = _SpoofingApifyClient(mock_apify_client, Decimal("999.99"))

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-bl02-inf"],
        apify_client_factory=lambda: spoof,
        guard_factory=_make_guard_factory(),
    )

    assert rc == 0
    state = json.loads((mock_workspace / "pipeline_state.json").read_text())
    # Server-derived: 0.0005 × 30 reddit items = 0.0150 (well under
    # SINGLE_CALL_MAX_USD, irrespective of the inflated actor reply).
    assert Decimal(state["phases"]["phase_1_research"]["cost_usd"]) == \
        Decimal("0.0150")

    from lib.logger import tail
    events = tail(mock_workspace, phase="research")
    drift = [e for e in events if e["event"] == "cost_drift_detected"]
    assert drift, "expected cost_drift_detected event for the inflated mock"


def test_non_numeric_actor_cost_is_ignored_server_derives(
    mock_workspace, mock_apify_client, monkeypatch
):
    """Plan 05.1-02 migration: a non-numeric actor `cost_usd` (e.g. the
    string 'not-a-number') is no longer billed and no longer raises
    BudgetSanityError. The drift-detection block silently swallows the
    parse failure (best-effort) and the recorded charge is the
    server-derived value."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    spoof = _SpoofingApifyClient(mock_apify_client, "not-a-number")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-bl02-str"],
        apify_client_factory=lambda: spoof,
        guard_factory=_make_guard_factory(),
    )

    assert rc == 0
    state = json.loads((mock_workspace / "pipeline_state.json").read_text())
    assert Decimal(state["phases"]["phase_1_research"]["cost_usd"]) == \
        Decimal("0.0150")


def test_legit_cost_records_server_derived_value(
    mock_workspace, mock_apify_client, monkeypatch
):
    """Plan 05.1-02 migration: the recorded charge is now the server-derived
    value (RATE_USD_PER_UNIT[reddit] × len(items)), not the actor-reported
    `run['cost_usd']` from _APIFY_COST_MAP. With 30 reddit fixture items
    @ $0.0005 each, expected = $0.0150."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-bl02-ok"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )

    assert rc == 0
    state = json.loads((mock_workspace / "pipeline_state.json").read_text())
    assert Decimal(state["phases"]["phase_1_research"]["cost_usd"]) == \
        Decimal("0.0150")


# ---------------------------------------------------------------------------
# WR-01 regression: ThreadPoolExecutor worker errors are logged + traced
# ---------------------------------------------------------------------------


class _RaisingApifyClient:
    """Apify mock that raises a generic OSError mid-flight."""

    def __init__(self, base):
        self._base = base
        self._datasets = base._datasets
        self.charged_total_usd = base.charged_total_usd

    def actor(self, actor_id):
        class _A:
            def call(self, run_input=None):
                raise OSError("simulated network failure")
        return _A()

    def dataset(self, dataset_id):
        return self._base.dataset(dataset_id)


def test_wr06_research_voice_acquires_workspace_lock_before_write(
    mock_workspace, mock_apify_client, monkeypatch
):
    """WR-06: research_voice must hold the workspace flock at the time of
    atomic_write_text — a concurrent classify_quotes / second
    research_voice instance must not clobber the per-canal output."""
    import fcntl

    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    held: dict[str, bool] = {"locked_during_write": False}
    real_atomic = research_voice.atomic_write_text

    def _spy(path, content, **kw):
        # If the workspace lock is held, attempting LOCK_NB on the same
        # lockfile must fail with BlockingIOError. We do that probe here
        # to assert the write happens INSIDE the with-workspace_lock block.
        lock_path = mock_workspace / ".run_tasks.lock"
        try:
            with open(lock_path, "a+") as f:
                fcntl.flock(f.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                fcntl.flock(f.fileno(), fcntl.LOCK_UN)
                held["locked_during_write"] = False
        except BlockingIOError:
            held["locked_during_write"] = True
        return real_atomic(path, content, **kw)

    monkeypatch.setattr(research_voice, "atomic_write_text", _spy)

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-wr06"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )
    assert rc == 0
    assert held["locked_during_write"], (
        "atomic_write_text must run while the workspace_lock is held"
    )


# ---------------------------------------------------------------------------
# BL-02 closure (Plan 05.1-02): server-side cost derivation
# ---------------------------------------------------------------------------
#
# Policy after this plan: the Apify charge forwarded to SyncExternalGuard.charge
# is ALWAYS `RATE_USD_PER_UNIT[canal] × len(items)`. Whatever the actor (or a
# malicious / mock client) returns in `run["cost_usd"]` is advisory only — used
# for drift detection, never for billing. This makes the $25 hard cap
# unspoofable from upstream.


class _CostOverrideMockClient:
    """Apify mock that overrides `run["cost_usd"]` AND can seed the dataset
    item count, decoupling the actor-reported cost from the real billable
    leaf-unit count. Used to prove server-side derivation is the sole input
    to `guard.charge`."""

    def __init__(self, base, *, override_cost, item_count=None):
        self._base = base
        self._override_cost = override_cost
        self._item_count = item_count
        self._datasets = base._datasets
        self.charged_total_usd = base.charged_total_usd

    def actor(self, actor_id):
        real = self._base.actor(actor_id)
        outer = self

        class _A:
            def call(self, run_input=None):
                run = real.call(run_input)
                run["cost_usd"] = outer._override_cost
                # Reseed the dataset with exactly N items if requested,
                # so server-side derivation = rate × N is deterministic.
                if outer._item_count is not None:
                    ds_id = run["defaultDatasetId"]
                    template = (outer._datasets[ds_id][0]
                                if outer._datasets[ds_id] else
                                {"id": "tmpl", "title": "stub",
                                 "selftext": "x" * 60, "score": 1,
                                 "author": "u", "permalink": "/x"})
                    seeded = []
                    for i in range(outer._item_count):
                        item = dict(template)
                        item["id"] = f"seed_{i:04d}"
                        # Keep text long enough to survive MIN_QUOTE_CHARS=40.
                        item["selftext"] = (
                            f"seeded item {i} " + "lorem ipsum dolor " * 4
                        )
                        item["author"] = f"seeded_user_{i}"
                        seeded.append(item)
                    outer._datasets[ds_id] = seeded
                return run

        return _A()

    def dataset(self, dataset_id):
        return self._base.dataset(dataset_id)


class TestBL02ServerSideCost:
    """Mock-supplied `cost_usd` cannot influence the budget guard.

    The charge is `RATE_USD_PER_UNIT[canal] × len(items)`, computed from
    the locked rate table on the server. Drift between actor-reported and
    server-derived cost is logged as `cost_drift_detected` but the recorded
    charge is always the server value.
    """

    def test_mock_cost_usd_is_ignored_in_favor_of_server_derived(
        self, mock_workspace, mock_apify_client, monkeypatch
    ):
        """Inflated mock cost ($99) must NOT determine the charge — the
        server-derived value (rate × len(items)) is authoritative.

        With reddit @ Decimal("0.0005") per post and 5 seeded items, the
        recorded charge is 0.0025 — well under the $10 SINGLE_CALL_MAX_USD
        ceiling, so the run succeeds (no BudgetSanityError) AND the charge
        is the server value, not $99."""
        monkeypatch.setenv("APIFY_TOKEN", "tk_test")
        cfg = _write_config(mock_workspace, ["reddit"], "quick")

        spoof = _CostOverrideMockClient(
            mock_apify_client,
            override_cost=Decimal("99.00"),
            item_count=5,
        )

        rc = research_voice.main(
            ["--workspace", str(mock_workspace), "--config", str(cfg),
             "--trace-id", "test-bl02-server-derived"],
            apify_client_factory=lambda: spoof,
            guard_factory=_make_guard_factory(),
        )

        assert rc == 0, "server-derived cost is sub-ceiling, run must succeed"

        # Server-derived: 0.0005 × 5 = 0.0025 (4-decimal Decimal-string).
        out = json.loads(
            (mock_workspace / "research" / "raw" / "reddit.json").read_text()
        )
        assert out["cost_usd"] == "0.0025", (
            f"expected server-derived 0.0025, got {out['cost_usd']!r}"
        )

        state = json.loads(
            (mock_workspace / "pipeline_state.json").read_text()
        )
        assert Decimal(state["phases"]["phase_1_research"]["cost_usd"]) == \
            Decimal("0.0025")

        # And the inflated $99 must not have leaked into the budget guard.
        assert spoof.charged_total_usd != Decimal("99.00")

    def test_negative_mock_cost_usd_does_not_credit_budget(
        self, mock_workspace, mock_apify_client, monkeypatch
    ):
        """Negative actor cost cannot credit the budget — server-side
        derivation produces a strictly non-negative value."""
        monkeypatch.setenv("APIFY_TOKEN", "tk_test")
        cfg = _write_config(mock_workspace, ["youtube"], "quick")

        spoof = _CostOverrideMockClient(
            mock_apify_client,
            override_cost=Decimal("-5.00"),
            item_count=10,
        )

        rc = research_voice.main(
            ["--workspace", str(mock_workspace), "--config", str(cfg),
             "--trace-id", "test-bl02-negative-ignored"],
            apify_client_factory=lambda: spoof,
            guard_factory=_make_guard_factory(),
        )

        assert rc == 0, "negative actor cost is ignored — run must succeed"

        # youtube @ 0.001 × 10 = 0.0100
        out = json.loads(
            (mock_workspace / "research" / "raw" / "youtube.json").read_text()
        )
        assert out["cost_usd"] == "0.0100", (
            f"expected server-derived 0.0100, got {out['cost_usd']!r}"
        )

        state = json.loads(
            (mock_workspace / "pipeline_state.json").read_text()
        )
        recorded = Decimal(state["phases"]["phase_1_research"]["cost_usd"])
        assert recorded == Decimal("0.0100")
        assert recorded > 0, "negative actor cost must not produce a credit"

    def test_zero_items_charges_zero(
        self, mock_workspace, mock_apify_client, monkeypatch
    ):
        """When the actor returns no items the server-derived charge is 0
        regardless of what the actor claims in `run['cost_usd']`."""
        monkeypatch.setenv("APIFY_TOKEN", "tk_test")
        cfg = _write_config(mock_workspace, ["reddit"], "quick")

        spoof = _CostOverrideMockClient(
            mock_apify_client,
            override_cost=Decimal("3.50"),
            item_count=0,
        )

        rc = research_voice.main(
            ["--workspace", str(mock_workspace), "--config", str(cfg),
             "--trace-id", "test-bl02-zero-items"],
            apify_client_factory=lambda: spoof,
            guard_factory=_make_guard_factory(),
        )

        assert rc == 0
        out = json.loads(
            (mock_workspace / "research" / "raw" / "reddit.json").read_text()
        )
        assert out["cost_usd"] == "0.0000", (
            f"expected 0.0000 with zero items, got {out['cost_usd']!r}"
        )

        state = json.loads(
            (mock_workspace / "pipeline_state.json").read_text()
        )
        assert Decimal(state["phases"]["phase_1_research"]["cost_usd"]) == \
            Decimal("0")

    def test_cost_drift_event_emitted_when_actor_disagrees(
        self, mock_workspace, mock_apify_client, monkeypatch
    ):
        """When actor-reported cost diverges from server-derived by >20%,
        a `cost_drift_detected` audit event is emitted. The recorded charge
        is still the server-derived value."""
        monkeypatch.setenv("APIFY_TOKEN", "tk_test")
        cfg = _write_config(mock_workspace, ["reddit"], "quick")

        # 5 reddit items → server = 0.0025; actor claims 0.10 → drift = 39×.
        spoof = _CostOverrideMockClient(
            mock_apify_client,
            override_cost=Decimal("0.10"),
            item_count=5,
        )

        rc = research_voice.main(
            ["--workspace", str(mock_workspace), "--config", str(cfg),
             "--trace-id", "test-bl02-drift"],
            apify_client_factory=lambda: spoof,
            guard_factory=_make_guard_factory(),
        )

        assert rc == 0

        from lib.logger import tail
        events = tail(mock_workspace, phase="research")
        drift = [e for e in events if e["event"] == "cost_drift_detected"]
        assert drift, (
            f"expected cost_drift_detected event, got "
            f"{[e['event'] for e in events]}"
        )
        assert drift[0]["server_derived"] == "0.0025"
        assert drift[0]["actor_reported"] == "0.10"

        # Recorded charge is still the server value.
        state = json.loads(
            (mock_workspace / "pipeline_state.json").read_text()
        )
        assert Decimal(state["phases"]["phase_1_research"]["cost_usd"]) == \
            Decimal("0.0025")


def test_worker_runtime_error_is_logged_with_traceback(
    mock_workspace, mock_apify_client, monkeypatch
):
    """WR-01: a non-budget exception in run_apify_scrape must produce a
    `scrape_runtime_error` jsonl event including a traceback, instead of
    falling silently into the bare except: pragma."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    raiser = _RaisingApifyClient(mock_apify_client)

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-wr01"],
        apify_client_factory=lambda: raiser,
        guard_factory=_make_guard_factory(),
    )

    assert rc == research_voice.EXIT_RUNTIME

    from lib.logger import tail
    events = tail(mock_workspace, phase="research")
    runtime = [e for e in events if e["event"] == "scrape_runtime_error"]
    assert runtime, f"expected scrape_runtime_error event in {[e['event'] for e in events]}"
    assert runtime[0]["error"] == "OSError"
    assert "traceback" in runtime[0]
    assert "simulated network failure" in runtime[0]["traceback"]


# ===========================================================================
# Plan 08.5-03: pre-PII langdetect + zero-result events
# ===========================================================================
#
# BUG-7 closure: language detection is hoisted into research_voice
# (`_postprocess_apify_run` step) ANTES de PII strip + Gemini embedding —
# espanhol/inglês quotes get dropped at the scrape boundary. Saves 25% of
# Gemini tokens on the Phase 9 fixture (~10/40 items dropped early).
#
# BUG-2 closure: zero-result scrape conditions emit structured events.
#   - `scrape_yielded_zero` when n_brutos > 0 AND len(kept) == 0
#   - `scrape_empty_result` when n_brutos == 0 AND status == "SUCCEEDED"
# Both are warnings (non-fatal). The orchestrator merges logs and surfaces
# them to the operator instead of accepting silent zero-quote payloads.


class _ItemSeedingApifyClient:
    """Apify mock that overrides the dataset items returned by `actor.call()`
    with a caller-supplied list. Used to inject ES/EN-mixed fixtures without
    touching the on-disk fixture files. The downstream
    `client.dataset(ds_id).list_items().items` call resolves through the
    underlying base client because this wrapper proxies `_datasets`.
    """

    def __init__(self, base, items: list[dict], status: str = "SUCCEEDED"):
        self._base = base
        self._items = items
        self._status = status
        self._datasets = base._datasets
        self.charged_total_usd = base.charged_total_usd

    def actor(self, actor_id):
        outer = self

        class _A:
            def call(self, run_input=None):
                run_idx = len(outer._datasets)
                run_id = f"seed-run-{actor_id.replace('/', '-')}-{run_idx}"
                outer._datasets[run_id] = list(outer._items)
                return {
                    "id": run_id,
                    "status": outer._status,
                    "defaultDatasetId": run_id,
                    "usage": {"ACTOR_COMPUTE_UNITS": 0.0},
                    "cost_usd": Decimal("0.0010"),
                }

        return _A()

    def dataset(self, dataset_id):
        return self._base.dataset(dataset_id)


# A1 — filter_pt_quotes returns (kept, n_dropped) with PT-PT flagged.
def test_filter_pt_quotes_drops_non_pt_and_flags_pt_pt():
    """RED: research_voice.filter_pt_quotes must exist as a module-level
    helper. Feed 6 quotes (3 PT-BR, 1 ES, 1 EN, 1 PT-PT marker) and assert
    keeps==4 (3 BR + 1 PT-PT-flagged), n_dropped == 2."""
    quotes = [
        {"texto": "Sentindo perda de massa muscular depois dos cinquenta e cinco, fica dificil ate carregar mercado.",
         "canal": "reddit", "raw_id": "br_1"},
        {"texto": "Acordo cansado e termino o dia exausto, sem energia pra brincar com os netos no fim de semana.",
         "canal": "reddit", "raw_id": "br_2"},
        {"texto": "Subir tres lances de escada virou um martirio, paro no meio, sinto tontura, coracao acelera demais.",
         "canal": "reddit", "raw_id": "br_3"},
        {"texto": "Tengo veintiocho anos y trabajo remoto, estoy pensando en mudarme a otra ciudad por trabajo.",
         "canal": "reddit", "raw_id": "es_1"},
        {"texto": "I am tired of tuna, looking for a good sardine brand I can recommend to my friends and family.",
         "canal": "reddit", "raw_id": "en_1"},
        {"texto": "Apanhei o autocarro para o centro da cidade hoje de manha porque o frigorifico avariou completamente.",
         "canal": "reddit", "raw_id": "ptpt_1"},
    ]
    kept, n_dropped = research_voice.filter_pt_quotes(quotes)
    assert n_dropped == 2, f"expected 2 dropped (1 ES + 1 EN), got {n_dropped}"
    assert len(kept) == 4, f"expected 4 kept (3 BR + 1 PT-PT), got {len(kept)}"
    raw_ids = {q["raw_id"] for q in kept}
    assert raw_ids == {"br_1", "br_2", "br_3", "ptpt_1"}


# A2 — PT-PT quote in result has q["flag"] == "pt-pt-suspeito".
def test_filter_pt_quotes_marks_pt_pt_with_flag():
    """RED: the PT-PT quote must carry q['flag'] = 'pt-pt-suspeito' so
    downstream classify_quotes [7] idioma check still observes it."""
    quotes = [
        {"texto": "Apanhei o autocarro para o centro da cidade hoje de manha porque o frigorifico avariou completamente.",
         "canal": "reddit", "raw_id": "ptpt_1"},
    ]
    kept, n_dropped = research_voice.filter_pt_quotes(quotes)
    assert n_dropped == 0
    assert len(kept) == 1
    assert kept[0].get("flag") == "pt-pt-suspeito"


# A3 — payload["n_quotes_removidas_idioma"] populated end-to-end.
def test_payload_includes_n_quotes_removidas_idioma(
    mock_workspace, mock_apify_client, monkeypatch
):
    """RED: end-to-end run with mixed-language fixture; payload must surface
    `n_quotes_removidas_idioma` between `n_brutos` and `n_aceitos`, and
    `n_aceitos` must reflect only PT-BR + PT-PT survivors."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    items = [
        # 3 PT-BR
        {"id": "rd_br_1", "title": "Perda de massa muscular",
         "selftext": "Sentindo perda de massa muscular depois dos cinquenta e cinco anos, fica dificil ate carregar mercado.",
         "score": 10, "author": "u1", "permalink": "/r/x/1"},
        {"id": "rd_br_2", "title": "Cansaco constante",
         "selftext": "Acordo cansado e termino o dia exausto, sem energia pra brincar com os netos no fim de semana de jeito nenhum.",
         "score": 8, "author": "u2", "permalink": "/r/x/2"},
        {"id": "rd_br_3", "title": "Forca nas pernas",
         "selftext": "Subir tres lances de escada virou um martirio, paro no meio, sinto tontura e o coracao acelera demais.",
         "score": 12, "author": "u3", "permalink": "/r/x/3"},
        # 2 ES — must be dropped pre-PII
        {"id": "rd_es_1", "title": "Mudanza de ciudad",
         "selftext": "Tengo veintiocho anos y trabajo remoto, estoy pensando en mudarme a otra ciudad por trabajo este ano.",
         "score": 4, "author": "es1", "permalink": "/r/y/1"},
        {"id": "rd_es_2", "title": "Buena zona",
         "selftext": "Busco una zona segura, con buenos restaurantes y transporte publico cercano para vivir tranquilo.",
         "score": 3, "author": "es2", "permalink": "/r/y/2"},
        # 2 EN — must be dropped pre-PII
        {"id": "rd_en_1", "title": "Sardine brands",
         "selftext": "I am tired of tuna, looking for a good sardine brand I can recommend to my friends and family.",
         "score": 5, "author": "en1", "permalink": "/r/z/1"},
        {"id": "rd_en_2", "title": "Mewing experience",
         "selftext": "Started mewing six weeks ago, tongue on roof of mouth, lips closed, breathing through the nose.",
         "score": 6, "author": "en2", "permalink": "/r/z/2"},
    ]
    seeded = _ItemSeedingApifyClient(mock_apify_client, items)

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-pt-filter-A3"],
        apify_client_factory=lambda: seeded,
        guard_factory=_make_guard_factory(),
    )
    assert rc == 0
    out = json.loads(
        (mock_workspace / "research" / "raw" / "reddit.json").read_text()
    )
    assert out["n_brutos"] == 7
    assert out["n_quotes_removidas_idioma"] == 4, (
        f"expected 4 dropped (2 ES + 2 EN), got {out.get('n_quotes_removidas_idioma')}"
    )
    assert out["n_aceitos"] == 3, (
        f"expected 3 PT-BR survivors, got {out.get('n_aceitos')}"
    )


# A4 — call-order: filter_pt_quotes runs BEFORE scrub_quotes.
def test_filter_pt_quotes_runs_before_scrub_quotes(
    mock_workspace, mock_apify_client, monkeypatch
):
    """RED: order assertion — wrap both functions with sentinels and assert
    filter_pt_quotes was called BEFORE scrub_quotes (BUG-7 regression pin)."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    call_order: list[str] = []

    real_filter = research_voice.filter_pt_quotes
    real_scrub = research_voice.scrub_quotes

    def _spy_filter(quotes):
        call_order.append("filter_pt_quotes")
        return real_filter(quotes)

    def _spy_scrub(quotes):
        call_order.append("scrub_quotes")
        return real_scrub(quotes)

    monkeypatch.setattr(research_voice, "filter_pt_quotes", _spy_filter)
    monkeypatch.setattr(research_voice, "scrub_quotes", _spy_scrub)

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-pt-filter-A4"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )
    assert rc == 0
    assert call_order, "neither helper was called"
    assert "filter_pt_quotes" in call_order
    assert "scrub_quotes" in call_order
    assert call_order.index("filter_pt_quotes") < call_order.index("scrub_quotes"), (
        f"filter_pt_quotes must run before scrub_quotes; got order: {call_order}"
    )


# A5 — scrape_yielded_zero event emitted when all items fail langdetect.
def test_scrape_yielded_zero_event_when_all_non_pt(
    mock_workspace, mock_apify_client, monkeypatch
):
    """RED: when n_brutos > 0 AND len(kept) == 0 (all dropped by langdetect+PII),
    emit `scrape_yielded_zero` event with n_brutos count + canal + reason."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    # 5 ES items, all should fail langdetect.
    items = [
        {"id": f"rd_es_{i}", "title": "ES",
         "selftext": ("Tengo treinta anos y trabajo en una empresa internacional, "
                      "busco mudarme a otra zona del pais por motivos personales " + str(i)),
         "score": 1, "author": f"es{i}", "permalink": f"/r/x/{i}"}
        for i in range(5)
    ]
    seeded = _ItemSeedingApifyClient(mock_apify_client, items)

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-pt-filter-A5"],
        apify_client_factory=lambda: seeded,
        guard_factory=_make_guard_factory(),
    )
    assert rc == 0

    from lib.logger import tail
    events = tail(mock_workspace, phase="research")
    zero = [e for e in events if e["event"] == "scrape_yielded_zero"]
    assert zero, (
        f"expected scrape_yielded_zero event, got {[e['event'] for e in events]}"
    )
    assert zero[0]["canal"] == "reddit"
    assert zero[0]["n_brutos"] == 5
    assert zero[0].get("trace_id") == "test-trace-pt-filter-A5"


# A6 — scrape_empty_result event emitted when actor returns 0 items.
def test_scrape_empty_result_event_when_zero_items(
    mock_workspace, mock_apify_client, monkeypatch
):
    """RED: when n_brutos == 0 AND run.status == 'SUCCEEDED', emit
    `scrape_empty_result` event with run_id + canal + hint."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    seeded = _ItemSeedingApifyClient(mock_apify_client, items=[], status="SUCCEEDED")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-pt-filter-A6"],
        apify_client_factory=lambda: seeded,
        guard_factory=_make_guard_factory(),
    )
    assert rc == 0

    from lib.logger import tail
    events = tail(mock_workspace, phase="research")
    empty = [e for e in events if e["event"] == "scrape_empty_result"]
    assert empty, (
        f"expected scrape_empty_result event, got {[e['event'] for e in events]}"
    )
    assert empty[0]["canal"] == "reddit"
    assert empty[0].get("trace_id") == "test-trace-pt-filter-A6"


# A7 — Apify still charged for raw items even when all are language-dropped.
def test_apify_charged_on_raw_items_even_when_all_idioma_dropped(
    mock_workspace, mock_apify_client, monkeypatch
):
    """RED: server-derived charge is RATE × len(items) — Apify already billed
    for the raw scrape, so we charge for what was returned regardless of
    downstream language drops. Documents: dropping early saves Gemini tokens
    but does NOT refund Apify spend."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    items = [
        {"id": f"rd_es_{i}", "title": "ES",
         "selftext": ("Tengo treinta anos y trabajo en una empresa internacional, "
                      "busco mudarme a otra zona del pais por motivos personales " + str(i)),
         "score": 1, "author": f"es{i}", "permalink": f"/r/x/{i}"}
        for i in range(5)
    ]
    seeded = _ItemSeedingApifyClient(mock_apify_client, items)

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-pt-filter-A7"],
        apify_client_factory=lambda: seeded,
        guard_factory=_make_guard_factory(),
    )
    assert rc == 0
    state = json.loads((mock_workspace / "pipeline_state.json").read_text())
    cost = Decimal(state["phases"]["phase_1_research"]["cost_usd"])
    # 5 reddit items × 0.0005 = 0.0025 — full Apify spend even though
    # all items got dropped by langdetect downstream.
    assert cost == Decimal("0.0025"), (
        f"expected full apify charge 0.0025 for 5 raw items, got {cost}"
    )


# A8 — Resume safety: pre-existing per-canal file with new payload field is
# treated as cache_hit_local and skipped.
def test_resume_skips_when_payload_has_new_idioma_field(
    mock_workspace, mock_apify_client, monkeypatch
):
    """RED: pre-existing <canal>.json — even with the new
    `n_quotes_removidas_idioma` field — must be honored as cache_hit_local
    and skipped. Regression-pin for the resume codepath since this plan
    changes the payload shape."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    raw_dir = mock_workspace / "research" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    pre_existing = {
        "canal": "reddit",
        "actor": "trudax/reddit-scraper-lite",
        "n_brutos": 10,
        "n_quotes_removidas_idioma": 3,
        "n_aceitos": 6,
        "n_quotes_removidas_lgpd": 1,
        "cost_usd": "0.0050",
        "trace_id": "previous-run",
        "quotes": [],
    }
    (raw_dir / "reddit.json").write_text(
        json.dumps(pre_existing, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-pt-filter-A8"],
        apify_client_factory=lambda: mock_apify_client,
        guard_factory=_make_guard_factory(),
    )
    assert rc == 0

    # Pre-existing file must be untouched.
    after = json.loads((raw_dir / "reddit.json").read_text())
    assert after == pre_existing, "pre-existing payload was mutated on resume"

    # cache_hit_local event must have been emitted for reddit.
    from lib.logger import tail
    events = tail(mock_workspace, phase="research")
    hits = [e for e in events
            if e["event"] == "cache_hit_local" and e.get("canal") == "reddit"]
    assert hits, "expected cache_hit_local event for reddit on resume"
