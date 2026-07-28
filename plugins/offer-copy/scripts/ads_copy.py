#!/usr/bin/env python3
"""Puxa a matéria-prima da copy dos documentos da oferta, separada por etapa.

Uso:
    python3 ads_copy.py .offer/<oferta>            # markdown pra colar no plano
    python3 ads_copy.py .offer/<oferta> --json     # mesma coisa, estruturado
    python3 ads_copy.py <dir> --persona "gelatina" # só o material dessa persona
    python3 ads_copy.py --selfcheck

Não inventa nada e não decide nada: lê os .md do briefing (brief da oferta,
personas × ângulos, VoC, objeções, checklist) e devolve dor, frase do avatar,
mecanismo, prova, oferta e trava — cada item COM a fonte, que é o que o brief
do anúncio pede em `Fonte da frase`. O que vira hook é escolha de quem escreve.

ponytail: heurística de heading + bullet, não parser de markdown. Documento fora
do formato do plugin devolve menos material, nunca material errado — item sem
fonte identificável sai marcado `[SEM FONTE]`.
"""

import json
import re
import sys
from pathlib import Path


def log(**campos):
    """Diagnóstico estruturado em stderr — stdout é o material da copy."""
    print(json.dumps({"svc": "offer-copy/ads_copy", **campos}, ensure_ascii=False),
          file=sys.stderr, flush=True)

# --- o que procurar em cada seção -------------------------------------------
# heading que abre a seção -> balde. Primeiro match ganha; heading que não casa
# com nada mantém o balde anterior (subseção herda o pai).
BALDES = [
    ("dor",       r"dor(?:es)?|estado atual|antes|problema|sintoma|frustra"),
    ("desejo",    r"desejo|sonho|resultado|depois|aspira|ganho"),
    ("objecao",   r"obje[çc]|resist|medo|d[úu]vida|barreira"),
    ("mecanismo", r"mecanismo|como funciona|m[ée]todo|protocolo|solu[çc]"),
    ("prova",     r"prova|estudo|pesquisa|depoimento|evid[êe]ncia|respaldo"),
    ("oferta",    r"oferta|stack|garantia|pre[çc]o|b[ôo]nus|entreg|valor"),
    ("trava",     r"proibi|banid|trava|compliance|risco|nunca"),
]
BALDES = [(nome, re.compile(p, re.I)) for nome, p in BALDES]

# etapa do funil que costuma consumir cada balde (sugestão, não regra)
ETAPA_DO_BALDE = {"dor": "TOFU", "desejo": "TOFU", "objecao": "BOFU",
                  "mecanismo": "MOFU", "prova": "MOFU", "oferta": "BOFU",
                  "trava": "—"}

HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*\S)\s*$")
ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(.*\S)\s*$")
# frase entre aspas é fala do avatar — o material mais valioso pro hook
ASPAS = re.compile(r"[“\"']([^”\"']{8,140})[”\"']")
URL = re.compile(r"https?://[^\s)\]]+")
NUMERO = re.compile(r"\b\d+([.,]\d+)?\s*(%|dias?|semanas?|meses?|min|minutos?|x)\b", re.I)
# ruído de checklist/template que não é copy
RUIDO = re.compile(r"^\[[ x]\]|^(?:todo|tbd|pendente|bloqueado)\b|^\W{0,3}$", re.I)
MARCACAO = re.compile(r"\*\*|__|`|\[[Vv]oC\]|\[INF\]|\[[Ff]onte\]|\[x\]|\[ \]")


def limpa(texto):
    texto = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", texto)  # link -> rótulo
    texto = MARCACAO.sub("", texto)
    return re.sub(r"\s+", " ", texto).strip(" ·—-:;")


