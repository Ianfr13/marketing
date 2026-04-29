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
    # Mock charged total is the sum of _APIFY_COST_MAP for the 2 channels: 0.30 + 0.15
    assert cost == Decimal("0.45")
    assert mock_apify_client.charged_total_usd == cost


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


def test_negative_cost_usd_is_refused(mock_workspace, mock_apify_client, monkeypatch):
    """BL-02: a negative cost_usd from the actor must NOT credit the budget;
    the orchestrator must surface it as a runtime error and emit a
    cost_sanity_violation audit event."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    spoof = _SpoofingApifyClient(mock_apify_client, Decimal("-5.00"))

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-bl02-neg"],
        apify_client_factory=lambda: spoof,
        guard_factory=_make_guard_factory(),
    )

    assert rc == research_voice.EXIT_RUNTIME, \
        "negative cost_usd must NOT silently pass; expected EXIT_RUNTIME"

    from lib.logger import tail
    events = tail(mock_workspace, phase="research")
    sanity = [e for e in events if e["event"] == "cost_sanity_violation"]
    assert sanity, "expected cost_sanity_violation event"
    assert sanity[0]["reason"] == "negative"

    # Reddit output must NOT have been written (the failure happened before
    # atomic_write_text).
    assert not (mock_workspace / "research" / "raw" / "reddit.json").exists()


def test_inflated_cost_usd_is_refused(mock_workspace, mock_apify_client, monkeypatch):
    """BL-02: a cost_usd > SINGLE_CALL_MAX_USD ($10) is rejected before
    being forwarded to guard.charge — defense in depth on the $25 cap."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    spoof = _SpoofingApifyClient(mock_apify_client, Decimal("999.99"))

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-bl02-inf"],
        apify_client_factory=lambda: spoof,
        guard_factory=_make_guard_factory(),
    )

    assert rc == research_voice.EXIT_RUNTIME

    from lib.logger import tail
    events = tail(mock_workspace, phase="research")
    sanity = [e for e in events if e["event"] == "cost_sanity_violation"]
    assert sanity, "expected cost_sanity_violation event"
    assert sanity[0]["reason"] == "exceeds_ceiling"


def test_non_numeric_cost_usd_is_refused(mock_workspace, mock_apify_client, monkeypatch):
    """BL-02: actor returning a non-numeric cost_usd (e.g. 'lots') must
    raise BudgetSanityError, not silently default to 0."""
    monkeypatch.setenv("APIFY_TOKEN", "tk_test")
    cfg = _write_config(mock_workspace, ["reddit"], "quick")

    spoof = _SpoofingApifyClient(mock_apify_client, "not-a-number")

    rc = research_voice.main(
        ["--workspace", str(mock_workspace), "--config", str(cfg),
         "--trace-id", "test-trace-bl02-str"],
        apify_client_factory=lambda: spoof,
        guard_factory=_make_guard_factory(),
    )

    assert rc == research_voice.EXIT_RUNTIME

    from lib.logger import tail
    events = tail(mock_workspace, phase="research")
    sanity = [e for e in events if e["event"] == "cost_sanity_violation"]
    assert sanity, "expected cost_sanity_violation event"
    assert sanity[0]["reason"] == "non_numeric"


def test_legit_cost_under_ceiling_still_charges(
    mock_workspace, mock_apify_client, monkeypatch
):
    """BL-02 sanity-check: a legitimate sub-ceiling cost still flows through
    to guard.charge (regression guard against the validation being too
    strict)."""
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
    assert Decimal(state["phases"]["phase_1_research"]["cost_usd"]) == Decimal("0.30")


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
