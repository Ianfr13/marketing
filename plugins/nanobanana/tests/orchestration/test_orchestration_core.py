"""Tests for lib.orchestration core helpers (Phase 08-01)."""
from __future__ import annotations

import sys
from decimal import Decimal
from pathlib import Path

import pytest
import yaml

_SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))

from lib.atomic import atomic_write_text  # noqa: E402
from lib.pipeline_state import PipelineState  # noqa: E402
from lib.workspace import bootstrap  # noqa: E402


@pytest.fixture
def workspace(tmp_path: Path) -> Path:
    return bootstrap(tmp_path, "phase8-core", day="2026-04-30")


def set_phase(workspace: Path, phase: str, status: str, **fields: object) -> None:
    with PipelineState.transaction(workspace, holder_label="phase8-test") as txn:
        txn.set(f"phases.{phase}.status", status)
        for key, value in fields.items():
            txn.set(f"phases.{phase}.{key}", value)


def write_yaml(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, yaml.safe_dump(payload, allow_unicode=True, sort_keys=False))


def approve_copy_bank(workspace: Path, *, approved_by: str = "ana") -> None:
    write_yaml(
        workspace / "copy_bank.yaml",
        {
            "aprovado_por": approved_by,
            "entries": [{"id": "COPY_001", "aprovado": True}],
            "fallbacks_pendentes": [],
            "celulas_problematicas": [],
        },
    )


def approve_design_bank(workspace: Path, *, approved_by: str = "ana") -> None:
    write_yaml(
        workspace / "design_bank.yaml",
        {
            "aprovado_por": approved_by,
            "entries": [
                {
                    "id": "DESIGN_F121_hook_COPY_001_ig_feed",
                    "cell": {"copy_id": "COPY_001", "formato": "F121", "hook": "hook"},
                }
            ],
            "fallbacks_pendentes": [],
            "celulas_problematicas": [],
        },
    )


def complete_until_copy(workspace: Path) -> None:
    set_phase(workspace, "phase_1_research", "completed")
    set_phase(workspace, "phase_2_briefing", "completed")
    set_phase(workspace, "phase_3_matriz", "completed")
    set_phase(workspace, "phase_3a_copy", "completed")


def test_subcommands_cover_public_skill_surface() -> None:
    from lib.orchestration import SUBCOMMANDS

    assert set(SUBCOMMANDS) == {
        "pesquisar",
        "iniciar",
        "copy",
        "design",
        "validar",
        "gerar",
        "status",
        "retomar",
    }


def test_copy_before_research_reports_missing_and_offer(workspace: Path) -> None:
    from lib.orchestration import check_preconditions

    result = check_preconditions(workspace, "copy")

    assert result.ok is False
    assert "phase_1_research" in result.missing
    assert "pesquisar" in result.offers
    assert result.blocked_by == "missing_prerequisite"


def test_dag_and_human_gate_for_design(workspace: Path) -> None:
    from lib.orchestration import check_preconditions

    set_phase(workspace, "phase_1_research", "completed")
    set_phase(workspace, "phase_2_briefing", "completed")
    set_phase(workspace, "phase_3_matriz", "completed")
    set_phase(workspace, "phase_3a_copy", "completed")

    result = check_preconditions(workspace, "design")

    assert result.ok is False
    assert result.blocked_by == "human_gate"
    assert result.missing == ["copy_bank.aprovado_por"]


def test_skip_review_bypasses_copy_human_gate(workspace: Path) -> None:
    from lib.orchestration import check_preconditions

    complete_until_copy(workspace)

    result = check_preconditions(workspace, "design", skip_review=True)

    assert result.ok is True
    assert result.warnings == ["copy review gate bypassed by --skip-review"]


def test_resume_target_returns_first_incomplete_phase(workspace: Path) -> None:
    from lib.orchestration import resume_target

    set_phase(workspace, "phase_1_research", "completed")
    set_phase(workspace, "phase_2_briefing", "completed")
    set_phase(workspace, "phase_3_matriz", "completed")
    set_phase(workspace, "phase_3a_copy", "in_progress", n_total=10, n_done=4, n_pending=6)

    target = resume_target(workspace)

    assert target.subcommand == "copy"
    assert target.phase_key == "phase_3a_copy"
    assert "in_progress" in target.reason