def itens_do_documento(caminho, texto):
    """-> lista de {balde, texto, frase, fonte, arquivo, linha}."""
    out, balde = [], None
    for n, linha in enumerate(texto.splitlines(), 1):
        h = HEADING.match(linha)
        if h:
            titulo = h.group(2)
            for nome, padrao in BALDES:
                if padrao.search(titulo):
                    balde = nome
                    break
            continue
        m = ITEM.match(linha)
        if not m or balde is None:
            continue
        bruto = m.group(1)
        if RUIDO.match(bruto.strip()):
            continue
        conteudo = limpa(bruto)
        if len(conteudo) < 12:
            continue
        url = URL.search(bruto)
        aspas = ASPAS.search(bruto)
        out.append({
            "balde": balde,
            "etapa": ETAPA_DO_BALDE[balde],
            "texto": conteudo[:200],
            "frase": aspas.group(1).strip() if aspas else "",
            "fonte": url.group(0) if url else f"{caminho.name}:{n}",
            "tem_url": bool(url),
            "tem_numero": bool(NUMERO.search(bruto)),
            "arquivo": caminho.name,
            "linha": n,
        })
    return out


def secao_da_persona(texto, persona):
    """Recorta do documento só o bloco da persona/ângulo pedido.

    Retorna (recorte, tem_heading_persona). tem_heading_persona=True quando o
    doc tem heading tipo "Persona N" / "PERSONA N" — aí é multi-persona e um
    miss de nome NÃO pode cair no fallback do documento inteiro (vazaria claim
    de outro público). Doc sem essa estrutura (brief: mecanismo/garantia/stack,
    ou sumário "Personas e ângulo") devolve False pra entrar o texto inteiro.

    Só heading com ESTRUTURA de persona abre o recorte. Apelido solto em
    heading qualquer ("## Promessa para gelatina") NÃO recorta — senão
    mecanismo/prova/oferta do mesmo doc somem em silêncio.
    """
    linhas = texto.splitlines()
    alvo = persona.lower()
    fatias, dentro, nivel = [], False, 99
    tem_heading_persona = False
    # "Persona 1 — …" / "★ PERSONA 2" = bloco; "Personas e ângulo" (plural) NÃO
    estrutura_persona = re.compile(r"persona\s*\d+", re.I)
    for linha in linhas:
        h = HEADING.match(linha)
        if h:
            titulo = h.group(2)
            eh_persona = bool(estrutura_persona.search(titulo))
            if eh_persona:
                tem_heading_persona = True
            atual = len(h.group(1))
            # fronteira = nível do heading de TOPO onde a persona casou; fecha
            # só em irmão/ancestral (<=). Heading aninhado que repete o apelido
            # NÃO reabre nem rebaixa o nível — senão o próximo ### fecha cedo
            # e a copy sai só com um pedaço da persona, em silêncio.
            if dentro and atual <= nivel:
                dentro = False
            # só estrutura de persona + apelido: heading solto com o apelido
            # não é "doc organizado por persona"
            if not dentro and eh_persona and alvo in titulo.lower():
                dentro, nivel = True, atual
        if dentro:
            fatias.append(linha)
    return "\n".join(fatias), tem_heading_persona


def coleta(raiz, persona=None, limite=12):
    docs = [p for p in sorted(raiz.rglob("*.md"))
            if not any(x in p.parts for x in ("ads", "gen", "rascunhos", "aprovadas"))
            and not p.name.lower().startswith("anuncio-")]
    itens, lidos, ignorados = [], [], []
    persona_pulados, persona_casou = [], False
    for doc in docs:
        try:
            texto = doc.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError) as err:
            # documento pulado em silêncio = copy escrita com evidência
            # incompleta sem ninguém saber
            ignorados.append(doc.name)
            log(msg="documento ignorado", arquivo=doc.name,
                err=f"{type(err).__name__}: {err}")
            continue
        lidos.append(doc.name)
        if persona:
            recorte, tem_heading_persona = secao_da_persona(texto, persona)
            if recorte.strip():
                # casou: só o bloco da persona
                texto = recorte
                persona_casou = True
            elif tem_heading_persona:
                # multi-persona sem match → pular (não despejar todas as personas)
                persona_pulados.append(doc.name)
                log(msg="persona nao encontrada no documento",
                    arquivo=doc.name, persona=persona)
                continue
            # else: sem heading de persona (brief da oferta) → texto inteiro
        itens += itens_do_documento(doc, texto)

    # dedup por texto normalizado, mantendo o item com fonte melhor (url > arquivo)
    melhor = {}
    for it in itens:
        k = re.sub(r"\W+", "", it["texto"].lower())[:80]
        if k not in melhor or (it["tem_url"] and not melhor[k]["tem_url"]):
            melhor[k] = it
    itens = list(melhor.values())

    # ordem: fala do avatar primeiro, depois com fonte, depois com número
    def peso(it):
        return (-bool(it["frase"]), -it["tem_url"], -it["tem_numero"], len(it["texto"]))

    por_balde = {}
    for nome, _ in BALDES:
        do_balde = sorted([i for i in itens if i["balde"] == nome], key=peso)
        if do_balde:
            por_balde[nome] = do_balde[:limite]
    banco = next(iter(sorted(raiz.rglob("banco-referencias.json"))), None)
    aqui = Path(__file__).resolve().parent
    refs, erro_banco = benchmark(banco)
    return {"documentos": lidos, "ignorados": ignorados, "persona": persona or "",
            "persona_casou": persona_casou, "persona_pulados": persona_pulados,
            "material": por_balde, "benchmark": refs, "erro_benchmark": erro_banco,
            "moldes": moldes(aqui.parent / "references" / "construcao-de-promessa.md")}


