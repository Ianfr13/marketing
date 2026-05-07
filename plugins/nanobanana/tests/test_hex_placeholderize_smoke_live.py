"""Live smoke for Phase 8.8 §SC#4 — design_lock azul Douravita honors
across 5 hooks consistently (vs. the 1/5 of Phase 8.7 dry-run #2).

Generates 5 PNGs (~$0.20) using SAME design_lock for all, varies headline
per hook. PNGs persist in `/tmp/phase-08.8-03-smoke/` for human visual
confirmation that all 5 backgrounds are azul Douravita (#1E3A8A → #3B82F6
gradient), not the F121 default red/orange (#E63946/#FF6B35).

Gating:
  - @pytest.mark.smoke (registered in pyproject.toml)
  - skipif(not GEMINI_API_KEY) — CI never accidentally spends real money

Pre-flight prompt-text assertion blocks API spend if azul (#1E3A8A) absent
from the rendered prompt OR pre-Phase-8.8 F121 defaults (#E63946 / #FF6B35)
somehow leak through.

SMOKE_REUSE_PNG=<path-or-anything-truthy>: skip API call when an existing
PNG is already present at the expected path (saves cost during local
iteration; CI never sets this env var).
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

import pytest


# sys.path bootstrap — let `lib.format_loader`, `lib.prompt_builder`,
# and `lib.image_provider` import.
_TESTS_DIR = Path(__file__).resolve().parent
_NB_ROOT = _TESTS_DIR.parent
_SKILL_DIR = _NB_ROOT / "skills" / "generate-ad"
sys.path.insert(0, str(_SKILL_DIR))


HOOKS = [
    ("before-after",  "ANTES E DEPOIS DA SUPLEMENTAÇÃO",      "Ver resultado"),
    ("curiosity-gap", "POR QUE OS CARDIOLOGISTAS PEDEM",      "Descobrir por quê"),
    ("pas",           "DOR NO PEITO É SINAL DE...",           "Saber mais"),
    ("social-proof",  "MILHARES DE 50+ JÁ USAM",              "Quero o meu"),
    ("us-vs-them",    "ÔMEGA 3 BARATO ≠ ÔMEGA 3 EFICAZ",      "Quero o eficaz"),
]


# Canonical azul Douravita design_lock — used identically for ALL 5 hooks.
# This is the whole point of the smoke: prove the SAME palette renders
# consistently across hook variations (Phase 8.7 dry-run #2 showed only
# 1/5 honored it; the rest fell back to F121 template defaults).
AZUL_DESIGN_LOCK = {
    "color_lock": {
        "fundo": "#1E3A8A",            # azul Douravita
        "fundo_secundario": "#3B82F6", # azul claro gradient endpoint
        "texto_principal": "#FFFFFF",
        "cta_bg": "#F59E0B",           # gold accent
        "cta_text": "#FFFFFF",
        "alert_color": "#DC2626",      # red badge — keeps F121 urgência
        "divisor": "#3B82F6",
    },
    "typography": {
        "headline_font": "Inter Bold",
        "body_font": "Inter Regular",
    },
}


@pytest.mark.smoke
@pytest.mark.skipif(
    not os.getenv("GEMINI_API_KEY"),
    reason="Live smoke requires GEMINI_API_KEY (Nano Banana Pro via google-genai)",
)
@pytest.mark.filterwarnings("ignore::UserWarning")
@pytest.mark.filterwarnings("ignore::FutureWarning")
@pytest.mark.filterwarnings("ignore::DeprecationWarning")
@pytest.mark.parametrize("hook_id,headline,cta", HOOKS)
def test_5_hooks_all_render_azul_douravita(hook_id, headline, cta, tmp_path):
    """Phase 8.8 §SC#4: SAME design_lock × 5 hooks → 5 PNGs azul.

    Pre-flight prompt-text gate: aborts spend (saves $0.04 per render) if:
      - #1E3A8A absent from rendered prompt (design_lock not propagated), OR
      - #E63946 or #FF6B35 still present (Phase 8.8 placeholderize incomplete), OR
      - 'creatina' anywhere (Phase 8.7 cross-product invariant regression).

    Post-spend assertion: PNG file exists and is >50KB (provider may have
    written a stub on partial failure).
    """
    from lib.format_loader import load_format
    from lib.prompt_builder import build_prompt
    from lib.image_provider import NanoBananaProvider

    fmt = load_format(
        "F121", formats_dir=_SKILL_DIR / "references" / "formats"
    )
    briefing = json.loads(
        (_TESTS_DIR / "fixtures" / "briefing_omega3.json").read_text(encoding="utf-8")
    )
    copy_entry = {
        "id": f"COPY_OMEGA3_{hook_id}",
        "text_lock": {
            "headline": headline,
            "cta_button": cta,
        },
        "placement": "ig_feed",
        "tone": "informative",
    }
    criativo = {"id": f"F121-omega3-{hook_id}", "aspect_ratio": "4:5"}

    prompt = build_prompt(
        criativo=criativo,
        copy_entry=copy_entry,
        design_entry=AZUL_DESIGN_LOCK,
        fmt=fmt,
        briefing=briefing,
    )

    # PRE-FLIGHT prompt-text assertions (BEFORE 0.04 USD spend).
    hex_set = set(h.upper() for h in re.findall(r"#[0-9A-Fa-f]{6}", prompt))
    assert "#1E3A8A" in hex_set, (
        f"[{hook_id}] azul Douravita NOT in prompt — design_lock did not "
        f"propagate. hex_set={sorted(hex_set)}"
    )
    # F121 pre-08.8 defaults — these MUST be absent.
    for leak in ("#E63946", "#FF6B35"):
        assert leak not in hex_set, (
            f"[{hook_id}] pre-08.8 F121 default {leak} leaked into prompt — "
            f"hex placeholderize incomplete. hex_set={sorted(hex_set)}"
        )
    # Phase 8.7 cross-product invariant — never regress.
    assert "creatina" not in prompt.lower(), (
        f"[{hook_id}] cross-product LEAK regressed (Phase 8.7 invariant). "
        f"first 500 chars: {prompt[:500]!r}"
    )

    # OK to spend — pre-flight gate cleared.
    out_dir = Path("/tmp/phase-08.8-03-smoke")
    out_dir.mkdir(parents=True, exist_ok=True)
    png_path = out_dir / f"smoke_{hook_id}.png"

    if os.getenv("SMOKE_REUSE_PNG") and png_path.exists():
        print(f"[{hook_id}] reusing existing PNG {png_path}")
        result = None
    else:
        provider = NanoBananaProvider()
        result = provider.generate(
            prompt=prompt,
            aspect_ratio=criativo["aspect_ratio"],
            output=png_path,
        )

    assert png_path.exists(), (
        f"[{hook_id}] PNG not saved at {png_path}"
    )
    size = png_path.stat().st_size
    assert size > 50_000, (
        f"[{hook_id}] PNG suspiciously small ({size} bytes) at {png_path} — "
        f"provider may have written a stub"
    )
    print(
        f"[{hook_id}] PNG persisted at {png_path} ({size} bytes)"
        + (f" cost=${result.cost_usd} elapsed={result.elapsed_sec:.1f}s"
           if result is not None else " (reused, no spend)")
    )
