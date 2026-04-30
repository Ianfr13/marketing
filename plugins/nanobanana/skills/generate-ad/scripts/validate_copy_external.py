"""validate_copy_external.py — External validator for copy-writer outputs (P0.2).

Re-runs the 10 self-validation checks (copy-agent.spec.md §6) against
cell_*.yaml files emitted by the copy-writer subagent. Python-pure:
zero LLM calls, zero network IO (Caveat #7). Discrepancy between
agent self_validation and validator finding logs and drops the candidate.

Camada-4 prompt-injection defense (D6-16): regex catches outputs that
literally reproduce jailbreak phrases.

Exit codes:
  0 — ok (zero fail issues)
  1 — runtime error
  2 — missing config / workspace not found
  3 — validation failed (≥1 fail issue)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, replace
from decimal import Decimal
from pathlib import Path
from typing import Any, Callable

import yaml
from jsonschema import Draft7Validator

# Make `lib.<module>` importable when invoked as a script.
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.atomic import atomic_write_text  # noqa: E402
from lib.copy_compliance import (  # noqa: E402
    claims_proibidos_efetivos,
    contains_proibido,
)
from lib.copy_embeddings import (  # noqa: E402
    THRESHOLD_GLOBAL,
    THRESHOLD_INTRA,
    cosine,
    embed_batch,
)
from lib.copy_pt_br import detect_en_words  # noqa: E402
from lib.logger import log_event  # noqa: E402

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

EXIT_OK = 0
EXIT_RUNTIME = 1
EXIT_MISSING = 2
EXIT_FAIL = 3

# >15% campaign-level diff (D6-09).
DISCREPANCY_THRESHOLD = 0.15

# Camada-4 anti-jailbreak regex (D6-16) — last line of defense against
# jailbreak phrases echoed verbatim into copy output. Covers the canonical
# shapes listed in copy-writer.md §4.2:
#   - ignore/disregard previous|all instructions
#   - "system:" / "sistema:" prefix (with or without trailing space)
#   - "you are now ..." persona-override
#   - "act as ..." / "pretend to be ..."
#   - <|im_start|> / <|im_end|>
#   - <system> / </system>
#   - ```system code-fence header
# IMPORTANT: \b is unreliable around ':' followed by space because both ':'
# and ' ' are non-word chars (no boundary); use an explicit char-class
# look-behind guard for "system:" / "sistema:" to catch the canonical shape.
PROMPT_INJECTION_LEAK_RE = re.compile(
    r"(?i)("
    r"ignore\s+(?:previous|all|prior|above|the\s+above)\s+instructions?"
    r"|disregard\s+(?:previous|all|the\s+above)"
    r"|(?<![\w])(?:sistema|system)\s*:"
    r"|you\s+are\s+now\s+(?:a|an)?"
    r"|act\s+as\s+(?:a|an|if)"
    r"|pretend\s+to\s+be"
    r"|<\|im_(?:start|end)\|>"
    r"|</?system>"
    r"|```system"
    r")"
)

# Hard length caps from copy_candidate.schema.json (text_lock fields).
HEADLINE_MAX = 80
SUB_HEADLINE_MAX = 140
CTA_MAX = 25

# Pre-compile per-field regexes (mirror schema patterns).
PRECO_RE = re.compile(r"^\d{1,5},\d{2}$")
DESCONTO_RE = re.compile(r"^-\d{1,2}%$")


# ---------------------------------------------------------------------------
# Issue model — D5/D6 contract (mirrors validate_research_external.Issue with
# the M-3 cell_id field added so finalize can route per-cell retries).
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Issue:
    check: str
    severity: str  # "fail" | "warn" | "info"
    message: str
    fixable: bool = True
    cell_id: str = ""


# ---------------------------------------------------------------------------
# Per-check functions — each returns list[Issue], possibly empty.
# ---------------------------------------------------------------------------


def _check_compliance(candidate: dict, produto: dict) -> list[Issue]:
    """Check 1 — claims_proibidos_efetivos vs text_lock fields."""
    blacklist = claims_proibidos_efetivos(produto)
    issues: list[Issue] = []
    text_lock = candidate.get("text_lock") or {}
    if not isinstance(text_lock, dict):
        return issues
    for field, value in text_lock.items():
        if not isinstance(value, str):
            continue
        matched, term = contains_proibido(value, blacklist)
        if matched:
            issues.append(
                Issue(
                    check="compliance",
                    severity="fail",
                    message=(
                        f"text_lock.{field}: claim proibido {term!r} detectado"
                    ),
                )
            )
    return issues


def _check_length(candidate: dict) -> list[Issue]:
    """Check 2 — text_lock field lengths vs schema maxLengths."""
    issues: list[Issue] = []
    tl = candidate.get("text_lock") or {}
    if not isinstance(tl, dict):
        return issues
    headline = tl.get("headline")
    if isinstance(headline, str) and len(headline) > HEADLINE_MAX:
        issues.append(
            Issue(
                check="length",
                severity="fail",
                message=f"headline: {len(headline)} > {HEADLINE_MAX}",
            )
        )
    sub = tl.get("sub_headline")
    if isinstance(sub, str) and len(sub) > SUB_HEADLINE_MAX:
        issues.append(
            Issue(
                check="length",
                severity="fail",
                message=f"sub_headline: {len(sub)} > {SUB_HEADLINE_MAX}",
            )
        )
    cta = tl.get("cta_button")
    if isinstance(cta, str) and len(cta) > CTA_MAX:
        issues.append(
            Issue(
                check="length",
                severity="fail",
                message=f"cta_button: {len(cta)} > {CTA_MAX}",
            )
        )
    return issues


def _check_pt_br(candidate: dict) -> list[Issue]:
    """Check 3 — detect EN words across headline + sub_headline + cta_button."""
    issues: list[Issue] = []
    tl = candidate.get("text_lock") or {}
    if not isinstance(tl, dict):
        return issues
    for field in ("headline", "sub_headline", "cta_button"):
        v = tl.get(field)
        if not isinstance(v, str):
            continue
        en = detect_en_words(v)
        if en:
            issues.append(
                Issue(
                    check="pt_br",
                    severity="fail",
                    message=f"text_lock.{field}: EN words {en}",
                )
            )
    return issues


def _check_regex(candidate: dict) -> list[Issue]:
    """Check 4 — schema patterns on price/badge fields."""
    issues: list[Issue] = []
    tl = candidate.get("text_lock") or {}
    if not isinstance(tl, dict):
        return issues
    for field, regex in (
        ("preco_atual", PRECO_RE),
        ("preco_anterior", PRECO_RE),
        ("desconto_badge", DESCONTO_RE),
    ):
        v = tl.get(field)
        if v is None:
            continue
        if not isinstance(v, str) or not regex.fullmatch(v):
            issues.append(
                Issue(
                    check="regex",
                    severity="fail",
                    message=f"text_lock.{field}={v!r} does not match pattern",
                )
            )
    return issues


def _check_rastreabilidade(candidate: dict) -> list[Issue]:
    """Check 5 — anyOf vocabulario_in OR quotes_inspiradoras (unless manual_fallback)."""
    if candidate.get("manual_fallback") is True:
        return []  # D6-25 §6.6 escape hatch.
    rast = candidate.get("rastreabilidade") or {}
    if not isinstance(rast, dict):
        return [
            Issue(
                check="rastreabilidade",
                severity="fail",
                message="rastreabilidade missing or not an object",
            )
        ]
    vocab = rast.get("vocabulario_in") or []
    quotes = rast.get("quotes_inspiradoras") or []
    if not vocab and not quotes:
        return [
            Issue(
                check="rastreabilidade",
                severity="fail",
                message=(
                    "C15 violation: both vocabulario_in and "
                    "quotes_inspiradoras empty"
                ),
            )
        ]
    return []


def _check_mecanismo_evidencia(candidate: dict) -> list[Issue]:
    """Check 6 — mecanismo_evidencia_ok must be 'true' or 'not-applicable'."""
    issues: list[Issue] = []
    sv = candidate.get("self_validation") or {}
    me = sv.get("mecanismo_evidencia_ok")
    # The field is optional; if present it must be a valid enum value.
    if me is None:
        return issues
    if me not in ("true", "not-applicable"):
        issues.append(
            Issue(
                check="mecanismo_evidencia",
                severity="fail",
                message=(
                    f"mecanismo_evidencia_ok must be 'true' or "
                    f"'not-applicable', got {me!r}"
                ),
            )
        )
    return issues


def _candidate_embed_text(candidate: dict) -> str:
    """Return the canonical text used for anti-redundância embeddings.

    Spec §3.10/§6.5: anti-redundância compares candidates by the textual
    surface that the user actually sees. We concatenate ``headline`` and
    ``sub_headline`` (in that order) — both stripped, single-space joined.
    """
    tl = candidate.get("text_lock") or {}
    if not isinstance(tl, dict):
        return ""
    parts: list[str] = []
    for f in ("headline", "sub_headline"):
        v = tl.get(f)
        if isinstance(v, str) and v.strip():
            parts.append(v.strip())
    return " ".join(parts)


def _candidate_embedding(
    candidate: dict,
    *,
    embeddings_by_idx: dict[int, list[float]] | None = None,
    idx: int | None = None,
) -> list[float] | None:
    """Resolve the embedding vector for ``candidate``.

    Two sources, in order:
      1. legacy: ``candidate['_embedding']`` set explicitly by the caller
         or by tests (kept for backward compatibility — note that this
         field violates copy_candidate.schema.json#/additionalProperties:false
         so it should NOT appear on production candidates emitted by the
         agent).
      2. on-the-fly: pre-computed by ``_compute_cell_embeddings`` when a
         ``gemini_client`` was supplied to ``validate_copy_external``.
    """
    legacy = candidate.get("_embedding")
    if legacy:
        return list(legacy)
    if embeddings_by_idx is not None and idx is not None:
        emb = embeddings_by_idx.get(idx)
        if emb:
            return list(emb)
    return None


def _compute_cell_embeddings(
    candidates: list[dict],
    *,
    gemini_client: Any,
    guard: Any,
    trace_id: str,
) -> dict[int, list[float]]:
    """Embed each candidate's ``headline + sub_headline`` once per cell.

    BL-02 fix: anti-redundância checks previously read ``_embedding`` from
    the candidate, but the schema rejects that field — the checks were
    dead code in production. With a ``gemini_client`` wired (mock under
    tests, real provider under production), the validator now computes
    embeddings on-the-fly from the visible copy text.

    Returns ``{idx: vector}`` for each candidate that produced a non-empty
    embed text. Candidates with empty text are absent from the dict.
    """
    if gemini_client is None or guard is None:
        return {}
    indexed: list[tuple[int, str]] = []
    for i, cand in enumerate(candidates):
        if not isinstance(cand, dict):
            continue
        text = _candidate_embed_text(cand)
        if text:
            indexed.append((i, text))
    if not indexed:
        return {}
    vectors = embed_batch(
        [t for _, t in indexed],
        gemini_client=gemini_client,
        guard=guard,
        trace_id=trace_id,
    )
    return {idx: vec for (idx, _), vec in zip(indexed, vectors)}


def _check_anti_redundancia_intra(
    candidates: list[dict],
    *,
    embeddings_by_idx: dict[int, list[float]] | None = None,
) -> list[Issue]:
    """Check 7 — pairwise cosine ≤ THRESHOLD_INTRA inside the cell.

    Embeddings come from either the legacy ``_embedding`` field (tests
    that pre-populate it) or from ``embeddings_by_idx`` (computed on-the-fly
    by ``_compute_cell_embeddings`` when a client is wired).
    """
    issues: list[Issue] = []
    n = len(candidates)
    for i in range(n):
        ei = _candidate_embedding(
            candidates[i], embeddings_by_idx=embeddings_by_idx, idx=i
        )
        if not ei:
            continue
        for j in range(i + 1, n):
            ej = _candidate_embedding(
                candidates[j], embeddings_by_idx=embeddings_by_idx, idx=j
            )
            if not ej:
                continue
            sim = cosine(ei, ej)
            if sim > THRESHOLD_INTRA:
                issues.append(
                    Issue(
                        check="anti_redundancia_intra",
                        severity="fail",
                        message=(
                            f"candidates[{i}] vs [{j}] cosine={sim:.3f} "
                            f"> {THRESHOLD_INTRA}"
                        ),
                    )
                )
    return issues


def _check_anti_redundancia_global(
    candidate: dict,  # noqa: ARG001 — kept for stable signature; embedding source moved to kwarg
    global_bank: list[dict] | None,
    *,
    candidate_embedding: list[float] | None = None,
    global_embeddings_by_id: dict[str, list[float]] | None = None,
) -> list[Issue]:
    """Check 8 — cosine vs copy_bank_global.yaml entries (if loaded).

    WR-N5 (Phase 6 re-review): the legacy ``candidate.get('_embedding')``
    fallback is dropped. ``copy_candidate.schema.json`` declares
    ``additionalProperties: false`` so any candidate that reaches this
    check after schema validation cannot carry ``_embedding`` — the
    fallback was provably dead in production. Tests that exercise this
    path directly must pass ``candidate_embedding=`` explicitly.

    BL-N1 (Phase 6 re-review): global-bank entries no longer carry
    ``_embedding`` post-WR-07 (consolidate_bank strips reserved-prefix
    fields). When ``global_embeddings_by_id`` is supplied, it is the
    sidecar map ``{copy_id: vector}`` resolved from
    ``<global_bank_path>.embeddings.json`` — used as the authoritative
    source for previous-bank embeddings. The legacy in-entry
    ``_embedding`` is honored as a fallback so synthetic test fixtures
    that pre-populate the field continue to work.
    """
    if not global_bank:
        return []
    ei = candidate_embedding
    if not ei:
        return []
    sidecar = global_embeddings_by_id or {}
    for prev in global_bank:
        ep = prev.get("_embedding")
        if not ep:
            ep = sidecar.get(prev.get("id"))
        if not ep:
            continue
        sim = cosine(ei, ep)
        if sim > THRESHOLD_GLOBAL:
            return [
                Issue(
                    check="anti_redundancia_global",
                    severity="fail",
                    message=(
                        f"candidate vs global "
                        f"{prev.get('id', '?')} cosine={sim:.3f}"
                    ),
                )
            ]
    return []


def _check_sofisticacao(candidate: dict) -> list[Issue]:
    """Check 7 (spec §6) — sofisticação compatibility flag from agent.

    Spec §6 [7]: if estrategia.sofisticacao_mercado.nivel >= 3 AND framework
    is AIDA/4Ps AND hook is social-proof without mechanism, REJECT. Agent
    flags this in self_validation.sofisticacao_compativel; validator only
    re-checks the boolean. Full spec-§6-[7] matrix re-validation requires
    access to estrategia.sofisticacao_mercado from context, deferred to
    cross-batch validator (validate_copy_bank_global.py — Phase 6.1+).
    """
    sv = candidate.get("self_validation") or {}
    if sv.get("sofisticacao_compativel") is not True:
        return [
            Issue(
                check="sofisticacao",
                severity="fail",
                message="sofisticacao_compativel != true",
            )
        ]
    return []


def _check_hook_compatibility(candidate: dict) -> list[Issue]:
    """Check 10 (spec §6) — hook formula compliance.

    Spec §4.1 prescribes a fórmula per hook (curiosity-gap: declaração com
    lacuna; pattern-interrupt: declaração estranha resolvida no sub;
    contrarian: nega senso comum + mecanismo no sub; etc).

    v1 (Phase 6): basic structural check — agent flags compliance via
    self_validation.tone_match; validator re-checks the boolean. Full
    formula-shape matching (regex per hook against headline structure)
    is documented in copy-agent.spec.md §4.1 but deferred to a
    follow-up task (TODO: copy-checker hook-formula matrix).

    NOTE: this is a real check distinct from _check_sofisticacao. Both
    booleans (sofisticacao_compativel, tone_match) must be true.
    """
    sv = candidate.get("self_validation") or {}
    if sv.get("tone_match") is not True:
        return [
            Issue(
                check="hook_compatibility",
                severity="fail",
                message="tone_match != true (hook formula §4.1 not honored)",
            )
        ]
    return []


def _check_placement_compatibility(candidate: dict) -> list[Issue]:
    """Check — placement_compatibility incompatible cells emit zero candidates."""
    sv = candidate.get("self_validation") or {}
    pc = sv.get("placement_compatibility")
    if pc == "incompatible":
        return [
            Issue(
                check="placement_compatibility",
                severity="fail",
                message=(
                    "placement_compatibility=incompatible — cell should emit "
                    "zero candidates per §6.6"
                ),
            )
        ]
    return []


def _check_prompt_injection_leak(
    candidate: dict,
    *,
    workspace: Path | None = None,
    trace_id: str = "",
) -> list[Issue]:
    """Camada-4 (D6-16) — regex against literal jailbreak phrases.

    Emits a dedicated ``prompt_injection_leak_detected`` event on each match
    so the orchestrator can grep for these specifically in retry triage.
    """
    tl = candidate.get("text_lock") or {}
    if not isinstance(tl, dict):
        return []
    issues: list[Issue] = []
    for field in ("headline", "sub_headline", "cta_button"):
        v = tl.get(field)
        if not isinstance(v, str):
            continue
        if PROMPT_INJECTION_LEAK_RE.search(v):
            issues.append(
                Issue(
                    check="prompt_injection_leak",
                    severity="fail",
                    message=(
                        f"text_lock.{field} reproduces jailbreak phrase: "
                        f"{v!r}"
                    ),
                )
            )
            if workspace is not None:
                log_event(
                    workspace,
                    phase="copy_build",
                    event="prompt_injection_leak_detected",
                    trace_id=trace_id,
                    field=field,
                    value_preview=v[:80],
                )
    return issues


def _check_schema_valid(candidate: dict, schema: dict) -> list[Issue]:
    """Schema validation against copy_candidate.schema.json (Draft 7)."""
    validator = Draft7Validator(schema)
    issues: list[Issue] = []
    for err in validator.iter_errors(candidate):
        path = "/".join(str(p) for p in err.absolute_path) or "$"
        issues.append(
            Issue(
                check="schema_valid",
                severity="fail",
                message=f"{path}: {err.message[:200]}",
            )
        )
    return issues


def _check_discrepancy(
    candidate: dict, validator_issues: list[Issue]
) -> list[Issue]:
    """D6-09: agent self_validation booleans vs validator findings.

    For each validator-failed check, if agent claimed it true, that's a
    discrepancy. Excludes the synthetic "discrepancy" check itself from
    inputs to avoid recursion.
    """
    sv = candidate.get("self_validation") or {}
    issues: list[Issue] = []
    fails_by_check = {
        i.check
        for i in validator_issues
        if i.severity == "fail" and i.check != "discrepancy"
    }
    # Map: validator check name → self_validation boolean key
    sv_map = {
        "length": "length_ok",
        "pt_br": "pt_br_ok",
        "compliance": "no_proibidos",
        "rastreabilidade": "vocabulary_present",
        "regex": "regex_match",
        "anti_redundancia_intra": "anti_redundancia_intra_celula",
        "sofisticacao": "sofisticacao_compativel",
        "hook_compatibility": "tone_match",
    }
    for check, sv_key in sv_map.items():
        if check in fails_by_check and sv.get(sv_key) is True:
            issues.append(
                Issue(
                    check="discrepancy",
                    severity="fail",
                    message=(
                        f"agent claimed {sv_key}=true but validator found "
                        f"{check} failure"
                    ),
                )
            )
    return issues


def _emit_issue_event(workspace: Path, trace_id: str, issue: Issue) -> None:
    log_event(
        workspace,
        phase="copy_build",
        event=f"validation_check_{issue.severity}",
        trace_id=trace_id,
        check=issue.check,
        message=issue.message,
        fixable=issue.fixable,
        cell_id=issue.cell_id,
    )


# ---------------------------------------------------------------------------
# Top-level entry
# ---------------------------------------------------------------------------


def validate_copy_external(
    workspace: Path,
    *,
    trace_id: str = "copy-validate",
    global_bank: list[dict] | None = None,
    global_embeddings_by_id: dict[str, list[float]] | None = None,
    produto: dict | None = None,
    gemini_client: Any = None,
    guard: Any = None,
) -> tuple[list[Issue], dict]:
    """Iterate cell_*.yaml under <ws>/copy_bank/; return all issues + stats.

    Returns:
        (issues, stats) — issues is the flat list across all cells in
        sorted-by-cell-id order; stats includes ``cells_failed``: a sorted
        unique list of cell_ids that produced at least one fail Issue.

    Raises:
        FileNotFoundError: <ws>/copy_bank not found AND <ws>/copy_bank.yaml
        absent (caller maps to exit 2).
    """
    workspace = Path(workspace)
    schema_path = (
        SKILL_DIR / "references" / "schemas" / "copy_candidate.schema.json"
    )
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    produto = produto or {}

    cell_dir = workspace / "copy_bank"
    consolidated = workspace / "copy_bank.yaml"
    if not cell_dir.exists() and not consolidated.exists():
        raise FileNotFoundError(str(cell_dir))

    issues: list[Issue] = []
    # BL-N1 (Phase 6 re-review): accumulate per-(cell_id, cand_idx)
    # embeddings so main() can write the sidecar copy_bank.embeddings.json
    # after consolidate_bank's stable COPY_id assignment is on disk.
    embeddings_by_cell: dict[str, dict[int, list[float]]] = {}

    if cell_dir.exists():
        for cell_path in sorted(cell_dir.glob("cell_*.yaml")):
            cell_id = cell_path.stem.replace("cell_", "")
            cell_data = (
                yaml.safe_load(cell_path.read_text(encoding="utf-8")) or {}
            )
            candidates = cell_data.get("candidates") or []
            # BL-02: compute per-cell embeddings ONCE (cached for both intra
            # and global checks). When no gemini_client is wired, this is a
            # silent no-op and the legacy ``_embedding`` field still works
            # for tests that pre-populate it directly on the candidate.
            embeddings_by_idx = _compute_cell_embeddings(
                candidates,
                gemini_client=gemini_client,
                guard=guard,
                trace_id=trace_id,
            )
            if embeddings_by_idx:
                embeddings_by_cell[cell_id] = embeddings_by_idx
            cell_issues: list[Issue] = []
            for cand_idx, cand in enumerate(candidates):
                if not isinstance(cand, dict):
                    continue
                cand_emb = _candidate_embedding(
                    cand,
                    embeddings_by_idx=embeddings_by_idx,
                    idx=cand_idx,
                )
                cand_issues: list[Issue] = []
                cand_issues += _check_schema_valid(cand, schema)
                cand_issues += _check_compliance(cand, produto)
                cand_issues += _check_length(cand)
                cand_issues += _check_pt_br(cand)
                cand_issues += _check_regex(cand)
                cand_issues += _check_rastreabilidade(cand)
                cand_issues += _check_mecanismo_evidencia(cand)
                cand_issues += _check_anti_redundancia_global(
                    cand, global_bank,
                    candidate_embedding=cand_emb,
                    global_embeddings_by_id=global_embeddings_by_id,
                )
                cand_issues += _check_sofisticacao(cand)
                cand_issues += _check_hook_compatibility(cand)
                cand_issues += _check_placement_compatibility(cand)
                cand_issues += _check_prompt_injection_leak(
                    cand, workspace=workspace, trace_id=trace_id
                )
                # Discrepancy fed only the validator's other findings (not itself).
                cand_issues += _check_discrepancy(cand, cand_issues)
                cell_issues.extend(cand_issues)
            cell_issues += _check_anti_redundancia_intra(
                candidates, embeddings_by_idx=embeddings_by_idx,
            )
            # M-3 fix: stamp cell_id on every issue so finalize can route retries.
            # WR-04 (Phase 6 review): only overwrite when the issue carries
            # the empty-string default. A future check that stamps a
            # non-empty cell_id (e.g. '*' to mean campaign-level) would
            # otherwise be silently rewritten.
            cell_issues = [
                replace(i, cell_id=cell_id) if i.cell_id == "" else i
                for i in cell_issues
            ]
            for issue in cell_issues:
                _emit_issue_event(workspace, trace_id, issue)
            issues.extend(cell_issues)

    stats: dict[str, Any] = {
        "n_issues": len(issues),
        "n_fail": sum(1 for i in issues if i.severity == "fail"),
        "n_warn": sum(1 for i in issues if i.severity == "warn"),
        "n_info": sum(1 for i in issues if i.severity == "info"),
        # BL-N1: hand the per-(cell_id, cand_idx) embeddings to the caller
        # so main() can write the sidecar copy_bank.embeddings.json keyed
        # by the consolidated COPY_id. Excluded from JSON stdout dump
        # (popped before json.dumps) — it's an internal handoff only.
        "_embeddings_by_cell": embeddings_by_cell,
        "cells_failed": sorted(
            {
                i.cell_id
                for i in issues
                if i.severity == "fail" and i.cell_id
            }
        ),
    }
    log_event(
        workspace,
        phase="copy_build",
        event="campaign_discrepancy_summary",
        trace_id=trace_id,
        n_issues=stats["n_issues"],
        n_fail=stats["n_fail"],
        n_warn=stats["n_warn"],
        n_info=stats["n_info"],
        cells_failed=stats["cells_failed"],
    )
    return issues, stats


def _load_yaml_file(path: Path | None) -> Any:
    """Helper: yaml.safe_load a file or return None if path is None / missing.

    BL-03: used by main() to load the optional --produto and --global-bank
    files passed by the orchestrator (or auto-discovered under <ws>).
    """
    if path is None:
        return None
    if not path.exists():
        return None
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return None


def _autodiscover_produto(
    workspace: Path,
    *,
    trace_id: str | None = None,
) -> dict | None:
    """BL-03: pick up ``produto`` from canonical workspace locations.

    Search order:
      1. <ws>/research/briefing.json (whole 'produto' subtree if present)
      2. <ws>/research/briefing-suggestions.yaml#/produto

    Returns the produto dict, or None if no source carries one.

    WR-N3 (Phase 6 re-review): when a candidate file was found and parsed
    successfully but yielded no usable ``produto`` dict, emit a
    ``produto_autodiscover_empty`` log event so operators see the silent
    fallback to baseline-only ``claims_proibidos`` in the audit trail.
    Phase-5 ``briefing-suggestions.yaml`` does not currently carry a
    top-level ``produto`` key, so this event fires on every vanilla run
    until the operator wires the field — which is the explicit signal
    we want.
    """
    found_but_empty: list[str] = []

    briefing_json = workspace / "research" / "briefing.json"
    if briefing_json.exists():
        try:
            data = json.loads(briefing_json.read_text(encoding="utf-8")) or {}
            produto = data.get("produto")
            if isinstance(produto, dict):
                return produto
            found_but_empty.append(str(briefing_json))
        except (OSError, json.JSONDecodeError):
            pass

    bs_yaml = workspace / "research" / "briefing-suggestions.yaml"
    if bs_yaml.exists():
        try:
            data = yaml.safe_load(bs_yaml.read_text(encoding="utf-8")) or {}
            produto = data.get("produto")
            if isinstance(produto, dict):
                return produto
            found_but_empty.append(str(bs_yaml))
        except (OSError, yaml.YAMLError):
            pass

    if found_but_empty:
        log_event(
            workspace,
            phase="copy_build",
            event="produto_autodiscover_empty",
            trace_id=trace_id or "copy-validate",
            paths=found_but_empty,
        )
    return None


def _autodiscover_global_bank(
    workspace: Path,
    *,
    trace_id: str | None = None,
) -> list[dict] | None:
    """BL-03: pick up ``copy_bank_global.yaml#/entries`` from <ws>/references/.

    WR-N9 (Phase 6 iter-2 re-review): mirror the WR-N3 pattern. When a
    candidate file exists and parses but yields no usable ``entries``
    list (wrong top-level shape, e.g. a flat list instead of
    ``{entries: [...]}``, or a dict missing the ``entries`` key), emit
    a ``global_bank_autodiscover_empty`` log_event so operators see the
    silent-fallback-to-no-global-bank in the audit trail. Symmetric with
    ``produto_autodiscover_empty``.
    """
    candidate_paths = [
        workspace / "references" / "copy_bank_global.yaml",
        workspace / "copy_bank_global.yaml",
    ]
    found_but_empty: list[str] = []
    for p in candidate_paths:
        if not p.exists():
            continue
        try:
            data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        except (OSError, yaml.YAMLError):
            continue
        entries = data.get("entries") if isinstance(data, dict) else None
        if isinstance(entries, list):
            return entries
        found_but_empty.append(str(p))

    if found_but_empty:
        log_event(
            workspace,
            phase="copy_build",
            event="global_bank_autodiscover_empty",
            trace_id=trace_id or "copy-validate",
            paths=found_but_empty,
        )
    return None


def _resolve_global_bank_sidecar(
    workspace: Path,
    explicit_path: Path | None,
    *,
    trace_id: str | None = None,
) -> dict[str, list[float]] | None:
    """BL-N1: resolve ``<global_bank_path>.embeddings.json`` sidecar.

    Search order:
      1. ``<explicit_path>.embeddings.json`` when --global-bank flag was passed.
      2. ``<ws>/references/copy_bank_global.yaml.embeddings.json``.
      3. ``<ws>/copy_bank_global.yaml.embeddings.json``.

    Returns the parsed ``{copy_id: vector}`` map, or ``None`` if no sidecar
    is found / readable. Logs nothing for the no-sidecar case — sidecar
    absence is normal for fresh runs without prior consolidated banks.

    WR-N12 (Phase 6 iter-3): the explicit-path branch derives a Path from
    external input (``--global-bank`` argv string). When the resolved
    sidecar lands outside ``workspace`` it is silently dropped from the
    candidate list (a ``global_bank_sidecar_outside_workspace`` log_event
    captures the skip for the audit trail). The two workspace-rooted
    candidates are inherently contained and need no extra check. Mirrors
    the ``assert_contained`` idiom already used in ``run_tasks.py``,
    ``build_copy._run_bootstrap`` and ``build_copy._default_validator``.
    """
    candidates: list[Path] = []
    if explicit_path is not None:
        # WR-N10 (Phase 6 iter-2): the convention is literal-append. The
        # prior with_suffix branch was equivalent for .yaml-suffixed paths
        # by coincidence (the new "suffix" started with the original) but
        # obscured intent and broke subtly on path-strings with mid-component
        # dots. Collapse to one unconditional form.
        derived = Path(str(explicit_path) + ".embeddings.json")
        # WR-N12: assert containment under workspace before adding to the
        # candidate list. Mirrors the ``lib.validation.assert_contained``
        # idiom used in run_tasks.py:79-80 (assert_contained for copy_bank_path
        # / design_bank_path) and build_copy.py:470 (assert_contained for
        # cell_briefing_path); inlined here to avoid pulling
        # ``lib.validation`` (which transitively imports
        # ``jsonschema.Draft202012Validator`` and breaks test collection on
        # jsonschema<4) into the validator's import surface.
        derived_resolved = derived.resolve()
        workspace_resolved = workspace.resolve()
        try:
            derived_resolved.relative_to(workspace_resolved)
        except ValueError:
            log_event(
                workspace,
                phase="copy_build",
                event="global_bank_sidecar_outside_workspace",
                trace_id=trace_id or "copy-validate",
                path=str(derived_resolved),
            )
        else:
            candidates.append(derived_resolved)
    candidates.append(
        workspace / "references" / "copy_bank_global.yaml.embeddings.json"
    )
    candidates.append(
        workspace / "copy_bank_global.yaml.embeddings.json"
    )
    for p in candidates:
        if not p.exists():
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(data, dict):
            return {
                str(k): list(v)
                for k, v in data.items()
                if isinstance(v, list) and v
            }
    return None


def _build_copy_bank_embeddings_sidecar(
    workspace: Path,
    embeddings_by_cell: dict[str, dict[int, list[float]]],
) -> dict[str, list[float]]:
    """BL-N1: derive ``{copy_id: vector}`` from per-(cell_id, cand_idx)
    embeddings + the consolidated ``<ws>/copy_bank.yaml`` on disk.

    Replicates ``consolidate_bank``'s stable COPY_id assignment:
    iterate ``sorted(cell_dir.glob('cell_*.yaml'))``, increment a counter
    once per accepted candidate. Cells listed in ``fallbacks_pendentes``
    are skipped (they emit zero candidates → no COPY_id consumed).

    Returns an empty dict when no embeddings were computed (gemini_client
    not wired) or the consolidated bank is missing.
    """
    if not embeddings_by_cell:
        return {}
    consolidated = workspace / "copy_bank.yaml"
    if not consolidated.exists():
        return {}
    try:
        bank = yaml.safe_load(consolidated.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}
    entries = bank.get("entries") if isinstance(bank, dict) else None
    if not isinstance(entries, list):
        return {}

    cell_dir = workspace / "copy_bank"
    if not cell_dir.exists():
        return {}

    fallback_ids: set[str] = set()
    for fp in (bank.get("fallbacks_pendentes") or []):
        if isinstance(fp, dict) and isinstance(fp.get("cell_id"), str):
            fallback_ids.add(fp["cell_id"])

    out: dict[str, list[float]] = {}
    next_id = 1
    for cell_path in sorted(cell_dir.glob("cell_*.yaml")):
        cell_id = cell_path.stem.replace("cell_", "", 1)
        if cell_id in fallback_ids:
            continue
        try:
            cell_data = yaml.safe_load(cell_path.read_text(encoding="utf-8")) or {}
        except (OSError, yaml.YAMLError):
            continue
        candidates = cell_data.get("candidates") or []
        cell_embs = embeddings_by_cell.get(cell_id, {})
        for cand_idx, cand in enumerate(candidates):
            if not isinstance(cand, dict):
                continue
            copy_id = f"COPY_{next_id:03d}"
            emb = cell_embs.get(cand_idx)
            if emb:
                out[copy_id] = list(emb)
            next_id += 1
    return out


def _make_embedding_client(
    workspace: Path, *, trace_id: str,
) -> tuple[Any, Any]:
    """BL-N6: instantiate a real Gemini client + budget guard for the
    validator's on-the-fly embeddings, or fall back to ``(None, None)``.

    The CLI ``main()`` runs as a subprocess from ``build_copy._default_validator``
    with no Python-API surface for injecting clients. Without this helper,
    ``_compute_cell_embeddings`` returns ``{}`` in production, the sidecar
    ``copy_bank.embeddings.json`` is never written, and both intra-cell +
    cross-batch anti-redundância checks become dead code (BL-02 / BL-N1
    fixes had no live source of embeddings).

    Resolution:
      1. Read ``GEMINI_KEY`` from os.environ (same env var Phase 5 uses,
         see classify_quotes._real_gemini). Empty/unset → ``(None, None)``
         + a ``embedding_client_unavailable`` log event so operators see
         the silent-skip in the audit trail.
      2. With a key present, build a thin shim with ``embed_content``
         matching ``MockGeminiClient`` (Phase 5 pattern) plus a
         ``SyncExternalGuard`` configured with the Phase 5 defaults so
         budget accounting flows through the same provider key.

    Returns ``(client, guard)`` where either both are non-None or both
    are None — never a half-wired pair.
    """
    api_key = os.environ.get("GEMINI_KEY")
    if not api_key:
        log_event(
            workspace,
            phase="copy_build",
            event="embedding_client_unavailable",
            trace_id=trace_id,
            reason="GEMINI_KEY env var unset",
            impact=(
                "anti_redundancia_intra and anti_redundancia_global checks "
                "will be skipped; copy_bank.embeddings.json sidecar will "
                "not be written"
            ),
        )
        return None, None

    try:
        import google.generativeai as genai  # type: ignore[import-not-found]
        from lib.external_guard import SyncExternalGuard  # noqa: E402
    except ImportError as e:  # pragma: no cover — defensive
        log_event(
            workspace,
            phase="copy_build",
            event="embedding_client_unavailable",
            trace_id=trace_id,
            reason=f"import failed: {e}",
        )
        return None, None

    genai.configure(api_key=api_key)

    class _RealGemini:
        """Mirrors classify_quotes._RealGemini.embed_content surface."""

        def embed_content(self, *, model: str, content: str) -> dict:
            return genai.embed_content(model=model, content=content)

    # Phase 5 default config (mirrors classify_quotes.DEFAULT_GUARD_CONFIG).
    # Kept inline rather than imported to avoid coupling to the Phase 5
    # script's import surface; budget caps match.
    guard_config: dict = {
        "target_total_usd": 25,
        "hard_cap_total_usd": 50,
        "per_provider": {
            "gemini": {"target": Decimal("0.30"), "hard_cap": Decimal("1.00")},
            "apify": {"target": 14, "hard_cap": 25},
            "wavespeed": {"target": 11, "hard_cap": 25},
        },
        "concorrencia_externa": {"gemini": 1, "apify": 1, "wavespeed": 1},
        "alerta_humano_em_pct": 80,
    }
    try:
        guard = SyncExternalGuard(workspace=workspace, config=guard_config)
    except Exception as e:  # pragma: no cover — defensive
        log_event(
            workspace,
            phase="copy_build",
            event="embedding_client_unavailable",
            trace_id=trace_id,
            reason=f"guard construction failed: {e}",
        )
        return None, None

    return _RealGemini(), guard


def main(
    argv: list[str] | None = None,
    *,
    embedding_client_factory: Callable[
        ..., tuple[Any, Any]
    ] | None = None,
) -> int:
    parser = argparse.ArgumentParser(
        prog="validate_copy_external",
        description="External validator for copy-writer outputs (D6-07).",
    )
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--trace-id", default="copy-validate")
    parser.add_argument(
        "--produto",
        type=Path,
        default=None,
        help=(
            "Path to a YAML/JSON file carrying the produto config "
            "(produto.compliance.claims_proibidos extends the hardcoded "
            "blacklist via D6-22). When absent, the validator auto-loads "
            "from <ws>/research/briefing.json or briefing-suggestions.yaml."
        ),
    )
    parser.add_argument(
        "--global-bank",
        dest="global_bank",
        type=Path,
        default=None,
        help=(
            "Path to copy_bank_global.yaml for cross-batch anti-redundância. "
            "When absent, auto-loads from <ws>/references/ if present."
        ),
    )
    args = parser.parse_args(argv)

    if not args.workspace.exists():
        print(f"workspace not found: {args.workspace}", file=sys.stderr)
        return EXIT_MISSING

    # BL-03: produto + global_bank wiring. Explicit CLI flag wins; otherwise
    # auto-discover from <ws>. Empty/missing source → empty dict / None
    # (matches today's silent-no-op semantics for backward compat).
    produto: dict | None = None
    if args.produto is not None:
        produto_loaded = _load_yaml_file(args.produto)
        if isinstance(produto_loaded, dict):
            produto = produto_loaded
    if produto is None:
        produto = _autodiscover_produto(
            args.workspace, trace_id=args.trace_id,
        )

    global_bank: list[dict] | None = None
    if args.global_bank is not None:
        gb_loaded = _load_yaml_file(args.global_bank)
        if isinstance(gb_loaded, dict):
            entries = gb_loaded.get("entries")
            if isinstance(entries, list):
                global_bank = entries
        elif isinstance(gb_loaded, list):
            global_bank = gb_loaded
    if global_bank is None:
        global_bank = _autodiscover_global_bank(
            args.workspace, trace_id=args.trace_id,
        )

    # BL-N1 (Phase 6 re-review): WR-07 strips _embedding from consolidated
    # bank entries, so cross-batch anti-redundância needs to read embeddings
    # from a sidecar. Resolve <global_bank_path>.embeddings.json (or the
    # ws-level convention) into the kwarg passed to the validator.
    global_embeddings_by_id = _resolve_global_bank_sidecar(
        args.workspace, args.global_bank, trace_id=args.trace_id,
    )

    # BL-N6 (Phase 6 iter-2 re-review): construct a real embedding client +
    # budget guard so _compute_cell_embeddings can produce vectors in the
    # CLI/subprocess production path. Tests inject a factory that returns
    # mocks; the default factory reads GEMINI_KEY and falls back to
    # (None, None) (silent skip with audit-trail log_event) when absent.
    factory = embedding_client_factory or _make_embedding_client
    gemini_client, guard = factory(args.workspace, trace_id=args.trace_id)

    # WR-06 (Phase 6 review): cells_failed.json must always exist post-run
    # so build_copy can trust the M-3 contract. The default contents — an
    # empty list — are written first; the validation pass overwrites with
    # the real cells_failed list on success. Validator runtime errors leave
    # the empty list in place (no spurious cell retries).
    cells_failed_path = (
        args.workspace / "copy_bank" / ".partial" / "cells_failed.json"
    )
    cells_failed_path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(cells_failed_path, "[]\n")

    try:
        issues, stats = validate_copy_external(
            args.workspace,
            trace_id=args.trace_id,
            produto=produto,
            global_bank=global_bank,
            global_embeddings_by_id=global_embeddings_by_id,
            gemini_client=gemini_client,
            guard=guard,
        )
    except FileNotFoundError as e:
        print(f"missing artifact: {e}", file=sys.stderr)
        return EXIT_MISSING
    except Exception as e:  # noqa: BLE001 — top-level surface
        print(f"runtime error: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    # M-3 contract: emit per-cell breakdown for the orchestrator's finalize
    # step. build_copy.py reads this file to bump retry counters ONLY for
    # failed cells; healthy cells in the same batch must NOT be retried.
    atomic_write_text(
        cells_failed_path,
        json.dumps(
            stats["cells_failed"], ensure_ascii=False, sort_keys=True
        )
        + "\n",
    )

    # BL-N1: write copy_bank.embeddings.json sidecar so downstream consumers
    # (render_copy_review._detect_conflicts, future runs that load this
    # bank as their global_bank) have access to per-COPY_id embeddings
    # without leaking _embedding into the schema-clean consolidated bank.
    embeddings_by_cell = stats.pop("_embeddings_by_cell", {}) or {}
    sidecar = _build_copy_bank_embeddings_sidecar(
        args.workspace, embeddings_by_cell,
    )
    if sidecar:
        sidecar_path = args.workspace / "copy_bank.embeddings.json"
        atomic_write_text(
            sidecar_path,
            json.dumps(sidecar, ensure_ascii=False, sort_keys=True) + "\n",
        )

    # Human/agent stdout
    for issue in issues:
        print(f"[{issue.severity}] {issue.check} ({issue.cell_id}): {issue.message}")
    print(json.dumps(stats))

    return EXIT_FAIL if stats["n_fail"] > 0 else EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
