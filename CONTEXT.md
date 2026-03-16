# Douravita Marketing — Roteador de Tarefas

## O Que É Isso

Hub central de marketing da Douravita. Quatro workspaces isolados cobrindo todo o ciclo de vida das peças de marketing.

**CLAUDE.md** (sempre carregado) tem o mapa completo de pastas e regras de nomenclatura. Este arquivo roteia para o trabalho.

---

## Roteamento de Tarefas

| Sua Tarefa | Ir Para | Você Também Vai Precisar |
|-----------|---------|------------------------|
| **Escrever copy de anúncio (Facebook/Instagram)** | `copy-room/CONTEXT.md` | `docs/voz.md` + `docs/avatar.md` + `docs/objecoes.md` |
| **Escrever script de VSL** | `copy-room/CONTEXT.md` | `docs/voz.md` + `docs/avatar.md` + `docs/objecoes.md` |
| **Escrever sequência de emails** | `copy-room/CONTEXT.md` | `docs/voz.md` + `docs/avatar.md` |
| **Escrever artigo de blog** | `copy-room/CONTEXT.md` | `docs/voz.md` + `docs/estilo.md` |
| **Entender a voz da marca** | `copy-room/docs/voz.md` | — |
| **Entender o avatar/público** | `copy-room/docs/avatar.md` | — |
| **Construir landing page** | `producao/CONTEXT.md` | `producao/docs/` para padrões e design |
| **Gerar spec de build** | `producao/workflows/CONTEXT.md` | Brief em `01-briefs/` |
| **Criar post Instagram/Facebook** | `canais/CONTEXT.md` | `canais/docs/plataformas.md` para specs |
| **Criar conteúdo YouTube** | `canais/CONTEXT.md` | `canais/docs/plataformas.md` + `copy-room/docs/voz.md` |
| **Escrever newsletter/email** | `canais/CONTEXT.md` | `copy-room/docs/voz.md` para tom |
| **Adaptar copy para plataforma** | `canais/CONTEXT.md` | `canais/docs/plataformas.md` + copy original |
| **Buscar logo ou asset visual** | `brand/CONTEXT.md` | — |
| **Consultar cores ou tipografia** | `producao/docs/design-system.md` | `brand/CONTEXT.md` para arquivos |

---

## Resumo dos Workspaces

| Workspace | Propósito | Skills & Ferramentas |
|-----------|----------|---------------------|
| `brand/` | Assets oficiais de identidade visual. Logos, fontes, cores. | — |
| `copy-room/` | Ideias + pesquisa → copys aprovadas. DR copy, voz da marca, avatar. | `/humanizer`, `vsl-copywriting`, `seo-blog-architect`, Web Search MCP |
| `producao/` | Copys → peças construídas. Pipeline 4 etapas. | `/frontend-design`, `/webapp-testing`, `/pdf`, `analytics-tracking`, `gtm` |
| `canais/` | Copy aprovada → publicada nas plataformas certas. | `/humanizer`, `/pptx`, `youtube-strategist`, `seo-blog-architect`, `analytics-tracking` |

Cada workspace tem seu próprio CONTEXT.md com instruções completas. Leia esse quando trabalhar no workspace, não este arquivo.

---

## Fluxo Entre Workspaces

```
copy-room (pesquisa + voz + avatar → copys aprovadas)
    ↓ copys finais copiadas para producao/workflows/01-briefs/
producao (brief → spec → build → entregável)
    ↓ entregáveis referenciados em canais/
canais (repurposa para Instagram, Facebook, YouTube, Email, Blog)
```
