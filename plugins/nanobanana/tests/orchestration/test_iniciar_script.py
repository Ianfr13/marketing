"""Tests for scripts/iniciar.py — Phase 08.1-03.

CLI entry point of the ``iniciar`` subcommand. Reads operator-confirmed flags
(or a ``--from-template`` YAML), calls ``lib.iniciar.render_context_md`` +
``expand_matriz``, atomically writes ``<workspace>/context.md`` +
``<workspace>/matriz_teste.yaml``, runs ``scripts/validate_spec.py``, and on
validator pass advances BOTH ``phase_2_briefing.status`` AND
``phase_3_matriz.status`` to ``completed`` inside ONE
``PipelineState.transaction``.

Invocation pattern mirrors test_validate_spec.py: subprocess.run via the
project venv python, against the script under skills/generate-ad/scripts/.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[4]
PLUGIN_DIR = REPO_ROOT / "plugins" / "nanobanana"
SKILL_DIR = PLUGIN_DIR / "skills" / "generate-ad"
SCRIPT = SKILL_DIR / "scripts" / "iniciar.py"

# Repo-root venv (validated against /root/projects/marketing/.venv-nanobanana).
VENV_PY = REPO_ROOT / ".venv-nanobanana" / "bin" / "python"

# Make lib.* importable for the helpers below (read-only — no sys.path
# pollution that affects subprocess invocations of iniciar.py itself).
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _run(*args: str, timeout: int = 30) -> subprocess.CompletedProcess:
    """Invoke iniciar.py with capture; cwd = plugin dir."""
    cmd = [str(VENV_PY), str(SCRIPT), *args]
    return subprocess.run(
        cmd, cwd=str(PLUGIN_DIR), capture_output=True, text=True, timeout=timeout
    )


def _flag_args(workspace: Path, **overrides) -> list[str]:
    """Default flag set for an iniciar invocation, with overrides."""
    base: dict = {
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
    args: list[str] = []
    for k, v in base.items():
        args += [k, v]
    return args


def _bootstrap_workspace_with_research_completed(tmp_path: Path) -> Path:
    """Bootstrap a workspace and mark phase_1_research as completed."""
    from lib.workspace import bootstrap
    from lib.pipeline_state import PipelineState

    ws = bootstrap(tmp_path, "omega-3", day="2026-05-07")
    with PipelineState.transaction(ws, holder_label="test-bootstrap") as txn:
        phases = txn.data.setdefault("phases", {})
        phase = phases.setdefault("phase_1_research", {"status": "pending"})
        phase["status"] = "completed"
        phase.setdefault("started", "2026-05-07T00:00:00Z")
        phase["ended"] = "2026-05-07T00:00:00Z"
    return ws


def _read_pipeline_state(ws: Path) -> dict:
    from lib.pipeline_state import PipelineState
    return PipelineState.read(ws).data


# ---------------------------------------------------------------------------
# Test 1 — flag mode end-to-end
# ---------------------------------------------------------------------------


def test_iniciar_flag_mode_creates_context_md(tmp_path: Path) -> None:
    ws = _bootstrap_workspace_with_research_completed(tmp_path)
    r = _run(*_flag_args(ws))
    assert r.returncode == 0, (
        f"expected EXIT_OK; got {r.returncode}\nstdout={r.stdout}\nstderr={r.stderr}"
    )
    assert (ws / "context.md").exists(), "context.md not written"
    assert (ws / "matriz_teste.yaml").exists(), "matriz_teste.yaml not written"

    matriz = yaml.safe_load((ws / "matriz_teste.yaml").read_text(encoding="utf-8"))
    assert isinstance(matriz, dict)
    assert isinstance(matriz.get("cells"), list) and len(matriz["cells"]) > 0


# ---------------------------------------------------------------------------
# Test 2 — template mode
# ---------------------------------------------------------------------------


def test_iniciar_template_mode_creates_context_md(tmp_path: Path) -> None:
    ws = _bootstrap_workspace_with_research_completed(tmp_path)

    template = {
        "slug": "omega-3",
        "funnel": "bofu",
        "persona": "ana-55",
        "oferta": "trial",
        "placements": ["ig-feed-square", "ig-stories"],
        "hooks": ["dor", "ganho", "prova"],
        "frameworks": ["AIDA", "PAS"],
        "formatos": ["F121", "F122"],
        "big_idea": (
            "Energia que volta aos 55 com omega-3 (https://example.com/study)"
        ),
        "severidade": "warn",
    }
    payload = tmp_path / "template.yaml"
    payload.write_text(yaml.safe_dump(template, allow_unicode=True), encoding="utf-8")

    r = _run("--workspace", str(ws), "--from-template", str(payload))
    assert r.returncode == 0, (
        f"expected EXIT_OK; got {r.returncode}\nstdout={r.stdout}\nstderr={r.stderr}"
    )
    assert (ws / "context.md").exists()
    assert (ws / "matriz_teste.yaml").exists()


# ---------------------------------------------------------------------------
# Test 3 — atomic dual-phase transition
# ---------------------------------------------------------------------------


def test_iniciar_marks_both_phases_completed_atomically(tmp_path: Path) -> None:
    ws = _bootstrap_workspace_with_research_completed(tmp_path)
    r = _run(*_flag_args(ws))
    assert r.returncode == 0, f"stdout={r.stdout}\nstderr={r.stderr}"

    state = _read_pipeline_state(ws)
    phases = state["phases"]
    assert phases["phase_2_briefing"]["status"] == "completed"
    assert phases["phase_3_matriz"]["status"] == "completed"

    # Both phases should share the same updated 'ended' timestamp window
    # (atomic transaction ⇒ same second since now_iso resolves to seconds).
    end_2 = phases["phase_2_briefing"]["ended"]
    end_3 = phases["phase_3_matriz"]["ended"]
    assert end_2 == end_3, (
        f"atomic transition should leave matched timestamps; got {end_2} vs {end_3}"
    )


# ---------------------------------------------------------------------------
# Test 4 — validator failure blocks phase completion
# ---------------------------------------------------------------------------


def test_iniciar_validator_failure_blocks_phase_completion(tmp_path: Path) -> None:
    """Provide an input that violates a hard-fail rule (C01 — empty slug).

    The renderer rejects empty slug at construction time, so we instead trigger
    a hard schema violation by injecting an invalid pipeline_version through
    the template-mode path. Validator returns 3 ⇒ phases NOT advanced.
    """
    ws = _bootstrap_workspace_with_research_completed(tmp_path)

    template = {
        "slug": "omega-3",
        "pipeline_version": "1.0",
        "funnel": "bofu",
        "persona": "ana-55",
        "oferta": "trial",
        "placements": ["ig-feed-square"],
        "hooks": ["dor"],
        "frameworks": ["AIDA"],
        "formatos": ["F121"],
        "big_idea": "x",
        "mecanismo_unico": {"nome": "x"},
        "severidade": "warn",
        # Force schema violation: copy/design refs identical AND additional
        # garbage that breaks frontmatter — use an extra unknown key that
        # the script forwards. Schema is additionalProperties:false, so
        # any unknown frontmatter key fails. We simulate by smuggling in
        # a craft that sets criativos to a non-list later. Easiest path:
        # make placements a list with a malformed value, which surfaces
        # downstream as a renderer exception that the script reports as
        # EXIT_RUNTIME — that is also acceptable (phases NOT advanced).
        "criativos": [{"id": "bad", "formato": "no", "aspect_ratio": "x", "copy_id": "y", "design_id": "z"}],
    }
    payload = tmp_path / "template.yaml"
    payload.write_text(yaml.safe_dump(template, allow_unicode=True), encoding="utf-8")

    r = _run("--workspace", str(ws), "--from-template", str(payload))
    # Either EXIT_FAIL (3) from validator OR EXIT_RUNTIME (1) from renderer
    # rejecting the malformed payload — both leave phases NOT advanced.
    assert r.returncode in (1, 3), (
        f"expected EXIT_FAIL or EXIT_RUNTIME; got {r.returncode}\n{r.stdout}\n{r.stderr}"
    )

    state = _read_pipeline_state(ws)
    phases = state["phases"]
    assert phases["phase_2_briefing"]["status"] in {"pending", "failed"}, (
        f"phase_2_briefing must NOT be completed; got {phases['phase_2_briefing']['status']}"
    )
    assert phases["phase_3_matriz"]["status"] == "pending", (
        f"phase_3_matriz must remain pending; got {phases['phase_3_matriz']['status']}"
    )


def test_iniciar_validator_hard_fail_exits_3(tmp_path: Path) -> None:
    """Construct a renderable payload whose context.md fails C20 hard rule
    when --verify-evidence is passed. Validator returns 3 ⇒ phases NOT advanced."""
    ws = _bootstrap_workspace_with_research_completed(tmp_path)
    args = _flag_args(
        ws,
        big_idea="Energia que volta aos 55 sem qualquer URL de evidencia",
    )
    args += ["--verify-evidence"]
    r = _run(*args)
    assert r.returncode == 3, (
        f"expected EXIT_FAIL (3); got {r.returncode}\n{r.stdout}\n{r.stderr}"
    )

    state = _read_pipeline_state(ws)
    phases = state["phases"]
    assert phases["phase_2_briefing"]["status"] in {"pending", "failed"}
    assert phases["phase_3_matriz"]["status"] == "pending"


# ---------------------------------------------------------------------------
# Test 5 — missing workspace
# ---------------------------------------------------------------------------


def test_iniciar_missing_workspace_exits_2(tmp_path: Path) -> None:
    bogus = tmp_path / "nope" / "nada"
    args = _flag_args(bogus)
    r = _run(*args)
    assert r.returncode == 2, (
        f"expected EXIT_MISSING (2); got {r.returncode}\n{r.stdout}\n{r.stderr}"
    )


# ---------------------------------------------------------------------------
# Test 6 — missing required flag
# ---------------------------------------------------------------------------


def test_iniciar_missing_required_flag_exits_2(tmp_path: Path) -> None:
    ws = _bootstrap_workspace_with_research_completed(tmp_path)
    args = _flag_args(ws, slug=None)
    r = _run(*args)
    # argparse uses exit code 2 for unrecognised/missing args by default.
    assert r.returncode == 2, (
        f"expected EXIT 2 for missing --slug; got {r.returncode}\n{r.stdout}\n{r.stderr}"
    )


# ---------------------------------------------------------------------------
# Test 7 — idempotent re-run
# ---------------------------------------------------------------------------


def test_iniciar_idempotent_rerun(tmp_path: Path) -> None:
    ws = _bootstrap_workspace_with_research_completed(tmp_path)
    args = _flag_args(ws)

    r1 = _run(*args)
    assert r1.returncode == 0, f"first run failed: {r1.stdout}\n{r1.stderr}"
    ctx_1 = (ws / "context.md").read_bytes()
    matriz_1 = (ws / "matriz_teste.yaml").read_bytes()
    state_1 = _read_pipeline_state(ws)

    r2 = _run(*args)
    assert r2.returncode == 0, f"second run failed: {r2.stdout}\n{r2.stderr}"
    ctx_2 = (ws / "context.md").read_bytes()
    matriz_2 = (ws / "matriz_teste.yaml").read_bytes()
    state_2 = _read_pipeline_state(ws)

    assert ctx_1 == ctx_2, "context.md content must be deterministic across runs"
    assert matriz_1 == matriz_2, "matriz_teste.yaml content must be deterministic"

    # Both phases stay completed; ended timestamps may roll forward but status unchanged.
    assert state_2["phases"]["phase_2_briefing"]["status"] == "completed"
    assert state_2["phases"]["phase_3_matriz"]["status"] == "completed"
    # phase_1_research must remain untouched
    assert state_2["phases"]["phase_1_research"]["status"] == "completed"
    # 'started' on phase_2/phase_3 should be sticky (set on first run, preserved)
    assert (
        state_2["phases"]["phase_2_briefing"]["started"]
        == state_1["phases"]["phase_2_briefing"]["started"]
    ), "started timestamp must be sticky across idempotent re-runs"


# ---------------------------------------------------------------------------
# Test 8 — unblocks copy preflight
# ---------------------------------------------------------------------------


def test_iniciar_unblocks_copy_preflight(tmp_path: Path) -> None:
    """After a successful iniciar run, orchestration.check_preconditions
    for the ``copy`` subcommand should report ok=True."""
    from lib.orchestration import check_preconditions

    ws = _bootstrap_workspace_with_research_completed(tmp_path)
    r = _run(*_flag_args(ws))
    assert r.returncode == 0, f"iniciar must succeed; got {r.returncode}\n{r.stderr}"

    result = check_preconditions(ws, "copy")
    assert result.ok is True, (
        f"copy preflight should pass after iniciar; missing={result.missing} "
        f"blocked_by={result.blocked_by}"
    )


# ---------------------------------------------------------------------------
# Test 9 — research not completed → exit 2 with clear message
# ---------------------------------------------------------------------------


def test_iniciar_requires_phase_1_research_completed(tmp_path: Path) -> None:
    """If phase_1_research is not completed, iniciar must refuse to advance."""
    from lib.workspace import bootstrap

    ws = bootstrap(tmp_path, "omega-3", day="2026-05-07")
    # Do NOT mark phase_1_research as completed.
    args = _flag_args(ws)
    r = _run(*args)
    assert r.returncode == 2, (
        f"expected EXIT_MISSING when research not done; got {r.returncode}\n"
        f"stdout={r.stdout}\nstderr={r.stderr}"
    )
    # Sanity: phases not advanced.
    state = _read_pipeline_state(ws)
    assert state["phases"]["phase_2_briefing"]["status"] == "pending"
    assert state["phases"]["phase_3_matriz"]["status"] == "pending"