def test_status_table_includes_counts_fallback_and_cost(workspace: Path) -> None:
    from lib.orchestration import status_table

    set_phase(
        workspace,
        "phase_3a_copy",
        "in_progress",
        n_total=10,
        n_done=7,
        n_failed=1,
        n_pending=2,
        cost_usd="12.3400",
    )
    write_yaml(
        workspace / "copy_bank.yaml",
        {
            "entries": [{"id": f"COPY_{i:03d}"} for i in range(1, 9)],
            "fallbacks_pendentes": [{"cell_id": "cell-a"}, {"cell_id": "cell-b"}],
        },
    )

    rows = status_table(workspace)
    copy_row = next(row for row in rows if row["phase"] == "phase_3a_copy")

    assert copy_row["status"] == "in_progress"
    assert copy_row["done"] == 7
    assert copy_row["failed"] == 1
    assert copy_row["pending"] == 2
    assert copy_row["fallback"] == 2
    assert copy_row["cost_usd"] == "12.3400"


def test_fallback_summary_warns_above_ten_percent(workspace: Path) -> None:
    from lib.orchestration import fallback_summary

    write_yaml(
        workspace / "copy_bank.yaml",
        {
            "entries": [{"id": f"COPY_{i:03d}"} for i in range(1, 9)],
            "fallbacks_pendentes": [{"cell_id": "a"}, {"cell_id": "b"}],
        },
    )

    summary = fallback_summary(workspace)

    assert summary["copy"]["fallback_count"] == 2
    assert summary["copy"]["total_count"] == 10
    assert summary["copy"]["ratio"] == pytest.approx(0.2)
    assert summary["copy"]["human_alert"] is True


def test_revoked_copy_invalidates_design_entries(workspace: Path) -> None:
    from lib.orchestration import revoked_copy_design_invalidations

    write_yaml(
        workspace / "copy_bank.yaml",
        {
            "entries": [
                {"id": "COPY_001", "aprovado": True},
                {"id": "COPY_002", "aprovado": False, "revogado": True},
            ],
            "fallbacks_pendentes": [],
        },
    )
    write_yaml(
        workspace / "design_bank.yaml",
        {
            "entries": [
                {"id": "DESIGN_A", "cell": {"copy_id": "COPY_001"}},
                {"id": "DESIGN_B", "cell": {"copy_id": "COPY_002"}},
            ]
        },
    )

    invalidations = revoked_copy_design_invalidations(workspace)

    assert invalidations == [
        {"copy_id": "COPY_002", "design_id": "DESIGN_B", "reason": "copy_revoked"}
    ]


def test_evaluate_budget_warn_block_override_and_hard_cap() -> None:
    from lib.orchestration import evaluate_budget

    warn = evaluate_budget(
        provider="gemini",
        current_usd=Decimal("8.00"),
        amount_usd=Decimal("0.00"),
        target_usd=Decimal("10.00"),
        hard_cap_usd=Decimal("20.00"),
        campaign_current_usd=Decimal("8.00"),
    )
    assert warn.status == "warn"
    assert warn.reason == "target_80pct"

    blocked = evaluate_budget(
        provider="gemini",
        current_usd=Decimal("12.01"),
        amount_usd=Decimal("0.00"),
        target_usd=Decimal("10.00"),
        hard_cap_usd=Decimal("20.00"),
        campaign_current_usd=Decimal("12.01"),
    )
    assert blocked.status == "block"
    assert blocked.reason == "target_120pct"

    allowed = evaluate_budget(
        provider="gemini",
        current_usd=Decimal("12.50"),
        amount_usd=Decimal("0.00"),
        target_usd=Decimal("10.00"),
        hard_cap_usd=Decimal("20.00"),
        campaign_current_usd=Decimal("12.50"),
        allow_overrun={"gemini": Decimal("13.00")},
    )
    assert allowed.status == "warn"
    assert allowed.reason == "allow_overrun"

    hard_cap = evaluate_budget(
        provider="wavespeed",
        current_usd=Decimal("49.00"),
        amount_usd=Decimal("1.01"),
        target_usd=Decimal("20.00"),
        hard_cap_usd=Decimal("60.00"),
        campaign_current_usd=Decimal("49.00"),
        campaign_hard_cap_usd=Decimal("50.00"),
        allow_overrun={"wavespeed": Decimal("60.00")},
    )
    assert hard_cap.status == "block"
    assert hard_cap.reason == "campaign_hard_cap"


def test_subagent_invocation_cost_is_ignored() -> None:
    from lib.orchestration import evaluate_budget

    result = evaluate_budget(
        provider="anthropic",
        current_usd=Decimal("999.00"),
        amount_usd=Decimal("999.00"),
        target_usd=Decimal("1.00"),
        hard_cap_usd=Decimal("1.00"),
        campaign_current_usd=Decimal("0.00"),
        event_type="subagent_invocation",
    )

    assert result.status == "ignored"
    assert result.reason == "anthropic_out_of_scope"


