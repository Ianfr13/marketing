"""Tests for scripts/research_apify_pull.py — orphan-dataset ingest CLI (Plan 08.5-02).

Closes PESQUISAR-GAPS G1 (raw files never materialized), G6 (cost not registered
retroactively), and BUG-3 (no fallback when actors 404). The CLI takes an
existing Apify dataset id and writes it to the workspace in the exact shape
research_voice.run_apify_scrape produces — so when the agent goes off-piste
(as it did 2026-05-07 with 4 orphan SUCCEEDED runs at $0.45 actual cost) the
operator has a recovery path that does NOT re-scrape and DOES register the
retroactive cost via SyncExternalGuard.charge.

Coverage (10 tests, all DI — no network):
  Test 1: happy path — EXIT_OK + <ws>/research/raw/<canal>.json on disk
  Test 2: payload has all 8 required keys
  Test 3: payload["actor"] == ACTORS[canal] (dynamic, not hardcoded)
  Test 4: payload["cost_usd"] == server-derived (RATE × n_items)
  Test 5: PII strip ran — CPF-bearing quote dropped, removed counter ≥ 1
  Test 6: SyncExternalGuard.charge invoked with correct args (CapturingGuard)
  Test 7: resume safety — second invocation emits cache_hit_local, no re-charge
  Test 8: unknown canal → EXIT_MISSING + stderr message
  Test 9: dataset_factory raising RuntimeError → EXIT_RUNTIME
  Test 10: empty dataset → EXIT_OK with zero counters + dataset_empty event
"""
from __future__ import annotations

import json
import sys
from decimal import Decimal
from pathlib import Path

import pytest

# Make scripts/ + lib/ importable.
SKILL_DIR = Path(__file__).resolve().parent.parent.parent / "skills" / "generate-ad"
SCRIPTS_DIR = SKILL_DIR / "scripts"
for p in (str(SKILL_DIR), str(SCRIPTS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

FIXTURE_PATH = (
    Path(__file__).parent
    / "fixtures"
    / "apify_responses"
    / "reddit_dataset_gC8VH2zW37gWcClGw.json"
)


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


def _load_real_items() -> list[dict]:
    return list(json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))["items"])


def _real_dataset_factory(_dataset_id: str) -> list[dict]:
    return _load_real_items()


class CapturingGuard:
    """Records every charge() call so tests can assert on provider/amount/phase.

    Mirrors the SyncExternalGuard surface used by research_apify_pull.pull_dataset
    (charge + rate_limit_sync). Does NOT touch pipeline_state or the persisted
    breaker file — pure in-memory.
    """

    def __init__(self) -> None:
        self.charges: list[dict] = []

    def charge(self, *, provider: str, amount_usd: Decimal, phase: str,
               trace_id: str | None) -> None:
        self.charges.append({
            "provider": provider,
            "amount_usd": amount_usd,
            "phase": phase,
            "trace_id": trace_id,
        })

    class _NoopCM:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

    def rate_limit_sync(self, _provider: str):
        return CapturingGuard._NoopCM()


def _make_capturing_guard_factory(captured: list[CapturingGuard]):
    def _factory(_workspace: Path) -> CapturingGuard:
        g = CapturingGuard()
        captured.append(g)
        return g

    return _factory


# ---------------------------------------------------------------------------
# Test 1: happy path
# ---------------------------------------------------------------------------


def test_happy_path_writes_canal_json(mock_workspace):
    import research_apify_pull

    captured: list[CapturingGuard] = []
    rc = research_apify_pull.main(
        ["--dataset-id", "gC8VH2zW37gWcClGw",
         "--canal", "reddit",
         "--workspace", str(mock_workspace),
         "--trace-id", "test-trace-pull-001"],
        dataset_factory=_real_dataset_factory,
        guard_factory=_make_capturing_guard_factory(captured),
    )

    assert rc == research_apify_pull.EXIT_OK
    out_path = mock_workspace / "research" / "raw" / "reddit.json"
    assert out_path.exists(), f"missing {out_path}"


# ---------------------------------------------------------------------------
# Test 2: payload schema parity with research_voice
# ---------------------------------------------------------------------------


def test_payload_has_all_required_keys(mock_workspace):
    import research_apify_pull

    captured: list[CapturingGuard] = []
    research_apify_pull.main(
        ["--dataset-id", "gC8VH2zW37gWcClGw",
         "--canal", "reddit",
         "--workspace", str(mock_workspace),
         "--trace-id", "test-trace-pull-002"],
        dataset_factory=_real_dataset_factory,
        guard_factory=_make_capturing_guard_factory(captured),
    )

    payload = json.loads(
        (mock_workspace / "research" / "raw" / "reddit.json").read_text()
    )
    expected_keys = {
        "canal", "actor", "n_brutos", "n_aceitos",
        "n_quotes_removidas_lgpd", "cost_usd", "trace_id", "quotes",
        # Plan 08.5-03 (BUG-7): pre-PII langdetect drop counter.
        "n_quotes_removidas_idioma",
    }
    assert set(payload.keys()) == expected_keys, (
        f"missing/extra keys: {expected_keys ^ set(payload.keys())}"
    )


