---
id: F340
template_version: 2.0
name: Certification / Credential Offer
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
angles:
- credencial-tangivel
- autoridade
- career-boost
- status
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- lead-gen
- trust-building
- b2c-professional
avoid_for:
- cold-audience-lifestyle
- produto-fisico-puro
- hard-sell-flash
event_tags:
- launch
- cohort-open
- evergreen
- year-end-career
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
  '4:5':
    pixels: 1080x1350
    layout: horizontal
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: vertical
  '16:9':
    pixels: 1200x628
    layout: wide
    supported: false
placements:
  supported:
  - id: ig_feed
    name: Instagram Feed
    aspect: '4:5'
    pixels: 1080x1350
    recommended: true
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_reels_cover
    name: Instagram Reels Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: 16:9 — mockup de diploma vertical não acomoda em wide
  - id: yt_masthead
    reason: 16:9 — certificado perde presença em wide
  - id: gdn_leaderboard
    reason: 728x90 — diploma mockup ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — detalhes do selo ilegíveis
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BG_SECONDARY: '#1E3A8A'
  BORDER: '#F8F5EE'
  BORDER_2: '#D4AF37'
  TEXT_PRIMARY: '#D4AF37'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Certification / Credential Offer

Anúncio estático com mockup de diploma ou certificado digital, selo oficial e lista dos benefícios concretos da credencial (validação, LinkedIn, currículo). Use quando o diferencial do curso é entregar um ativo tangível — certificado reconhecido, badge verificável ou crédito profissional.

## Psicologia

- **Credencial como ativo tangível:** diplomas ancoram valor percebido muito acima de "só conhecimento" — o cérebro atribui preço ao artefato físico/digital.
- **Status + aspiração profissional:** mostrar o certificado com o nome + data dispara projeção ("eu quero o meu"), especialmente em audiências career-focused.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul marinho profundo #0F172A ou degradê azul-dourado (#0F172A → #1E3A8A)
- Certificado mockup: off-white #F8F5EE com detalhes dourados #D4AF37
- Selo oficial: dourado metálico #D4AF37 com texto azul marinho
- Texto principal: branco puro #FFFFFF
- Destaques de benefício: dourado #D4AF37
- CTA: coral #E94560 ou dourado sólido com texto escuro

**Tipografia:**
- Nome do certificado: Playfair Display Bold ou Cormorant SC 40-56pt (serifa clássica, academic feel)
- Body do certificado: Lora Regular ou Source Serif
- Headline do ad: Montserrat Bold caixa alta 44-56pt
- Bullets de benefício: Inter SemiBold 22-26pt
- CTA: Montserrat Bold caixa alta 28pt

**Iluminação do mockup:** certificado apresentado com leve rotação -5° em Y, sombra suave (45°, blur 40px, preto 25%). Luz chave soft vinda do topo-esquerda. Selo dourado com brilho metálico sutil (specular highlight pontual). Brilho suave no canto superior do certificado (reflexão de papel premium).

**Fundo:** gradient ou sólido azul escuro com **4% noise/grain**. Opcional: linhas geométricas finas em dourado no canto superior (padrão corporativo premium).

**Saturação:** fundo dessaturado; dourado saturado no selo e detalhes; certificado em tom creme natural.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Certificado mockup à esquerda (48% da largura), rotacionado -5° em Y, com selo dourado proeminente no canto inferior-direito do próprio certificado
2. Headline à direita em 2-3 linhas ("GANHE O CERTIFICADO / QUE O MERCADO RECONHECE")
3. Lista de 3-4 benefícios em bullets verticais à direita com ícones dourados check
4. Ícones pequenos LinkedIn + "Currículo" indicando onde usar o certificado
5. CTA full-width na base
6. Logo do curso bottom-left 8%

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: headline curta "CERTIFICADO OFICIAL"
- 15-55%: mockup do certificado centralizado grande, selo dourado brilhante
- 55-80%: 3 bullets centrais com benefícios
- 80-90%: CTA full-width

**16:9:** NÃO SUPORTADO. Certificado vertical + lista perde hierarquia em wide. Para 16:9 usar F125 (Price-Drop Banner Horizontal) adaptado ou banner dedicado F334.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Certification / Credential Offer ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with subtle gradient to {BG_SECONDARY} and 4% grain, optional thin gold geometric lines in top-right
- Left 48% width: photorealistic mockup of a premium certificate document "{CERTIFICATE_VISUAL}", off-white paper {BORDER} with {BORDER_2} decorative border, serif elegant typography inside reading "{CERTIFICATE_TITLE}" and placeholder student name line, large circular gold metallic seal in bottom-right of the document, certificate rotated -5 degrees on Y-axis, drop shadow at 45 degrees 25% opacity 40px blur, subtle specular highlight on the seal
- Right 52%: headline "{AD_HEADLINE}" in white bold uppercase Montserrat Bold, 2-3 lines max
- Below headline: vertical list of 3 benefits "{BENEFIT_1}", "{BENEFIT_2}", "{BENEFIT_3}" each prefixed with a {TEXT_PRIMARY} check icon, Inter SemiBold 22-26pt white text
- Micro-row of small gold icons representing LinkedIn logo + resume document + certificate, with label "{USAGE_LABEL}" like "Use no LinkedIn, currículo e portfólio"
- Bottom strip: full-width {CTA_BG} rectangular CTA button with white uppercase text "{CTA_TEXT}"
- Bottom-left: small course logo at 8% width

