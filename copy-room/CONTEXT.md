# Copy-Room — Douravita

## O Que É Esse Workspace

Onde ideias viram copys de alta conversão. Alguém traz um produto, ângulo ou tarefa. O agente pesquisa, estrutura e escreve no tom certo para o avatar certo. Output vai para `final/` e pode alimentar o pipeline de produção.

---

## O Que Carregar

| Tarefa | Carregar Esses | Pular Esses |
|--------|---------------|------------|
| Copy de anúncio (Facebook/Instagram) | `docs/voz.md`, `docs/avatar.md`, `docs/objecoes.md` | `docs/estilo.md` (a menos que seja longo) |
| Script VSL | `docs/voz.md`, `docs/avatar.md`, `docs/objecoes.md`, `docs/estilo.md` | — |
| Sequência de emails | `docs/voz.md`, `docs/avatar.md`, `docs/objecoes.md` | — |
| Artigo de blog | `docs/voz.md`, `docs/estilo.md` | `docs/objecoes.md` (a menos que seja artigo de objeção) |
| Revisão/edição de copy | `docs/voz.md`, a copy em si | `docs/avatar.md`, `docs/estilo.md` |
| Pesquisa de mercado | Nada de docs/ | Tudo — use Web Search MCP |

---

## Estrutura de Pastas

```
copy-room/
├── CONTEXT.md            ← Você está aqui
├── docs/                 ← Docs de referência (carregar por tarefa)
│   ├── voz.md            ← Tom, personalidade e regras duras da Douravita
│   ├── estilo.md         ← Formatos, estrutura, comprimento por tipo de peça
│   ├── avatar.md         ← Quem lê, o que sente, o que teme, como fala
│   └── objecoes.md       ← Objeções mapeadas e como quebrar cada uma
├── rascunhos/            ← Work in progress (slug-status.md)
└── final/                ← Aprovado para publicação ou handoff para produção
```

---

## O Processo

Sem etapas rígidas. O trabalho flui assim:

1. **Entender o trabalho** — qual produto, qual ângulo, qual formato?
2. **Mergulhar no avatar** — que dor específica essa peça está tocando?
3. **Identificar a objeção** — o que vai impedir a conversão?
4. **Escrever** — no tom da Douravita, com a estrutura DR correta
5. **Checar problemas** — deriva de voz, clichês, abertura fraca, CTA confuso

Um rascunho vira `revisao` quando está estruturalmente completo. Vira `final` quando voz e conversão passam.

---

## Skills & Ferramentas

| Skill / Ferramenta | Quando Usar | Como |
|-------------------|-------------|------|
| `/humanizer` | **Antes de qualquer copy ir para `final/`**. Inegociável. | Roda na copy completa. Aplica sugestões. Re-checa `voz.md` depois. |
| Web Search MCP | **Fase de pesquisa.** Quando o ângulo precisa de dados, estudos ou validação científica. | O agente pesquisa autonomamente. Forneça termos ou deixe derivar do produto. |
| `vsl-copywriting` | **Scripts de VSL** (Video Sales Letters e roteiros de vídeo de vendas). | Ler `voz.md` + `avatar.md` + `objecoes.md` antes. Salvar rascunho em `rascunhos/[produto]-vsl-rascunho.md`. |
| `seo-blog-architect` | **Artigos de blog** que precisam rankear no Google e ser citados por LLMs. | Lê `voz.md` + `estilo.md`. Output final vai para `final/[slug]-final.md` e depois para `../canais/conteudo/blog/`. |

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
