"""End-to-end regression for the ``validar`` + ``gerar`` flow — Phase 8.2-05.

Closes ROADMAP Phase 8.2 success criterion #6: a single test file exercises
the validar+gerar half of the pipeline against mock fixtures and asserts
both ``phase_4_validate`` and ``phase_5_generate`` reach ``completed``.

Scope:
    1. test_e2e_validar_advances_phase_4_and_unblocks_gerar — bootstrap a
       workspace with phases 1-3b completed + valid copy_bank.yaml +
       design_bank.yaml + design_bank.aprovado_por set; run validate_banks.py
       → exit 0 + ``phase_4_validate=completed`` + ``check_preconditions(ws,
       "gerar").ok is True``.
    2. test_e2e_gerar_finalize_advances_phase_5 — pre-seed celulas as all
       ``image_validated``; invoke ``_maybe_finalize_generate`` directly →
       ``phase_5_generate=completed``.
    3. test_e2e_validar_failure_keeps_gerar_blocked — corrupt cross-ref in
       design_bank.yaml; run validate_banks.py → exit 3 +
       ``phase_4_validate=failed`` + gerar preflight still blocked.
    4. test_e2e_post_iniciar_full_chain_to_phase_5 — full chain:
       bootstrap research-completed + run scripts/iniciar.py + populate
       copy_bank+design_bank+approval + run validate_banks.py + seed
       celulas image_validated + invoke finalize → assert ALL of
       phase_2_briefing, phase_3_matriz, phase_3a_copy, phase_3b_design,
       phase_4_validate, phase_5_generate end as ``completed``.

The chain crosses copy/design subagent invocations which are out of scope
for this E2E. Bootstrap copy_bank.yaml + design_bank.yaml + the
corresponding ``phase_3a_copy``/``phase_3b_design`` statuses directly
(mirrors test_iniciar_e2e.py bootstrapping ``phase_1_research=completed``
without running pesquisar). The test's job is to prove the validar+gerar
half wires correctly, not to re-test copy/design.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest
import yaml


# ---------------------------------------------------------------------------
# Paths — mirror tests/orchestration/test_validate_banks.py
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[4]
PLUGIN_DIR = REPO_ROOT / "plugins" / "nanobanana"
SKILL_DIR = PLUGIN_DIR / "skills" / "generate-ad"
SCRIPTS_DIR = SKILL_DIR / "scripts"
VALIDATE_BANKS = SCRIPTS_DIR / "validate_banks.py"
INICIAR_SCRIPT = SCRIPTS_DIR / "iniciar.py"
VENV_PY = REPO_ROOT / ".venv-nanobanana" / "bin" / "python"

COPY_FIXTURES = PLUGIN_DIR / "tests" / "copy" / "fixtures"

# Make ``lib.*`` and ``scripts.*`` importable for in-process helpers.
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))


# ---------------------------------------------------------------------------
# Helpers — fixture builders mirror test_validate_banks.py + test_iniciar_e2e.py
# ---------------------------------------------------------------------------


def _run_validate_banks(*args: str, timeout: int = 60) -> subprocess.CompletedProcess:
    cmd = [str(VENV_PY), str(VALIDATE_BANKS), *args]
    return subprocess.run(
        cmd, cwd=str(PLUGIN_DIR), capture_output=True, text=True, timeout=timeout
    )


def _iniciar_flag_args(workspace: Path) -> list[str]:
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
    flat: list[str] = []
    for k, v in base.items():
        flat += [k, v]
    return flat


def _run_iniciar(workspace: Path, timeout: int = 30) -> subprocess.CompletedProcess:
    cmd = [str(VENV_PY), str(INICIAR_SCRIPT), *_iniciar_flag_args(workspace)]
    return subprocess.run(
        cmd, cwd=str(PLUGIN_DIR), capture_output=True, text=True, timeout=timeout
    )


def _make_clean_copy_candidate(**overrides: Any) -> dict:
    """Mirror tests/copy/test_validate_copy_external.make_candidate."""
    base: dict = {
        "id_provisorio": "CAND_001",
        "formato_compativel": ["F121"],
        "text_lock": {
            "headline": "Energia de volta aos 55",
            "sub_headline": "O pó branco que devolve disposição.",
            "cta_button": "Quero saber",
        },
        "rastreabilidade": {
            "vocabulario_in": ["energia", "voltar"],
            "quotes_inspiradoras": ["Q12"],
            "template_usado": "curiosity-gap-v1",
            "racional": (
                "headline usa o gancho de curiosidade do template, "
                "sub_headline resolve com mecanismo do produto."
            ),
        },
        "self_validation": {
            "length_ok": True,
            "pt_br_ok": True,
            "no_proibidos": True,
            "vocabulary_present": True,
            "regex_match": True,
            "sofisticacao_compativel": True,
            "tone_match": True,
            "anti_redundancia_intra_celula": True,
            "placement_compatibility": "compatible",
        },
        "score_aderencia": {
            "valor": 0.91,
            "modelo": "gemini-embedding-001",
            "centroide_quotes": ["Q12"],
        },
        "confianca": "high",
    }
    for k, v in overrides.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            base[k] = {**base[k], **v}
        else:
            base[k] = v
    return base


def _make_clean_design_candidate(**overrides: Any) -> dict:
    base: dict = {
        "cell_processada": {
            "formato": "F121",
            "hook": "curiosity-gap",
            "copy_id": "COPY_001",
            "funnel_stage": "tofu",
            "placements_alvo": ["ig_feed"],
        },
        "design": {
            "color_lock": {
                "fundo": "#FFFFFF",
                "texto_principal": "#000000",
                "cta_bg": "#000000",
                "cta_text": "#FFFFFF",
            },
            "typography": {
                "headline": {
                    "role": "primaria",
                    "weight": "bold",
                    "case": "title",
                    "size_relative": 0.12,
                },
                "cta_button": {
                    "role": "primaria",
                    "weight": "bold",
                    "case": "uppercase",
                    "size_relative": 0.05,
                },
            },
            "visual_anchors": ["halo radial atrás do produto"],
            "contrast_check": {
                "headline_vs_fundo": 21.0,
                "cta_text_vs_cta_bg": 21.0,
                "todos_passam": True,
                "nivel": "AAA",
            },
            "rastreabilidade": {
                "paleta_origem": "produto.paleta.primaria + secundaria",
                "tom_aplicado": "premium",
                "hook_origem": "curiosity-gap",
                "racional": (
                    "Headline em preto sobre fundo branco maximiza contraste; "
                    "halo radial sublinha o produto sem competir com a copy."
                ),
            },
            "self_validation": {
                "paleta_dentro_do_permitido": True,
                "paleta_evita_proibidas": True,
                "contraste_minimo_AA": True,
                "schema_formato_respeitado": True,
                "safe_zones_aplicadas": True,
                "composition_AR_correto": True,
                "anti_redundancia_intra_campanha": True,
            },
            "confianca": "high",
            "visual_concept": {
                "hero_id": "default-hero",
                "scene_description": (
                    "Premium Douravita centered with soft editorial light, "
                    "subtle drop shadow, off-white surface, no clipart."
                ),
                "supporting_elements_used": [],
                "avoided": [],
            },
        },
        "diagnostico": {
            "tempo_gerar_segundos": 12,
            "tentativas_internas": 1,
            "contraste_minimo": "AAA",
        },
    }
    for k, v in overrides.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            base[k] = {**base[k], **v}
        else:
            base[k] = v
    return base


def _write_consolidated_copy_bank(ws: Path, entries: list[dict],
                                   *, aprovado_por: str | None = None) -> None:
    payload: dict[str, Any] = {
        "copy_run_id": "CW-test",
        "research_data": "2026-05-07",
        "pipeline_version": "2.0",
        "celulas_problematicas": [],
        "fallbacks_pendentes": [],
        "entries": entries,
    }
    if aprovado_por:
        payload["aprovado_por"] = aprovado_por
    (ws / "copy_bank.yaml").write_text(
        yaml.safe_dump(payload, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )


def _write_consolidated_design_bank(ws: Path, entries: list[dict],
                                     *, aprovado_por: str | None = None) -> None:
    payload: dict[str, Any] = {
        "design_run_id": "DW-test",
        "research_data": "2026-05-07",
        "pipeline_version": "2.0",
        "celulas_problematicas": [],
        "fallbacks_pendentes": [],
        "entries": entries,
    }
    if aprovado_por:
        payload["aprovado_por"] = aprovado_por
    (ws / "design_bank.yaml").write_text(
        yaml.safe_dump(payload, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )


def _write_per_cell_copy(ws: Path, cell_id: str, candidates: list[dict]) -> None:
    cell_dir = ws / "copy_bank"
    cell_dir.mkdir(parents=True, exist_ok=True)
    (cell_dir / f"cell_{cell_id}.yaml").write_text(
        yaml.safe_dump({"candidates": candidates}, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )


def _write_per_cell_design(ws: Path, cell_id: str, candidate: dict) -> None:
    cell_dir = ws / "design_bank"
    cell_dir.mkdir(parents=True, exist_ok=True)
    (cell_dir / f"cell_{cell_id}.yaml").write_text(
        yaml.safe_dump(candidate, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )


_REQUIRED_CELL_FIELDS = {
    "trace_id": "test-trace",
    "cost_so_far_usd": "0.0000",
    "retries": 0,
    "last_error": None,
    "lock": None,
}


def _make_cell_id(idx: int) -> str:
    """Synthesize a 6-dim cell id matching CELL_ID_RE."""
    return f"cellid{idx}_persona_hook_framework_format_placement"


def _seed_cells(ws: Path, *, statuses: list[str]) -> None:
    """Append celulas with given statuses via PipelineState transaction."""
    from lib.pipeline_state import PipelineState

    with PipelineState.transaction(ws, holder_label="test-seed-cells") as txn:
        for i, st in enumerate(statuses):
            cid = _make_cell_id(i)
            txn.data["celulas"][cid] = {"status": st, **_REQUIRED_CELL_FIELDS}


def _bootstrap_phases_1_through_3b(tmp_path: Path) -> Path:
    """Bootstrap workspace with phases 1, 2, 3, 3a, 3b all 'completed' via
    PipelineState transactions (no subagent invocations). Drop minimal
    research artifacts so build_copy._load_briefing wouldn't trip if
    invoked downstream."""
    from lib.pipeline_state import PipelineState
    from lib.workspace import bootstrap

    ws = bootstrap(tmp_path, "omega-3", day="2026-05-07")

    with PipelineState.transaction(ws, holder_label="test-bootstrap-pre-validar") as txn:
        phases = txn.data.setdefault("phases", {})
        ts = "2026-05-07T00:00:00Z"
        for key in (
            "phase_1_research",
            "phase_2_briefing",
            "phase_3_matriz",
            "phase_3a_copy",
            "phase_3b_design",
        ):
            phase = phases.setdefault(key, {"status": "pending"})
            phase["status"] = "completed"
            phase.setdefault("started", ts)
            phase["ended"] = ts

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


def _populate_clean_banks(ws: Path) -> None:
    """Drop the per-cell + consolidated copy_bank/design_bank artifacts that
    validate_banks.py needs to run cleanly. Mirrors
    test_validate_banks._bootstrap_full_pass_workspace except foundation
    state is already wired by the caller."""
    research_dir = ws / "research"
    research_dir.mkdir(exist_ok=True)
    (research_dir / "briefing.json").write_text(
        json.dumps({
            "produto": {
                "categoria": "suplemento",
                "paleta": {
                    "primaria": "#FFFFFF",
                    "secundaria": "#000000",
                    "proibidas": [],
                },
            },
        }, ensure_ascii=False),
        encoding="utf-8",
    )

    _write_per_cell_copy(ws, "P1_HOOK_AIDA_F121_FEED", [_make_clean_copy_candidate()])
    _write_per_cell_design(
        ws, "F121_curiosity-gap_COPY_001", _make_clean_design_candidate()
    )

    # Consolidated banks for cross_ref + approval gates.
    _write_consolidated_copy_bank(
        ws,
        [{"id": "COPY_001", "text_lock": {"headline": "x"}}],
        aprovado_por="ian@douravita.com.br",
    )
    _write_consolidated_design_bank(
        ws,
        [{
            "id": "DESIGN_001",
            "cell": {"copy_id": "COPY_001", "formato": "F121"},
        }],
        aprovado_por="ian@douravita.com.br",
    )


def _bootstrap_full_pass_pre_validar_workspace(tmp_path: Path) -> Path:
    """Workspace ready to feed validate_banks.py with every layer clean.

    Foundation: phases 1-3b already 'completed' via direct PipelineState
    mutation (skip the iniciar/copy/design subagent invocations they
    represent). context.md + matriz_teste.yaml come from a real iniciar.py
    run — they are required by validate_spec.py. Banks come from clean
    fixtures (mirrors test_validate_banks._bootstrap_full_pass_workspace).
    """
    from lib.pipeline_state import PipelineState
    from lib.workspace import bootstrap

    ws = bootstrap(tmp_path, "omega-3", day="2026-05-07")

    # Mark phase_1_research completed so iniciar.py preflight passes.
    with PipelineState.transaction(ws, holder_label="test-bootstrap-research") as txn:
        phases = txn.data.setdefault("phases", {})
        p1 = phases.setdefault("phase_1_research", {"status": "pending"})
        p1["status"] = "completed"
        p1.setdefault("started", "2026-05-07T00:00:00Z")
        p1["ended"] = "2026-05-07T00:00:00Z"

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

    r = _run_iniciar(ws)
    assert r.returncode == 0, (
        f"iniciar bootstrap failed: rc={r.returncode}\n{r.stderr}"
    )

    # iniciar.py marks phase_2_briefing + phase_3_matriz completed already.
    # Now mark phase_3a_copy + phase_3b_design completed (subagent stubs).
    with PipelineState.transaction(ws, holder_label="test-bootstrap-banks") as txn:
        phases = txn.data.setdefault("phases", {})
        ts = "2026-05-07T00:00:00Z"
        for key in ("phase_3a_copy", "phase_3b_design"):
            phase = phases.setdefault(key, {"status": "pending"})
            phase["status"] = "completed"
            phase.setdefault("started", ts)
            phase["ended"] = ts

    _populate_clean_banks(ws)
    return ws


# ---------------------------------------------------------------------------
# Test 1 — validar advances phase_4_validate AND unblocks gerar preflight
# ---------------------------------------------------------------------------


def test_e2e_validar_advances_phase_4_and_unblocks_gerar(tmp_path: Path) -> None:
    """Bootstrap phases 1-3b completed + clean banks; validate_banks.py
    must exit 0 + mark phase_4_validate completed + flip gerar preflight
    from blocked → ok."""
    from lib.orchestration import check_preconditions
    from lib.pipeline_state import PipelineState

    ws = _bootstrap_full_pass_pre_validar_workspace(tmp_path)

    # Sanity: pre-validar, gerar is blocked precisely on phase_4_validate.
    pre = check_preconditions(ws, "gerar")
    assert pre.ok is False, (
        f"gerar preflight must FAIL pre-validar; got ok=True (missing={pre.missing})"
    )
    assert "phase_4_validate" in pre.missing, (
        f"phase_4_validate must be the blocker; missing={pre.missing}"
    )

    # Run the canonical validar CLI.
    r = _run_validate_banks(str(ws), "--json")
    assert r.returncode == 0, (
        f"validate_banks.py should exit 0; got {r.returncode}\n"
        f"stdout={r.stdout}\nstderr={r.stderr}"
    )

    # phase_4_validate atomic transition to completed.
    state = PipelineState.read(ws).data
    p4 = state["phases"]["phase_4_validate"]
    assert p4["status"] == "completed", (
        f"phase_4_validate must be completed after validar; got {p4['status']}"
    )
    assert "started" in p4 and p4["started"]
    assert "ended" in p4 and p4["ended"]

    # gerar preflight now passes.
    post = check_preconditions(ws, "gerar")
    assert post.ok is True, (
        f"gerar preflight must pass after validar; missing={post.missing} "
        f"blocked_by={post.blocked_by}"
    )


# ---------------------------------------------------------------------------
# Test 2 — gerar finalize promotes phase_5_generate when all cells image_validated
# ---------------------------------------------------------------------------


def test_e2e_gerar_finalize_advances_phase_5(tmp_path: Path) -> None:
    """Continuing from validar-passed: seed celulas as all image_validated;
    invoke _maybe_finalize_generate(ws) → phase_5_generate=completed."""
    from lib.pipeline_state import PipelineState
    from scripts.run_tasks import _maybe_finalize_generate

    ws = _bootstrap_full_pass_pre_validar_workspace(tmp_path)

    # Run validar so phase_4_validate is completed (so the chain is realistic).
    r = _run_validate_banks(str(ws), "--json")
    assert r.returncode == 0, (
        f"validate_banks.py should exit 0; got {r.returncode}\n{r.stdout}"
    )

    # Pre-condition: phase_5_generate is NOT completed yet.
    p5_before = PipelineState.read(ws).data["phases"]["phase_5_generate"]
    assert p5_before["status"] != "completed", (
        f"phase_5_generate must start non-completed; got {p5_before['status']}"
    )

    # Seed celulas — all image_validated (mirrors run_tasks completion).
    _seed_cells(ws, statuses=["image_validated", "image_validated", "image_validated"])

    # Invoke the finalize hook directly (the pure 08.2-03 promotion path).
    _maybe_finalize_generate(ws)

    p5 = PipelineState.read(ws).data["phases"]["phase_5_generate"]
    assert p5["status"] == "completed", (
        f"phase_5_generate must be completed after finalize hook; got {p5}"
    )
    assert "started" in p5 and p5["started"]
    assert "ended" in p5 and p5["ended"]


# ---------------------------------------------------------------------------
# Test 3 — validar failure leaves gerar blocked
# ---------------------------------------------------------------------------


def test_e2e_validar_failure_keeps_gerar_blocked(tmp_path: Path) -> None:
    """Corrupt cross-ref in design_bank.yaml (copy_id missing from copy_bank);
    validate_banks.py exit 3 + phase_4_validate=failed + gerar preflight
    still blocked."""
    from lib.orchestration import check_preconditions
    from lib.pipeline_state import PipelineState

    ws = _bootstrap_full_pass_pre_validar_workspace(tmp_path)

    # Inject a cross-ref failure: design references a copy_id that doesn't exist.
    _write_consolidated_design_bank(
        ws,
        [{
            "id": "DESIGN_001",
            "cell": {"copy_id": "bogus-missing-id", "formato": "F121"},
        }],
        aprovado_por="ian@douravita.com.br",
    )

    r = _run_validate_banks(str(ws), "--json")
    assert r.returncode == 3, (
        f"validate_banks.py should exit 3 (validation failed); got {r.returncode}\n"
        f"stdout={r.stdout}\nstderr={r.stderr}"
    )
    payload = json.loads(r.stdout)
    assert payload["valid"] is False
    cats = {f["category"] for f in payload["failures"]}
    assert "cross_ref" in cats, f"expected cross_ref category; got {cats}"

    # phase_4_validate marked failed (not pending — atomic transition still happened).
    p4 = PipelineState.read(ws).data["phases"]["phase_4_validate"]
    assert p4["status"] == "failed", (
        f"phase_4_validate must be 'failed' after validation failure; got {p4['status']}"
    )

    # gerar preflight remains blocked: phase_4_validate != completed.
    post = check_preconditions(ws, "gerar")
    assert post.ok is False, (
        f"gerar preflight must remain blocked after validar failure; "
        f"missing={post.missing}"
    )
    assert "phase_4_validate" in post.missing


# ---------------------------------------------------------------------------
# Test 4 — full chain: iniciar → seed banks → validar → seed cells → finalize
# ---------------------------------------------------------------------------


def test_e2e_post_iniciar_full_chain_to_phase_5(tmp_path: Path) -> None:
    """Full chain regression — bootstrap research, run iniciar.py, mark
    phase_3a/3b completed (subagents stubbed), populate banks + approval,
    run validate_banks.py, seed celulas image_validated, invoke finalize.

    Asserts ALL of phase_2_briefing, phase_3_matriz, phase_3a_copy,
    phase_3b_design, phase_4_validate, phase_5_generate end as
    ``completed``. (phase_1_research was set in bootstrap.)
    """
    from lib.pipeline_state import PipelineState
    from scripts.run_tasks import _maybe_finalize_generate

    # _bootstrap_full_pass_pre_validar_workspace runs iniciar.py (advances
    # phase_2/phase_3) AND marks phase_3a/3b completed AND populates banks.
    ws = _bootstrap_full_pass_pre_validar_workspace(tmp_path)

    # Run validar — promotes phase_4_validate.
    r = _run_validate_banks(str(ws), "--json")
    assert r.returncode == 0, (
        f"validate_banks.py should exit 0; got {r.returncode}\n{r.stdout}"
    )

    # Seed celulas + finalize — promotes phase_5_generate.
    _seed_cells(ws, statuses=["image_validated", "image_validated"])
    _maybe_finalize_generate(ws)

    # Final assertion: every phase from briefing through generate is completed.
    phases = PipelineState.read(ws).data["phases"]
    for key in (
        "phase_1_research",
        "phase_2_briefing",
        "phase_3_matriz",
        "phase_3a_copy",
        "phase_3b_design",
        "phase_4_validate",
        "phase_5_generate",
    ):
        assert phases[key]["status"] == "completed", (
            f"{key} must be 'completed' at end of full chain; "
            f"got {phases[key]['status']}"
        )
