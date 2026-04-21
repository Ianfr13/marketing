# Briefing — Douravita

Last updated: 2026-03-22

## Para que serve este workspace

Onde ideias viram copys de alta conversão. Alguém traz um produto, ângulo ou tarefa. O agente pesquisa, estrutura e escreve no tom certo para o avatar certo. Output vai para `final/` e alimenta produção ou canais.

---

## Estrutura de Pastas

```
briefing/
├── CONTEXT.md            ← Você está aqui
├── docs/                 ← Docs de referência (carregar por tarefa)
│   ├── voz.md            ← Tom, personalidade e regras duras da Douravita
│   ├── estilo.md         ← Formatos, estrutura, comprimento por tipo de peça
│   ├── avatar.md         ← Quem lê, o que sente, o que teme, como fala
│   └── objecoes.md       ← Objeções mapeadas e como quebrar cada uma
├── meta-ads/             ← Briefing e convenção de nomes para campanhas Meta (FB+IG)
├── rascunhos/            ← Work in progress (slug-status.md)
└── final/                ← Aprovado para publicação ou handoff para produção
```

---

## Processo — 4 Etapas com Gate

**Regra:** cada etapa termina com output visível para o usuário. Só avance para a próxima após confirmação. Nunca pule direto para a escrita.

### Etapa 1 — Briefing (PARE e apresente)

Antes de escrever qualquer coisa, apresente ao usuário:
- **Produto:** o que está sendo vendido
- **Formato:** anúncio, VSL, email, artigo, etc.
- **Ângulo:** qual dor/desejo/momento está atacando
- **Avatar:** qual perfil específico (puxar de `docs/avatar.md`)
- **Objeção principal:** o que vai impedir a conversão (puxar de `docs/objecoes.md`)

Aguarde confirmação ou ajuste antes de prosseguir.

### Etapa 2 — Estrutura (PARE e apresente)

Com o briefing confirmado, monte a estrutura da peça:
- **Hook/abertura** — 1 frase do que vai abrir
- **Blocos principais** — sequência lógica da copy (ex: dor → agitação → solução → prova → CTA)
- **CTA** — o que o leitor deve fazer
- **Tom** — qual registro da voz Douravita se aplica aqui

Apresente a estrutura. Aguarde confirmação antes de escrever.

### Etapa 3 — Escrita

Agora sim, escreva. Salve em `rascunhos/[slug]-rascunho.md`.

### Etapa 4 — Revisão

Cheque contra `docs/voz.md`:
- Deriva de voz? Clichês? Abertura fraca? CTA confuso?
- Termos proibidos? ("idoso", "terceira idade", "velhice")
- Promessas exageradas?

Apresente os problemas encontrados e a versão corrigida. Status: `rascunho` → `revisao` → `final`.

---

## Workflow

| Quero... | Rodar | Input | Output |
|----------|-------|-------|--------|
| Copy de anúncio (FB/IG) | Processo 4 etapas acima | `meta-ads/briefing.md` + `docs/voz.md` + `docs/avatar.md` + `docs/objecoes.md` | `rascunhos/[slug]-rascunho.md` |
| Criativo meme para ad | `/meme-ad-generator` | `meta-ads/briefing.md` + `docs/voz.md` + `docs/avatar.md` | imagens + copy |
| Criativo cartoon para ad | `/cartoon-ad-generator` | `meta-ads/briefing.md` + `docs/voz.md` + `docs/avatar.md` | imagens + copy |
| Nomear campanha/adset/ad | — | `meta-ads/naming-convention.md` | nome formatado |
| Script de VSL | `/vsl-copywriting` | `docs/voz.md` + `docs/avatar.md` + `docs/objecoes.md` | `rascunhos/[produto]-vsl-rascunho.md` |
| Artigo de blog (SEO) | `/seo-blog-architect` | `docs/voz.md` + `docs/estilo.md` | `rascunhos/[slug]-rascunho.md` |
| Sequência de emails | Processo 4 etapas acima | `docs/voz.md` + `docs/avatar.md` + `docs/objecoes.md` | `rascunhos/seq-[tipo]-[produto]-rascunho.md` |
| Revisão de copy | Etapa 4 apenas | `docs/voz.md` + a copy | correções inline |

Entre skills diferentes, faça `/clear` para contexto limpo. O artefato salvo é o handoff.

---

## Quando uma Copy É Final

Uma copy `final` está pronta para um de dois destinos:

1. **Publicação direta** — vai para `../canais/` para adaptação e publicação
2. **Pipeline de produção** — copiar para `../producao/workflows/01-briefs/` para virar landing page, email HTML ou outro entregável

---

## O Que NÃO Fazer

- **Não pule voz.md** — é a diferença entre Douravita e copy genérica de suplemento
- **Não use "idoso", "terceira idade", "velhice"** — o avatar odeia esses termos. Use "você", "pessoa experiente", "adulto ativo"
- **Não faça promessas milagrosas** — o avatar já foi enganado antes. Credibilidade supera hipérbole
- **Não escreva para todo mundo** — cada copy tem uma dor, um avatar, um momento do dia
- **Não carregue docs de producao** — você não precisa do design system para escrever copy
- **Não pule direto para a escrita** — briefing e estrutura primeiro, sempre
