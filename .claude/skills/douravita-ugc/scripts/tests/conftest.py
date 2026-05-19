"""Pytest fixtures compartilhadas para a suite UGC."""
from __future__ import annotations

import pytest


@pytest.fixture
def briefing_v1_minimal() -> dict:
    """Briefing v1 minimo válido — só campos legados obrigatórios."""
    return {
        "briefing_version": 1,
        "slug": "test-v1",
        "personagem": {
            "age": 62,
            "ethnicity": "Brazilian, light brown skin",
            "hair": "shoulder-length chestnut",
            "outfit": "cream crewneck blouse, three-quarter sleeves",
            "distinctive_features": "small mole on left cheekbone",
            "vibe": "vibrant, well-groomed classe A-B SP",
        },
        "local": {
            "tipo": "modern São Paulo apartment kitchen",
            "paleta": "warm neutrals cream and wood",
            "ancoras_visuais": ["window on the left", "marble countertop", "pendant lamp"],
            "hora_do_dia": "late morning diffused daylight",
        },
        "produto": {
            "nome": "Creatina Douravita",
            "formato": "pote branco 200g com label dourado",
            "imagem": "./assets/test.jpg",
        },
        "video": {
            "duration_s": 30,
            "brief": "Cristina fala sobre como a creatina mudou sua disposição na rotina diária.",
            "language": "pt-BR",
        },
        "camera_strategy": {
            "clip_mode": "cadenced",
            "band_coverage": "enforce",
            "prev_board_ref": "off",
        },
    }


@pytest.fixture
def briefing_v2_jose() -> dict:
    """Briefing v2 com persona masculina + campos narrativos novos."""
    return {
        "briefing_version": 2,
        "slug": "test-jose",
        "persona_descricao": (
            "Homem 59 anos, técnico aposentado, SP zona leste. "
            "Usa 'olha', 'rapaz'."
        ),
        "personagem": {
            "age": 59,
            "ethnicity": "Brazilian, fair skin, light tan",
            "hair": "short salt-and-pepper crew cut, close-cropped",
            "outfit": "navy polo shirt, long sleeves, relaxed fit",
            "distinctive_features": "strong jaw, reading glasses on forehead",
            "vibe": "hands-on retired professional, active and sharp",
        },
        "local": {
            "tipo": "small São Paulo apartment living room corner",
            "paleta": "neutral beige and warm wood tones",
            "ancoras_visuais": ["wooden bookshelf left", "leather armchair", "floor lamp right"],
            "hora_do_dia": "early evening warm indoor light",
        },
        "produto": {
            "nome": "Creatina Douravita",
            "formato": "pote branco 200g com label dourado",
            "imagem": "./assets/test.jpg",
            "diferenciais": ["200g 40 doses", "monohidratada micronizada"],
        },
        "video": {
            "duration_s": 30,
            "brief": "José volta a jogar bola com netos sem cansar depois de usar creatina.",
            "language": "pt-BR",
        },
        "camera_strategy": {
            "clip_mode": "cadenced",
            "band_coverage": "enforce",
            "prev_board_ref": "off",
            "seedance_model": "standard",
        },
        "angulo_emocional": (
            "Achou que cansar era ficar velho. Vergonha de admitir."
        ),
        "objecoes": ["Já tentei suplemento, é tudo igual", "É caro"],
        "voz_notes": ["Usa 'olha' como abertura", "Diz 'rapaz'"],
    }
