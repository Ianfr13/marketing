"""Generator for the 3 voz_cliente.yaml fixtures used by Plan 05-07 tests.

Run once and commit the YAML output. NOT auto-run by pytest — kept for
reproducibility so a human can regenerate the fixtures cleanly.

Usage:
    cd plugins/nanobanana
    /root/projects/marketing/.venv-nanobanana/bin/python \
        tests/research/fixtures/_gen_voz_cliente.py

Produces:
    voz_cliente_valid.yaml         — passes all 10 §6 checks
    voz_cliente_pii_leak.yaml      — 1 quote leaks CPF (drives [6] lgpd fail)
    voz_cliente_thin_bucket.yaml   — desejo bucket only 5 (drives [3] fail)

Fixture content satisfies voz_cliente.schema.json (Plan 02):
    - quote.id matches ^Q\\d+$
    - quote.texto length 40..2000
    - quote.uso_permitido in {verbatim, parafraseado}
    - quote.score_qualidade in [0,1]
    - quotes_brutas minItems 100 (schema floor)
    - vocabulario.in minItems 10
"""
from __future__ import annotations

from pathlib import Path

import yaml

OUT_DIR = Path(__file__).parent

# Pool of PT-BR realistic phrases (>=40 chars each), distributed across the 5
# sentiment buckets. Each bucket has 12 unique phrases — we round-robin to
# build the required totals while keeping content varied enough that schema
# minLength validates and PII never sneaks in.

POOL: dict[str, list[str]] = {
    "dor": [
        "depois dos 50 fica difícil voltar a sentir energia mesmo treinando duro como antes",
        "minha forca caiu muito e ate carregar sacola do mercado virou um sufoco diario para mim",
        "acordo cansado todo dia mesmo dormindo oito horas e ja nao reconheco mais meu corpo",
        "nao consigo subir escada sem sentir falta de ar e isso me deixa muito frustrado agora",
        "sinto dor nas articulacoes que nao some com nada que eu ja tentei nesses ultimos anos",
        "perdi massa muscular e nao sei mais como recuperar isso na minha idade atual de hoje",
        "sinto que envelheci dez anos de uma hora pra outra sem nenhum motivo aparente real",
        "ja nao tenho disposicao para brincar com meus netos como gostaria de poder fazer",
        "minha memoria anda falhando e isso me preocupa muito quando esqueco coisas simples",
        "perdi o tesao pela vida e nao sei mais o que fazer pra voltar a me sentir vivo de novo",
        "sinto fraqueza nas pernas e parece que cada ano fica pior do que era no anterior",
        "estou desanimado e cansado com facilidade mesmo nao fazendo grandes esforcos diarios",
    ],
    "desejo": [
        "queria voltar a ter aquela energia que eu tinha quando jovem para curtir minha familia",
        "sonho em poder caminhar todo dia sem sentir cansaco extremo logo nos primeiros minutos",
        "quero viver bem ate os noventa anos e ainda jogar bola com os netos no quintal",
        "gostaria de me sentir forte de novo para fazer trilhas como eu fazia faz uns anos",
        "queria voltar a dormir bem e acordar com disposicao real para enfrentar o dia inteiro",
        "sonho com um corpo definido como tinha aos trinta e cinco anos antes de tudo mudar",
        "quero ter saude para envelhecer com qualidade e sem depender de remedios pesados",
        "gostaria de poder viajar sem preocupacao com cansaco nas longas caminhadas turisticas",
        "quero me sentir bem na pele de novo e ter confianca para encarar qualquer desafio",
        "sonho em recuperar a libido que tinha antes e voltar a ter uma vida amorosa ativa",
        "queria recuperar a forca pra carregar meu neto sem medo de deixar ele cair no chao",
        "quero envelhecer com vigor como vejo certas pessoas que parecem ter dez anos a menos",
    ],
    "objecao": [
        "ja tentei mil suplementos e nenhum deu resultado real entao por que esse seria diferente",
        "tenho medo de tomar coisa nova e ter efeito colateral no figado ou nos rins agora",
        "esses produtos sao muito caros pra quem vive de aposentadoria como eu vivo hoje",
        "nao confio em propaganda da internet promete muito e na pratica raramente funciona",
        "meu medico nao recomendou nenhum suplemento entao prefiro nao arriscar por conta",
        "fiquei com vergonha de comprar algo que parece coisa de academia para jovem garoto",
        "ja gastei muito dinheiro com chas e tudo mais e nada nunca trouxe resultado real",
        "tenho receio de criar dependencia desse tipo de produto sem saber o que acontece",
        "nao sei se posso tomar junto com meus remedios da pressao alta sem causar problema",
        "duvido muito que algo natural possa resolver o que so o tempo poderia talvez resolver",
        "ja li sobre creatina e dizem que faz mal pro rim entao prefiro ficar bem longe disso",
        "esse produto nao tem registro na anvisa entao nao tem como confiar mesmo nele agora",
    ],
    "prova-social": [
        "tomo ha tres meses e ja sinto diferenca real na disposicao do dia a dia inteiro",
        "minha esposa que tem sessenta anos comecou a tomar e voltou a fazer caminhada diaria",
        "recomendei pra dois amigos meus e os dois tambem voltaram a treinar com gosto agora",
        "vi um video de uma senhora de setenta anos que voltou a malhar depois de anos parada",
        "meu pai de oitenta e cinco toma e ate o medico dele aprovou no ultimo exame de rotina",
        "uma vizinha minha disse que voltou a dormir bem depois de comecar com esse suplemento",
        "ja perdi cinco quilos e ganhei massa magra desde que comecei a tomar regularmente",
        "tem um cara la na academia que tem setenta e treina pesado todo dia sem dor nenhuma",
        "minha mae diz que melhorou muito a memoria depois de comecar a tomar todo dia certinho",
        "ja vi resenhas de varios medicos brasileiros falando bem desse tipo de suplementacao",
        "voltei a ter ereccoes matinais como antes e isso nao acontecia havia muitos anos atras",
        "meu colega de trabalho indicou e ja completei o segundo mes sentindo muita diferenca",
    ],
    "mito": [
        "acho que so academia adianta nessa idade nada de poder resolver com pozinho magico",
        "se fosse bom mesmo todo medico ja estaria receitando isso pra todo paciente seu velho",
        "essas coisas so funcionam pros mais novos com meus sessenta anos ja era tarde demais",
        "creatina engorda e retem muito liquido e fica todo inchado por tempo que ninguem quer",
        "nao adianta tomar suplemento se nao faz exercicio entao prefiro continuar parado mesmo",
        "essas vitaminas modernas todas dao cancer no longo prazo segundo um amigo me disse",
        "homem de minha idade nao precisa cuidar do corpo igual mulher mais nova faz hoje",
        "se eu cuidar demais da saude vou virar maniaco e parar de aproveitar a vida real",
        "qualquer suplemento natural ou nao acaba sobrecarregando o figado mais cedo ou tarde",
        "isso e coisa de marketing pra tirar dinheiro de aposentado igual eu nao caio nessa",
        "comer arroz com feijao todo dia ja basta meus avos viveram noventa anos so com isso",
        "no meu tempo nao tinha nada disso e a gente vivia bem entao nao preciso disso agora",
    ],
}


