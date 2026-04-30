"""Tests for lib.copy_compliance — BR claim blacklist (D6-21..D6-23).

Per D6-21: HARDCODED_BLACKLIST_BR é tupla imutável de 12 termos canônicos
espelhando copy-agent.spec.md §3.1.

Per D6-22: claims_proibidos_efetivos(produto) une baseline com
produto.compliance.claims_proibidos (case-normalized).

Per D6-23: match é word-boundary case-insensitive — "curativo" NÃO casa
com "cura". Caveat #4 de 06-PATTERNS.md: "100% garantido" contém
caractere não-word ('%') e DEVE ser detectado por fixture explícita.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

SKILLS = Path(__file__).resolve().parent.parent.parent / "skills" / "generate-ad"
sys.path.insert(0, str(SKILLS))

from lib.copy_compliance import (  # noqa: E402
    HARDCODED_BLACKLIST_BR,
    claims_proibidos_efetivos,
    contains_proibido,
)


# ---------------- HARDCODED_BLACKLIST_BR shape (D6-21) ----------------


def test_blacklist_is_tuple():
    assert isinstance(HARDCODED_BLACKLIST_BR, tuple)
    assert len(HARDCODED_BLACKLIST_BR) == 12


def test_blacklist_contents():
    """Espelho literal de copy-agent.spec.md §3.1."""
    expected = {
        "cura",
        "previne",
        "trata",
        "100% garantido",
        "sem efeito colateral",
        "milagre",
        "milagroso",
        "mágico",
        "infalível",
        "comprovadamente cura",
        "elimina permanentemente",
        "para sempre",
    }
    assert set(HARDCODED_BLACKLIST_BR) == expected


def test_blacklist_immutable():
    """Tuple must reject mutation. AttributeError on .append()."""
    with pytest.raises(AttributeError):
        HARDCODED_BLACKLIST_BR.append("novo termo")  # type: ignore[attr-defined]


# ---------------- claims_proibidos_efetivos (D6-22) ----------------


def test_claims_proibidos_efetivos_baseline():
    """Empty produto returns lowercased baseline of 12 terms."""
    result = claims_proibidos_efetivos({})
    assert isinstance(result, frozenset)
    expected = frozenset(t.lower() for t in HARDCODED_BLACKLIST_BR)
    assert result == expected


def test_claims_proibidos_efetivos_union():
    """Union with produto.compliance.claims_proibidos, case-normalized."""
    produto = {
        "compliance": {
            "claims_proibidos": ["receita médica", "EFEITO COLATERAL ZERO"],
        }
    }
    result = claims_proibidos_efetivos(produto)
    # Baseline present
    for t in HARDCODED_BLACKLIST_BR:
        assert t.lower() in result
    # Extras present, lowercased
    assert "receita médica" in result
    assert "efeito colateral zero" in result
    # Original casing absent (only lowercase preserved)
    assert "EFEITO COLATERAL ZERO" not in result


def test_claims_proibidos_efetivos_missing_compliance():
    """produto sem compliance retorna apenas baseline."""
    result = claims_proibidos_efetivos({})
    assert result == frozenset(t.lower() for t in HARDCODED_BLACKLIST_BR)


def test_claims_proibidos_efetivos_none_extras():
    """produto.compliance.claims_proibidos == None retorna apenas baseline."""
    produto = {"compliance": {"claims_proibidos": None}}
    result = claims_proibidos_efetivos(produto)
    assert result == frozenset(t.lower() for t in HARDCODED_BLACKLIST_BR)


# ---------------- contains_proibido word-boundary (D6-23) ----------------


def test_contains_proibido_word_boundary_negative():
    """D6-23 anti-falso-positivo: 'curativo' NÃO dispara match para 'cura'."""
    matched, term = contains_proibido("Esse curativo é bom", frozenset({"cura"}))
    assert matched is False
    assert term is None


def test_contains_proibido_word_boundary_positive():
    """'cura' como palavra inteira casa."""
    matched, term = contains_proibido(
        "Suplemento que cura tudo", frozenset({"cura"})
    )
    assert matched is True
    assert term == "cura"


def test_contains_proibido_case_insensitive():
    """Match é case-insensitive (D6-23)."""
    matched, term = contains_proibido("MILAGROSO", frozenset({"milagroso"}))
    assert matched is True
    assert term == "milagroso"


def test_contains_proibido_multi_word():
    """Caveat #4: '100% garantido' contém '%' (non-word) — DEVE casar."""
    blacklist = claims_proibidos_efetivos({})
    matched, term = contains_proibido(
        "Oferta 100% garantido aqui", blacklist
    )
    assert matched is True
    assert term == "100% garantido"


def test_contains_proibido_type_error():
    """Não-string raises TypeError (defesa contra dados malformados)."""
    with pytest.raises(TypeError):
        contains_proibido(123, frozenset())  # type: ignore[arg-type]


def test_contains_proibido_no_match():
    """Texto limpo retorna (False, None)."""
    matched, term = contains_proibido("texto limpo", frozenset({"cura"}))
    assert matched is False
    assert term is None
