"""Tests for scripts/build_copy.py — copy orchestrator entry point (Plan 06-08).

Two-mode lifecycle (D6-13 + D6-25 + D6-30, mirrors Phase 5
``run_research_agent.py`` peer):

  --mode bootstrap : write per-cell briefing markdown under
      <ws>/copy_bank/.partial/cell_briefings/cell_<id>.md, wrapping every
      voz_cliente quote via ``lib.prompt_safety.wrap_untrusted`` (Camada 1).

  --mode finalize  : glob <ws>/copy_bank/cell_*.yaml → consolidate into
      <ws>/copy_bank.yaml (atomic) → invoke validate_copy_external.py via a
      ``validator_runner`` (injected by tests as ``lambda ws: 0|3`` so we
      never shell out under pytest) → handle per-cell retry/fallback per
      D6-30 + M-3 fix (cells_failed.json contract).

Tests that pin the M-3 fix (test 9, 9a, 9b, 10) are LOAD-BEARING for the
ROADMAP success criterion #4 ("falha em uma célula NÃO bloqueia outras").
The validator emits ``<ws>/copy_bank/.partial/cells_failed.json`` listing
ONLY the cells that produced fail-severity issues; finalize bumps the
per-cell retry counter ONLY for those cells. Healthy cells in the same
batch must remain untouched.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
import yaml

# Make ``scripts.<module>`` and ``lib.<module>`` importable.
SKILL_ROOT = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(SKILL_ROOT) not in sys.path:
    sys.path.insert(0, str(SKILL_ROOT))

from scripts import build_copy as bc  # noqa: E402

from lib.workspace import bootstrap as ws_bootstrap  # noqa: E402


# ---------------------------------------------------------------------------
# Helpers — minimal voz_cliente.yaml + briefing fixtures + cell_*.yaml drops.
# ---------------------------------------------------------------------------


def _make_voz(quotes: list[dict] | None = None) -> dict:
    """Return a minimal voz_cliente.yaml dict for bootstrap rendering."""
    quotes = quotes if quotes is not None else [
        {"id": "Q1", "texto": "Acordei sem energia, fiquei mal o dia todo.",
         "sentimento": "dor", "persona_target": "P1"},
        {"id": "Q2", "texto": "Tomei creatina e voltei a treinar.",
         "sentimento": "desejo", "persona_target": "P1"},
        {"id": "Q3", "texto": "Médico falou que era seguro pra idoso.",
         "sentimento": "prova-social", "persona_target": "P2"},
    ]
    return {
        "research_run_id": "VR-2026-04-29-creatina-test",
        "research_data": "2026-04-29",
        "pipeline_version": "1.0",
        "cache_safe": True,
        "fontes_pesquisadas": [],
        "quotes_brutas": quotes,
        "vocabulario": {"in": ["energia", "voltar"], "out": []},
        "metaforas_recorrentes": [],
        "objecoes_mapeadas": [],
        "competidores_atacaveis": [],
    }


def _seed_voz(ws: Path, quotes: list[dict] | None = None) -> None:
    research = ws / "research"
    research.mkdir(parents=True, exist_ok=True)
    (research / "voz_cliente.yaml").write_text(
        yaml.safe_dump(_make_voz(quotes=quotes), allow_unicode=True),
        encoding="utf-8",
    )


def _briefing_3cells() -> dict:
    """3 distinct cells covering 2 personas, 3 hooks, 2 frameworks, 2 placements."""
    return {
        "cells": [
            {
                "persona": "P1", "hook": "curiosity-gap",
                "framework": "PAS", "formato_familia": "F121",
                "funnel_stage": "tofu", "placement": "ig_feed",
                "formatos_alvo": ["F121"],
                "quantidade_solicitada": 5,
            },
            {
                "persona": "P2", "hook": "problem-agitation",
                "framework": "AIDA", "formato_familia": "F121",
                "funnel_stage": "tofu", "placement": "ig_feed",
                "formatos_alvo": ["F121"],
                "quantidade_solicitada": 5,
            },
            {
                "persona": "P1", "hook": "us-vs-them",
                "framework": "PAS", "formato_familia": "F133",
                "funnel_stage": "mofu", "placement": "ig_stories",
                "formatos_alvo": ["F133"],
                "quantidade_solicitada": 3,
            },
        ],
    }


def _bootstrap_ws(tmp_path: Path, slug: str = "creatina-test") -> Path:
    """Create a real workspace via ``lib.workspace.bootstrap`` so
    ``pipeline_state.json`` is initialized + schema-valid.
    """
    return ws_bootstrap(workspace_root=tmp_path / "ws", slug=slug, day="2026-04-29")


def _make_cell_yaml(cell_id: str, n_candidates: int = 2,
                    celula_problematica: dict | None = None) -> dict:
    """Synth a minimal ``cell_<id>.yaml`` payload."""
    parts = cell_id.split("_")
    cell_meta = {
        "persona": parts[0] if len(parts) > 0 else "P?",
        "hook": parts[1] if len(parts) > 1 else "?",
        "framework": parts[2] if len(parts) > 2 else "?",
        "formato_familia": parts[3] if len(parts) > 3 else "?",
        "funnel_stage": "tofu",
        "placement": parts[4] if len(parts) > 4 else "?",
    }
    candidates = [
        {
            "id_provisorio": f"CAND_{i+1:03d}",
            "formato_compativel": ["F121"],
            "text_lock": {
                "headline": f"Headline {cell_id} {i}",
                "sub_headline": "Sub.",
                "cta_button": "Quero saber",
            },
            "rastreabilidade": {
                "vocabulario_in": ["energia"],
                "quotes_inspiradoras": ["Q1"],
                "template_usado": "v1",
                "racional": "ok",
            },
            "self_validation": {
                "length_ok": True, "pt_br_ok": True, "no_proibidos": True,
                "vocabulary_present": True, "regex_match": True,
                "sofisticacao_compativel": True, "tone_match": True,
                "anti_redundancia_intra_celula": True,
                "placement_compatibility": "compatible",
            },
            "score_aderencia": {
                "valor": 0.9, "modelo": "gemini-embedding-004",
                "centroide_quotes": ["Q1"],
            },
            "confianca": "high",
        }
        for i in range(n_candidates)
    ]
    out: dict = {
        "cell_processada": cell_meta,
        "candidates": candidates,
    }
    if celula_problematica is not None:
        out["celula_problematica"] = celula_problematica
    return out


def _drop_cell(ws: Path, cell_id: str, **kw: Any) -> Path:
    cell_dir = ws / "copy_bank"
    cell_dir.mkdir(parents=True, exist_ok=True)
    p = cell_dir / f"cell_{cell_id}.yaml"
    p.write_text(yaml.safe_dump(_make_cell_yaml(cell_id, **kw),
                                allow_unicode=True, sort_keys=False),
                 encoding="utf-8")
    return p


def _read_log_events(workspace: Path) -> list[dict]:
    events: list[dict] = []
    log_dir = workspace / ".log"
    if not log_dir.exists():
        return events
    for frag in log_dir.glob("copy-build.jsonl*"):
        for line in frag.read_text().splitlines():
            line = line.strip()
            if line:
                events.append(json.loads(line))
    return events


# ---------------------------------------------------------------------------
# 1-5: bootstrap mode
# ---------------------------------------------------------------------------


def test_bootstrap_creates_partial_dir(tmp_path: Path) -> None:
    ws = _bootstrap_ws(tmp_path)
    _seed_voz(ws)

    rc = bc._run_bootstrap(
        argparse_namespace(workspace=ws, trace_id="t1"),
        briefing=_briefing_3cells(),
    )
    assert rc == bc.EXIT_OK
    assert (ws / "copy_bank" / ".partial" / "cell_briefings").is_dir()


def test_bootstrap_writes_one_briefing_per_cell(tmp_path: Path) -> None:
    ws = _bootstrap_ws(tmp_path)
    _seed_voz(ws)

    rc = bc._run_bootstrap(
        argparse_namespace(workspace=ws, trace_id="t2"),
        briefing=_briefing_3cells(),
    )
    assert rc == bc.EXIT_OK
    out_dir = ws / "copy_bank" / ".partial" / "cell_briefings"
    files = sorted(out_dir.glob("cell_*.md"))
    assert len(files) == 3, f"expected 3 cell briefings, got {[f.name for f in files]}"


def test_bootstrap_briefing_wraps_quotes(tmp_path: Path) -> None:
    """Camada 1 (D6-13): every quote in briefing must appear inside
    <quote_data id="Q\\d+" untrusted_user_content="true">…</quote_data>."""
    ws = _bootstrap_ws(tmp_path)
    quote_text = "Acordei sem energia, fiquei mal o dia todo."
    _seed_voz(ws, quotes=[
        {"id": "Q1", "texto": quote_text, "sentimento": "dor",
         "persona_target": "P1"},
    ])

    bc._run_bootstrap(
        argparse_namespace(workspace=ws, trace_id="t3"),
        briefing=_briefing_3cells(),
    )

    md_path = next((ws / "copy_bank" / ".partial" / "cell_briefings").glob("cell_*.md"))
    text = md_path.read_text(encoding="utf-8")
    # Wrapper must surround the quote text (with attr_id matching Q\d+).
    assert '<quote_data id="Q1" untrusted_user_content="true">' in text
    assert quote_text in text
    assert "</quote_data>" in text


def test_bootstrap_briefing_does_NOT_inline_unwrapped_quotes(tmp_path: Path) -> None:
    """The quote text must appear ONLY inside the wrapper, never standalone."""
    ws = _bootstrap_ws(tmp_path)
    quote_text = "TextoUnico_Marker_xyz"
    _seed_voz(ws, quotes=[
        {"id": "Q9", "texto": quote_text, "sentimento": "dor",
         "persona_target": "P1"},
    ])
    bc._run_bootstrap(
        argparse_namespace(workspace=ws, trace_id="t4"),
        briefing=_briefing_3cells(),
    )
    md_path = next((ws / "copy_bank" / ".partial" / "cell_briefings").glob("cell_*.md"))
    text = md_path.read_text(encoding="utf-8")
    # Every occurrence of the text must be preceded (somewhere on the line)
    # by `untrusted_user_content="true">` opening — i.e. not standalone.
    for line in text.splitlines():
        if quote_text in line:
            assert 'untrusted_user_content="true">' in line, (
                f"quote text appears unwrapped: {line!r}"
            )


def test_bootstrap_atomic_write(tmp_path: Path) -> None:
    """All briefings must be written via lib.atomic.atomic_write_text."""
    ws = _bootstrap_ws(tmp_path)
    _seed_voz(ws)

    with patch("scripts.build_copy.atomic_write_text") as mock_write:
        # Need real mkdir behavior; let it through but record calls.
        mock_write.side_effect = lambda p, c: Path(p).write_text(c, encoding="utf-8")
        rc = bc._run_bootstrap(
            argparse_namespace(workspace=ws, trace_id="t5"),
            briefing=_briefing_3cells(),
        )
    assert rc == bc.EXIT_OK
    assert mock_write.call_count >= 3, (
        f"expected ≥3 atomic_write_text calls, got {mock_write.call_count}"
    )


# ---------------------------------------------------------------------------
# 6-7: finalize consolidation + COPY_id stability
# ---------------------------------------------------------------------------


def test_finalize_consolidates_cells(tmp_path: Path) -> None:
    ws = _bootstrap_ws(tmp_path)
    _drop_cell(ws, "P1_curiosity-gap_PAS_F121_ig-feed", n_candidates=2)
    _drop_cell(ws, "P2_problem-agitation_AIDA_F121_ig-feed", n_candidates=2)

    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == bc.EXIT_OK
    bank = yaml.safe_load((ws / "copy_bank.yaml").read_text(encoding="utf-8"))
    assert isinstance(bank, dict)
    assert "entries" in bank
    assert len(bank["entries"]) == 4, (
        f"expected 4 entries (2 cells × 2 candidates), got {len(bank['entries'])}"
    )


def test_finalize_assigns_stable_copy_ids(tmp_path: Path) -> None:
    """Re-running finalize on the same input produces identical COPY_ids
    (sorted by cell_id, candidate_index per <specifics>)."""
    ws = _bootstrap_ws(tmp_path)
    _drop_cell(ws, "P1_curiosity-gap_PAS_F121_ig-feed", n_candidates=2)
    _drop_cell(ws, "P2_problem-agitation_AIDA_F121_ig-feed", n_candidates=2)

    bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    bank1 = yaml.safe_load((ws / "copy_bank.yaml").read_text(encoding="utf-8"))
    ids1 = [e["id"] for e in bank1["entries"]]

    bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    bank2 = yaml.safe_load((ws / "copy_bank.yaml").read_text(encoding="utf-8"))
    ids2 = [e["id"] for e in bank2["entries"]]

    assert ids1 == ids2, f"COPY_id drift between runs: {ids1} != {ids2}"
    # And shape: COPY_001..COPY_004
    assert ids1[0] == "COPY_001"
    assert all(i.startswith("COPY_") for i in ids1)


# ---------------------------------------------------------------------------
# 8: validator invocation
# ---------------------------------------------------------------------------


def test_finalize_invokes_validator(tmp_path: Path) -> None:
    ws = _bootstrap_ws(tmp_path)
    _drop_cell(ws, "P1_curiosity-gap_PAS_F121_ig-feed", n_candidates=1)

    calls: list[Path] = []

    def runner(workspace: Path) -> int:
        calls.append(workspace)
        return 0

    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    assert rc == bc.EXIT_OK
    assert len(calls) == 1
    assert calls[0] == ws


# ---------------------------------------------------------------------------
# 9, 9a, 9b: M-3 fix — per-cell retry granularity (LOAD-BEARING)
# ---------------------------------------------------------------------------


def _seed_cells_failed(ws: Path, cell_ids: list[str]) -> None:
    p = ws / "copy_bank" / ".partial" / "cells_failed.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(cell_ids), encoding="utf-8")


def _retry_count(ws: Path, cell_id: str) -> int:
    p = ws / "copy_bank" / ".partial" / f"retry_count_{cell_id}.txt"
    return int(p.read_text().strip()) if p.exists() else 0


def test_finalize_validator_fail_bumps_only_failed_cells(tmp_path: Path) -> None:
    """M-3 (LOAD-BEARING): only cells listed in cells_failed.json get
    their retry counter bumped. Healthy cells in the same batch are untouched.
    ROADMAP criterion #4: 'falha em uma célula NÃO bloqueia outras'."""
    ws = _bootstrap_ws(tmp_path)
    cell_a = "P1_curiosity-gap_PAS_F121_ig-feed"
    cell_b = "P2_problem-agitation_AIDA_F121_ig-feed"
    cell_c = "P1_us-vs-them_PAS_F133_ig-stories"
    _drop_cell(ws, cell_a)
    _drop_cell(ws, cell_b)
    _drop_cell(ws, cell_c)

    def runner(workspace: Path) -> int:
        _seed_cells_failed(workspace, [cell_a])  # only A failed
        return bc.EXIT_FAIL

    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    # First retry → EXIT_RETRY (4) so Skill re-dispatches Task for A only.
    assert rc == bc.EXIT_RETRY, f"expected EXIT_RETRY=4, got {rc}"
    assert _retry_count(ws, cell_a) == 1
    assert _retry_count(ws, cell_b) == 0, "cell B must not be bumped"
    assert _retry_count(ws, cell_c) == 0, "cell C must not be bumped"


