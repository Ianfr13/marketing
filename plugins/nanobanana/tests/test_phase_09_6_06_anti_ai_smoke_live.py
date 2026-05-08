"""Phase 9.6-06 live smoke — 5 hooks × ig_feed × full anti-AI-look stack.

Wires every Phase 9.6 fix together against real Nano Banana Pro:

- 9.6-01 narrative paragraph (visual_concept.scene_description, OVERRIDE
  on bottom, ANTI-PATTERNS injected)
- 9.6-02 multi-reference auto-discovery from brand/omega-3/ + role taxonomy
- 9.6-03 two-step PT-BR text rendering (cached in /tmp scope)
- 9.6-04 default 2K resolution
- 9.6-05 scene_description includes the 4 anti-AI directives

Cost: 5 calls × $0.04 (Nano Banana Pro 2K) ≈ $0.20 + ~$0.005 chat. Hard
cap: $0.50 enforced via assertion on result.cost_usd cumulative.

Gating:
- @pytest.mark.smoke
- skipif no GEMINI_API_KEY  → CI never accidentally spends real money
- SMOKE_REUSE_PNG=<truthy>  → reuse cached PNGs instead of re-spending

PNGs persist at /tmp/phase-09.6-06-smoke/ for human visual review.
Visual diff at /tmp/9.6-visual-diff.png (5×2 grid) when 9.5 baseline
files exist locally.
"""

from __future__ import annotations

import json
import os
import re
import sys
from decimal import Decimal
from pathlib import Path

import pytest


_TESTS_DIR = Path(__file__).resolve().parent
_NB_ROOT = _TESTS_DIR.parent
_SKILL_DIR = _NB_ROOT / "skills" / "generate-ad"
sys.path.insert(0, str(_SKILL_DIR))


# Same hook lineup as Phase 8.8-03 smoke for direct visual comparability.
HOOKS = [
    ("before-after",  "ANTES E DEPOIS DA SUPLEMENTAÇÃO",      "Ver resultado"),
    ("curiosity-gap", "POR QUE OS CARDIOLOGISTAS PEDEM",      "Descobrir por quê"),
    ("pas",           "DOR NO PEITO É SINAL DE...",           "Saber mais"),
    ("social-proof",  "MILHARES DE 50+ JÁ USAM",              "Quero o meu"),
    ("us-vs-them",    "ÔMEGA 3 BARATO ≠ ÔMEGA 3 EFICAZ",      "Quero o eficaz"),
]


# Canonical azul Douravita design_lock — identical to Phase 8.8 smoke so
# any visible difference is attributable to Phase 9.6 changes only.
AZUL_DESIGN_LOCK = {
    "color_lock": {
        "fundo": "#1E3A8A",
        "fundo_secundario": "#3B82F6",
        "texto_principal": "#FFFFFF",
        "cta_bg": "#F59E0B",
        "cta_text": "#FFFFFF",
        "alert_color": "#DC2626",
        "divisor": "#3B82F6",
    },
    "typography": {
        "headline_font": "Inter Bold",
        "body_font": "Inter Regular",
    },
}


# Phase 9.6-05 compliant scene_description — includes all 4 anti-AI
# directive categories so the soft-validator returns 0 warnings.
ANTI_AI_SCENE = (
    "Wide environmental shot of a 60-year-old Brazilian retiree mid-action "
    "holding the matte navy Douravita ômega-3 bottle in soft window light, "
    "set in a warm home kitchen. Captured on Sony A7IV with 50mm prime at "
    "f/1.8, ISO 400, slight grain and slight asymmetry in the framing. "
    "Subject mid-action, environmental imperfection in the background, "
    "natural skin texture. Avoid: perfect, flawless, well-lit, generic "
    "gradient overlays, rounded UI cards, motivational poster aesthetic."
)


# Cumulative cost budget across all 5 hooks (hard cap).
_COST_LEDGER_PATH = Path("/tmp/phase-09.6-06-smoke/.cost-ledger.json")
_HARD_COST_CAP = Decimal("0.50")


