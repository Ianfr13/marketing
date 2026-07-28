---
name: classic-sales-letters
description: >
  Use when researching classic sales letters / direct mail masters — cartas de
  vendas clássicas, Halbert, Schwartz, Hopkins, Caples, Ogilvy, Bencivenga,
  Sugarman, "swipes antigos" no sentido de clássicos DR, not Meta ads. Also when
  offer-research needs classic letter patterns for VSL/advertorial structure.
---

# Classic Sales Letters — cartas de venda dos clássicos

Biblioteca de **cartas de vendas e ads clássicos de direct response** (pré-internet
e DR print/mail).

**Não há MCP dedicado.** A pesquisa usa:

1. **Catálogo curado** (índice nesta skill)  
2. **Firecrawl** search + scrape em arquivos públicos  
3. Sites âncora: [swiped.co/classics](https://swiped.co/classics/),
   [thegaryhalbertletter.com](https://www.thegaryhalbertletter.com/),
   person pages em swiped.co, análises com texto integral quando existirem  

**Não confundir com:**

| Produto | O que é |
|---------|---------|
| SwipeFlow | VSLs modernas + transcript (outra skill) |
| swipefile.com | Blog de exemplos de marketing |
| **Esta skill** | **Cartas/ads clássicos DR** |

---

## Pipeline

### 1. Scope

Lock:

- **Intent:** lead patterns / full letter structure / bullets / offer stack / proof style  
- **Nicho do projeto** (ex. health, money, bizop) — para filtrar clássicos transferíveis  
- **Autores** (opcional): Halbert, Schwartz, Hopkins…  
- **N** deep-dive (default **4–6** clássicos; mínimo 3)

### 2. Catalog — descobrir cartas

**Ordem preferida:**

| Passo | Ação |
|-------|------|
| A | Abrir [references/classic-index.md](references/classic-index.md) — escolher 3–6 títulos alinhados ao nicho/intent |
| B | Firecrawl `search` com `"sales letter" + autor + título` ou `site:swiped.co person name` |
| C | Browse âncoras: `https://swiped.co/classics/`, `https://swiped.co/person/{slug}/`, `https://swiped.co/types/sales-letter/` |
| D | Se faltar texto integral: buscar transcript/breakdown em blogs legítimos / archive.org |

**Firecrawl (padrão do repo marketing):**

```bash
firecrawl search "Coat of Arms Halbert full letter" --limit 5 -o .firecrawl/classic-....json
firecrawl scrape "<url>" -o .firecrawl/classic-....md
```

### 3. Shortlist

Preferir:

1. Texto legível (OCR/transcrição) ou análise com **estrutura completa**  
2. Relevância ao nicho (health/info/money)  
3. Diversidade de **lead type** (story, secret, offer, proclamation…)  
4. Diversidade de autor (não 5 só Ogilvy)

Uma linha “por quê” por carta.

### 4. Hydrate + extrair

Por carta, preencher ficha (mesmo se a página for só imagem + study):

```
Título / autor / ano (aprox)
Formato: 1-page letter | multipage | print ad | magalog
Headline / abertura
Lead type (Masterson/Forde ou similar)
Problema / desejo canalizado
Mecanismo ou big idea (se houver)
Prova (depoimento, autoridade, demo, garantia)
Oferta / preço / stack
Close / PS / CTA
Gatilhos (escassez real, personalização, envelope, etc.)
O que roubar para o nosso brief (1–3 ângulos)
Source URL
```

Se só houver **imagem** no swiped.co: extrair do “Swipe Study” + buscar texto em fonte secundária; marcar “texto parcial”.

**Nunca** colar a carta inteira no chat se for longa — resumo estruturado + citação curta (1–3 trechos).

### 5. Deliverable — classic swipe brief

1. **Scope** — intent, N, autores  
2. **Patterns dos clássicos** — leads, prova, close, PS, personalização  
3. **Mapa por etapa de copy** (headline → lead → body → proof → offer → close) com exemplos de qual carta  
4. **Por carta** — ficha resumida + 1 “stealable”  
5. **Transferência pro produto atual** — o que aplicar / o que NÃO copiar (compliance, era)  
6. **Sources** — URLs  

---

## Como usar com offer-research

Quando o usuário pede **carta de vendas / clássicos / swipes antigos DR**:

1. Rodar **esta skill** (obrigatório)  
2. Rodar **SwipeFlow** se quiser VSL modernas do nicho  

O brief de oferta deve ter seção **“Padrões dos clássicos”** com fontes.

---

## Regras

- Crédito ao autor e URL da fonte  
- Não inventar trechos de cartas famosas de memória se der para scrape  
- Preferir fontes estáveis (swiped.co, thegaryhalbertletter.com, análises citadas)  
- Adaptar linguagem à Douravita (55+, sem milagre) — o clássico ensina **estrutura**, não tom de 1970  
- Direitos: uso para **estudo/modelagem**; não republicar carta integral como se fosse sua  

## Red flags

- 5 Ogilvy car ads quando o produto é nutra 55+  
- Claim “Halbert disse X” sem source  
- Colar letter wall-of-text no brief  

## Refs

- [classic-index.md](references/classic-index.md) — catálogo curado  
- [extraction.md](references/extraction.md) — ficha + map para Derick/Felipe  
- [sources.md](references/sources.md) — URLs âncora e search recipes  