STYLE:
- Premium academic aesthetic, old-money trust cues (gold, serif, navy)
- All text solid flat colors with correct spelling mandatory
- Only the certificate has photographic depth and lighting — all UI flat vector
- Gold and navy dominate; coral only on CTA for contrast
- Scroll-stopping at 200px thumbnail height
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Certificate mockup with gold seal
2. Ad headline
3. Benefits list
4. CTA
5. Usage icons
6. Logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15%: short headline "{AD_HEADLINE_SHORT}" centered white uppercase
- Middle (15-55%): enlarged certificate mockup centered, gold seal dominant
- Middle-lower (55-80%): 3 benefit bullets centered with gold check icons
- Bottom (80-90%): full-width coral CTA button

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Protocolo 55+ Douravita"` |
| `CERTIFICATE_TITLE` | sim | — | `"CERTIFICADO DE CONCLUSÃO"` |
| `CERTIFICATE_VISUAL` | sim | — | `"premium diploma document, cream paper, gold decorative border, elegant serif typography, circular gold seal with embossed crest bottom-right"` |
| `AD_HEADLINE` | sim | — | `"GANHE O CERTIFICADO\nQUE COMPROVA SEU PROTOCOLO"` |
| `AD_HEADLINE_SHORT` | sim | — | `"CERTIFICADO OFICIAL"` |
| `BENEFIT_1` | sim | — | `"Reconhecido pela Associação X"` |
| `BENEFIT_2` | sim | — | `"Validação via QR code e hash"` |
| `BENEFIT_3` | sim | — | `"Vale como hora extra em carga horária"` |
| `USAGE_LABEL` | sim | `"Use no LinkedIn, currículo e portfólio"` | `"Compartilhe no LinkedIn"` |
| `CTA_TEXT` | sim | `"QUERO MEU CERTIFICADO"` | `"INSCREVER E CERTIFICAR"` |
| `TONE` | sim | `"premium-academic"` | `"premium-academic"` / `"career-focused"` / `"formal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"professional-certification"` / `"bootcamp"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"academic"` / `"modern-sleek"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (ativo tangível):**
```
No final do Protocolo 55+ você não leva só conhecimento.

Leva um certificado oficial, com hash verificável por QR code, que pode ser compartilhado no LinkedIn e anexado ao currículo.

20h de carga horária reconhecida. Inscrições abertas 👆
```

**Primary Text — Variação B (status + prova):**
```
Terminou o curso? Seu certificado Douravita já sai pronto pra LinkedIn.

Validação por QR code — qualquer pessoa consegue conferir se é real.

Isso é diferencial quando você atua com clientes, atletas ou grupos de longevidade.
```

**Primary Text — Variação C (career boost):**
```
O Protocolo 55+ vale 20 horas no seu currículo profissional.

Se você é educador físico, coach ou terapeuta — esse certificado conta.

Veja como funciona a validação 👆
```

**Título do anúncio (headline):**
- A: `Certificado oficial com hash verificável`
- B: `20h reconhecidas no seu currículo`
- C: `Ganhe credencial no Protocolo 55+`

## Variações A/B do Formato

1. **V1 — Mockup em Laptop (Digital):** substitua o diploma físico por uma tela de laptop exibindo o certificado digital no dashboard do aluno. Funciona melhor para público mais jovem / tech.
2. **V2 — Certificado + LinkedIn Post:** metade esquerda = certificado; metade direita = mockup de post no LinkedIn compartilhando a credencial com likes e comentários. Dispara "imaginei ali no meu feed".
3. **V3 — Paleta Moderna:** troque azul+dourado por preto #000 + verde-menta #10B981. Estética "credential 2.0 / startup-era" — bom para audiência 25-40 tech-forward.

## Compliance (BR)

- **CDC + Art. 37:** se o ad diz "reconhecido pelo MEC" ou "validado pelo Conselho X", a instituição precisa existir e realmente reconhecer. Certificados de curso livre devem ser apresentados como tal (Lei 9.394/96 art. 42 — curso livre não equivale a graduação).
- **Meta Ads:** não pode insinuar equivalência com diploma universitário sem sê-lo. Usar "certificado de conclusão de curso livre" quando for o caso.
- **MEC / Curso Livre:** se o curso é informal, evite termos como "diploma" — use "certificado" ou "credencial". Falsas credenciais acadêmicas são passíveis de denúncia.
- **Saúde (Douravita):** certificado não habilita para prescrição. Disclaimer "não habilita ao exercício clínico regulado" na landing.

## Export Specs

- Formato: PNG (preferido, melhor para renderizar detalhes do selo) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F340-{curso-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code do certificado (se quiser mostrar real)
- Logo do curso em alta resolução no certificado mockup
- Disclaimer "*curso livre, não equivale a graduação" em 10pt
- URL / short link
- Selo ANVISA/MEC/ABNT se aplicável

## Erros Comuns

1. **Texto do certificado ilegível:** Nano Banana frequentemente embaralha texto dentro de mockups pequenos. Manter apenas CERTIFICATE_TITLE legível; nome do aluno pode ser linha de placeholder estilizada.
2. **Selo genérico / sem brilho:** selo dourado sem specular highlight parece plástico. Sempre pedir "gold metallic seal with subtle specular highlight".
3. **Prometer reconhecimento oficial inexistente:** "reconhecido pelo MEC" sem ser reconhecido = propaganda enganosa. Usar termos verificáveis (hash, QR code, associação real).
