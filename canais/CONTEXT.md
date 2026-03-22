# Canais — Douravita

Last updated: 2026-03-22

## Para que serve este workspace

O hub de distribuição. Copys aprovadas da briefing e entregáveis da producao são adaptados e publicados nos canais certos, no formato certo, com o tom certo para cada plataforma.

Canais atuais: **Instagram, Facebook**
Canais em expansão: **YouTube, E-mail, Blog**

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

## Workflow

| Quero... | Rodar | Input | Output |
|----------|-------|-------|--------|
| Post Instagram | Adaptação manual | `docs/plataformas.md` + copy de `../briefing/final/` | `conteudo/instagram/ig-[slug].md` |
| Post Facebook | Adaptação manual | `docs/plataformas.md` + copy de `../briefing/final/` | `conteudo/facebook/fb-[slug].md` |
| Conteúdo YouTube | `/youtube-strategist` | `docs/plataformas.md` + `../briefing/docs/voz.md` | `conteudo/youtube/yt-[slug].md` |
| Publicar artigo no blog | Adaptação manual | `docs/plataformas.md` + artigo de `../briefing/final/` | `conteudo/blog/[slug]-final.md` |
| Planejar calendário | Manual | `docs/calendario.md` | Atualização do calendário |

Entre skills diferentes, faça `/clear` para contexto limpo.

---

## Inputs: Canais Não Cria do Zero

Canais repurposa e adapta:

```
briefing/final/[slug]-final.md        →  Adaptar para Instagram, Facebook, Email, Blog
producao/workflows/04-output/[slug]    →  Usar como link ou asset nas distribuições
```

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

- **Não crie conteúdo original longo aqui** — isso é trabalho da briefing. Canais adapta e distribui.
- **Não pule as specs da plataforma** — um post de Instagram e um post de Facebook têm restrições completamente diferentes.
- **Não ignore o horário** — o avatar tem horários específicos de maior engajamento. Consulte `docs/calendario.md`.
