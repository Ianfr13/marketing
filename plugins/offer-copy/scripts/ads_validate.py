#!/usr/bin/env python3
"""Confere os briefs de anúncio de uma leva antes de gerar imagem.

Uso:
    python3 ads_validate.py .offer/<oferta>/briefing/ads [--brief CAMINHO_DO_BRIEF_DA_OFERTA]
    python3 ads_validate.py --selfcheck

Exit code 0 = pode gerar. 1 = tem ERRO, não gere. Avisos não travam.

Duas rotas de produção (detectadas no diretório):
  A · wavespeed — `anuncio-*.md` por peça (prompt JSON, checa_brief/checa_leva)
  B · SVG       — `plano-criativos*.md` (## Matriz) + `gen/prod/` + copy-anuncios

Pega o que o modelo deixa passar: campo em branco, placeholder, sequência furada,
prompt em PT, idade fora do público, linguagem proibida, número sem fonte,
oferta/garantia ausentes no BOFU; na rota B também arte/copy ausentes, clone
de Estrutura (Entity-ID), Ref ausente/repetida/inexistente e análise da
referência por peça. Retrato tipográfico da leva (SVG) é AVISO, nunca ERRO.

ponytail: parser de markdown por rótulo / tabela, não AST. Se o template mudar
de formato, quebra alto e explícito.
"""

import json
import re
import sys
import unicodedata
from pathlib import Path

# --- regras -----------------------------------------------------------------

ETAPA_POR_POSICAO = {1: "TOFU", 2: "TOFU", 3: "MOFU", 4: "MOFU", 5: "BOFU"}
# Rota B · coluna Funil da matriz. Fora disso (vazio, typo) era silêncio e
# a linha escapava de TODAS as checagens BOFU — falso-passe com exit 0.
FUNIL_CONHECIDO = frozenset({"TOFU", "MOFU", "BOFU"})

CAMPOS_OBRIGATORIOS = [
    # "Continua o"/"Entrega pro" ficam fora: a checagem de sequência já exige o
    # valor exato, e nas pontas (peça 1 e 5) o campo é legitimamente "—".
    "ID", "Ângulo", "Persona-alvo", "Posição na leva",
    "Etapa do funil", "Função", "Público",
    # os dois Loops também: a peça 1 não fecha nada e a 5 não abre nada — a
    # exigência por posição está em checa_brief
    "Degrau de consciência",
    "Formato do criativo", "Hook / headline", "Molde usado",
    "Fonte da frase", "Texto primário", "CTA",
    "Estrutura roubada", "Manter da referência", "Trocar",
    "Imagem de referência",  # o asset que vai ser analisado e editado
    # tamanho não está aqui: vem de `aspect` dentro do prompt JSON
]

PROMPT_CHAVES = [
    "id", "aspect", "task", "creative_format", "reference_analysis", "subject",
    "action", "setting", "lighting", "camera", "style", "text_on_image",
    "palette", "keep_from_reference", "change_from_reference", "negative",
]
# Cada peça da leva é um FORMATO diferente, com referência própria. Nenhuma peça
# entra como input de outra: leva de clones vira cluster de Entity-ID no Meta e
# entrega pior. O que repete é o ângulo e a oferta, não a imagem.
#
# NÃO existe lista fechada de formato. O formato sai do benchmark — do que os
# anúncios que estão rodando fazem — e o nome é livre. A única regra é ser
# diferente das outras 4 peças da leva. FORMATOS_CONHECIDOS é só um chute inicial
# pra quem não tem benchmark ainda; escrever um nome fora dela não é erro.
FORMATOS_CONHECIDOS = ("depoimento", "antes-depois", "texto-dominante",
                       "produto-em-uso", "comparacao", "lista-numerada",
                       "ugc-selfie", "captura-de-conversa", "grafico-simples",
                       "close-de-detalhe", "demonstracao", "bastidor")
# preenchido OLHANDO o arquivo da referência (Read na imagem), não pela URL
REF_CHAVES = ["reference_file", "layout", "composition", "text_position",
              "proof_element", "why_it_works"]
SUBJECT_CHAVES = ["age", "gender", "ethnicity", "hair", "build", "expression",
                  "wardrobe"]
TEXTO_CHAVES = ["headline", "placement", "treatment"]
LISTAS = ["keep_from_reference", "change_from_reference", "negative"]
NEGATIVE_MINIMO = {
    "fragilidade/doença": r"frail|illness|ill\b|unwell|sick",
    "texto ilegível": r"unreadable|illegible|gibberish",
    "mãos/rostos deformados": r"hand|face",
    # o edit trouxe o FRASCO de outra marca da referência pro nosso criativo —
    # proibir explicitamente produto/embalagem/rótulo de terceiro
    "produto/marca de terceiro": r"logo|packaging|bottle|product label|"
                                 r"third-party|other brand",
    # e INVENTOU um depoimento assinado ("Lúcia, 62 anos, Belo Horizonte") num
    # criativo cuja copy dizia [A CONFIRMAR]. Todo prompt tem que proibir.
    "depoimento/nome inventado": r"invented|fabricat\w+|made-up|fictional|"
                                 r"no testimonial|no quote|no customer name",
}
# EN: prompt JSON ("no bottle", "instead of a box").
# PT: copy de anúncio ("isso não é milagre", "sem cura", "nunca milagre") —
# a mesma janela de até 3 palavras depois do negador.
NEGACAO = re.compile(
    r"(?:\bno|\bnot|without|instead of|remove|never|avoid|"
    r"\bn[aã]o|\bsem|\bnunca|\bjamais)\s+"
    r"(?:\w+\s+){0,3}$", re.I)


def negado(texto, inicio):
    """A menção está sendo proibida, não pedida? ('wall support instead of a box';
    'isso não é milagre')."""
    return bool(NEGACAO.search(texto[:inicio]))


FRAGIL_EN = re.compile(r"\b(frail\w*|ill|sickly|unwell|feeble|decrepit)\b", re.I)

# Oferta digital não pode mostrar produto físico: frasco, pote, caixa, cápsula,
# sachê, envio. O modelo adora colocar um potinho na cena porque a referência
# tinha um. Só sai da frente com --fisico (oferta de suplemento de verdade).
FISICO_EN = re.compile(
    r"\b(bottle|jar|pot|tub|canister|box|carton|package|packaging|blister|"
    # "pill button"/"pill shape" é forma de botão na arte, não cápsula
    r"capsule|pill(?!\s*(?:button|shape|-shaped))|tablet|powder scoop|sachet|pouch|supplement|shipping|"
    r"delivery box|parcel|shelf|packshot)\b", re.I)
# Marcadores no brief da oferta. "vídeo", "curso" e "desafio" NÃO servem: todo
# brief fala do veículo (VSL, aulas) mesmo quando vende suplemento — o brief da
# creatina caía como digital por causa disso. Só conta forma física do produto.
FISICO_BRIEF = re.compile(
    r"\b(frasco|pote|c[áa]psulas?|comprimidos?|sach[êe]s?|scoop|dose di[áa]ria|"
    r"r[óo]tulo|embalagem|frete|monohidratada|creatina|colágeno|colageno|"
    r"suplement\w+|\d+\s?g(?:ramas)?\s+por dia|p[óo] sol[úu]vel)\b", re.I)
DIGITAL_BRIEF = re.compile(
    r"\b(acesso imediato|[áa]rea de membros|download|login|infoproduto|"
    r"e-?book|pdf|aplicativo|assinatura digital|plataforma)\b", re.I)

# stopwords de PT que não existem em inglês — prompt tem que ser em inglês
PT_NO_PROMPT = re.compile(
    r"\b(que|com|para|você|voce|não|nao|uma|dos|das|pessoa|senhora|senhor|"
    r"idosa|idoso|cabelo|sorriso|escada|fundo|imagem|texto|anos)\b", re.I)

BANIDAS = re.compile(
    r"\b(velhice|velhinh\w+|frágil|fragil|fragilidade|decadência|decadencia|"
    r"invalidez|inválid\w+|invalid[oa]s?|cura|milagre|milagros\w+|"
    r"definitiv[oa] para sempre)\b", re.I)

# --- copy: perfil por formato de criativo ------------------------------------
# Nada aqui é obrigatório. O formato escolhido (e o estilo do prompt) é que diz
# o que a copy deveria fazer — depoimento fala em 1ª pessoa, lista pede número,
# texto-dominante tem headline curta porque a headline É a peça. Divergiu do
# perfil, sai AVISO: pode ser escolha consciente de quem escreve.
CTA_SUAVE = re.compile(
    r"saiba mais|ver mais|veja (?:mais|como)|entenda|descubra|quero entender|"
    r"quero (?:ver|saber)|assistir|ver o v[íi]deo|continuar lendo|ler mais", re.I)
# "quero X" é CTA de ação, MENOS os quero-de-curiosidade ("quero entender").
CTA_ACAO = re.compile(
    r"\bquero\b(?!\s+(?:entender|ver|saber|conhecer|descobrir|assistir))|"
    r"come[çc]ar agora|garanta|garantir|inscrever|assinar|comprar|"
    r"acessar agora|entrar agora|participar agora", re.I)
VENDA = re.compile(
    r"\bR\$|\bpre[çc]o|desconto|parcel\w+|comprar|compre\b|checkout|carrinho|"
    r"garantia|vagas|[úu]ltim\w+ dias?|assinatura|matr[íi]cula|inscri[çc][ãa]o", re.I)
PRIMEIRA_PESSOA = re.compile(
    r"\b(eu|meu|minha|comigo|mim|senti|sinto|consegui|descobri|acordei|t[íi]nha)\b", re.I)
NUM_NA_COPY = re.compile(r"\d")
ASPAS_NA_COPY = re.compile(r"[\"“”']")

# O que a copy deveria fazer NÃO vem de tabela de formato: vem do benchmark que
# a peça está copiando — o `reference_analysis`, escrito olhando a imagem que já
# está rodando. Se a referência é um print de depoimento, a copy fala em 1ª
# pessoa; se é um ranking, o hook tem número; se a arte é texto gigante, a
# headline é curta. Divergir disso é escolha de quem escreve: sai AVISO, não erro.
SINAIS_DA_REFERENCIA = (
    ("voz", re.compile(r"quote|testimonial|review|comment|chat|message|dm\b|"
                       r"screenshot|caption|speech bubble|selfie|first[- ]person",
                       re.I),
     "a referência é fala de alguém — a copy costuma falar em 1ª pessoa"),
    ("numero", re.compile(r"\bnumbers?\b|\bnumeral|\bdigits?\b|\blist\b|listicle|ranking|"
                          r"step \d|\d+\s*(?:steps|reasons|signs)|\bcharts?\b|"
                          r"\bgraphs?\b|\bpercent\w*|\bstatistic\w*|\bscore\b|"
                          r"\brating\b", re.I),
     "a referência mostra número/lista — o hook costuma carregar o dado"),
    ("headline-curta", re.compile(r"text[- ]dominant|large type|big type|"
                                  r"typograph\w+|headline fills|full[- ]width text|"
                                  r"all[- ]text|oversized text|bold statement", re.I),
     "a arte é dominada por texto — headline curta cabe, longa vira texto cortado"),
)
HOOK_CURTO = 45   # quando a headline É o criativo

# Hook sem acento sai sem acento NA ARTE — o gerador escreve o que você mandou.
# No E2E a peça A3 virou "forca sem ir ao chao" em tipografia de 200px.
SEM_ACENTO = {
    "voce": "você", "nao": "não", "forca": "força", "chao": "chão", "pe": "pé",
    "musculo": "músculo", "facil": "fácil", "dificil": "difícil", "ja": "já",
    "tambem": "também", "apos": "após", "ate": "até", "alem": "além",
    "saude": "saúde", "proprio": "próprio", "rapido": "rápido", "minimo": "mínimo",
    "tres": "três", "so": "só", "esta": None, "manha": "manhã", "amanha": "amanhã",
    "energia": None, "sera": "será", "voces": "vocês", "pos": "pós",
}
# Toda arte de referência tem texto ALÉM da headline: botão, bullets, selo. Se o
# prompt não disser o que escrever ali, o modelo copia o da referência — no E2E
# o botão saiu em espanhol e os bullets do concorrente vieram traduzidos.
TEXTO_EXTRA_NA_REF = re.compile(
    r"button|bullet|badge|seal|sticker|label|cta|caption|kicker|sub-?head|"
    r"price|tag|banner|list of", re.I)

HOOK_MAX_PADRAO = 90  # headline que não cabe volta cortada da geração

# os quatro que o gpt-image-2/edit aceita — a referência do plugin
# listava 1024*1536 e o validador recusava, travando a geração
SIZES_OK = {"1024*1024", "1024*1280", "1024*1536", "1080*1920"}

# [A CONFIRMAR] (caixa/acento livre) é marcador documentado de claim sem fonte
# ainda — AVISO, nunca "placeholder de template". PLACEHOLDER ignora esse
# padrão; valor.startswith("[") sozinho NÃO basta pra classificar como erro.
A_CONFIRMAR = re.compile(r"\[\s*a\s+confirmar\s*\]", re.I)
PLACEHOLDER = re.compile(r"\[(?!\s*a\s+confirmar\s*\])[^\]]+\]", re.I)
VAZIO = {"", "…", '"…"', "...", '"..."', "-", "—", "?", "x", "n/a", "na",
         "todo", "tbd", "a fazer", "preencher", "xx", "?" * 2, "???"}
NUMERO = re.compile(
    r"\d+\s?%|\bestudo\b|\bpesquisa\b|\bcientist\w+|\b\d+\s+(?:de|em)\s+\d+\b",
    re.I)
FONTE = re.compile(r"fonte|http|doi|pmc|efsa|issn|\[\s*a\s+confirmar\s*\]", re.I)


def tem_a_confirmar(texto):
    return bool(A_CONFIRMAR.search(texto or ""))


# --- parsing ----------------------------------------------------------------