def markdown(dados):
    linhas = [f"# Matéria-prima da copy — {len(dados['documentos'])} documento(s)"]
    if dados["persona"]:
        linhas.append(f"\nRecorte: **{dados['persona']}**")
    if dados.get("persona_pulados"):
        # miss de persona tem que ser visível pro operador — material de outra
        # persona vazando calado quebra o --persona
        nomes = ", ".join(f"`{n}`" for n in dados["persona_pulados"])
        linhas.append(
            f"\n**AVISO: persona `{dados['persona']}` não encontrada em:** {nomes}. "
            "Esses documentos (organizados por persona) foram pulados — "
            "não entra material de outra persona.")
    linhas.append("\nNada aqui é obrigatório. É o que existe nos documentos, com a fonte "
                  "— o hook, o formato e o estilo de cada peça são escolha sua.\n")
    for nome, itens in dados["material"].items():
        etapa = ETAPA_DO_BALDE[nome]
        linhas.append(f"\n## {nome} · costuma servir em {etapa}\n")
        for it in itens:
            frase = f' — fala do avatar: "{it["frase"]}"' if it["frase"] else ""
            linhas.append(f"- {it['texto']}{frase}\n  - fonte: {it['fonte']}")
    if dados.get("benchmark"):
        linhas.append("\n## benchmark — o que já está rodando\n")
        linhas.append("O formato do criativo e o jeito da copy saem DAQUI, não de "
                      "lista fixa. Nome de formato é livre.\n")
        for b in dados["benchmark"]:
            dias = f" · {b['dias_ativo']}d no ar" if b.get("dias_ativo") else ""
            linhas.append(f"- **{b['marca']}**{dias} — \"{b['primeira_linha']}\""
                          + (f" · CTA: {b['cta']}" if b["cta"] else "")
                          + (f"\n  - {b['fonte']}" if b["fonte"] else ""))
    elif dados.get("erro_benchmark"):
        linhas.append(f"\n## benchmark\n\n_**`banco-referencias.json` existe mas "
                      f"não pôde ser lido:** {dados['erro_benchmark']}. NÃO rode "
                      "`ads_search.py` por cima antes de olhar o arquivo — pode "
                      "sobrescrever dado válido._")
    else:
        linhas.append("\n## benchmark\n\n_Sem `banco-referencias.json` — rode "
                      "`ads_search.py` antes e o formato sai do que está rodando._")

    if dados.get("ignorados"):
        linhas.append("\n## documentos ignorados\n\n_O material abaixo NÃO inclui "
                      "estes arquivos (não são texto UTF-8 ou não puderam ser "
                      "lidos):_ " + ", ".join(f"`{n}`" for n in dados["ignorados"]))

    if dados.get("moldes"):
        linhas.append(f"\n## fundamentos — {len(dados['moldes'])} moldes de promessa\n")
        linhas.append("Escolher pelo grau de consciência do ângulo e preencher com o "
                      "material acima. Não escrever hook fora de molde.\n")
        for m in dados["moldes"]:
            linhas.append(f"- **{m['nome']}** — {m['molde']}"
                          + (f"\n  - ex: {m['exemplo']}" if m["exemplo"] else ""))

    if not dados["material"]:
        linhas.append("\n_Nenhum material reconhecido. Os documentos usam headings "
                      "fora do padrão do plugin (Dores, Mecanismo, Oferta, Objeções)?_")
    return "\n".join(linhas) + "\n"