def _read_cost_ledger() -> Decimal:
    if not _COST_LEDGER_PATH.exists():
        return Decimal("0")
    try:
        return Decimal(json.loads(_COST_LEDGER_PATH.read_text())["total_usd"])
    except (OSError, ValueError, KeyError, json.JSONDecodeError):
        return Decimal("0")


def _write_cost_ledger(total: Decimal) -> None:
    _COST_LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
    _COST_LEDGER_PATH.write_text(json.dumps({"total_usd": str(total)}) + "\n")


# ---------------------------------------------------------------------------
# 5-hook live smoke
# ---------------------------------------------------------------------------
@pytest.mark.smoke
@pytest.mark.skipif(
    not os.getenv("GEMINI_API_KEY"),
    reason="Phase 9.6-06 live smoke requires GEMINI_API_KEY (Nano Banana Pro)",
)
@pytest.mark.filterwarnings("ignore::UserWarning")
@pytest.mark.filterwarnings("ignore::FutureWarning")
@pytest.mark.filterwarnings("ignore::DeprecationWarning")
@pytest.mark.parametrize("hook_id,headline,cta", HOOKS)
def test_phase_096_06_anti_ai_5hook_smoke_live(
    hook_id, headline, cta, tmp_path
):
    """Phase 9.6-06 live smoke — 5 hooks × ig_feed × full 9.6 stack."""
    from lib.format_loader import load_format
    from lib.prompt_builder import build_prompt, extract_reference_images_v2
    from lib.image_provider import NanoBananaProvider
    from lib.copy_lock_confirmer import confirm_pt_br_strings
    from lib.designer_brief import validate_scene_description

    out_dir = Path("/tmp/phase-09.6-06-smoke")
    out_dir.mkdir(parents=True, exist_ok=True)
    cache_workspace = out_dir  # confirm_pt_br_strings caches under .cache/

    fmt = load_format(
        "F121", formats_dir=_SKILL_DIR / "references" / "formats"
    )
    briefing = json.loads(
        (_TESTS_DIR / "fixtures" / "briefing_omega3.json").read_text(
            encoding="utf-8"
        )
    )
    # Phase 9.6-02: explicit referencias_visuais entry pointing at the
    # committed brand product asset. Auto-discovery would also find this,
    # but we make it explicit so the test's ref-resolution surface is
    # deterministic regardless of fs walk ordering.
    briefing.setdefault("produto", {}).update({
        "slug": "omega-3",
        "referencias_visuais": [
            {"path": "brand/omega-3/pote-frente.png", "role": "product"},
        ],
    })
    briefing["render"] = {"resolution": "2K"}

    # Project root is the repo root — paths in referencias_visuais resolve
    # against it. Walk up from this test file to the marketing/ root.
    project_root = _NB_ROOT.parent.parent

    # ----- Phase 9.6-02 ref resolution -----
    refs = extract_reference_images_v2(briefing, project_root=project_root)
    assert refs, (
        f"[{hook_id}] no reference images resolved — auto-discovery + "
        f"manual referencias_visuais both empty"
    )
    assert any(r["role"] == "product" for r in refs), (
        f"[{hook_id}] no product-role reference image"
    )

    # ----- Phase 9.6-05 anti-AI scene soft-validate -----
    warnings = validate_scene_description(ANTI_AI_SCENE)
    assert warnings == [], (
        f"[{hook_id}] anti-AI scene missing directives: {warnings}"
    )

    # ----- Phase 9.6-03 two-step PT-BR text confirmation -----
    confirmed_list = confirm_pt_br_strings(
        [headline, cta], workspace=cache_workspace,
    )
    assert len(confirmed_list) == 2
    confirmed_map = {
        "headline": confirmed_list[0],
        "cta_button": confirmed_list[1],
    }
    # Diacritic preservation sanity. We don't bind to exact string equality
    # because the model may legitimately correct e.g. ÔMEGA-3 spelling.
    # Guard is lenient: pass if either the original input or the confirmed
    # output contains a PT-BR diacritic — i.e. confirmer didn't strip them
    # when the input itself had one. Some hooks (e.g. social-proof
    # "MILHARES DE 50+ JÁ USAM" + "Quero o meu") legitimately have no
    # diacritics in either headline or CTA → the assertion is a no-op.
    pt_br_diacritics = "ÔÉÁÍÓÚÇÃôéáíóúçãâêÂÊ"
    src_text = headline + cta
    out_text = confirmed_list[0] + confirmed_list[1]
    has_diacritics_in_src = any(ch in src_text for ch in pt_br_diacritics)
    if has_diacritics_in_src:
        assert any(ch in out_text for ch in pt_br_diacritics), (
            f"[{hook_id}] confirmer stripped diacritics from input "
            f"{src_text!r} → output {confirmed_list!r}"
        )

    copy_entry = {
        "id": f"COPY_OMEGA3_{hook_id}",
        "text_lock": {"headline": headline, "cta_button": cta},
        "placement": "ig_feed",
        "tone": "informative",
    }
    design_entry = {
        **AZUL_DESIGN_LOCK,
        "visual_concept": {"scene_description": ANTI_AI_SCENE},
    }
    criativo = {"id": f"F121-omega3-v3-{hook_id}", "aspect_ratio": "4:5"}

    # ----- Phase 9.6-01/02/03 prompt build with full stack -----
    prompt = build_prompt(
        criativo=criativo,
        copy_entry=copy_entry,
        design_entry=design_entry,
        fmt=fmt,
        briefing=briefing,
        reference_images=refs,
        text_lock_confirmed=confirmed_map,
    )

    # ----- Pre-flight (BEFORE $0.04 spend) -----
    pre_format = prompt.split("FORMAT:", 1)[0]
    assert "PRODUCT REFERENCE" in pre_format, (
        f"[{hook_id}] product ref caption missing from narrative"
    )
    assert "Render the text" in pre_format, (
        f"[{hook_id}] text-lock directive missing from narrative"
    )
    assert "ANTI-PATTERNS" in prompt, (
        f"[{hook_id}] OVERRIDE missing ANTI-PATTERNS block"
    )
    assert prompt.index("OVERRIDE") > prompt.index("FORMAT:"), (
        f"[{hook_id}] OVERRIDE not at bottom (Phase 9.6-01 ordering)"
    )

    hex_set = {h.upper() for h in re.findall(r"#[0-9A-Fa-f]{6}", prompt)}
    assert "#1E3A8A" in hex_set, (
        f"[{hook_id}] azul Douravita not in prompt — design_lock not propagated"
    )
    for leak in ("#E63946", "#FF6B35"):
        assert leak not in hex_set, (
            f"[{hook_id}] pre-08.8 default {leak} leaked into prompt"
        )
    assert "creatina" not in prompt.lower(), (
        f"[{hook_id}] creatina cross-product leak (Phase 8.7 invariant)"
    )

    # ----- Cost cap pre-check -----
    spent = _read_cost_ledger()
    if spent >= _HARD_COST_CAP:
        pytest.fail(
            f"cumulative cost {spent} >= hard cap {_HARD_COST_CAP}; aborting"
        )

    # ----- Spend -----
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
            reference_images=[Path(r["path"]) for r in refs],
            resolution="2K",
        )
        # Cost ledger update — best-effort (locking would require extra
        # plumbing for what is a single-process pytest run).
        _write_cost_ledger(spent + result.cost_usd)

    assert png_path.exists(), f"[{hook_id}] PNG not saved at {png_path}"
    size = png_path.stat().st_size
    assert size > 50_000, (
        f"[{hook_id}] PNG suspiciously small ({size} bytes) at {png_path}"
    )
    print(
        f"[{hook_id}] PNG persisted at {png_path} ({size} bytes)"
        + (f" cost=${result.cost_usd} elapsed={result.elapsed_sec:.1f}s"
           if result is not None else " (reused)")
    )