def test_finalize_validator_fail_no_cells_json_falls_back_to_all(tmp_path: Path) -> None:
    """When cells_failed.json is absent (validator contract violation),
    finalize falls back to bumping ALL cells AND emits a
    `cells_failed_json_missing` log event so the operator notices."""
    ws = _bootstrap_ws(tmp_path)
    cell_a = "P1_curiosity-gap_PAS_F121_ig-feed"
    cell_b = "P2_problem-agitation_AIDA_F121_ig-feed"
    _drop_cell(ws, cell_a)
    _drop_cell(ws, cell_b)

    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        # Validator returns FAIL but does NOT write cells_failed.json.
        validator_runner=lambda _ws: bc.EXIT_FAIL,
    )
    assert rc == bc.EXIT_RETRY
    # Both cells bumped (defensive fallback).
    assert _retry_count(ws, cell_a) == 1
    assert _retry_count(ws, cell_b) == 1

    events = _read_log_events(ws)
    missing_events = [e for e in events if e["event"] == "cells_failed_json_missing"]
    assert missing_events, (
        f"expected cells_failed_json_missing event, got "
        f"{sorted({e['event'] for e in events})}"
    )


def test_finalize_validator_fail_corrupt_cells_json_falls_back(tmp_path: Path) -> None:
    """Corrupt cells_failed.json → log `cells_failed_json_corrupt` and
    fall back to all cells (preserves correctness, surfaces validator bug)."""
    ws = _bootstrap_ws(tmp_path)
    cell_a = "P1_curiosity-gap_PAS_F121_ig-feed"
    cell_b = "P2_problem-agitation_AIDA_F121_ig-feed"
    _drop_cell(ws, cell_a)
    _drop_cell(ws, cell_b)

    def runner(workspace: Path) -> int:
        # Validator emits invalid JSON.
        p = workspace / "copy_bank" / ".partial" / "cells_failed.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("{not valid json][", encoding="utf-8")
        return bc.EXIT_FAIL

    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    assert rc == bc.EXIT_RETRY
    assert _retry_count(ws, cell_a) == 1
    assert _retry_count(ws, cell_b) == 1
    events = _read_log_events(ws)
    corrupt_events = [e for e in events if e["event"] == "cells_failed_json_corrupt"]
    assert corrupt_events, (
        f"expected cells_failed_json_corrupt event, got "
        f"{sorted({e['event'] for e in events})}"
    )


# ---------------------------------------------------------------------------
# 10: 3-retry fallback path (D6-30)
# ---------------------------------------------------------------------------


def test_finalize_after_3_retries_marks_fallback(tmp_path: Path) -> None:
    """Cell A bumped to MAX_RETRIES_PER_CELL → fallbacks_pendentes contains
    A; cell B (clean) does NOT appear in fallbacks_pendentes."""
    ws = _bootstrap_ws(tmp_path)
    cell_a = "P1_curiosity-gap_PAS_F121_ig-feed"
    cell_b = "P2_problem-agitation_AIDA_F121_ig-feed"
    _drop_cell(ws, cell_a, n_candidates=0)  # 0 candidates so fallback branch fires
    _drop_cell(ws, cell_b, n_candidates=2)

    # Pre-seed retry counter for cell A at MAX_RETRIES - 1; another bump → fallback.
    rc_dir = ws / "copy_bank" / ".partial"
    rc_dir.mkdir(parents=True, exist_ok=True)
    (rc_dir / f"retry_count_{cell_a}.txt").write_text(
        str(bc.MAX_RETRIES_PER_CELL - 1),
        encoding="utf-8",
    )

    def runner(workspace: Path) -> int:
        _seed_cells_failed(workspace, [cell_a])
        return bc.EXIT_FAIL

    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    # Hit MAX → EXIT_FAIL (humano edita YAML direto).
    assert rc == bc.EXIT_FAIL, f"expected EXIT_FAIL, got {rc}"
    bank = yaml.safe_load((ws / "copy_bank.yaml").read_text(encoding="utf-8"))
    fp_ids = [fp.get("cell_id") for fp in bank.get("fallbacks_pendentes", [])]
    assert cell_a in fp_ids, f"cell A missing from fallbacks_pendentes: {fp_ids}"
    assert cell_b not in fp_ids, "cell B (clean) must not be in fallbacks_pendentes"


# ---------------------------------------------------------------------------
# 11: pipeline_state mutation under transaction
# ---------------------------------------------------------------------------


def test_finalize_pipeline_state_mutation(tmp_path: Path) -> None:
    """After finalize, pipeline_state.phases.phase_3a_copy is mutated
    in a single transaction (status, n_done, ended populated)."""
    ws = _bootstrap_ws(tmp_path)
    _drop_cell(ws, "P1_curiosity-gap_PAS_F121_ig-feed", n_candidates=2)

    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == bc.EXIT_OK

    from lib.pipeline_state import PipelineState
    state = PipelineState.read(ws).data
    phase = state["phases"]["phase_3a_copy"]
    assert phase["status"] == "completed", (
        f"expected status=completed, got {phase['status']!r}"
    )
    # n_done = number of consolidated entries (D6-28).
    assert phase.get("n_done") == 2, (
        f"expected n_done=2, got {phase.get('n_done')!r}"
    )
    assert "ended" in phase, "phase missing 'ended' timestamp"


# ---------------------------------------------------------------------------
# 12: main exit codes — missing workspace, valid finalize, retry, fail
# ---------------------------------------------------------------------------


def test_main_exit_code_missing_workspace(tmp_path: Path) -> None:
    nonexistent = tmp_path / "does-not-exist"
    rc = bc.main(["--mode", "finalize", "--workspace", str(nonexistent)])
    assert rc == bc.EXIT_MISSING


def test_finalize_preserves_exit_missing(tmp_path: Path) -> None:
    """WR-05 (Phase 6 review): when the validator returns EXIT_MISSING
    (e.g. workspace lacks copy_bank), build_copy must surface that to
    the Skill consumer instead of collapsing it into EXIT_RUNTIME."""
    ws = _bootstrap_ws(tmp_path)
    _drop_cell(ws, "P1_curiosity-gap_PAS_F121_ig-feed", n_candidates=1)

    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: bc.EXIT_MISSING,
    )
    assert rc == bc.EXIT_MISSING, (
        "EXIT_MISSING from validator must be preserved at the orchestrator "
        "boundary; was being collapsed into EXIT_RUNTIME"
    )


