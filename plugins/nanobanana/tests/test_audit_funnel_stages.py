"""TDD tests for scripts/audit_funnel_stages.py — funnel-stage heuristic.

Phase 9.7-01: scans every format file under references/formats/, scores
TOFU/MOFU/BOFU keyword matches over name+subcategory+category+angles, picks
funnel_stage_primary = argmax, emits CSV.

Tests cover:
- classify() heuristic on synthetic exemplars (TOFU / MOFU / BOFU + edge cases)
- main() CLI emits CSV with the right schema
- low_confidence flag respects --threshold
- Real-catalog smoke (slow): 432 rows + zero crashes
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import pytest


# Locate audit_funnel_stages.py under plugins/nanobanana/scripts/
_NB_ROOT = Path(__file__).resolve().parents[1]  # plugins/nanobanana/
_SCRIPTS_DIR = _NB_ROOT / "scripts"
sys.path.insert(0, str(_SCRIPTS_DIR))


def _import_audit():
    """Lazy import so collection doesn't fail before the script exists."""
    import audit_funnel_stages  # type: ignore
    return audit_funnel_stages


# -----------------------------------------------------------------------------
# Helpers
# -----------------------------------------------------------------------------
def _meta(
    *,
    id_: str = "X01",
    name: str = "",
    category: str = "",
    subcategory: str = "",
    funnel_stages: list[str] | None = None,
    angles: list[str] | None = None,
    best_for: list[str] | None = None,
    event_tags: list[str] | None = None,
) -> dict:
    return {
        "id": id_,
        "name": name,
        "category": category,
        "subcategory": subcategory,
        "funnel_stages": funnel_stages or [],
        "angles": angles or [],
        "best_for": best_for or [],
        "event_tags": event_tags or [],
    }


def _write_format_md(
    *, dir_: Path, format_id: str,
    name: str, category: str, subcategory: str,
    funnel_stages: list[str],
    angles: list[str] | None = None,
    best_for: list[str] | None = None,
    event_tags: list[str] | None = None,
) -> Path:
    """Write a minimal valid format .md for end-to-end CSV generation."""
    fs_lines = "\n".join(f"- {s}" for s in funnel_stages)
    angles_block = "angles:\n" + "\n".join(f"- {a}" for a in (angles or [])) + "\n" if angles else ""
    best_block = "best_for:\n" + "\n".join(f"- {b}" for b in (best_for or [])) + "\n" if best_for else ""
    tags_block = "event_tags:\n" + "\n".join(f"- {t}" for t in (event_tags or [])) + "\n" if event_tags else ""
    fm = (
        "---\n"
        f"id: {format_id}\n"
        f"name: {name}\n"
        f"category: {category}\n"
        f"subcategory: {subcategory}\n"
        f"funnel_stages:\n{fs_lines}\n"
        f"{angles_block}{best_block}{tags_block}"
        "aspect_ratios:\n"
        "  '1:1':\n"
        "    pixels: '1080x1080'\n"
        "    recommended: true\n"
        "---\n\n"
        "## Prompt Template Nano Banana Pro\n\n"
        "```nano-banana-template\n"
        "Render {PRODUCT_NAME} in {ASPECT_RATIO}.\n"
        "```\n"
    )
    p = dir_ / f"{format_id}-test.md"
    p.write_text(fm, encoding="utf-8")
    return p


# -----------------------------------------------------------------------------
# classify() — pure-stage exemplars
# -----------------------------------------------------------------------------
def test_pure_bofu_scarcity():
    audit = _import_audit()
    res = audit.classify(_meta(
        name="Inventory Scarcity Alert",
        category="E-Commerce & DTC",
        subcategory="Urgency & Scarcity",
        funnel_stages=["mofu", "bofu"],
        angles=["escassez", "urgencia", "fomo", "ultimo-estoque"],
        best_for=["conversao-direta", "flash-sale", "end-of-stock"],
        event_tags=["last-chance", "flash-sale", "liquidation"],
    ))
    assert res.primary == "bofu"
    assert res.confidence >= 0.6


def test_pure_bofu_pricing_anchor():
    audit = _import_audit()
    res = audit.classify(_meta(
        name="Compare-at-Price MSRP Anchor",
        category="E-Commerce & DTC",
        subcategory="Pricing & Anchor",
        funnel_stages=["mofu", "bofu"],
        angles=["ancoragem-preco", "conversao", "discount"],
    ))
    assert res.primary == "bofu"


def test_pure_mofu_myth_vs_fact():
    audit = _import_audit()
    res = audit.classify(_meta(
        name="Myth vs Fact",
        category="Health & Wellness",
        subcategory="Education / Mechanism",
        funnel_stages=["mofu"],
    ))
    assert res.primary == "mofu"
    assert res.confidence >= 0.5


def test_pure_mofu_ingredient_breakdown():
    audit = _import_audit()
    res = audit.classify(_meta(
        name="Ingredient Breakdown",
        category="Supplements",
        subcategory="Education / Ingredient",
        funnel_stages=["tofu", "mofu"],
    ))
    assert res.primary == "mofu"


def test_pure_tofu_pattern_interrupt():
    audit = _import_audit()
    res = audit.classify(_meta(
        name="Pattern Interrupt Hook",
        category="Psychology, Viral & Trends",
        subcategory="Attention & Scroll-Stop",
        funnel_stages=["tofu", "mofu"],
        angles=["awareness", "scroll-stop"],
    ))
    assert res.primary == "tofu"


