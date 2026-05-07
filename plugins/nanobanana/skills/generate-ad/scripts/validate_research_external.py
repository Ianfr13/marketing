"""External validator for voice-researcher subagent output (Plan 05-07).

D5-15: Pure-Python core — re-runs the 11 self-validation checks from
research-agent.spec.md §6 against on-disk artifacts, never trusting the
subagent's own report. The orchestrator (Plan 09) reads the structured
events emitted here to decide whether to re-invoke the agent (one-shot,
on >15% discrepancy).

D5-16: Idempotent. Running the validator twice yields identical Issue lists
and the only mutation is appending events to .log/research.jsonl.

Phase 8.5-04 added the 11th check `topic_drift` — a Gemini-embedding cosine
gate that catches off-topic scrapes (BUG-6 + G8 part 2). Real Gemini lives
behind a lazy import inside `_real_gemini_embed` and is only constructed when
no `gemini_client_factory` is injected — tests pass a mock factory and never
touch the network.

The 11 checks (research-agent.spec.md §6, ordered):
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
    [11] topic_drift       — Phase 8.5-04 / closes BUG-6 + G8 part 2.
                              cosine(quote_emb, briefing_centroid_emb) ≥
                              relevance_floor; >topic_drift_max_pct% off-topic
                              hard-fails with `topic_drift_too_high`.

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
from typing import Any, Callable

import yaml
from jsonschema import Draft202012Validator

# Make `lib.<module>` importable when invoked as a script.
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.logger import log_event  # noqa: E402
from lib.pii_filter import contains_pii  # noqa: E402

# §6.11 — topic-drift gate uses the canonical cosine helper from classify_quotes.
# Re-imported here (not duplicated) so any future change to cosine semantics
# stays in one place. classify_quotes is itself pure-stdlib; no LLM at import.
from classify_quotes import cosine as _cosine  # noqa: E402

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

# Phase 8.5-05 / closes BUG-5 + ROADMAP §SC#6.
ALLOWED_BUCKET_FLOOR_MODES: frozenset[str] = frozenset({"strict", "proportional", "off"})
DEFAULT_BUCKET_FLOOR_MODE: str = "strict"

# spec §3.7 — Apify+Gemini cost cap per campaign.
COST_CAP_USD = Decimal("25")

# D5-15 — discrepancy threshold above which the orchestrator re-invokes once.
DISCREPANCY_THRESHOLD = 0.15

# §6.4 — persona coverage soft threshold (alert only, does NOT block).
PERSONA_QUOTE_FLOOR = 10

# §6.5 — competitor evidence soft threshold (alert only, does NOT block).
CONCORRENCIA_EVIDENCE_FLOOR = 10

# §6.11 — topic-drift gate (Phase 8.5-04 / closes BUG-6 + G8 part 2).
# Lookup order for both defaults: voz_cliente.defaults → briefing.defaults →
# the constants below. The CLI flags --relevance-floor / --topic-drift-max-pct
# override everything (ops debug knob).
DEFAULT_RELEVANCE_FLOOR: Decimal = Decimal("0.50")
DEFAULT_TOPIC_DRIFT_MAX_PCT: Decimal = Decimal("40")
EMBEDDING_MODEL: str = "gemini-embedding-001"  # Phase 8.4 lock — DO NOT relax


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


def _check_buckets(voz: dict, *, mode: str = DEFAULT_BUCKET_FLOOR_MODE) -> list[Issue]:
    """[3] volume_bucket — each bucket ≥ 60% of target.

    Phase 8.5-05 / BUG-5: ``mode`` controls floor calculation.

      - ``strict`` (default, back-compat): floor = ``int(target × 0.60)``.
      - ``proportional``: floor = ``int(strict_floor × scale)`` where
        ``scale = min(total_quotes / target_total, 1.0)``. Small campaigns
        (total < target_total=145) get a smaller floor; large campaigns
        clamp back to strict.
      - ``off``: skip the check entirely; emit one ``info`` Issue so the log
        records the deliberate skip.

    The bucket target_total is the sum of ``BUCKET_TARGETS`` (currently 145).
    """
    if mode not in ALLOWED_BUCKET_FLOOR_MODES:
        # Defensive — main() validates the mode up front, but pure-Python
        # callers may pass arbitrary strings.
        raise ValueError(
            f"_check_buckets: mode must be one of "
            f"{sorted(ALLOWED_BUCKET_FLOOR_MODES)}, got {mode!r}"
        )

    if mode == "off":
        return [
            Issue(
                check="volume_bucket",
                severity="info",
                message="bucket_floor_mode=off — bucket checks skipped",
                fixable=False,
            )
        ]

    counts: dict[str, int] = {b: 0 for b in BUCKET_TARGETS}
    for q in voz.get("quotes_brutas", []) or []:
        sent = q.get("sentimento")
        if sent in counts:
            counts[sent] += 1
    total = sum(counts.values())
    target_total = sum(BUCKET_TARGETS.values())  # 145

    if mode == "proportional" and target_total > 0:
        scale = Decimal(total) / Decimal(target_total)
        if scale > Decimal("1"):
            scale = Decimal("1")
    else:
        scale = Decimal("1")

    issues: list[Issue] = []
    for bucket, target in BUCKET_TARGETS.items():
        strict_floor = int(target * BUCKET_FLOOR_PCT)
        if mode == "proportional":
            floor = int(Decimal(strict_floor) * scale)
        else:
            floor = strict_floor
        actual = counts[bucket]
        if actual < floor:
            if mode == "proportional":
                msg = (
                    f"bucket '{bucket}': {actual}/{floor} "
                    f"(mode=proportional, target {target}, scale={scale:.3f})"
                )
            else:
                msg = (
                    f"bucket '{bucket}': {actual}/{floor} "
                    f"(target {target}, floor 60%)"
                )
            issues.append(
                Issue(
                    check="volume_bucket",
                    severity="fail",
                    message=msg,
                )
            )
    return issues


def _resolve_bucket_floor_mode(
    voz: dict, briefing: dict | None, *, override: str | None = None
) -> str:
    """Resolve bucket_floor_mode via the 4-tier precedence chain.

    Order:
      1. ``override`` (CLI flag — ops escape hatch).
      2. ``voz.defaults.bucket_floor_mode``.
      3. ``briefing.defaults.bucket_floor_mode``.
      4. ``DEFAULT_BUCKET_FLOOR_MODE``.

    Unknown values are NOT auto-corrected — callers expected to validate up
    front (main() returns EXIT_MISSING when the CLI flag is bad). When voz/
    briefing carry an unknown mode, fall back to default rather than crash.
    """
    if override is not None and override in ALLOWED_BUCKET_FLOOR_MODES:
        return override
    voz_d = voz.get("defaults") or {} if isinstance(voz, dict) else {}
    bri_d = (briefing or {}).get("defaults") or {} if briefing else {}
    candidate = voz_d.get("bucket_floor_mode") or bri_d.get("bucket_floor_mode")
    if isinstance(candidate, str) and candidate in ALLOWED_BUCKET_FLOOR_MODES:
        return candidate
    return DEFAULT_BUCKET_FLOOR_MODE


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
# §6.11 — topic-drift gate (Phase 8.5-04, BUG-6 + G8 part 2)
# ---------------------------------------------------------------------------


def _load_briefing(workspace: Path) -> dict | None:
    """Load operator briefing.json from <ws>/briefing.json or
    <ws>/research/briefing.json. Returns None when neither exists OR when
    the file is corrupt (validator must NEVER crash on a bad briefing —
    topic_drift just gets info-skipped)."""
    for candidate in (workspace / "briefing.json", workspace / "research" / "briefing.json"):
        if candidate.exists():
            try:
                return json.loads(candidate.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                return None
    return None


def _resolve_topic_drift_defaults(
    voz: dict, briefing: dict | None
) -> tuple[Decimal, Decimal]:
    """Lookup order: voz.defaults → briefing.defaults → hardcoded constants.

    Each key is resolved INDEPENDENTLY: voz can set only `relevance_floor`
    while briefing supplies `topic_drift_max_pct` (and vice-versa).
    """
    voz_d = voz.get("defaults") or {}
    bri_d = (briefing or {}).get("defaults") or {}
    floor_raw = voz_d.get("relevance_floor", bri_d.get("relevance_floor"))
    max_raw = voz_d.get("topic_drift_max_pct", bri_d.get("topic_drift_max_pct"))
    floor = Decimal(str(floor_raw)) if floor_raw is not None else DEFAULT_RELEVANCE_FLOOR
    max_pct = Decimal(str(max_raw)) if max_raw is not None else DEFAULT_TOPIC_DRIFT_MAX_PCT
    return floor, max_pct


def _check_topic_drift(
    voz: dict,
    briefing: dict | None,
    *,
    relevance_floor: Decimal,
    topic_drift_max_pct: Decimal,
    embed_fn: Callable[[str], list[float]],
) -> list[Issue]:
    """[11] topic_drift — Phase 8.5-04 / closes BUG-6 + G8 part 2.

    Build a centroid embedding from
        f"{briefing.nicho} | {briefing.produto.nome} | {briefing.publico_alvo}"
    Embed each quote's `texto`. Cosine vs centroid; quotes with sim <
    relevance_floor are off-topic. If pct_off > topic_drift_max_pct →
    fail Issue with `topic_drift_too_high` in the message; else info Issue
    with the count for observability.

    Skip-with-info paths (NEVER fail):
      - briefing is None (no operator briefing on disk)
      - briefing missing required fields (nicho / produto.nome / publico_alvo)
      - voz has no quotes_brutas (or empty list)
    """
    if briefing is None:
        return [
            Issue(
                check="topic_drift",
                severity="info",
                message="briefing.json not present — topic-drift skipped",
                fixable=False,
            )
        ]

    nicho = (briefing.get("nicho") or "").strip()
    produto = (briefing.get("produto") or {})
    produto_nome = (produto.get("nome") or "").strip() if isinstance(produto, dict) else ""
    publico = (briefing.get("publico_alvo") or "").strip()
    if not (nicho and produto_nome and publico):
        return [
            Issue(
                check="topic_drift",
                severity="info",
                message=(
                    "briefing.json missing required fields "
                    "(nicho / produto.nome / publico_alvo) — topic-drift skipped"
                ),
                fixable=False,
            )
        ]

    quotes = voz.get("quotes_brutas") or []
    if not quotes:
        return [
            Issue(
                check="topic_drift",
                severity="info",
                message="quotes_brutas empty — topic-drift skipped",
                fixable=False,
            )
        ]

    centroid_text = f"{nicho} | {produto_nome} | {publico}"
    centroid_emb = embed_fn(centroid_text)

    off_count = 0
    total = 0
    for q in quotes:
        texto = q.get("texto")
        if not isinstance(texto, str) or not texto.strip():
            continue
        total += 1
        sim = _cosine(centroid_emb, embed_fn(texto))
        if Decimal(str(sim)) < relevance_floor:
            off_count += 1

    if total == 0:
        return [
            Issue(
                check="topic_drift",
                severity="info",
                message="quotes_brutas had no usable texto — topic-drift skipped",
                fixable=False,
            )
        ]

    pct_off = (Decimal(off_count) / Decimal(total)) * Decimal("100")
    if pct_off > topic_drift_max_pct:
        return [
            Issue(
                check="topic_drift",
                severity="fail",
                message=(
                    f"topic_drift_too_high: {off_count}/{total} quotes "
                    f"({pct_off:.0f}%) below floor {relevance_floor} — "
                    f"query too generic, re-scope nicho or relock subreddits/hashtags"
                ),
            )
        ]
    return [
        Issue(
            check="topic_drift",
            severity="info",
            message=(
                f"topic_drift: {off_count}/{total} ({pct_off:.0f}%) "
                f"below floor {relevance_floor}"
            ),
            fixable=False,
        )
    ]


def _real_gemini_embed_factory() -> Any:  # pragma: no cover — real-network path
    """Build a thin Gemini client exposing `embed_content(*, model, content)`.

    Uses the new `google-genai` SDK (Phase 8.4 lock) — NOT the legacy
    `google.generativeai`. The lazy import keeps the module-level surface
    pure-Python (test_validator_is_pure_python regression).

    Raises MissingSecretError when GEMINI_API_KEY is unset.
    """
    from lib.api_secrets import require_env

    api_key = require_env("GEMINI_API_KEY")
    from google import genai  # type: ignore[import-not-found]

    inner = genai.Client(api_key=api_key)

    class _RealGenAI:
        def embed_content(self, *, model: str, content: str) -> dict:
            resp = inner.models.embed_content(model=model, contents=content)
            # New SDK returns `EmbedContentResponse(embeddings=[ContentEmbedding(values=[...])])`.
            values = list(resp.embeddings[0].values)
            return {"embedding": values}

    return _RealGenAI()


# ---------------------------------------------------------------------------
# Top-level entry
# ---------------------------------------------------------------------------


def validate_research_external(
    workspace: Path,
    *,
    embed_fn: Callable[[str], list[float]] | None = None,
    relevance_floor_override: Decimal | None = None,
    topic_drift_max_pct_override: Decimal | None = None,
    bucket_floor_mode_override: str | None = None,
) -> tuple[list[Issue], dict]:
    """Re-run the §6 checks against artifacts under <workspace>/research/.

    Args:
        workspace: campaign workspace path; voz_cliente.yaml lives at
            <workspace>/research/voz_cliente.yaml.
        embed_fn: optional callable[str, list[float]] used by the topic_drift
            check. When None, the check is info-skipped (no real Gemini call
            from the pure-Python entrypoint — main() builds the real client).
        relevance_floor_override / topic_drift_max_pct_override: ops-debug
            knobs that bypass the voz/briefing defaults precedence chain.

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

    # Operator briefing.json (Phase 8.5-04) — separate from briefing-suggestions.yaml.
    operator_briefing = _load_briefing(workspace)

    schema_path = SKILL_DIR / "references" / "schemas" / "voz_cliente.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    issues: list[Issue] = []

    # [1] cache_check (informational)
    issues += _check_cache_lookup(voz)
    # [2] custo
    issues += _check_custo(voz)
    # [3] buckets — Phase 8.5-05 mode resolution.
    bucket_mode = _resolve_bucket_floor_mode(
        voz, operator_briefing, override=bucket_floor_mode_override
    )
    issues += _check_buckets(voz, mode=bucket_mode)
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
    # [11] topic_drift (Phase 8.5-04) — only when an embed_fn is provided.
    if embed_fn is not None:
        floor, max_pct = _resolve_topic_drift_defaults(voz, operator_briefing)
        if relevance_floor_override is not None:
            floor = relevance_floor_override
        if topic_drift_max_pct_override is not None:
            max_pct = topic_drift_max_pct_override
        issues += _check_topic_drift(
            voz,
            operator_briefing,
            relevance_floor=floor,
            topic_drift_max_pct=max_pct,
            embed_fn=embed_fn,
        )
    else:
        issues.append(
            Issue(
                check="topic_drift",
                severity="info",
                message="topic_drift skipped (no embed_fn provided)",
                fixable=False,
            )
        )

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