# --- fundamentos de copy (docs do próprio plugin) ---------------------------

MOLDE_TITULO = re.compile(r"^#{2,4}\s+(?:(\d+)\.\s*)?(.+?)\s*$")
# molde numerado em negrito no meio da seção: **8. Segredo sonegado.**
MOLDE_BOLD = re.compile(r"^\*\*(\d+)\.\s*(.+?)\.?\*\*")
CITACAO = re.compile(r"^\s*>\s*(.+\S)\s*$")
EXEMPLO = re.compile(r"^\s*\*Ex:?\*\s*(.+)$", re.I)


def moldes(caminho):
    """Moldes de promessa de references/construcao-de-promessa.md.

    Molde = título (heading ou **N. Nome**) + a citação `> {template}` embaixo.
    Cada citação é um molde: uma seção pode ter vários. Título sem citação é
    seção, não molde — por isso o filtro no fim.
    """
    if not caminho.is_file():
        return []
    out, titulo, ultimo = [], None, None
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        h = (MOLDE_TITULO.match(linha) if linha.startswith("#")
             else MOLDE_BOLD.match(linha))
        if h:
            titulo, ultimo = limpa(h.group(2)), None
            continue
        if titulo is None:
            continue
        c = CITACAO.match(linha)
        if c:
            texto = limpa(c.group(1))
            # molde de verdade tem lacuna `{...}` pra preencher; citação sem
            # lacuna é nota/cross-ref da seção, não molde
            if "{" not in texto:
                ultimo = None
                continue
            ultimo = {"nome": titulo, "molde": texto, "exemplo": ""}
            out.append(ultimo)
            continue
        ex = EXEMPLO.match(linha)
        if ex and ultimo and not ultimo["exemplo"]:
            ultimo["exemplo"] = limpa(ex.group(1))
    return out


def benchmark(caminho, limite=8):
    """O que os anúncios que ESTÃO RODANDO fazem (banco-referencias.json).

    -> (refs, erro). Sem banco, erro é "" — o passo 1 do /ads não rodou ainda.
    Banco existente mas corrompido devolve o motivo: dizer "não existe" nesse
    caso faz o usuário rodar a busca de novo e SOBRESCREVER dado válido.
    """
    if not caminho or not caminho.is_file():
        return [], ""
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError, UnicodeDecodeError) as err:
        motivo = f"{type(err).__name__}: {err}"
        log(msg="benchmark ilegivel", arquivo=str(caminho), err=motivo)
        return [], motivo
    refs = dados.get("refs") if isinstance(dados, dict) else dados
    if not isinstance(refs, list):
        motivo = f"formato inesperado: esperava lista em 'refs', veio {type(refs).__name__}"
        log(msg="benchmark ilegivel", arquivo=str(caminho), err=motivo)
        return [], motivo
    out = []
    for r in refs[:limite]:
        if not isinstance(r, dict):
            continue
        copy = limpa(str(r.get("copy") or ""))
        out.append({
            "marca": str(r.get("marca") or "?"),
            "primeira_linha": copy.split(".")[0][:120],
            "cta": str(r.get("cta") or ""),
            "dias_ativo": r.get("dias_ativo"),
            "fonte": r.get("fonte") or r.get("imagem") or "",
        })
    return out, ""


