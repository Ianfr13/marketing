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
    """D5-15: validator MUST NOT depend on Apify, Gemini, or anthropic SDKs."""
    src = (SKILL_ROOT / "scripts" / "validate_research_external.py").read_text()
    assert "import anthropic" not in src
    assert "import google.generativeai" not in src
    assert "from google.generativeai" not in src
    assert "import apify_client" not in src
    assert "from apify_client" not in src