def chave(rotulo):
    """Rótulo comparável: sem acento, minúsculo, espaço colapsado.

    Brief escrito sem acento ("Angulo", "Posicao na leva") é comum e não é erro
    de conteúdo — antes virava 50 "campo obrigatório ausente" e escondia o que
    de fato estava errado.
    """
    sem_acento = "".join(c for c in unicodedata.normalize("NFKD", rotulo)
                         if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", sem_acento).strip().lower()


BULLET = re.compile(r"^\s*[-*]\s")
#  `**Campo:**`  ou  `**Campo** (nota):`  — os dois estilos do template
ROTULO = re.compile(r"\*\*[^*]*:\*\*|\*\*[^*]+\*\*\s*(?:\([^)]*\))?\s*:")


def _linhas_logicas(texto):
    """Junta continuação de campo multi-linha no bullet que a começou.

    O template pede "2-4 linhas" no texto primário; sem isso a 2ª linha em
    diante era invisível (campo lido como vazio, e copy proibida nas linhas
    seguintes passava batido).
    """
    linhas, dentro_do_bloco = [], False
    for bruta in texto.splitlines():
        if bruta.lstrip().startswith("```"):
            dentro_do_bloco = not dentro_do_bloco
            continue
        if dentro_do_bloco:  # o prompt JSON é parseado separado, não é campo
            continue
        if BULLET.match(bruta):
            linhas.append(bruta.rstrip())
        elif linhas and bruta.strip() and not bruta.lstrip().startswith(("#", "`", "|", ">")):
            linhas[-1] += " " + bruta.strip()
    return linhas


def _segmentos(linha):
    """Quebra `- **A:** x · **B:** y` em campos, sem cortar valor que tem `·`."""
    partes, atual = [], ""
    for pedaco in linha.split("·"):
        if atual and ROTULO.search(pedaco):
            partes.append(atual)
            atual = pedaco
        else:
            atual = f"{atual}·{pedaco}" if atual else pedaco
    if atual:
        partes.append(atual)
    return partes


def parse_brief(texto):
    """-> (campos, prompt). Um rótulo pode aparecer 2x na mesma linha."""
    campos = {}
    for linha in _linhas_logicas(texto):
        for seg in _segmentos(linha):
            pares = re.findall(
                r"\*\*(.+?):?\*\*\s*(?:\([^)]*\))?\s*:?\s*(.*)", seg)
            if not pares:  # sub-bullet sem negrito: "  - Molde usado: 12"
                pares = re.findall(r"^\s*[-*]?\s*([^:*]+?)\s*:\s*(.*)$", seg)
            for rotulo, valor in pares:
                rotulo = re.sub(r"\s*\(.*?\)\s*$", "", rotulo.strip()).strip()
                campos.setdefault(chave(rotulo), valor.strip().strip("·").strip())
    blocos = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", texto, re.S)
    # mais de um bloco: o nosso é o que tem o schema, não o primeiro que aparecer
    nosso = [b for b in blocos if "text_on_image" in b or "reference_analysis" in b]
    return campos, (nosso or blocos or [""])[0]


def faixa_idade(texto_brief):
    """Faixa de idade do público-alvo declarada no brief da oferta."""
    # brief real raramente escreve "faixa etária:" — escreve "feito pra 55–80",
    # "avatar Mulher 50+". Preço tem número parecido, então linha com R$ sai fora.
    contexto = re.compile(r"\bidade\b|faixa et|público-alvo|publico-alvo|avatar|"
                          r"persona|feito (?:pra|para)|mulher", re.I)
    for linha in texto_brief.splitlines():
        if not contexto.search(linha) or re.search(r"R\$|pre[çc]o", linha, re.I):
            continue
        limpa = re.sub(r"\([^)]*\)", " ", linha)  # "(amostra de 12)" não é idade
        faixas = [(int(a), int(b)) for a, b in
                  re.findall(r"\b(\d{2})\s*[-–—a]\s*(\d{2})\b", limpa)
                  if 30 <= int(a) <= 99 and 30 <= int(b) <= 99 and int(a) < int(b)]
        if faixas:
            return (min(a for a, _ in faixas), max(b for _, b in faixas))
        mais = [int(n) for n in re.findall(r"\b(\d{2})\s*\+", limpa) if 30 <= int(n) <= 99]
        if mais:
            return (min(mais), min(mais) + 25)
        soltos = [int(n) for n in re.findall(r"\b(\d{2})\b", limpa) if 30 <= int(n) <= 99]
        if soltos:
            return (min(soltos), max(soltos) + 15 if len(soltos) == 1 else max(soltos))
    return None


# --- checagens --------------------------------------------------------------

def strings(valor, pular=()):
    """Todos os valores string do JSON, exceto as chaves em `pular`."""
    if isinstance(valor, str):
        yield valor
    elif isinstance(valor, dict):
        for k, v in valor.items():
            if k not in pular:
                yield from strings(v, pular)
    elif isinstance(valor, (list, tuple)):
        for v in valor:
            yield from strings(v, pular)


def checa_prompt_json(nome, prompt, campos, ident, pos, idade, base=None,
                      oferta_fisica=False):
    """O prompt é JSON: confere chave por chave. -> lista de erros."""
    E = []
    def e(msg): E.append(f"{nome}: {msg}")

    if not prompt.strip():
        e("prompt de imagem ausente — falta o bloco ```json com o objeto")
        return E
    try:
        p = json.loads(prompt)
    except json.JSONDecodeError as err:
        e(f"prompt não é JSON válido ({err.msg}, linha {err.lineno}) — "
          "o prompt tem que ser o objeto JSON do template")
        return E
    if not isinstance(p, dict):
        e("prompt JSON tem que ser um objeto, não lista")
        return E

    for k in PROMPT_CHAVES:
        if k not in p:
            e(f"prompt sem a chave `{k}`")
    # peça sem pessoa é legítima (objeto, print, texto puro): `"subject": "none"`
    sem_pessoa = str(p.get("subject", "")).strip().lower() in ("none", "sem pessoa", "")
    subject = p.get("subject") if isinstance(p.get("subject"), dict) else {}
    if "subject" in p and not subject and not sem_pessoa:
        e("`subject` tem que ser objeto com os campos do sujeito, ou `\"none\"` "
          "se a peça não tem pessoa")
    if subject:
        for k in SUBJECT_CHAVES:
            if k not in subject:
                e(f"prompt sem `subject.{k}`")
    texto = p.get("text_on_image") if isinstance(p.get("text_on_image"), dict) else {}
    if "text_on_image" in p and not texto:
        e("`text_on_image` tem que ser objeto (headline/placement/treatment)")
    for k in TEXTO_CHAVES:
        if k not in texto:
            e(f"prompt sem `text_on_image.{k}`")
    for k in LISTAS:
        if k in p and not isinstance(p[k], list):
            e(f"`{k}` tem que ser lista de strings")

    for valor in strings(p):
        if valor.strip().lower() in VAZIO:
            e(f"prompt com campo vazio/genérico: {valor[:40]!r} — "
              "todo campo tem que descrever algo de verdade")
        elif PLACEHOLDER.search(valor) or (
                valor.lstrip().startswith("[") and not tem_a_confirmar(valor)):
            e(f"prompt com placeholder não preenchido: {valor[:60]!r}")

    if p.get("id") and str(p["id"]).strip() != ident:
        e(f"`id` do prompt ({p['id']!r}) diferente do ID do brief ({ident})")
    aspect = str(p.get("aspect", "")).strip("` ")
    if aspect and aspect not in SIZES_OK:
        e(f"`aspect` {aspect!r} fora de {sorted(SIZES_OK)}")

    # headline em pt-BR é o único campo de PROSA que pode ter português; os
    # identificadores (formato, id, aspect, arquivo) não são prosa nenhuma
    NAO_E_PROSA = ("headline", "creative_format", "id", "aspect", "reference_file")
    pt = next((PT_NO_PROMPT.search(v) for v in strings(p, pular=NAO_E_PROSA)
               if PT_NO_PROMPT.search(v)), None)
    if pt:
        e(f"prompt não está em inglês: {pt.group(0)!r} "
          "(só `text_on_image.headline` fica em pt-BR)")
    hook = campos.get(chave("Hook / headline"), "").strip('"“” ')
    if hook and texto.get("headline", "").strip('"“” ') != hook:
        e("`text_on_image.headline` tem que ser exatamente o hook da copy")

    for valor in strings(p, pular=("negative",)):
        if FRAGIL_EN.search(valor) or BANIDAS.search(valor):
            e(f"prompt sugere fragilidade fora de `negative`: {valor[:60]!r}")
    negativo = " ".join(strings(p.get("negative", [])))
    for rotulo, padrao in NEGATIVE_MINIMO.items():
        if not re.search(padrao, negativo, re.I):
            e(f"`negative` sem a trava de {rotulo}")

    anos = subject.get("age")
    if sem_pessoa:
        pass  # sem pessoa, sem idade pra conferir
    elif not isinstance(anos, int):
        e(f"`subject.age` tem que ser número inteiro, está {anos!r}")
    elif idade:
        lo, hi = idade
        if not lo <= anos <= hi:
            e(f"`subject.age` {anos} fora do público-alvo do briefing ({lo}–{hi})")

    # a referência tem que ter sido OLHADA: análise preenchida + arquivo em disco
    ref = p.get("reference_analysis") if isinstance(
        p.get("reference_analysis"), dict) else {}
    if "reference_analysis" in p and not ref:
        e("`reference_analysis` tem que ser objeto — analise a imagem de "
          "referência (Read no arquivo) antes de escrever o prompt")
    for k in REF_CHAVES:
        if k not in ref:
            e(f"prompt sem `reference_analysis.{k}` — veio da imagem, não da URL")
    arquivo_ref = str(ref.get("reference_file", "")).strip()
    if arquivo_ref and base is not None:
        caminho = Path(arquivo_ref)
        if not caminho.is_absolute():
            caminho = base / arquivo_ref
        if not caminho.is_file():
            e(f"`reference_analysis.reference_file` não existe em disco: "
              f"{arquivo_ref} — baixe a referência e leia a imagem antes de "
              "escrever o prompt")
    if ref and not p.get("keep_from_reference"):
        e("`keep_from_reference` vazio — analisou a referência e não roubou nada?")

    # depoimento sem asset real é convite pro modelo inventar pessoa: no teste
    # ele assinou "Lúcia, 62 anos, Belo Horizonte, MG" do nada.
    # Formato é nome LIVRE (sai do benchmark) — igualdade com "depoimento"
    # liberava depoimento-ugc / print-de-depoimento / video-depoimento.
    # Contém o marcador = mesma trava de fonte com URL.
    formato = campos.get(chave("Formato do criativo"), "").strip().lower()
    if "depoimento" in formato:
        fonte = campos.get(chave("Fonte da frase"), "")
        if not re.search(r"https?://", fonte):
            e("formato `depoimento` só com depoimento REAL: 'Fonte da frase' tem "
              "que ter a URL do depoimento aprovado. Sem asset real, troque o "
              "formato — o modelo inventa nome, idade e cidade sozinho")

    formato_prompt = str(p.get("creative_format", "")).strip().lower()
    formato_brief = campos.get(chave("Formato do criativo"), "").strip().lower()
    if formato_prompt and formato_brief and formato_prompt != formato_brief:
        e(f"`creative_format` ({formato_prompt!r}) diferente do "
          f"'Formato do criativo' do brief ({formato_brief!r})")
    if "keep_from_previous_ad" in p:
        e("`keep_from_previous_ad` não existe mais: nenhuma peça herda de outra — "
          "cada uma tem formato e referência próprios")
    return E


# --- BOFU: intenção do termo do brief, não substring literal ----------------
# Stopwords mínimas PT (artigo/prep/conectivo). Não é lista da internet —
# só o que costuma sobrar em nome de oferta / frase de garantia.
_BOFU_STOP = frozenset({
    "a", "o", "as", "os", "um", "uma", "uns", "umas",
    "de", "da", "do", "das", "dos", "em", "na", "no", "nas", "nos",
    "por", "para", "pra", "pro", "com", "sem", "sob", "sobre",
    "e", "ou", "que", "se", "ao", "aos", "pela", "pelo", "pelas", "pelos",
    "the", "and", "of", "for", "to", "in", "on",
})


def _norm_bofu(s):
    """Caixa baixa + sem acento (mesmo espírito de `chave`)."""
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.lower()


def _tokens_sig_bofu(texto):
    """Tokens que identificam o termo: dígitos ou palavra ≥3, sem stopword."""
    brutos = re.findall(r"[a-z0-9]+", _norm_bofu(texto))
    return [t for t in brutos
            if t not in _BOFU_STOP and (t.isdigit() or len(t) >= 3)]


def bofu_carrega_termo(termo, texto):
    """A peça carrega a INTENÇÃO do termo do brief (nome/garantia/mecanismo)?

    Critério — por que este e não substring / sinônimo livre:
    - Substring literal da frase inteira ("Faça por 7 dias") só passa com
      copy colada do brief; copywriter real parafraseia.
    - Embedding/sinônimo ("devolvo o dinheiro" ≡ qualquer garantia) é
      opaco, pesado e falso-positivo fácil — fora do escopo deste script.
    - Sobreposição de tokens significativos: normaliza acento/caixa, joga
      fora stopword e palavra curta, e exige presença dos pedaços que
      identificam o termo.

    ponytail: teto da heurística — precisa de min(2, n) tokens
    significativos do termo no texto (1 se o termo só tem 1). Metade ou
    Jaccard pediam 3/6 pra "Cinta Natural — Desafio…" e reprovavam o
    nome parcial legítimo "Cinta Natural" (2 tokens). Duas âncoras
    bastam pra identificar; zero âncora continua ERRO. Não inventa
    sinônimo: "devolvo cada centavo" sozinho NÃO cobre o termo
    "Faça por 7 dias" se faltar 7/dias.
    """
    if not (termo or "").strip():
        return True
    # cola literal (e variante sem acento) continua válida
    if termo.lower() in (texto or "").lower():
        return True
    tn, tx = _norm_bofu(termo), _norm_bofu(texto)
    if tn in tx:
        return True
    sig = _tokens_sig_bofu(termo)
    if not sig:
        return tn.strip() in tx
    no_texto = set(re.findall(r"[a-z0-9]+", tx))
    hits = sum(1 for t in sig if t in no_texto)
    precisa = min(2, len(sig))
    return hits >= precisa


def bofu_falta_termo(rotulo, termo, texto, oferta=None):
    """True = peça de fundo DEVERIA tomar ERRO por este rótulo.

    BOFU documentado: só nome da oferta + garantia. Mecanismo NÃO entra
    no loop do caller — `rotulo`/`oferta` ficam na assinatura por
    compat com os call sites, sem exceção de subconjunto (que afrouxava
    o caso em que a peça carregava o nome e nunca o mecanismo).
    """
    del rotulo, oferta  # assinatura estável; BOFU não usa mais estes args
    if not (termo or "").strip():
        return False
    if bofu_carrega_termo(termo, texto):
        return False
    return True


def checa_brief(nome, campos, prompt, idade, oferta, base=None,
                oferta_fisica=False):
    """-> (erros, avisos) de um único brief."""
    E, W = [], []
    def e(msg): E.append(f"{nome}: {msg}")
    def w(msg): W.append(f"{nome}: {msg}")

    for campo in CAMPOS_OBRIGATORIOS:
        valor = campos.get(chave(campo))
        if valor is None:
            e(f"campo obrigatório ausente: {campo}")
        elif valor.strip('"“” .').lower() in VAZIO:
            e(f"campo em branco: {campo}")
        elif PLACEHOLDER.search(valor) or (
                valor.lstrip().startswith("[") and not tem_a_confirmar(valor)):
            # [A CONFIRMAR] começa com "[" mas é marcador legítimo — não ERRO
            e(f"placeholder do template não substituído em {campo}: {valor[:60]}")
        elif tem_a_confirmar(valor):
            w(f"{campo} depende de prova a confirmar")

    ident = campos.get(chave("ID"), "")
    m = re.match(r"^([A-Z])([1-5])$", ident.strip("` "))
    if not m:
        e(f"ID inválido {ident!r} — use letra do ângulo + posição, ex.: A3")
        return E, W
    letra, pos = m.group(1), int(m.group(2))

    if not campos.get(chave("Posição na leva"), "").startswith(f"{pos}/"):
        e(f"'Posição na leva' não bate com o ID {ident}")
    etapa = campos.get(chave("Etapa do funil"), "").upper()
    if ETAPA_POR_POSICAO[pos] not in etapa:
        e(f"posição {pos} tem que ser {ETAPA_POR_POSICAO[pos]}, está {etapa!r}")
    anterior = campos.get(chave("Continua o"), "").strip("` ")
    if pos == 1:
        if anterior not in VAZIO and anterior.lower() not in {"nenhum", "n/a"}:
            e("peça 1 não continua ninguém — use '—'")
    elif anterior != f"{letra}{pos - 1}":
        e(f"'Continua o' deveria ser {letra}{pos - 1}, está {anterior!r}")
    seguinte = campos.get(chave("Entrega pro"), "").strip("` ")
    if pos < 5:
        if seguinte != f"{letra}{pos + 1}":
            e(f"'Entrega pro' deveria ser {letra}{pos + 1}, está {seguinte!r}")
    else:
        # peça 5 TERMINA a cadeia. Antes `pos < 5` não validava nada na
        # ponta — A5→A6 / pra trás / em branco passavam (falso-passe).
        if seguinte not in {"—", "-"}:
            e(f"'Entrega pro' na peça 5 fecha a cadeia com '—', está {seguinte!r}")

    # loop: peça 1 não fecha (é a primeira), peça 5 não abre (fecha tudo)
    for rotulo, obrigatorio_se in (("Loop que FECHA", pos > 1),
                                   ("Loop que ABRE", pos < 5)):
        valor = campos.get(chave(rotulo))
        if valor is None:
            e(f"campo obrigatório ausente: {rotulo}")
        elif obrigatorio_se and valor.strip('"“” .').lower() in VAZIO:
            e(f"campo em branco: {rotulo} — a peça {pos} precisa dele pra costurar "
              "com a anterior/próxima")
        elif obrigatorio_se and PLACEHOLDER.search(valor):
            e(f"placeholder não substituído em {rotulo}")

    # Por campo: join vira "Hook … sem claim" + "87% …" e o `sem` do hook
    # "negava" o claim do primary (mesmo bug que a rota B já fechou).
    partes_copy = tuple(campos.get(chave(c), "") for c in
                        ("Hook / headline", "Texto primário", "CTA"))
    copy_ad = " ".join(partes_copy)
    # Termo banido NEGADO ("isso não é milagre") é o movimento que compliance
    # quer — só o uso afirmativo trava. Espelha a rota B (finditer + negado).
    ban = next((m for parte in partes_copy
                for m in BANIDAS.finditer(parte)
                if not negado(parte, m.start())), None)
    if ban:
        e(f"linguagem proibida na copy: {ban.group(0)!r}")
    # Mesma lógica pro claim: "não é estudo de 87%" não exige fonte;
    # "87% de melhora" sem fonte continua ERRO.
    claim_afirm = any(
        not negado(parte, m.start())
        for parte in partes_copy
        for m in NUMERO.finditer(parte)
    )
    if claim_afirm and not FONTE.search(
            copy_ad + campos.get(chave("Fonte da frase"), "")):
        e("claim numérico/científico na copy sem fonte nem [A CONFIRMAR]")
    if campos.get(chave("Passou pelo Human Pass?"), "").lower().startswith("n"):
        w("copy ainda não passou pelo Human Pass")
    try:
        _pj = json.loads(prompt) if prompt.strip() else {}
    except json.JSONDecodeError:
        _pj = {}
    checa_copy(e, w, campos, copy_ad, pos, oferta, _pj if isinstance(_pj, dict) else {})

    E += checa_prompt_json(nome, prompt, campos, ident, pos, idade, base,
                           oferta_fisica)
    # oferta digital: produto físico não entra em peça nenhuma
    if not oferta_fisica:
        try:
            p_json = json.loads(prompt) if prompt.strip() else {}
        except json.JSONDecodeError:
            p_json = {}
        for valor in strings(p_json, pular=("negative", "headline",
                                            "reference_analysis")):
            achado = FISICO_EN.search(valor)
            if achado and not negado(valor, achado.start()):
                e(f"produto físico na imagem ({achado.group(0)!r}) numa oferta "
                  "digital — nada de frasco, pote, caixa, cápsula ou embalagem. "
                  "Se a oferta for de suplemento mesmo, rode com --fisico")
                break
        negativo_json = " ".join(strings(p_json.get("negative", [])))
        if not re.search(r"physical product|no bottle|no jar|no box|no packaging|"
                         r"no supplement", negativo_json, re.I):
            e("`negative` sem a trava de produto físico — oferta digital tem que "
              "proibir explicitamente (ex.: 'no physical product, bottle, jar or box')")

    # produto/oferta só no fundo de funil: topo e meio vendem o problema e o
    # mecanismo, não a caixa
    if pos < 5:
        try:
            p_json = json.loads(prompt) if prompt.strip() else {}
        except json.JSONDecodeError:
            p_json = {}
        PRODUTO = re.compile(r"\b(our product|the product|product mock\w*|"
                             r"packshot|box shot|app screen|checkout|price tag|"
                             r"pricing|buy now)\b", re.I)
        for valor in strings(p_json, pular=("negative", "headline",
                                            "reference_analysis")):
            achado = PRODUTO.search(valor)
            if achado and not negado(valor, achado.start()):
                e(f"peça {pos} mostra produto/oferta ({achado.group(0)!r}) "
                  "— produto só na peça 5 (fundo de funil)")
                break

    # BOFU: nome + garantia na peça — por INTENÇÃO (bofu_carrega_termo),
    # não substring literal. Mecanismo NÃO é contrato do BOFU (ads.md:
    # peça 5 sem nome/garantia); ficou de fora de propósito.
    # A condição `and oferta` sumia a trava quando o brief vinha fora do
    # padrão (termos_da_oferta → {}) — checa_termos_brief já recusa brief
    # incompleto; aqui a peça é cobrada sempre que o termo existe.
    if pos == 5:
        corpo_bofu = copy_ad + prompt
        for rotulo in ("nome da oferta", "garantia"):
            termo = (oferta or {}).get(rotulo) or ""
            if bofu_falta_termo(rotulo, termo, corpo_bofu, oferta):
                e(f"peça de fundo de funil sem {rotulo} do briefing: {termo!r}")
    return E, W


def checa_copy(e, w, campos, copy_ad, pos, oferta, prompt_json):
    """Copy do anúncio contra o BENCHMARK que ela está copiando. Só avisos.

    Nada aqui trava: formato é livre, etapa é expectativa, e a referência manda.
    """
    etapa = ETAPA_POR_POSICAO[pos]
    hook = campos.get(chave("Hook / headline"), "").strip('"“” ')
    cta = campos.get(chave("CTA"), "").strip('"“” ')
    formato = campos.get(chave("Formato do criativo"), "").strip().lower()
    ref = prompt_json.get("reference_analysis") if prompt_json else None
    # o benchmark descrito + o nome do formato: os dois dizem o que a peça imita
    benchmark = " ".join(strings(ref)) + " " + formato if isinstance(ref, dict) else formato
    estilo = str((prompt_json or {}).get("style", ""))

    sinais = {nome for nome, padrao, _ in SINAIS_DA_REFERENCIA
              if padrao.search(benchmark)}
    explica = {nome: texto for nome, _, texto in SINAIS_DA_REFERENCIA}

    limite = HOOK_CURTO if "headline-curta" in sinais else HOOK_MAX_PADRAO
    if len(hook) > limite:
        porque = (explica["headline-curta"] if "headline-curta" in sinais
                  else "headline longa volta cortada da geração")
        w(f"hook com {len(hook)} caracteres (cabe ~{limite}) — {porque}")
    for palavra in re.findall(r"\w+", hook.lower()):
        certo = SEM_ACENTO.get(palavra)
        if certo:
            w(f"hook escreve {palavra!r} sem acento — a arte sai literalmente "
              f"assim; era {certo!r}")
            break

    # texto que não é a headline: botão, bullets, selo
    texto_img = (prompt_json or {}).get("text_on_image")
    extra = ""
    if isinstance(texto_img, dict):
        extra = " ".join(str(v) for k, v in texto_img.items() if k != "headline")
    if TEXTO_EXTRA_NA_REF.search(benchmark) and not re.search(
            r"[À-ÿ]|\b(?:quero|saiba|garantia|dias|minutos|comece|veja)\b",
            extra, re.I):
        w("a referência tem texto além da headline (botão, bullets, selo) e o "
          "prompt não diz o que escrever ali — o modelo copia o da referência, "
          "inclusive o idioma e os claims de outra marca")
    negativo = " ".join(strings((prompt_json or {}).get("negative", [])))
    if TEXTO_EXTRA_NA_REF.search(benchmark) and not re.search(
            r"copy(?:ing)? (?:any )?text|translat\w+|reference text|"
            r"english|spanish|other language", negativo, re.I):
        w("`negative` não proíbe copiar/traduzir o texto da referência — foi "
          "assim que um botão em espanhol entrou na leva")

    if "voz" in sinais and not (PRIMEIRA_PESSOA.search(copy_ad)
                                or ASPAS_NA_COPY.search(hook)):
        w(f"{explica['voz']}; o hook atual é de narrador")
    if "numero" in sinais and not NUM_NA_COPY.search(hook):
        w(f"{explica['numero']} — não há número no hook")

    # UGC de verdade fala como gente: estilo do prompt e voz da copy andam junto
    if re.search(r"\bugc\b|selfie|amateur|phone camera|snapshot", estilo, re.I) \
            and not PRIMEIRA_PESSOA.search(copy_ad):
        w("prompt pede estilo UGC/autêntico mas a copy é de narrador — "
          "o anúncio soa montado")

    # expectativa por etapa (sugestão, não lei)
    if etapa in ("TOFU", "MOFU"):
        achado = VENDA.search(copy_ad)
        if achado:
            w(f"sinal de venda ({achado.group(0)!r}) numa peça de {etapa} — "
              "topo e meio costumam vender problema e mecanismo, não a oferta")
        nome_oferta = (oferta or {}).get("nome da oferta", "")
        if nome_oferta and nome_oferta.lower() in copy_ad.lower():
            w(f"copy de {etapa} cita o nome da oferta ({nome_oferta!r})")
        if CTA_ACAO.search(cta):
            w(f"CTA de compra ({cta!r}) numa peça de {etapa}")
    if etapa == "MOFU":
        mecanismo = (oferta or {}).get("mecanismo", "")
        palavras = [x for x in re.findall(r"\w{5,}", mecanismo.lower())
                    if x not in {"unico", "único", "metodo", "método"}]
        if palavras and not any(x in copy_ad.lower() for x in palavras):
            w(f"copy de MOFU não cita o mecanismo do briefing ({mecanismo!r})")
    if etapa == "BOFU":
        corpo = " ".join(campos.get(chave(c), "")
                         for c in ("Hook / headline", "Texto primário"))
        if not VENDA.search(corpo):
            w("peça de fundo de funil sem oferta no hook/texto — nem garantia, "
              "nem prazo, nem vaga")
        if not CTA_ACAO.search(cta):
            w(f"CTA de fundo de funil {cta!r} não pede a ação")


def checa_leva(ids, arquivos=1, pecas=()):
    """Regras que só existem no conjunto: sequência completa e DIVERSIDADE.

    A leva é um ângulo em 5 etapas de funil, cada peça num formato de criativo
    diferente e com referência própria. Cinco variações da mesma imagem viram
    cluster de Entity-ID no Meta e entregam pior — clone não é leva.
    """
    E = []
    if not arquivos:
        return ["nenhum brief `anuncio-*.md` encontrado no diretório"]
    if not ids:
        return []  # os IDs já falharam individualmente
    for letra in sorted({i[0] for i in ids}):
        posicoes = sorted(i[1] for i in ids if i[0] == letra)
        if posicoes != ["1", "2", "3", "4", "5"]:
            E.append(f"leva {letra} incompleta/duplicada: tem {posicoes}, "
                     f"precisa de 1..5 (a sequência só funciona inteira)")
    if len(ids) != len(set(ids)):
        E.append("IDs duplicados entre os briefs")

    for letra in sorted({p["letra"] for p in pecas}):
        leva = [p for p in pecas if p["letra"] == letra]
        def repetidos(campo):
            vistos, repete = {}, {}
            for p in leva:
                valor = (p.get(campo) or "").strip().lower()
                if not valor:
                    continue
                if valor in vistos:
                    repete.setdefault(valor, [vistos[valor]]).append(p["id"])
                else:
                    vistos[valor] = p["id"]
            return repete

        for campo, rotulo in (("formato", "formato de criativo"),
                              ("referencia", "imagem de referência"),
                              ("hook", "hook"),
                              # copy clonada é o mesmo problema do clone visual:
                              # muda a imagem, repete a frase, o Meta agrupa
                              ("texto", "texto primário"),
                              # clone visual: mesma pessoa/cor/estilo nas 5 peças
                              # era o furo — passava por "diverso" só porque o
                              # formato mudava
                              ("sujeito", "sujeito da imagem"),
                              ("paleta", "paleta"),
                              ("estilo", "estilo visual")):
            for valor, quais in repetidos(campo).items():
                E.append(f"leva {letra}: {', '.join(quais)} repetem o mesmo {rotulo} "
                         f"({valor[:40]!r}) — cada peça tem que ser diferente da outra")
        ctas = {(p.get("cta") or "").strip().lower() for p in leva if p.get("cta")}
        if len(leva) > 1 and len(ctas) == 1:
            E.append(f"leva {letra}: os 5 criativos usam o mesmo CTA ({ctas.pop()!r}) "
                     "— topo convida a descobrir, fundo pede a ação")
        angulos = {(p.get("angulo") or "").strip().lower() for p in leva if p.get("angulo")}
        if len(angulos) > 1:
            E.append(f"leva {letra}: ângulos diferentes na mesma leva ({sorted(angulos)}) "
                     "— uma leva é UM ângulo em 5 etapas de funil")
    return E


# --- entrada ----------------------------------------------------------------

def le(caminho):
    """Texto do arquivo, ou None se não for texto legível (com log)."""
    try:
        return caminho.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError) as err:
        print(json.dumps({"svc": "offer-copy/ads_validate", "msg": "arquivo ilegivel",
                          "arquivo": str(caminho), "err": f"{type(err).__name__}: {err}"},
                         ensure_ascii=False), file=sys.stderr, flush=True)
        return None


