# Agent Instructions

## Propósito

Central de marketing da Douravita — ecossistema de longevidade para brasileiros 55+.
Repositório de docs, copy e assets (não é aplicação). Pipeline: `briefing/` → `producao/` → `canais/`.

## Regras de trabalho

- Idioma: português brasileiro. Respostas curtas e diretas.
- Não commit sem pedido explícito.
- Não hardcode secrets. Infisical é a fonte de verdade (`sec.douravita.com.br`).
- Prefira editar arquivos existentes a criar novos.
- Não adicione features além do que foi pedido.
- Avatar é 55-75 anos: nunca use "idoso", "terceira idade" ou "velhice". Use "você", "pessoa experiente", "adulto ativo".
- Sem promessas milagrosas. Credibilidade supera hipérbole.

## Estrutura

- `brand/` — identidade visual (logos, fontes, paleta)
- `briefing/` — pesquisa e copy (rascunhos → final)
- `producao/` — copy aprovada vira landing/email HTML (pipeline 4 etapas em `workflows/`)
- `canais/` — distribuição (Instagram, Facebook, YouTube, Email, Blog)

Cada workspace tem seu `CONTEXT.md` com o fluxo local. Leia o CONTEXT do workspace antes de trabalhar nele.

## Roteamento

Ver tabela em `CLAUDE.md` na raiz. Resumo:

- Copy/anúncio/VSL/email/artigo → `briefing/CONTEXT.md`
- Landing page, email HTML, spec de build → `producao/CONTEXT.md` ou `producao/workflows/CONTEXT.md`
- Post IG/FB, conteúdo YouTube, publicação blog → `canais/CONTEXT.md`
- Logo, fonte, cor → `brand/CONTEXT.md`

## Convenções de nome

- Status em copy: `rascunho` → `revisao` → `final`
- Copy: `[plataforma]-[produto]-[angulo]-[status].md`
- VSL: `[produto]-vsl-[status].md`
- Blog: `[slug]-[status].md`
- Instagram: `ig-[slug].md` · Facebook: `fb-[slug].md` · YouTube: `yt-[slug].md`
- Email: `[YYYY-MM-DD]-[slug].md`
- Spec de build: `[slug]-spec.md` · Entregável: `[slug]-v[n].[ext]`

## Run & test

Não há build/test na raiz (repositório de docs e assets).
Landing pages em `producao/src/` podem ser testadas com Playwright quando a página tiver build definido.

## Fora de escopo

- Não mexer em código de aplicações externas da Douravita.
- Não criar `.specs/`, `PLAN.md` ou `TODO.md` — este repo trabalha com artefatos versionados (rascunho/revisao/final), não com planning docs.
- Não publicar nada sem passar pelo fluxo do workspace `canais/`.
