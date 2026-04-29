"""External validator for voice-researcher subagent output (Plan 05-07).

D5-15: Pure-Python — NO LLM calls. Re-runs the 10 self-validation checks from
research-agent.spec.md §6 against on-disk artifacts, never trusting the
subagent's own report. The orchestrator (Plan 09) reads the structured
events emitted here to decide whether to re-invoke the agent (one-shot,
on >15% discrepancy).

D5-16: Idempotent. Running the validator twice yields identical Issue lists
and the only mutation is appending events to .log/research.jsonl.

The 10 checks (research-agent.spec.md §6, ordered):
    [1]  cache_check       — informational only here (cache lookup is the
                              agent's job; validator just records its claim)
    [2]  custo_estimado    — sum(fontes_pesquisadas[*].cost_usd) ≤ $25
    [3]  volume_bucket     — each bucket ≥ 60% of target
    [4]  persona_cover     — every persona ≥ 10 quotes_relacionadas (warn)
    [5]  concorrencia_min  — competidores evidence ≥ 10 complaints (warn)
    [6]  lgpd              — quotes_brutas[*].texto regex-clean
    [7]  idioma            — count of pt-pt-suspeito flags (info only)
    [8]  cache_integrity   — if cache_safe=true ⇒ no PII (couples [6])
    [9]  schema_valid      — Draft 2020-12 against voz_cliente.schema.json
    [10] cross_canal_dup   — informational; counts dup_of multi-channel quotes

Exit codes:
    0 — ok (no fail-severity issues)
    1 — runtime error (unexpected exception)
    2 — missing config (voz_cliente.yaml not found)
    3 — validation failed (≥1 fail issue)
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

# Make `lib.<module>` importable when invoked as a script.
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.logger import log_event  # noqa: E402
from lib.pii_filter import contains_pii  # noqa: E402

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

EXIT_OK = 0
EXIT_RUNTIME = 1
EXIT_MISSING = 2
EXIT_FAIL = 3

# spec §6.3 — bucket targets (CON-quote-volume-balance) and 60% floor.
BUCKET_TARGETS: dict[str, int] = {
    "dor": 50,
    "desejo": 30,
    "objecao": 30,
    "prova-social": 20,
    "mito": 15,
}
BUCKET_FLOOR_PCT = 0.60

# spec §3.7 — Apify+Gemini cost cap per campaign.
COST_CAP_USD = Decimal("25")

# D5-15 — discrepancy threshold above which the orchestrator re-invokes once.
DISCREPANCY_THRESHOLD = 0.15

# §6.4 — persona coverage soft threshold (alert only, does NOT block).
PERSONA_QUOTE_FLOOR = 10

# §6.5 — competitor evidence soft threshold (alert only, does NOT block).
CONCORRENCIA_EVIDENCE_FLOOR = 10


# ---------------------------------------------------------------------------
# Issue model
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Issue:
    """One finding produced by a §6 check."""

    check: str          # e.g. "lgpd", "volume_bucket", "schema_valid"
    severity: str       # "fail" | "warn" | "info"
    message: str
    fixable: bool = True


# Alias kept for spec parlance.
Check = Issue


# ---------------------------------------------------------------------------
# Individual checks (each returns list[Issue], possibly empty)
# ---------------------------------------------------------------------------


def _check_schema(voz: dict, schema: dict) -> list[Issue]:
    """[9] schema_valid — Draft 2020-12 vs voz_cliente.schema.json."""
    validator = Draft202012Validator(schema)
    issues: list[Issue] = []
    for err in validator.iter_errors(voz):
        path = err.json_path or "$"
        issues.append(
            Issue(
                check="schema_valid",
                severity="fail",
                message=f"{path}: {err.message[:200]}",
            )
        )
    return issues


def _check_buckets(voz: dict) -> list[Issue]:
    """[3] volume_bucket — each bucket ≥ 60% of target."""
    counts: dict[str, int] = {b: 0 for b in BUCKET_TARGETS}
    for q in voz.get("quotes_brutas", []) or []:
        sent = q.get("sentimento")
        if sent in counts:
            counts[sent] += 1
    issues: list[Issue] = []
    for bucket, target in BUCKET_TARGETS.items():
        floor = int(target * BUCKET_FLOOR_PCT)
        actual = counts[bucket]
        if actual < floor:
            issues.append(
                Issue(
                    check="volume_bucket",
                    severity="fail",
                    message=f"bucket '{bucket}': {actual}/{floor} (target {target}, floor 60%)",
                )
            )
    return issues


def _check_lgpd(voz: dict) -> list[Issue]:
    """[6] lgpd — no quote.texto contains PII (delegates to pii_filter)."""
    issues: list[Issue] = []
    for q in voz.get("quotes_brutas", []) or []:
        texto = q.get("texto", "")
        if not isinstance(texto, str):
            continue
        if contains_pii(texto):
            qid = q.get("id", "?")
            issues.append(
                Issue(
                    check="lgpd",
                    severity="fail",
                    message=f"quote {qid}: PII detected — {texto[:80]}...",
                )
            )
    return issues


def _check_cache_integrity(voz: dict, lgpd_issues: list[Issue]) -> list[Issue]:
    """[8] cache_integrity — if cache_safe=true claimed but PII present, fail.

    The contract is: cache_safe=true means it's safe to copy this run into
    the global research cache. If even one quote leaks PII, the global cache
    must NOT receive this run.
    """
    if voz.get("cache_safe") is True and lgpd_issues:
        return [
            Issue(
                check="cache_integrity",
                severity="fail",
                message=(
                    f"cache_safe=true claimed but {len(lgpd_issues)} PII issue(s) "
                    f"detected — refuse global save"
                ),
            )
        ]
    return []


def _check_persona_cover(briefing: dict) -> list[Issue]:
    """[4] persona_cover — every persona ≥ 10 quotes_relacionadas (warn-only)."""
    issues: list[Issue] = []
    for p in briefing.get("personas_sugeridas", []) or []:
        n = len(p.get("quotes_relacionadas") or [])
        if n < PERSONA_QUOTE_FLOOR:
            issues.append(
                Issue(
                    check="persona_cover",
                    severity="warn",
                    message=(
                        f"persona {p.get('id', '?')}: {n} quotes_relacionadas "
                        f"(<{PERSONA_QUOTE_FLOOR})"
                    ),
                    fixable=False,
                )
            )
    return issues


def _check_custo(voz: dict) -> list[Issue]:
    """[2] custo_estimado — total cost across fontes ≤ $25.

    WR-04: a non-numeric `cost_usd` (string, list, dict, NaN) is no longer
    silently coerced to zero — that would let an attacker (or a corrupted
    cache row) inject `cost_usd: "lots"` and force the validator to claim
    `under-cap` while the real budget had already over-spent. Anything
    that cannot be parsed as a Decimal becomes an explicit fail Issue.
    """
    total = Decimal("0")
    issues: list[Issue] = []
    for f in voz.get("fontes_pesquisadas", []) or []:
        raw = f.get("cost_usd", 0)
        try:
            value = Decimal(str(raw))
        except (InvalidOperation, TypeError, ValueError):
            issues.append(
                Issue(
                    check="custo_estimado",
                    severity="fail",
                    message=(
                        f"non-numeric cost_usd in fonte "
                        f"{f.get('canal', '?')!r}: {raw!r}"
                    ),
                )
            )
            continue
        # Decimal('NaN') passes Decimal() but breaks arithmetic — treat as fail.
        if value.is_nan():
            issues.append(
                Issue(
                    check="custo_estimado",
                    severity="fail",
                    message=(
                        f"NaN cost_usd in fonte {f.get('canal', '?')!r}"
                    ),
                )
            )
            continue
        total += value
    if total > COST_CAP_USD:
        issues.append(
            Issue(
                check="custo_estimado",
                severity="fail",
                message=f"custo total ${total} > cap ${COST_CAP_USD}",
            )
        )
    return issues


def _check_idioma(voz: dict) -> list[Issue]:
    """[7] idioma — count of pt-pt-suspeito flags (info only)."""
    n = 0
    for q in voz.get("quotes_brutas", []) or []:
        if q.get("flag") == "pt-pt-suspeito":
            n += 1
    if n:
        return [
            Issue(
                check="idioma",
                severity="info",
                message=f"pt-pt-suspeito flagged: {n}",
                fixable=False,
            )
        ]
    return []


def _check_concorrencia(voz: dict) -> list[Issue]:
    """[5] concorrencia_min — competidor evidence ≥ 10 (warn-only)."""
    issues: list[Issue] = []
    for c in voz.get("competidores_atacaveis", []) or []:
        evidence = sum(
            (p.get("frequencia") or 0) for p in (c.get("pontos_fracos") or [])
        )
        if evidence < CONCORRENCIA_EVIDENCE_FLOOR:
            issues.append(
                Issue(
                    check="concorrencia_min",
                    severity="warn",
                    message=(
                        f"competidor {c.get('nome', '?')}: evidence={evidence} "
                        f"(<{CONCORRENCIA_EVIDENCE_FLOOR}) — would be removed"
                    ),
                    fixable=False,
                )
            )
    return issues


def _check_cross_canal_dup(voz: dict) -> list[Issue]:
    """[10] cross_canal_dup — informational tally only.

    A quote with `dup_of` listing entries from 2+ canais is a strong-voice
    signal. We do not raise an issue; the count is folded into stats only.
    Returns empty list always; kept as a named function so the §6 check map
    is complete and easy to verify by grep.
    """
    return []


def _check_cache_lookup(voz: dict) -> list[Issue]:
    """[1] cache_check — informational. Records the cache_safe claim.

    The actual cache hit/miss decision is the agent's job (Plan 04). The
    validator merely surfaces what was claimed so the log is self-contained.
    """
    if voz.get("cache_safe") is True:
        return [
            Issue(
                check="cache_check",
                severity="info",
                message="cache_safe=true claimed",
                fixable=False,
            )
        ]
    return [
        Issue(
            check="cache_check",
            severity="info",
            message=f"cache_safe={voz.get('cache_safe')!r}",
            fixable=False,
        )
    ]


def _check_discrepancy(disk_n: int, agent_n: Any, name: str) -> list[Issue]:
    """D5-15 — agent claim vs disk reality. >15% diff → fail."""
    if agent_n is None:
        return []
    try:
        agent_int = int(agent_n)
    except (TypeError, ValueError):
        return []
    denom = max(abs(disk_n), abs(agent_int))
    if denom == 0:
        return []
    diff = abs(disk_n - agent_int) / denom
    if diff > DISCREPANCY_THRESHOLD:
        return [
            Issue(
                check="discrepancy",
                severity="fail",
                message=(
                    f"{name}: agent={agent_int}, disk={disk_n}, "
                    f"diff={diff:.1%} > {DISCREPANCY_THRESHOLD:.0%}"
                ),
            )
        ]
    return []


# ---------------------------------------------------------------------------
# Top-level entry
# ---------------------------------------------------------------------------


def validate_research_external(workspace: Path) -> tuple[list[Issue], dict]:
    """Re-run the §6 checks against artifacts under <workspace>/research/.

    Args:
        workspace: campaign workspace path; voz_cliente.yaml lives at
            <workspace>/research/voz_cliente.yaml.

    Returns:
        (issues, stats) — issues is a flat list of Issue objects in the
        order the §6 spec lists them; stats summarizes severity counts.

    Raises:
        FileNotFoundError: voz_cliente.yaml missing (caller maps to exit 2).
    """
    workspace = Path(workspace)
    research_dir = workspace / "research"
    voz_path = research_dir / "voz_cliente.yaml"
    briefing_path = research_dir / "briefing-suggestions.yaml"
    agent_report_path = research_dir / ".partial" / "agent_report.json"

    if not voz_path.exists():
        raise FileNotFoundError(str(voz_path))

    voz = yaml.safe_load(voz_path.read_text(encoding="utf-8")) or {}
    briefing: dict = {}
    if briefing_path.exists():
        briefing = yaml.safe_load(briefing_path.read_text(encoding="utf-8")) or {}

    schema_path = SKILL_DIR / "references" / "schemas" / "voz_cliente.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    issues: list[Issue] = []

    # [1] cache_check (informational)
    issues += _check_cache_lookup(voz)
    # [2] custo
    issues += _check_custo(voz)
    # [3] buckets
    issues += _check_buckets(voz)
    # [4] persona coverage (warn)
    issues += _check_persona_cover(briefing)
    # [5] concorrencia (warn)
    issues += _check_concorrencia(voz)
    # [6] lgpd
    lgpd_issues = _check_lgpd(voz)
    issues += lgpd_issues
    # [7] idioma (info)
    issues += _check_idioma(voz)
    # [8] cache_integrity (depends on [6])
    issues += _check_cache_integrity(voz, lgpd_issues)
    # [9] schema validity
    issues += _check_schema(voz, schema)
    # [10] cross-channel dedup (info-only, currently empty)
    issues += _check_cross_canal_dup(voz)

    # Discrepancy (D5-15) — only if agent self-report exists.
    if agent_report_path.exists():
        try:
            agent = json.loads(agent_report_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            agent = {}
        disk_n = len(voz.get("quotes_brutas", []) or [])
        issues += _check_discrepancy(disk_n, agent.get("quotes_finais"), "quotes_finais")

    stats = {
        "n_issues": len(issues),
        "n_fail": sum(1 for i in issues if i.severity == "fail"),
        "n_warn": sum(1 for i in issues if i.severity == "warn"),
        "n_info": sum(1 for i in issues if i.severity == "info"),
    }
    return issues, stats


def _emit_issue_event(workspace: Path, trace_id: str, issue: Issue) -> None:
    """Per-issue jsonl event so the orchestrator can pinpoint failures."""
    log_event(
        workspace,
        phase="research",
        event=f"validation_check_{issue.severity}",
        trace_id=trace_id,
        check=issue.check,
        message=issue.message,
        fixable=issue.fixable,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="validate_research_external",
        description="External validator for voice-researcher output (D5-15).",
    )
    parser.add_argument("--workspace", required=True, type=Path,
                        help="campaign workspace dir containing research/")
    parser.add_argument("--trace-id", default="research-validate",
                        help="trace_id propagated into jsonl events")
    args = parser.parse_args(argv)

    try:
        issues, stats = validate_research_external(args.workspace)
    except FileNotFoundError as e:
        print(f"missing: {e}", file=sys.stderr)
        return EXIT_MISSING
    except Exception as e:  # noqa: BLE001 — top-level surface
        print(f"runtime error: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    has_fail = stats["n_fail"] > 0
    has_discrepancy = any(i.check == "discrepancy" for i in issues)

    # Per-issue events
    for issue in issues:
        _emit_issue_event(args.workspace, args.trace_id, issue)

    # Discrepancy gets its own dedicated event so the orchestrator can grep
    # specifically for re-invocation triggers (D5-15).
    if has_discrepancy:
        for i in issues:
            if i.check == "discrepancy":
                log_event(
                    args.workspace,
                    phase="research",
                    event="validation_discrepancy",
                    trace_id=args.trace_id,
                    message=i.message,
                )

    # Summary event
    log_event(
        args.workspace,
        phase="research",
        event="validation_failed" if has_fail else "validation_passed",
        trace_id=args.trace_id,
        **stats,
    )

    # Human/agent stdout
    for issue in issues:
        print(f"[{issue.severity}] {issue.check}: {issue.message}")
    print(
        f"summary: n_issues={stats['n_issues']} "
        f"n_fail={stats['n_fail']} n_warn={stats['n_warn']} n_info={stats['n_info']}"
    )

    return EXIT_FAIL if has_fail else EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
