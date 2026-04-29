"""Tests for the 3 research JSON schemas (Draft 2020-12, additionalProperties:false).

Schemas under test (all in plugins/nanobanana/skills/generate-ad/references/schemas/):
  - voz_cliente.schema.json         — output of voice-researcher (spec §5.1)
  - briefing_suggestions.schema.json — sugestões para Fase 1 (spec §5.3)
  - research_global.schema.json     — cache file in references/research_global/<slug>.yaml

Strictness rules (D-043 round 2):
  • $schema = https://json-schema.org/draft/2020-12/schema
  • additionalProperties: false at every object level
  • voz_cliente.quotes_brutas: minItems 100 (CON-quote-volume-balance hard floor)
  • research_global.cache_safe: const true (D5-13: cache global must always be safe)
"""

from __future__ import annotations

import json
from pathlib import Path

import jsonschema
import pytest


SCHEMA_DIR = (
    Path(__file__).resolve().parent.parent.parent
    / "skills"
    / "generate-ad"
    / "references"
    / "schemas"
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _load(name: str) -> dict:
    path = SCHEMA_DIR / f"{name}.schema.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _validator(schema: dict) -> jsonschema.protocols.Validator:
    """Return a Draft 2020-12 validator with format-checker enabled."""
    Draft202012 = jsonschema.Draft202012Validator
    Draft202012.check_schema(schema)
    return Draft202012(schema, format_checker=Draft202012.FORMAT_CHECKER)


def _walk_objects(schema: dict):
    """Yield every object-typed sub-schema for additionalProperties auditing."""
    stack = [schema]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            if node.get("type") == "object" or "properties" in node:
                yield node
            for v in node.values():
                if isinstance(v, (dict, list)):
                    stack.append(v)  # type: ignore[arg-type]
        elif isinstance(node, list):
            stack.extend(node)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def voz_cliente_minimal() -> dict:
    """Minimal valid voz_cliente fixture — exactly 100 quotes, 5 buckets × 20 each."""
    sentiments = ["dor", "desejo", "objecao", "prova-social", "mito"]
    quotes = []
    for bucket_idx, sent in enumerate(sentiments):
        for j in range(20):
            qid = f"Q{bucket_idx * 20 + j + 1:03d}"
            quotes.append({
                "id": qid,
                "texto": (
                    "Acordo cansado mesmo dormindo 8 horas e o corpo "
                    f"nao recupera direito ({sent} {j})"
                ),
                "autor_origem": "reddit/hashed_a3f2",
                "contexto": "thread r/suplementos sobre fadiga",
                "sentimento": sent,
                "tags": ["cansaco", "sono"],
                "uso_permitido": "verbatim",
                "verificavel": False,
                "engagement": 47,
                "score_qualidade": 0.82,
                "url_original": "https://reddit.com/r/.../comment/x",
            })
    return {
        "research_run_id": "VR-2026-04-25-creatina-douravita",
        "research_data": "2026-04-25",
        "pipeline_version": "1.0",
        "cache_safe": True,
        "fontes_pesquisadas": [
            {
                "canal": "reddit",
                "apify_actor": "trudax/reddit-scraper",
                "run_id": "abc123",
                "n_brutos": 1247,
                "n_aceitos": 312,
                "data": "2026-04-25T14:32:00Z",
                "cost_usd": 0.62,
                "cache_origem": None,
                "n_quotes_removidas_lgpd": 3,
            }
        ],
        "quotes_brutas": quotes,
        "vocabulario": {
            "in": [f"palavra-{i}" for i in range(10)],
            "out": ["hipertrofia", "performance"],
        },
        "metaforas_recorrentes": ["ficar pra trás dos amigos na trilha"],
        "objecoes_mapeadas": [
            {
                "id": "O01",
                "objecao": "Dá pedra no rim",
                "frequencia": 47,
                "fontes": ["reclame_aqui", "reddit"],
                "quotes_relacionadas": ["Q001", "Q002", "Q003"],
                "dificuldade_vencer": 3,
            }
        ],
        "competidores_atacaveis": [
            {
                "nome": "Growth Supplements",
                "rating_externo": 7.2,
                "pontos_fracos": [{"tema": "Atraso de entrega", "frequencia": 147}],
                "angulo_atacavel": "entrega rápida",
            }
        ],
    }


@pytest.fixture
def briefing_minimal() -> dict:
    """Minimal valid briefing-suggestions fixture (spec §5.3)."""
    return {
        "funil_sugerido": "bofu",
        "estagio_consciencia": "product-aware",
        "tom_sugerido": {
            "primario": "storytelling-pessoal",
            "racional": "Vocabulário coletado é altamente emocional",
        },
        "publico_sugerido": {
            "perfil": "homens 50+, ativos",
            "dores_top": ["Cansaço crônico (47)"],
            "desejos_top": ["Voltar a sentir progresso (32)"],
            "objecoes_top": ["Dá pedra no rim (47, MITO)"],
        },
        "personas_sugeridas": [
            {
                "id": "P1",
                "nome": "Carlos, ex-atleta 60",
                "arquetipo": "heroi-resgate",
                "pct_audiencia": 35,
                "quotes_relacionadas": ["Q01", "Q02", "Q03", "Q04", "Q05"],
            }
        ],
        "sofisticacao_sugerida": {
            "nivel": 4,
            "racional": "público já viu prova social ampla",
        },
        "alertas": [
            "Persona 'cuidador-familia' tem só 8 quotes — investigar mais",
        ],
    }


@pytest.fixture
def research_global_minimal(voz_cliente_minimal) -> dict:
    """Minimal valid research_global fixture (extends voz_cliente)."""
    base = dict(voz_cliente_minimal)
    base["cache_validade"] = "2026-07-25"
    base["campanhas_anteriores"] = []
    return base


# ---------------------------------------------------------------------------
# Schema integrity (Draft 2020-12 + additionalProperties:false everywhere)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "name", ["voz_cliente", "briefing_suggestions", "research_global"]
)
def test_schema_loads_and_is_valid(name):
    schema = _load(name)
    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    jsonschema.Draft202012Validator.check_schema(schema)


