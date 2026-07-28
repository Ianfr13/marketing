# Oferta-scrap — capturar uma oferta que você viu (swipe pontual)

Quando o usuário **viu uma oferta** (VSL, página de vendas, advertorial, anúncio,
LP de concorrente) e quer usá-la como **fonte**. Vira um teardown estruturado que
alimenta persona/ângulo e, principalmente, o **design da oferta** (mecanismo,
promessa, stack, garantia, preço).

Diferente das outras fontes:
- **classic-sales-letters** = cartas DR clássicas (atemporais).
- **swipeflow** = catálogo curado de VSL do mercado, via MCP.
- **oferta-scrap** = uma oferta **avulsa** que o usuário topou agora e trouxe.

Não é o deal final — é insumo. Nunca copiar claim/estrutura que fura o compliance
Douravita (cura, milagre, medo de cair, "idoso/incapaz").

## Entrada (2 modos)

1. **URL** → scrape com Firecrawl (skill `firecrawl-scrape`; CLI `firecrawl`).
   Página de vendas/advertorial costuma render em markdown limpo.
   VSL em vídeo: peça ao usuário a **transcrição** (ou legenda) — o scrape pega só a LP.
2. **Copy colada** → o usuário cola o texto/roteiro. Pula o scrape.

Sempre registrar a **fonte** (URL + data) no doc. Sem PII de terceiros.

## Extração — teardown da oferta

Leia a oferta e preencha o teardown. O que não estiver explícito na peça marca
`[A CONFIRMAR]` — não invente número/preço/estudo que a oferta não mostrou.

Foque em **o que dá pra roubar de estrutura** (não plágio de copy):

- **Grande ideia / ângulo** — a porta de entrada da peça.
- **Mecanismo do problema (UMP)** — que causa "nova" ela culpa.
- **Mecanismo da solução (UMS)** — nome chiclete, como age, herói (ingrediente/método).
- **Promessa central / dream outcome** — o que ela promete de resultado.
- **Lead type** (Great Leads: Offer/Promise/Problem/Secret/Proclamation/Story) + **awareness** + **sophistication** (1–5).
- **Oferta (deal):** preço, kits, bônus/stack, garantia, escassez.
- **Prova usada:** estudo, autoridade, depoimento, número, selo.
- **Objeções que quebra** — e como quebra.
- **Hooks/headlines fortes** — 2–5 linhas literais que valem estudar.
- **Estrutura/sequência** — a ordem do argumento (lead → mecanismo → prova → oferta → garantia → CTA).
- ✅ **O que roubar** (estrutura, ângulo, ordem de prova).
- ⚠️ **O que NÃO copiar** (claim/tom que fura compliance ou o framing de vitalidade).

## Saída — salvar em `.offer/<oferta>/briefing/swipe-oferta-[nome].md`

```markdown
# Swipe de oferta — [nome/concorrente]

> Fonte: [URL] · capturado em [data] · tipo: [VSL/página/advertorial/anúncio/LP]
> Modo: [scrape Firecrawl / copy colada / transcrição]

## Grande ideia / ângulo
…

## Mecanismos
- UMP (problema): …
- UMS (solução, nome chiclete): …

## Promessa / dream outcome
…

## Lead & awareness
- Lead type: … · Awareness: … · Sophistication: …

## Oferta (deal)
- Preço/kits: … · Bônus/stack: … · Garantia: … · Escassez: …

## Prova
| Tipo | Asset | Fonte |
|------|-------|-------|
| | | |

## Objeções que quebra
| Objeção | Como quebra |
|---------|-------------|
| | |

## Hooks/headlines (linhas literais)
1. "…"
2. "…"

## Estrutura (sequência)
lead → mecanismo → prova → oferta → garantia → CTA (ajuste ao real)

## ✅ O que roubar (estrutura)
- …

## ⚠️ O que NÃO copiar (compliance / vitalidade)
- …
```

## Handoff

O teardown entra na **Camada 2** do brief (síntese clássico × mercado atual) e
no **design da oferta** (referência de stack/garantia/preço).

Cross-ref: [research-playbook.md](research-playbook.md) · [persona-angulo.md](persona-angulo.md) · classic-sales-letters · swipeflow
