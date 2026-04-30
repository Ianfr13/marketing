"""Tests for lib.copy_render.render_box (D6-18, spec §11.1).

Renders one copy candidate as a 42-col unicode box using ``┌─┐│└─┘`` plus a
label / score / vocab / quotes line set immediately below.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest  # noqa: F401  (kept for future parametrize)

# sys.path bootstrap mirrors test_prompt_safety.py.
_SKILL_DIR = (
    Path(__file__).resolve().parents[2]
    / "skills"
    / "generate-ad"
)
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))

from lib.copy_render import BOX_WIDTH, render_box  # noqa: E402


# Canonical fixture mirroring spec §11.1 example.
_FIXTURE = dict(
    headline="ENERGIA DE VOLTA AOS 55",
    sub_headline="Não foi academia.",
    cta_button="Como assim?",
    copy_id="001",
    formato="F121",
    label="P1 × curiosity-gap × PAS",
    score=0.91,
    vocab=["energia", "voltar"],
    quotes=["Q12", "Q43"],
)


def _render() -> str:
    return render_box(**_FIXTURE)  # type: ignore[arg-type]


def _box_body_lines(rendered: str) -> list[str]:
    """Return the lines from the top border (inclusive) through the bottom
    border (inclusive)."""
    lines = rendered.splitlines()
    top_idx = next(i for i, ln in enumerate(lines) if ln.startswith("┌"))
    bot_idx = next(i for i, ln in enumerate(lines) if ln.startswith("└"))
    return lines[top_idx : bot_idx + 1]


def test_render_box_width() -> None:
    """Every box body line is exactly BOX_WIDTH (42) chars wide."""
    assert BOX_WIDTH == 42
    body = _box_body_lines(_render())
    for ln in body:
        assert len(ln) == BOX_WIDTH, (
            f"line {ln!r} has len {len(ln)}, expected {BOX_WIDTH}"
        )


def test_render_box_top_corner_chars() -> None:
    out = _render()
    first_box_line = next(ln for ln in out.splitlines() if ln.startswith("┌"))
    assert first_box_line.startswith("┌")
    assert "┐" in first_box_line
    assert first_box_line.endswith("┐")


def test_render_box_bottom_corner_chars() -> None:
    out = _render()
    bottom_line = next(ln for ln in out.splitlines() if ln.startswith("└"))
    assert bottom_line.startswith("└")
    assert "┘" in bottom_line
    assert bottom_line.endswith("┘")


def test_render_box_side_borders() -> None:
    """Every interior line (between top and bottom borders) starts and ends
    with ``│``."""
    body = _box_body_lines(_render())
    interior = body[1:-1]
    assert interior, "expected at least one interior line"
    for ln in interior:
        assert ln.startswith("│"), f"line {ln!r} missing left │"
        assert ln.endswith("│"), f"line {ln!r} missing right │"


def test_render_box_label_line() -> None:
    out = _render()
    assert "COPY_001 · F121" in out
    # Label echoed too.
    assert "P1 × curiosity-gap × PAS" in out


def test_render_box_score_vocab_quotes_line() -> None:
    out = _render()
    assert "score 0.91" in out
    assert "vocab [energia, voltar]" in out
    assert "quotes [Q12, Q43]" in out


def test_render_box_action_line() -> None:
    out = _render()
    assert "[✓ aprovar]" in out
    assert "[✗ descartar]" in out
    assert "[✎ editar]" in out


def test_render_box_long_headline_wraps() -> None:
    """Long headline must wrap into multiple interior lines, never overflow
    the 42-col width, and right-pad keeps every line at BOX_WIDTH."""
    long = dict(_FIXTURE)
    long["headline"] = "X" * 80
    out = render_box(**long)  # type: ignore[arg-type]
    body = _box_body_lines(out)
    interior = body[1:-1]
    # Multiple interior lines (headline alone wraps into ≥ 2).
    assert len(interior) > 4, (
        f"expected wrapped headline to add interior lines; got {len(interior)}"
    )
    # Width invariant survives wrapping.
    for ln in interior:
        assert len(ln) == BOX_WIDTH
