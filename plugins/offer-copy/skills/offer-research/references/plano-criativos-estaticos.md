# Processo de anúncios — criativos estáticos de teste

> **Objetivo:** de oferta fechada → **10 criativos de teste** prontos pra subir.
> São anúncios de **teste** (achar ângulo/hook que engaja) — por isso **não** tem
> spec de produção Meta nem loop de escala aqui. O foco é velocidade: pesquisar
> amplo, você escolher a estrutura numa página, montar brief e **gerar a imagem**.

A conta continua fixa:

```
2 ângulos  ×  5 criativos  =  10
cada leva de 5 = 1 ângulo subindo o funil, 5 formatos de criativo diferentes:
  2 topo (TOFU) → 2 meio (MOFU) → 1 fundo (BOFU)
```

**A leva não é um pacote de 5 anúncios soltos, nem 5 variações da mesma imagem.**
Na **copy** é uma história em 5 peças: cada uma fecha o loop que a anterior abriu,
sobe um degrau de consciência (Schwartz: problema → solução → mecanismo → produto →
oferta) e fala com um público mais quente. Na **imagem** é o oposto de clone: 5
formatos de criativo diferentes, cada um com sua referência. Duas levas = dois
ângulos.

**Pré-requisitos** (não começar sem): persona + ângulo ranqueados
([persona-angulo.md](persona-angulo.md)), oferta fechada
(`${CLAUDE_PLUGIN_ROOT}/references/offer-design.md`) e as **promessas** já afiadas
(`${CLAUDE_PLUGIN_ROOT}/references/construcao-de-promessa.md` — os 27 moldes são a
base dos hooks; não inventar hook novo se já tem promessa pronta).

---

## Pipeline

```
1. Pesquisa AMPLA no SwipeFlow (todas as peças, não só o nicho) → extrair ESTRUTURA
2. Página de seleção (HTML) → você marca quais estruturas usar de base   ← trava
3. Matriz: 2 levas de 5 (TOFU→MOFU→BOFU), hooks dos 27 moldes, 1 formato por peça
4. Brief por anúncio (copy + referência própria + prompt JSON)
5. Gerar as 5 EM PARALELO: openai/gpt-image-2/edit sobre a referência de cada uma
6. Salvar em .offer/<oferta>/briefing/ads/
```

---

## 1) Pesquisa ampla de referência (estrutura, não só nicho)

Duas fontes, as duas por MCP (token via env, nunca no arquivo):

| Fonte | Quando | Tools |
|-------|--------|-------|
| **SwipeFlow** | acervo da casa, teardown de oferta | `mcp__swipeflow__*` (skill `swipeflow`) |
| **GetHookd** | busca de **criativo estático** no mercado (Meta ad library) | `mcp__gethookd__search_ads` · `get_ad` · `list_creative_categories` · `search_brands` |

Rodar as duas e juntar num banco só. Se um dos tokens não estiver no env, a fonte
simplesmente não entra — avise e siga com a outra, não pare o processo.

### GetHookd — o que funciona (testado)

**Não montar a chamada na mão — usar o script**, que já faz as duas geos, o retry
do 504, o dedup e valida as combinações de filtro antes de gastar crédito:

```
python3 <plugin>/scripts/ads_search.py \
  --br "dor nas articulacoes idosos" --us "joint pain seniors mobility" \
  --idade 55-70 --faixas 55-64,65 --score winning,optimized \
  --ranking impressions --percentil 50 --ativos --por-marca 1 --colapsar \
  --limit 20 --out .offer/<oferta>/briefing/ads --baixar
```

Sai `banco-referencias.json` (entrada do passo 2) + `refs/<id>.jpg` com `--baixar`.

### Os filtros que mudam o jogo (o "ranking" do Studio)

