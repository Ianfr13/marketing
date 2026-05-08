"""Shared fixtures for design-writer integration tests.

The E2E tests simulate only the Task boundary: build_design writes briefing
markdowns, then a design-writer agent would read each briefing and persist one
schema-valid ``cell_*.yaml``. ``MockTaskRunner`` records that dispatch and
writes deterministic YAML payloads for the real pipeline to consume.
"""
from __future__ import annotations

import json
import sys
from copy import deepcopy
from pathlib import Path
from typing import Any

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = ROOT / "skills" / "generate-ad"
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.atomic import atomic_write_text  # noqa: E402


DEFAULT_COLOR_LOCK: dict[str, str] = {
    "fundo": "#FFFFFF",
    "texto_principal": "#000000",
    "cta_bg": "#000000",
    "cta_text": "#FFFFFF",
}

INVERTED_COLOR_LOCK: dict[str, str] = {
    "fundo": "#000000",
    "texto_principal": "#FFFFFF",
    "cta_bg": "#FFFFFF",
    "cta_text": "#000000",
}

SPLIT_COLOR_LOCK: dict[str, str] = {
    "fundo": "#FFFFFF",
    "texto_principal": "#000000",
    "cta_bg": "#FFFFFF",
    "cta_text": "#000000",
}

DEFAULT_TYPOGRAPHY: dict[str, dict[str, object]] = {
    "headline": {
        "role": "primaria",
        "weight": "black",
        "case": "uppercase",
        "size_relative": 0.18,
    },
    "cta_button": {
        "role": "primaria",
        "weight": "bold",
        "case": "uppercase",
        "size_relative": 0.05,
    },
}


def _cell_id(cell: dict[str, Any]) -> str:
    return f"{cell['formato']}_{cell['hook']}_{cell['copy_id']}"


def _deep_merge(base: dict[str, Any], patch: dict[str, Any]) -> dict[str, Any]:
    merged = deepcopy(base)
    for key, value in patch.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _deep_merge(merged[key], value)
        else:
            merged[key] = deepcopy(value)
    return merged


class MockTaskRunner:
    """Record design briefing dispatches and return stubbed cell YAML data."""

    def __init__(self) -> None:
        self.calls: list[Path] = []
        self.responses: dict[str, dict[str, Any]] = {}

    def __call__(self, briefing_path: Path) -> dict[str, Any]:
        self.calls.append(briefing_path)
        return deepcopy(self.responses.get(briefing_path.name, {}))

    def stub_response(self, briefing_filename: str, response: dict[str, Any]) -> None:
        self.responses[briefing_filename] = deepcopy(response)

    def dispatch_briefings(self, workspace: Path) -> list[Path]:
        """Read generated briefing files and persist matching cell responses."""
        written: list[Path] = []
        briefings_dir = (
            workspace / "design_bank" / ".partial" / "cell_briefings"
        )
        for briefing_path in sorted(briefings_dir.glob("cell_*.md")):
            payload = self(briefing_path)
            if not payload:
                continue
            written.append(_write_cell_payload(workspace, payload))
        return written

    def write_responses_to_workspace(self, workspace: Path) -> list[Path]:
        """Persist every stubbed response as ``cell_*.yaml``."""
        return [
            _write_cell_payload(workspace, payload)
            for payload in self.responses.values()
            if payload
        ]


def _write_cell_payload(workspace: Path, payload: dict[str, Any]) -> Path:
    cell = payload["cell_processada"]
    path = workspace / "design_bank" / f"cell_{_cell_id(cell)}.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(
        path,
        yaml.safe_dump(payload, allow_unicode=True, sort_keys=False),
    )
    return path


def design_cells_matrix() -> list[dict[str, Any]]:
    """Three cells, five consolidated entries, including a carousel format."""
    return [
        {
            "formato": "F121",
            "hook": "curiosity-gap",
            "copy_id": "COPY_001",
            "funnel_stage": "tofu",
            "placements_alvo": ["ig_feed", "fb_marketplace"],
        },
        {
            "formato": "F127",
            "hook": "social-proof",
            "copy_id": "COPY_002",
            "funnel_stage": "mofu",
            "placements_alvo": ["ig_stories"],
        },
        {
            "formato": "C51",
            "hook": "how-to",
            "copy_id": "COPY_003",
            "funnel_stage": "bofu",
            "placements_alvo": ["ig_feed", "ig_square"],
        },
    ]