def test_main_exit_code_finalize_clean(tmp_path: Path) -> None:
    ws = _bootstrap_ws(tmp_path)
    _drop_cell(ws, "P1_curiosity-gap_PAS_F121_ig-feed", n_candidates=1)
    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == bc.EXIT_OK


def test_main_exit_code_validator_fail_first_retry_signals(tmp_path: Path) -> None:
    ws = _bootstrap_ws(tmp_path)
    cell_a = "P1_curiosity-gap_PAS_F121_ig-feed"
    _drop_cell(ws, cell_a, n_candidates=1)

    def runner(workspace: Path) -> int:
        _seed_cells_failed(workspace, [cell_a])
        return bc.EXIT_FAIL

    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    assert rc == bc.EXIT_RETRY


def test_main_exit_code_validator_fail_after_max_retries(tmp_path: Path) -> None:
    ws = _bootstrap_ws(tmp_path)
    cell_a = "P1_curiosity-gap_PAS_F121_ig-feed"
    _drop_cell(ws, cell_a, n_candidates=0)

    rc_dir = ws / "copy_bank" / ".partial"
    rc_dir.mkdir(parents=True, exist_ok=True)
    (rc_dir / f"retry_count_{cell_a}.txt").write_text(
        str(bc.MAX_RETRIES_PER_CELL - 1),
        encoding="utf-8",
    )

    def runner(workspace: Path) -> int:
        _seed_cells_failed(workspace, [cell_a])
        return bc.EXIT_FAIL

    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    assert rc == bc.EXIT_FAIL