def make_quote(qid: int, sentimento: str, idx: int) -> dict:
    text = POOL[sentimento][idx % len(POOL[sentimento])]
    return {
        "id": f"Q{qid:03d}",
        "texto": text,
        "autor_origem": f"user_hash_{(qid * 7) % 9999:04d}",
        "contexto": "reddit_thread_50plus_creatine_2026",
        "sentimento": sentimento,
        "tags": ["energia", "50plus", "creatina"],
        "uso_permitido": "parafraseado",
        "verificavel": True,
        "engagement": 10 + (qid % 30),
        "score_qualidade": round(0.5 + ((qid % 50) / 100), 2),
        "url_original": "https://example.com/thread",
    }


def build_quotes(distribution: dict[str, int]) -> list[dict]:
    """distribution: {bucket: count}; returns flat list with sequential IDs."""
    out: list[dict] = []
    qid = 1
    for bucket, count in distribution.items():
        for i in range(count):
            out.append(make_quote(qid, bucket, i))
            qid += 1
    return out


def base_doc(quotes: list[dict], cache_safe: bool = True) -> dict:
    """Common scaffold satisfying voz_cliente.schema.json."""
    return {
        "research_run_id": "VR-2026-04-29-creatina-50plus",
        "research_data": "2026-04-29",
        "pipeline_version": "1.0",
        "cache_safe": cache_safe,
        "fontes_pesquisadas": [
            {
                "canal": "reddit",
                "apify_actor": "trudax/reddit-scraper",
                "run_id": "act_run_001",
                "n_brutos": 200,
                "n_aceitos": len(quotes),
                "data": "2026-04-29T10:00:00Z",
                "cost_usd": 0.30,
                "n_quotes_removidas_lgpd": 0,
            },
            {
                "canal": "reclame_aqui",
                "apify_actor": "viralanalyzer/reclameaqui-scraper",
                "run_id": "act_run_002",
                "n_brutos": 100,
                "n_aceitos": 0,
                "data": "2026-04-29T10:30:00Z",
                "cost_usd": 2.50,
                "n_quotes_removidas_lgpd": 3,
            },
        ],
        "quotes_brutas": quotes,
        "vocabulario": {
            "in": [
                "energia",
                "vigor",
                "disposicao",
                "forca",
                "massa magra",
                "envelhecer bem",
                "longevidade",
                "ativo",
                "movimento",
                "saude",
                "qualidade de vida",
            ],
            "out": ["anabolizante", "bombado", "marombeiro"],
        },
        "metaforas_recorrentes": [
            "voltar a ter vinte anos",
            "carro velho que volta a ligar",
            "bateria que recarregou",
        ],
        "objecoes_mapeadas": [
            {
                "id": "O01",
                "objecao": "tenho medo de efeito colateral no rim",
                "frequencia": 12,
                "fontes": ["reclame_aqui", "reddit"],
                "refutacao_publica": "Estudos longitudinais mostram seguranca em adultos saudaveis.",
                "quotes_relacionadas": ["Q001", "Q002"],
                "dificuldade_vencer": 3,
            }
        ],
        "competidores_atacaveis": [
            {
                "nome": "Marca X Power",
                "rating_externo": 3.2,
                "pontos_fracos": [
                    {"tema": "sabor ruim", "frequencia": 14},
                    {"tema": "demora pra entregar", "frequencia": 11},
                ],
                "angulo_atacavel": "atacar sabor agradavel + entrega rapida",
                "fonte_url": "https://example.com/competitor",
            }
        ],
    }