def briefs_da_oferta(ads_dir):
    """Candidatos *brief*.md nos pais de ads_dir (ordem estável, sem duplicata).

    Oferta com vários ângulos grava `oferta-[produto]-[angulo]-brief.md` em
    briefing/ — mais de um é ambiguidade real, não "pegue o primeiro".
    """
    # resolve: Path('.').parent é '.' — sem isso o brief da oferta nunca sobe
    base = Path(ads_dir).resolve()
    out, vistos = [], set()
    for pai in (base.parent, base.parent.parent):
        for p in sorted(pai.glob("*brief*.md")) + sorted(pai.glob("docs/*brief*.md")):
            if not p.is_file():
                continue
            chave = p.resolve()
            if chave in vistos:
                continue
            vistos.add(chave)
            out.append(p)
    return out


def acha_brief_oferta(ads_dir, explicito):
    """Resolve o brief da oferta.

    - --brief explícito → Path
    - 1 candidato → Path
    - 0 candidatos → None
    - >1 candidatos → lista (ambiguidade; main NÃO escolhe no escuro)
    """
    if explicito:
        return Path(explicito)
    cands = briefs_da_oferta(ads_dir)
    if len(cands) == 1:
        return cands[0]
    if not cands:
        return None
    # lista = ambiguidade real (mesmo tratamento do plano-criativos*.md)
    return cands


# --- rota B (SVG): plano-criativos + gen/prod, sem anuncio-*.md ---------------
# A rota A (wavespeed) exige um anuncio-<ID>.md por peça. A rota que produziu
# criativo de verdade no dia a dia é outra: matriz em plano-criativos*.md + arte
# em gen/prod/ + copy em copy-anuncios.md. Mesmas regras de linguagem/claim/BOFU;
# o que muda é de onde vêm ID, hook e primary.
#
# Nome do plano: a convenção documentada grava `plano-criativos-[produto].md`
# (sufixo do produto). Aceitar o glob; se houver mais de um, ambiguidade = ERRO.


def planos_criativos(ads_dir):
    """Arquivos `plano-criativos*.md` no diretório da leva (com ou sem sufixo)."""
    ads_dir = Path(ads_dir)
    return sorted(p for p in ads_dir.glob("plano-criativos*.md") if p.is_file())

# heading markdown (também usado em termos_da_oferta mais abaixo)
HEADING_MD = re.compile(r"^\s{0,3}#{1,6}\s+(.*\S)\s*$")

# letra(s)+número: A1, B2, CAR1, UGC3 — prefixo multi-letra é válido
ID_ROTA_B = re.compile(r"^[A-Za-z]+\d+$")

# sinônimos de coluna da matriz (chave normalizada → campo interno)
# ordem importa: "formato do criativo" antes de "formato" (proporção)
_COL_SINONIMOS = (
    ("id", ("id",)),
    # Ref da trava 1 — um arquivo em refs/ por peça (rota B). Sem isso a
    # escolha humana vira só "Estrutura" e a direção de arte se inventa igual.
    ("ref", ("ref", "referencia")),
    ("funil", ("funil", "etapa", "etapa do funil")),
    ("ang", ("ang", "angulo")),
    # "estrutura" / "formato do criativo" = layout da peça (Entity-ID)
    ("estrutura", ("estrutura", "estrutura do criativo", "formato do criativo")),
    ("formato", ("formato", "proporcao")),
    ("hook", ("hook", "headline", "hook na arte", "hook / headline")),
    ("primary", ("primary", "primary text", "primary text (resumo)",
                 "texto primario", "texto primário")),
    ("cta", ("cta",)),
)


def _celula(bruta):
    return re.sub(r"\*+", "", (bruta or "")).strip()


def _mapa_colunas(headers):
    """Casa cabeçalho da tabela com campo interno, por nome normalizado."""
    mapa = {}
    for i, h in enumerate(headers):
        hk = chave(h)
        if not hk:
            continue
        for campo, sins in _COL_SINONIMOS:
            if campo in mapa:
                continue
            for s in sins:
                sk = chave(s)
                if hk == sk or hk.startswith(sk + " ") or sk in hk:
                    # "formato" sozinho não rouba "formato do criativo"
                    if campo == "formato" and "criativo" in hk:
                        continue
                    mapa[campo] = i
                    break
    return mapa


def parse_matriz(texto):
    """Lê a tabela sob `## Matriz` → lista de dicts (id, funil, estrutura, …).

    Colunas variam entre ofertas: casa por nome normalizado (sem acento,
    case-insensitive) e sinônimos. Zero linhas se a seção/tabela não existir.
    """
    if not texto:
        return []
    linhas = texto.splitlines()
    inicio = None
    for i, linha in enumerate(linhas):
        h = HEADING_MD.match(linha)
        if h and chave(h.group(1)) == "matriz":
            inicio = i + 1
            break
    if inicio is None:
        return []

    # próxima tabela markdown após o heading; para no próximo ## 
    tabela = []
    for linha in linhas[inicio:]:
        if HEADING_MD.match(linha):
            break
        if linha.strip().startswith("|"):
            tabela.append(linha.rstrip())
    if len(tabela) < 2:
        return []

    def cells(row):
        # corta | das pontas e split; ignora linha-separador |---|
        partes = [c.strip() for c in row.strip().strip("|").split("|")]
        return partes

    headers = cells(tabela[0])
    if all(re.match(r"^[\s:-]+$", c or "") for c in headers):
        return []
    # pula separador se for a 2ª linha
    corpo = tabela[1:]
    if corpo and all(re.match(r"^[\s:-]+$", c or "") for c in cells(corpo[0])):
        corpo = corpo[1:]
    col = _mapa_colunas(headers)
    if "id" not in col:
        return []

    pecas = []
    for row in corpo:
        cs = cells(row)
        if not any(cs):
            continue
        def get(campo):
            i = col.get(campo)
            if i is None or i >= len(cs):
                return ""
            return _celula(cs[i])
        pecas.append({
            "id": get("id"),
            "ref": get("ref"),
            "funil": get("funil"),
            "ang": get("ang"),
            "estrutura": get("estrutura"),
            "formato": get("formato"),
            "hook": get("hook"),
            "primary": get("primary"),
            "cta": get("cta"),
        })
    return pecas


def secoes_copy(texto):
    """IDs que abrem seção em copy-anuncios.md (`## A1 — título`)."""
    if not texto:
        return set()
    return {m.group(1).upper() for m in
            re.finditer(r"^##\s+([A-Za-z]+\d+)\b", texto, re.M)}


def _corpo_secao_copy(secao):
    """Texto da seção sem a linha do heading. Vazio/whitespace = sem copy.

    Heading sozinho (`## A1`) satisfazia a checagem de presença e a leva
    saía OK sem uma linha escrita — falso-passe caro (gera imagem sem copy).
    """
    if not secao:
        return ""
    linhas = secao.splitlines()
    if not linhas:
        return ""
    return "\n".join(linhas[1:]).strip()


def _arte_da_peca(ads_dir, ident):
    """Caminhos de PNG em gen/prod. Carrossel: pasta com ≥2 slides."""
    prod = Path(ads_dir) / "gen" / "prod"
    if re.match(r"^CAR\d+$", ident, re.I):
        pasta = prod / ident.lower()
        if pasta.is_dir():
            slides = sorted(pasta.glob("slide-*.png"))
            if len(slides) >= 2:
                return slides
        return []
    return sorted(prod.glob(f"{ident}-*.png"))


def _svg_da_peca(ads_dir, ident):
    """Fonte editável em gen/svg — aviso se faltar, não trava."""
    svg = Path(ads_dir) / "gen" / "svg"
    if re.match(r"^CAR\d+$", ident, re.I):
        pasta = svg / ident.lower()
        if pasta.is_dir() and list(pasta.glob("*.svg")):
            return True
        return bool(list(svg.glob(f"{ident}-*.svg")))
    return bool(list(svg.glob(f"{ident}-*.svg")))


def _svgs_da_peca(ads_dir, ident):
    """Lista de caminhos SVG da peça (carrossel: pasta; estático: glob)."""
    svg = Path(ads_dir) / "gen" / "svg"
    if re.match(r"^CAR\d+$", ident, re.I):
        pasta = svg / ident.lower()
        if pasta.is_dir():
            encontrados = sorted(pasta.glob("*.svg"))
            if encontrados:
                return encontrados
        return sorted(svg.glob(f"{ident}-*.svg"))
    return sorted(svg.glob(f"{ident}-*.svg"))


# Regex de stdlib de propósito — SVG montado à mão quebra XML estrito e o
# validador não pode cair por causa disso (pior que o problema que mede).
_RE_FONT_FAMILY = re.compile(
    r"""font-family\s*=\s*["']([^"']+)["']""", re.I)
_RE_COR_HEX = re.compile(r"#([0-9a-fA-F]{6})\b")


def _norm_ref_arquivo(ref_val):
    """Nome comparável da Ref: basename lower, pra `A1.jpg` == `refs/A1.jpg`."""
    if not ref_val:
        return ""
    return Path(str(ref_val).strip()).name.lower()


def _caminho_ref(ads_dir, ref_val):
    """Onde a Ref está (ou deveria estar) em disco.

    Aceita `A1.jpg` ou `refs/A1.jpg`. Em refs/ a busca é case-insensitive —
    Linux diferencia A1.jpg de a1.jpg e o operador grava o nome da trava 1
    como veio; o gate não pode reprovar por capitalização.
    """
    raw = str(ref_val or "").strip()
    if not raw:
        return None
    direto = Path(ads_dir) / raw
    if direto.is_file():
        return direto
    nome = Path(raw).name
    if not nome:
        return None
    refs_dir = Path(ads_dir) / "refs"
    candidato = refs_dir / nome
    if candidato.is_file():
        return candidato
    if refs_dir.is_dir():
        alvo = nome.lower()
        for p in refs_dir.iterdir():
            if p.is_file() and p.name.lower() == alvo:
                return p
    # caminho esperado (pra mensagem de erro); não existe ainda
    return refs_dir / nome


def _extrai_tipografia_cores_svg(texto):
    """font-family e #rrggbb via regex — sem parser XML."""
    familias = []
    for m in _RE_FONT_FAMILY.finditer(texto or ""):
        fam = m.group(1).strip()
        # CSS permite lista: "Georgia, serif" → fica a primeira declaração
        fam = fam.split(",")[0].strip().strip("'\"")
        if fam:
            familias.append(fam)
    cores = [("#" + m.group(1).lower()) for m in _RE_COR_HEX.finditer(texto or "")]
    return familias, cores


def _retrato_leva_svg(ads_dir, ids):
    """Lê gen/svg/** por peça e devolve (texto_quadro|None, avisos).

    Conta por peça (CAR1 = 1), não por slide. Sem SVG nenhum → sem quadro e
    sem aviso de colapso (a leva ainda não tem arte editável).

    ponytail: teto heurístico de colapso — 1 família em 100% das peças com
    tipografia detectada, ou mesma cor em ≥80% (mín. 2). É AVISO, nunca
    ERRO: medida de string, não de pixel; falso-ERRO de direção de arte
    ensina o operador a contornar o gate.
    """
    ads_dir = Path(ads_dir)
    # peça → sets de família/cor
    por_peca_fam = {}
    por_peca_cor = {}
    algum_svg = False
    for ident in ids:
        paths = _svgs_da_peca(ads_dir, ident)
        if not paths:
            continue
        algum_svg = True
        fams, cores = set(), set()
        for p in paths:
            try:
                txt = p.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            f, c = _extrai_tipografia_cores_svg(txt)
            fams.update(f)
            cores.update(c)
        if fams:
            por_peca_fam[ident] = fams
        if cores:
            por_peca_cor[ident] = cores
    if not algum_svg:
        return None, []

    # contagem: em quantas peças cada valor aparece
    cont_fam, cont_cor = {}, {}
    for fams in por_peca_fam.values():
        for f in fams:
            cont_fam[f] = cont_fam.get(f, 0) + 1
    for cores in por_peca_cor.values():
        for c in cores:
            cont_cor[c] = cont_cor.get(c, 0) + 1

    n_pecas_com_svg = len({i for i in ids if _svgs_da_peca(ads_dir, i)})
    linhas = ["--- retrato da leva (SVG · string, não pixel) ---"]
    if cont_fam:
        linhas.append("famílias tipográficas (peças):")
        for fam, n in sorted(cont_fam.items(), key=lambda x: (-x[1], x[0])):
            linhas.append(f"  {fam}: {n}/{n_pecas_com_svg}")
    else:
        linhas.append("famílias tipográficas: (nenhuma font-family= nos SVGs)")
    if cont_cor:
        # top cores pra não spit de hex único
        top = sorted(cont_cor.items(), key=lambda x: (-x[1], x[0]))[:8]
        linhas.append("cores #rrggbb mais comuns (peças):")
        for cor, n in top:
            linhas.append(f"  {cor}: {n}/{n_pecas_com_svg}")
    else:
        linhas.append("cores: (nenhum #rrggbb nos SVGs)")
    linhas.append("--- fim do retrato ---")
    quadro = "\n".join(linhas)

    avisos = []
    n_com_fam = len(por_peca_fam)
    if n_com_fam >= 2 and cont_fam:
        # uma única família presente em TODAS as peças que têm tipografia
        if len(cont_fam) == 1:
            fam = next(iter(cont_fam))
            if cont_fam[fam] == n_com_fam:
                avisos.append(
                    f"retrato da leva: uma única família tipográfica "
                    f"({fam!r}) em {n_com_fam}/{n_com_fam} peças com SVG — "
                    f"cor/fonte deveriam sair da referência DE CADA peça")
        else:
            # também: uma família que cobre 100% mesmo havendo outras
            for fam, n in cont_fam.items():
                if n == n_com_fam and n_com_fam >= 2:
                    avisos.append(
                        f"retrato da leva: família {fam!r} presente em "
                        f"TODAS as {n_com_fam} peças com SVG — eixo "
                        f"tipográfico colapsou")
                    break

    n_com_cor = len(por_peca_cor)
    if n_com_cor >= 2 and cont_cor:
        # ponytail: "quase todas" = todas (n=2) ou n-1 (n≥3). Heurística
        # de string — AVISO, nunca ERRO.
        limiar = n_com_cor if n_com_cor <= 2 else n_com_cor - 1
        for cor, n in sorted(cont_cor.items(), key=lambda x: -x[1]):
            if n >= limiar:
                avisos.append(
                    f"retrato da leva: cor {cor} em {n}/{n_com_cor} "
                    f"peças com SVG — paleta parece compartilhada pela "
                    f"leva, não lida da referência de cada peça")
                break

    return quadro, avisos


def checa_rota_b(ads_dir, idade, oferta, plano_path=None):
    """Valida leva SVG (plano + arte + copy). → (erros, avisos, n_pecas).

    Reusa BANIDAS/NUMERO/FONTE/termos da oferta. Não reimplementa motor de regras.
    idade fica aceito por simetria com a rota A (hook da matriz não tem subject.age).
    plano_path: se None, resolve `plano-criativos*.md` no ads_dir (1 só; >1 = ERRO).
    """
    del idade  # rota B não confere age no prompt — não tem prompt JSON
    ads_dir = Path(ads_dir)
    E, W = [], []
    if plano_path is None:
        planos = planos_criativos(ads_dir)
        if len(planos) > 1:
            nomes = ", ".join(p.name for p in planos)
            return ([f"mais de um plano-criativos*.md — ambiguidade real, "
                     f"não escolho no escuro. Candidatos: {nomes}. "
                     f"Deixe só um no diretório"], W, 0)
        if not planos:
            return (["plano-criativos*.md ilegível ou ausente — rota B precisa "
                     "da matriz em `plano-criativos.md` ou "
                     "`plano-criativos-[produto].md`"], W, 0)
        plano_path = planos[0]
    else:
        plano_path = Path(plano_path)
    plano = le(plano_path)
    if plano is None:
        return ([f"{plano_path.name} ilegível ou ausente — rota B precisa da "
                 "matriz em `plano-criativos*.md`"], W, 0)

    if not re.search(r"^\s{0,3}#{1,6}\s+Matriz\b", plano, re.I | re.M):
        return ([f"## Matriz ausente em {plano_path.name} — sem ela não há "
                 "peças pra validar na rota B"], W, 0)

    pecas = parse_matriz(plano)
    if not pecas:
        return (["## Matriz ilegível ou com zero linhas de peça — confira a "
                 "tabela markdown (coluna ID)"], W, 0)

    # Contrato da rota B: copy-anuncios.md + seção por ID são bloqueantes.
    # Antes era AVISO e o gate "OK" numa leva inteira sem copy escrita.
    copy_path = ads_dir / "copy-anuncios.md"
    copy_txt = le(copy_path) if copy_path.is_file() else None
    if not copy_path.is_file():
        E.append("falta copy-anuncios.md — copy completa por ID é obrigatória "
                 "na rota B (heading `## <ID>` por peça)")
    ids_copy = secoes_copy(copy_txt or "")

    # analise-referencias.md: o que a rota A guarda em reference_analysis.
    # Sem isso a Ref da matriz é só um nome de arquivo e a direção de arte
    # se inventa — bug que achatou uma leva inteira (1 fonte, 3 cores).
    analise_path = ads_dir / "analise-referencias.md"
    analise_txt = le(analise_path) if analise_path.is_file() else None
    if not analise_path.is_file():
        E.append("falta analise-referencias.md — uma seção por ID com a "
                 "análise da referência (layout, paleta, tipografia) é "
                 "obrigatória na rota B")
    ids_analise = secoes_copy(analise_txt or "")

    if not (ads_dir / "meta-ads-copy-sheet.csv").is_file():
        W.append("falta meta-ads-copy-sheet.csv — planilha de subida (aviso)")

    vistos = {}
    estruturas = {}
    refs_usadas = {}  # basename normalizado → [ids]
    tem_bofu = False
    validas = 0

    for p in pecas:
        ident = (p.get("id") or "").strip()
        if not ident:
            E.append("matriz: linha com ID vazio")
            continue
        if not ID_ROTA_B.match(ident):
            E.append(f"{ident}: ID inválido — use letra(s)+número "
                     f"(ex.: A3, B1, CAR1, U1)")
            continue
        if ident in vistos:
            E.append(f"{ident}: ID duplicado na matriz")
            continue
        vistos[ident] = p
        validas += 1

        # Funil tem que ser vocabulário conhecido — vazio/typo antes pulava
        # BOFU sem erro e a leva inteira saía OK só com AVISO "sem BOFU".
        funil_lido = (p.get("funil") or "").strip()
        funil = funil_lido.upper()
        if funil not in FUNIL_CONHECIDO:
            E.append(f"{ident}: Funil {funil_lido!r} fora do vocabulário "
                     f"(use TOFU, MOFU ou BOFU)")
        if funil == "BOFU":
            tem_bofu = True

        # Ref: a escolha da trava 1 tem que chegar viva até o SVG.
        # Carrossel = UMA peça = UMA Ref (não uma por slide).
        ref_val = (p.get("ref") or "").strip()
        if not ref_val or chave(ref_val) in VAZIO or ref_val in VAZIO:
            E.append(f"{ident}: sem Ref na matriz — cada peça precisa do "
                     f"arquivo em refs/ escolhido na trava 1 "
                     f"(coluna Ref / Referência)")
        else:
            ref_key = _norm_ref_arquivo(ref_val)
            refs_usadas.setdefault(ref_key, []).append(ident)
            caminho_ref = _caminho_ref(ads_dir, ref_val)
            if caminho_ref is None or not caminho_ref.is_file():
                E.append(f"{ident}: Ref {ref_val!r} não existe em refs/ "
                         f"(espere refs/{ref_key} — baixe a referência "
                         f"antes de montar o SVG)")

        if not _arte_da_peca(ads_dir, ident):
            if re.match(r"^CAR\d+$", ident, re.I):
                E.append(f"{ident}: sem arte — espere "
                         f"gen/prod/{ident.lower()}/slide-*.png (≥2 slides)")
            else:
                E.append(f"{ident}: sem arte — espere gen/prod/{ident}-*.png")

        if not _svg_da_peca(ads_dir, ident):
            W.append(f"{ident}: falta fonte SVG em gen/svg/ "
                     f"(editável; aviso, não trava)")

        # Matriz só carrega resumo do primary — a copy COMPLETA mora na seção
        # de copy-anuncios.md. Compliance (banidas/claim) e BOFU têm que rodar
        # no corpo inteiro; senão termo banido no texto longo passa o gate.
        secao_copy = ""
        if copy_path.is_file() and ident.upper() not in ids_copy:
            E.append(f"{ident}: sem seção em copy-anuncios.md "
                     f"(espere heading `## {ident}`)")
        elif copy_txt and ident.upper() in ids_copy:
            m_sec = re.search(
                rf"^##\s+{re.escape(ident)}\b.*?(?=^##\s|\Z)",
                copy_txt, re.I | re.M | re.S)
            if m_sec:
                secao_copy = m_sec.group(0)
            # heading sozinho não é copy — a leva não pode passar "OK"
            if not _corpo_secao_copy(secao_copy):
                E.append(f"{ident}: seção em copy-anuncios.md sem corpo "
                         f"(só heading `## {ident}` — escreva a copy)")

        # Mesma regra de "seção com corpo real" pra analise-referencias.md
        if analise_path.is_file() and ident.upper() not in ids_analise:
            E.append(f"{ident}: sem seção em analise-referencias.md "
                     f"(espere heading `## {ident}` com layout/paleta/"
                     f"tipografia da referência)")
        elif analise_txt and ident.upper() in ids_analise:
            m_an = re.search(
                rf"^##\s+{re.escape(ident)}\b.*?(?=^##\s|\Z)",
                analise_txt, re.I | re.M | re.S)
            secao_an = m_an.group(0) if m_an else ""
            if not _corpo_secao_copy(secao_an):
                E.append(f"{ident}: seção em analise-referencias.md sem corpo "
                         f"(só heading `## {ident}` — anote o que leu na "
                         f"referência)")

        hook = p.get("hook") or ""
        primary = p.get("primary") or ""
        cta = p.get("cta") or ""
        # Por campo: join virava "Hook … sem claim" + "87% …" e o `sem`
        # do hook "negava" o claim do primary (falso negativo).
        partes_copy = (hook, primary, cta, secao_copy)
        copy_ad = " ".join(partes_copy)

        # Termo banido NEGADO ("isso não é milagre") é o movimento que
        # compliance quer — só o uso afirmativo trava. finditer: se a 1ª
        # menção for negada e a 2ª não, ainda pega o erro.
        ban = None
        for parte in partes_copy:
            ban = next((m for m in BANIDAS.finditer(parte)
                        if not negado(parte, m.start())), None)
            if ban:
                break
        if ban:
            E.append(f"{ident}: linguagem proibida na copy: {ban.group(0)!r}")
        # Mesma lógica pro claim: "não é estudo de 87%" não exige fonte;
        # "87% de melhora" sem fonte continua ERRO.
        claim_afirm = any(
            not negado(parte, m.start())
            for parte in partes_copy
            for m in NUMERO.finditer(parte)
        )
        if claim_afirm and not FONTE.search(copy_ad):
            E.append(f"{ident}: claim numérico/científico na copy sem fonte "
                     "nem [A CONFIRMAR]")

        # BOFU carrega nome + garantia por INTENÇÃO — mesma exigência da
        # peça 5 da rota A. Mecanismo fora (não é contrato do BOFU).
        # Não depende de `oferta` truthy: brief fora do padrão vira ERRO em
        # checa_termos_brief; com termos presentes, a peça é cobrada sempre.
        if funil == "BOFU":
            for rotulo in ("nome da oferta", "garantia"):
                termo = (oferta or {}).get(rotulo) or ""
                if bofu_falta_termo(rotulo, termo, copy_ad, oferta):
                    E.append(f"{ident}: peça de fundo de funil sem {rotulo} "
                             f"do briefing: {termo!r}")

        est = chave(p.get("estrutura") or "")
        if est:
            estruturas.setdefault(est, []).append(ident)

    # Ref repetida: o erro real é a seleção da trava 1 ter menos referências
    # do que peças — não "string duplicada" genérico.
    for ref_key, quais in refs_usadas.items():
        if len(quais) < 2:
            continue
        E.append(
            f"Ref {ref_key!r} repetida em {', '.join(quais)} — a seleção "
            f"da trava 1 voltou com menos referências do que peças na leva; "
            f"cada peça precisa de uma Ref própria (carrossel = 1 Ref, não "
            f"uma por slide)")

    # clone de estrutura = cluster de Entity-ID no Meta
    # ponytail: dois carrosséis com o mesmo rótulo genérico ("Carrossel 5 slides")
    # são narrativas diferentes, não clone estático — não travam
    for est, quais in estruturas.items():
        if len(quais) < 2:
            continue
        if "carrossel" in est and all(re.match(r"^CAR\d+$", q, re.I) for q in quais):
            continue
        E.append(f"estrutura repetida ({est!r}) em {', '.join(quais)} — "
                 "cada peça precisa de Estrutura distinta (Entity-ID no Meta)")

    if not tem_bofu:
        W.append("leva sem nenhuma peça BOFU — fundo de funil costuma fechar a "
                 "oferta (aviso)")

    # Retrato da leva: imprime quadro + AVISO se eixo colapsa. Nunca ERRO.
    quadro, avisos_retrato = _retrato_leva_svg(ads_dir, list(vistos.keys()))
    if quadro:
        print(quadro)
    W.extend(avisos_retrato)

    return E, W, validas