# ---------------------------------------------------------------------------
# Test 3: actor id is read from ACTORS dynamically (no hardcode)
# ---------------------------------------------------------------------------


def test_actor_id_matches_ACTORS_lookup(mock_workspace):
    import research_apify_pull
    from lib.research_sources import ACTORS

    captured: list[CapturingGuard] = []
    research_apify_pull.main(
        ["--dataset-id", "gC8VH2zW37gWcClGw",
         "--canal", "reddit",
         "--workspace", str(mock_workspace),
         "--trace-id", "test-trace-pull-003"],
        dataset_factory=_real_dataset_factory,
        guard_factory=_make_capturing_guard_factory(captured),
    )

    payload = json.loads(
        (mock_workspace / "research" / "raw" / "reddit.json").read_text()
    )
    assert payload["actor"] == ACTORS["reddit"]


# ---------------------------------------------------------------------------
# Test 4: cost_usd is server-derived (RATE × n_items, not actor-reported)
# ---------------------------------------------------------------------------


def test_cost_usd_is_server_derived(mock_workspace):
    import research_apify_pull
    from lib.research_sources import RATE_USD_PER_UNIT

    captured: list[CapturingGuard] = []
    research_apify_pull.main(
        ["--dataset-id", "gC8VH2zW37gWcClGw",
         "--canal", "reddit",
         "--workspace", str(mock_workspace),
         "--trace-id", "test-trace-pull-004"],
        dataset_factory=_real_dataset_factory,
        guard_factory=_make_capturing_guard_factory(captured),
    )

    payload = json.loads(
        (mock_workspace / "research" / "raw" / "reddit.json").read_text()
    )
    expected = (
        Decimal(31) * RATE_USD_PER_UNIT["reddit"]
    ).quantize(Decimal("0.0001"))
    assert payload["cost_usd"] == f"{expected:.4f}"
    assert payload["cost_usd"] == "0.0155"  # explicit anchor for plan §verify


# ---------------------------------------------------------------------------
# Test 5: PII strip applied — CPF-bearing item dropped
# ---------------------------------------------------------------------------


def test_pii_strip_removes_cpf_quote(mock_workspace):
    import research_apify_pull

    captured: list[CapturingGuard] = []
    research_apify_pull.main(
        ["--dataset-id", "gC8VH2zW37gWcClGw",
         "--canal", "reddit",
         "--workspace", str(mock_workspace),
         "--trace-id", "test-trace-pull-005"],
        dataset_factory=_real_dataset_factory,
        guard_factory=_make_capturing_guard_factory(captured),
    )

    payload = json.loads(
        (mock_workspace / "research" / "raw" / "reddit.json").read_text()
    )
    assert payload["n_quotes_removidas_lgpd"] >= 1, (
        "expected ≥1 quote removed by PII filter (fixture rd_off_07 carries CPF)"
    )
    # Specifically: no surviving quote should reference rd_off_07's raw_id.
    assert all(
        q.get("raw_id") != "rd_off_07" for q in payload["quotes"]
    ), "CPF-bearing quote rd_off_07 leaked past PII filter"


# ---------------------------------------------------------------------------
# Test 6: SyncExternalGuard.charge invoked with correct args
# ---------------------------------------------------------------------------


def test_charge_invoked_with_apify_provider(mock_workspace):
    import research_apify_pull
    from lib.research_sources import RATE_USD_PER_UNIT

    captured: list[CapturingGuard] = []
    research_apify_pull.main(
        ["--dataset-id", "gC8VH2zW37gWcClGw",
         "--canal", "reddit",
         "--workspace", str(mock_workspace),
         "--trace-id", "test-trace-pull-006"],
        dataset_factory=_real_dataset_factory,
        guard_factory=_make_capturing_guard_factory(captured),
    )

    assert len(captured) == 1, "guard_factory called wrong number of times"
    g = captured[0]
    assert len(g.charges) == 1, f"expected 1 charge, got {len(g.charges)}"
    c = g.charges[0]
    assert c["provider"] == "apify"
    assert c["phase"] == "phase_1_research"
    assert c["trace_id"] == "test-trace-pull-006"
    assert c["amount_usd"] == (
        Decimal(31) * RATE_USD_PER_UNIT["reddit"]
    ).quantize(Decimal("0.0001"))


# ---------------------------------------------------------------------------
# Test 7: resume safety — second call is idempotent
# ---------------------------------------------------------------------------


