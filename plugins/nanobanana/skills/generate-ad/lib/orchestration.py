"""Pure orchestration helpers for the generate-ad skill.

Phase 8 keeps executable routing decisions out of SKILL.md prose: this module
answers precondition, resume, status, fallback, invalidation, and budget
questions without invoking subagents or external APIs.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path
from typing import Any, Mapping

import yaml

try:
    from .pipeline_state import PipelineState
except ImportError:  # pragma: no cover - direct script import fallback
    from lib.pipeline_state import PipelineState  # type: ignore[no-redef]


@dataclass(frozen=True)
class PreconditionResult:
    subcommand: str
    ok: bool
    missing: list[str] = field(default_factory=list)
    blocked_by: str | None = None
    offers: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class ResumeTarget:
    subcommand: str
    phase_key: str
    status: str
    reason: str


@dataclass(frozen=True)
class BudgetDecision:
    provider: str
    status: str
    reason: str
    used_usd: str
    would_be_usd: str
    threshold_usd: str = ""


PHASE_ORDER: tuple[tuple[str, str], ...] = (
    ("phase_1_research", "pesquisar"),
    ("phase_2_briefing", "iniciar"),
    ("phase_3_matriz", "iniciar"),
    ("phase_3a_copy", "copy"),
    ("phase_3b_design", "design"),
    ("phase_4_validate", "validar"),
    ("phase_5_generate", "gerar"),
)

PHASE_TO_SUBCOMMAND: dict[str, str] = dict(PHASE_ORDER)

SUBCOMMANDS: dict[str, dict[str, object]] = {
    "pesquisar": {"phase": "phase_1_research", "requires": []},
    "iniciar": {
        "phase": "phase_2_briefing",
        "phases_advanced": ["phase_2_briefing", "phase_3_matriz"],
        "requires": ["phase_1_research"],
    },
    "copy": {
        "phase": "phase_3a_copy",
        "requires": ["phase_1_research", "phase_2_briefing"],
    },
    "design": {
        "phase": "phase_3b_design",
        "requires": [
            "phase_1_research",
            "phase_2_briefing",
            "phase_3_matriz",
            "phase_3a_copy",
        ],
        "gate": "copy_bank.aprovado_por",
    },
    "validar": {
        "phase": "phase_4_validate",
        "phases_advanced": ["phase_4_validate"],
        "requires": [
            "phase_1_research",
            "phase_2_briefing",
            "phase_3_matriz",
            "phase_3a_copy",
            "phase_3b_design",
        ],
        "gate": "design_bank.aprovado_por",
    },
    "gerar": {
        "phase": "phase_5_generate",
        "phases_advanced": ["phase_5_generate"],
        "requires": [
            "phase_1_research",
            "phase_2_briefing",
            "phase_3_matriz",
            "phase_3a_copy",
            "phase_3b_design",
            "phase_4_validate",
        ],
    },
    "status": {"phase": None, "requires": []},
    "retomar": {"phase": None, "requires": []},
}

_GATE_TO_FILE = {
    "copy_bank.aprovado_por": "copy_bank.yaml",
    "design_bank.aprovado_por": "design_bank.yaml",
}

_GATE_LABEL = {
    "copy_bank.aprovado_por": "copy review gate bypassed by --skip-review",
    "design_bank.aprovado_por": "design review gate bypassed by --skip-review",
}


def _read_yaml(path: Path) -> object:
    if not path.exists():
        return None
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return None


def _mapping(value: object) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _phase_status(workspace: Path, phase: str) -> str:
    try:
        state = PipelineState.read(workspace)
    except Exception:  # noqa: BLE001 - orchestration preflight should be robust
        return "missing"
    phases = state.data.get("phases") or {}
    data = phases.get(phase) if isinstance(phases, Mapping) else None
    if not isinstance(data, Mapping):
        return "missing"
    return str(data.get("status", "missing"))


def _phase_data(workspace: Path, phase: str) -> Mapping[str, Any]:
    try:
        state = PipelineState.read(workspace)
    except Exception:  # noqa: BLE001
        return {}
    phases = state.data.get("phases") or {}
    data = phases.get(phase) if isinstance(phases, Mapping) else None
    return data if isinstance(data, Mapping) else {}


def _approved(workspace: Path, gate: str) -> bool:
    filename = _GATE_TO_FILE.get(gate)
    if not filename:
        return True
    data = _mapping(_read_yaml(workspace / filename))
    if data.get("aprovado_por") or data.get("approved_by"):
        return True
    review = data.get("review")
    if isinstance(review, Mapping):
        return bool(review.get("aprovado_por") or review.get("approved_by"))
    return False


def _offer_for_phase(phase: str) -> str:
    return PHASE_TO_SUBCOMMAND.get(phase, "status")


def check_preconditions(
    workspace: Path | str,
    subcommand: str,
    *,
    skip_review: bool = False,
) -> PreconditionResult:
    """Return whether a public subcommand can run for this workspace."""
    workspace = Path(workspace)
    if subcommand not in SUBCOMMANDS:
        return PreconditionResult(
            subcommand=subcommand,
            ok=False,
            missing=["known_subcommand"],
            blocked_by="unknown_subcommand",
            offers=["status"],
        )
    rule = SUBCOMMANDS[subcommand]
    if subcommand in {"status", "retomar", "pesquisar"}:
        return PreconditionResult(subcommand=subcommand, ok=True)

    missing: list[str] = []
    for phase in rule.get("requires", []):
        if _phase_status(workspace, str(phase)) != "completed":
            missing.append(str(phase))
    if missing:
        return PreconditionResult(
            subcommand=subcommand,
            ok=False,
            missing=missing,
            blocked_by="missing_prerequisite",
            offers=[_offer_for_phase(missing[0])],
        )

    gate = rule.get("gate")
    warnings: list[str] = []
    if isinstance(gate, str) and not _approved(workspace, gate):
        if skip_review:
            warnings.append(_GATE_LABEL.get(gate, "review gate bypassed by --skip-review"))
        else:
            return PreconditionResult(
                subcommand=subcommand,
                ok=False,
                missing=[gate],
                blocked_by="human_gate",
                offers=["--skip-review"],
            )

    return PreconditionResult(subcommand=subcommand, ok=True, warnings=warnings)


def resume_target(workspace: Path | str) -> ResumeTarget:
    """Return the first non-completed pipeline phase and public subcommand."""
    workspace = Path(workspace)
    for phase, subcommand in PHASE_ORDER:
        status = _phase_status(workspace, phase)
        if status != "completed":
            return ResumeTarget(
                subcommand=subcommand,
                phase_key=phase,
                status=status,
                reason=f"{phase} is {status}",
            )
    return ResumeTarget(
        subcommand="status",
        phase_key="complete",
        status="completed",
        reason="all phases completed",
    )


def _fallback_count_for(workspace: Path, artifact: str) -> int:
    data = _mapping(_read_yaml(workspace / artifact))
    fallbacks = data.get("fallbacks_pendentes") or []
    count = len(fallbacks) if isinstance(fallbacks, list) else 0
    entries = data.get("entries") or []
    if isinstance(entries, list):
        for entry in entries:
            if isinstance(entry, Mapping) and (
                entry.get("fallback_pendente") or entry.get("manual_fallback")
            ):
                count += 1
    return count


def status_table(workspace: Path | str) -> list[dict[str, object]]:
    workspace = Path(workspace)
    rows: list[dict[str, object]] = []
    for phase, subcommand in PHASE_ORDER:
        data = _phase_data(workspace, phase)
        fallback = 0
        if phase == "phase_3a_copy":
            fallback = _fallback_count_for(workspace, "copy_bank.yaml")
        elif phase == "phase_3b_design":
            fallback = _fallback_count_for(workspace, "design_bank.yaml")
        rows.append(
            {
                "phase": phase,
                "subcommand": subcommand,
                "status": str(data.get("status", "missing")),
                "done": int(data.get("n_done", 0) or 0),
                "failed": int(data.get("n_failed", 0) or 0),
                "pending": int(data.get("n_pending", 0) or 0),
                "fallback": fallback,
                "cost_usd": str(data.get("cost_usd", "0.0000")),
            }
        )
    return rows


def _artifact_fallback_summary(workspace: Path, artifact: str) -> dict[str, object]:
    data = _mapping(_read_yaml(workspace / artifact))
    entries = data.get("entries") or []
    entry_count = len(entries) if isinstance(entries, list) else 0
    fallback_count = _fallback_count_for(workspace, artifact)
    total_count = entry_count + fallback_count
    ratio = (fallback_count / total_count) if total_count else 0.0
    return {
        "entry_count": entry_count,
        "fallback_count": fallback_count,
        "total_count": total_count,
        "ratio": ratio,
        "human_alert": artifact == "copy_bank.yaml" and ratio > 0.10,
    }


def fallback_summary(workspace: Path | str) -> dict[str, dict[str, object]]:
    workspace = Path(workspace)
    return {
        "copy": _artifact_fallback_summary(workspace, "copy_bank.yaml"),
        "design": _artifact_fallback_summary(workspace, "design_bank.yaml"),
    }


def revoked_copy_design_invalidations(workspace: Path | str) -> list[dict[str, str]]:
    workspace = Path(workspace)
    copy_bank = _mapping(_read_yaml(workspace / "copy_bank.yaml"))
    design_bank = _mapping(_read_yaml(workspace / "design_bank.yaml"))
    revoked: set[str] = set()
    for entry in copy_bank.get("entries") or []:
        if not isinstance(entry, Mapping):
            continue
        copy_id = entry.get("id")
        if isinstance(copy_id, str) and (entry.get("revogado") or entry.get("aprovado") is False):
            revoked.add(copy_id)

    invalidations: list[dict[str, str]] = []
    for entry in design_bank.get("entries") or []:
        if not isinstance(entry, Mapping):
            continue
        cell = entry.get("cell")
        copy_id = cell.get("copy_id") if isinstance(cell, Mapping) else None
        design_id = entry.get("id")
        if isinstance(copy_id, str) and copy_id in revoked and isinstance(design_id, str):
            invalidations.append(
                {"copy_id": copy_id, "design_id": design_id, "reason": "copy_revoked"}
            )
    return sorted(invalidations, key=lambda row: (row["copy_id"], row["design_id"]))


def _decimal(value: Decimal | str | int | float) -> Decimal:
    if isinstance(value, Decimal):
        return value
    return Decimal(str(value))


def _money(value: Decimal) -> str:
    return f"{value:.4f}"


def evaluate_budget(
    *,
    provider: str,
    current_usd: Decimal | str | int | float,
    amount_usd: Decimal | str | int | float,
    target_usd: Decimal | str | int | float,
    hard_cap_usd: Decimal | str | int | float,
    campaign_current_usd: Decimal | str | int | float,
    campaign_hard_cap_usd: Decimal | str | int | float = Decimal("50.00"),
    allow_overrun: Mapping[str, Decimal | str | int | float] | None = None,
    event_type: str | None = None,
) -> BudgetDecision:
    """Evaluate operator-facing budget state without mutating pipeline_state."""
    if event_type == "subagent_invocation" or provider.lower() in {"anthropic", "claude"}:
        return BudgetDecision(
            provider=provider,
            status="ignored",
            reason="anthropic_out_of_scope",
            used_usd=_money(_decimal(current_usd)),
            would_be_usd=_money(_decimal(current_usd)),
        )

    current = _decimal(current_usd)
    amount = _decimal(amount_usd)
    target = _decimal(target_usd)
    hard_cap = _decimal(hard_cap_usd)
    campaign_current = _decimal(campaign_current_usd)
    campaign_hard_cap = _decimal(campaign_hard_cap_usd)
    would_be = current + amount
    campaign_would_be = campaign_current + amount

    if campaign_would_be > campaign_hard_cap:
        return BudgetDecision(
            provider=provider,
            status="block",
            reason="campaign_hard_cap",
            used_usd=_money(current),
            would_be_usd=_money(would_be),
            threshold_usd=_money(campaign_hard_cap),
        )
    if would_be > hard_cap:
        return BudgetDecision(
            provider=provider,
            status="block",
            reason="provider_hard_cap",
            used_usd=_money(current),
            would_be_usd=_money(would_be),
            threshold_usd=_money(hard_cap),
        )

    threshold_120 = target * Decimal("1.20")
    if would_be > threshold_120:
        allowed_raw = (allow_overrun or {}).get(provider)
        allowed = _decimal(allowed_raw) if allowed_raw is not None else None
        if allowed is not None and would_be <= allowed:
            return BudgetDecision(
                provider=provider,
                status="warn",
                reason="allow_overrun",
                used_usd=_money(current),
                would_be_usd=_money(would_be),
                threshold_usd=_money(allowed),
            )
        return BudgetDecision(
            provider=provider,
            status="block",
            reason="target_120pct",
            used_usd=_money(current),
            would_be_usd=_money(would_be),
            threshold_usd=_money(threshold_120),
        )

    threshold_80 = target * Decimal("0.80")
    if would_be >= threshold_80:
        return BudgetDecision(
            provider=provider,
            status="warn",
            reason="target_80pct",
            used_usd=_money(current),
            would_be_usd=_money(would_be),
            threshold_usd=_money(threshold_80),
        )

    return BudgetDecision(
        provider=provider,
        status="ok",
        reason="within_budget",
        used_usd=_money(current),
        would_be_usd=_money(would_be),
        threshold_usd=_money(threshold_80),
    )
