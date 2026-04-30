"""Tests for validate_design_bank_global.py - Plan 07-09."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

_SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))


def palette_a() -> dict:
    return {
        "fundo": "#FFFFFF",
        "texto_principal": "#111111",
        "cta_bg": "#E63946",
        "cta_text": "#FFFFFF",
    }


def palette_b() -> dict:
    return {
        "fundo": "#000000",
        "texto_principal": "#FFFFFF",
        "cta_bg": "#0A7C66",
        "cta_text": "#000000",
    }


def typography() -> dict:
    return {
        "headline": {"role": "primaria", "weight": "bold", "case": "uppercase", "size_relative": 0.12},
        "cta_button": {"role": "primaria", "weight": "bold", "case": "uppercase", "size_relative": 0.06},
    }


def entry(formato: str, hook: str, copy_id: str, *, colors: dict | None = None, placement: str = "ig_feed") -> dict:
    return {
        "id": f"DESIGN_{formato}_{hook}_{copy_id}_{placement}",
        "cell": {"formato": formato, "hook": hook, "copy_id": copy_id, "funnel_stage": "bofu", "placement": placement, "aspect_ratio": "4:5"},
        "color_lock": colors or palette_a(),
        "typography": typography(),
        "visual_anchors": ["produto central"],
        "contrast_check": {"headline_vs_fundo": 19.5, "cta_text_vs_cta_bg": 5.4, "todos_passam": True, "nivel": "AA"},
        "rastreabilidade": {"paleta_origem": "produto", "tom_aplicado": "urgente", "hook_origem": hook, "racional": "ok"},
        "composition": {"layer_priority": ["product", "headline", "cta"]},
        "aprovado": False,
        "manual_fallback": False,
    }


def write_bank(ws: Path, entries: list[dict]) -> None:
    ws.mkdir(parents=True, exist_ok=True)
    payload = {
        "design_run_id": "DW-2026-04-30-creatina-douravita",
        "research_data": "2026-04-30",
        "pipeline_version": "v1",
        "entries": entries,
        "celulas_problematicas": [],
        "fallbacks_pendentes": [],
    }
    (ws / "design_bank.yaml").write_text(yaml.safe_dump(payload, allow_unicode=True, sort_keys=False), encoding="utf-8")


def read_events(ws: Path) -> list[dict]:
    events: list[dict] = []
    for path in sorted((ws / ".log").glob("design-build.jsonl*")):
        if not path.is_file():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                events.append(json.loads(line))
    return events


def test_find_cross_batch_conflicts_detects_redundant_palette() -> None:
    from scripts.validate_design_bank_global import find_cross_batch_conflicts

    conflicts = find_cross_batch_conflicts([
        entry("F121", "curiosity-gap", "COPY_001", colors=palette_a()),
        entry("F127", "social-proof", "COPY_002", colors=palette_a()),
    ])
    assert conflicts
    score, cell_a, cell_b = conflicts[0]
    assert score > 0.85
    assert "F121_curiosity-gap_COPY_001" in cell_a
    assert "F127_social-proof_COPY_002" in cell_b


def test_find_cross_batch_conflicts_ignores_same_cell_placements() -> None:
    from scripts.validate_design_bank_global import find_cross_batch_conflicts

    conflicts = find_cross_batch_conflicts([
        entry("F121", "curiosity-gap", "COPY_001", colors=palette_a(), placement="ig_feed"),
        entry("F121", "curiosity-gap", "COPY_001", colors=palette_a(), placement="ig_stories"),
    ])
    assert conflicts == []


def test_find_cross_batch_conflicts_sorted_desc() -> None:
    from scripts.validate_design_bank_global import find_cross_batch_conflicts

    conflicts = find_cross_batch_conflicts([
        entry("F121", "a", "COPY_001", colors=palette_a()),
        entry("F127", "b", "COPY_002", colors=palette_a()),
        entry("F130", "c", "COPY_003", colors=palette_b()),
    ])
    scores = [row[0] for row in conflicts]
    assert scores == sorted(scores, reverse=True)


def test_main_exit_0_clean(tmp_path: Path) -> None:
    from scripts.validate_design_bank_global import EXIT_OK, main

    ws = tmp_path / "campaign"
    write_bank(ws, [entry("F121", "a", "COPY_001", colors=palette_a())])
    assert main(["--workspace", str(ws), "--trace-id", "t-clean"]) == EXIT_OK


def test_main_exit_3_on_conflicts(tmp_path: Path) -> None:
    from scripts.validate_design_bank_global import EXIT_CONFLICTS, main

    ws = tmp_path / "campaign"
    write_bank(ws, [
        entry("F121", "a", "COPY_001", colors=palette_a()),
        entry("F127", "b", "COPY_002", colors=palette_a()),
    ])
    assert main(["--workspace", str(ws), "--trace-id", "t-conflict"]) == EXIT_CONFLICTS


def test_main_missing_design_bank_exits_2(tmp_path: Path) -> None:
    from scripts.validate_design_bank_global import EXIT_MISSING, main

    ws = tmp_path / "campaign"
    ws.mkdir()
    assert main(["--workspace", str(ws)]) == EXIT_MISSING


def test_main_logs_conflict_events(tmp_path: Path) -> None:
    from scripts.validate_design_bank_global import main

    ws = tmp_path / "campaign"
    write_bank(ws, [
        entry("F121", "a", "COPY_001", colors=palette_a()),
        entry("F127", "b", "COPY_002", colors=palette_a()),
    ])
    main(["--workspace", str(ws), "--trace-id", "t-log"])
    events = read_events(ws)
    assert any(e.get("event") == "cosine_conflict_palette" for e in events)
    assert any(e.get("event") == "cross_batch_summary" and e.get("n_conflicts") == 1 for e in events)