def test_resume_emits_cache_hit_no_recharge(mock_workspace):
    import research_apify_pull
    from lib.logger import tail

    # First call: writes file + charges.
    captured1: list[CapturingGuard] = []
    rc1 = research_apify_pull.main(
        ["--dataset-id", "gC8VH2zW37gWcClGw",
         "--canal", "reddit",
         "--workspace", str(mock_workspace),
         "--trace-id", "test-trace-pull-007a"],
        dataset_factory=_real_dataset_factory,
        guard_factory=_make_capturing_guard_factory(captured1),
    )
    assert rc1 == research_apify_pull.EXIT_OK
    assert len(captured1[0].charges) == 1

    # Second call on the same workspace: no re-charge, cache_hit_local emitted.
    captured2: list[CapturingGuard] = []
    rc2 = research_apify_pull.main(
        ["--dataset-id", "gC8VH2zW37gWcClGw",
         "--canal", "reddit",
         "--workspace", str(mock_workspace),
         "--trace-id", "test-trace-pull-007b"],
        dataset_factory=_real_dataset_factory,
        guard_factory=_make_capturing_guard_factory(captured2),
    )
    assert rc2 == research_apify_pull.EXIT_OK
    assert len(captured2[0].charges) == 0, (
        "second call must NOT re-charge — output already on disk"
    )

    events = tail(mock_workspace, phase="research")
    assert any(
        e.get("event") == "cache_hit_local"
        and e.get("trace_id") == "test-trace-pull-007b"
        for e in events
    ), f"no cache_hit_local event for resume call: {[e.get('event') for e in events]}"


# ---------------------------------------------------------------------------
# Test 8: unknown canal → EXIT_MISSING + stderr message
# ---------------------------------------------------------------------------


def test_unknown_canal_returns_exit_missing(mock_workspace, capsys):
    import research_apify_pull

    captured: list[CapturingGuard] = []
    rc = research_apify_pull.main(
        ["--dataset-id", "anything",
         "--canal", "myspace",
         "--workspace", str(mock_workspace),
         "--trace-id", "test-trace-pull-008"],
        dataset_factory=_real_dataset_factory,
        guard_factory=_make_capturing_guard_factory(captured),
    )
    assert rc == research_apify_pull.EXIT_MISSING
    err = capsys.readouterr().err
    assert "myspace" in err or "unknown canal" in err.lower(), (
        f"stderr does not flag unknown canal: {err!r}"
    )


# ---------------------------------------------------------------------------
# Test 9: dataset_factory raising RuntimeError → EXIT_RUNTIME (not BUDGET)
# ---------------------------------------------------------------------------


def test_dataset_factory_runtime_error_returns_exit_runtime(mock_workspace):
    import research_apify_pull

    def _explode(_did: str) -> list[dict]:
        raise RuntimeError("apify api 503 — service unavailable")

    captured: list[CapturingGuard] = []
    rc = research_apify_pull.main(
        ["--dataset-id", "gC8VH2zW37gWcClGw",
         "--canal", "reddit",
         "--workspace", str(mock_workspace),
         "--trace-id", "test-trace-pull-009"],
        dataset_factory=_explode,
        guard_factory=_make_capturing_guard_factory(captured),
    )
    assert rc == research_apify_pull.EXIT_RUNTIME
    # No charge should have been recorded — error happens before guard.charge.
    assert all(len(g.charges) == 0 for g in captured)


# ---------------------------------------------------------------------------
# Test 10: empty dataset → EXIT_OK + dataset_empty event + zero counters
# ---------------------------------------------------------------------------


def test_empty_dataset_emits_dataset_empty_event(mock_workspace):
    import research_apify_pull
    from lib.logger import tail

    def _empty(_did: str) -> list[dict]:
        return []

    captured: list[CapturingGuard] = []
    rc = research_apify_pull.main(
        ["--dataset-id", "empty_dataset_id",
         "--canal", "reddit",
         "--workspace", str(mock_workspace),
         "--trace-id", "test-trace-pull-010"],
        dataset_factory=_empty,
        guard_factory=_make_capturing_guard_factory(captured),
    )
    assert rc == research_apify_pull.EXIT_OK

    payload = json.loads(
        (mock_workspace / "research" / "raw" / "reddit.json").read_text()
    )
    assert payload["n_brutos"] == 0
    assert payload["n_aceitos"] == 0
    assert payload["cost_usd"] == "0.0000"
    assert payload["quotes"] == []

    # No charge for an empty pull (no work happened).
    assert len(captured[0].charges) == 0

    events = tail(mock_workspace, phase="research")
    assert any(e.get("event") == "dataset_empty" for e in events), (
        f"no dataset_empty event: {[e.get('event') for e in events]}"
    )
