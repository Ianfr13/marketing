"""End-to-end regression for the ``iniciar`` flow — Phase 8.1-06.

Closes ROADMAP success criterion #6: there is now a single test file that
exercises the WHOLE iniciar pipeline, from a research-completed workspace
through to ``copy`` preflight unblocking and ``build_copy._load_briefing``
returning operator decisions.

Scope:
    1. preflight ``copy`` is BLOCKED before iniciar runs (phase_2_briefing
       and phase_3_matriz still pending).
    2. iniciar runs successfully and atomically advances both phases →
       preflight ``copy`` now passes.
    3. ``build_copy._load_briefing`` on a post-iniciar workspace returns
       ``operator_decisions`` carrying the operator's funil/persona/oferta/
       big_idea (FLOW_GAP-4 contract from Plan 08.1-05).
    4. A validator-failing iniciar invocation (schema-rejected
       ``--pipeline-version 1.0.0``) leaves ``copy`` preflight BLOCKED.

The whole file uses subprocess for ``iniciar.py`` (matches Plan 08.1-03 test
pattern) and in-process imports for ``check_preconditions`` /
``_load_briefing``. No LLM calls. No Apify. No Gemini. No Wavespeed.

Total runtime budget: ≤30s (4 subprocess invocations, each ≈1-2s).
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

# ---------------------------------------------------------------------------
# Paths — mirror tests/orchestration/test_iniciar_script.py
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[4]
PLUGIN_DIR = REPO_ROOT / "plugins" / "nanobanana"
SKILL_DIR = PLUGIN_DIR / "skills" / "generate-ad"
SCRIPT = SKILL_DIR / "scripts" / "iniciar.py"
VENV_PY = REPO_ROOT / ".venv-nanobanana" / "bin" / "python"

COPY_FIXTURES = PLUGIN_DIR / "tests" / "copy" / "fixtures"

# Make ``lib.*`` and ``scripts.*`` importable for the in-process helper calls.
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _run_iniciar(*args: str, timeout: int = 30) -> subprocess.CompletedProcess:
    cmd = [str(VENV_PY), str(SCRIPT), *args]
    return subprocess.run(
        cmd, cwd=str(PLUGIN_DIR), capture_output=True, text=True, timeout=timeout
    )


def _flag_args(workspace: Path, **overrides) -> list[str]:
    """Default flag set; overrides may set value=None to drop a flag."""
    base: dict[str, str] = {
        "--workspace": str(workspace),
        "--slug": "omega-3",
        "--funnel": "bofu",
        "--persona": "ana-55",
        "--oferta": "trial",
        "--placements": "ig-feed-square,ig-stories",
        "--hooks": "dor,ganho,prova",
        "--frameworks": "AIDA,PAS",
        "--formatos": "F121,F122",
        "--big-idea": (
            "Energia que volta aos 55 com omega-3 de pesca direta "
            "(https://example.com/study)"
        ),
        "--severidade": "warn",
    }
    for k, v in overrides.items():
        cli_key = "--" + k.replace("_", "-")
        if v is None:
            base.pop(cli_key, None)
        else:
            base[cli_key] = v
    flat: list[str] = []
    for k, v in base.items():
        flat += [k, v]
    return flat


def _bootstrap_research_completed_workspace(tmp_path: Path) -> Path:
    """Bootstrap a workspace, mark phase_1_research=completed, drop the
    minimal research fixtures so build_copy._load_briefing has something to
    merge with operator_decisions on the legacy-vocabulario/objecoes side.
    """
    from lib.pipeline_state import PipelineState
    from lib.workspace import bootstrap

    ws = bootstrap(tmp_path, "omega-3", day="2026-05-07")

    # Mark phase_1_research as completed via the same atomic transaction the
    # research orchestrator uses (mirrors WIRING_GAP-1 closure).
    with PipelineState.transaction(ws, holder_label="test-bootstrap-e2e") as txn:
        phases = txn.data.setdefault("phases", {})
        phase = phases.setdefault("phase_1_research", {"status": "pending"})
        phase["status"] = "completed"
        phase.setdefault("started", "2026-05-07T00:00:00Z")
        phase["ended"] = "2026-05-07T00:00:00Z"

    # Drop minimal research artifacts so the legacy-side of _load_briefing
    # (vocabulario / objecoes) has data to merge alongside operator_decisions.
    research_dir = ws / "research"
    research_dir.mkdir(exist_ok=True)
    shutil.copy(
        COPY_FIXTURES / "voz_cliente.minimal.yaml",
        research_dir / "voz_cliente.yaml",
    )
    shutil.copy(
        COPY_FIXTURES / "briefing.minimal.yaml",
        research_dir / "briefing-suggestions.yaml",
    )
    return ws


# ---------------------------------------------------------------------------
# Test 1 — preflight copy BLOCKED before iniciar
# ---------------------------------------------------------------------------


def test_e2e_copy_preflight_blocked_before_iniciar(tmp_path: Path) -> None:
    """Bootstrap research-completed workspace; iniciar NOT run yet ⇒ copy
    preflight must report ok=False with phase_2_briefing in missing[]."""
    from lib.orchestration import check_preconditions

    ws = _bootstrap_research_completed_workspace(tmp_path)

    result = check_preconditions(ws, "copy")
    assert result.ok is False, (
        f"copy preflight must FAIL before iniciar; got ok=True (missing={result.missing})"
    )
    # phase_2_briefing is the canonical blocker (phase_3_matriz becomes the
    # blocker only for design — copy.requires only includes phase_2_briefing
    # in addition to phase_1_research).
    assert "phase_2_briefing" in result.missing, (
        f"phase_2_briefing must be the blocker; missing={result.missing}"
    )
    assert result.blocked_by == "missing_prerequisite"


# ---------------------------------------------------------------------------
# Test 2 — iniciar advances both phases AND unblocks copy preflight
# ---------------------------------------------------------------------------


def test_e2e_iniciar_advances_both_phases_and_unblocks_copy(tmp_path: Path) -> None:
    """Run iniciar with full flag set; assert exit 0; copy preflight now passes."""
    from lib.orchestration import check_preconditions
    from lib.pipeline_state import PipelineState

    ws = _bootstrap_research_completed_workspace(tmp_path)

    # Sanity: pre-iniciar, copy is blocked.
    pre = check_preconditions(ws, "copy")
    assert pre.ok is False

    r = _run_iniciar(*_flag_args(ws))
    assert r.returncode == 0, (
        f"iniciar should exit 0; got {r.returncode}\n"
        f"stdout={r.stdout}\nstderr={r.stderr}"
    )

    # Both phases advanced atomically.
    state = PipelineState.read(ws).data
    phases = state["phases"]
    assert phases["phase_2_briefing"]["status"] == "completed"
    assert phases["phase_3_matriz"]["status"] == "completed"

    # Copy preflight is now ok.
    post = check_preconditions(ws, "copy")
    assert post.ok is True, (
        f"copy preflight must pass after iniciar; missing={post.missing} "
        f"blocked_by={post.blocked_by}"
    )

    # Artifacts on disk.
    assert (ws / "context.md").exists()
    assert (ws / "matriz_teste.yaml").exists()


# ---------------------------------------------------------------------------
# Test 3 — _load_briefing carries operator_decisions through to copy-orchestrator
# ---------------------------------------------------------------------------


def test_e2e_post_iniciar_build_copy_load_briefing_carries_operator_decisions(
    tmp_path: Path,
) -> None:
    """After iniciar succeeds, build_copy._load_briefing(ws) must expose
    operator_decisions with funil/persona/oferta/big_idea coming from the
    iniciar flags (FLOW_GAP-4 contract — Plan 08.1-05)."""
    from scripts.build_copy import _load_briefing

    ws = _bootstrap_research_completed_workspace(tmp_path)

    r = _run_iniciar(*_flag_args(ws))
    assert r.returncode == 0, (
        f"iniciar must succeed; got {r.returncode}\n{r.stderr}"
    )

    briefing = _load_briefing(ws)

    # operator_decisions must be present on the new path (context.md + matriz
    # both on disk ⇒ no legacy fallback).
    assert "operator_decisions" in briefing, (
        f"operator_decisions missing from briefing; keys={list(briefing.keys())}"
    )
    decisions = briefing["operator_decisions"]
    assert isinstance(decisions, dict), (
        f"operator_decisions must be dict; got {type(decisions).__name__}"
    )

    # All four operator-confirmed CLI inputs survive the round-trip.
    for key in ("funil", "persona", "oferta", "big_idea"):
        assert key in decisions, (
            f"{key} missing from operator_decisions; keys={list(decisions.keys())}"
        )
        assert decisions[key], f"{key} present but empty"

    # Spot-check values match the CLI flags.
    assert decisions["funil"].lower().startswith("bofu"), (
        f"funil should reflect --funnel bofu; got {decisions['funil']!r}"
    )
    assert "ana-55" in decisions["persona"], (
        f"persona should reflect --persona ana-55; got {decisions['persona']!r}"
    )
    assert "trial" in decisions["oferta"].lower(), (
        f"oferta should reflect --oferta trial; got {decisions['oferta']!r}"
    )
    assert "omega-3" in decisions["big_idea"].lower() or "55" in decisions["big_idea"], (
        f"big_idea should reflect --big-idea text; got {decisions['big_idea']!r}"
    )

    # Cells come from matriz_teste.yaml on the new path; vocabulario/objecoes
    # from the legacy briefing-suggestions.yaml fixture.
    assert isinstance(briefing.get("cells"), list) and len(briefing["cells"]) > 0
    assert briefing.get("vocabulario") is not None, (
        "vocabulario should still be merged from research/briefing-suggestions.yaml"
    )
    assert briefing.get("objecoes") is not None, (
        "objecoes should still be merged from research/briefing-suggestions.yaml"
    )


# ---------------------------------------------------------------------------
# Test 4 — validator failure keeps copy blocked
# ---------------------------------------------------------------------------


def test_e2e_validator_failure_keeps_copy_blocked(tmp_path: Path) -> None:
    """When iniciar's validator gate fails (e.g. ``--pipeline-version 1.0.0``
    passes the renderer but is rejected by context.schema.json), iniciar
    exits 3, marks phase_2_briefing='failed', does NOT advance phase_3_matriz.
    copy preflight must still report ok=False because phase_2_briefing is
    not 'completed'."""
    from lib.orchestration import check_preconditions
    from lib.pipeline_state import PipelineState

    ws = _bootstrap_research_completed_workspace(tmp_path)

    args = _flag_args(ws) + ["--pipeline-version", "1.0.0"]
    r = _run_iniciar(*args)
    assert r.returncode == 3, (
        f"iniciar should EXIT_FAIL (3); got {r.returncode}\n"
        f"stdout={r.stdout}\nstderr={r.stderr}"
    )

    state = PipelineState.read(ws).data
    phases = state["phases"]
    # phase_2_briefing is marked failed; phase_3_matriz untouched.
    assert phases["phase_2_briefing"]["status"] == "failed", (
        f"phase_2_briefing must be 'failed'; got {phases['phase_2_briefing']['status']}"
    )
    assert phases["phase_3_matriz"]["status"] == "pending", (
        f"phase_3_matriz must remain pending; got {phases['phase_3_matriz']['status']}"
    )

    # copy preflight stays blocked (phase_2_briefing != completed).
    result = check_preconditions(ws, "copy")
    assert result.ok is False, (
        f"copy preflight must remain blocked after validator failure; "
        f"missing={result.missing}"
    )
    assert "phase_2_briefing" in result.missing
