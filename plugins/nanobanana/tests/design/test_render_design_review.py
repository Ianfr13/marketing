"""Tests for scripts.render_design_review - Plan 07-08 review markdown."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import yaml

_SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))


def _composition() -> dict:
    return {
        "layer_priority": ["product", "headline", "cta"],
        "product_position": "center",
        "headline_position": "top-center",
        "safe_top_px": 0,
        "safe_bottom_px": 0,
        "safe_left_px": 0,
        "safe_right_px": 0,
    }


def _entry(
    *,
    formato: str = "F121",
    hook: str = "curiosity-gap",
    copy_id: str = "COPY_001",
    placement: str = "ig_feed",
    ar: str = "4:5",
    color_lock: dict | None = None,
    slide_n: int | None = None,
) -> dict:
    colors = color_lock or {
        "fundo": "#FFFFFF",
        "texto_principal": "#111111",
        "cta_bg": "#E63946",
        "cta_text": "#FFFFFF",
    }
    entry_id = f"DESIGN_{formato}_{hook}_{copy_id}_{placement}"
    if slide_n is not None:
        entry_id = f"{entry_id}_SLIDE_{slide_n}"
    cell = {
        "formato": formato,
        "hook": hook,
        "copy_id": copy_id,
        "funnel_stage": "bofu",
        "placement": placement,
        "aspect_ratio": ar,
    }
    if slide_n is not None:
        cell["slide_n"] = slide_n
    return {
        "id": entry_id,
        "cell": cell,
        "color_lock": colors,
        "typography": {
            "headline": {"role": "primaria", "weight": "bold", "case": "uppercase", "size_relative": 0.12},
            "cta_button": {"role": "primaria", "weight": "bold", "case": "uppercase", "size_relative": 0.06},
        },
        "visual_anchors": ["produto central"],
        "contrast_check": {"headline_vs_fundo": 19.5, "cta_text_vs_cta_bg": 5.4, "todos_passam": True, "nivel": "AA"},
        "rastreabilidade": {"paleta_origem": "produto", "tom_aplicado": "urgente", "hook_origem": hook, "racional": "ok"},
        "composition": _composition(),
        "aprovado": False,
        "manual_fallback": False,
    }


def _write_bank(ws: Path, entries: list[dict]) -> Path:
    ws.mkdir(parents=True, exist_ok=True)
    path = ws / "design_bank.yaml"
    payload = {
        "design_run_id": "DW-2026-04-30-creatina-douravita",
        "research_data": "2026-04-30",
        "pipeline_version": "v1",
        "entries": entries,
        "celulas_problematicas": [],
        "fallbacks_pendentes": [],
    }
    path.write_text(yaml.safe_dump(payload, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return path


def test_render_one_cell_one_placement(tmp_path: Path) -> None:
    from scripts.render_design_review import render_review

    ws = tmp_path / "campaign"
    _write_bank(ws, [_entry()])
    out = render_review(ws, "creatina-douravita")
    assert out.count("## F121 · curiosity-gap · COPY_001") == 1
    assert out.count("**layout:**") == 1


def test_render_writes_review_md_atomic(tmp_path: Path) -> None:
    from scripts.render_design_review import EXIT_OK, main

    ws = tmp_path / "campaign"
    _write_bank(ws, [_entry()])
    rc = main(["--workspace", str(ws), "--slug", "creatina-douravita"])
    assert rc == EXIT_OK
    assert (ws / "design_bank.review.md").exists()


def test_render_groups_same_cell_under_one_heading(tmp_path: Path) -> None:
    from scripts.render_design_review import render_review

    ws = tmp_path / "campaign"
    _write_bank(ws, [
        _entry(placement="ig_feed", ar="4:5"),
        _entry(placement="ig_stories", ar="9:16"),
        _entry(placement="fb_marketplace", ar="1:1"),
    ])
    out = render_review(ws, "creatina-douravita")
    assert out.count("## F121 · curiosity-gap · COPY_001") == 1
    assert out.count("paleta compartilhada") == 1
    assert out.count("**layout:**") == 3
    assert "ig_stories" in out and "9:16" in out


def test_render_carousel_emits_n_slides(tmp_path: Path) -> None:
    from scripts.render_design_review import render_review

    ws = tmp_path / "campaign"
    entries = [
        _entry(formato="C51", placement="ig_feed", ar="4:5", slide_n=i)
        for i in range(1, 5)
    ]
    _write_bank(ws, entries)
    out = render_review(ws, "creatina-douravita")
    assert out.count("## C51 · curiosity-gap · COPY_001") == 1
    for i in range(1, 5):
        assert f"slide {i}/4" in out


def test_render_cross_batch_conflicts_section(tmp_path: Path) -> None:
    from scripts.render_design_review import render_review

    ws = tmp_path / "campaign"
    color_lock = {
        "fundo": "#FFFFFF",
        "texto_principal": "#111111",
        "cta_bg": "#E63946",
        "cta_text": "#FFFFFF",
    }
    _write_bank(ws, [
        _entry(formato="F121", hook="curiosity-gap", copy_id="COPY_001", color_lock=color_lock),
        _entry(formato="F127", hook="social-proof", copy_id="COPY_002", color_lock=color_lock),
    ])
    out = render_review(ws, "creatina-douravita")
    assert "## Conflitos cross-batch" in out
    assert "similarity=1.00" in out
    assert "Cell F121" in out and "Cell F127" in out


def test_render_no_cross_batch_section_when_clean(tmp_path: Path) -> None:
    from scripts.render_design_review import render_review

    ws = tmp_path / "campaign"
    _write_bank(ws, [_entry()])
    out = render_review(ws, "creatina-douravita")
    assert "## Conflitos cross-batch" not in out


def test_render_idempotent(tmp_path: Path) -> None:
    from scripts.render_design_review import main

    ws = tmp_path / "campaign"
    _write_bank(ws, [_entry()])
    assert main(["--workspace", str(ws), "--slug", "creatina-douravita"]) == 0
    first = (ws / "design_bank.review.md").read_text(encoding="utf-8")
    assert main(["--workspace", str(ws), "--slug", "creatina-douravita"]) == 0
    second = (ws / "design_bank.review.md").read_text(encoding="utf-8")
    assert first == second


def test_main_missing_workspace_exits_2(tmp_path: Path) -> None:
    from scripts.render_design_review import EXIT_MISSING, main

    rc = main(["--workspace", str(tmp_path / "missing"), "--slug", "x"])
    assert rc == EXIT_MISSING


def test_main_missing_design_bank_exits_2(tmp_path: Path) -> None:
    from scripts.render_design_review import EXIT_MISSING, main

    ws = tmp_path / "campaign"
    ws.mkdir()
    rc = main(["--workspace", str(ws), "--slug", "x"])
    assert rc == EXIT_MISSING


def test_main_help_runs() -> None:
    script = _SKILL_DIR / "scripts" / "render_design_review.py"
    proc = subprocess.run(
        [sys.executable, str(script), "--help"],
        check=False,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0
    assert "usage" in proc.stdout.lower()
