# Douravita — Central de Marketing

## O Que É Isso

O hub central de marketing da Douravita. Criação, produção e distribuição de peças de marketing — cada etapa no seu workspace. Um agente entra no workspace certo, lê o CONTEXT.md, faz o trabalho e sai.

**CONTEXT.md** (nível raiz) roteia para o workspace correto. Este arquivo é o mapa.

---

## Sobre a Douravita

**Missão:** Ecossistema de longevidade para brasileiros 55+. Hoje focada em vender suplementos com direct response marketing.

**Público principal:** Homens e mulheres de 55–75 anos, aposentados ou pré-aposentados, classe média/média-alta, que querem viver com vitalidade, autonomia e dignidade.

**Modelo de negócio:** Direct response marketing (DR) via Instagram/Facebook (atual) + expansão para YouTube, Blog e E-mail.

---

## Estrutura de Pastas

```
douravita-marketing/
├── CLAUDE.md                        ← Você está aqui (sempre carregado)
├── CONTEXT.md                       ← Roteador de tarefas
├── brand/                           ← Assets de identidade visual (logos, fontes, cores)
│   ├── CONTEXT.md
│   ├── logos/                       ← VS1 (wordmark) e VS2 (ícone) em PNG/SVG
│   ├── elementos/                   ← Asteriscos isolados em todas as cores
│   ├── fontes/                      ← Sora (variável + pesos estáticos)
│   └── paleta/                      ← PDF da paleta oficial
│
├── copy-room/                       ← Escrever copys, artigos, emails, scripts
│   ├── CONTEXT.md
│   ├── docs/
│   │   ├── voz.md                   ← Voz da marca Douravita (regras duras)
│   │   ├── estilo.md                ← Guia de estilo DR e formatos
│   │   ├── avatar.md                ← Perfis de avatar hiperespecíficos
│   │   └── objecoes.md              ← Objeções mapeadas + como quebrar cada uma
│   ├── rascunhos/                   ← Work in progress
│   └── final/                       ← Aprovado para produção ou publicação
│
├── producao/                        ← Transformar copy em peça final
│   ├── CONTEXT.md
│   ├── docs/
│   │   ├── padroes-tecnicos.md      ← Padrões de código, ferramentas, qualidade
│   │   ├── componentes.md           ← Biblioteca de componentes reutilizáveis
│   │   └── design-system.md        ← Identidade visual, cores, tipografia
│   ├── workflows/
│   │   ├── CONTEXT.md               ← Roteador do pipeline de 4 etapas
│   │   ├── 01-briefs/               ← O que construir (input)
│   │   ├── 02-specs/                ← Como construir (plano)
│   │   ├── 03-builds/               ← O trabalho em si (execução)
│   │   └── 04-output/               ← Entregáveis finalizados
│   └── src/                         ← Código-fonte de landing pages e demos
│
└── canais/                          ← Distribuição: Instagram, Facebook, YouTube, Email, Blog
    ├── CONTEXT.md
    ├── docs/
    │   ├── plataformas.md           ← Specs por plataforma (limites, formatos, tons)
    │   └── calendario.md            ← Regras de cadência e calendário editorial
    └── conteudo/
        ├── instagram/
        ├── facebook/
        ├── youtube/
        ├── email/
        ├── blog/
        └── templates/
```

---

## Navegação Rápida

| Quero... | Ir para |
|----------|---------|
| **Escrever copy de anúncio** | `copy-room/CONTEXT.md` |
| **Escrever email de vendas** | `copy-room/CONTEXT.md` |
| **Escrever artigo de blog** | `copy-room/CONTEXT.md` |
| **Escrever script VSL** | `copy-room/CONTEXT.md` |
| **Entender a voz da Douravita** | `copy-room/docs/voz.md` |
| **Entender o avatar** | `copy-room/docs/avatar.md` |
| **Saber as objeções do público** | `copy-room/docs/objecoes.md` |
| **Construir landing page** | `producao/CONTEXT.md` |
| **Gerar spec de build** | `producao/workflows/CONTEXT.md` |
| **Criar post para Instagram** | `canais/CONTEXT.md` |
| **Escrever newsletter/email** | `canais/CONTEXT.md` |
| **Entender specs de plataforma** | `canais/docs/plataformas.md` |
| **Buscar logo, fonte ou cor** | `brand/CONTEXT.md` |
| **Consultar paleta/design system** | `producao/docs/design-system.md` |

---

## Fluxo Entre Workspaces