def mock_design_yaml(
    cell: dict[str, Any],
    color_lock: dict[str, str] | None = None,
    typography: dict[str, Any] | None = None,
    **overrides: Any,
) -> dict[str, Any]:
    """Return a schema-valid synthetic design_candidate payload."""
    cl = dict(DEFAULT_COLOR_LOCK)
    if color_lock:
        cl.update(color_lock)

    typo = deepcopy(DEFAULT_TYPOGRAPHY)
    if typography:
        typo = _deep_merge(typo, typography)

    payload: dict[str, Any] = {
        "cell_processada": {
            "formato": cell["formato"],
            "hook": cell["hook"],
            "copy_id": cell["copy_id"],
            "funnel_stage": cell.get("funnel_stage", "bofu"),
            "placements_alvo": list(cell.get("placements_alvo", [])),
        },
        "design": {
            "color_lock": cl,
            "typography": typo,
            "visual_anchors": ["halo de contraste atras do produto"],
            "contrast_check": {
                "headline_vs_fundo": 21.0,
                "cta_text_vs_cta_bg": 21.0,
                "todos_passam": True,
                "nivel": "AAA",
            },
            "rastreabilidade": {
                "paleta_origem": "produto.paleta.primaria + secundaria",
                "tom_aplicado": "premium-direto",
                "hook_origem": cell["hook"],
                "racional": (
                    "A combinacao de preto e branco maximiza contraste, "
                    "mantem a promessa legivel e preserva a hierarquia do "
                    "CTA em todas as proporcoes do formato."
                ),
            },
            "self_validation": {
                "paleta_dentro_do_permitido": True,
                "paleta_evita_proibidas": True,
                "contraste_minimo_AA": True,
                "schema_formato_respeitado": True,
                "safe_zones_aplicadas": True,
                "composition_AR_correto": True,
                "anti_redundancia_intra_campanha": True,
            },
            "flags": {
                "requires_anvisa_seal": False,
                "requires_disclaimer": False,
            },
            "confianca": "high",
            "visual_concept": {
                "hero_id": "default-hero",
                "scene_description": (
                    "Premium Douravita centro do frame com soft editorial light, "
                    "drop shadow sutil 45 graus, fundo off-white limpo."
                ),
                "supporting_elements_used": [],
                "avoided": [],
            },
        },
        "diagnostico": {
            "paleta_consumida": list(cl.values()),
            "tempo_gerar_segundos": 12,
            "tentativas_internas": 1,
            "contraste_minimo": "AAA",
        },
    }
    if overrides:
        payload = _deep_merge(payload, overrides)
    return payload


@pytest.fixture
def design_cells() -> list[dict[str, Any]]:
    return deepcopy(design_cells_matrix())


@pytest.fixture
def mock_task_runner() -> MockTaskRunner:
    return MockTaskRunner()


@pytest.fixture
def design_workspace(tmp_path: Path, design_cells: list[dict[str, Any]]) -> Path:
    """Bootstrap a campaign workspace with design E2E prerequisites."""
    from lib.workspace import bootstrap

    ws = bootstrap(tmp_path, "test-design-e2e", day="2026-04-30")

    copy_bank = {
        "entries": [
            {
                "id": "COPY_001",
                "text_lock": {
                    "headline": "A queda de preco que muda sua rotina",
                    "sub_headline": "Oferta por tempo limitado",
                    "cta": "Ver oferta",
                },
            },
            {
                "id": "COPY_002",
                "text_lock": {
                    "headline": "Mais prova, menos promessa vazia",
                    "sub_headline": "Compare antes de escolher",
                    "cta": "Comparar agora",
                },
            },
            {
                "id": "COPY_003",
                "text_lock": {
                    "headline": "Como usar em tres passos",
                    "sub_headline": "Tutorial rapido para decidir",
                    "cta": "Aprender agora",
                },
            },
        ],
    }
    atomic_write_text(
        ws / "copy_bank.yaml",
        yaml.safe_dump(copy_bank, allow_unicode=True, sort_keys=False),
    )

    context = (
        "# Context\n\n"
        "produto.paleta.primaria: #FFFFFF\n"
        "produto.paleta.secundaria: #000000\n"
        "tom: premium-direto\n"
        "mecanismo_unico: comparacao visual simples com alto contraste.\n"
    )
    atomic_write_text(ws / "context.md", context)

    produto = {
        "nome": "DouraVita Test",
        "categoria": "cosmetico",
        "paleta": {
            "primaria": "#FFFFFF",
            "secundaria": "#000000",
            "proibidas": [],
        },
    }
    research_dir = ws / "research"
    research_dir.mkdir(parents=True, exist_ok=True)
    atomic_write_text(
        research_dir / "briefing.json",
        json.dumps({"produto": produto}, ensure_ascii=False),
    )

    design_bank_dir = ws / "design_bank"
    design_bank_dir.mkdir(parents=True, exist_ok=True)
    atomic_write_text(
        design_bank_dir / "design_briefing.yaml",
        yaml.safe_dump({"cells": design_cells}, allow_unicode=True, sort_keys=False),
    )
    atomic_write_text(
        ws / "design_bank_global.yaml",
        yaml.safe_dump(
            {
                "entries": [
                    {
                        "cell_id": "HIST_F000_reference_COPY_000",
                        "color_lock": DEFAULT_COLOR_LOCK,
                    }
                ]
            },
            allow_unicode=True,
            sort_keys=False,
        ),
    )
    return ws


@pytest.fixture
def format_schemas_dir(tmp_path: Path) -> Path:
    """Copy the three formats used by E2E into a temp schemas directory."""
    out = tmp_path / "format_schemas"
    out.mkdir(parents=True, exist_ok=True)
    for code in ("F121", "F127", "C51"):
        src = SKILL_DIR / "references" / "formats" / f"{code}.schema.json"
        if src.exists():
            atomic_write_text(out / src.name, src.read_text(encoding="utf-8"))
    return out
