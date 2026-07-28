---
name: offer-research
description: >
  Use when researching or briefing an offer before writing VSL, advertorial,
  sales page, or long-form sales copy — product/niche without a ready brief,
  "research de oferta", "briefing de oferta", "design da oferta", "montar oferta",
  cartas de vendas clássicas, "swipes antigos" no sentido DR clássico, mechanism
  research, Hormozi stack/garantia, or handoff into vsl-copywriting / advertorial-copy.
---

# Offer Research — research + **design da oferta** + brief

**Primeiro passo de qualquer oferta no plugin.**  
Sem esta skill (ou brief equivalente com **oferta fechada**), **não** se escreve  
VSL nem advertorial.

O deliverable não é “lista de swipes”. É um **brief com oferta desenhada**  
(Hormozi) pronto para o veículo (VSL/advertorial).

**Não escreve a peça final.**

**Orientação:** `${CLAUDE_PLUGIN_ROOT}/README.md`  
**Gate de oferta:** `${CLAUDE_PLUGIN_ROOT}/references/offer-design.md`  
Context-mode: `source: offer-copy-howto` / `offer-copy-research` / `offer-copy-books`.

## Tese de trabalho

```
Research de mercado     → o que o desejo e o mercado ensinam
★ Persona + Ângulo ★    → pra quem e por qual porta de entrada (nº definido com o usuário)
★ Design da oferta ★    → o trabalho principal (value equation + stack + garantia)
Brief de persuasão      → como vender essa oferta
→ confirmação humana
→ vsl | advertorial     → veículos (não reinventam o deal)
```

Copy ensina: **oferta > criativo > tráfego**. Ver biblioteca § Hormozi + stack canônico.

---

## Fontes (prioridade)

| Prioridade | Fonte | Skill | Quando |
|------------|--------|--------|--------|
| **0 — gente real (VoC)** | **Comentários do YouTube** | Apify MCP (`streamers/youtube-scraper` + `streamers/youtube-comments-scraper`) | **Sempre antes de persona/avatar** — busca vídeos do nicho e puxa comentário real do avatar. Ver [voz-do-cliente-youtube.md](references/voz-do-cliente-youtube.md) |
| **1 — obrigatório p/ DR** | **Cartas de vendas clássicas** | `classic-sales-letters` | Sempre em offer-research de copy longa; **sempre** se o user pedir clássicos / Halbert / “swipes antigos” de carta |
| **1.b — swipe pontual** | **Oferta que o usuário viu** (VSL/página/anúncio) | Firecrawl (`firecrawl-scrape`) ou copy colada | Quando o usuário traz uma oferta específica que topou. Vira teardown. Ver [oferta-scrap.md](references/oferta-scrap.md) |
| **2 — mercado atual VSL** | SwipeFlow MCP | `swipeflow` | VSL modernas, mecanismos do nicho agora |
| **2.b — criativos estáticos** | SwipeFlow (format=anuncios, assets image) | `swipeflow` | Referência de anúncio estático do nicho → alimenta o plano de 10 criativos. Ver [plano-criativos-estaticos.md](references/plano-criativos-estaticos.md) |
| **3 — design** | Hormozi + offer-design | (este skill + ref) | **Sempre** — gate antes do handoff |

```
Camada 0 (gente real)
  + VoC: comentários reais do YouTube (avatar em vídeos do nicho)
Camada 1 (usuário)
  + Clássicos DR (cartas de venda)
  + SwipeFlow (VSL/mecanismo atual) se disponível
  + paper se claim científico
  → ★ Persona + Ângulo (frases literais saem da VoC)
  → ★ Design da oferta (Hormozi)
  → Brief de oferta → vsl-copywriting | advertorial-copy
```

**“Swipes antigos” neste plugin = cartas/ads clássicos de direct response.**

---

## Pré-requisitos

### A) Classic sales letters (sem MCP)

- Skill **`classic-sales-letters`**
- Firecrawl + índice curado (swiped.co/classics, Halbert letter, etc.)
- Ver `classic-sales-letters/references/classic-index.md`

### B) SwipeFlow (MCP, se conectado)

- `https://app.swipeflow.com/api/mcp` · `SWIPEFLOW_MCP_TOKEN`
- Skill **`swipeflow`** · recovery em search-recovery.md
- Não scrapar app.swipeflow.com

Se clássicos falharem (rede/scrape): usar índice + 2–3 pieces do catálogo com
análises públicas; **não** pular clássicos silenciosamente.

---

## Workflow

### Step 0 — Input comercial (Camada 1)

