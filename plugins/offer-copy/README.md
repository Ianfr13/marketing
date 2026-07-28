# offer-copy

Plugin de **oferta + copy**: pesquisa (**VoC do YouTube** + clássicos + SwipeFlow) → **desenha a oferta** (Hormozi) → brief confirmado pelo humano → escreve o veículo (VSL ou advertorial) → **Human Pass automático**.

## Fluxo (offer-first)

```
0. /offer-copy:offer-init
   cria o workspace .offer/ (briefing · rascunhos · aprovadas) + orientação

1. /offer-copy:offer-research
   ✅ checklist inicial — produto, público, oferta bruta, travas, fontes, nº personas/ângulos
   ★ VoC do YouTube — busca vídeos do nicho e puxa comentário real do avatar (Apify)
   (opcional) oferta que você viu → teardown (Firecrawl ou copy colada)
   research de mercado (clássicos + SwipeFlow)
   → ★ persona + ângulo (nº que você escolher na hora — doc standalone no formato padrão)
   → ★ design da oferta (Value Equation + stack + garantia)
   → brief de persuasão
   → plano de 10 criativos estáticos (2 ângulos × 5: 2 TOFU → 2 MOFU → 1 BOFU, formatos distintos) — quando for rodar mídia
   → confirmação humana da OFERTA

2. /offer-copy:vsl  OU  /offer-copy:advertorial
   escreve o veículo → Human Pass automático → salva

3. Human Pass (sempre, automático):
   storytelling? → dumbify? → anti-ai-writing → humanizer → voz.md
```

**Regra dura:** sem Value Equation + stack + garantia fechados, a peça **não** começa.

- Gate: `${CLAUDE_PLUGIN_ROOT}/references/offer-design.md`
- Construção de promessa (moldes + teste de força): `${CLAUDE_PLUGIN_ROOT}/references/construcao-de-promessa.md`
- Human Pass: `${CLAUDE_PLUGIN_ROOT}/references/human-pass.md`
- Formato quiz→VSL (opcional): `${CLAUDE_PLUGIN_ROOT}/references/formato-quiz-vsl.md`
- Estrutura de página de vendas (16 blocos low-ticket): `${CLAUDE_PLUGIN_ROOT}/references/estrutura-pagina-vendas.md`
- Estrutura de quiz (funil diagnóstico→oferta, 13 fases): `${CLAUDE_PLUGIN_ROOT}/skills/offer-research/references/estrutura-quiz.md` (+ exemplo real `exemplo-quiz-durinha.md`, + template HTML pronto `references/template-quiz.html`)
- VoC do YouTube: `${CLAUDE_PLUGIN_ROOT}/skills/offer-research/references/voz-do-cliente-youtube.md` — precisa dos actors Apify `streamers/youtube-scraper` + `streamers/youtube-comments-scraper` no `.mcp.json` (reconectar o MCP após adicionar)

## Comandos

Instalado como plugin, os comandos ficam **namespaced**: `/offer-copy:offer-init`,
`/offer-copy:ads`, e assim por diante. Os nomes curtos abaixo só funcionam se você
criar aliases no projeto.

| Comando | O que faz |
|---------|-----------|
| `/offer-copy:offer-init` | Cria o workspace `.offer/` (briefing · rascunhos · aprovadas) + orientação. Rodar 1x por oferta, antes de tudo. |
| `/offer-copy:offer-research` | Research + **design da oferta** (gate) + brief. Sempre o 1º passo. |
| `/offer-copy:vsl` | Escreve VSL (Método Derick) — só com oferta + brief confirmados. Human Pass automático. |
| `/offer-copy:advertorial` | Escreve advertorial (método Felipe) — só com oferta + brief confirmados. Human Pass automático. |
| `/offer-copy:ads` (gate automático: hook `PreToolUse` em `mcp__wavespeed__*` roda `scripts/ads_validate.py` e **bloqueia a geração** se algum brief da leva tiver erro) | 10 criativos estáticos: **2 levas de 5** (dor → conteúdo → mecanismo → prova → oferta; TOFU→MOFU→BOFU), cada peça num **formato de criativo diferente** com referência própria. Pesquisa → você escolhe as estruturas → matriz → **rota A** (brief JSON → wavespeed, pra foto realista) ou **rota B** (SVG → PNG, pra peça carregada de texto e carrossel) → você aprova/regera. O validador detecta a rota sozinho. |
| — (script `scripts/ads_copy.py`) | Puxa a matéria-prima da copy dos documentos da oferta (dor, fala do avatar, mecanismo, prova, oferta, objeção, trava) com a fonte de cada item. Roda antes de escrever os hooks. `<dir> --persona "<apelido>"` recorta por persona — persona que não casa em nenhum doc é erro (exit 1), não material das outras. |
| `/offer-copy:human-pass` | Reaplica os filtros humanos (anti-ai, humanizer, dumbify, storytelling) num texto já escrito. |