def test_pure_tofu_curiosity_open_loop():
    audit = _import_audit()
    res = audit.classify(_meta(
        name="Zeigarnik Effect / Open Loop",
        category="Cognitive Triggers & Psychology",
        subcategory="Curiosity & Incompletion",
        funnel_stages=["tofu", "mofu"],
    ))
    assert res.primary == "tofu"


# -----------------------------------------------------------------------------
# Tie + fallback
# -----------------------------------------------------------------------------
def test_tie_uses_first_declared_funnel_stage():
    audit = _import_audit()
    # Construct a synthetic format whose text contains exactly one TOFU keyword
    # ("hook") and one MOFU keyword ("expert"). Tie 1-1 → first declared
    # funnel_stage wins. We pick "mofu" first.
    res = audit.classify(_meta(
        name="Hook Expert",
        subcategory="Generic Layer",
        funnel_stages=["mofu", "tofu"],
    ))
    assert res.primary == "mofu"


def test_no_keyword_match_falls_back_to_first_declared():
    audit = _import_audit()
    res = audit.classify(_meta(
        name="Generic Brand Card",
        subcategory="Plain Aesthetic",
        funnel_stages=["bofu", "mofu"],
    ))
    assert res.primary == "bofu"
    assert res.confidence == 0.0


# -----------------------------------------------------------------------------
# Brazilian portuguese keywords
# -----------------------------------------------------------------------------
def test_brazilian_keywords_bofu():
    audit = _import_audit()
    res = audit.classify(_meta(
        name="Garantia de Troca / Devolucao Facil",
        category="Brasil & LATAM",
        subcategory="Confiança & Risco-Reverso",
        funnel_stages=["mofu", "bofu"],
        angles=["garantia", "risco-reverso"],
    ))
    assert res.primary == "bofu"


# -----------------------------------------------------------------------------
# Confidence math
# -----------------------------------------------------------------------------
def test_confidence_normalized_in_unit_interval():
    audit = _import_audit()
    res = audit.classify(_meta(
        name="Inventory Scarcity Alert",
        subcategory="Urgency & Scarcity",
        funnel_stages=["bofu"],
    ))
    assert 0.0 <= res.confidence <= 1.0
    s = sum(res.scores.values())
    if s > 0:
        top = max(res.scores.values())
        assert res.confidence == pytest.approx(top / s)


def test_confidence_zero_when_no_match():
    audit = _import_audit()
    res = audit.classify(_meta(
        name="Plain",
        subcategory="Plain",
        funnel_stages=["mofu"],
    ))
    assert res.confidence == 0.0


# -----------------------------------------------------------------------------
# CLI / CSV
# -----------------------------------------------------------------------------
def test_audit_writes_csv(tmp_path):
    audit = _import_audit()
    formats_dir = tmp_path / "formats"
    formats_dir.mkdir()
    _write_format_md(
        dir_=formats_dir, format_id="A01",
        name="Inventory Scarcity Alert", category="E-Commerce & DTC",
        subcategory="Urgency & Scarcity", funnel_stages=["mofu", "bofu"],
        angles=["escassez", "urgencia"],
    )
    _write_format_md(
        dir_=formats_dir, format_id="A02",
        name="Myth vs Fact", category="Health",
        subcategory="Education / Mechanism", funnel_stages=["mofu"],
    )
    _write_format_md(
        dir_=formats_dir, format_id="A03",
        name="Pattern Interrupt Hook", category="Viral",
        subcategory="Attention & Scroll-Stop", funnel_stages=["tofu", "mofu"],
    )
    csv_path = tmp_path / "audit.csv"
    rc = audit.main([
        "--formats-dir", str(formats_dir),
        "--out", str(csv_path),
    ])
    assert rc == 0
    assert csv_path.exists()
    with csv_path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert {r["format_id"] for r in rows} == {"A01", "A02", "A03"}
    by_id = {r["format_id"]: r for r in rows}
    assert by_id["A01"]["primary_inferred"] == "bofu"
    assert by_id["A02"]["primary_inferred"] == "mofu"
    assert by_id["A03"]["primary_inferred"] == "tofu"
    # Schema:
    expected_cols = {
        "format_id", "current_stages", "primary_inferred",
        "confidence", "evidence_keywords", "low_confidence",
    }
    assert expected_cols.issubset(rows[0].keys())


def test_audit_low_confidence_flag(tmp_path):
    audit = _import_audit()
    formats_dir = tmp_path / "formats"
    formats_dir.mkdir()
    # Plain format with no keyword matches → confidence=0 → low_confidence=true
    _write_format_md(
        dir_=formats_dir, format_id="B01",
        name="Plain", category="Plain", subcategory="Plain",
        funnel_stages=["mofu"],
    )
    csv_path = tmp_path / "audit.csv"
    rc = audit.main([
        "--formats-dir", str(formats_dir),
        "--out", str(csv_path),
        "--threshold", "0.5",
    ])
    assert rc == 0
    with csv_path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows[0]["low_confidence"] == "true"


# -----------------------------------------------------------------------------
# Real-catalog smoke — slow
# -----------------------------------------------------------------------------
@pytest.mark.slow
def test_audit_against_real_catalog_loads(tmp_path):
    audit = _import_audit()
    real_dir = (
        Path(__file__).resolve().parents[1]
        / "skills" / "generate-ad" / "references" / "formats"
    )
    csv_path = tmp_path / "audit.csv"
    rc = audit.main([
        "--formats-dir", str(real_dir),
        "--out", str(csv_path),
    ])
    assert rc == 0
    with csv_path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 432
    primaries = {r["primary_inferred"] for r in rows}
    assert primaries.issubset({"tofu", "mofu", "bofu"})
    assert primaries == {"tofu", "mofu", "bofu"}, "all 3 stages must appear"
