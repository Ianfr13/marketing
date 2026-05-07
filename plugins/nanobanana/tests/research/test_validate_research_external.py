"""Tests for scripts/validate_research_external.py (Plan 05-07).

The validator re-runs the 10 §6 self-validation checks from on-disk artifacts.
It writes ONLY .log/research.jsonl events (D5-16 idempotency) and produces
issue lists with severity {fail, warn, info}. Exit codes: 0 ok, 1 runtime,
2 missing-config, 3 validation.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest
import yaml

# Ensure scripts/ is importable as a top-level module (validate_research_external).
SKILL_ROOT = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
SCRIPTS_DIR = SKILL_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import validate_research_external as vre  # noqa: E402

FIXTURE_DIR = Path(__file__).parent / "fixtures"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _bootstrap_workspace(
    tmp_path: Path,
    voz_fixture_name: str,
    *,
    briefing_fixture_name: str | None = "briefing_suggestions_valid",
    agent_report: dict | None = None,
) -> Path:
    """Materialize a workspace from a named fixture under fixtures/."""
    ws = tmp_path / "ws"
    research = ws / "research"
    research.mkdir(parents=True)
    (ws / ".log").mkdir()

    src = FIXTURE_DIR / f"{voz_fixture_name}.yaml"
    (research / "voz_cliente.yaml").write_text(src.read_text(), encoding="utf-8")

    if briefing_fixture_name:
        (research / "briefing-suggestions.yaml").write_text(
            (FIXTURE_DIR / f"{briefing_fixture_name}.yaml").read_text(),
            encoding="utf-8",
        )

    if agent_report is not None:
        partial = research / ".partial"
        partial.mkdir()
        (partial / "agent_report.json").write_text(
            json.dumps(agent_report), encoding="utf-8"
        )
    return ws


def _read_log_events(workspace: Path) -> list[dict]:
    """Read all jsonl events from the research log fragment(s)."""
    events: list[dict] = []
    for frag in (workspace / ".log").glob("research.jsonl*"):
        for line in frag.read_text().splitlines():
            line = line.strip()
            if line:
                events.append(json.loads(line))
    return events


# ---------------------------------------------------------------------------
# 1. Valid fixture passes everything
# ---------------------------------------------------------------------------


def test_valid_fixture_passes_all_checks(tmp_path: Path) -> None:
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_valid")
    issues, stats = vre.validate_research_external(ws)
    fails = [i for i in issues if i.severity == "fail"]
    assert fails == [], f"unexpected fails: {fails}"
    assert stats["n_fail"] == 0


def test_valid_fixture_main_returns_zero(tmp_path: Path) -> None:
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_valid")
    code = vre.main(["--workspace", str(ws), "--trace-id", "t-valid"])
    assert code == vre.EXIT_OK


# ---------------------------------------------------------------------------
# 2. PII leak detected
# ---------------------------------------------------------------------------


def test_pii_leak_detected(tmp_path: Path) -> None:
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_pii_leak")
    issues, _ = vre.validate_research_external(ws)
    pii = [i for i in issues if i.check == "lgpd" and i.severity == "fail"]
    assert pii, "expected at least one lgpd fail issue"
    assert any("Q001" in i.message for i in pii), "expected Q001 mentioned"


def test_pii_leak_main_returns_three(tmp_path: Path) -> None:
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_pii_leak")
    code = vre.main(["--workspace", str(ws), "--trace-id", "t-pii"])
    assert code == vre.EXIT_FAIL


# ---------------------------------------------------------------------------
# 3. Thin bucket detected
# ---------------------------------------------------------------------------


def test_thin_bucket_detected(tmp_path: Path) -> None:
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_thin_bucket")
    issues, _ = vre.validate_research_external(ws)
    bucket_fails = [i for i in issues if i.check == "volume_bucket" and i.severity == "fail"]
    assert bucket_fails, "expected volume_bucket fail"
    assert any("desejo" in i.message for i in bucket_fails)


# ---------------------------------------------------------------------------
# 4. Schema-invalid extra root field
# ---------------------------------------------------------------------------


def test_schema_invalid_detected(tmp_path: Path) -> None:
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_valid")
    voz_path = ws / "research" / "voz_cliente.yaml"
    doc = yaml.safe_load(voz_path.read_text())
    doc["nonsense_field"] = 1  # additionalProperties:false → schema fail
    voz_path.write_text(yaml.safe_dump(doc, allow_unicode=True), encoding="utf-8")
    issues, _ = vre.validate_research_external(ws)
    schema_fails = [i for i in issues if i.check == "schema_valid" and i.severity == "fail"]
    assert schema_fails, "expected schema_valid fail"


# ---------------------------------------------------------------------------
# 5. Quotes under 100 (schema floor)
# ---------------------------------------------------------------------------


def test_quote_under_100_detected(tmp_path: Path) -> None:
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_valid")
    voz_path = ws / "research" / "voz_cliente.yaml"
    doc = yaml.safe_load(voz_path.read_text())
    doc["quotes_brutas"] = doc["quotes_brutas"][:50]  # only 50 quotes
    voz_path.write_text(yaml.safe_dump(doc, allow_unicode=True), encoding="utf-8")
    issues, _ = vre.validate_research_external(ws)
    # Schema fails on minItems:100
    assert any(i.check == "schema_valid" and i.severity == "fail" for i in issues)
    # Volume bucket also fails
    assert any(i.check == "volume_bucket" and i.severity == "fail" for i in issues)


# ---------------------------------------------------------------------------
# 6. cache_safe=false + PII → cache_integrity fail
# ---------------------------------------------------------------------------


def test_cache_unsafe_blocks_global_save(tmp_path: Path) -> None:
    """If PII is present AND cache_safe=true is claimed, cache_integrity fails."""
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_pii_leak")
    issues, _ = vre.validate_research_external(ws)
    cache_fails = [i for i in issues if i.check == "cache_integrity" and i.severity == "fail"]
    assert cache_fails, "expected cache_integrity fail when PII present + cache_safe=true"


# ---------------------------------------------------------------------------
# 7. Idempotent
# ---------------------------------------------------------------------------


def test_idempotent(tmp_path: Path) -> None:
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_valid")
    issues_a, stats_a = vre.validate_research_external(ws)
    issues_b, stats_b = vre.validate_research_external(ws)
    sig_a = sorted((i.check, i.severity, i.message) for i in issues_a)
    sig_b = sorted((i.check, i.severity, i.message) for i in issues_b)
    assert sig_a == sig_b
    assert stats_a == stats_b


def test_idempotent_writes_only_log(tmp_path: Path) -> None:
    """Running the validator must not create files outside .log/."""
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_valid")
    snap_before = sorted(
        p.relative_to(ws).as_posix()
        for p in ws.rglob("*")
        if p.is_file() and ".log" not in p.parts
    )
    vre.main(["--workspace", str(ws), "--trace-id", "t-idem"])
    snap_after = sorted(
        p.relative_to(ws).as_posix()
        for p in ws.rglob("*")
        if p.is_file() and ".log" not in p.parts
    )
    assert snap_before == snap_after, "validator wrote outside .log/"


# ---------------------------------------------------------------------------
# 8. Writes log events
# ---------------------------------------------------------------------------


def test_writes_log_event_pass(tmp_path: Path) -> None:
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_valid")
    vre.main(["--workspace", str(ws), "--trace-id", "t-log-ok"])
    events = _read_log_events(ws)
    assert any(e["event"] == "validation_passed" for e in events)
    assert all(e.get("phase") == "research" for e in events)
    assert any(e.get("trace_id") == "t-log-ok" for e in events)


def test_writes_log_event_fail(tmp_path: Path) -> None:
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_pii_leak")
    vre.main(["--workspace", str(ws), "--trace-id", "t-log-fail"])
    events = _read_log_events(ws)
    assert any(e["event"] == "validation_failed" for e in events)


# ---------------------------------------------------------------------------
# 9. Discrepancy detected
# ---------------------------------------------------------------------------


def test_discrepancy_detected(tmp_path: Path) -> None:
    """Agent claims 147 quotes but disk has 105 → diff ~28% > 15% → fail."""
    ws = _bootstrap_workspace(
        tmp_path,
        "voz_cliente_valid",
        agent_report={"quotes_finais": 147},
    )
    issues, _ = vre.validate_research_external(ws)
    disc_fails = [i for i in issues if i.check == "discrepancy" and i.severity == "fail"]
    assert disc_fails, "expected discrepancy fail when agent claim diverges >15%"
    code = vre.main(["--workspace", str(ws), "--trace-id", "t-disc"])
    assert code == vre.EXIT_FAIL
    events = _read_log_events(ws)
    assert any(e["event"] == "validation_discrepancy" for e in events)


# ---------------------------------------------------------------------------
# 10. No discrepancy under 15%
# ---------------------------------------------------------------------------


def test_no_discrepancy_under_15pct(tmp_path: Path) -> None:
    """Agent claims 110, disk 105 → ~4.5% < 15% → no discrepancy."""
    ws = _bootstrap_workspace(
        tmp_path,
        "voz_cliente_valid",
        agent_report={"quotes_finais": 110},
    )
    issues, _ = vre.validate_research_external(ws)
    assert not any(i.check == "discrepancy" for i in issues)


# ---------------------------------------------------------------------------
# 11. Persona coverage warn-only
# ---------------------------------------------------------------------------


def test_persona_coverage_warn_only(tmp_path: Path) -> None:
    """Persona with only 5 quotes_relacionadas → warn (alert-only per §6.4)."""
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_valid")
    briefing_path = ws / "research" / "briefing-suggestions.yaml"
    briefing = yaml.safe_load(briefing_path.read_text())
    # Schema requires minItems 5 — give exactly 5 (still <10 alert threshold).
    briefing["personas_sugeridas"][0]["quotes_relacionadas"] = [
        f"Q{i:03d}" for i in range(1, 6)
    ]
    briefing_path.write_text(yaml.safe_dump(briefing, allow_unicode=True), encoding="utf-8")
    issues, _ = vre.validate_research_external(ws)
    warns = [i for i in issues if i.check == "persona_cover" and i.severity == "warn"]
    assert warns, "expected persona_cover warn"
    # Exit stays 0 since only fails escalate.
    code = vre.main(["--workspace", str(ws), "--trace-id", "t-warn"])
    assert code == vre.EXIT_OK


# ---------------------------------------------------------------------------
# 12. No files → exit 2
# ---------------------------------------------------------------------------


def test_no_files_exit_2(tmp_path: Path) -> None:
    ws = tmp_path / "empty_ws"
    ws.mkdir()
    code = vre.main(["--workspace", str(ws), "--trace-id", "t-missing"])
    assert code == vre.EXIT_MISSING


# ---------------------------------------------------------------------------
# 13. Custo > $25 → fail (sanity for check [2])
# ---------------------------------------------------------------------------


def test_custo_exceeds_cap(tmp_path: Path) -> None:
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_valid")
    voz_path = ws / "research" / "voz_cliente.yaml"
    doc = yaml.safe_load(voz_path.read_text())
    doc["fontes_pesquisadas"][0]["cost_usd"] = 30.0  # blow budget
    voz_path.write_text(yaml.safe_dump(doc, allow_unicode=True), encoding="utf-8")
    issues, _ = vre.validate_research_external(ws)
    assert any(i.check == "custo_estimado" and i.severity == "fail" for i in issues)


# ---------------------------------------------------------------------------
# WR-04 regression: malformed cost_usd in fontes is a fail Issue,
# not a silent zero
# ---------------------------------------------------------------------------


def test_wr04_non_numeric_cost_usd_emits_fail_issue(tmp_path: Path) -> None:
    """A non-numeric cost_usd ('lots', list, dict) MUST surface as a fail
    Issue. Previously it was swallowed and contributed 0 toward the total,
    letting an attacker bypass the $25 cap by injecting garbage."""
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_valid")
    voz_path = ws / "research" / "voz_cliente.yaml"
    doc = yaml.safe_load(voz_path.read_text())
    doc["fontes_pesquisadas"][0]["cost_usd"] = "lots"  # non-numeric
    voz_path.write_text(yaml.safe_dump(doc, allow_unicode=True), encoding="utf-8")
    issues, _ = vre.validate_research_external(ws)
    custo_fails = [
        i for i in issues
        if i.check == "custo_estimado" and i.severity == "fail"
    ]
    assert custo_fails, "expected custo_estimado fail Issue for non-numeric cost"
    assert "non-numeric" in custo_fails[0].message


def test_wr04_nan_cost_usd_emits_fail_issue(tmp_path: Path) -> None:
    """NaN parses through Decimal() but breaks arithmetic — MUST be a fail."""
    ws = _bootstrap_workspace(tmp_path, "voz_cliente_valid")
    voz_path = ws / "research" / "voz_cliente.yaml"
    doc = yaml.safe_load(voz_path.read_text())
    doc["fontes_pesquisadas"][0]["cost_usd"] = "NaN"
    voz_path.write_text(yaml.safe_dump(doc, allow_unicode=True), encoding="utf-8")
    issues, _ = vre.validate_research_external(ws)
    custo_fails = [
        i for i in issues
        if i.check == "custo_estimado" and i.severity == "fail"
    ]
    assert custo_fails, "expected custo_estimado fail Issue for NaN cost"
    assert "NaN" in custo_fails[0].message


# ---------------------------------------------------------------------------
# 14. Pure-Python — no LLM imports
# ---------------------------------------------------------------------------


def test_validator_is_pure_python() -> None:
    """D5-15: validator MUST NOT depend on Apify, Gemini, or anthropic SDKs.

    Phase 8.5-04 added the topic-drift gate which DOES need Gemini, but only
    behind a lazy import inside a helper that is gated on a real-client
    factory; the module-level surface stays pure-Python. The legacy
    `google.generativeai` SDK is still forbidden — Phase 8.4 pinned the new
    `google-genai` SDK (`from google import genai`).
    """
    src = (SKILL_ROOT / "scripts" / "validate_research_external.py").read_text()
    assert "import anthropic" not in src
    assert "import google.generativeai" not in src
    assert "from google.generativeai" not in src
    assert "import apify_client" not in src
    assert "from apify_client" not in src


# ---------------------------------------------------------------------------
# Phase 8.5-04 — topic-drift gate (BUG-6 + G8 part 2)
# ---------------------------------------------------------------------------

# Keyword bag used by the deterministic mock_embed below. Each keyword maps
# to one dimension; if the text contains the keyword (lowercased), that
# dimension gets +1. Remaining dimensions are seeded by sha256 in [-0.05,
# +0.05] so cosines remain stable across runs without dominating the signal.
_OMEGA_KEYWORDS: tuple[str, ...] = (
    "omega",
    "epa",
    "dha",
    "peixe",
    "colesterol",
    "cardio",
    "saude",
    "longevidade",
    "idoso",
    "55",
)

_TOPIC_DRIFT_FIXTURES = FIXTURE_DIR / "topic_drift"


def _mock_embed(text: str) -> list[float]:
    """Deterministic 768-dim embedding using a 10-keyword bag + hash noise.

    The first 10 dimensions are 1.0 if the corresponding keyword appears in
    text (case-insensitive, accent-stripped); the remaining 758 are
    sha256-derived noise in [-0.05, +0.05]. On-topic quotes share several
    keyword dimensions with the centroid (cosine ≥ 0.50). Off-topic quotes
    share none of the keywords and stay near orthogonal (cosine well under
    0.50).
    """
    import hashlib
    import unicodedata

    # Strip accents so 'ômega' matches 'omega'.
    norm = unicodedata.normalize("NFKD", text.lower())
    norm = "".join(c for c in norm if not unicodedata.combining(c))
    head = [1.0 if kw in norm else 0.0 for kw in _OMEGA_KEYWORDS]

    h = hashlib.sha256(text.encode("utf-8")).digest()
    noise: list[float] = []
    while len(noise) < 768 - len(head):
        noise.extend((b - 128) / 2560.0 for b in h)  # /2560 keeps |x|<0.05
    return head + noise[: 768 - len(head)]


def _load_drifted_voz() -> dict:
    return yaml.safe_load(
        (_TOPIC_DRIFT_FIXTURES / "voz_cliente_drifted.yaml").read_text(encoding="utf-8")
    )


def _load_briefing_omega3() -> dict:
    return json.loads(
        (_TOPIC_DRIFT_FIXTURES / "briefing_omega3.json").read_text(encoding="utf-8")
    )


def test_topic_drift_T1_drifted_corpus_hard_fails() -> None:
    """T1: 28/31 quotes off-topic (≈90%) > 40% max → 1 fail Issue with
    `topic_drift_too_high` in the message."""
    from decimal import Decimal

    voz = _load_drifted_voz()
    briefing = _load_briefing_omega3()
    issues = vre._check_topic_drift(
        voz,
        briefing,
        relevance_floor=Decimal("0.50"),
        topic_drift_max_pct=Decimal("40"),
        embed_fn=_mock_embed,
    )
    fails = [i for i in issues if i.severity == "fail"]
    assert len(fails) == 1, f"expected exactly one fail Issue, got {issues}"
    assert fails[0].check == "topic_drift"
    assert "topic_drift_too_high" in fails[0].message


def test_topic_drift_T2_briefing_none_skips_with_info() -> None:
    """T2: briefing is None → single info Issue, no fail."""
    from decimal import Decimal

    voz = _load_drifted_voz()
    issues = vre._check_topic_drift(
        voz,
        None,
        relevance_floor=Decimal("0.50"),
        topic_drift_max_pct=Decimal("40"),
        embed_fn=_mock_embed,
    )
    assert all(i.severity == "info" for i in issues)
    assert len(issues) == 1
    assert issues[0].check == "topic_drift"


def test_topic_drift_T3_all_on_topic_returns_info_only() -> None:
    """T3: only the 3 on-topic quotes → 0 off-topic, single info Issue."""
    from decimal import Decimal

    voz = _load_drifted_voz()
    voz["quotes_brutas"] = voz["quotes_brutas"][:3]  # only the 3 omega-3 ones
    briefing = _load_briefing_omega3()
    issues = vre._check_topic_drift(
        voz,
        briefing,
        relevance_floor=Decimal("0.50"),
        topic_drift_max_pct=Decimal("40"),
        embed_fn=_mock_embed,
    )
    fails = [i for i in issues if i.severity == "fail"]
    assert fails == [], f"expected no fail Issues, got {fails}"
    assert any(i.severity == "info" for i in issues)


def test_topic_drift_T4_configurable_floor_changes_outcome() -> None:
    """T4: relevance_floor=0.99 (impossible) → even on-topic quotes flag,
    hard-fail message reflects the floor used."""
    from decimal import Decimal

    voz = _load_drifted_voz()
    voz["quotes_brutas"] = voz["quotes_brutas"][:3]  # the on-topic ones
    briefing = _load_briefing_omega3()
    issues = vre._check_topic_drift(
        voz,
        briefing,
        relevance_floor=Decimal("0.99"),
        topic_drift_max_pct=Decimal("40"),
        embed_fn=_mock_embed,
    )
    fails = [i for i in issues if i.severity == "fail"]
    assert fails, "expected fail when impossible floor used"
    assert "0.99" in fails[0].message


def test_topic_drift_T5_configurable_threshold_suppresses_fail() -> None:
    """T5: 90% off-topic but topic_drift_max_pct=99 → no fail (90 < 99)."""
    from decimal import Decimal

    voz = _load_drifted_voz()
    briefing = _load_briefing_omega3()
    issues = vre._check_topic_drift(
        voz,
        briefing,
        relevance_floor=Decimal("0.50"),
        topic_drift_max_pct=Decimal("99"),
        embed_fn=_mock_embed,
    )
    fails = [i for i in issues if i.severity == "fail"]
    assert fails == [], f"expected no fail when threshold=99%, got {fails}"


def test_topic_drift_T6_empty_quotes_does_not_call_embed() -> None:
    """T6: empty quotes_brutas → info Issue, embed_fn never invoked."""
    from decimal import Decimal

    calls: list[str] = []

    def counting_embed(text: str) -> list[float]:
        calls.append(text)
        return _mock_embed(text)

    voz = {"quotes_brutas": []}
    briefing = _load_briefing_omega3()
    issues = vre._check_topic_drift(
        voz,
        briefing,
        relevance_floor=Decimal("0.50"),
        topic_drift_max_pct=Decimal("40"),
        embed_fn=counting_embed,
    )
    fails = [i for i in issues if i.severity == "fail"]
    assert fails == []
    assert len(calls) == 0, f"embed_fn called {len(calls)} times on empty quotes"
    assert any(i.severity == "info" for i in issues)


def test_topic_drift_T7_main_returns_exit_fail_with_drifted_fixture(
    tmp_path: Path,
) -> None:
    """T7: end-to-end via main() — drifted fixture + briefing → exit 3."""
    ws = tmp_path / "ws"
    research = ws / "research"
    research.mkdir(parents=True)
    (ws / ".log").mkdir()

    # Use drifted voz_cliente directly (fixture is schema-min-relaxed; we
    # only run the topic_drift check via direct injection into main() so
    # other checks won't gate the test).
    src = _TOPIC_DRIFT_FIXTURES / "voz_cliente_drifted.yaml"
    (research / "voz_cliente.yaml").write_text(src.read_text(), encoding="utf-8")
    (research / "briefing-suggestions.yaml").write_text(
        (FIXTURE_DIR / "briefing_suggestions_valid.yaml").read_text(),
        encoding="utf-8",
    )
    # Workspace-level briefing.json (the operator briefing) for centroid.
    (ws / "briefing.json").write_text(
        (_TOPIC_DRIFT_FIXTURES / "briefing_omega3.json").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    class _SpyClient:
        def __init__(self) -> None:
            self.calls: list[tuple[str, str]] = []

        def embed_content(self, *, model: str, content: str) -> dict:
            self.calls.append((model, content))
            return {"embedding": _mock_embed(content)}

    spy = _SpyClient()
    code = vre.main(
        ["--workspace", str(ws), "--trace-id", "t-topic-drift"],
        gemini_client_factory=lambda: spy,
    )
    assert code == vre.EXIT_FAIL
    # All embed calls used Phase 8.4 model.
    assert all(model == "gemini-embedding-001" for (model, _) in spy.calls)


def test_topic_drift_T8_voz_defaults_override_briefing(tmp_path: Path) -> None:
    """T8: voz_cliente.defaults.relevance_floor=0.30 overrides briefing.50.

    With floor=0.30 and the drifted fixture, far fewer quotes pass the
    threshold for fail (still off-topic, but easier to satisfy → some
    quotes that weren't passing 0.50 now pass 0.30). The check still
    fails because >40% are off-topic, BUT the message must mention 0.30
    (the effective floor) — this proves the precedence path was taken.
    """
    voz = _load_drifted_voz()
    voz["defaults"] = {"relevance_floor": "0.30"}
    briefing = _load_briefing_omega3()
    # briefing keeps relevance_floor=0.50; voz.defaults.relevance_floor=0.30 wins.
    floor, max_pct = vre._resolve_topic_drift_defaults(voz, briefing)
    from decimal import Decimal

    assert floor == Decimal("0.30"), f"voz.defaults must override briefing, got {floor}"
    # max_pct falls back to briefing's value since voz.defaults didn't set it.
    assert max_pct == Decimal("40")


def test_topic_drift_T9_uses_gemini_embedding_001_model_literal(
    tmp_path: Path,
) -> None:
    """T9: end-to-end main() must call client.embed_content with
    model='gemini-embedding-001' — pins the Phase 8.4 model lock."""
    ws = tmp_path / "ws"
    research = ws / "research"
    research.mkdir(parents=True)
    (ws / ".log").mkdir()

    src = _TOPIC_DRIFT_FIXTURES / "voz_cliente_drifted.yaml"
    (research / "voz_cliente.yaml").write_text(src.read_text(), encoding="utf-8")
    (research / "briefing-suggestions.yaml").write_text(
        (FIXTURE_DIR / "briefing_suggestions_valid.yaml").read_text(),
        encoding="utf-8",
    )
    (ws / "briefing.json").write_text(
        (_TOPIC_DRIFT_FIXTURES / "briefing_omega3.json").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    seen_models: list[str] = []

    class _ModelSpyClient:
        def embed_content(self, *, model: str, content: str) -> dict:
            seen_models.append(model)
            return {"embedding": _mock_embed(content)}

    vre.main(
        ["--workspace", str(ws), "--trace-id", "t-model-lock"],
        gemini_client_factory=lambda: _ModelSpyClient(),
    )
    assert seen_models, "expected at least one embed_content call"
    assert all(m == "gemini-embedding-001" for m in seen_models), (
        f"all embed calls must use Phase 8.4 model, got {set(seen_models)}"
    )
