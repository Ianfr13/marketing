"""Tests for FLOW_GAP-4 closure (Plan 08.1-05).

`scripts/build_copy.py` must read the operator-confirmed `<workspace>/context.md`
+ `<workspace>/matriz_teste.yaml` produced by `iniciar` (Phase 8.1) and weave
those decisions into the per-cell briefings emitted to the copy-writer subagent.

Backwards compat contract: legacy workspaces with only
`research/briefing-suggestions.yaml` keep working — `_load_briefing` falls back
to the legacy path and emits a `briefing_legacy_fallback` warning event.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pytest
import yaml

# conftest.py already wires SKILL_ROOT into sys.path.
SKILL_ROOT = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(SKILL_ROOT) not in sys.path:
    sys.path.insert(0, str(SKILL_ROOT))

from scripts import build_copy as bc  # noqa: E402

from lib.logger import merge as log_merge  # noqa: E402
from lib.workspace import bootstrap as ws_bootstrap  # noqa: E402


# ---------------------------------------------------------------------------
# Fixture builders — context.md + matriz_teste.yaml
# ---------------------------------------------------------------------------


def _minimal_context_md() -> str:
    """Render a schema-conformant context.md fixture text (frontmatter + body).

    Mirrors the iniciar.render_context_md output shape; we hand-craft here so
    the test isn't coupled to the renderer's exact whitespace choices.
    """
    fm = {
        "campanha_slug": "creatina-test",
        "pipeline_version": "1.0",
        "copy_bank_ref": "copy_bank.yaml",
        "design_bank_ref": "design_bank.yaml",
        "criativos": [],
    }
    fm_yaml = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False)
    body = (
        "## Funil\n\nbofu\n\n"
        "## Persona\n\nana-55-iniciante-em-suplementacao\n\n"
        "## Oferta\n\ntrial-30d-creatina-creapure\n\n"
        "## Big Idea\n\nVoltar a treinar aos 55 sem dor depende de creatina.\n\n"
        "## Mecanismo Único\n\n- **modo:** Creapure 5g/dia em jejum\n\n"
        "## Placements\n\n- ig-feed-square\n\n"
        "## Hooks\n\n- curiosity-gap\n\n"
        "## Frameworks\n\n- PAS\n\n"
        "## Formatos Família\n\n- F121\n\n"
        "## Defaults\n\n- **severidade_validacao:** warn\n"
    )
    return f"---\n{fm_yaml}---\n\n{body}"


def _minimal_matriz_yaml(n_cells: int = 2) -> str:
    """Render a matriz_teste.yaml fixture with n cells (default 2)."""
    cells = []
    for i in range(n_cells):
        cells.append({
            "id": f"ana-55_curiosity-gap_pas_f121_ig-feed-square",
            "persona": "ana-55",
            "hook": "curiosity-gap",
            "framework": "PAS",
            "formato_familia": "F121",
            "placement": "ig-feed-square",
            "incompatible": False,
            "incompatible_reason": None,
        })
        if n_cells > 1:
            # Ensure unique ids so consolidate-style reads don't collide
            cells[-1]["id"] = f"ana-55_curiosity-gap_pas_f121_ig-feed-square-{i}"
            cells[-1]["placement"] = f"ig-feed-square-{i}"
    return yaml.safe_dump({"cells": cells}, allow_unicode=True, sort_keys=False)


def _minimal_legacy_briefing_yaml() -> str:
    """Pre-Phase-8.1 fallback fixture: research/briefing-suggestions.yaml."""
    return yaml.safe_dump(
        {
            "cells": [
                {
                    "persona": "P1", "hook": "curiosity-gap",
                    "framework": "PAS", "formato_familia": "F121",
                    "funnel_stage": "tofu", "placement": "ig_feed",
                    "formatos_alvo": ["F121"], "quantidade_solicitada": 5,
                },
            ],
            "vocabulario": {"in": ["energia"], "out": []},
            "objecoes": [],
        },
        allow_unicode=True,
    )


def _seed_voz(ws: Path) -> None:
    research = ws / "research"
    research.mkdir(parents=True, exist_ok=True)
    voz = {
        "research_run_id": "VR-2026-04-29-creatina-test",
        "research_data": "2026-04-29",
        "pipeline_version": "1.0",
        "cache_safe": True,
        "fontes_pesquisadas": [],
        "quotes_brutas": [
            {"id": "Q1", "texto": "Voltei a treinar aos 55.",
             "sentimento": "desejo", "persona_target": "ana-55"},
        ],
        "vocabulario": {"in": [], "out": []},
        "metaforas_recorrentes": [],
        "objecoes_mapeadas": [],
        "competidores_atacaveis": [],
    }
    (research / "voz_cliente.yaml").write_text(
        yaml.safe_dump(voz, allow_unicode=True), encoding="utf-8"
    )


def _bootstrap_ws(tmp_path: Path, slug: str = "creatina-test") -> Path:
    return ws_bootstrap(workspace_root=tmp_path / "ws", slug=slug, day="2026-04-29")


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


def test_load_briefing_reads_context_md_when_present(tmp_path: Path) -> None:
    """Happy path: context.md + matriz_teste.yaml present → cells from matriz,
    operator decisions parsed from context.md body sections."""
    ws = _bootstrap_ws(tmp_path)
    (ws / "context.md").write_text(_minimal_context_md(), encoding="utf-8")
    (ws / "matriz_teste.yaml").write_text(_minimal_matriz_yaml(n_cells=2), encoding="utf-8")

    result = bc._load_briefing(ws)

    assert "cells" in result, "result must expose cells key"
    assert len(result["cells"]) == 2, "cells must come from matriz (2 entries)"

    decisions = result.get("operator_decisions") or {}
    assert decisions, "operator_decisions must be populated when context.md present"
    assert decisions.get("funil"), "funil decision must be parsed and non-empty"
    assert decisions.get("persona"), "persona decision must be parsed and non-empty"
    assert "ana-55" in decisions["persona"], "persona body content must round-trip"
    assert decisions.get("oferta"), "oferta decision must be parsed and non-empty"
    assert decisions.get("big_idea"), "big_idea decision must be parsed"


def test_load_briefing_falls_back_to_legacy_when_context_md_absent(tmp_path: Path) -> None:
    """Legacy path: only research/briefing-suggestions.yaml → fall back."""
    ws = _bootstrap_ws(tmp_path)
    research = ws / "research"
    research.mkdir(parents=True, exist_ok=True)
    (research / "briefing-suggestions.yaml").write_text(
        _minimal_legacy_briefing_yaml(), encoding="utf-8"
    )

    result = bc._load_briefing(ws)

    assert "cells" in result
    assert len(result["cells"]) == 1, "cells must come from legacy briefing"
    assert result["cells"][0]["persona"] == "P1"
    # operator_decisions must be absent or empty in legacy mode
    assert not result.get("operator_decisions"), \
        "operator_decisions must be absent/empty in legacy fallback"


def test_load_briefing_emits_warning_event_on_legacy_fallback(tmp_path: Path) -> None:
    """The legacy fallback path must emit a 'briefing_legacy_fallback' event."""
    ws = _bootstrap_ws(tmp_path)
    research = ws / "research"
    research.mkdir(parents=True, exist_ok=True)
    (research / "briefing-suggestions.yaml").write_text(
        _minimal_legacy_briefing_yaml(), encoding="utf-8"
    )

    bc._load_briefing(ws)

    # Logger writes per-process fragments under <ws>/.log/; merge() consolidates
    # them into copy-build.jsonl (kebab-cased phase name).
    log_merge(ws, phase="copy_build")
    log_path = ws / ".log" / "copy-build.jsonl"
    assert log_path.exists(), f"copy-build.jsonl must exist after fallback at {log_path}"
    events = [json.loads(line) for line in log_path.read_text().splitlines() if line.strip()]
    assert any(ev.get("event") == "briefing_legacy_fallback" for ev in events), \
        f"briefing_legacy_fallback event must be emitted; saw events: " \
        f"{[ev.get('event') for ev in events]}"


def test_render_cell_briefing_includes_operator_decisions() -> None:
    """render_cell_briefing must weave operator decisions into output markdown."""
    cell = {
        "persona": "ana-55", "hook": "curiosity-gap",
        "framework": "PAS", "formato_familia": "F121",
        "placement": "ig-feed-square",
        "funnel_stage": "bofu",
    }
    voz = {"quotes_brutas": []}
    decisions = {
        "funil": "bofu",
        "persona": "ana-55",
        "oferta": "trial-30d-creatina-creapure",
        "big_idea": "Voltar a treinar aos 55 sem dor depende de creatina.",
        "mecanismo_unico": "Creapure 5g/dia em jejum",
    }

    md = bc.render_cell_briefing(
        cell, voz, vocabulario=None, objecoes=None,
        operator_decisions=decisions,
    )

    assert "## Decisões do Operador" in md, "operator-decisions header must appear"
    assert "bofu" in md, "funil value must be woven in"
    assert "ana-55" in md, "persona value must be woven in"
    assert "trial-30d-creatina-creapure" in md, "oferta value must be woven in"
    assert "Voltar a treinar aos 55 sem dor depende de creatina." in md, \
        "big_idea text must be woven in verbatim"
    assert "Creapure 5g/dia em jejum" in md, \
        "mecanismo_unico value must be woven in"


def test_render_cell_briefing_back_compat_no_operator_decisions() -> None:
    """Legacy callers without operator_decisions kwarg must keep working."""
    cell = {
        "persona": "P1", "hook": "curiosity-gap",
        "framework": "PAS", "formato_familia": "F121",
        "placement": "ig_feed",
        "funnel_stage": "tofu",
    }
    voz = {"quotes_brutas": []}

    # No operator_decisions kwarg — must not raise
    md_no_kwarg = bc.render_cell_briefing(cell, voz, None, None)
    assert isinstance(md_no_kwarg, str) and md_no_kwarg.strip(), \
        "legacy call without operator_decisions must produce non-empty markdown"
    assert "# Briefing — copy-writer cell" in md_no_kwarg, \
        "legacy header must be preserved"
    assert "## Decisões do Operador" not in md_no_kwarg, \
        "decisions section must be ABSENT when no decisions provided"

    # Explicit operator_decisions=None — same back-compat
    md_none = bc.render_cell_briefing(
        cell, voz, None, None, operator_decisions=None,
    )
    assert "## Decisões do Operador" not in md_none


def test_run_bootstrap_writes_cell_briefings_with_operator_context(tmp_path: Path) -> None:
    """End-to-end: bootstrap a workspace with context.md + matriz, invoke
    _run_bootstrap, assert per-cell briefing files contain operator decisions."""
    ws = _bootstrap_ws(tmp_path)
    (ws / "context.md").write_text(_minimal_context_md(), encoding="utf-8")
    (ws / "matriz_teste.yaml").write_text(
        _minimal_matriz_yaml(n_cells=1), encoding="utf-8",
    )
    _seed_voz(ws)

    args = argparse.Namespace(
        workspace=ws,
        trace_id="copy-orchestrator-test",
    )

    rc = bc._run_bootstrap(args, briefing=None)
    assert rc == bc.EXIT_OK, f"_run_bootstrap returned {rc}, expected EXIT_OK"

    out_dir = ws / "copy_bank" / ".partial" / "cell_briefings"
    files = sorted(out_dir.glob("cell_*.md"))
    assert len(files) >= 1, f"at least one cell briefing must be written, found {files}"

    content = files[0].read_text(encoding="utf-8")
    assert "## Decisões do Operador" in content, \
        "cell briefing must include operator-decisions section"
    assert "bofu" in content, "funil decision must be woven into cell briefing"
    assert "ana-55" in content, "persona decision must be woven into cell briefing"
    assert "trial-30d-creatina-creapure" in content, \
        "oferta decision must be woven into cell briefing"
