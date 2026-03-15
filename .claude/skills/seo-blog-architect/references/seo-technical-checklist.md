# Checklist Tecnico SEO — Blog Douravita

## Indice
1. [Pre-Publicacao](#pre)
2. [SEO On-Page](#onpage)
3. [Structured Data](#schema)
4. [Performance](#performance)
5. [Acessibilidade 55+](#acessibilidade)
6. [Pos-Publicacao](#pos)
7. [Re-Otimizacao Trimestral](#reotimizacao)

---

## 1. Pre-Publicacao {#pre}

### Conteudo
```
[ ] Titulo H1 contem keyword principal
[ ] Keyword principal aparece no primeiro paragrafo
[ ] Keyword principal aparece 2-3x ao longo do texto (densidade 1-2%)
[ ] Keywords secundarias nos H2s
[ ] Keywords LSI distribuidas naturalmente
[ ] Nenhum keyword stuffing (leia em voz alta — soa natural?)
[ ] Paragrafos curtos (max 3-4 linhas)
[ ] Headings descritivos e hierarquicos (H1 > H2 > H3)
[ ] Expert insight original incluido
[ ] FAQ com 4-6 perguntas reais
[ ] Bio do autor / equipe cientifica
[ ] Data de publicacao e ultima atualizacao
[ ] Citacoes de estudos com fontes verificaveis
[ ] Disclaimer "nao substitui orientacao medica" (quando aplicavel)
[ ] Tempo de leitura estimado
```

### Links
```
[ ] 3-7 links internos com anchor text variado
[ ] Links internos apontam para paginas relevantes e ativas
[ ] Links externos para fontes autoritativas (PubMed, universidades)
[ ] Links externos abrem em nova aba (target="_blank" rel="noopener")
[ ] Nenhum link quebrado (teste todos)
[ ] Nenhum link para concorrentes diretos
```

### Imagens
```
[ ] Todas as imagens tem alt text descritivo com keyword quando natural
[ ] Formato WebP (fallback JPG/PNG)
[ ] Compressao otimizada (<100kb quando possivel)
[ ] Dimensoes definidas em HTML (width/height)
[ ] Lazy loading em todas exceto a primeira
[ ] Nomes de arquivo descritivos (nao IMG_001.jpg)
[ ] Imagem principal 1200x630 para social sharing
```

## 2. SEO On-Page {#onpage}

### Meta Tags
```
[ ] Meta title: < 60 caracteres, contem keyword principal
    Formato: "[Keyword] — [Beneficio] | Douravita"

[ ] Meta description: < 160 caracteres, contem keyword + CTA implicito
    Formato: "[Promessa com keyword]. [Beneficio]. [CTA sutil]."

[ ] URL slug: limpo, em minusculo, sem acentos, com keyword
    Formato: /blog/[keyword-separada-por-hifen]

[ ] Canonical URL: definida e correta
    <link rel="canonical" href="https://douravita.com.br/blog/[slug]">

[ ] Robots: index, follow (a menos que seja pagina temporaria)
```

### Open Graph
```html
[ ] <meta property="og:title" content="[titulo atrativo]">
[ ] <meta property="og:description" content="[descricao engajante]">
[ ] <meta property="og:image" content="[imagem 1200x630]">
[ ] <meta property="og:type" content="article">
[ ] <meta property="og:url" content="[URL canonica]">
[ ] <meta property="og:site_name" content="Douravita">
[ ] <meta property="article:published_time" content="[ISO 8601]">
[ ] <meta property="article:modified_time" content="[ISO 8601]">
[ ] <meta property="article:author" content="Douravita">
[ ] <meta property="article:section" content="[categoria]">
```

### Twitter Cards
```html
[ ] <meta name="twitter:card" content="summary_large_image">
[ ] <meta name="twitter:title" content="[titulo]">
[ ] <meta name="twitter:description" content="[descricao]">
[ ] <meta name="twitter:image" content="[imagem]">
```

## 3. Structured Data / Schema Markup {#schema}

### Article Schema (obrigatorio)
```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "[H1 exato do artigo]",
  "description": "[meta description]",
  "image": "[URL imagem principal]",
  "author": {
    "@type": "Organization",
    "name": "Douravita",
    "url": "https://douravita.com.br",
    "logo": {
      "@type": "ImageObject",
      "url": "https://douravita.com.br/logo.png"
    }
  },
  "publisher": {
    "@type": "Organization",
    "name": "Douravita",
    "logo": {
      "@type": "ImageObject",
      "url": "https://douravita.com.br/logo.png"
    }
  },
  "datePublished": "[YYYY-MM-DD]",
  "dateModified": "[YYYY-MM-DD]",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "[URL canonica]"
  }
}
```

### FAQPage Schema (obrigatorio quando ha FAQ)
```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "[Pergunta exata]",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[Resposta completa em texto puro — sem HTML]"
      }
    }
  ]
}
```

### BreadcrumbList Schema (obrigatorio)
```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://douravita.com.br"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Blog",
      "item": "https://douravita.com.br/blog"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "[Titulo do artigo]",
      "item": "[URL do artigo]"
    }
  ]
}
```

### HowTo Schema (quando aplicavel — artigos tutorial)
```json
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "[Titulo do tutorial]",
  "description": "[Descricao]",
  "totalTime": "PT[X]M",
  "step": [
    {
      "@type": "HowToStep",
      "name": "[Nome do passo]",
      "text": "[Instrucao detalhada]",
      "position": 1
    }
  ]
}
```

### Validacao
```
[ ] Testar no Google Rich Results Test
    https://search.google.com/test/rich-results
[ ] Testar no Schema Markup Validator
    https://validator.schema.org/
[ ] Sem erros ou warnings criticos
[ ] JSON-LD valido (sem virgulas extras, aspas corretas)
```

## 4. Performance {#performance}

### Core Web Vitals — Metas

| Metrica | Bom | Precisa Melhorar | Ruim |
|---------|-----|-------------------|------|
| LCP (Largest Contentful Paint) | < 2.5s | 2.5-4.0s | > 4.0s |
| INP (Interaction to Next Paint) | < 200ms | 200-500ms | > 500ms |
| CLS (Cumulative Layout Shift) | < 0.1 | 0.1-0.25 | > 0.25 |

### Otimizacoes Obrigatorias
```
[ ] Imagens em WebP com fallback
[ ] Lazy loading (loading="lazy") em imagens abaixo da dobra
[ ] Preload da imagem hero/LCP
    <link rel="preload" as="image" href="[imagem-hero.webp]">
[ ] CSS critico inline no <head>
[ ] JS nao-critico com defer/async
[ ] Compressao Brotli (preferencial) ou GZIP
[ ] CSS/JS minificados
[ ] Fontes com font-display: swap
[ ] Preconnect para CDNs e fontes externas
    <link rel="preconnect" href="https://fonts.googleapis.com">
[ ] Cache headers (max-age >= 1 ano para assets estaticos)
[ ] CDN configurado
```

### Ferramentas de Teste
```
Google PageSpeed Insights: https://pagespeed.web.dev/
Lighthouse (Chrome DevTools > Audits)
WebPageTest: https://www.webpagetest.org/
GTmetrix: https://gtmetrix.com/
```

## 5. Acessibilidade 55+ {#acessibilidade}

### Tipografia
```
[ ] Body text: minimo 18px (recomendado 20px)
[ ] Line-height: minimo 1.6 (recomendado 1.8)
[ ] Largura maxima do texto: 75 caracteres por linha (~680px)
[ ] Fonte sans-serif legivel (Inter, Open Sans, Lato, Nunito)
[ ] Peso da fonte: regular 400+ para body, bold 600+ para headings
[ ] Sem texto em italico longo (dificil de ler)
[ ] Sem texto em ALL CAPS longo (maximo 2-3 palavras)
```

### Contraste e Cores
```
[ ] Ratio de contraste texto/fundo: minimo 4.5:1 (meta 7:1)
[ ] Texto principal: escuro sobre fundo claro
[ ] Links visivelmente diferentes do texto (cor + sublinhado)
[ ] Botoes CTA com contraste alto e tamanho generoso
[ ] Sem informacao transmitida apenas por cor
[ ] Testar com simulador de daltonismo
```

### Interacao
```
[ ] Touch targets: minimo 48x48px (botoes, links, menus)
[ ] Espacamento entre elementos clicaveis: minimo 8px
[ ] Formularios com labels claros e visiveis
[ ] Mensagens de erro explicitas e proximas ao campo
[ ] Navegacao por teclado funcional
[ ] Focus states visiveis
```

### Viewport e Responsividade
```
[ ] <meta name="viewport" content="width=device-width, initial-scale=1">
[ ] Layout funciona de 320px a 1920px+
[ ] Texto nao requer zoom para leitura em mobile
[ ] Imagens redimensionam sem quebrar layout
[ ] Menus acessiveis em touch (sem hover-only)
[ ] Teste em dispositivos reais (nao so emulador)
```

## 6. Pos-Publicacao {#pos}

### Imediato (dia da publicacao)
```
[ ] Submeter URL no Google Search Console (Inspecionar URL → Solicitar Indexacao)
[ ] Verificar renderizacao mobile no Search Console
[ ] Compartilhar no Facebook (com preview OG correto)
[ ] Agendar compartilhamento no YouTube (descricao de video, se aplicavel)
[ ] Incluir na proxima newsletter
[ ] Notificar equipe de comunidade (para compartilhar no app/grupos)
```

### Primeira Semana
```
[ ] Verificar indexacao no Google (site:douravita.com.br/blog/[slug])
[ ] Monitorar erros de rastreamento no Search Console
[ ] Checar se schema markup esta sendo reconhecido
[ ] Atualizar 2-3 artigos antigos com link para o novo
[ ] Responder comentarios (se houver)
```

### Primeiro Mes
```
[ ] Verificar posicao media para keyword principal
[ ] Analisar CTR no Search Console
[ ] Checar tempo medio na pagina (GA4)
[ ] Identificar keywords que rankeiam sem intencao (oportunidades)
[ ] Corrigir qualquer problema tecnico identificado
```

## 7. Re-Otimizacao Trimestral {#reotimizacao}

### A Cada 90 Dias, Para Cada Artigo

```
METRICAS A VERIFICAR:
[ ] Posicao media (subiu, caiu, estavel?)
[ ] CTR (abaixo de 3%? → testar novo titulo)
[ ] Tempo na pagina (abaixo de 2min? → melhorar conteudo)
[ ] Bounce rate (acima de 70%? → melhorar hook e estrutura)
[ ] Conversoes (cliques no CTA, leads gerados)

ACOES DE OTIMIZACAO:
[ ] Atualizar dados e estatisticas desatualizados
[ ] Adicionar novos estudos publicados
[ ] Atualizar depoimentos e resultados
[ ] Melhorar secoes com alta taxa de saida
[ ] Adicionar FAQ novas (People Also Ask atual)
[ ] Testar novo titulo se CTR < 3%
[ ] Adicionar links internos para artigos novos
[ ] Remover links para artigos deletados/redirecionados
[ ] Atualizar data de "ultima atualizacao"
[ ] Re-submeter no Search Console apos mudancas significativas

DECISAO:
[ ] Manter como esta (metricas boas)
[ ] Otimizar (metricas medianas, potencial de melhoria)
[ ] Consolidar (mesclar com outro artigo fraco sobre tema similar)
[ ] Redirecionar (conteudo irrelevante → 301 para artigo relevante)
[ ] Deletar (sem trafego, sem relevancia, sem potencial)
```

### Calendario de Frequencia

| Tipo de Artigo | Frequencia de Revisao |
|----------------|----------------------|
| Pilar / Hub | Mensal |
| Artigo top 10 em trafego | Mensal |
| Artigo com keyword 5-15 | Trimestral (oportunidade!) |
| Artigo evergreen | Semestral |
| Artigo sazonal | Anual (antes da proxima temporada) |
| Artigo sem trafego | Trimestral (decidir destino) |