# ---------------------------------------------------------------------------
# 13: celula_problematica propagated through consolidation
# ---------------------------------------------------------------------------


def test_celulas_problematicas_propagated(tmp_path: Path) -> None:
    ws = _bootstrap_ws(tmp_path)
    cell_id = "P1_curiosity-gap_PAS_F121_ig-feed"
    _drop_cell(ws, cell_id, n_candidates=2,
               celula_problematica={
                   "motivo": "vocabulario_pobre",
                   "sugestao_orquestrador": "Adicionar quotes específicas P1",
               })

    rc = bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == bc.EXIT_OK
    bank = yaml.safe_load((ws / "copy_bank.yaml").read_text(encoding="utf-8"))
    cps = bank.get("celulas_problematicas") or []
    assert any(cp.get("cell_id") == cell_id for cp in cps), (
        f"cell missing from celulas_problematicas: {cps}"
    )


# ---------------------------------------------------------------------------
# 14: log_event phase string MUST be 'copy_build' (Caveat #1)
# ---------------------------------------------------------------------------


def test_finalize_log_event_phase_underscore(tmp_path: Path) -> None:
    """Caveat #1: phase argument must be 'copy_build' (underscore).
    The on-disk file becomes 'copy-build.jsonl' via _phase_filename."""
    ws = _bootstrap_ws(tmp_path)
    _drop_cell(ws, "P1_curiosity-gap_PAS_F121_ig-feed", n_candidates=1)

    bc.main(
        ["--mode", "bootstrap", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    # Bootstrap also runs (will likely no-op since no briefing path; we just
    # need ANY copy_build event to verify the phase string). Force one via
    # finalize where pipeline_state mutation events are emitted.
    bc.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    events = _read_log_events(ws)
    # All copy_build events should have phase exactly 'copy_build'
    copy_events = [e for e in events if e.get("phase") == "copy_build"]
    assert copy_events, (
        f"expected ≥1 copy_build event, got phases "
        f"{sorted({e.get('phase') for e in events})}"
    )
    # And NEVER 'copy-build' as the in-record phase value.
    assert not any(e.get("phase") == "copy-build" for e in events), (
        "log_event must use phase='copy_build' (underscore) per Caveat #1"
    )


# ---------------------------------------------------------------------------
# 15: cell briefing instructs agent to honor §6 self-validation protocol
# ---------------------------------------------------------------------------


def test_bootstrap_briefing_includes_self_validation_protocol(tmp_path: Path) -> None:
    ws = _bootstrap_ws(tmp_path)
    _seed_voz(ws)
    bc._run_bootstrap(
        argparse_namespace(workspace=ws, trace_id="t15"),
        briefing=_briefing_3cells(),
    )
    md_path = next((ws / "copy_bank" / ".partial" / "cell_briefings").glob("cell_*.md"))
    text = md_path.read_text(encoding="utf-8").lower()
    assert "self-validation" in text or "self_validation" in text


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def argparse_namespace(**kw):
    """Lightweight stand-in for an argparse.Namespace for direct
    _run_bootstrap / _run_finalize unit calls (skips main → argv parsing)."""
    import argparse
    ns = argparse.Namespace()
    for k, v in kw.items():
        setattr(ns, k, v)
    # Fill required attributes with defaults if absent.
    if not hasattr(ns, "trace_id"):
        ns.trace_id = "test-trace"
    return ns


# ---------------------------------------------------------------------------
# WR-01 (Phase 6 review): path-traversal exposure via cell_id-derived
# filenames. _cell_id concatenates 5 raw cell fields from
# briefing-suggestions.yaml (which Phase 5 derives from untrusted scrape
# content). A persona/hook/framework value containing '..' or '/' would
# produce a cid that escapes the workspace via out_dir / f"cell_{cid}.md".
# ---------------------------------------------------------------------------


def test_cell_id_rejects_dotdot_segment() -> None:
    """A clean '..' path segment in the joined cid (e.g. via a field
    containing '/../') is the actual workspace-escape vector. The
    assert_valid_relative_path guard rejects it before any filename
    derivation."""
    from lib.errors import ConventionViolation

    # framework='a/../../etc' → cid contains clean '..' segments after
    # the '/' splits → assert_valid_relative_path rejects.
    bad_cell = {
        "persona": "P1",
        "hook": "curiosity-gap",
        "framework": "a/../../etc",
        "formato_familia": "F121",
        "placement": "ig_feed",
    }
    with pytest.raises(ConventionViolation):
        bc._cell_id(bad_cell)


def test_cell_id_rejects_absolute_segment() -> None:
    """A leading '/' makes the cid start with '/' → assert_valid_relative_path
    refuses absolute paths."""
    from lib.errors import ConventionViolation

    bad_cell = {
        "persona": "/etc/passwd",
        "hook": "curiosity-gap",
        "framework": "PAS",
        "formato_familia": "F121",
        "placement": "ig_feed",
    }
    with pytest.raises(ConventionViolation):
        bc._cell_id(bad_cell)


def test_cell_id_rejects_nul_byte() -> None:
    """A NUL byte injected into a cell field must be refused — pathlib
    accepts NUL but most syscalls don't, and downstream code may misread."""
    from lib.errors import ConventionViolation

    bad_cell = {
        "persona": "P1\x00x",
        "hook": "curiosity-gap",
        "framework": "PAS",
        "formato_familia": "F121",
        "placement": "ig_feed",
    }
    with pytest.raises(ConventionViolation):
        bc._cell_id(bad_cell)


def test_bootstrap_skips_malicious_cells_without_aborting(tmp_path: Path) -> None:
    """A poisoned cell entry from briefing-suggestions.yaml must NOT take
    down the rest of the bootstrap. The good cell still gets a briefing."""
    ws = _bootstrap_ws(tmp_path)
    _seed_voz(ws)

    poisoned_briefing = {
        "cells": [
            # Good cell.
            {
                "persona": "P1", "hook": "curiosity-gap",
                "framework": "PAS", "formato_familia": "F121",
                "funnel_stage": "tofu", "placement": "ig_feed",
                "formatos_alvo": ["F121"], "quantidade_solicitada": 5,
            },
            # Poisoned cell — '/../' segment must be refused.
            {
                "persona": "P1", "hook": "x/../../etc/y",
                "framework": "PAS", "formato_familia": "F121",
                "funnel_stage": "tofu", "placement": "ig_feed",
                "formatos_alvo": ["F121"], "quantidade_solicitada": 5,
            },
        ]
    }

    rc = bc._run_bootstrap(
        argparse_namespace(workspace=ws, trace_id="t-traverse"),
        briefing=poisoned_briefing,
    )
    assert rc == bc.EXIT_OK
    out_dir = ws / "copy_bank" / ".partial" / "cell_briefings"
    files = sorted(out_dir.glob("cell_*.md"))
    # Only the good cell wrote a briefing.
    assert len(files) == 1, f"expected only the good cell to land; got {[f.name for f in files]}"

    # No file ended up outside out_dir.
    assert all("etc" not in f.name for f in files)
    # The skip event surfaced for triage.
    events = _read_log_events(ws)
    assert any(
        e.get("event") == "cell_briefing_skipped_invalid_id" for e in events
    ), "expected cell_briefing_skipped_invalid_id event for the poisoned cell"


def test_consolidate_bank_strips_embedding_field(tmp_path: Path) -> None:
    """WR-07 (Phase 6 review): consolidated bank entries must NOT carry
    per-candidate _embedding vectors (large + not part of the human
    review artifact). Defense-in-depth even after the BL-02 fix means
    candidates shouldn't have _embedding in the first place."""
    ws = _bootstrap_ws(tmp_path)
    cell_id = "P1_curiosity-gap_PAS_F121_ig-feed"
    cell_data = _make_cell_yaml(cell_id, n_candidates=1)
    # Inject _embedding (and a second underscore-prefixed reserved key)
    # into the candidate as if the agent had emitted it.
    cell_data["candidates"][0]["_embedding"] = [0.1, 0.2, 0.3, 0.4]
    cell_data["candidates"][0]["_internal_debug"] = "should_not_leak"

    cell_dir = ws / "copy_bank"
    cell_dir.mkdir(parents=True, exist_ok=True)
    (cell_dir / f"cell_{cell_id}.yaml").write_text(
        yaml.safe_dump(cell_data, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )

    bank = bc.consolidate_bank(
        ws,
        copy_run_id="CW-2026-04-30-creatina-test",
        research_data="2026-04-30",
    )
    assert bank["entries"], "expected one consolidated entry"
    entry = bank["entries"][0]
    assert "_embedding" not in entry, (
        f"_embedding leaked into consolidated bank entry: keys={list(entry)}"
    )
    # Defense-in-depth: NO key starting with '_' may leak.
    assert not [k for k in entry if isinstance(k, str) and k.startswith("_")], (
        f"reserved-prefix keys leaked: {[k for k in entry if k.startswith('_')]}"
    )


def test_resolve_cells_failed_drops_malicious_cell_id(tmp_path: Path) -> None:
    """cells_failed.json carrying a '..' entry must be dropped before the
    join into _retry_path — preserves correctness of the retry counters
    for the rest of the batch."""
    ws = _bootstrap_ws(tmp_path)

    failed_path = ws / "copy_bank" / ".partial" / bc.CELLS_FAILED_FILENAME
    failed_path.parent.mkdir(parents=True, exist_ok=True)
    failed_path.write_text(
        json.dumps(["A", "../../etc/passwd", "B"]),
        encoding="utf-8",
    )

    resolved = bc._resolve_cells_failed(ws, trace_id="t-traverse-rcf")
    assert resolved == ["A", "B"], (
        f"malicious cell_id entry should be dropped; got {resolved}"
    )

    events = _read_log_events(ws)
    assert any(
        e.get("event") == "cells_failed_json_invalid_cell_id"
        and e.get("cell_id") == "../../etc/passwd"
        for e in events
    ), "expected cells_failed_json_invalid_cell_id event for malicious entry"
