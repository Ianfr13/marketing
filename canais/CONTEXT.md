# Canais — Douravita

## O Que É Esse Workspace

O hub de distribuição. Copys aprovadas da copy-room e entregáveis da producao são adaptados e publicados nos canais certos, no formato certo, com o tom certo para cada plataforma.

Canais atuais: **Instagram, Facebook**
Canais em expansão: **YouTube, E-mail, Blog**

---

## O Que Carregar

| Tarefa | Carregar Esses | Puxar de |
|--------|---------------|---------|
| Criar post Instagram | `docs/plataformas.md` | Copy original em `../copy-room/final/` |
| Criar post Facebook | `docs/plataformas.md` | Copy original em `../copy-room/final/` |
| Criar conteúdo YouTube | `docs/plataformas.md` + `../copy-room/docs/voz.md` | Script em `../copy-room/final/` |
| Escrever email/newsletter | `docs/plataformas.md` + `../copy-room/docs/voz.md` | Copy original ou brief |
| Publicar artigo de blog | `docs/plataformas.md` | Artigo em `../copy-room/final/` |
| Criar template de conteúdo | `docs/plataformas.md` | Templates existentes em `conteudo/templates/` |
| Planejar calendário | `docs/calendario.md` | — |

---

## Estrutura de Pastas

```
canais/
├── CONTEXT.md                ← Você está aqui
├── docs/
│   ├── plataformas.md        ← Specs por plataforma (limites, formatos, melhores práticas)
│   └── calendario.md         ← Cadência, frequência, regras de calendário editorial
└── conteudo/
    ├── instagram/            ← Posts, Stories, Reels (ig-[slug].md)
    ├── facebook/             ← Posts, vídeos (fb-[slug].md)
    ├── youtube/              ← Roteiros, descrições (yt-[slug].md)
    ├── email/                ← Emails avulsos e sequências ([YYYY-MM-DD]-[slug].md)
    ├── blog/                 ← Artigos finais para publicação ([slug]-final.md)
    └── templates/            ← Templates reutilizáveis por formato
```

---

## Skills & Ferramentas

| Skill / Ferramenta | Formato | Quando Usar |
|-------------------|---------|-------------|
| `/humanizer` | Todos os formatos | **Antes de publicar qualquer coisa.** Inegociável. O canal é o rosto público da Douravita. |
| `/pptx` | Carrosséis/eventos | Quando a peça for deck de apresentação ou carrossel de slides |
| Firecrawl CLI | Instagram, Facebook | Checar tendências de saúde, verificar dado, pesquisar concorrente |
| `youtube-strategist` | YouTube | Planejamento estratégico de canal e vídeos. Entrega briefings em `conteudo/youtube/yt-[slug].md`. Não escreve roteiros — passar para `vsl-copywriting` depois. |
| `seo-blog-architect` | Blog | Criar artigos de blog com SEO + GEO (visibilidade em LLMs). Input: copy de `../copy-room/final/`. Output: `conteudo/blog/[slug]-final.md`. |
| `analytics-tracking` | Todos | Medir performance do conteúdo publicado. Configurar eventos GA4 por canal. |

### Integrações Ativas

| Ferramenta | Como Integra | Função |
|-----------|-------------|--------|
| **Postpone** | API GraphQL (`developers.postpone.app`) | Agendar posts: Instagram, Facebook + 11 outras plataformas |
| **Resend** | MCP oficial (`npx resend-mcp`) | Enviar emails, sequências, broadcasts |
| **Rocket.Chat** | MCP community | Notificar time sobre conteúdos prontos para publicar |

### Skills Potenciais (não ativas ainda)

- **Analytics MCP** — puxar dados de engajamento Meta/GA4 para informar calendário
- **Image generation skill** — criar cards de depoimento, OG images, covers de vídeo

---

## Inputs: Canais Não Cria do Zero

Canais repurposa e adapta:

```
copy-room/final/[slug]-final.md        →  Adaptar para Instagram, Facebook, Email, Blog
producao/workflows/04-output/[slug]    →  Usar como link ou asset nas distribuições
```

**Sempre referencie a fonte.** Quando um post promove um artigo de blog, link de volta. Quando um email apresenta um produto, referencia a landing page.

---

## Nomenclatura

| Formato | Padrão | Exemplo |
|---------|--------|---------|
| Post Instagram | `ig-[slug].md` | `ig-creatina-energia-manha.md` |
| Post Facebook | `fb-[slug].md` | `fb-depoimento-maria-energia.md` |
| Roteiro YouTube | `yt-[slug].md` | `yt-creatina-55-anos-o-que-e.md` |
| Email avulso | `[YYYY-MM-DD]-[slug].md` | `2026-03-15-lancamento-creatina.md` |
| Artigo blog | `[slug]-final.md` | `creatina-para-maiores-55-final.md` |
| Template | `template-[slug].md` | `template-depoimento-ig.md` |

---

## O Que NÃO Fazer

- **Não crie conteúdo original longo aqui** — isso é trabalho da copy-room. Canais adapta e distribui.
- **Não pule as specs da plataforma** — um post de Instagram e um post de Facebook têm restrições completamente diferentes.
- **Não publique sem `/humanizer`** — canais é o conteúdo mais público. Qualquer ruído de AI aqui danifica credibilidade.
- **Não ignore o horário** — o avatar tem horários específicos de maior engajamento. Consulte `docs/calendario.md`.
