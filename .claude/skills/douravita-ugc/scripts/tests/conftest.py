"""Pytest fixtures compartilhadas para a suite UGC."""
from __future__ import annotations

import os
from pathlib import Path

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
            "outfit": "cream crewneck blouse",
        },
        "local": {
            "tipo": "modern São Paulo apartment kitchen",
            "paleta": "warm neutrals",
            "ancoras_visuais": ["window left", "marble countertop"],
            "hora_do_dia": "late morning",
        },
        "produto": {
            "nome": "Creatina Douravita",
            "formato": "pote branco 200g",
            "imagem": "./assets/test.jpg",
        },
        "video": {
            "duration_s": 30,
            "brief": "Teste curto.",
            "language": "pt-BR",
        },
        "camera_strategy": {
            "clip_mode": "continuous",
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
            "ethnicity": "Brazilian, fair skin",
            "hair": "short salt-and-pepper crew cut",
            "outfit": "navy polo shirt, jeans",
        },
        "local": {
            "tipo": "small São Paulo apartment living room",
            "paleta": "neutral beige",
            "ancoras_visuais": ["wooden bookshelf", "leather armchair"],
            "hora_do_dia": "early evening",
        },
        "produto": {
            "nome": "Creatina Douravita",
            "formato": "pote branco 200g",
            "imagem": "./assets/test.jpg",
            "diferenciais": ["200g 40 doses", "monohidratada micronizada"],
        },
        "video": {
            "duration_s": 30,
            "brief": "José volta a jogar bola com netos sem cansar.",
            "language": "pt-BR",
        },
        "camera_strategy": {
            "clip_mode": "continuous",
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