| Flag | Parâmetro | Por que usar |
|------|-----------|--------------|
| `--faixas 55-64,65` | `age_audience` | **filtra no servidor** pelo público do anúncio; melhor que ranquear depois |
| `--score winning,optimized` | `performance_scores` | `testing=1-40 · scaling=41-60 · growing=61-80 · optimized=81-90 · winning=91+` |
| `--ranking impressions` | `ranking_method` | Ad Rank: `impressions · run_time · duplication · custom` |
| `--percentil 50` | `percentile_floor` | só o Top-X%. **No-op sem `--ranking`** (o script recusa) |
| `--pesos 60,30,10` | `custom_weights` | só com `--ranking custom`, e **tem que somar 100** |
| `--ativos` · `--min-dias 30` | `status` · `run_time` | ainda rodando / já provou tempo de casa |
| `--por-marca 1` · `--colapsar` | `ads_per_brand_limit` · `collapse_variants` | evita 10 peças da mesma marca e paga só criativo distinto |
| `--filtro chave=valor` | qualquer outro | `page_type=vsl_page,quiz_page`, `creative_categories`, `cta_types`, `technologies`, `niche`, `language`, `ad_spend_range`, `gender_audience`… |

Com esses filtros a busca deixa de trazer lixo: no teste, sem eles vinham contas
aleatórias de público 18–65; com eles vieram marcas do espaço certo, 40–240 dias no ar.

### Comportamento real da API (testado — não confie no schema)

- O schema diz que `geo` é CSV (`"US,GB"`), mas **`geo="BR,US"` não trouxe** o
  anúncio que `geo="BR"` sozinho trouxe, e **`geo="ZZ"` (país inexistente) não dá
  erro**. Por isso o script faz **uma busca por geo e junta** — é o que não perde peça.
- `page` vai até 20 (acima é **clampado**, não recusado). `limit` 1–100.
- Custo por **resultado**, não por chamada: `--limit` alto sai caro. A resposta traz
  `remaining_credits` e o script imprime.
- **504 é intermitente** — o script tenta 3×; se uma geo desistir, ele segue com a
  outra e avisa em vez de abortar.
- **Acervo BR é magro** (1 peça BR contra 6–20 US na mesma query). O esqueleto é o
  que importa, não o idioma: pt-BR no BR, inglês no US, e o US carrega o volume.
- Só leitura. `board`/`swipefile`/`brand_profile`/`clone_ad` escrevem no workspace
  do GetHookd — não usar sem o humano pedir.
- **504 é comum:** a API devolve Gateway Timeout de forma intermitente. **Sempre
  com retry** (3 tentativas, ~3s entre elas) antes de considerar que a fonte falhou.
- Custo: ~`0.01` crédito por busca; a resposta traz `used_credits` /
  `remaining_credits` — se `remaining_credits` estiver acabando, avise em vez de
  queimar em buscas largas.
- **Só leitura.** Não usar as tools de `board`/`swipefile`/`brand_profile` (escrevem
  no workspace do GetHookd) sem o humano pedir.

Campos por anúncio que interessam: `primary_image_url` (baixa direto, JPEG real —
é o arquivo do `refs/[ID].jpg` do passo 4), `body`, `cta_text`/`cta_type`,
`days_active`, `ad_spend_range_score`, `age_audience_min/max`, `brand`,
`asset_type`, `display_format`, `share_url`.

**Ranquear referência por público:** `age_audience_min/max` diz pra quem o anúncio
roda. Referência com faixa que **cobre o público-alvo do briefing** vem primeiro —
criativo desenhado pra 25–35 raramente tem o esqueleto certo pro nosso avatar.
Empate: `days_active` alto (rodou muito = aguentou teste) e `ad_spend_range_score`.

Não limitar ao nicho. O objetivo é **roubar estrutura de criativo** de onde
converte — o nicho de origem não importa, o esqueleto importa. No SwipeFlow:

- `list_albums` (browse coleções) + `list_pieces` **sem filtro de `niches`**,
  paginando por `cursor`, pra varrer o acervo.
- `search` também por **termos de estrutura**, não só do produto:
  "depoimento", "antes e depois", "manchete de jornal", "produto na mão",
  "comparação", "checklist", "chamada de dor", "prova em número".
- Filtrar **estáticos**: `get_piece includeAssets=true` / `list_assets` → pegar
  assets `kind` = `image` / `thumbnail` (descartar `video`).

Por peça de referência, extrair a **estrutura** (não a copy literal):