def briefing_doc(persona_quotes_count: int = 12) -> dict:
    """Companion briefing-suggestions.yaml; references real quote IDs."""
    return {
        "funil_sugerido": "mofu",
        "estagio_consciencia": "problem-aware",
        "tom_sugerido": {
            "primario": "honesto-direto",
            "racional": "publico 50+ rejeita marketing exagerado",
        },
        "publico_sugerido": {
            "perfil": "homens 55-70 que queriam recuperar disposicao",
            "dores_top": ["fadiga", "perda de massa"],
            "desejos_top": ["energia", "longevidade"],
            "objecoes_top": ["medo de efeito colateral"],
        },
        "personas_sugeridas": [
            {
                "id": "P01",
                "nome": "Joao 62",
                "arquetipo": "aposentado-ativo",
                "pct_audiencia": 60,
                "quotes_relacionadas": [f"Q{i:03d}" for i in range(1, persona_quotes_count + 1)],
            }
        ],
        "sofisticacao_sugerida": {
            "nivel": 3,
            "racional": "categoria conhecida mas com claims novos",
        },
        "alertas": ["evitar termos academia-jovem"],
    }


def write_yaml(path: Path, data: dict) -> None:
    path.write_text(
        yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=200),
        encoding="utf-8",
    )


def main() -> None:
    # 1) VALID — meets every check.
    valid_dist = {
        "dor": 35,        # target 50, floor 30
        "desejo": 22,     # target 30, floor 18
        "objecao": 22,    # target 30, floor 18
        "prova-social": 14,  # target 20, floor 12
        "mito": 12,       # target 15, floor 9
    }  # total 105 (>=100 schema floor)
    assert sum(valid_dist.values()) >= 100
    valid_quotes = build_quotes(valid_dist)
    write_yaml(OUT_DIR / "voz_cliente_valid.yaml", base_doc(valid_quotes))
    write_yaml(OUT_DIR / "briefing_suggestions_valid.yaml", briefing_doc(12))

    # 2) PII LEAK — same totals but quote Q001 has CPF inline.
    pii_quotes = build_quotes(valid_dist)
    pii_quotes[0]["texto"] = (
        "meu CPF e 123.456.789-00 e quero saber se a creatina afeta meu exame"
    )
    write_yaml(OUT_DIR / "voz_cliente_pii_leak.yaml", base_doc(pii_quotes))

    # 3) THIN BUCKET — desejo only 5; pad other buckets so total >=100.
    thin_dist = {
        "dor": 50,
        "desejo": 5,
        "objecao": 24,
        "prova-social": 14,
        "mito": 12,
    }  # total 105
    assert sum(thin_dist.values()) >= 100
    thin_quotes = build_quotes(thin_dist)
    write_yaml(OUT_DIR / "voz_cliente_thin_bucket.yaml", base_doc(thin_quotes))

    print("wrote:", *(p.name for p in sorted(OUT_DIR.glob("voz_cliente_*.yaml"))))
    print("wrote:", "briefing_suggestions_valid.yaml")


if __name__ == "__main__":
    main()