```
brand (logos, fontes, cores → referenciado por todos os workspaces)
    ↓ assets visuais usados em producao e canais
copy-room (voz + avatar + objeções → copys aprovadas)
    ↓ copys finais vão para producao/workflows/01-briefs/
producao (brief → spec → build → entregável)
    ↓ entregáveis são referenciados por canais/
canais (repurposa copy e entregáveis para cada plataforma)
```

---

## Convenções de ID e Nomenclatura

| Tipo de Conteúdo | Padrão | Exemplo |
|-----------------|--------|---------|
| Copy de anúncio | `[plataforma]-[produto]-[angulo]-[status].md` | `fb-creatina-dor-rascunho.md` |
| Email de vendas | `[sequencia]-[numero]-[status].md` | `pos-compra-01-final.md` |
| Script VSL | `[produto]-vsl-[status].md` | `creatina-vsl-rascunho.md` |
| Artigo de blog | `[slug]-[status].md` | `creatina-para-idosos-final.md` |
| Spec de build | `[slug]-spec.md` | `landing-creatina-spec.md` |
| Entregável | `[slug]-v[n].[ext]` | `landing-creatina-v2.html` |
| Post Instagram | `ig-[slug].md` | `ig-energia-manha.md` |
| Post Facebook | `fb-[slug].md` | `fb-depoimento-maria.md` |
| Email avulso | `[YYYY-MM-DD]-[slug].md` | `2026-03-15-lancamento.md` |

**Status:** `rascunho` → `revisao` → `final`

---

## Regras de Alocação de Arquivos

### Copy-Room
- **Rascunhos:** `copy-room/rascunhos/[slug]-[status].md`
- **Aprovados:** `copy-room/final/[slug]-final.md`
- **Pronto para produção:** Copiar para `producao/workflows/01-briefs/`

### Pipeline de Produção
- **Briefs:** `producao/workflows/01-briefs/[slug].md`
- **Specs:** `producao/workflows/02-specs/[slug]-spec.md`
- **Builds ativos:** `producao/workflows/03-builds/[slug]/`
- **Output:** `producao/workflows/04-output/[slug]-v[n].[ext]`

### Canais
- **Instagram:** `canais/conteudo/instagram/ig-[slug].md`
- **Facebook:** `canais/conteudo/facebook/fb-[slug].md`
- **YouTube:** `canais/conteudo/youtube/yt-[slug].md`
- **Email:** `canais/conteudo/email/[YYYY-MM-DD]-[slug].md`
- **Blog:** `canais/conteudo/blog/[slug]-final.md`
- **Templates:** `canais/conteudo/templates/[slug].md`

---

## Gerenciamento de Tokens

**Cada workspace é isolado.** Não carregue tudo.

- Escrevendo copy de anúncio? → Carregue `voz.md` + `avatar.md` + `objecoes.md`. Pule producao inteiro.
- Construindo landing page? → Carregue `producao/docs/`. Pule copy-room docs.
- Criando post de Instagram? → Carregue `canais/docs/plataformas.md`. Puxe `voz.md` se precisar de referência de tom.

Os arquivos CONTEXT.md de cada workspace dizem o que carregar para cada tarefa. Confie neles.

---

## Skills & Ferramentas Disponíveis

### Skills de Agente

| Skill | Usado Em |
|-------|---------|
| `/humanizer` | copy-room (revisão), canais (antes de publicar) |
| `/frontend-design` | producao (Stage 03: builds de landing pages) |
| `/pdf` | producao (Stage 04: geração de PDFs/relatórios) |
| `/pptx` | canais (apresentações, eventos) |
| `/webapp-testing` | producao (Stage 03: testar landing pages com Playwright) |

### Ferramentas CLI (instaladas localmente)

| Ferramenta | Tipo | Usado Em |
|------------|------|---------|
| Playwright | CLI | producao: testes de landing page em mobile |
| Firecrawl | CLI | copy-room: pesquisa de concorrente, extração de referências |

### MCPs (Model Context Protocol)

| Ferramenta | MCP | Usado Em |
|------------|-----|---------|
| Resend | Oficial (`npx resend-mcp`) | canais: envio de email, sequências, broadcasts |
| Rocket.Chat | Community | interno: notificações de pipeline, aprovações |
| Postpone | API GraphQL (sem MCP oficial) | canais: agendamento Instagram, Facebook e outros |
| Web Search | Firecrawl/nativo | copy-room: pesquisa, canais: tendências |