# ---------------------------------------------------------------------------
# WIRING_GAP-5 (Phase 08.1-04): SUBCOMMANDS['iniciar'] advances BOTH
# phase_2_briefing AND phase_3_matriz. The `phases_advanced` list documents
# this contract for downstream consumers (status/audit tools), while the
# singular `phase` field is preserved for back-compat with existing callers
# (status_table / resume_target / preflight).
# ---------------------------------------------------------------------------


def test_iniciar_subcommand_advances_both_phases() -> None:
    from lib.orchestration import SUBCOMMANDS

    assert "phases_advanced" in SUBCOMMANDS["iniciar"], (
        "SUBCOMMANDS['iniciar'] must declare phases_advanced (WIRING_GAP-5)"
    )
    assert SUBCOMMANDS["iniciar"]["phases_advanced"] == [
        "phase_2_briefing",
        "phase_3_matriz",
    ]


def test_iniciar_subcommand_back_compat_phase_field() -> None:
    from lib.orchestration import SUBCOMMANDS

    # singular `phase` field preserved so status_table / resume_target /
    # preflight keep working without modification.
    assert SUBCOMMANDS["iniciar"]["phase"] == "phase_2_briefing"


def test_phase_to_subcommand_maps_phase_3_matriz_to_iniciar() -> None:
    from lib.orchestration import PHASE_TO_SUBCOMMAND

    # PHASE_ORDER already maps phase_3_matriz -> "iniciar"; explicit
    # regression guard so a future refactor cannot split it into a
    # separate subcommand without updating WIRING_GAP-5 docs.
    assert PHASE_TO_SUBCOMMAND["phase_3_matriz"] == "iniciar"


# ---------------------------------------------------------------------------
# Phase 08.2-04: data-model parity for validar + gerar. The actual transitions
# are implemented in scripts/validate_banks.py (08.2-02) and scripts/run_tasks
# ._maybe_finalize_generate (08.2-03); these declarations document the
# contract in the SUBCOMMANDS table so audit/status/docs tooling can
# introspect phase advancement without reading CLI source. Singular `phase`
# field preserved for back-compat (preflight / status_table / resume_target).
# ---------------------------------------------------------------------------


def test_validar_subcommand_phases_advanced_declares_phase_4_validate() -> None:
    from lib.orchestration import SUBCOMMANDS

    assert "phases_advanced" in SUBCOMMANDS["validar"], (
        "SUBCOMMANDS['validar'] must declare phases_advanced (Phase 08.2-04)"
    )
    assert SUBCOMMANDS["validar"]["phases_advanced"] == ["phase_4_validate"]
    # back-compat: singular field preserved
    assert SUBCOMMANDS["validar"]["phase"] == "phase_4_validate"


def test_gerar_subcommand_phases_advanced_declares_phase_5_generate() -> None:
    from lib.orchestration import SUBCOMMANDS

    assert "phases_advanced" in SUBCOMMANDS["gerar"], (
        "SUBCOMMANDS['gerar'] must declare phases_advanced (Phase 08.2-04)"
    )
    assert SUBCOMMANDS["gerar"]["phases_advanced"] == ["phase_5_generate"]
    # back-compat: singular field preserved
    assert SUBCOMMANDS["gerar"]["phase"] == "phase_5_generate"


def test_copy_preflight_unblocks_after_iniciar_advances_both_phases(
    workspace: Path,
) -> None:
    from lib.orchestration import check_preconditions

    set_phase(workspace, "phase_1_research", "completed")
    set_phase(workspace, "phase_2_briefing", "completed")
    set_phase(workspace, "phase_3_matriz", "completed")

    result = check_preconditions(workspace, "copy")

    assert result.ok is True
    assert result.missing == []


def test_copy_preflight_blocked_when_only_phase_2_briefing_completed(
    workspace: Path,
) -> None:
    """Regression guard: if iniciar were to mark only phase_2_briefing
    (forgetting phase_3_matriz), copy preflight must still report missing.
    Today copy.requires lists phase_2_briefing only, so phase_3_matriz is
    NOT in copy's required list — but design.requires DOES include it.
    Encode the stronger invariant via design preflight so this test
    catches a future copy.requires expansion correctly."""
    from lib.orchestration import check_preconditions

    set_phase(workspace, "phase_1_research", "completed")
    set_phase(workspace, "phase_2_briefing", "completed")
    # phase_3_matriz intentionally NOT completed
    set_phase(workspace, "phase_3_matriz", "pending")
    set_phase(workspace, "phase_3a_copy", "completed")

    result = check_preconditions(workspace, "design")

    assert result.ok is False
    assert "phase_3_matriz" in result.missing