@pytest.mark.parametrize(
    "name", ["voz_cliente", "briefing_suggestions", "research_global"]
)
def test_additional_properties_false_everywhere(name):
    """D-043 round 2: every object-typed node must set additionalProperties:false."""
    schema = _load(name)
    bad: list[str] = []
    for idx, node in enumerate(_walk_objects(schema)):
        if "properties" not in node:
            continue
        if node.get("additionalProperties") is not False:
            bad.append(f"#{idx} keys={list(node.get('properties', {}))[:4]}")
    assert not bad, f"{name}: nodes missing additionalProperties:false: {bad}"


# ---------------------------------------------------------------------------
# voz_cliente — fixture validation + reject paths
# ---------------------------------------------------------------------------


def test_voz_cliente_minimal_validates(voz_cliente_minimal):
    schema = _load("voz_cliente")
    _validator(schema).validate(voz_cliente_minimal)


def test_voz_cliente_rejects_99_quotes(voz_cliente_minimal):
    schema = _load("voz_cliente")
    bad = dict(voz_cliente_minimal)
    bad["quotes_brutas"] = bad["quotes_brutas"][:99]
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


def test_voz_cliente_rejects_quote_missing_sentimento(voz_cliente_minimal):
    schema = _load("voz_cliente")
    bad = dict(voz_cliente_minimal)
    quotes = [dict(q) for q in bad["quotes_brutas"]]
    quotes[0].pop("sentimento")
    bad["quotes_brutas"] = quotes
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


def test_voz_cliente_rejects_extra_root_field(voz_cliente_minimal):
    schema = _load("voz_cliente")
    bad = dict(voz_cliente_minimal)
    bad["random_field"] = "x"
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


def test_voz_cliente_cache_safe_required(voz_cliente_minimal):
    schema = _load("voz_cliente")
    bad = dict(voz_cliente_minimal)
    bad.pop("cache_safe")
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


def test_voz_cliente_research_run_id_pattern(voz_cliente_minimal):
    schema = _load("voz_cliente")
    bad = dict(voz_cliente_minimal)
    bad["research_run_id"] = "not-a-research-id"
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


def test_voz_cliente_vocab_in_min_10(voz_cliente_minimal):
    schema = _load("voz_cliente")
    bad = dict(voz_cliente_minimal)
    bad["vocabulario"] = {"in": ["um", "dois", "tres"], "out": []}
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


def test_voz_cliente_quote_id_pattern(voz_cliente_minimal):
    schema = _load("voz_cliente")
    bad = dict(voz_cliente_minimal)
    quotes = [dict(q) for q in bad["quotes_brutas"]]
    quotes[0]["id"] = "BAD_ID"
    bad["quotes_brutas"] = quotes
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


# ---------------------------------------------------------------------------
# briefing_suggestions — fixture validation + reject paths
# ---------------------------------------------------------------------------


def test_briefing_minimal_validates(briefing_minimal):
    schema = _load("briefing_suggestions")
    _validator(schema).validate(briefing_minimal)


def test_briefing_rejects_4_quotes_relacionadas(briefing_minimal):
    schema = _load("briefing_suggestions")
    bad = dict(briefing_minimal)
    personas = [dict(p) for p in bad["personas_sugeridas"]]
    personas[0]["quotes_relacionadas"] = ["Q01", "Q02", "Q03", "Q04"]
    bad["personas_sugeridas"] = personas
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


def test_briefing_rejects_zero_personas(briefing_minimal):
    schema = _load("briefing_suggestions")
    bad = dict(briefing_minimal)
    bad["personas_sugeridas"] = []
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


def test_briefing_quote_pattern_enforced(briefing_minimal):
    schema = _load("briefing_suggestions")
    bad = dict(briefing_minimal)
    personas = [dict(p) for p in bad["personas_sugeridas"]]
    personas[0]["quotes_relacionadas"] = ["BAD", "Q02", "Q03", "Q04", "Q05"]
    bad["personas_sugeridas"] = personas
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


# ---------------------------------------------------------------------------
# research_global — fixture validation + cache_safe const-locked + extras
# ---------------------------------------------------------------------------


def test_research_global_minimal_validates(research_global_minimal):
    schema = _load("research_global")
    _validator(schema).validate(research_global_minimal)


def test_research_global_rejects_cache_safe_false(research_global_minimal):
    """D5-13: research_global cache MUST always be safe (cache_safe const true)."""
    schema = _load("research_global")
    bad = dict(research_global_minimal)
    bad["cache_safe"] = False
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


def test_research_global_requires_cache_validade(research_global_minimal):
    schema = _load("research_global")
    bad = dict(research_global_minimal)
    bad.pop("cache_validade")
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


def test_research_global_cache_validade_format(research_global_minimal):
    schema = _load("research_global")
    bad = dict(research_global_minimal)
    bad["cache_validade"] = "not-a-date"
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)


def test_research_global_campanhas_anteriores_array(research_global_minimal):
    schema = _load("research_global")
    bad = dict(research_global_minimal)
    bad["campanhas_anteriores"] = "not-an-array"
    with pytest.raises(jsonschema.ValidationError):
        _validator(schema).validate(bad)