# Onde cada termo mora no offer-brief-template. A busca por rótulo solto lia o
# `**Nome:**` da seção Produto como nome da OFERTA (é o nome do produto), e não
# achava garantia nem mecanismo, que moram sob rótulos com outro nome
# ("Texto (1–2 frases, humano)", "Nome chiclete").
SECOES_DA_OFERTA = {
    # rótulo dentro da seção tem que ser ESPECÍFICO: um `**Nome:**` solto embaixo
    # de `## Mecanismo único` não é o nome do mecanismo (era assim que o
    # "Sobrenome/Nome" da regressão antiga voltava a passar)
    "nome da oferta": (r"nome da oferta|oferta e categoria",
                       r"nome comercial(?:\s+da\s+oferta)?|nome da oferta"),
    "garantia": (r"garantia", r"texto|frase|promessa|garantia"),
    "mecanismo": (r"mecanismo(?:\s+da\s+solu[çc][ãa]o)?|ums",
                  r"nome chiclete|mecanismo"),
}

# Onde o humano corrige o brief quando termos_da_oferta devolve {}. Não inventar
# outro formato — é o template. Heading + rótulo exatos pra mensagem ser
# acionável sem o validador "adivinhar" prosa/blockquote.
TEMPLATE_BRIEF_OFERTA = "skills/offer-research/assets/offer-brief-template.md"
TERMOS_BRIEF_COMO_CORRIGIR = {
    # termo → (heading do template, rótulo com valor, severidade)
    "nome da oferta": (
        "### Nome da oferta",
        "- **Nome comercial da oferta (não só do produto):**",
        "erro",
    ),
    "garantia": (
        "### Garantia (risk reversal)",
        "- **Texto (1–2 frases, humano):**",
        "erro",
    ),
    "mecanismo": (
        "### Mecanismo da solução (UMS)",
        "- **Nome chiclete:**",
        "aviso",
    ),
}


# No campo Forma/dose declarado, curso/vídeo/desafio SÃO a forma do produto
# digital. No brief inteiro esses termos não contam (VSL de creatina cita o
# veículo e caía como digital por engano — por isso DIGITAL_BRIEF é mais
# restrito). Aqui o humano JÁ disse a forma.
DIGITAL_FORMA = re.compile(
    r"\b(curso|v[ií]deos?|desafio|programa|aulas?|mentoria|treinamento|"
    r"comunidade|protocolo\s+online|pdf|e-?book|download)\b", re.I)


def forma_dose_do_brief(texto):
    """Valor de `- **Forma / dose:**` (vizinhos do template) se preenchido.

    Olha `### Produto` primeiro; se não achar, rótulo solto no arquivo.
    String vazia = brief não declara — aí o caller cai no fallback de keyword.
    """
    if not texto:
        return ""
    rotulo = re.compile(
        r"^[-*\s]*\**\s*(Forma\s*/\s*dose(?:\s*/\s*formato)?|Forma|Dose|"
        r"Formato)\s*\**\s*:?\s*(.*)$", re.I)

    def util(bruto):
        v = (bruto or "").strip().strip('"“”')
        if not v or v.strip('"“” .').lower() in VAZIO:
            return ""
        return v

    linhas = texto.splitlines()
    em_produto = False
    for linha in linhas:
        h = HEADING_MD.match(linha)
        if h:
            t = chave(h.group(1))
            em_produto = t == "produto" or t.startswith("produto ")
            continue
        if not em_produto:
            continue
        m = rotulo.match(linha)
        if m:
            v = util(m.group(2))
            if v:
                return v
    m = re.search(
        r"^[-*\s]*\**\s*Forma\s*/\s*dose(?:\s*/\s*formato)?\s*\**\s*:?\s*(.+)$",
        texto, re.I | re.M)
    if m:
        return util(m.group(1))
    return ""


def natureza_oferta(texto, forcar_fisico=False):
    """True = oferta física (produto pode na imagem). False = digital.

    Ordem: forçar (--fisico) → campo `Forma / dose` do template → contagem de
    keyword no brief inteiro (fallback pra brief que não declara).
    """
    if forcar_fisico:
        return True
    forma = forma_dose_do_brief(texto or "")
    if forma:
        fisico = len(FISICO_BRIEF.findall(forma))
        digital = (len(DIGITAL_BRIEF.findall(forma))
                   + len(DIGITAL_FORMA.findall(forma)))
        # campo preenchido com algo reconhecível decide; se nada casou, cai
        # pro brief inteiro (não inventar digital só porque o rótulo existe)
        if fisico or digital:
            return fisico > digital
    fisico = len(FISICO_BRIEF.findall(texto or ""))
    digital = len(DIGITAL_BRIEF.findall(texto or ""))
    return fisico > digital


def checa_termos_brief(oferta):
    """Cobra o padrão do template: nome + garantia = ERRO se faltar; mecanismo = AVISO.

    Por quê: se `termos_da_oferta` devolve `{}` (brief em prosa/blockquote/heading
    inventado), a checagem de BOFU não tem o que comparar e antes sumia em silêncio
    (`if pos == 5 and oferta`). Brief fora do padrão tem que FALHAR aqui — o caminho
    é corrigir o brief, não afrouxar o parser.
    """
    E, W = [], []
    oferta = oferta or {}
    for termo, (heading, rotulo, sev) in TERMOS_BRIEF_COMO_CORRIGIR.items():
        if oferta.get(termo):
            continue
        msg = (f"brief da oferta sem `{termo}` no formato do template — "
               f"precisa de heading `{heading}` com rótulo `{rotulo} …`. "
               f"Template: {TEMPLATE_BRIEF_OFERTA}")
        if sev == "erro":
            E.append(msg)
        else:
            W.append(msg)
    return E, W


def _valor_util(bruto):
    valor = re.sub(r"\s*\(.*?\)", "", bruto).strip(" *_`.:;—-\"“”")
    # não cortar no travessão: nome real usa ("Desafio 21 Dias — Pilates na Parede")
    valor = valor.split("·")[0].strip()
    # rótulo e valor às vezes vêm colados com a frase inteira do brief
    # ("Garantia: 180 dias, money-back. \"Faça o protocolo…\"") — fica a 1ª frase
    if len(valor) >= 60:
        valor = re.split(r"(?<=\.)\s|\.\*\*|\.\s*\"", valor)[0].strip(" *_`.:;—-\"“”")
    return valor if 3 < len(valor) < 60 and not PLACEHOLDER.search(valor) else ""


def termos_da_oferta(texto):
    """Nome da oferta + garantia + mecanismo, pra exigir na peça 5.

    Dois caminhos, nessa ordem:
    1. seção do template (`### Nome da oferta` → primeiro rótulo com valor);
    2. rótulo solto no texto (`- **Garantia:** 90 dias`), pra brief escrito à mão.

    O caminho 1 existe porque o template guarda os três sob rótulos que não se
    chamam como a coisa — e o `**Nome:**` que aparece primeiro é o do produto.
    """
    linhas = texto.splitlines()
    secao, por_secao = None, {}
    for linha in linhas:
        h = HEADING_MD.match(linha)
        if h:
            secao = None
            for termo, (padrao_secao, _) in SECOES_DA_OFERTA.items():
                if re.search(rf"^\s*{padrao_secao}\b", h.group(1), re.I):
                    secao = termo
                    break
            continue
        if secao is None or secao in por_secao:
            continue
        m = re.match(r"^[-*\s]*\**\s*([^:*]{2,60}?)\s*\**\s*:\s*(.+)$", linha)
        if not m:
            continue
        _, padrao_rotulo = SECOES_DA_OFERTA[secao]
        if not re.match(rf"\s*(?:{padrao_rotulo})\b", m.group(1), re.I):
            continue
        valor = _valor_util(m.group(2))
        if valor:
            por_secao[secao] = valor

    out = dict(por_secao)
    for rotulo, padrao_chave in (("nome da oferta", r"nome(?:\s+da\s+oferta)?"),
                                 ("garantia", r"garantia"),
                                 ("mecanismo", r"mecanismo(?:\s+\w+)?")):
        if rotulo in out:
            continue
        # `\b` evita "sobrenome:" casar com "nome:"
        m = re.search(rf"^[-*\s]*\**\s*\b{padrao_chave}\b\s*\**\s*:\s*(.+)$",
                      texto, re.I | re.M)
        if m:
            valor = _valor_util(m.group(1))
            if valor:
                out[rotulo] = valor
    return out


def main(argv):
    if "--selfcheck" in argv:
        return selfcheck()
    if not argv:
        print(__doc__)
        return 2
    ads_dir = Path(argv[0]).resolve()
    if not ads_dir.is_dir():
        print(f"ERRO: {ads_dir} não existe. Rode /offer-copy:ads do começo.")
        return 1
    if "--brief" in argv and argv.index("--brief") == len(argv) - 1:
        print("ERRO: --brief precisa do caminho do brief da oferta.")
        return 2
    brief_res = acha_brief_oferta(ads_dir, next(
        (argv[i + 1] for i, a in enumerate(argv) if a == "--brief"), None))

    idade, oferta, erros, avisos = None, {}, [], []
    oferta_fisica = "--fisico" in argv
    brief_path = None
    # >1 *brief*.md = ambiguidade real (ângulos diferentes). Listar e parar —
    # melhor travar o gate do que validar a leva contra o ângulo errado.
    if isinstance(brief_res, (list, tuple)):
        nomes = ", ".join(p.name for p in brief_res)
        erros.append(
            f"mais de um *brief*.md — ambiguidade real, não escolho no escuro. "
            f"Candidatos: {nomes}. Passe --brief <caminho> pra destravar "
            f"(ex.: --brief briefing/oferta-produto-angulo-brief.md)")
    else:
        brief_path = brief_res
    texto = le(brief_path) if brief_path and brief_path.is_file() else None
    if texto is None and brief_path and brief_path.is_file():
        # ilegível não é "sem oferta": seguir daria OK numa leva sem conferir
        # nome da oferta, garantia, idade e natureza física do produto
        print(f"ERRO   brief da oferta ilegível: {brief_path} (não é texto UTF-8?)")
        print("\nNÃO GERE IMAGEM. Corrija o brief e rode de novo.")
        return 1
    if texto is not None:
        idade, oferta = faixa_idade(texto), termos_da_oferta(texto)
        # trava o padrão do template ANTES de validar peças: sem nome/garantia
        # a regra de BOFU não tem o que cobrar — e antes passava em silêncio
        e_t, w_t = checa_termos_brief(oferta)
        erros += e_t
        avisos += w_t
        # Campo Forma/dose do template manda; contagem no brief é fallback.
        # --fisico continua forçando manualmente.
        forma = forma_dose_do_brief(texto)
        oferta_fisica = natureza_oferta(texto, forcar_fisico="--fisico" in argv)
        digital = len(DIGITAL_BRIEF.findall(texto))
        fisico = len(FISICO_BRIEF.findall(texto))
        extra_forma = f"  ·  forma/dose={forma!r}" if forma else ""
        print(f"oferta: {'FÍSICA (produto pode aparecer)' if oferta_fisica else 'DIGITAL (nenhum produto físico na imagem)'}"
              f"  ·  sinais digital={digital} físico={fisico}{extra_forma}")
        print(f"briefing: {brief_path}  ·  público-alvo: "
              f"{f'{idade[0]}–{idade[1]}' if idade else 'NÃO DECLARADO'}")
        if not idade:
            avisos.append("briefing não declara faixa de idade — idade do "
                          "prompt não pôde ser conferida")
    elif not isinstance(brief_res, (list, tuple)):
        # zero candidatos (ambiguidade já registrou o ERRO acima)
        erros.append("brief da oferta não encontrado — /offer-research primeiro "
                     "(ou passe --brief)")

    # Detecção de rota: anuncio-*.md → A (wavespeed).
    # Senão plano-criativos*.md (com ou sem sufixo de produto) → B (SVG).
    # Mais de um plano = ambiguidade: ERRO listando candidatos, sem escolher.
    arquivos = sorted(p for p in ads_dir.iterdir()
                      if p.is_file() and p.name.lower().startswith("anuncio-")
                      and p.name.lower().endswith(".md"))
    planos = planos_criativos(ads_dir)
    rota = None
    n_pecas = 0
    if arquivos:
        rota = "A"
        ids, pecas = [], []
        for arquivo in arquivos:
            conteudo = le(arquivo)
            if conteudo is None:
                erros.append(f"{arquivo.name}: não consegui ler o arquivo "
                             "(não é texto UTF-8?)")
                continue
            campos, prompt = parse_brief(conteudo)
            e, w = checa_brief(arquivo.name, campos, prompt, idade, oferta,
                               ads_dir, oferta_fisica)
            erros += e
            avisos += w
            m = re.match(r"^([A-Z])([1-5])$",
                         campos.get(chave("ID"), "").strip("` "))
            if m:
                ids.append((m.group(1), m.group(2)))
                try:
                    prompt_json = json.loads(prompt) if prompt.strip() else {}
                except json.JSONDecodeError:
                    prompt_json = {}
                ref = prompt_json.get("reference_analysis") or {}
                sujeito = prompt_json.get("subject")
                if isinstance(sujeito, dict):
                    assinatura = " ".join(
                        str(sujeito.get(k, "")) for k in SUBJECT_CHAVES)
                else:  # peça sem pessoa — legítimo, não conta como clone
                    assinatura = f"sem-pessoa-{m.group(0)}"
                pecas.append({
                    "sujeito": assinatura,
                    "paleta": str(prompt_json.get("palette", "")),
                    "estilo": str(prompt_json.get("style", "")),
                    "id": m.group(0), "letra": m.group(1),
                    "formato": campos.get(chave("Formato do criativo"), ""),
                    "referencia": (ref.get("reference_file")
                                   if isinstance(ref, dict) else "")
                                  or campos.get(chave("Imagem de referência"),
                                                ""),
                    "hook": campos.get(chave("Hook / headline"),
                                       "").strip('"“” '),
                    "texto": campos.get(chave("Texto primário"), ""),
                    "cta": campos.get(chave("CTA"), ""),
                    "angulo": campos.get(chave("Ângulo"), ""),
                })
        erros += checa_leva(ids, len(arquivos), pecas)
        n_pecas = len(ids)
    elif len(planos) > 1:
        nomes = ", ".join(p.name for p in planos)
        erros.append(
            f"mais de um plano-criativos*.md — ambiguidade real, não escolho "
            f"no escuro. Candidatos: {nomes}. Deixe só um no diretório")
    elif len(planos) == 1:
        rota = "B"
        e, w, n_pecas = checa_rota_b(ads_dir, idade, oferta,
                                     plano_path=planos[0])
        erros += e
        avisos += w
    else:
        erros.append(
            "nenhum brief `anuncio-*.md` (rota A · wavespeed) nem "
            "`plano-criativos*.md` (rota B · SVG; com ou sem sufixo de "
            "produto) no diretório — rode o passo de produção de criativo "
            "antes de validar")

    for a in avisos:
        print(f"AVISO  {a}")
    for e in erros:
        print(f"ERRO   {e}")
    if rota == "A":
        rotulo = f"{n_pecas} peças (rota A · wavespeed)"
    elif rota == "B":
        rotulo = f"{n_pecas} peças (rota B · SVG)"
    else:
        rotulo = f"{n_pecas} peças"
    print(f"\n{rotulo} · {len(erros)} erro(s) · {len(avisos)} aviso(s)")
    if erros:
        print("NÃO GERE IMAGEM. Corrija os erros acima e rode de novo.")
        return 1
    print("OK — pode seguir pro passo de geração.")
    return 0


# --- self-check -------------------------------------------------------------

BRIEF_OK = """# Brief de anúncio — A3
## Identificação
- **ID:** A3
- **Ângulo:** força · **Persona-alvo:** Dona Marta
- **Posição na leva:** 3/5 · **Continua o:** A2 · **Entrega pro:** A4
- **Etapa do funil:** MOFU
- **Função:** mecanismo
- **Público:** engajou 1-2
## Costura
- **Loop que FECHA** (pergunta anterior): "tem saida?"
- **Loop que ABRE** (o proximo responde): "funciona pra mim?"
- **Degrau de consciência:** solução
- **Formato do criativo:** demonstracao
## Copy do anúncio
- **Hook / headline** (1 linha): "Subir escada sem parar no meio"
  - Molde usado: 12 mecanismo nomeado
  - Fonte da frase (VoC/brief): brief
- **Texto primário** (2-4 linhas): O metodo trabalha a forca antes da dor.
- **CTA:** Saiba mais
- **Passou pelo Human Pass?** sim
## Estrutura de referência
- **Estrutura roubada:** layout
- **Imagem de referência (URL do asset):** https://exemplo/ref.jpg
- **Manter da referência:** enquadramento
- **Trocar:** pessoa
## Prompt
```json
{
  "id": "A3",
  "aspect": "1024*1280",
  "task": "edit this reference image into a Brazilian-market static ad",
  "creative_format": "demonstracao",
  "reference_analysis": {
    "reference_file": "refs/A3.jpg",
    "layout": "single subject left third, headline banner on top",
    "composition": "medium shot, subject facing camera",
    "text_position": "headline top, proof line below",
    "proof_element": "circled number",
    "why_it_works": "face first, then headline, then proof"
  },
  "subject": {
    "age": 62, "gender": "woman", "ethnicity": "Brazilian, mid-tone skin",
    "hair": "silver, shoulder-length", "build": "strong upright posture",
    "expression": "relaxed smile", "wardrobe": "teal activewear"
  },
  "action": "climbing stairs with ease",
  "setting": "bright home stairwell",
  "lighting": "soft daylight",
  "camera": "85mm portrait, eye-level",
  "style": "authentic photo",
  "text_on_image": {
    "headline": "Subir escada sem parar no meio",
    "placement": "top third",
    "treatment": "bold, high-contrast",
    "support_text": "botao: Saiba mais"
  },
  "palette": "teal and warm neutrals",
  "keep_from_reference": ["layout"],
  "change_from_reference": ["new setting"],
  "negative": ["no distorted hands", "no unreadable text", "no frailty or illness",
               "no logo or packaging from any other brand",
               "no invented testimonial, quote, name or location",
               "no physical product, bottle, jar or box",
               "no text copied or translated from the reference"]
}
```
"""