**Primeiro:** preencher o [checklist inicial](assets/checklist-inicial.md) com o
usuário — produto, público, oferta bruta, travas do nicho, fontes a rodar e nº de
personas/ângulos. Salvar em `.offer/<oferta>/briefing/oferta-[produto]-checklist.md`. Sem o
checklist fechado, não roda research.

Produto, nicho, público, oferta **bruta**, formato alvo (vsl/advertorial/ambos), CTA.  
Ler `briefing/docs/voz.md`, `avatar.md`, `objecoes.md` se existirem.

**Perguntar se o usuário tem alguma oferta que viu** (URL ou copy colada) pra usar
como fonte — se sim, rodar [oferta-scrap.md](references/oferta-scrap.md) e salvar o
teardown em `.offer/<oferta>/briefing/swipe-oferta-[nome].md` antes da síntese.

Perguntar se o foco é:

- **A)** carta/estrutura clássica DR  
- **B)** VSL/ads do mercado atual  
- **C)** os dois (default)

### Step 1 — Scope

- **Clássicos:** N=4–6 (Halbert + Schwartz + 2–4 alinhados ao nicho)  
- **SwipeFlow:** N=5–6 se mercado atual  

### Step 2 — Catalog clássicos (primeiro)

Seguir **`classic-sales-letters`**:

1. Abrir `classic-index.md`  
2. Firecrawl search/scrape em swiped.co + full-text sources  
3. Shortlist com diversidade de lead type  

### Step 3 — Catalog mercado atual (se B ou C)

**SwipeFlow:** search/list_pieces/albums — keyword curta, validar niche.

### Step 4 — Shortlist + hydrate

- Clássicos → ficha em `extraction.md`  
- SwipeFlow → fetch/get_piece (resumo, sem transcript wall)  
- Cruzar: o que o clássico ensina vs o que o mercado atual saturou  

### Step 5 — Briefs intermediários de research

1. **Classic swipe brief** (patterns de carta)  
2. **SwipeFlow brief** (se houver)  
3. **Síntese** — estrutura clássica + mecanismo atual  

### Step 5.5 — ★ Persona + Ângulo (antes da oferta)

Com o research na mão, **antes** de desenhar a oferta. **Pergunte primeiro ao
usuário quantas personas e quantos ângulos** ele quer (não é fixo; se não tiver
preferência, sugira 3–5 personas / ≥5 ângulos e confirme).

**Antes disso, rode a VoC do YouTube** (Camada 0): busca vídeos do nicho e puxa
comentários reais do avatar. Sem isso, as personas não têm frase literal com
fonte. Método: [voz-do-cliente-youtube.md](references/voz-do-cliente-youtube.md)
→ salva `.offer/<oferta>/briefing/voz-do-cliente-[nicho].md`.

1. **Personas** do público — recortes reais da VoC (não inventadas), com frases
   literais **+ fonte** (URL do vídeo de onde saiu o comentário). Marcar a **âncora**.
2. **Matriz de ângulos** cobrindo tipos diferentes (mecanismo, aspiração, inimigo
   comum, custo da inação, prova, identidade) — cada um com persona-alvo, promessa,
   lead type, awareness.
3. **Escolher** ângulo primário (roda 1º) + 1–2 pra testar, via rubrica.

Método: `${CLAUDE_PLUGIN_ROOT}/skills/offer-research/references/persona-angulo.md`.
Deliverable standalone no formato padrão
[assets/personas-angulos-template.md](assets/personas-angulos-template.md)
→ salva `.offer/<oferta>/briefing/oferta-[produto]-personas-angulos.md`.
Trava: frase literal só com fonte real (ou `[A CONFIRMAR]`); ângulo vende
benefício/aspiração, nunca incapacidade.
Persona-âncora + ângulo primário **alimentam o design da oferta** (dream outcome,
stack e nome saem alinhados).

### Step 6 — ★ Design da oferta (obrigatório)

Seguir **`${CLAUDE_PLUGIN_ROOT}/references/offer-design.md`** e Hormozi na biblioteca.

Preencher e **passar o gate** antes do brief final:

1. **Value Equation** — dream outcome × likelihood / time × effort  
1b. **Promessa-âncora + 3–5 variações** — afie o dream outcome numa frase forte (passe no Teste de força). Moldes: `${CLAUDE_PLUGIN_ROOT}/references/construcao-de-promessa.md`  
2. Problemas no caminho do resultado → soluções → **Trim & Stack**  
3. Core + **3–5 bônus nomeados** com valor em R$  
4. **Garantia** trabalhada (não só “30 dias”)  
5. Preço + âncora + **reason-why**  
6. Escassez só se real  
7. **Nome da oferta** / category of one  

Anti-padrões: stack genérico; claim > prova; 12 bônus em low ticket; pular este step.