def selfcheck():
    import tempfile
    doc = """# Oferta X
## Dores / estado atual
1. Perdeu tônus — "o corpo virou gelatina" — [VoC](https://reddit.com/r/x/1)
2. Postura caindo, ombros pra frente — [INF]
- [ ] pendente
- curto
## Mecanismo único
- **O Efeito Parede** — pilates na parede, 6-8 min/dia, sem ir ao chão
## Oferta e garantia
- **R$ 37**, pagamento único, vitalício
- Garantia de 7 dias, devolve cada centavo
## Proibições
- sem cura, sem milagre, sem "na sua idade"
"""
    with tempfile.TemporaryDirectory() as tmp:
        raiz = Path(tmp)
        (raiz / "brief.md").write_text(doc, encoding="utf-8")
        (raiz / "ads").mkdir()
        (raiz / "ads" / "anuncio-A1.md").write_text("## Dores\n- ignorar isso aqui\n",
                                                    encoding="utf-8")
        d = coleta(raiz)
        m = d["material"]
        assert set(m) == {"dor", "mecanismo", "oferta", "trava"}, sorted(m)
        # fala do avatar vem primeiro e carrega a URL como fonte
        assert m["dor"][0]["frase"] == "o corpo virou gelatina", m["dor"][0]
        assert m["dor"][0]["fonte"].startswith("http"), m["dor"][0]
        # item sem url cai pra arquivo:linha, que ainda é fonte rastreável
        assert m["dor"][1]["fonte"].endswith(":4"), m["dor"][1]
        # checklist vazio e bullet curto não são copy
        assert all("pendente" not in i["texto"] for i in m["dor"]), m["dor"]
        assert len(m["dor"]) == 2, m["dor"]
        # marcação de markdown não vaza pro texto
        assert "**" not in m["mecanismo"][0]["texto"], m["mecanismo"][0]
        assert m["mecanismo"][0]["etapa"] == "MOFU"
        assert m["oferta"][0]["tem_numero"], m["oferta"]
        # nada de dentro de ads/ (é a saída, não a fonte)
        assert "anuncio-A1.md" not in d["documentos"], d["documentos"]

        # recorte por persona pega só o bloco dela
        multi = ("## Persona 1 — gelatina\n### Dores\n- dor da persona um aqui\n"
                 "## Persona 2 — outra\n### Dores\n- dor da persona dois aqui\n")
        (raiz / "personas.md").write_text(multi, encoding="utf-8")
        (raiz / "brief.md").unlink()
        d2 = coleta(raiz, persona="gelatina")
        textos = [i["texto"] for i in d2["material"]["dor"]]
        assert textos == ["dor da persona um aqui"], textos

        # heading aninhado que repete o apelido NÃO pode redefinir o nível de
        # fronteira — senão o próximo irmão (### Desejos) fecha cedo e a copy
        # sai só com "Dores", sem Desejos/Mecanismo, em silêncio
        aninhado = (
            "## Persona 1 — gelatina\n"
            "### Dores da gelatina\n"
            "- dor aninhada da gelatina\n"
            "### Desejos\n"
            "- desejo aninhado da gelatina\n"
            "### Mecanismo\n"
            "- mecanismo aninhado da gelatina\n"
            "## Persona 2 — outra\n"
            "### Dores\n"
            "- dor da outra persona\n"
        )
        recorte_an, _ = secao_da_persona(aninhado, "gelatina")
        assert "dor aninhada da gelatina" in recorte_an, recorte_an
        assert "desejo aninhado da gelatina" in recorte_an, recorte_an
        assert "mecanismo aninhado da gelatina" in recorte_an, recorte_an
        assert "dor da outra persona" not in recorte_an, recorte_an
        (raiz / "personas.md").write_text(aninhado, encoding="utf-8")
        d_an = coleta(raiz, persona="gelatina")
        assert "dor" in d_an["material"], d_an["material"]
        assert "desejo" in d_an["material"], d_an["material"]
        assert "mecanismo" in d_an["material"], d_an["material"]
        assert all("outra persona" not in i["texto"]
                   for b in d_an["material"].values() for i in b), d_an["material"]
        # volta pro multi simples pros testes seguintes que reusam personas.md
        (raiz / "personas.md").write_text(multi, encoding="utf-8")

        # doc sem persona nenhuma (brief da oferta) entra INTEIRO no recorte —
        # senão mecanismo, garantia e prova somem quando se filtra por persona
        (raiz / "oferta.md").write_text(
            "## Mecanismo\n- O Efeito Parede sustenta o peso\n"
            "## Garantia\n- Sete dias, devolvo cada centavo\n", encoding="utf-8")
        d3 = coleta(raiz, persona="gelatina")
        assert "mecanismo" in d3["material"] and "oferta" in d3["material"], d3["material"]
        assert d3["material"]["dor"][0]["texto"] == "dor da persona um aqui"
        # e o doc COM persona continua sendo recortado, não entra inteiro
        assert all("persona dois" not in i["texto"]
                   for b in d3["material"].values() for i in b), d3["material"]
        (raiz / "oferta.md").unlink()

        # (a) doc SEM heading de persona → entra inteiro mesmo com --persona
        (raiz / "personas.md").unlink()
        (raiz / "so-oferta.md").write_text(
            "## Mecanismo\n- mecanismo sem persona no heading\n"
            "## Oferta\n- stack sem persona no heading\n", encoding="utf-8")
        d_a = coleta(raiz, persona="qualquer-persona")
        assert "mecanismo" in d_a["material"], d_a["material"]
        assert d_a["material"]["mecanismo"][0]["texto"] == "mecanismo sem persona no heading"
        # "Personas e ângulo" (plural/sumário) NÃO é estrutura multi-persona —
        # senão brief de quiz/oferta seria pulado no --persona por falso positivo
        (raiz / "so-oferta.md").write_text(
            "## 3. Personas e ângulo\n## Mecanismo\n"
            "- mecanismo do brief de oferta entra inteiro\n", encoding="utf-8")
        d_a2 = coleta(raiz, persona="gelatina")
        assert "mecanismo" in d_a2["material"], d_a2["material"]
        assert d_a2.get("persona_pulados") == [], d_a2
        (raiz / "so-oferta.md").unlink()

        # P2-2: heading solto que SÓ cita o apelido (sem "Persona N") NÃO é
        # documento organizado por persona. Recortar aí some mecanismo/prova/
        # oferta em silêncio. Só heading com ESTRUTURA de persona abre recorte.
        solto = (
            "## Mecanismo\n"
            "- O Efeito Parede sustenta o peso no solto\n"
            "## Promessa para gelatina\n"
            "- promessa solta da gelatina aqui\n"
            "## Oferta e garantia\n"
            "- Sete dias devolve cada centavo no solto\n"
        )
        recorte_solto, tem_p_solto = secao_da_persona(solto, "gelatina")
        assert tem_p_solto is False, (
            f"heading 'Promessa para gelatina' sem 'Persona N' não é "
            f"estrutura de persona; tem_heading={tem_p_solto}")
        # recorte vazio (ou sem abrir) — coleta deve usar o doc INTEIRO
        (raiz / "brief-solto.md").write_text(solto, encoding="utf-8")
        d_solto = coleta(raiz, persona="gelatina")
        assert "mecanismo" in d_solto["material"], d_solto["material"]
        assert "oferta" in d_solto["material"], d_solto["material"]
        textos_solto = [i["texto"] for b in d_solto["material"].values() for i in b]
        assert any("Efeito Parede" in t for t in textos_solto), textos_solto
        assert any("Sete dias" in t or "devolve" in t for t in textos_solto), textos_solto
        # não pode ter virado só o fragmento da promessa
        assert not (len(textos_solto) == 1 and "promessa solta" in textos_solto[0]), textos_solto
        (raiz / "brief-solto.md").unlink()

        # regressão: doc COM '## Persona 1 — gelatina' continua recortado
        estruturado = (
            "## Persona 1 — gelatina\n### Dores\n- dor so da estrutura gelatina\n"
            "### Mecanismo\n- mecanismo so da estrutura gelatina\n"
            "## Persona 2 — outra\n### Dores\n- dor so da estrutura outra\n"
        )
        recorte_est, tem_p_est = secao_da_persona(estruturado, "gelatina")
        assert tem_p_est is True, tem_p_est
        assert "dor so da estrutura gelatina" in recorte_est, recorte_est
        assert "mecanismo so da estrutura gelatina" in recorte_est, recorte_est
        assert "dor so da estrutura outra" not in recorte_est, recorte_est
        (raiz / "personas-est.md").write_text(estruturado, encoding="utf-8")
        d_est = coleta(raiz, persona="gelatina")
        assert all("estrutura outra" not in i["texto"]
                   for b in d_est["material"].values() for i in b), d_est["material"]
        assert any("estrutura gelatina" in i["texto"]
                   for b in d_est["material"].values() for i in b), d_est["material"]
        (raiz / "personas-est.md").unlink()

        # (b) doc COM headings de persona, pedido não casa → NÃO despeja o doc inteiro
        multi_b = ("## Persona 1 — gelatina\n### Dores\n- dor so da gelatina aqui\n"
                   "## Persona 2 — outra\n### Dores\n- dor so da outra aqui\n")
        (raiz / "personas.md").write_text(multi_b, encoding="utf-8")
        d_b = coleta(raiz, persona="persona-que-nao-existe")
        # sem match: material de persona não vaza (nem gelatina nem outra)
        textos_b = [i["texto"] for b in d_b["material"].values() for i in b]
        assert all("gelatina" not in t and "outra" not in t for t in textos_b), textos_b
        assert d_b.get("persona_casou") is False, d_b
        # operador precisa VER o aviso (stdout humano + lista no resultado)
        assert "personas.md" in d_b.get("persona_pulados", []), d_b
        md_b = markdown(d_b)
        assert "persona" in md_b.lower() and (
            "não encontr" in md_b.lower() or "nao encontr" in md_b.lower()
            or "pulad" in md_b.lower()), md_b

        # nenhum doc casou com a persona → erro de uso, exit != 0
        code_miss = main([str(raiz), "--persona", "persona-que-nao-existe"])
        assert code_miss != 0, code_miss
        # persona real continua ok
        code_ok = main([str(raiz), "--persona", "gelatina"])
        assert code_ok == 0, code_ok

        # P2-1: --persona como último arg (sem valor) é erro de uso, NÃO
        # "sem recorte". persona=None do parser antigo liberava material de
        # todas as personas com exit 0 — exatamente o furo da trava.
        import io
        from contextlib import redirect_stdout
        buf = io.StringIO()
        with redirect_stdout(buf):
            code_bare = main([str(raiz), "--persona"])
        out_bare = buf.getvalue()
        assert code_bare != 0, (
            f"--persona sem valor tem que sair != 0, veio {code_bare}; "
            f"stdout={out_bare[:200]!r}")
        assert "persona" in out_bare.lower() and (
            "valor" in out_bare.lower() or "falta" in out_bare.lower()
            or "precisa" in out_bare.lower() or "uso" in out_bare.lower()
        ), out_bare
        # SEM --persona nenhum: modo legítimo = material inteiro, exit 0
        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            code_sem = main([str(raiz)])
        assert code_sem == 0, code_sem
        out_sem = buf2.getvalue()
        assert "persona um" in out_sem.lower() or "dor da persona" in out_sem.lower() \
            or "gelatina" in out_sem.lower() or "persona dois" in out_sem.lower() \
            or out_sem.strip(), out_sem[:300]

        (raiz / "personas.md").unlink()
        (raiz / "personas.md").write_text(multi, encoding="utf-8")

        # moldes: heading e **N. Nome**, uma citação = um molde
        doc_moldes = ("## Moldes\n### 1. Transformacao (aspiracao)\n"
                      "> {Resultado} em {tempo}, mesmo que {objecao}.\n\n"
                      "*Ex:* Volte a subir escada em 8 semanas.\n\n"
                      "### Secao sem molde nenhum\n\ntexto solto\n\n"
                      "**8. Segredo sonegado.** *Big Secret.*\n"
                      "> Existe {detalhe} sobre {tema} que ninguem conta.\n"
                      "> Variacao: {detalhe} muda {resultado}.\n"
                      "> Nota sem lacuna nenhuma, isso nao e molde.\n")
        (raiz / "m.md").write_text(doc_moldes, encoding="utf-8")
        ms = moldes(raiz / "m.md")
        assert len(ms) == 3, ms
        assert ms[0]["exemplo"].startswith("Volte a subir"), ms[0]
        assert ms[1]["nome"] == "Segredo sonegado" and ms[2]["nome"] == "Segredo sonegado", ms
        assert "Secao sem molde" not in [m["nome"] for m in ms], ms
        assert moldes(raiz / "naoexiste.md") == []

        # benchmark: o formato sai do que está rodando
        (raiz / "banco-referencias.json").write_text(json.dumps({"refs": [
            {"marca": "Concorrente", "copy": "Ela voltou a subir escada. Veja como.",
             "cta": "Saiba mais", "dias_ativo": 90, "fonte": "https://x/1"}]}),
            encoding="utf-8")
        b, erro = benchmark(raiz / "banco-referencias.json")
        assert b[0]["primeira_linha"] == "Ela voltou a subir escada" and erro == "", (b, erro)
        # arquivo ausente: sem erro, é só o passo 1 que não rodou
        assert benchmark(raiz / "naoexiste.json") == ([], "")
        # json quebrado não derruba o script MAS não pode passar por "não existe"
        (raiz / "quebrado.json").write_text("{nao e json", encoding="utf-8")
        refs, erro = benchmark(raiz / "quebrado.json")
        assert refs == [] and "JSONDecodeError" in erro, (refs, erro)
        # "refs" com tipo errado também é corrupção, não ausência
        (raiz / "torto.json").write_text('{"refs": {"a": 1}}', encoding="utf-8")
        assert "formato inesperado" in benchmark(raiz / "torto.json")[1]
        md = markdown(dict(documentos=[], persona="", material={}, moldes=[],
                           benchmark=[], erro_benchmark="JSONDecodeError: x"))
        assert "não pôde ser lido" in md and "sobrescrever dado válido" in md
        assert "banco-referencias.json" not in coleta(raiz)["documentos"]
        (raiz / "m.md").unlink()

        # documento ilegível não some calado: entra em "ignorados" e no markdown
        (raiz / "binario.md").write_bytes(b"\xff\xfe\x00nao e utf-8")
        d3 = coleta(raiz)
        assert d3["ignorados"] == ["binario.md"], d3["ignorados"]
        assert "binario.md" in markdown(d3)
        (raiz / "binario.md").unlink()

        # documento fora do padrão devolve vazio, não lixo
        (raiz / "personas.md").write_text("# Nada\n- solto\n", encoding="utf-8")
        assert coleta(raiz)["material"] == {}
        assert "fora do padrão" in markdown(coleta(raiz))
    print("selfcheck OK")
    return 0


