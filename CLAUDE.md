# Douravita — Central de Marketing

Ecossistema de longevidade para brasileiros 55+. DR marketing de suplementos via Instagram/Facebook + expansão para YouTube, Blog, E-mail.

## Workspaces

- `brand/` — Assets de identidade visual (logos, fontes, cores)
- `briefing/` — Pesquisa + copy: anúncios, VSLs, emails, artigos
- `producao/` — Copy → peça construída (landing pages, templates HTML)
- `canais/` — Distribuição: Instagram, Facebook, YouTube, Email, Blog

## Routing

| Tarefa | Ir para |
|--------|---------|
| Escrever copy/anúncio/VSL/email | `briefing/CONTEXT.md` |
| Escrever artigo de blog | `briefing/CONTEXT.md` |
| Construir landing page | `producao/CONTEXT.md` |
| Gerar spec de build | `producao/workflows/CONTEXT.md` |
| Criar post Instagram/Facebook | `canais/CONTEXT.md` |
| Criar conteúdo YouTube | `canais/CONTEXT.md` |
| Buscar logo/fonte/cor | `brand/CONTEXT.md` |

O CONTEXT.md do workspace diz quais docs carregar e qual skill rodar. Não carregue docs por conta própria.

## Convenções

- Status: `rascunho` → `revisao` → `final`
- Copy: `[plataforma]-[produto]-[angulo]-[status].md`
- VSL: `[produto]-vsl-[status].md` · Blog: `[slug]-[status].md`
- Instagram: `ig-[slug].md` · Facebook: `fb-[slug].md` · YouTube: `yt-[slug].md`
- Email: `[YYYY-MM-DD]-[slug].md` · Spec: `[slug]-spec.md` · Entregável: `[slug]-v[n].[ext]`

## Stack

- Runtime: Node 22, Python 3
- Secrets: Infisical (sec.douravita.com.br)
- Obsidian: `/marketing/`