def main(
    argv: list[str] | None = None,
    *,
    gemini_client_factory: Callable[[], Any] | None = None,
) -> int:
    parser = argparse.ArgumentParser(
        prog="validate_research_external",
        description="External validator for voice-researcher output (D5-15).",
    )
    parser.add_argument("--workspace", required=True, type=Path,
                        help="campaign workspace dir containing research/")
    parser.add_argument("--trace-id", default="research-validate",
                        help="trace_id propagated into jsonl events")
    parser.add_argument("--skip-topic-drift", action="store_true",
                        help="skip Phase 8.5-04 topic-drift gate (CI without GEMINI_API_KEY)")
    parser.add_argument("--relevance-floor", type=str, default=None,
                        help="override relevance_floor for topic-drift (Decimal string)")
    parser.add_argument("--topic-drift-max-pct", type=str, default=None,
                        help="override topic_drift_max_pct for topic-drift (Decimal string)")
    parser.add_argument("--bucket-floor-mode", type=str, default=None,
                        choices=None,  # validated below for an actionable error
                        help=("override bucket_floor_mode (strict|proportional|off); "
                              "Phase 8.5-05 / closes BUG-5 — small campaigns flip to "
                              "proportional to relax the 60%% floor"))
    args = parser.parse_args(argv)

    # Validate bucket-floor-mode up-front so a typo (e.g. 'strict-ish') exits
    # EXIT_MISSING before any disk I/O or Gemini client construction.
    if args.bucket_floor_mode is not None and args.bucket_floor_mode not in ALLOWED_BUCKET_FLOOR_MODES:
        print(
            f"--bucket-floor-mode must be one of "
            f"{sorted(ALLOWED_BUCKET_FLOOR_MODES)}, got {args.bucket_floor_mode!r}",
            file=sys.stderr,
        )
        return EXIT_MISSING

    # Build the embed function for topic_drift, unless skipped.
    embed_fn: Callable[[str], list[float]] | None = None
    if not args.skip_topic_drift:
        try:
            client = (
                gemini_client_factory()
                if gemini_client_factory is not None
                else _real_gemini_embed_factory()
            )
        except Exception as e:  # noqa: BLE001 — missing GEMINI_API_KEY OR import error
            # Fail-soft: missing Gemini access becomes an info skip; the
            # operator can re-run with --skip-topic-drift to suppress entirely.
            print(
                f"topic-drift gate disabled (could not build Gemini client: {e})",
                file=sys.stderr,
            )
            client = None
        if client is not None:
            def _embed(text: str) -> list[float]:
                resp = client.embed_content(model=EMBEDDING_MODEL, content=text)
                return list(resp["embedding"])
            embed_fn = _embed

    floor_override: Decimal | None = None
    max_override: Decimal | None = None
    if args.relevance_floor is not None:
        try:
            floor_override = Decimal(args.relevance_floor)
        except (InvalidOperation, ValueError):
            print(f"invalid --relevance-floor: {args.relevance_floor!r}", file=sys.stderr)
            return EXIT_RUNTIME
    if args.topic_drift_max_pct is not None:
        try:
            max_override = Decimal(args.topic_drift_max_pct)
        except (InvalidOperation, ValueError):
            print(f"invalid --topic-drift-max-pct: {args.topic_drift_max_pct!r}", file=sys.stderr)
            return EXIT_RUNTIME

    try:
        issues, stats = validate_research_external(
            args.workspace,
            embed_fn=embed_fn,
            relevance_floor_override=floor_override,
            topic_drift_max_pct_override=max_override,
            bucket_floor_mode_override=args.bucket_floor_mode,
        )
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