### Step 7 — Complementos

Paper, VoC, compliance — só gaps.  
Alimentam **likelihood** e prova da oferta, não substituem o design.

### Step 8 — Brief de oferta (deliverable)

Template: [assets/offer-brief-template.md](assets/offer-brief-template.md)

Obrigatório:

1. Produto + **oferta desenhada** (equação + stack + garantia + nome)  
2. **Personas + âncora** + aprofundamento da âncora  
3. **Ângulo primário** (+ variações a testar) + awareness + sophistication + **lead type**  
4. UMP + UMS + nome chiclete  
5. Objeções  
6. Prova (claim ≤ prova)  
7. Hooks  
8. Formato vsl/advertorial  
9. **Fontes clássicas** (URLs) + SwipeFlow se usado  
10. **Padrões dos clássicos** (o que roubar na estrutura)  
11. Handoff  

### Step 8b — Human Pass no brief (leve, automático)

Antes de salvar, passar **anti-ai-writing + humanizer** só em trechos narrativos:

- Hooks candidatos  
- Nomes / promessas dos ângulos  
- Stealables / “o que roubar”  
- Frases das personas / autoimagem  
- Frases da value equation / garantia (tom humano)

**Não** reescrever: IDs, URLs, tabelas de prova, nomes de estudo, paths de arquivo.  
Ver [human-pass.md](${CLAUDE_PLUGIN_ROOT}/references/human-pass.md).

### Step 8c — Plano de 10 criativos estáticos (quando for rodar mídia)

Toda oferta que sobe leva **10 criativos estáticos**: **2 ângulos × leva de 5**, e
cada leva é **1 ângulo** subindo o funil — `1 dor · 2 conteúdo`
(TOFU) → `3 mecanismo · 4 prova` (MOFU) → `5 oferta+garantia` (BOFU). Cada peça
fecha o loop da anterior **na copy**, mas tem **formato de criativo e referência
próprios** — leva de clones vira cluster de Entity-ID no Meta e entrega pior, e por
isso as 5 geram **em paralelo**. Escolher os 2 ângulos da matriz, pesquisar
referência de estático no SwipeFlow (format=anuncios, assets image) e montar a
matriz. Método: [plano-criativos-estaticos.md](references/plano-criativos-estaticos.md)
→ salva `.offer/<oferta>/briefing/ads/plano-criativos-[produto].md` (mesma pasta dos briefs
e das imagens). Pipeline completo, com as duas travas humanas: `/offer-copy:ads`.

### Step 9 — Salvar + handoff

`.offer/<oferta>/briefing/oferta-[produto]-[angulo]-brief.md`

É **esse** o path que `/vsl`, `/advertorial` e `/ads` leem. Sem nome de oferta
ainda → `.offer/nova-oferta/`; nome fechou → `mv .offer/nova-oferta .offer/<nome>`.  

Confirmar com o usuário **a oferta** (não só “mecanismo ok?”):

1. Deal (o que leva / preço / bônus)  
2. Value equation em 2 frases  
3. Garantia  
4. Mecanismo (nome chiclete)  
5. Formato da peça  

→ `vsl-copywriting` ou `advertorial-copy`  
(essas skills rodam **Human Pass full** automaticamente na peça).

---

## Red flags

- Pular **design da oferta** e ir direto para hooks/peça  
- Pular clássicos quando o user pediu Halbert / carta de vendas / swipes antigos DR  
- Inventar trechos de cartas famosas  
- Mecanismo inventado sem fonte (clássico, swipe ou paper)  
- Stack vazio ou “frete + e-book” sem valor nomeado  
- Entregar VSL/advertorial sem Human Pass  

## Cross-refs

- Gate: [../../references/offer-design.md](../../references/offer-design.md)  
- `classic-sales-letters` · `swipeflow`  
- `vsl-copywriting` · `advertorial-copy`  
- Human auto: `anti-ai-writing` · `humanizer` · `dumbify` · `storytelling`  
- [voz-do-cliente-youtube.md](references/voz-do-cliente-youtube.md) — VoC real: comentários do YouTube via Apify (Camada 0, antes da persona)  
- [oferta-scrap.md](references/oferta-scrap.md) — teardown de uma oferta que o usuário viu (Firecrawl ou copy colada)  
- [research-playbook.md](references/research-playbook.md)  
- [persona-angulo.md](references/persona-angulo.md) — método de persona + ângulo (nº definido com o usuário)  
- [human-pass.md](${CLAUDE_PLUGIN_ROOT}/references/human-pass.md)  
- [biblioteca-livros-copy.md](references/biblioteca-livros-copy.md) — Hormozi, Great Leads, Schwartz, Halbert, Caples…  