| Campo | O que anotar |
|-------|--------------|
| `url` / `thumb` | link da peça + thumbnail (fonte real) |
| `layout` | onde entra imagem × texto (split, full-bleed, card, print de conversa…) |
| `hook_visual` | o que fisga o olho (rosto, seta, círculo vermelho, antes/depois) |
| `texto_posicao` | headline em cima / embaixo / sobre a imagem |
| `prova` | tipo de prova mostrada (depoimento, número, selo, demonstração) |
| `cta` | como pede o clique |
| `estrutura_nome` | 2–3 palavras que resumem o molde |
| `faixa_publico` | `age_audience_min/max` (GetHookd) — usado pro ranqueamento |

Guardar tudo num banco de referências (com URL — verdade com fonte).

## 2) Página de seleção — **trava: não decidir sem ela**

Gerar `.offer/<oferta>/briefing/ads/selecao-referencias.html` a partir do template
[../assets/selecao-referencias-template.html](../assets/selecao-referencias-template.html):
preencher o array `REFS` com as peças achadas (thumb + fonte + estrutura + hook).

Você abre a página, vê os criativos lado a lado e **marca quais estruturas usar
de base**. A seleção (com a URL da imagem de referência) é o que alimenta o passo 5.
**Não montar os 10 antes de você escolher.**

## 3) Matriz dos 10 — **duas sequências de 5, não dez peças soltas**

Escolher os **2 ângulos** (primário + 1 teste, da rubrica de persona-angulo).
Cada criativo recebe um hook — **puxado dos 27 moldes de promessa** já escritos e
da copy que já temos (VoC do YouTube, brief). Não escrever hook do zero se um
molde/uma frase de VoC já serve.

### A sequência (a mesma para os dois ângulos)

| # | Etapa | Função | Consciência | Público | Loop: abre → fecha |
|---|-------|--------|-------------|---------|--------------------|
| 1 | TOFU | **Dor / clickbait honesto** | problema | frio | abre: "por que isso acontece com você?" |
| 2 | TOFU | **Conteúdo / CPM barato** (cara de post, não de anúncio) | problema→solução | frio + lookalike de quem viu o 1 | fecha o "por quê" → abre: "então tem saída?" |
| 3 | MOFU | **Mecanismo** — como funciona, em 1 frase | solução | engajou/viu 1–2 | fecha "tem saída" → abre: "funciona pra mim?" |
| 4 | MOFU | **Prova** — depoimento · antes→depois · número com fonte | produto | engajou 1–3, visitou site | fecha "funciona pra mim" → abre: "quanto custa / e se não der?" |
| 5 | BOFU | **Oferta + reversão de risco** (garantia na arte) | mais consciente | tocou 3–4, checkout aberto | fecha tudo · CTA direto |

Moldes que costumam servir: **1** validação do medo não-dito · pergunta de auto-ID ·
absolvição — **2** jornada de descoberta · segredo sonegado · número/listicle —
**3** categoria própria · mecanismo nomeado — **4** prova/notícia · contraste
antes→depois — **5** "se… então" + reversão de risco · "mesmo que".

### O formato sai do benchmark; a copy sai dos fundamentos

