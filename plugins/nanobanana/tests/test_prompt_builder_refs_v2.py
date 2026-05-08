"""Phase 9.6-02: Multi-reference image conditioning + role taxonomy.

Locks the v2 contract on `lib.prompt_builder`:

- `produto.referencias_visuais: list[{path, role}]` — manual schema entries
  with role ∈ {product, brand_style, talent, lifestyle_context,
  competitor_anchor}.
- Auto-discovery from `<project_root>/brand/<slug>/` (role=product) and
  `<project_root>/briefing/meta-ads/criativos-drive/<slug>/`
  (role=brand_style). Slug derived from `produto.slug` or slugified `nome`.
- Manual entries override auto-discovery on duplicate resolved path.
- Cap at 14 refs total (NB2 limit).
- Captions surface in the narrative paragraph emitted by Phase 9.6-01.
- Legacy `foto_referencia` / `fotos_referencia` still works (Phase 9.2).

Source: /tmp/designer-research-2026-05-08.md (JumpFly Jura case +
cloud.google.com/blog ultimate prompting guide).
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from lib.format_loader import load_format
from lib.prompt_builder import (
    PromptBuildError,
    build_prompt,
)


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILLS / "references" / "formats"
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"


def _make_png(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\x89PNG\r\n\x1a\nfake")


# Helper that surfaces in GREEN; tolerate ImportError during RED.
def _ev2(briefing, project_root):
    from lib.prompt_builder import extract_reference_images_v2
    return extract_reference_images_v2(briefing, project_root=project_root)


# ---------------------------------------------------------------------------
# Manual schema entries
# ---------------------------------------------------------------------------
def test_referencias_visuais_schema_resolves_paths_with_roles(tmp_path: Path):
    _make_png(tmp_path / "brand" / "omega-3" / "pote-frente.png")
    _make_png(tmp_path / "ref" / "style.png")
    briefing = {
        "produto": {
            "nome": "ÔMEGA-3",
            "slug": "omega-3",
            "referencias_visuais": [
                {"path": "brand/omega-3/pote-frente.png", "role": "product"},
                {"path": "ref/style.png", "role": "brand_style"},
            ],
        }
    }
    refs = _ev2(briefing, project_root=tmp_path)
    assert len(refs) == 2
    paths_roles = {(Path(r["path"]).name, r["role"]) for r in refs}
    assert ("pote-frente.png", "product") in paths_roles
    assert ("style.png", "brand_style") in paths_roles


def test_role_validation_rejects_unknown_role(tmp_path: Path):
    _make_png(tmp_path / "x.png")
    briefing = {
        "produto": {
            "nome": "X", "slug": "x",
            "referencias_visuais": [{"path": "x.png", "role": "celebrity"}],
        }
    }
    with pytest.raises(PromptBuildError, match="role"):
        _ev2(briefing, project_root=tmp_path)


# ---------------------------------------------------------------------------
# Auto-discovery
# ---------------------------------------------------------------------------
def test_auto_discovery_brand_folder_attaches_product_role(tmp_path: Path):
    _make_png(tmp_path / "brand" / "omega-3" / "pote-frente.png")
    _make_png(tmp_path / "brand" / "omega-3" / "pote-verso.png")
    briefing = {"produto": {"nome": "ÔMEGA-3", "slug": "omega-3"}}
    refs = _ev2(briefing, project_root=tmp_path)
    assert len(refs) == 2
    assert all(r["role"] == "product" for r in refs)
    names = sorted(Path(r["path"]).name for r in refs)
    assert names == ["pote-frente.png", "pote-verso.png"]


def test_auto_discovery_criativos_drive_attaches_brand_style_role(tmp_path: Path):
    _make_png(
        tmp_path / "briefing" / "meta-ads" / "criativos-drive" / "omega-3" / "ref-1.png"
    )
    briefing = {"produto": {"nome": "ÔMEGA-3", "slug": "omega-3"}}
    refs = _ev2(briefing, project_root=tmp_path)
    assert len(refs) == 1
    assert refs[0]["role"] == "brand_style"
    assert Path(refs[0]["path"]).name == "ref-1.png"


def test_manual_entry_overrides_auto_discovery_on_duplicate_path(tmp_path: Path):
    """Manual override wins on duplicate resolved path."""
    _make_png(tmp_path / "brand" / "omega-3" / "pote-frente.png")
    briefing = {
        "produto": {
            "nome": "ÔMEGA-3", "slug": "omega-3",
            "referencias_visuais": [
                # Same path that auto-discovery would attach as 'product',
                # but operator chose 'lifestyle_context'.
                {"path": "brand/omega-3/pote-frente.png",
                 "role": "lifestyle_context"},
            ],
        }
    }
    refs = _ev2(briefing, project_root=tmp_path)
    assert len(refs) == 1, "duplicate path must dedupe to a single entry"
    assert refs[0]["role"] == "lifestyle_context", (
        "manual referencias_visuais entry must win over auto-discovery"
    )


def test_cap_at_14_refs_after_merge(tmp_path: Path):
    for i in range(15):
        _make_png(tmp_path / "brand" / "x" / f"r{i:02d}.png")
    briefing = {"produto": {"nome": "X", "slug": "x"}}
    with pytest.raises(PromptBuildError, match="14|cap"):
        _ev2(briefing, project_root=tmp_path)


# ---------------------------------------------------------------------------
# Legacy back-compat (Phase 9.2 contract)
# ---------------------------------------------------------------------------
def test_legacy_foto_referencia_still_works(tmp_path: Path):
    _make_png(tmp_path / "brand" / "creatina-pote.png")
    briefing = {
        "produto": {
            "nome": "creatina",
            "foto_referencia": "brand/creatina-pote.png",
        }
    }
    from lib.prompt_builder import extract_reference_images
    refs = extract_reference_images(briefing, project_root=tmp_path)
    assert len(refs) == 1
    assert refs[0].name == "creatina-pote.png"


# ---------------------------------------------------------------------------
# Captioning in narrative paragraph (build_prompt integration)
# ---------------------------------------------------------------------------
def _f121_inputs(scene: str, *, briefing: dict | None = None) -> dict:
    base_briefing = json.loads(
        (FIXTURES_DIR / "briefing_creatina.json").read_text(encoding="utf-8")
    )
    if briefing:
        base_briefing.update(briefing)
    return dict(
        criativo={"id": "F121-creatina-001", "aspect_ratio": "4:5"},
        copy_entry={
            "id": "COPY_001",
            "text_lock": {
                "headline": "CREATINA PREMIUM PELA METADE DO PREÇO",
                "cta_button": "Quero a minha",
            },
            "placement": "ig_feed",
            "tone": "energetic",
        },
        design_entry={
            "id": "DESIGN_001",
            "color_lock": {
                "fundo": "#1E3A8A",
                "texto_principal": "#FFFFFF",
                "cta_bg": "#F59E0B",
                "cta_text": "#FFFFFF",
            },
            "typography": {"headline_font": "Inter Bold",
                           "body_font": "Inter Regular"},
            "visual_concept": {"scene_description": scene},
        },
        briefing=base_briefing,
    )


def test_zero_refs_no_caption_in_narrative():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_inputs("Studio shot of jar"))
    pre_format = out.split("FORMAT:", 1)[0]
    assert "REFERENCE" not in pre_format.upper(), (
        "narrative must not contain reference captions when no refs"
    )


def test_one_product_ref_caption_in_narrative(tmp_path: Path):
    """When refs are passed via the new build_prompt kwarg, narrative shows
    a captioned line for each ref with its 1-indexed position and role."""
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    refs = [{"path": str(tmp_path / "ref1.png"), "role": "product"}]
    out = build_prompt(
        fmt=fmt,
        reference_images=refs,
        **_f121_inputs("Studio shot of jar"),
    )
    pre_format = out.split("FORMAT:", 1)[0]
    # Deterministic phrasing: "PRODUCT REFERENCE: ... in image 1"
    assert "PRODUCT REFERENCE" in pre_format
    assert "image 1" in pre_format


def test_multiple_refs_caption_indexes_each_image(tmp_path: Path):
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    refs = [
        {"path": str(tmp_path / "ref1.png"), "role": "product"},
        {"path": str(tmp_path / "ref2.png"), "role": "brand_style"},
        {"path": str(tmp_path / "ref3.png"), "role": "lifestyle_context"},
    ]
    out = build_prompt(
        fmt=fmt,
        reference_images=refs,
        **_f121_inputs("Studio shot of jar"),
    )
    pre_format = out.split("FORMAT:", 1)[0]
    assert "PRODUCT REFERENCE" in pre_format
    assert "STYLE REFERENCE" in pre_format
    # 1-indexed positions surface in narrative
    assert "image 1" in pre_format
    assert "image 2" in pre_format
    assert "image 3" in pre_format