def selfcheck():
    brief_oferta = "- **Nome da oferta:** Protocolo Vivo\n- Faixa de idade: 55 a 70\n- **Garantia:** 90 dias\n"
    idade, oferta = faixa_idade(brief_oferta), termos_da_oferta(brief_oferta)
    assert idade == (55, 70), idade
    assert oferta.get("nome da oferta") == "Protocolo Vivo", oferta

    # o template guarda os termos sob rótulos que não se chamam como a coisa —
    # e o primeiro `**Nome:**` do brief é o do PRODUTO, não o da oferta
    do_template = termos_da_oferta("""## CAMADA 1
### Produto
- **Nome:** Creatina Douravita 300g
- **Marca:** Douravita
### Garantia (risk reversal)
- **Tipo:** incondicional
- **Texto (1-2 frases, humano):** 90 dias, devolvo cada centavo
### Nome da oferta
- **Nome comercial da oferta (não só do produto):** Protocolo Musculo Vivo
- **Category of one:** nao e mais um whey
### Mecanismo da solução (UMS)
- **Como age:** repoe o combustivel do musculo
- **Nome chiclete:** Efeito Recarga
""")
    assert do_template == {"nome da oferta": "Protocolo Musculo Vivo",
                           "garantia": "90 dias, devolvo cada centavo",
                           "mecanismo": "Efeito Recarga"}, do_template
    # template em branco não vira exigência impossível na peça 5
    assert termos_da_oferta("### Nome da oferta\n- **Nome comercial:**\n") == {}
    # brief escrito à mão continua funcionando pelo rótulo solto
    assert termos_da_oferta("- **Garantia:** 7 dias sem perguntas\n") == {
        "garantia": "7 dias sem perguntas"}
    # valor colado à frase inteira fica na primeira sentença
    assert termos_da_oferta(
        '- **Garantia: 180 dias, money-back.** "Faca o protocolo por 6 meses e '
        'se nao sentir firmeza devolvemos tudo."\n'
    ) == {"garantia": "180 dias, money-back"}

    campos, prompt = parse_brief(BRIEF_OK)
    e, _ = checa_brief("ok.md", campos, prompt, idade, {})
    assert e == [], e

    def erros_com(texto, **kw):
        c, p = parse_brief(texto)
        return " | ".join(checa_brief("x.md", c, p, kw.get("idade", idade),
                                      kw.get("oferta", {}))[0])

    def avisos_com(texto, **kw):
        c, p = parse_brief(texto)
        return " | ".join(checa_brief("x.md", c, p, kw.get("idade", idade),
                                      kw.get("oferta", {}))[1])

    # P2-4: [A CONFIRMAR] (e variação de caixa) é marcador legítimo = AVISO,
    # não "placeholder do template". O bug era valor.startswith("[") matar o
    # marcador antes do ramo de aviso. Placeholder real ([CTA aqui]) continua ERRO.
    brief_a_conf = BRIEF_OK.replace(
        "O metodo trabalha a forca antes da dor.", "[A CONFIRMAR]")
    e_ac, w_ac = checa_brief("ac.md", *parse_brief(brief_a_conf), idade, {})
    assert not any("placeholder" in x.lower() for x in e_ac), e_ac
    assert any("confirmar" in x.lower() for x in w_ac), w_ac
    brief_a_conf_var = BRIEF_OK.replace(
        "O metodo trabalha a forca antes da dor.", "[a confirmar]")
    e_acv, w_acv = checa_brief("acv.md", *parse_brief(brief_a_conf_var), idade, {})
    assert not any("placeholder" in x.lower() for x in e_acv), e_acv
    assert any("confirmar" in x.lower() for x in w_acv), w_acv

    casos = {
        "placeholder": (BRIEF_OK.replace("Saiba mais", "[CTA aqui]"), "placeholder"),
        "campo vazio": (BRIEF_OK.replace("Dona Marta", "…"), "em branco"),
        "etapa errada": (BRIEF_OK.replace("**Etapa do funil:** MOFU",
                                          "**Etapa do funil:** BOFU"), "MOFU"),
        "sequência": (BRIEF_OK.replace("**Continua o:** A2",
                                       "**Continua o:** A1"), "Continua o"),
        "idade fora": (BRIEF_OK.replace('"age": 62', '"age": 34'), "fora do público"),
        "idade não-inteira": (BRIEF_OK.replace('"age": 62', '"age": "62 anos"'),
                              "número inteiro"),
        "prompt em PT": (BRIEF_OK.replace('"setting": "bright home stairwell"',
                                          '"setting": "uma escada com luz"'),
                         "não está em inglês"),
        "chave faltando": (BRIEF_OK.replace('"palette": "teal and warm neutrals",\n', ""),
                           "sem a chave `palette`"),
        "subchave faltando": (BRIEF_OK.replace('"wardrobe": "teal activewear"',
                                               '"other": "x"'), "`subject.wardrobe`"),
        "json inválido": (BRIEF_OK.replace('"palette": "teal and warm neutrals",',
                                           '"palette": teal,'), "não é JSON válido"),
        "id divergente": (BRIEF_OK.replace('"id": "A3"', '"id": "A4"'),
                          "diferente do ID do brief"),
        "hook divergente": (BRIEF_OK.replace(
            '"headline": "Subir escada sem parar no meio"',
            '"headline": "Outro hook qualquer"'), "exatamente o hook da copy"),
        "negative fraco": (re.sub(r'"negative": \[[^\]]*\]',
                                  '"negative": ["no distorted hands"]', BRIEF_OK),
                           "`negative` sem a trava"),
        "herança entre peças": (BRIEF_OK.replace(
            '"creative_format": "demonstracao",',
            '"creative_format": "demonstracao",\n  "keep_from_previous_ad": ["x"],'),
            "não existe mais"),
        # `texto-dominante` é nome de formato, não prosa em português
        "formato em PT não é erro": (BRIEF_OK.replace(
            '"creative_format": "demonstracao"', '"creative_format": "texto-dominante"')
            .replace("**Formato do criativo:** demonstracao",
                     "**Formato do criativo:** texto-dominante"), ""),
        "produto físico em oferta digital": (BRIEF_OK.replace(
            '"setting": "bright home stairwell"',
            '"setting": "kitchen counter with a supplement jar"'), "produto físico na imagem"),
        "negative sem trava de físico": (BRIEF_OK.replace(
            '"no physical product, bottle, jar or box",', '"no extra text",'),
            "trava de produto físico"),
        "produto no topo de funil": (BRIEF_OK
            .replace("**ID:** A3", "**ID:** A2").replace('"id": "A3"', '"id": "A2"')
            .replace("**Posição na leva:** 3/5", "**Posição na leva:** 2/5")
            .replace("**Continua o:** A2", "**Continua o:** A1")
            .replace("**Entrega pro:** A4", "**Entrega pro:** A3")
            .replace("**Etapa do funil:** MOFU", "**Etapa do funil:** TOFU")
            .replace('"action": "climbing stairs with ease"',
                     '"action": "holding our product next to the wall"'),
            "produto só na peça 5"),
        "depoimento sem fonte real": (BRIEF_OK
            .replace("**Formato do criativo:** demonstracao",
                     "**Formato do criativo:** depoimento")
            .replace('"creative_format": "demonstracao"',
                     '"creative_format": "depoimento"'), "depoimento REAL"),
        "formato divergente": (BRIEF_OK.replace(
            '"creative_format": "demonstracao"', '"creative_format": "antes-depois"'),
            "diferente do 'Formato do criativo'"),
        "referência não analisada": (BRIEF_OK.replace(
            '"why_it_works": "face first, then headline, then proof"',
            '"outro": "x"'), "`reference_analysis.why_it_works`"),
        "análise vazia": (BRIEF_OK.replace(
            '"layout": "single subject left third, headline banner on top"',
            '"layout": ""'), "vazio/genérico"),
        "lista errada": (BRIEF_OK.replace('"keep_from_reference": ["layout"]',
                                          '"keep_from_reference": "layout"'),
                         "lista de strings"),
        "banida": (BRIEF_OK.replace("O metodo trabalha", "Cura a velhice, o metodo trabalha"),
                   "proibida"),
        "número sem fonte": (BRIEF_OK.replace("Fonte da frase (VoC/brief): brief",
                                              "Fonte da frase (VoC/brief): -")
                             .replace("a forca antes da dor", "a forca em 87% dos casos"),
                             "sem fonte"),
        "aspect errado": (BRIEF_OK.replace('"1024*1280"', '"512*512"'), "fora de"),
        "fragilidade no prompt": (BRIEF_OK.replace("strong upright posture",
                                                   "frail posture"),
                                  "fragilidade fora de `negative`"),
        "sem prompt": (re.sub(r"```json.*?```", "", BRIEF_OK, flags=re.S),
                       "prompt de imagem ausente"),
    }
    for nome, (texto, esperado) in casos.items():
        saida = erros_com(texto)
        if esperado == "":
            assert saida == "", f"{nome}: não deveria dar erro, veio {saida!r}"
        else:
            assert esperado in saida, f"{nome}: esperava {esperado!r}, veio {saida!r}"

    # P2-1: rota A (anuncio-*.md) tem que espelhar a rota B no negado() —
    # "isso não é milagre" / "não é estudo de 87%" é compliance, não violação.
    # Uso afirmativo dos mesmos termos continua ERRO (não afrouxar a regra).
    saida_neg_ban = erros_com(BRIEF_OK.replace(
        "O metodo trabalha a forca antes da dor.",
        "Isso nao e milagre. E demanda. O musculo volta a ser chamado."))
    assert "proibida" not in saida_neg_ban.lower(), (
        f"rota A: negação de milagre não deveria ser erro: {saida_neg_ban!r}")
    saida_afirm_ban = erros_com(BRIEF_OK.replace(
        "O metodo trabalha a forca antes da dor.",
        "resultado milagroso em poucas semanas"))
    assert "proibida" in saida_afirm_ban.lower(), (
        f"rota A: milagre afirmativo tem que continuar ERRO: {saida_afirm_ban!r}")
    # claim numérico: negado passa; afirmativo sem fonte continua ERRO
    saida_neg_num = erros_com(
        BRIEF_OK.replace("Fonte da frase (VoC/brief): brief",
                         "Fonte da frase (VoC/brief): -")
        .replace("O metodo trabalha a forca antes da dor.",
                 "Isso nao e estudo de 87% de melhora — e so o que o corpo pede."))
    assert "sem fonte" not in saida_neg_num.lower(), (
        f"rota A: claim numérico negado não deveria exigir fonte: {saida_neg_num!r}")
    saida_afirm_num = erros_com(
        BRIEF_OK.replace("Fonte da frase (VoC/brief): brief",
                         "Fonte da frase (VoC/brief): -")
        .replace("a forca antes da dor", "a forca em 87% dos casos"))
    assert "sem fonte" in saida_afirm_num.lower(), (
        f"rota A: 87% afirmativo sem fonte tem que continuar ERRO: {saida_afirm_num!r}")

    # --- regressões do review adversarial (não devem voltar) ---
    # 3: heading e bullet sem `:` não são termo; "sobrenome:" não é "nome:"
    ruim = ("## Mecanismo único\n- Garantia incondicional de tres meses\n"
            "- **Sobrenome:** Silva\n- **Nome da oferta:** Protocolo Vivo\n"
            "- **Garantia:** 90 dias\n")
    t = termos_da_oferta(ruim)
    assert t == {"nome da oferta": "Protocolo Vivo", "garantia": "90 dias"}, t
    # oferta digital vs física: campo declarado (Forma / dose) manda; contagem
    # de keyword no brief inteiro é só fallback. Veículo (VSL/curso) no texto
    # solto não define quando o template declara a forma.
    assert natureza_oferta(
        "Creatina monohidratada, pote de 300g, dose diária de 3g") is True
    assert natureza_oferta(
        "VSL com vídeo e aulas do desafio, acesso imediato na área de membros"
    ) is False
    assert natureza_oferta("Desafio em vídeo, 21 aulas, curso gravado") is False

    # P2-5: brief DIGITAL que cita suplemento/creatina como alternativa FALHADA
    # várias vezes não vira "física" — o campo Forma / dose declara a natureza
    brief_dig_cita_sup = """### Produto
- **Nome:** Desafio 21 Dias Pilates
- **Forma / dose:** curso em vídeo + área de membros, acesso imediato
- **Marca:** X

### Soluções que falharam
1. creatina monohidratada pote de 300g suplemento — porque não resolveu a dor
2. colágeno em cápsulas e sachê de suplemento — porque voltou a travar
3. outro suplemento de articulação com dose diária — porque
"""
    assert natureza_oferta(brief_dig_cita_sup) is False, (
        "Forma/dose digital declara DIGITAL mesmo citando suplemento falhado")
    # sem Forma / dose → fallback por contagem (creatina/pote ganha)
    assert natureza_oferta(
        "Creatina monohidratada, pote de 300g, dose diária de 3g, "
        "rótulo e embalagem") is True
    # --fisico força
    assert natureza_oferta(brief_dig_cita_sup, forcar_fisico=True) is True

    # 4: número entre parênteses não é idade
    assert faixa_idade("- **Faixa etária:** 55 a 70 anos (amostra de 12)") == (55, 70)
    assert faixa_idade("Nada sobre publico aqui 60+ depois") is None
    # brief real: escreve "feito pra 55–80" / "Mulher 50+", e preço não é idade
    assert faixa_idade("- **Likelihood:** ... **feito pra 55–80** · garantia") == (55, 80)
    assert faixa_idade("todos avatar Mulher 50+, funil quiz") == (50, 75)
    assert faixa_idade("| Âncora de preço | 1 mês de estúdio (R$ 150–300) |") is None
    # nome com travessão não é cortado
    assert termos_da_oferta(
        "- **Nome da oferta:** **Desafio 21 Dias — Pilates na Parede** (subtítulo: x)"
    )["nome da oferta"] == "Desafio 21 Dias — Pilates na Parede"
    # 5: campo multi-linha é lido inteiro (e a copy das linhas 2+ é fiscalizada).
    # Uso AFIRMATIVO de termo banido — "sem cura" seria negação legítima (P2-1).
    multi = BRIEF_OK.replace(
        "- **Texto primário** (2-4 linhas): O metodo trabalha a forca antes da dor.",
        "- **Texto primário** (2-4 linhas):\n  O metodo trabalha a forca\n"
        "  antes da dor, cura milagrosa garantida")
    c, _ = parse_brief(multi)
    assert "antes da dor" in c[chave("Texto primário")], c[chave("Texto primário")]
    assert "proibida" in erros_com(multi), erros_com(multi)
    # 9: valor legítimo com `·` não é truncado
    comdot = BRIEF_OK.replace("Subir escada sem parar no meio",
                              "Subir escada · sem parar no meio")
    c, _ = parse_brief(comdot)
    assert c[chave("Hook / headline")] == '"Subir escada · sem parar no meio"', c[chave("Hook / headline")]
    # 11: bullet com asterisco
    c, _ = parse_brief(BRIEF_OK.replace("- **CTA:** Saiba mais", "* **CTA:** Saiba mais"))
    assert c.get(chave("CTA")) == "Saiba mais", c.get(chave("CTA"))
    # 12: TODO/TBD/N/A não contam como preenchido; `[XX]` é placeholder
    for lixo in ("TODO", "TBD", "n/a", "x"):
        saida = erros_com(BRIEF_OK.replace("**CTA:** Saiba mais", f"**CTA:** {lixo}"))
        assert "CTA" in saida, (lixo, saida)
    assert "placeholder" in erros_com(BRIEF_OK.replace("Saiba mais", "[XX]"))
    assert "vazio/genérico" in erros_com(
        BRIEF_OK.replace('"setting": "bright home stairwell"', '"setting": "TODO"'))
    assert "fragilidade" in erros_com(
        BRIEF_OK.replace('"build": "strong upright posture"', '"build": "fragil e curvada"'))
    assert "sem fonte" in erros_com(BRIEF_OK.replace(
        "Fonte da frase (VoC/brief): brief", "Fonte da frase (VoC/brief): -")
        .replace("a forca antes da dor", "a forca em 9 de 10 casos"))
    # dois blocos ```json: vale o que tem o schema, não o primeiro
    c, p = parse_brief("```json\n{\"outra\": \"coisa\"}\n```\n" + BRIEF_OK)
    assert "text_on_image" in p

    # brief SEM ACENTO nos rótulos é válido (E2E real escreveu assim)
    sem_acento = (BRIEF_OK.replace("**Ângulo:**", "**Angulo:**")
                  .replace("**Posição na leva:**", "**Posicao na leva:**")
                  .replace("**Etapa do funil:**", "**ETAPA DO FUNIL:**")
                  .replace("**Função:**", "**Funcao:**")
                  .replace("**Público:**", "**Publico:**")
                  .replace("**Degrau de consciência:**", "**Degrau de consciencia:**")
                  .replace("**Âncora visual herdada:**", "**Ancora visual herdada:**")
                  .replace("**Texto primário**", "**Texto primario**"))
    assert erros_com(sem_acento) == "", erros_com(sem_acento)
    # peça 1 não fecha loop e peça 5 não abre — "—" nas pontas é válido
    p1 = (BRIEF_OK.replace("**ID:** A3", "**ID:** A1").replace('"id": "A3"', '"id": "A1"')
          .replace("**Posição na leva:** 3/5", "**Posição na leva:** 1/5")
          .replace("**Continua o:** A2", "**Continua o:** —")
          .replace("**Entrega pro:** A4", "**Entrega pro:** A2")
          .replace("**Etapa do funil:** MOFU", "**Etapa do funil:** TOFU")
          .replace('(pergunta anterior): "tem que saida?"', '(pergunta anterior): —')
          .replace('(pergunta anterior): "tem saida?"', '(pergunta anterior): —')
          .replace('"keep_from_previous_ad": ["same person", "same palette"],',
                   '"keep_from_previous_ad": [],'))
    assert erros_com(p1) == "", erros_com(p1)
    # mas no meio da leva o loop é obrigatório
    meio_sem_loop = BRIEF_OK.replace('(pergunta anterior): "tem saida?"',
                                     '(pergunta anterior): —')
    assert "Loop que FECHA" in erros_com(meio_sem_loop), erros_com(meio_sem_loop)

    # a imagem de referência tem que existir em disco (foi olhada, não só linkada)
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        c, p = parse_brief(BRIEF_OK)
        saida = " | ".join(checa_brief("x.md", c, p, idade, {}, base)[0])
        assert "não existe em disco" in saida, saida
        (base / "refs").mkdir()
        (base / "refs" / "A3.jpg").write_bytes(b"fake")
        assert checa_brief("x.md", c, p, idade, {}, base)[0] == []

    # --- falsos positivos que só apareceram gerando de verdade ---
    # "pill button" é botão da arte; "instead of a box" está PROIBINDO a caixa;
    # o reference_analysis descreve o anúncio dos outros, não a nossa cena
    for inocente in ('"action": "climbing stairs with ease, pill button at the bottom"',
                     '"action": "climbing stairs, wall support instead of a box"',
                     '"action": "climbing stairs with no packaging in frame"'):
        limpo = BRIEF_OK.replace('"action": "climbing stairs with ease"', inocente)
        assert "produto físico" not in erros_com(limpo), (inocente, erros_com(limpo))
    ref_alheia = BRIEF_OK.replace('"proof_element": "circled number"',
                                  '"proof_element": "product bottle bottom-right"')
    assert "produto físico" not in erros_com(ref_alheia), erros_com(ref_alheia)
    # mas produto na NOSSA cena continua erro
    assert "produto físico" in erros_com(
        BRIEF_OK.replace('"setting": "bright home stairwell"',
                         '"setting": "bright home stairwell with a supplement jar on the step"'))
    # "typography"/"photograph" não são gráfico
    assert "número" not in avisos_com(
        BRIEF_OK.replace('"proof_element": "circled number"',
                         '"proof_element": "clean typography over a photograph"'))

    # peça 5 tem que carregar nome da oferta e garantia
    p5 = (BRIEF_OK.replace("**ID:** A3", "**ID:** A5").replace('"id": "A3"', '"id": "A5"')
          .replace("**Posição na leva:** 3/5", "**Posição na leva:** 5/5")
          .replace("**Continua o:** A2 · **Entrega pro:** A4",
                   "**Continua o:** A4 · **Entrega pro:** —")
          .replace("**Etapa do funil:** MOFU", "**Etapa do funil:** BOFU"))
    saida = erros_com(p5, oferta=oferta)
    assert "nome da oferta" in saida and "garantia" in saida, saida
    ok5 = (p5.replace("O metodo trabalha",
                      "Protocolo Vivo, 90 dias de garantia. O metodo trabalha")
             .replace("**CTA:** Saiba mais", "**CTA:** Quero comecar"))
    assert erros_com(ok5, oferta=oferta) == "", erros_com(ok5, oferta=oferta)

    # --- copy: perfil por formato, tudo aviso (nada é obrigatório) ---
    # nenhuma dessas divergências pode travar a geração
    for variante in (
            ok5.replace("**CTA:** Quero comecar", "**CTA:** Saiba mais"),
            BRIEF_OK.replace("O metodo trabalha", "R$ 97 hoje. O metodo trabalha"),
            BRIEF_OK.replace("O metodo trabalha", "Protocolo Vivo muda isso. O metodo"),
            BRIEF_OK.replace("**CTA:** Saiba mais", "**CTA:** Quero garantir")):
        assert erros_com(variante, oferta=oferta) == "", erros_com(variante, oferta=oferta)

    # fundo de funil: CTA de leitura e copy sem oferta viram aviso
    assert "não pede a ação" in avisos_com(
        ok5.replace("**CTA:** Quero comecar", "**CTA:** Saiba mais"), oferta=oferta)
    assert "sem oferta no hook/texto" in avisos_com(
        p5.replace("**CTA:** Saiba mais", "**CTA:** Quero comecar"), oferta=oferta)
    # oferta só no CTA não conta como oferta na copy
    assert "sem oferta no hook/texto" in avisos_com(
        p5.replace("**CTA:** Saiba mais", "**CTA:** Garantir minha vaga"), oferta=oferta)

    # topo/meio com preço ou nome da oferta: aviso
    assert "sinal de venda" in avisos_com(
        BRIEF_OK.replace("O metodo trabalha", "R$ 97 hoje. O metodo trabalha"))
    assert "nome da oferta" in avisos_com(
        BRIEF_OK.replace("O metodo trabalha", "Protocolo Vivo muda isso. O metodo"),
        oferta=oferta)

    # MOFU que não cita o mecanismo declarado
    com_mec = dict(oferta, **{"mecanismo": "ativacao neuromuscular progressiva"})
    assert "não cita o mecanismo" in avisos_com(BRIEF_OK, oferta=com_mec)
    assert "não cita o mecanismo" not in avisos_com(
        BRIEF_OK.replace("O metodo trabalha", "A ativacao neuromuscular trabalha"),
        oferta=com_mec)
    # briefing sem mecanismo declarado não gera ruído
    assert "mecanismo" not in avisos_com(BRIEF_OK, oferta=oferta)

    # --- o BENCHMARK manda, não uma tabela de formato ---
    # referência dominada por texto: headline curta
    curta = BRIEF_OK.replace('"layout": "single subject left third, headline banner on top"',
                             '"layout": "text-dominant, large type filling the frame"')
    longo = curta.replace("Subir escada sem parar no meio",
                          "Subir escada sem parar no meio, todo dia, sem sentir peso")
    assert "cabe ~45" in avisos_com(longo), avisos_com(longo)
    assert "cabe ~45" not in avisos_com(curta), avisos_com(curta)
    # a MESMA headline longa passa quando a referência não é de texto gigante
    assert "cabe ~" not in avisos_com(
        BRIEF_OK.replace("Subir escada sem parar no meio",
                         "Subir escada sem parar no meio, todo dia, sem sentir peso"))

    # referência que é print de conversa/depoimento: copy em 1ª pessoa
    conversa = BRIEF_OK.replace('"proof_element": "circled number"',
                                '"proof_element": "screenshot of a chat message"')
    assert "1ª pessoa" in avisos_com(conversa), avisos_com(conversa)
    assert "1ª pessoa" not in avisos_com(
        conversa.replace("O metodo trabalha", "Eu subi a escada e o metodo trabalha"))

    # referência com número/ranking: hook carrega o dado (BRIEF_OK tem "circled number")
    assert "não há número no hook" in avisos_com(BRIEF_OK)
    assert "não há número" not in avisos_com(
        BRIEF_OK.replace("Subir escada sem parar", "3 formas de subir escada sem parar"))
    # referência sem sinal nenhum não cobra nada
    neutra = BRIEF_OK.replace('"proof_element": "circled number"',
                              '"proof_element": "soft gradient background"')
    assert avisos_com(neutra) == "", avisos_com(neutra)

    # texto além da headline: sem ele o modelo copia o botão/bullets da referência
    sem_extra = re.sub(r',\s*\n\s*"support_text": "[^"]*"', "", BRIEF_OK)
    assert "não diz o que escrever ali" in avisos_com(sem_extra), avisos_com(sem_extra)
    sem_trava = BRIEF_OK.replace(',\n               "no text copied or translated from the reference"', "")
    assert "copiar/traduzir o texto da referência" in avisos_com(sem_trava)
    # referência sem texto extra nenhum não cobra
    so_foto = (neutra.replace('"layout": "single subject left third, headline banner on top"',
                              '"layout": "single subject, no other text in the art"')
                     .replace('"text_position": "headline top, proof line below"',
                              '"text_position": "headline top"'))
    assert "não diz o que escrever" not in avisos_com(so_foto), avisos_com(so_foto)

    # hook sem acento sai sem acento na arte
    assert "sem acento" in avisos_com(
        BRIEF_OK.replace("Subir escada sem parar no meio", "Forca para subir escada"))
    assert "sem acento" not in avisos_com(BRIEF_OK)

    # estilo UGC no prompt com copy de narrador
    assert "estilo UGC" in avisos_com(
        neutra.replace('"authentic photo"', '"authentic UGC selfie, phone camera"'))

    # formato com nome livre (fora da lista de chute) não é erro
    inventado = neutra.replace("demonstracao", "print-de-comentario-do-instagram")
    assert erros_com(inventado) == "", erros_com(inventado)

    # --- diversidade da leva: clone não é leva ---
    def leva(**mudancas):
        base = [{"id": f"A{n}", "letra": "A", "formato": f, "referencia": f"refs/r{n}.jpg",
                 "hook": f"hook {n}", "angulo": "acorda travada",
                 "texto": f"texto {n}", "cta": f"cta {n}",
                 "sujeito": f"pessoa {n}", "paleta": f"cor {n}", "estilo": f"estilo {n}"}
                for n, f in enumerate(("depoimento", "antes-depois", "demonstracao",
                                       "print-de-comentario", "meme-de-recorte"), 1)]
        for i, campos in mudancas.items():
            base[int(i[-1]) - 1].update(campos)
        return base
    ids5 = [("A", str(n)) for n in range(1, 6)]
    assert checa_leva(ids5, 5, leva()) == [], checa_leva(ids5, 5, leva())
    for nome, mud, esperado in (
            ("mesma pessoa nas peças", {"p2": {"sujeito": "62 woman silver teal"},
                                        "p3": {"sujeito": "62 woman silver teal"}},
             "sujeito da imagem"),
            ("mesma paleta", {"p2": {"paleta": "teal"}, "p4": {"paleta": "teal"}}, "paleta"),
            ("mesmo estilo", {"p1": {"estilo": "ugc"}, "p5": {"estilo": "ugc"}}, "estilo visual"),
            ("formato repetido", {"p2": {"formato": "depoimento"}}, "formato de criativo"),
            ("referência repetida", {"p3": {"referencia": "refs/r1.jpg"}}, "imagem de referência"),
            ("hook repetido", {"p4": {"hook": "hook 1"}}, "repetem o mesmo hook"),
            ("dois ângulos na leva", {"p5": {"angulo": "outro angulo"}}, "UM ângulo"),
    ):
        saida = " | ".join(checa_leva(ids5, 5, leva(**mud)))
        assert esperado in saida, f"{nome}: {saida}"
    # nome de formato livre (veio do benchmark, não de lista) não é erro
    assert checa_leva(ids5, 5, leva(p2={"formato": "print-de-comentario-do-tiktok"})) == []

    assert "incompleta" in " ".join(checa_leva([("A", "1"), ("A", "2")]))
    assert checa_leva([("A", str(n)) for n in range(1, 6)]) == []
    assert "duplicados" in " ".join(checa_leva([("A", "1")] * 2 + [("A", str(n)) for n in range(2, 6)]))

    # --- rota B (SVG): matriz + arte + copy, sem anuncio-*.md ---
    # Bug: Path('.') sem resolve faz parent=='.' e o brief da oferta some.
    import tempfile
    import os
    import io
    from contextlib import redirect_stdout, redirect_stderr

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        oferta_dir = root / "oferta"
        ads = oferta_dir / "briefing" / "ads"
        ads.mkdir(parents=True)
        (oferta_dir / "briefing" / "oferta-x-brief.md").write_text(
            "- **Nome da oferta:** Protocolo Vivo\n- Faixa de idade: 55 a 70\n"
            "- **Garantia:** 90 dias\n", encoding="utf-8")
        old = os.getcwd()
        try:
            os.chdir(ads)
            achado = acha_brief_oferta(Path("."), None)
            assert achado is not None and achado.is_file(), (
                f"acha_brief_oferta(Path('.')) deveria achar o brief subindo de "
                f"{ads}, veio {achado!r}")
        finally:
            os.chdir(old)

    # P1-1: dois *brief*.md no briefing = ambiguidade real (ângulos diferentes).
    # Escolher o primeiro em ordem lex = validar a leva contra o ângulo ERRADO
    # em silêncio. Tem que ERRO listando candidatos + como destravar com --brief.
    # Um só = comportamento atual. --brief explícito vence a ambiguidade.
    # (nome OFERTA_BRIEF_TXT: BRIEF_OK já é o brief de anúncio A3 deste selfcheck)
    OFERTA_BRIEF_TXT = (
        "- **Nome da oferta:** Protocolo Vivo\n- Faixa de idade: 55 a 70\n"
        "- **Garantia:** 90 dias\n"
    )
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        briefing = root / "oferta" / "briefing"
        ads_amb = briefing / "ads"
        ads_amb.mkdir(parents=True)
        b1 = briefing / "oferta-x-gelatina-brief.md"
        b2 = briefing / "oferta-x-outra-brief.md"
        b1.write_text(OFERTA_BRIEF_TXT, encoding="utf-8")
        b2.write_text(OFERTA_BRIEF_TXT, encoding="utf-8")
        # unitário: auto-discover com >1 não devolve um único Path escolhido
        # no escuro (lista de candidatos OU None — nunca "o primeiro")
        auto = acha_brief_oferta(ads_amb, None)
        assert isinstance(auto, (list, tuple)) and len(auto) > 1, (
            f"com 2 briefs, acha_brief_oferta deve devolver lista de candidatos; "
            f"veio {auto!r}")
        # end-to-end: main sem --brief → exit 1, lista candidatos, cita --brief
        # (rota B mínima pra main chegar a processar o brief)
        (ads_amb / "plano-criativos.md").write_text(
            "# Plano\n\n## Matriz\n\n| ID | Ref | Funil | Âng | Estrutura | "
            "Formato | Hook na arte | Primary text (resumo) | CTA |\n"
            "|----|-----|-------|-----|-----------|---------|"
            "--------------|----------------------|-----|\n"
            "| **A1** | A1.jpg | TOFU | A | Infográfico | 9:16 | Hook limpo | "
            "texto | Saiba mais |\n",
            encoding="utf-8")
        buf = io.StringIO()
        with redirect_stdout(buf), redirect_stderr(buf):
            code = main([str(ads_amb)])
        out = buf.getvalue()
        assert code == 1, (code, out)
        assert ("ambigu" in out.lower() or "candidat" in out.lower()
                or "mais de um" in out.lower() or "múltipl" in out.lower()
                or "multipl" in out.lower()), out
        assert "oferta-x-gelatina-brief.md" in out and "oferta-x-outra-brief.md" in out, out
        assert "--brief" in out, (
            f"mensagem tem que dizer COMO destravar (passe --brief <caminho>); "
            f"saiu: {out}")
        # --brief explícito vence a ambiguidade (mesmo com 2 no diretório)
        buf = io.StringIO()
        with redirect_stdout(buf), redirect_stderr(buf):
            code_exp = main([str(ads_amb), "--brief", str(b1)])
        out_exp = buf.getvalue()
        # sem o ERRO de ambiguidade de brief; o brief escolhido é o lido
        assert not any(
            "mais de um" in l.lower() and "brief" in l.lower()
            for l in out_exp.splitlines()
        ), out_exp
        assert b1.name in out_exp or str(b1) in out_exp or "briefing:" in out_exp.lower(), out_exp
        assert "oferta-x-outra-brief.md" not in out_exp, out_exp

    # um só *brief*.md = auto-discover segue funcionando (Path, não lista)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        briefing = root / "oferta" / "briefing"
        ads_um = briefing / "ads"
        ads_um.mkdir(parents=True)
        unico = briefing / "oferta-x-brief.md"
        unico.write_text(OFERTA_BRIEF_TXT, encoding="utf-8")
        achado_um = acha_brief_oferta(ads_um, None)
        assert isinstance(achado_um, Path) and achado_um.is_file(), achado_um
        assert achado_um.resolve() == unico.resolve(), achado_um

    PLANO_OK = """# Plano

## Matriz

| ID | Ref | Funil | Âng | Estrutura | Formato | Hook na arte | Primary text (resumo) | CTA |
|----|-----|-------|-----|-----------|---------|--------------|----------------------|-----|
| **A1** | A1.jpg | TOFU | A | Infográfico | 9:16 | Hook limpo sem claim | texto sem claim | Saiba mais |
| **A5** | A5.jpg | BOFU | A | Grid oferta | 1:1 | Protocolo Vivo fecha | 90 dias de garantia | Quero comecar |
| **CAR1** | CAR1.jpg | TOFU | A | Carrossel 5 slides | 1:1×5 | Historia do mecanismo | ver copy | Fazer o teste |
"""

    def _rota_b_fixture(plano, copy=None, com_arte=True, com_svg=True,
                       com_csv=True, pecas_arte=None, com_refs=True,
                       com_analise=True):
        """Mini pasta rota B em tmp. pecas_arte=None → arte pra todo ID da matriz.

        com_refs/com_analise: contrato novo da rota B (Ref por peça + análise).
        Desligar só em testes que cobrem a ausência desses artefatos.
        """
        td = Path(tempfile.mkdtemp())
        (td / "plano-criativos.md").write_text(plano, encoding="utf-8")
        if copy is not None:
            (td / "copy-anuncios.md").write_text(copy, encoding="utf-8")
        if com_csv:
            (td / "meta-ads-copy-sheet.csv").write_text("id,hook\n", encoding="utf-8")
        pecas_fx = parse_matriz(plano)
        ids = [p["id"] for p in pecas_fx]
        alvos = pecas_arte if pecas_arte is not None else ids
        if com_refs:
            (td / "refs").mkdir(exist_ok=True)
            for p in pecas_fx:
                ref = (p.get("ref") or "").strip()
                nome = Path(ref).name if ref else f"{p['id']}.jpg"
                if nome:
                    (td / "refs" / nome).write_bytes(b"fake-img")
        if com_analise and ids:
            (td / "analise-referencias.md").write_text(
                "".join(f"## {i}\nlayout e paleta da ref de {i}\n" for i in ids),
                encoding="utf-8")
        if com_arte:
            for i, ident in enumerate(alvos):
                if re.match(r"^CAR\d+$", ident, re.I):
                    d = td / "gen" / "prod" / ident.lower()
                    d.mkdir(parents=True, exist_ok=True)
                    for n in (1, 2, 3):
                        (d / f"slide-{n}.png").write_bytes(b"x")
                    if com_svg:
                        # SVG distinto por peça — evita aviso de colapso tipográfico
                        # nos felizes (1 família em todas as peças = AVISO)
                        fam = f"FontPeca{i}"
                        cor = f"#{(i + 1) * 0x224466 & 0xFFFFFF:06x}"
                        ds = td / "gen" / "svg" / ident.lower()
                        ds.mkdir(parents=True, exist_ok=True)
                        (ds / "slide-1.svg").write_text(
                            f'<svg><text font-family="{fam}" fill="{cor}">x'
                            f"</text></svg>", encoding="utf-8")
                else:
                    (td / "gen" / "prod").mkdir(parents=True, exist_ok=True)
                    (td / "gen" / "prod" / f"{ident}-arte.png").write_bytes(b"x")
                    if com_svg:
                        fam = f"FontPeca{i}"
                        cor = f"#{(i + 1) * 0x224466 & 0xFFFFFF:06x}"
                        (td / "gen" / "svg").mkdir(parents=True, exist_ok=True)
                        (td / "gen" / "svg" / f"{ident}-arte.svg").write_text(
                            f'<svg><text font-family="{fam}" fill="{cor}">x'
                            f"</text></svg>", encoding="utf-8")
        return td

    COPY_OK = """## A1 — x
texto
## A5 — y
Protocolo Vivo e 90 dias
## CAR1 — car
slides
"""

    # parse da matriz: sinônimos de coluna + IDs com prefixo multi-letra
    pecas_m = parse_matriz(PLANO_OK)
    assert [p["id"] for p in pecas_m] == ["A1", "A5", "CAR1"], pecas_m
    assert pecas_m[0]["funil"].upper() == "TOFU"
    assert "Infográfico" in pecas_m[0]["estrutura"]
    assert "Hook limpo" in pecas_m[0]["hook"]
    # sinônimos: Etapa / Ângulo / Headline / Texto primário
    plano_sin = """## Matriz
| ID | Etapa | Ângulo | Formato do criativo | Proporção | Headline | Texto primário | CTA |
|----|-------|--------|---------------------|-----------|----------|----------------|-----|
| B2 | BOFU | B | Quote card | 1:1 | Voce nao falhou | garantia 7 dias | Entrar |
"""
    ps = parse_matriz(plano_sin)
    assert len(ps) == 1 and ps[0]["id"] == "B2", ps
    assert "BOFU" in ps[0]["funil"].upper()
    assert "Quote" in ps[0]["estrutura"]
    assert "falhou" in ps[0]["hook"]

    # matriz ausente / vazia → ERRO
    e, w, n = checa_rota_b(_rota_b_fixture("# sem matriz\n"), {}, {})
    assert any("Matriz" in x for x in e), e
    e, w, n = checa_rota_b(
        _rota_b_fixture("## Matriz\n\n| ID | Funil |\n|----|-------|\n"), {}, {})
    assert any("zero" in x.lower() or "nenhuma" in x.lower() or "Matriz" in x
               for x in e), e

    # ID vazio / inválido / duplicado
    e, _, _ = checa_rota_b(_rota_b_fixture(
        "## Matriz\n| ID | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |\n"
        "|----|-------|-----------|--------------|----------------------|-----|\n"
        "|  | TOFU | X | h | p | c |\n"), {}, {})
    assert any("ID" in x and ("vazio" in x.lower() or "inválido" in x.lower()
                              or "invalido" in x.lower()) for x in e), e
    e, _, _ = checa_rota_b(_rota_b_fixture(
        "## Matriz\n| ID | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |\n"
        "|----|-------|-----------|--------------|----------------------|-----|\n"
        "| **99** | TOFU | X | h | p | c |\n"), {}, {})
    assert any("ID" in x for x in e), e
    e, _, _ = checa_rota_b(_rota_b_fixture(
        "## Matriz\n| ID | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |\n"
        "|----|-------|-----------|--------------|----------------------|-----|\n"
        "| **A1** | TOFU | Infográfico | h1 | p1 | c1 |\n"
        "| **A1** | MOFU | Lista | h2 | p2 | c2 |\n"), {}, {})
    assert any("duplicad" in x.lower() for x in e), e

    # sem arte → ERRO; carrossel ausente → ERRO
    td = _rota_b_fixture(PLANO_OK, copy=COPY_OK, com_arte=False)
    e, _, _ = checa_rota_b(td, {}, {})
    assert any("arte" in x.lower() or "gen/prod" in x for x in e), e
    td = _rota_b_fixture(PLANO_OK, copy=COPY_OK, pecas_arte=["A1", "A5"])
    e, _, _ = checa_rota_b(td, {}, {})
    assert any("CAR1" in x for x in e), e

    # copy: arquivo existe mas ID sem seção → ERRO
    td = _rota_b_fixture(PLANO_OK, copy="## A1 — só essa\nok\n")
    e, _, _ = checa_rota_b(td, {}, {"nome da oferta": "Protocolo Vivo",
                                      "garantia": "90 dias"})
    assert any("A5" in x and "copy" in x.lower() for x in e), e

    # linguagem proibida e número sem fonte no hook/primary
    plano_ban = PLANO_OK.replace("Hook limpo sem claim", "Cura milagre da dor")
    e, _, _ = checa_rota_b(_rota_b_fixture(plano_ban, copy=COPY_OK), {}, {})
    assert any("proibida" in x.lower() for x in e), e
    plano_num = PLANO_OK.replace(
        "texto sem claim", "funciona em 87% dos casos sem explicar")
    e, _, _ = checa_rota_b(_rota_b_fixture(plano_num, copy=COPY_OK), {}, {})
    assert any("fonte" in x.lower() for x in e), e

    # P1-2: matriz limpa, mas o corpo da seção em copy-anuncios.md carrega a
    # proibição/claim — a checagem tem que rodar na copy COMPLETA, não só no
    # resumo da linha da matriz (senão o gate mentia "chequei" e aprovava)
    copy_ban_corpo = """## A1 — x
texto com cura milagre escondido no primary completo
## A5 — y
Protocolo Vivo e 90 dias
## CAR1 — car
slides
"""
    e, _, _ = checa_rota_b(_rota_b_fixture(PLANO_OK, copy=copy_ban_corpo), {}, {})
    assert any("proibida" in x.lower() and "A1" in x for x in e), e
    # "fonte" no corpo contaria como citação — claim numérico limpo, sem ela
    copy_num_corpo = """## A1 — x
estudo com 87% de melhora comprovada em laboratório
## A5 — y
Protocolo Vivo e 90 dias
## CAR1 — car
slides
"""
    e, _, _ = checa_rota_b(_rota_b_fixture(PLANO_OK, copy=copy_num_corpo), {}, {})
    assert any("fonte" in x.lower() and "A1" in x for x in e), e

    # Negação honesta do termo proibido NÃO é erro — a copy que diz
    # "isso não é milagre" está fazendo exatamente o que compliance pede.
    # Uso afirmativo na mesma rota B continua ERRO (não afrouxar a regra).
    copy_ban_negado = """## A1 — x
Isso não é milagre. É demanda. O músculo volta a ser chamado.
## A5 — y
Protocolo Vivo e 90 dias
## CAR1 — car
slides
"""
    e, _, _ = checa_rota_b(_rota_b_fixture(PLANO_OK, copy=copy_ban_negado), {}, {})
    assert not any("proibida" in x.lower() for x in e), e
    copy_ban_afirm = """## A1 — x
resultado milagroso em poucas semanas
## A5 — y
Protocolo Vivo e 90 dias
## CAR1 — car
slides
"""
    e, _, _ = checa_rota_b(_rota_b_fixture(PLANO_OK, copy=copy_ban_afirm), {}, {})
    assert any("proibida" in x.lower() and "A1" in x for x in e), e

    # Mesmo par pro claim numérico: "não é estudo de 87%" negado passa;
    # "87% de melhora" afirmativo sem fonte continua ERRO.
    copy_num_negado = """## A1 — x
Isso não é estudo de 87% de melhora — é só o que o corpo pede.
## A5 — y
Protocolo Vivo e 90 dias
## CAR1 — car
slides
"""
    e, _, _ = checa_rota_b(_rota_b_fixture(PLANO_OK, copy=copy_num_negado), {}, {})
    assert not any("fonte" in x.lower() for x in e), e
    copy_num_afirm = """## A1 — x
87% de melhora comprovada em laboratório
## A5 — y
Protocolo Vivo e 90 dias
## CAR1 — car
slides
"""
    e, _, _ = checa_rota_b(_rota_b_fixture(PLANO_OK, copy=copy_num_afirm), {}, {})
    assert any("fonte" in x.lower() and "A1" in x for x in e), e

    # BOFU sem nome/garantia da oferta → ERRO (mesma regra da peça 5 da rota A)
    plano_bofu_fraco = PLANO_OK.replace(
        "Protocolo Vivo fecha", "Fecha agora").replace(
        "90 dias de garantia", "só isso")
    e, _, _ = checa_rota_b(
        _rota_b_fixture(plano_bofu_fraco,
                        copy="## A1\nx\n## A5\nsó isso\n## CAR1\ny\n"),
        {}, {"nome da oferta": "Protocolo Vivo", "garantia": "90 dias"})
    assert any("nome da oferta" in x or "garantia" in x for x in e), e

    # mesma Estrutura em duas peças estáticas → ERRO (Entity-ID)
    plano_clone = """## Matriz
| ID | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |
|----|-------|-----------|--------------|----------------------|-----|
| **A1** | TOFU | Infográfico | h1 | p1 | c1 |
| **B1** | TOFU | Infográfico | h2 | p2 | c2 |
"""
    e, _, _ = checa_rota_b(
        _rota_b_fixture(plano_clone, copy="## A1\n## B1\n"), {}, {})
    assert any("Estrutura" in x or "estrutura" in x.lower() or "clon" in x.lower()
               for x in e), e

    # P1-3: copy-anuncios.md ausente é ERRO (contrato do comando lista seções
    # como bloqueantes). csv/svg/BOFU continuam aviso.
    plano_so_tofu = """## Matriz
| ID | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |
|----|-------|-----------|--------------|----------------------|-----|
| **A1** | TOFU | Infográfico | h | p | c |
"""
    td = _rota_b_fixture(plano_so_tofu, copy=None, com_csv=False, com_svg=False)
    e, w, n = checa_rota_b(td, {}, {})
    assert any("copy-anuncios" in x.lower() for x in e), e
    assert not any("copy-anuncios" in x.lower() for x in w), w
    avisos_txt = " | ".join(w).lower()
    assert "meta-ads-copy-sheet" in avisos_txt or "csv" in avisos_txt, w
    assert "svg" in avisos_txt, w
    assert "bofu" in avisos_txt, w

    # feliz: 0 erros
    e, w, n = checa_rota_b(
        _rota_b_fixture(PLANO_OK, copy=COPY_OK),
        {}, {"nome da oferta": "Protocolo Vivo", "garantia": "90 dias"})
    assert e == [], e
    assert n == 3, n

    # main: pasta rota B fecha com exit 0 e cita a rota
    td = _rota_b_fixture(PLANO_OK, copy=COPY_OK)
    bf = td / "oferta-brief.md"
    bf.write_text(
        "- **Nome da oferta:** Protocolo Vivo\n- Faixa de idade: 55 a 70\n"
        "- **Garantia:** 90 dias\n", encoding="utf-8")
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = main([str(td), "--brief", str(bf)])
    out = buf.getvalue()
    assert code == 0, (code, out)
    assert "rota B" in out.lower() or "SVG" in out or "peças" in out, out
    assert "anuncio-*.md" not in out

    # P1-1: convenção documentada usa plano-criativos-[produto].md — rota B
    # tem que aceitar o glob, não só o nome exato sem sufixo
    td_suf = _rota_b_fixture(PLANO_OK, copy=COPY_OK)
    # renomeia o plano padrão pro nome com sufixo de produto
    (td_suf / "plano-criativos.md").rename(
        td_suf / "plano-criativos-pilates.md")
    bf_suf = td_suf / "oferta-brief.md"
    bf_suf.write_text(
        "- **Nome da oferta:** Protocolo Vivo\n- Faixa de idade: 55 a 70\n"
        "- **Garantia:** 90 dias\n", encoding="utf-8")
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = main([str(td_suf), "--brief", str(bf_suf)])
    out = buf.getvalue()
    assert code == 0, (code, out)
    assert "rota B" in out.lower() or "SVG" in out or "peças" in out, out
    assert "nenhum brief" not in out.lower(), out

    # P1-1: dois planos = ambiguidade real → ERRO listando candidatos
    td_amb = Path(tempfile.mkdtemp())
    (td_amb / "plano-criativos.md").write_text(PLANO_OK, encoding="utf-8")
    (td_amb / "plano-criativos-outro.md").write_text(PLANO_OK, encoding="utf-8")
    (td_amb / "copy-anuncios.md").write_text(COPY_OK, encoding="utf-8")
    bf_amb = td_amb / "oferta-brief.md"
    bf_amb.write_text(
        "- **Nome da oferta:** Protocolo Vivo\n- Faixa de idade: 55 a 70\n"
        "- **Garantia:** 90 dias\n", encoding="utf-8")
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = main([str(td_amb), "--brief", str(bf_amb)])
    out = buf.getvalue()
    assert code == 1, (code, out)
    assert ("ambigu" in out.lower() or "candidat" in out.lower()
            or "mais de um" in out.lower() or "múltipl" in out.lower()
            or "multipl" in out.lower()), out
    assert "plano-criativos.md" in out and "plano-criativos-outro.md" in out, out

    # pasta sem rota A nem B
    td_vazio = Path(tempfile.mkdtemp())
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = main([str(td_vazio), "--brief", str(bf)])
    out = buf.getvalue()
    assert code == 1, (code, out)
    assert "rota" in out.lower() or "plano-criativos" in out, out

    # --- brief fora do padrão: trava, não desliga a regra em silêncio ---
    # Se o brief não declara nome/garantia no formato do template, ERRO (exit 1)
    # nas DUAS rotas. Mecanismo ausente = AVISO. Com termos presentes, BOFU
    # sem a garantia = ERRO de verdade (não some porque oferta era {}).
    TEMPLATE_HINT = "offer-brief-template.md"

    def _erros_avisos_termos(oferta_dict):
        return checa_termos_brief(oferta_dict)

    # unitário: faltou nome → ERRO acionável; faltou garantia → ERRO; faltou
    # mecanismo → AVISO; completo → zero
    e, w = _erros_avisos_termos({"garantia": "90 dias"})
    assert any("nome da oferta" in x for x in e), e
    assert any("### Nome da oferta" in x for x in e), e
    assert any("Nome comercial da oferta" in x for x in e), e
    assert any(TEMPLATE_HINT in x for x in e), e
    e, w = _erros_avisos_termos({"nome da oferta": "Protocolo Vivo"})
    assert any("garantia" in x.lower() for x in e), e
    assert any("### Garantia" in x for x in e), e
    assert any("Texto (1–2 frases, humano)" in x or "Texto (1-2 frases, humano)" in x
               for x in e), e
    assert any(TEMPLATE_HINT in x for x in e), e
    e, w = _erros_avisos_termos(
        {"nome da oferta": "Protocolo Vivo", "garantia": "90 dias"})
    assert e == [], e
    assert any("mecanismo" in x.lower() for x in w), w
    assert not any("mecanismo" in x.lower() for x in e), e
    e, w = _erros_avisos_termos({
        "nome da oferta": "Protocolo Vivo", "garantia": "90 dias",
        "mecanismo": "Efeito Recarga"})
    assert e == [] and w == [], (e, w)

    # brief em prosa/blockquote (como o pilates real) NÃO extrai — e main
    # tem que falhar com a mensagem de heading+rótulo, não "OK pode gerar"
    BRIEF_FORA = """### E) Nome e categoria
Algo chamado Desafio 21 Dias
### Garantia
> 7 dias de garantia incondicional, devolve o dinheiro
### Mecanismo
o método da parede
"""
    assert termos_da_oferta(BRIEF_FORA) == {}, termos_da_oferta(BRIEF_FORA)

    # Rota B: main com brief fora do padrão → exit 1 + mensagem acionável
    td = _rota_b_fixture(PLANO_OK, copy=COPY_OK)
    bf = td / "oferta-brief.md"
    bf.write_text(BRIEF_FORA + "\n- Faixa de idade: 55 a 70\n", encoding="utf-8")
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = main([str(td), "--brief", str(bf)])
    out = buf.getvalue()
    assert code == 1, (code, out)
    assert "nome da oferta" in out.lower(), out
    assert "### Nome da oferta" in out, out
    assert "garantia" in out.lower(), out
    assert TEMPLATE_HINT in out, out
    # não pode dizer que está OK
    assert "pode seguir" not in out.lower() and "0 erro" not in out.lower(), out

    # Rota A: mesmo buraco — brief fora do padrão não pode passar
    # (um anuncio-*.md mínimo; a falha é do brief, não da peça)
    td_a = Path(tempfile.mkdtemp())
    (td_a / "anuncio-a3.md").write_text(BRIEF_OK, encoding="utf-8")
    bf_a = td_a / "oferta-brief.md"
    bf_a.write_text(BRIEF_FORA + "\n- Faixa de idade: 55 a 70\n", encoding="utf-8")
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = main([str(td_a), "--brief", str(bf_a)])
    out = buf.getvalue()
    assert code == 1, (code, out)
    assert "nome da oferta" in out.lower() and TEMPLATE_HINT in out, out

    # Rota B: brief no padrão, BOFU sem a garantia → ERRO (checagem roda de verdade)
    BRIEF_PADRAO = """### Nome da oferta
- **Nome comercial da oferta (não só do produto):** Protocolo Vivo
### Garantia (risk reversal)
- **Texto (1–2 frases, humano):** 90 dias, devolvo cada centavo
### Mecanismo da solução (UMS)
- **Nome chiclete:** Efeito Recarga
- Faixa de idade: 55 a 70
"""
    assert termos_da_oferta(BRIEF_PADRAO)["garantia"] == "90 dias, devolvo cada centavo"
    plano_sem_garantia = PLANO_OK.replace(
        "Protocolo Vivo fecha", "Protocolo Vivo fecha").replace(
        "90 dias de garantia", "sem a palavra-chave da garantia")
    copy_sem_garantia = """## A1 — x
texto
## A5 — y
Protocolo Vivo fecha agora
## CAR1 — car
slides
"""
    td = _rota_b_fixture(plano_sem_garantia, copy=copy_sem_garantia)
    bf = td / "oferta-brief.md"
    bf.write_text(BRIEF_PADRAO, encoding="utf-8")
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = main([str(td), "--brief", str(bf)])
    out = buf.getvalue()
    assert code == 1, (code, out)
    assert "garantia" in out.lower(), out
    assert "90 dias" in out, out

    # Rota A: brief no padrão, peça 5 sem garantia → ERRO via main
    p5_sem_g = (BRIEF_OK.replace("**ID:** A3", "**ID:** A5")
                .replace('"id": "A3"', '"id": "A5"')
                .replace("**Posição na leva:** 3/5", "**Posição na leva:** 5/5")
                .replace("**Continua o:** A2 · **Entrega pro:** A4",
                         "**Continua o:** A4 · **Entrega pro:** —")
                .replace("**Etapa do funil:** MOFU", "**Etapa do funil:** BOFU")
                .replace("O metodo trabalha",
                         "Protocolo Vivo. O metodo trabalha")
                .replace("**CTA:** Saiba mais", "**CTA:** Quero comecar"))
    td_a = Path(tempfile.mkdtemp())
    (td_a / "anuncio-a5.md").write_text(p5_sem_g, encoding="utf-8")
    bf_a = td_a / "oferta-brief.md"
    bf_a.write_text(BRIEF_PADRAO, encoding="utf-8")
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = main([str(td_a), "--brief", str(bf_a)])
    out = buf.getvalue()
    assert code == 1, (code, out)
    assert "garantia" in out.lower(), out

    # brief no padrão sem mecanismo → AVISO (não erro) quando o resto fecha
    BRIEF_SEM_MEC = """### Nome da oferta
- **Nome comercial da oferta (não só do produto):** Protocolo Vivo
### Garantia (risk reversal)
- **Texto (1–2 frases, humano):** 90 dias
- Faixa de idade: 55 a 70
"""
    td = _rota_b_fixture(PLANO_OK, copy=COPY_OK)
    bf = td / "oferta-brief.md"
    bf.write_text(BRIEF_SEM_MEC, encoding="utf-8")
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = main([str(td), "--brief", str(bf)])
    out = buf.getvalue()
    assert code == 0, (code, out)
    assert "AVISO" in out and "mecanismo" in out.lower(), out

    # --- BOFU por INTENÇÃO (não substring literal da frase do brief) ---
    # Repro real: brief "Faça por 7 dias" / "Cinta Natural — Desafio de 21 Dias
    # na Parede"; a peça diz a mesma ideia com outras palavras e o substring
    # literal reprovava. As duas rotas usam a mesma regra.
    oferta_intencao = {
        "nome da oferta": "Cinta Natural — Desafio de 21 Dias na Parede",
        "garantia": "Faça por 7 dias",
        "mecanismo": "A Cinta Natural",
    }
    # (a) garantia com outras palavras + (b) nome parcial → passa
    assert bofu_carrega_termo(
        "Faça por 7 dias",
        "Garantia de 7 dias, devolvo cada centavo"), "garantia parafrasada"
    assert bofu_carrega_termo(
        "Cinta Natural — Desafio de 21 Dias na Parede",
        "Cinta Natural fecha agora com garantia"), "nome parcial Cinta Natural"
    assert bofu_carrega_termo(
        "Cinta Natural — Desafio de 21 Dias na Parede",
        "Entre no Desafio de 21 dias na parede"), "nome parcial Desafio 21 dias"
    # (c) zero garantia/reversão → falta
    assert not bofu_carrega_termo(
        "Faça por 7 dias",
        "Cinta Natural e o Desafio de 21 dias na parede, compre agora"), \
        "sem garantia ainda passa"
    # (d) zero nome da oferta → falta
    assert not bofu_carrega_termo(
        "Cinta Natural — Desafio de 21 Dias na Parede",
        "Garantia de 7 dias, devolvo cada centavo, entre agora"), \
        "sem nome ainda passa"

    # Rota A · peça 5: parafrase passa; ausência continua ERRO
    p5_base = (BRIEF_OK.replace("**ID:** A3", "**ID:** A5")
               .replace('"id": "A3"', '"id": "A5"')
               .replace("**Posição na leva:** 3/5", "**Posição na leva:** 5/5")
               .replace("**Continua o:** A2 · **Entrega pro:** A4",
                        "**Continua o:** A4 · **Entrega pro:** —")
               .replace("**Etapa do funil:** MOFU", "**Etapa do funil:** BOFU")
               .replace("**CTA:** Saiba mais", "**CTA:** Quero comecar"))
    p5_para = p5_base.replace(
        "O metodo trabalha",
        "Cinta Natural e Desafio de 21 dias. Garantia de 7 dias, devolvo "
        "cada centavo. O metodo trabalha")
    assert erros_com(p5_para, oferta=oferta_intencao) == "", \
        erros_com(p5_para, oferta=oferta_intencao)
    p5_sem_g = p5_base.replace(
        "O metodo trabalha",
        "Cinta Natural, Desafio de 21 dias na parede. O metodo trabalha")
    assert "garantia" in erros_com(p5_sem_g, oferta=oferta_intencao), \
        erros_com(p5_sem_g, oferta=oferta_intencao)
    p5_sem_nome = p5_base.replace(
        "O metodo trabalha",
        "Garantia de 7 dias, devolvo cada centavo. O metodo trabalha")
    assert "nome da oferta" in erros_com(p5_sem_nome, oferta=oferta_intencao), \
        erros_com(p5_sem_nome, oferta=oferta_intencao)

    # Rota B · BOFU: mesma intenção (parafrase ok; ausência trava)
    plano_bofu_para = """## Matriz
| ID | Ref | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |
|----|-----|-------|-----------|--------------|----------------------|-----|
| **A5** | A5.jpg | BOFU | Grid | Cinta Natural · 21 dias | garantia 7 dias, devolvo cada centavo | Quero |
"""
    copy_bofu_para = """## A5 — y
Cinta Natural. Desafio de 21 dias na parede.
Garantia de 7 dias, devolvo cada centavo.
"""
    e, _, _ = checa_rota_b(
        _rota_b_fixture(plano_bofu_para, copy=copy_bofu_para),
        {}, oferta_intencao)
    assert e == [], e
    plano_bofu_sem_g = """## Matriz
| ID | Ref | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |
|----|-----|-------|-----------|--------------|----------------------|-----|
| **A5** | A5.jpg | BOFU | Grid | Cinta Natural · 21 dias | so o nome da oferta | Quero |
"""
    copy_bofu_sem_g = """## A5 — y
Cinta Natural. Desafio de 21 dias na parede. Sem falar de risco.
"""
    e, _, _ = checa_rota_b(
        _rota_b_fixture(plano_bofu_sem_g, copy=copy_bofu_sem_g),
        {}, oferta_intencao)
    assert any("garantia" in x for x in e), e
    plano_bofu_sem_nome = """## Matriz
| ID | Ref | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |
|----|-----|-------|-----------|--------------|----------------------|-----|
| **A5** | A5.jpg | BOFU | Grid | so garantia | garantia 7 dias | Quero |
"""
    copy_bofu_sem_nome = """## A5 — y
Garantia de 7 dias, devolvo cada centavo. Sem nomear a oferta.
"""
    e, _, _ = checa_rota_b(
        _rota_b_fixture(plano_bofu_sem_nome, copy=copy_bofu_sem_nome),
        {}, oferta_intencao)
    assert any("nome da oferta" in x for x in e), e

    # --- falso-passe [1]: BOFU NÃO exige mecanismo (só nome + garantia) ---
    # Contrato ads.md: peça 5 sem nome/garantia. Mecanismo entrou por acidente
    # (loop em termos_da_oferta) e a exceção "mecanismo ⊆ nome → dispensa"
    # afrouxava o caso. BOFU com nome+garantia e SEM citar mecanismo = OK;
    # sem nome / sem garantia continuam ERRO. A exceção de subconjunto some.
    oferta_mec_indep = {
        "nome da oferta": "Protocolo Vivo",
        "garantia": "90 dias",
        "mecanismo": "Efeito Recarga Totalmente Independente",
    }
    p5_nome_gar = (BRIEF_OK
        .replace("**ID:** A3", "**ID:** A5").replace('"id": "A3"', '"id": "A5"')
        .replace("**Posição na leva:** 3/5", "**Posição na leva:** 5/5")
        .replace("**Continua o:** A2 · **Entrega pro:** A4",
                 "**Continua o:** A4 · **Entrega pro:** —")
        .replace("**Etapa do funil:** MOFU", "**Etapa do funil:** BOFU")
        .replace("O metodo trabalha",
                 "Protocolo Vivo, 90 dias de garantia. O metodo trabalha")
        .replace("**CTA:** Saiba mais", "**CTA:** Quero comecar"))
    saida_bofu_sem_mec = erros_com(p5_nome_gar, oferta=oferta_mec_indep)
    assert saida_bofu_sem_mec == "", (
        f"BOFU com nome+garantia não deve exigir mecanismo: {saida_bofu_sem_mec!r}")
    assert "mecanismo" not in saida_bofu_sem_mec.lower()
    p5_so_gar = (BRIEF_OK
        .replace("**ID:** A3", "**ID:** A5").replace('"id": "A3"', '"id": "A5"')
        .replace("**Posição na leva:** 3/5", "**Posição na leva:** 5/5")
        .replace("**Continua o:** A2 · **Entrega pro:** A4",
                 "**Continua o:** A4 · **Entrega pro:** —")
        .replace("**Etapa do funil:** MOFU", "**Etapa do funil:** BOFU")
        .replace("O metodo trabalha",
                 "90 dias de garantia. O metodo trabalha")
        .replace("**CTA:** Saiba mais", "**CTA:** Quero comecar"))
    assert "nome da oferta" in erros_com(p5_so_gar, oferta=oferta_mec_indep), (
        erros_com(p5_so_gar, oferta=oferta_mec_indep))
    p5_so_nome = (BRIEF_OK
        .replace("**ID:** A3", "**ID:** A5").replace('"id": "A3"', '"id": "A5"')
        .replace("**Posição na leva:** 3/5", "**Posição na leva:** 5/5")
        .replace("**Continua o:** A2 · **Entrega pro:** A4",
                 "**Continua o:** A4 · **Entrega pro:** —")
        .replace("**Etapa do funil:** MOFU", "**Etapa do funil:** BOFU")
        .replace("O metodo trabalha",
                 "Protocolo Vivo. O metodo trabalha")
        .replace("**CTA:** Saiba mais", "**CTA:** Quero comecar"))
    assert "garantia" in erros_com(p5_so_nome, oferta=oferta_mec_indep), (
        erros_com(p5_so_nome, oferta=oferta_mec_indep))
    # exceção de subconjunto sumiu: mecanismo recorte do nome NÃO dispensa
    # se alguém ainda chamar bofu_falta_termo com rotulo mecanismo
    assert bofu_falta_termo(
        "mecanismo", "A Cinta Natural",
        # texto carrega o NOME longo, sem repetir o recorte como mecanismo
        "Entre no Desafio de 21 Dias na Parede agora com garantia",
        {"nome da oferta": "Cinta Natural — Desafio de 21 Dias na Parede",
         "mecanismo": "A Cinta Natural"}) is True, (
        "exceção mecanismo⊆nome deveria ter sumido — falta_termo tem que "
        "ser True quando o termo mecanismo não está no texto")
    # e o source não guarda mais o branch da exceção
    import inspect
    src_falta = inspect.getsource(bofu_falta_termo)
    assert "tm <=" not in src_falta and "tm.issubset" not in src_falta, (
        "exceção de subconjunto ainda no source de bofu_falta_termo")
    assert 'rotulo == "mecanismo"' not in src_falta and \
        "rotulo == 'mecanismo'" not in src_falta

    # --- falso-passe [2]: variante de depoimento exige fonte com URL ---
    # Formato é nome livre do benchmark; igualdade com "depoimento" liberava
    # depoimento-ugc / print-de-depoimento sem URL real. Contém o marcador.
    for fmt_dep in ("depoimento-ugc", "print-de-depoimento", "video-depoimento"):
        brief_dep = (BRIEF_OK
            .replace("**Formato do criativo:** demonstracao",
                     f"**Formato do criativo:** {fmt_dep}")
            .replace('"creative_format": "demonstracao"',
                     f'"creative_format": "{fmt_dep}"'))
        saida_dep = erros_com(brief_dep)
        assert "depoimento REAL" in saida_dep or "Fonte da frase" in saida_dep, (
            f"{fmt_dep} sem URL tem que travar: {saida_dep!r}")
    # formato SEM depoimento no nome não passa a exigir URL na fonte
    brief_sem_dep = BRIEF_OK  # demonstracao, fonte "brief" sem http
    assert "depoimento REAL" not in erros_com(brief_sem_dep), erros_com(brief_sem_dep)
    # com URL real, variante passa a trava de fonte
    brief_dep_ok = (BRIEF_OK
        .replace("**Formato do criativo:** demonstracao",
                 "**Formato do criativo:** depoimento-ugc")
        .replace('"creative_format": "demonstracao"',
                 '"creative_format": "depoimento-ugc"')
        .replace("Fonte da frase (VoC/brief): brief",
                 "Fonte da frase (VoC/brief): https://example.com/dep-real"))
    assert "depoimento REAL" not in erros_com(brief_dep_ok), erros_com(brief_dep_ok)

    # --- falso-passe [3]: seção de copy só com heading não conta como copy ---
    # copy-anuncios.md com ## A1 / ## A5 / ## CAR1 vazios satisfazia "tem
    # seção" e a leva inteira saía exit 0 sem uma linha de copy. Corpo real.
    copy_so_heading = "## A1\n## A5\n## CAR1\n"
    e_head, _, _ = checa_rota_b(
        _rota_b_fixture(PLANO_OK, copy=copy_so_heading),
        {}, {"nome da oferta": "Protocolo Vivo", "garantia": "90 dias"})
    assert any("corpo" in x.lower() or "vazia" in x.lower()
               or "sem copy" in x.lower() or "sem texto" in x.lower()
               for x in e_head), (
        f"só heading tem que ser ERRO de corpo vazio: {e_head}")
    # com corpo real continua OK (COPY_OK já tem texto sob cada heading)
    e_corpo, _, _ = checa_rota_b(
        _rota_b_fixture(PLANO_OK, copy=COPY_OK),
        {}, {"nome da oferta": "Protocolo Vivo", "garantia": "90 dias"})
    assert e_corpo == [], e_corpo
    # heading + whitespace/blank lines ainda é vazio
    copy_ws = "## A1\n\n  \n## A5\n\n## CAR1\n   \n"
    e_ws, _, _ = checa_rota_b(
        _rota_b_fixture(PLANO_OK, copy=copy_ws),
        {}, {"nome da oferta": "Protocolo Vivo", "garantia": "90 dias"})
    assert any("A1" in x for x in e_ws) and any(
        "corpo" in x.lower() or "vazia" in x.lower() or "sem copy" in x.lower()
        or "sem texto" in x.lower() for x in e_ws), e_ws

    # --- falso-passe [4]: Funil vazio/errado é ERRO (não pula BOFU em silêncio) ---
    # Linha com Funil="" ou "TOFUU" continuava válida e escapava de TODAS as
    # checagens BOFU; se todas as linhas errassem, só sobrava AVISO não-
    # bloqueante "leva sem BOFU". Valor lido tem que aparecer na mensagem.
    plano_funil_vazio = """## Matriz
| ID | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |
|----|-------|-----------|--------------|----------------------|-----|
| **A1** |  | Infográfico | h | p | c |
"""
    e_fv, _, _ = checa_rota_b(
        _rota_b_fixture(plano_funil_vazio, copy="## A1\ntexto real\n"),
        {}, {})
    assert any("funil" in x.lower() for x in e_fv), e_fv
    # valor lido citado (vazio ou equivalente legível)
    assert any("A1" in x for x in e_fv), e_fv
    plano_funil_typo = """## Matriz
| ID | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |
|----|-------|-----------|--------------|----------------------|-----|
| **A1** | TOFUU | Infográfico | h | p | c |
"""
    e_ft, _, _ = checa_rota_b(
        _rota_b_fixture(plano_funil_typo, copy="## A1\ntexto real\n"),
        {}, {})
    assert any("funil" in x.lower() and "TOFUU" in x for x in e_ft), e_ft
    # TOFU/MOFU/BOFU legítimos não disparam o erro de vocabulário
    for funil_ok in ("TOFU", "MOFU", "BOFU"):
        plano_ok_f = f"""## Matriz
| ID | Ref | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |
|----|-----|-------|-----------|--------------|----------------------|-----|
| **A1** | A1.jpg | {funil_ok} | Infográfico | h | p | c |
"""
        copy_f = "## A1\ntexto real\n"
        if funil_ok == "BOFU":
            copy_f = "## A1\nProtocolo Vivo e 90 dias\n"
        e_ok_f, _, _ = checa_rota_b(
            _rota_b_fixture(plano_ok_f, copy=copy_f),
            {}, {"nome da oferta": "Protocolo Vivo", "garantia": "90 dias"})
        assert not any("funil" in x.lower() and "vocabul" in x.lower()
                       for x in e_ok_f), (funil_ok, e_ok_f)
        assert not any(
            re.search(r"funil\b.*(?:inválid|invalido|fora|desconhec)", x, re.I)
            for x in e_ok_f), (funil_ok, e_ok_f)
        assert e_ok_f == [], (funil_ok, e_ok_f)

    # --- falso-passe [5]: peça 5 tem que TERMINAR a cadeia (Entrega pro: —) ---
    # Na posição 5 a condição `pos < 5` não validava nada — A5→A6, pra trás
    # ou em branco passavam. Contrato: última peça fecha com '—'.
    p5_base_seq = (BRIEF_OK
        .replace("**ID:** A3", "**ID:** A5").replace('"id": "A3"', '"id": "A5"')
        .replace("**Posição na leva:** 3/5", "**Posição na leva:** 5/5")
        .replace("**Continua o:** A2 · **Entrega pro:** A4",
                 "**Continua o:** A4 · **Entrega pro:** —")
        .replace("**Etapa do funil:** MOFU", "**Etapa do funil:** BOFU")
        .replace("O metodo trabalha",
                 "Protocolo Vivo, 90 dias de garantia. O metodo trabalha")
        .replace("**CTA:** Saiba mais", "**CTA:** Quero comecar"))
    assert erros_com(p5_base_seq, oferta=oferta) == "", erros_com(
        p5_base_seq, oferta=oferta)
    p5_aponta_a6 = p5_base_seq.replace(
        "**Continua o:** A4 · **Entrega pro:** —",
        "**Continua o:** A4 · **Entrega pro:** A6")
    saida_a6 = erros_com(p5_aponta_a6, oferta=oferta)
    assert "Entrega pro" in saida_a6, saida_a6
    assert "A6" in saida_a6, saida_a6
    p5_entrega_vazio = p5_base_seq.replace(
        "**Continua o:** A4 · **Entrega pro:** —",
        "**Continua o:** A4 · **Entrega pro:** ")
    # parse pode deixar em branco — também é erro (não fecha a cadeia)
    saida_vazio = erros_com(p5_entrega_vazio, oferta=oferta)
    assert "Entrega pro" in saida_vazio, saida_vazio

    # --- rota B · Ref + analise-referencias + retrato tipográfico da leva ---
    # Defeito medido: rota B descartava a referência humana; a coluna Ref e o
    # artefato analise-referencias.md são o contrato que impede paleta/fonte
    # iguais em toda a leva. Casos abaixo fecham o gate.

    def _plano_com_refs(*linhas_id_ref_est):
        """Matriz mínima com coluna Ref. Cada item: (id, ref, estrutura, funil)."""
        rows = []
        for ident, ref, est, funil in linhas_id_ref_est:
            rows.append(
                f"| **{ident}** | {ref} | {funil} | {est} | h | p | c |")
        corpo = "\n".join(rows)
        return (
            "## Matriz\n"
            "| ID | Ref | Funil | Estrutura | Hook na arte | "
            "Primary text (resumo) | CTA |\n"
            "|----|-----|-------|-----------|--------------|"
            "----------------------|-----|\n"
            f"{corpo}\n"
        )

    def _analise_ok(*ids):
        return "".join(
            f"## {i}\nlayout e paleta da ref de {i}\n" for i in ids)

    def _rota_b_ref_fixture(plano, copy=None, refs=None, analise=None,
                            svgs=None, com_arte=True):
        """Fixture rota B com refs/ + analise-referencias + SVGs opcionais.

        refs: lista de nomes em refs/; [] = pasta vazia; None = auto da matriz.
        analise: texto do md; None = NÃO criar (testa ausência); str = gravar.
        svgs: dict id → conteúdo; {} = sem SVG; None = SVG distinto por peça.
        """
        # com_refs/com_analise desligados: este helper controla os dois à mão
        td = _rota_b_fixture(plano, copy=copy, com_arte=com_arte, com_svg=False,
                             com_refs=False, com_analise=False)
        ids = [p["id"] for p in parse_matriz(plano)]
        (td / "refs").mkdir(exist_ok=True)
        if refs is None:
            for p in parse_matriz(plano):
                ref = (p.get("ref") or "").strip()
                nome = Path(ref).name if ref else f"{p['id']}.jpg"
                if nome:
                    (td / "refs" / nome).write_bytes(b"fake-img")
        else:
            for nome in refs:
                (td / "refs" / nome).write_bytes(b"fake-img")
        if analise is not None:
            (td / "analise-referencias.md").write_text(analise, encoding="utf-8")
        if svgs is not None:
            for ident, conteudo in svgs.items():
                if re.match(r"^CAR\d+$", ident, re.I):
                    ds = td / "gen" / "svg" / ident.lower()
                    ds.mkdir(parents=True, exist_ok=True)
                    (ds / "slide-1.svg").write_text(conteudo, encoding="utf-8")
                else:
                    (td / "gen" / "svg").mkdir(parents=True, exist_ok=True)
                    (td / "gen" / "svg" / f"{ident}-arte.svg").write_text(
                        conteudo, encoding="utf-8")
        elif com_arte:
            # SVG padrão distinto por peça (evita aviso de colapso nos felizes)
            for i, ident in enumerate(ids):
                fam = f"FontPeca{i}"
                cor = f"#{(i + 1) * 0x223344 & 0xFFFFFF:06x}"
                svg = (f'<svg><text font-family="{fam}" fill="{cor}">x</text>'
                       f'<rect fill="{cor}"/></svg>')
                if re.match(r"^CAR\d+$", ident, re.I):
                    ds = td / "gen" / "svg" / ident.lower()
                    ds.mkdir(parents=True, exist_ok=True)
                    (ds / "slide-1.svg").write_text(svg, encoding="utf-8")
                else:
                    (td / "gen" / "svg").mkdir(parents=True, exist_ok=True)
                    (td / "gen" / "svg" / f"{ident}-arte.svg").write_text(
                        svg, encoding="utf-8")
        return td

    # parse: coluna Ref (e sinônimos Referência / Referencia)
    plano_ref_parse = _plano_com_refs(
        ("A1", "A1.jpg", "Infográfico", "TOFU"),
        ("A2", "refs/A2.jpg", "Lista", "MOFU"),
    )
    pecas_ref = parse_matriz(plano_ref_parse)
    assert pecas_ref[0].get("ref") == "A1.jpg", pecas_ref[0]
    assert pecas_ref[1].get("ref") == "refs/A2.jpg", pecas_ref[1]
    plano_ref_sin = """## Matriz
| ID | Referência | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |
|----|------------|-------|-----------|--------------|----------------------|-----|
| **B1** | B1.jpg | TOFU | Quote | h | p | c |
"""
    assert parse_matriz(plano_ref_sin)[0].get("ref") == "B1.jpg"

    oferta_rb = {"nome da oferta": "Protocolo Vivo", "garantia": "90 dias"}

    # 1) peça sem Ref → ERRO
    plano_sem_ref = """## Matriz
| ID | Funil | Estrutura | Hook na arte | Primary text (resumo) | CTA |
|----|-------|-----------|--------------|----------------------|-----|
| **A1** | TOFU | Infográfico | h | p | c |
"""
    e, _, _ = checa_rota_b(
        _rota_b_ref_fixture(plano_sem_ref, copy="## A1\ntexto\n",
                            refs=[], analise="## A1\ncorpo\n"),
        {}, oferta_rb)
    assert any("ref" in x.lower() and ("A1" in x or "sem" in x.lower()
                or "vaz" in x.lower() or "falt" in x.lower())
               for x in e), f"peça sem Ref tem que ser ERRO: {e}"

    # 2) mesma Ref em duas peças → ERRO citando seleção da trava 1
    # CAR1 conta como UMA peça (uma Ref), não uma por slide
    plano_ref_dup = _plano_com_refs(
        ("A1", "mesma.jpg", "Infográfico", "TOFU"),
        ("A2", "mesma.jpg", "Lista", "MOFU"),
        ("CAR1", "car.jpg", "Carrossel 5 slides", "TOFU"),
    )
    e, _, _ = checa_rota_b(
        _rota_b_ref_fixture(
            plano_ref_dup,
            copy="## A1\nt\n## A2\nt\n## CAR1\nt\n",
            refs=["mesma.jpg", "car.jpg"],
            analise=_analise_ok("A1", "A2", "CAR1")),
        {}, oferta_rb)
    msg_dup = " | ".join(e).lower()
    assert any("mesma.jpg" in x.lower() or "ref" in x.lower() for x in e), e
    assert ("trava 1" in msg_dup or "selecao" in msg_dup or "seleção" in msg_dup
            or "menos refer" in msg_dup), (
        f"mensagem de Ref repetida tem que citar a trava 1 / seleção: {e}")
    # carrossel com uma Ref própria NÃO conta como repetida
    assert not any("car.jpg" in x and "repet" in x.lower() for x in e), e

    # 3) Ref apontando pra arquivo inexistente em refs/ → ERRO
    plano_ref_fantasma = _plano_com_refs(
        ("A1", "nao-existe.jpg", "Infográfico", "TOFU"),
    )
    e, _, _ = checa_rota_b(
        _rota_b_ref_fixture(
            plano_ref_fantasma, copy="## A1\nt\n",
            refs=[],  # pasta refs vazia / sem o arquivo
            analise="## A1\ncorpo\n"),
        {}, oferta_rb)
    assert any("nao-existe" in x.lower() or "refs" in x.lower()
               for x in e), e
    assert any("ref" in x.lower() for x in e), e

    # 4) analise-referencias.md ausente → ERRO
    plano_ok_ref = _plano_com_refs(
        ("A1", "A1.jpg", "Infográfico", "TOFU"),
        ("A5", "A5.jpg", "Grid oferta", "BOFU"),
    )
    copy_a1_a5 = "## A1\ntexto\n## A5\nProtocolo Vivo e 90 dias\n"
    e, _, _ = checa_rota_b(
        _rota_b_ref_fixture(plano_ok_ref, copy=copy_a1_a5,
                            refs=["A1.jpg", "A5.jpg"], analise=None),
        {}, oferta_rb)
    assert any("analise-referencias" in x.lower() for x in e), e

    # 5) ID sem seção em analise-referencias.md → ERRO
    e, _, _ = checa_rota_b(
        _rota_b_ref_fixture(
            plano_ok_ref, copy=copy_a1_a5,
            refs=["A1.jpg", "A5.jpg"],
            analise="## A1\nso a primeira\n"),  # falta A5
        {}, oferta_rb)
    assert any("A5" in x and "analise" in x.lower() for x in e), e

    # 6) seção só com heading (sem corpo) → ERRO (mesma regra de copy)
    e, _, _ = checa_rota_b(
        _rota_b_ref_fixture(
            plano_ok_ref, copy=copy_a1_a5,
            refs=["A1.jpg", "A5.jpg"],
            analise="## A1\n## A5\n"),
        {}, oferta_rb)
    assert any(("corpo" in x.lower() or "heading" in x.lower()
                or "vazia" in x.lower() or "sem texto" in x.lower()
                or "sem corpo" in x.lower()) and "analise" in x.lower()
               for x in e), e

    # 7) 1 família tipográfica em TODOS os SVGs → AVISO (não erro) + quadro
    svg_igual = '<svg><text font-family="Inter" fill="#112233">x</text></svg>'
    td_colapso = _rota_b_ref_fixture(
        plano_ok_ref, copy=copy_a1_a5,
        refs=["A1.jpg", "A5.jpg"],
        analise=_analise_ok("A1", "A5"),
        svgs={"A1": svg_igual, "A5": svg_igual})
    buf = io.StringIO()
    with redirect_stdout(buf):
        e, w, n = checa_rota_b(td_colapso, {}, oferta_rb)
    out_colapso = buf.getvalue()
    assert e == [], f"colapso tipográfico é AVISO, não ERRO: {e}"
    assert any("família" in x.lower() or "familia" in x.lower()
               or "font" in x.lower() or "tipograf" in x.lower()
               for x in w), w
    # quadro impresso: famílias e/ou cores
    assert ("Inter" in out_colapso
            or "font" in out_colapso.lower()
            or "família" in out_colapso.lower()
            or "familia" in out_colapso.lower()
            or "tipograf" in out_colapso.lower()), out_colapso

    # 8) leva sem SVG nenhum → sem quadro e sem aviso de colapso
    td_sem_svg = _rota_b_ref_fixture(
        plano_ok_ref, copy=copy_a1_a5,
        refs=["A1.jpg", "A5.jpg"],
        analise=_analise_ok("A1", "A5"),
        svgs={})  # dict vazio = sem escrever SVG
    # com_arte=True ainda cria PNG; só SVG some
    for p in (td_sem_svg / "gen" / "svg").rglob("*.svg") if (
            td_sem_svg / "gen" / "svg").exists() else []:
        p.unlink()
    if (td_sem_svg / "gen" / "svg").exists():
        import shutil
        shutil.rmtree(td_sem_svg / "gen" / "svg", ignore_errors=True)
    buf = io.StringIO()
    with redirect_stdout(buf):
        e, w, n = checa_rota_b(td_sem_svg, {}, oferta_rb)
    out_sem = buf.getvalue()
    # sem SVG: aviso de "falta fonte SVG" por peça pode existir, mas NÃO
    # o quadro de tipografia/cores nem o aviso de colapso de família
    assert not any("colaps" in x.lower() or "uma única" in x.lower()
                   or "unica familia" in x.lower()
                   or "única família" in x.lower()
                   or "mesma família" in x.lower()
                   or "mesma familia" in x.lower()
                   for x in w), w
    assert "Inter" not in out_sem
    assert "font-family" not in out_sem.lower()

    # 9) leva rota B mínima VÁLIDA (contrato novo) → exit 0 via main
    plano_valido = _plano_com_refs(
        ("A1", "A1.jpg", "Infográfico", "TOFU"),
        ("A5", "A5.jpg", "Grid oferta", "BOFU"),
    )
    td_val = _rota_b_ref_fixture(
        plano_valido,
        copy="## A1\ntexto limpo\n## A5\nProtocolo Vivo e 90 dias\n",
        refs=["A1.jpg", "A5.jpg"],
        analise=_analise_ok("A1", "A5"),
        svgs={
            "A1": '<svg><text font-family="Georgia" fill="#aa0000">a</text></svg>',
            "A5": '<svg><text font-family="Helvetica" fill="#00aa00">b</text></svg>',
        })
    bf_val = td_val / "oferta-brief.md"
    bf_val.write_text(
        "### Nome da oferta\n"
        "- **Nome comercial da oferta (não só do produto):** Protocolo Vivo\n"
        "### Garantia (risk reversal)\n"
        "- **Texto (1–2 frases, humano):** 90 dias\n"
        "### Mecanismo da solução (UMS)\n"
        "- **Nome chiclete:** Efeito Recarga\n"
        "- Faixa de idade: 55 a 70\n", encoding="utf-8")
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = main([str(td_val), "--brief", str(bf_val)])
    out_val = buf.getvalue()
    assert code == 0, (code, out_val)
    assert "0 erro" in out_val.lower() or "pode seguir" in out_val.lower(), out_val

    print("selfcheck OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