def main(argv):
    if "--selfcheck" in argv:
        return selfcheck()
    if not argv:
        print(__doc__)
        return 2
    raiz = Path(argv[0])
    if not raiz.is_dir():
        print(f"ERRO: {raiz} não existe.")
        return 1
    # --persona presente sem valor (último arg ou próximo é outra flag) é
    # erro de uso. NÃO confundir com ausência de --persona, que é o modo
    # legítimo de pegar o material inteiro (persona=None de verdade).
    persona = None
    if "--persona" in argv:
        i = argv.index("--persona")
        if i + 1 >= len(argv) or argv[i + 1].startswith("--"):
            print("ERRO: --persona precisa de um valor "
                  "(ex.: --persona gelatina). Sem --persona devolve o material inteiro.")
            return 2
        persona = argv[i + 1]
    bruto = next((argv[i + 1] for i, a in enumerate(argv)
                  if a == "--limite" and i + 1 < len(argv)), "12")
    if not bruto.isdigit() or int(bruto) < 1:
        print(f"ERRO: --limite precisa de um número inteiro, veio {bruto!r}.")
        return 2
    limite = int(bruto)
    dados = coleta(raiz, persona, limite)
    # pediu persona, doc(s) multi-persona existiam, nenhum casou → erro de uso
    # (não imprimir material de outras personas como se fosse o recorte pedido)
    if persona and dados.get("persona_pulados") and not dados.get("persona_casou"):
        msg = (f"ERRO: persona {persona!r} não encontrada em nenhum documento "
               f"organizado por persona ({', '.join(dados['persona_pulados'])}).")
        print(msg)
        log(msg="persona nao encontrada em nenhum documento", persona=persona,
            arquivos_pulados=dados["persona_pulados"])
        return 1
    print(json.dumps(dados, ensure_ascii=False, indent=2) if "--json" in argv
          else markdown(dados))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