Não existe lista fechada de formato de criativo. O que vale é o que está rodando:
o passo 1 traz o benchmark, e o formato de cada peça é o que aquela referência
faz — com o nome que descrever melhor (`print-de-comentario-do-tiktok`,
`recorte-de-jornal`, o que for). A única regra é as 5 peças serem diferentes
entre si.

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/ads_copy.py .offer/<oferta> --persona "<persona>"
```

Entrega **material** (dor, fala do avatar, mecanismo, prova, oferta, objeção,
trava — cada um com a fonte), **benchmark** (o que os anúncios no ar dizem, com
CTA e tempo no ar) e **fundamentos** (os 28 moldes de promessa de
`references/construcao-de-promessa.md`, com as lacunas). Hook = molde preenchido
com material real. Frase que o avatar já disse ganha de frase inventada.

`ads_validate.py` não trava formato nem copy: ele **avisa** quando a copy
contraria a referência que a peça declarou (print de conversa com copy de
narrador, gráfico com hook sem número, arte de texto gigante com headline longa)
e quando a etapa destoa. O que trava é leva repetida — mesmo texto primário,
mesmo CTA nas cinco, mesmo hook, mesma referência, mesmo sujeito/paleta/estilo.

### O que REPETE e o que MUDA

| Repete na leva | Muda em cada peça |
|----------------|-------------------|
| o **ângulo** (a leva é um ângulo só) · a oferta · o avatar · a trava de verdade | **etapa do funil** · **formato do criativo** · **referência** · hook · público |

**A costura é de copy, não de imagem.** O criativo N+1 começa respondendo o que N
deixou no ar (loop fecha/abre) e sobe um degrau de consciência — mecanismo nunca
na peça 1, compra nunca antes da 5. Escrever os 5 hooks de uma vez, em ordem: se
der pra embaralhar sem perder sentido, refazer.

**Visualmente, o oposto de clone.** Cada peça tem **formato de criativo diferente**
(depoimento · antes-depois · texto-dominante · produto-em-uso · comparação ·
lista-numerada · ugc-selfie · captura-de-conversa · gráfico-simples ·
close-de-detalhe · demonstração · bastidor) e **referência própria**. Cinco
variações da mesma imagem viram **cluster de Entity-ID no Meta** e entregam pior —
diversidade de criativo é alavanca de entrega, não capricho estético.

**Nenhuma peça é input de outra.** Não existe herança visual, não existe "gerar A2
a partir de A1". As 5 são independentes — e é por isso que a geração **roda em
paralelo**.

No plano, cada criativo declara: `[ângulo] 3/5 · etapa · formato · referência ·
loop que fecha: "…" · loop que abre: "…"`.

## 4) Brief por anúncio

Cada um dos 10 vira um brief executável — template
[../assets/anuncio-brief-template.md](../assets/anuncio-brief-template.md):
copy do anúncio (mínima, é teste) + estrutura de referência escolhida (passo 2) +
**prompt de imagem em JSON** (passo 5).

**Antes de escrever o prompt, analisar a referência de verdade:** baixar o asset
escolhido pra `ads/refs/[ID].jpg` e **ler a imagem** (Read no arquivo). O bloco
`reference_analysis` do prompt sai daí — layout, composição, onde fica o texto,
qual é o elemento de prova, por que aquilo funciona. Prompt escrito só pela URL,
sem olhar, é o que produz criativo que não parece com a referência nenhuma. O gate
do passo 4b exige o arquivo em disco e a análise preenchida.

**O prompt é JSON**, não parágrafo: o validador confere chave por chave, então
campo vago ou esquecido não passa. Schema completo no template; tudo em inglês
exceto `text_on_image.headline`, que é o hook em pt-BR e tem que ser idêntico ao
da copy.

## 5) Gerar a imagem — gpt-image-2 **edit** (usar referência como base)

Motor: **wavespeed** MCP (config em `/root/marketing/.mcp.json`). A key vem **só do
env** — se `WAVESPEED_API_KEY` não estiver carregada, o server **não sobe e as tools
somem sem aviso**. Rode a sessão com o env: `set -a; . .env; set +a; claude`. Sem as
tools `mcp__wavespeed__*`, pare no passo 4 e avise.

Modelo confirmado (testado): **`openai/gpt-image-2/edit`** — também existem
`google/nano-banana/edit`, `bytedance/seedream-v4/edit`,
`wavespeed-ai/flux-kontext-pro`. `size` aceita `1080*1920`, `1024*1536`, `1024*1280`, `1024*1024` — os mesmos que `ads_validate.py` aceita em `aspect`.
Geração leva ~50s; **"The service is busy right now" é comum → retry** (igual ao 504).

### Cada peça, sua referência — e todas em paralelo

```
peça N  →  base = a referência PRÓPRIA dela (refs/<id-da-ref-N>.jpg)
```

Nenhuma peça é input de outra, então **as 5 rodam ao mesmo tempo** (~50s no total
em vez de ~4 min em série). Se uma falhar, regera só ela — as outras não dependem.

Como cada peça sai de uma referência diferente, o mundo visual muda entre elas
(parede, paleta, enquadramento). **Isso é o desenho**, não um defeito. O que amarra
a leva é ângulo + oferta + a costura de copy — nunca a aparência.

**Não fixe paleta.** Cada anúncio pode ser de uma cor diferente, e é assim que se
quer: a paleta de cada peça sai da **referência dela**, junto com o resto da direção
de arte. Fixar paleta (ou fonte, ou cena) por cima de referências distintas é o
caminho conhecido pra dez estruturas no papel virarem um anúncio só no feed — o que
custa entrega, porque peças que se confundem viram cluster de Entity-ID no Meta.
Identidade de marca na leva vem da copy, do ângulo e da oferta; não da cor.

Regra que decorre disso: **a direção de arte é derivada, não inventada.** Paleta,
tipografia, enquadramento, peso de texto e elemento de prova de cada peça saem da
análise da referência daquela peça. Se você se pegar escrevendo um bloco de direção
de arte compartilhado pelas 5 (mesma cena, mesma luz, mesma paleta, mesma fonte),
pare: a diversidade da leva é consequência de fidelidade a referências diferentes,
e some no instante em que um estilo único passa por cima delas.

O caminho principal é **edição de imagem** (`image_to_image`):

```
mcp__wavespeed__image_to_image(
  image: "refs/<ID>.jpg",            // a referência DESTA peça — nunca gen/ de outra
  images: [],
  model: "openai/gpt-image-2/edit",   // confirmado no WaveSpeed
  prompt: "<o objeto JSON do brief, colado inteiro>",
  output_directory: ".offer/<oferta>/briefing/ads/gen"   // obrigatório: o gate lê daqui
)
```

- **Prompt sempre em inglês** (exigência do WaveSpeed), e no schema JSON do brief:
  `reference_analysis` (o que você viu na referência), `subject` com **idade exata**
  + etnia/tom de pele + cabelo + porte + expressão + roupa, `action`, `setting`,
  `lighting`, `camera`, `style`, `text_on_image` (headline em pt-BR + posição +
  tratamento), `palette`, `creative_format` (único na leva), `keep_from_reference`,
  `change_from_reference`, `negative`.
- Sem referência escolhida → `text_to_image` com o mesmo prompt (fallback).
- Salvar cada geração em `.offer/<oferta>/briefing/ads/gen/[ID].png` e linkar no brief.

---

## Travas (não relaxar)

- **Clickbait honesto:** gancho de dor/curiosidade **verdadeiro**. Nunca promessa
  falsa, cura, milagre, nem medo (ex.: medo de cair). Compliance do nicho manda.
- **Framing de vitalidade:** a dor é enquadrada como aspiração (voltar a fazer X),
  nunca "você é velho/incapaz". Palavras banidas: idoso, terceira idade, velhice.
- **Verdade com fonte:** número/depoimento/estudo no criativo só com fonte real
  (ou `[A CONFIRMAR]`). Referência do SwipeFlow sempre com URL.
- **Um desejo + um mecanismo por criativo** (Schwartz). Não empilhar promessa.
- **Continuidade obrigatória (copy):** nenhum criativo entra no plano sem declarar
  qual loop fecha e qual abre. Se der pra embaralhar a ordem sem perder sentido,
  volta pro passo 3.
- **Diversidade obrigatória (imagem):** formato de criativo, referência e hook
  **diferentes** entre as 5. Duas peças que se confundem no feed = uma volta.
- **Oferta digital não mostra produto físico** — em peça nenhuma. O modelo põe um
  potinho na cena só porque a referência tinha um. O gate detecta digital × físico
  pelo briefing (pela forma do produto, não pelo veículo: "vídeo/curso" aparece em
  todo brief) e exige a proibição no `negative`. Suplemento roda com `--fisico`.
- **Formato `depoimento` é armadilha sob a trava de verdade:** só use com depoimento
  real, com URL em `Fonte da frase` (o validador exige). Sem asset aprovado, troque
  o formato — o modelo preenche o card de citação com pessoa inventada.
- **Direito de imagem:** a referência é **estrutura**, não a pessoa **nem o produto**
  — o edit gera pessoa nova e nunca reaproveita rosto, depoente **ou embalagem/rótulo
  de terceiro**. Aconteceu no teste: o edit trouxe o **frasco de outra marca** da
  referência pro nosso criativo, mesmo com `change_from_reference` e
  `negative: no logos of other brands`. O `negative` **não é garantia** — quem pega
  isso é o passo 6, olhando a imagem. Peça com produto/marca de terceiro = descartar.

## 4b) Gate automático (antes de gastar geração)

```
python3 <plugin>/scripts/ads_validate.py .offer/<oferta>/briefing/ads
```

Confere os 10 briefs contra o briefing da oferta: campo em branco, placeholder do
template, sequência 1→5, etapa vs. posição. E o **prompt JSON** chave por chave:
schema completo (inclusive `reference_analysis`, com o arquivo da referência
existindo em disco), `subject.age` inteiro **dentro do público-alvo do briefing**,
`text_on_image.headline` == hook da copy, tudo em inglês fora da headline,
`negative` com as travas mínimas, `aspect` válido, `creative_format` batendo com o
brief. No nível da leva: **formato, referência e hook diferentes entre as 5**, um
ângulo por leva, e `keep_from_previous_ad` recusado (não existe herança entre peças).
Mais: linguagem proibida, número sem fonte, peça 5 com nome da oferta + garantia.
**Exit ≠ 0 = não gera.** O script é a autoridade; não vale "revisei e está ok".
Não é honra: um hook `PreToolUse` em `mcp__wavespeed__*` roda esse mesmo validador
e **bloqueia a chamada** quando o alvo está em `briefing/ads`. Fora dessa pasta o
hook não interfere.

## 6) Página de aprovação — **trava: nada sobe sem você ver**

Gerar `.offer/<oferta>/briefing/ads/selecao-geradas.html` do **mesmo** template do passo 2
([../assets/selecao-referencias-template.html](../assets/selecao-referencias-template.html)),
só que o array `REFS` aponta pros PNGs de `gen/` (thumb = arquivo gerado, fonte = ID
do brief). Você marca **aprovado**; o que não for marcado volta pro passo 5 com o
ajuste anotado no campo *Resultado* do brief. Sem essa página, não existe iteração —
é onde 8 de 10 criativos ruins morrem.

**Olhar cada imagem procurando estas 5 coisas** (o validador não vê pixel):
0. **Depoimento/nome/cidade inventados** — o modelo assina "Fulana, 62 anos, BH"
   sozinho, inclusive quando a copy dizia `[A CONFIRMAR]`. Descartar na hora.
1. **Produto/marca/rótulo de terceiro** vazando da referência → descartar na hora.
2. **Clone** — duas peças que parecem a mesma imagem. Diversidade é o ponto:
   se A2 e A3 se confundem no feed, uma das duas volta pro passo 4 com outro formato.
3. **Texto ilegível ou com erro** na headline (o modelo escreve certo na maioria das
   vezes, não sempre; e acento pode cair).
4. **Fragilidade** — postura/expressão que vira "coitadinha" em vez de vitalidade.

Como nenhuma peça depende da outra, dá pra aprovar/regerar cada uma isolada.

## Saída — `.offer/<oferta>/briefing/ads/`

```
.offer/<oferta>/briefing/ads/selecao-referencias.html     galeria pra você escolher (passo 2)
.offer/<oferta>/briefing/ads/plano-criativos-[produto].md  matriz dos 10 + hooks
.offer/<oferta>/briefing/ads/anuncio-[ID].md               brief por anúncio (passo 4)
.offer/<oferta>/briefing/ads/refs/[ID].jpg           referência baixada e LIDA (passo 4)
.offer/<oferta>/briefing/ads/selecao-geradas.html    aprovar/regerar as imagens (passo 6)
.offer/<oferta>/briefing/ads/gen/[ID].png                  imagem gerada (passo 5)
```

Cross-ref: [persona-angulo.md](persona-angulo.md) · `${CLAUDE_PLUGIN_ROOT}/references/construcao-de-promessa.md` · skill `swipeflow` · `${CLAUDE_PLUGIN_ROOT}/references/offer-design.md`
