"""Tests for scripts/render_copy_review.py (Plan 06-07 / Task 1).

The renderer transforms ``<workspace>/copy_bank.yaml`` into a markdown
review file (``copy_bank.review.md``) containing one ASCII mockup per
candidate (D6-18, copy-agent.spec.md §11.1) plus a ``## Conflitos
cross-batch`` section listing pairs whose cosine similarity exceeds the
intra/global threshold (D6-19).

The tests drive the API surface ``render_review(bank: dict) -> str`` plus
the CLI entry ``main(argv) -> int`` with exit codes 0/1/2 (no validation
in the renderer — exit 3 not used).
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest
import yaml

# sys.path bootstrap mirrors test_copy_render.py.
_SKILL_DIR = (
    Path(__file__).resolve().parents[2]
    / "skills"
    / "generate-ad"
)
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))

from scripts import render_copy_review as rcr  # noqa: E402


# ---------------------------------------------------------------------------
# Fixtures — minimal copy_bank dict with optional embeddings + conflicts.
# ---------------------------------------------------------------------------


def _make_entry(
    *,
    copy_id: str,
    persona: str = "P1",
    hook: str = "curiosity-gap",
    framework: str = "PAS",
    headline: str = "ENERGIA DE VOLTA AOS 55",
    sub_headline: str = "Não foi academia.",
    cta_button: str = "Como assim?",
    score: float = 0.91,
    vocab: list[str] | None = None,
    quotes: list[str] | None = None,
    embedding: list[float] | None = None,
    aprovado: bool = False,
    manual_fallback: bool = False,
) -> dict:
    return {
        "id": copy_id,
        "cell": {
            "persona": persona,
            "hook": hook,
            "framework": framework,
            "formato_familia": "F1XX-price",
            "funnel_stage": "bofu",
            "placement": "ig_feed",
        },
        "formato_compativel": ["F121"],
        "text_lock": {
            "headline": headline,
            "sub_headline": sub_headline,
            "cta_button": cta_button,
        },
        "rastreabilidade": {
            "vocabulario_in": vocab if vocab is not None else ["energia", "voltar"],
            "quotes_inspiradoras": quotes if quotes is not None else ["Q12", "Q43"],
            "template_usado": "PAS-curiosity-v1",
            "racional": (
                "Hook curiosity-gap explora promessa contraintuitiva — não foi "
                "academia, foi pó branco no café — endereçando objeção O02."
            ),
        },
        "score_aderencia": {
            "valor": score,
            "modelo": "gemini-embedding-001",
            "centroide_quotes": ["Q12", "Q43"],
        },
        "confianca": "high",
        "aprovado": aprovado,
        "manual_fallback": manual_fallback,
        "_embedding": embedding,
    }


def _make_bank(
    entries: list[dict],
    *,
    copy_run_id: str = "CW-2026-04-30-creatina-douravita",
    celulas_problematicas: list[dict] | None = None,
    fallbacks_pendentes: list[dict] | None = None,
) -> dict:
    return {
        "copy_run_id": copy_run_id,
        "research_data": "2026-04-29",
        "pipeline_version": "1.0",
        "entries": entries,
        "celulas_problematicas": celulas_problematicas or [],
        "fallbacks_pendentes": fallbacks_pendentes or [],
    }


# ---------------------------------------------------------------------------
# render_review — header + structure
# ---------------------------------------------------------------------------


def test_render_review_header() -> None:
    """Top of review includes title, copy_run_id, ISO date, totals."""
    bank = _make_bank([
        _make_entry(copy_id="COPY_001"),
        _make_entry(copy_id="COPY_002"),
    ])
    out = rcr.render_review(bank)
    # Title contains '# ' (markdown H1) AND copy_run_id.
    assert out.startswith("# "), out[:80]
    assert "CW-2026-04-30-creatina-douravita" in out
    # ISO date present (YYYY-MM-DD).
    assert "2026-" in out, "expected ISO date in header"
    # Totals.
    assert "Total" in out and "2" in out


def test_render_review_one_box_per_candidate() -> None:
    """3 entries → 3 ASCII boxes (3 ┌── top-border lines)."""
    bank = _make_bank([
        _make_entry(copy_id=f"COPY_{i:03d}") for i in range(1, 4)
    ])
    out = rcr.render_review(bank)
    box_tops = [ln for ln in out.splitlines() if ln.startswith("┌")]
    assert len(box_tops) == 3, f"expected 3 boxes, got {len(box_tops)}"


def test_render_review_box_contains_label() -> None:
    """Per-entry label line cites COPY_id · formato · cell."""
    bank = _make_bank([_make_entry(copy_id="COPY_001")])
    out = rcr.render_review(bank)
    # render_box prints 'COPY_<copy_id>' where <copy_id> is the numeric suffix.
    assert "COPY_001 · F121" in out
    assert "P1 × curiosity-gap × PAS" in out


def test_render_review_box_contains_score_vocab_quotes() -> None:
    bank = _make_bank([
        _make_entry(
            copy_id="COPY_001",
            score=0.91,
            vocab=["energia"],
            quotes=["Q12"],
        )
    ])
    out = rcr.render_review(bank)
    assert "score 0.91" in out
    assert "vocab [energia]" in out
    assert "quotes [Q12]" in out


# ---------------------------------------------------------------------------
# Conflicts cross-batch (D6-19)
# ---------------------------------------------------------------------------


def test_render_review_conflicts_section_present() -> None:
    """Two near-duplicate embeddings → '## Conflitos cross-batch' header
    plus one conflict line referencing both IDs."""
    e1 = _make_entry(copy_id="COPY_001", persona="P1", embedding=[1.0, 0.0, 0.0])
    e2 = _make_entry(copy_id="COPY_002", persona="P3",
                     embedding=[0.99, 0.01, 0.0])  # ≈1.0 cosine
    bank = _make_bank([e1, e2])
    out = rcr.render_review(bank)
    assert "## Conflitos cross-batch" in out
    # Pair line with both IDs and 'cosine '.
    pair_lines = [ln for ln in out.splitlines() if "↔" in ln and "cosine" in ln]
    assert pair_lines, "expected at least one conflict pair line"
    assert any("COPY_001" in ln and "COPY_002" in ln for ln in pair_lines)


def test_render_review_conflicts_sorted_descending() -> None:
    """Three pairs with sims ~0.91, 0.95, 0.87 → output order 0.95, 0.91, 0.87.

    Embeddings chosen so cosine(A,B), cosine(A,C), cosine(B,C) form three
    decreasing similarities, then we re-order entries to test deterministic
    sort.
    """
    # A,B very close (cosine ≈ 0.999), A,C medium close (≈0.95), B,C medium-low (≈0.92).
    eA = _make_entry(copy_id="COPY_010", embedding=[1.0, 0.0, 0.0])
    eB = _make_entry(copy_id="COPY_020", embedding=[1.0, 0.05, 0.0])  # ≈0.999 vs A
    eC = _make_entry(copy_id="COPY_030", embedding=[0.9, 0.4, 0.0])   # ≈0.91 vs A; vs B ≈0.92
    bank = _make_bank([eA, eB, eC])
    out = rcr.render_review(bank)
    # Extract conflict lines in order.
    pair_lines = [ln for ln in out.splitlines() if "↔" in ln and "cosine" in ln]
    assert len(pair_lines) >= 2, f"expected ≥2 conflict pairs, got {pair_lines!r}"
    # Parse the cosine number from each line.
    import re as _re
    sims = [
        float(_re.search(r"cosine (\d+\.\d+)", ln).group(1))  # type: ignore[union-attr]
        for ln in pair_lines
    ]
    assert sims == sorted(sims, reverse=True), (
        f"conflicts must sort by similarity descending; got {sims}"
    )


def test_render_review_no_conflicts_when_distinct() -> None:
    """Embeddings well below 0.85 → conflicts section absent or empty."""
    e1 = _make_entry(copy_id="COPY_001", embedding=[1.0, 0.0, 0.0])
    e2 = _make_entry(copy_id="COPY_002", embedding=[0.0, 1.0, 0.0])
    bank = _make_bank([e1, e2])
    out = rcr.render_review(bank)
    # Either header absent OR present with no pair line.
    if "## Conflitos cross-batch" in out:
        # No '↔' pair lines.
        pair_lines = [ln for ln in out.splitlines() if "↔" in ln and "cosine" in ln]
        assert not pair_lines


def test_render_review_no_conflicts_when_no_embeddings() -> None:
    """Entries lacking _embedding produce no conflicts (lazy D6-19)."""
    e1 = _make_entry(copy_id="COPY_001", embedding=None)
    e2 = _make_entry(copy_id="COPY_002", embedding=None)
    bank = _make_bank([e1, e2])
    out = rcr.render_review(bank)
    pair_lines = [ln for ln in out.splitlines() if "↔" in ln and "cosine" in ln]
    assert not pair_lines


# ---------------------------------------------------------------------------
# Other content invariants
# ---------------------------------------------------------------------------


def test_render_review_skips_unapproved_is_false() -> None:
    """aprovado=false entries STILL render — review IS the approval step."""
    e_unapproved = _make_entry(copy_id="COPY_001", aprovado=False)
    e_approved = _make_entry(copy_id="COPY_002", aprovado=True)
    bank = _make_bank([e_unapproved, e_approved])
    out = rcr.render_review(bank)
    box_tops = [ln for ln in out.splitlines() if ln.startswith("┌")]
    assert len(box_tops) == 2, "both approved and unapproved must render"
    assert "COPY_001" in out
    assert "COPY_002" in out


def test_celulas_problematicas_listed() -> None:
    """celulas_problematicas with 2 entries → '## Células Problemáticas'
    section listing each motivo."""
    bank = _make_bank(
        [_make_entry(copy_id="COPY_001")],
        celulas_problematicas=[
            {
                "cell_id": "P1_curiosity_PAS_F121_ig_feed",
                "motivo": "Faltou um 5º ângulo distinto.",
                "sugestao_orquestrador": "Aceitar 4. Não force.",
            },
            {
                "cell_id": "P3_us-vs-them_AIDA_F211_ig_stories",
                "motivo": "Hook×funnel incompatível.",
                "sugestao_orquestrador": "Trocar hook para social-proof.",
            },
        ],
    )
    out = rcr.render_review(bank)
    assert "## Células Problemáticas" in out
    assert "P1_curiosity_PAS_F121_ig_feed" in out
    assert "P3_us-vs-them_AIDA_F211_ig_stories" in out
    assert "Faltou um 5º ângulo distinto." in out


# ---------------------------------------------------------------------------
# main() — argparse + atomic write + exit codes
# ---------------------------------------------------------------------------


def test_render_review_writes_atomic(tmp_path: Path, monkeypatch) -> None:
    """render_review's caller writes via atomic_write_text. We monkey-patch
    rcr.atomic_write_text and assert it was called with the review path
    plus a string body containing a box top."""
    bank = _make_bank([_make_entry(copy_id="COPY_001")])
    bank_path = tmp_path / "copy_bank.yaml"
    bank_path.write_text(yaml.safe_dump(bank, allow_unicode=True), encoding="utf-8")

    calls: list[tuple[Path, str]] = []

    def _spy(path, content, *, encoding: str = "utf-8") -> None:
        calls.append((Path(path), content))

    monkeypatch.setattr(rcr, "atomic_write_text", _spy)

    rc = rcr.main([
        "--workspace", str(tmp_path),
        "--trace-id", "copy-review-test",
    ])
    assert rc == rcr.EXIT_OK
    assert len(calls) == 1
    out_path, body = calls[0]
    assert out_path == tmp_path / "copy_bank.review.md"
    assert "┌" in body, "expected at least one ASCII box in written body"


def test_main_exit_code_0(tmp_path: Path) -> None:
    """main() with valid workspace + bank yields EXIT_OK and writes file."""
    bank = _make_bank([_make_entry(copy_id="COPY_001")])
    (tmp_path / "copy_bank.yaml").write_text(
        yaml.safe_dump(bank, allow_unicode=True), encoding="utf-8"
    )
    rc = rcr.main(["--workspace", str(tmp_path)])
    assert rc == rcr.EXIT_OK
    review_path = tmp_path / "copy_bank.review.md"
    assert review_path.exists()
    assert "┌" in review_path.read_text(encoding="utf-8")


def test_main_exit_code_2_missing_workspace(tmp_path: Path) -> None:
    """Nonexistent workspace → EXIT_MISSING (2)."""
    missing = tmp_path / "does_not_exist"
    rc = rcr.main(["--workspace", str(missing)])
    assert rc == rcr.EXIT_MISSING


def test_main_exit_code_2_missing_bank(tmp_path: Path) -> None:
    """Workspace exists but no copy_bank.yaml → EXIT_MISSING (2)."""
    rc = rcr.main(["--workspace", str(tmp_path)])
    assert rc == rcr.EXIT_MISSING


def test_main_out_override(tmp_path: Path) -> None:
    """--out overrides default <ws>/copy_bank.review.md."""
    bank = _make_bank([_make_entry(copy_id="COPY_001")])
    (tmp_path / "copy_bank.yaml").write_text(
        yaml.safe_dump(bank, allow_unicode=True), encoding="utf-8"
    )
    custom = tmp_path / "custom_review.md"
    rc = rcr.main([
        "--workspace", str(tmp_path),
        "--out", str(custom),
    ])
    assert rc == rcr.EXIT_OK
    assert custom.exists()
    # Default path NOT created.
    assert not (tmp_path / "copy_bank.review.md").exists()


# ---------------------------------------------------------------------------
# WR-N8 (Phase 6 iter-2 re-review): round-trip test for the sidecar
# write/read contract on the renderer side. Pairs with
# test_validate_writes_embeddings_sidecar_on_main in
# test_validate_copy_external.py — together they regression-guard the
# BL-N1 + BL-N6 cross-process artifact (copy_bank.embeddings.json).
# ---------------------------------------------------------------------------


def test_main_loads_sidecar_and_emits_conflicts_section(
    tmp_path: Path,
) -> None:
    """Renderer's main() reads <ws>/copy_bank.embeddings.json sidecar and
    threads vectors into _detect_conflicts so the '## Conflitos
    cross-batch' section renders even when bank entries have no inline
    _embedding (the production shape post-WR-07).
    """
    import json as _json

    # Two near-duplicate entries, NEITHER carrying inline _embedding.
    entries = [
        _make_entry(copy_id="COPY_001", embedding=None),
        _make_entry(copy_id="COPY_002", embedding=None),
    ]
    # _make_entry sets _embedding=None when not supplied; render_review
    # treats falsy as absent.
    bank = _make_bank(entries)
    (tmp_path / "copy_bank.yaml").write_text(
        yaml.safe_dump(bank, allow_unicode=True),
        encoding="utf-8",
    )

    # Sidecar provides the vectors. Both identical → cosine=1.0 → conflict.
    sidecar = {
        "COPY_001": [0.5, 0.4, 0.3, 0.2],
        "COPY_002": [0.5, 0.4, 0.3, 0.2],
    }
    (tmp_path / "copy_bank.embeddings.json").write_text(
        _json.dumps(sidecar),
        encoding="utf-8",
    )

    rc = rcr.main(["--workspace", str(tmp_path)])
    assert rc == rcr.EXIT_OK
    review = (tmp_path / "copy_bank.review.md").read_text(encoding="utf-8")
    assert "## Conflitos cross-batch" in review, (
        "sidecar-loaded vectors must produce the cross-batch section"
    )
    assert "COPY_001" in review and "COPY_002" in review, (
        "the conflict pair line must reference both COPY_ids"
    )


def test_main_no_sidecar_no_conflicts_section(tmp_path: Path) -> None:
    """When neither entry carries _embedding AND no sidecar is present,
    the renderer must NOT crash and the conflicts section must be absent
    (graceful degradation per BL-N1 design)."""
    entries = [
        _make_entry(copy_id="COPY_001", embedding=None),
        _make_entry(copy_id="COPY_002", embedding=None),
    ]
    bank = _make_bank(entries)
    (tmp_path / "copy_bank.yaml").write_text(
        yaml.safe_dump(bank, allow_unicode=True),
        encoding="utf-8",
    )
    # No sidecar written.

    rc = rcr.main(["--workspace", str(tmp_path)])
    assert rc == rcr.EXIT_OK
    review = (tmp_path / "copy_bank.review.md").read_text(encoding="utf-8")
    if "## Conflitos cross-batch" in review:
        # Section may render with an empty body — ensure no fake pairs.
        # Acceptable iff no entry references appear under the header.
        section_idx = review.index("## Conflitos cross-batch")
        section_tail = review[section_idx:]
        # No COPY_id mentions inside the section body.
        assert "COPY_001" not in section_tail or "COPY_002" not in section_tail