## Skills (auto-load namespaced `offer-copy:*`)

| Skill | Quando |
|-------|--------|
| `offer-copy:offer-research` | 1º passo — research + design da oferta + brief |
| `offer-copy:classic-sales-letters` | Cartas DR clássicas (auto-trigger) |
| `offer-copy:swipeflow` | VSL do mercado atual via MCP (auto-trigger) |
| — (MCP `gethookd`) | Referências de **criativo estático** pro passo 1 do `/offer-copy:ads` — `search_ads(ad_format="image")` em duas buscas (`geo="BR"` + `geo="US"`), só leitura, retry no 504. Token: `GETHOOKD_MCP_TOKEN` no env |
| `offer-copy:vsl-copywriting` | Escrever VSL, após oferta + brief |
| `offer-copy:advertorial-copy` | Escrever advertorial, após oferta + brief |
| `offer-copy:anti-ai-writing` | Filtro anti-slop (auto) |
| `offer-copy:humanizer` | Remove AI-isms (auto) |
| `offer-copy:dumbify` | Leitura fácil 55+ (auto) |
| `offer-copy:storytelling` | Narrativa/script (auto em VSL) |

## Regras de marca e conteúdo

- Nunca: idoso, terceira idade, velhice, milagre, cura
- Claim ≤ prova (Bencivenga); números sempre com fonte
- Um desejo + um mecanismo por peça (Schwartz)
- Escassez só se real; não inventar depoimento/estudo
- Token MCP nunca em log ou brief

## Context-mode (para o modelo)

Skills e refs são longas — **buscar** no FTS5 em vez de reler tudo inteiro.

| source | Conteúdo | Quando procurar |
|--------|----------|------------------|
| `offer-copy-howto` | Fluxo geral, comandos, gate | Fluxo geral / comandos / "perdi o mapa" |
| `offer-copy-research` | offer-research: schema, template, steps | Steps do research / do brief |
| `offer-copy-classics` | classic-index, cartas DR clássicas | Lista de cartas clássicas |
| `offer-copy-swipeflow` | tools + search-recovery SwipeFlow | Tools SwipeFlow / MCP |
| `offer-copy-vsl` | vsl-copywriting, método Derick | Blocos Derick / gate VSL |
| `offer-copy-advertorial` | advertorial-copy, compliance | Método Felipe / compliance |
| `offer-copy-human` | human-pass, anti-ai, humanizer | Ordem do Human Pass |
| `offer-copy-books` | biblioteca-livros-copy.md | Hormozi / Schwartz / Caples / Great Leads |

Exemplo de call:

```
ctx_search({
  source: "offer-copy-howto",
  queries: [
    "design da oferta gate",
    "pesquisa primeiro",
    "Human Pass automático",
    "comandos offer-research vsl"
  ],
  limit: 4
})
```

## Regras duras (context-mode)

1. Uma call com várias `queries` no array — nunca uma call por pergunta.
2. Só abrir o arquivo se o snippet retornado não bastar.
3. Nunca indexar secrets, `node_modules`, `.firecrawl`.

## Instalação

Claude Code (marketplace `douravita`, no repo `Ianfr13/marketing`):

```
/plugin marketplace add Ianfr13/marketing
/plugin install offer-copy@douravita
```

Grok:

```bash
grok plugin install ./plugins/offer-copy --trust
```

## Saídas Douravita

| Artefato | Path |
|----------|------|
| Checklist inicial (intake) | `.offer/briefing/oferta-[produto]-checklist.md` |
| VoC do YouTube (comentários reais) | `.offer/briefing/voz-do-cliente-[nicho].md` |
| Swipe de oferta (teardown do que você viu) | `.offer/briefing/swipe-oferta-[nome].md` |
| Personas × ângulos (doc standalone) | `.offer/briefing/oferta-[produto]-personas-angulos.md` |
| Brief (com oferta) | `.offer/briefing/oferta-[produto]-[angulo]-brief.md` |
| Anúncios de teste (10 criativos) | `.offer/briefing/ads/` — `selecao-referencias.html` · `plano-criativos-[produto].md` · `anuncio-[ID].md` · `gen/[ID].png` |
| VSL | `.offer/rascunhos/[produto]-vsl-rascunho.md` |
| Advertorial | `.offer/rascunhos/*-advertorial-*-rascunho.md` |
| Peça aprovada (final) | `.offer/aprovadas/[produto]-[peça]-final.md` |

Cada oferta tem a **própria pasta** `.offer/<oferta>/` (várias convivem) — os paths
da tabela acima são relativos a ela. Sem nome ainda → `.offer/nova-oferta/`; nome
fechou no research → `mv .offer/nova-oferta .offer/<nome>`. Mapa completo em `.offer/README.md`.
