---
id: F337
template_version: 2.0
name: Instructor / Teacher Spotlight
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
angles:
- autoridade
- credibilidade
- humanizacao
- prova-social
funnel_stages:
- tofu
- mofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- conversao-direta
- brand-awareness
- trust-building
avoid_for:
- premium-luxo
- produto-fisico-puro
- hard-sell-flash
event_tags:
- launch
- cohort-open
- evergreen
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — retrato com credenciais parece advertorial, mas wide 16:9 não acomoda layout
  - id: yt_masthead
    reason: 16:9 — hierarquia retrato+bio perde impacto em wide
  - id: gdn_leaderboard
    reason: 728x90 — rosto fica minúsculo
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para bio + CTA
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — rosto e credenciais ilegíveis
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  BADGE_BG: '#10B981'
  BADGE_TEXT: '#D4AF37'
  ACCENT: '#FFD60A'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Instructor / Teacher Spotlight

Anúncio estático que humaniza o curso colocando o rosto do instrutor no centro, acompanhado de credenciais objetivas (anos de experiência, número de alunos, empresas onde trabalhou). Use para reduzir desconfiança inicial em audiência fria e para dar rosto à marca em coortes novas ou evergreen.

## Psicologia

- **Autoridade por credencial concreta:** números verificáveis (12 anos, 8 mil alunos, ex-Google) desarmam ceticismo mais rápido que adjetivos.
- **Reconhecimento facial + contato visual direto:** rosto humano olhando para a câmera aumenta fixação e CTR — o cérebro processa face antes do texto.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul profundo sólido (#1A1A2E) ou degradê sutil (#1A1A2E → #16213E)
- Texto principal (nome + credenciais): branco puro (#FFFFFF)
- Destaque numérico (12+ anos, 8.000 alunos): amarelo impacto (#FFD60A) ou coral (#E94560)
- CTA: botão sólido coral (#E94560) com texto branco
- Tag "INSTRUTOR" / "PROFESSOR": faixa verde #10B981 ou dourada #D4AF37

**Tipografia:**
- Nome do instrutor: Montserrat Bold caixa alta, 56-72pt
- Credenciais em lista: Inter SemiBold 24-28pt
- Números em destaque: Montserrat Black condensed, 80-100pt
- CTA: Montserrat Bold caixa alta 28pt

**Iluminação do retrato:** luz chave a 45° vinda do topo-esquerda, soft box (bordas suaves nas sombras do rosto), fill light 30% opacidade vinda da direita para evitar sombra dura. Fundo do retrato borrado (bokeh suave) ou recortado limpo sobre o fundo azul. Sombra sob o busto: ângulo 45°, blur 40px, preto 25% opacidade.

**Fundo:** sólido azul escuro com **4% noise/grain** para evitar banding. Opcional: elementos gráficos sutis (linha geométrica fina, ponto luminoso) no canto contrário ao rosto.

**Saturação:** fundo dessaturado (para não competir com o rosto); pele em tom natural; amarelo/coral vivos nos números.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Retrato do instrutor à esquerda (45% da largura), recortado do busto para cima, olhando levemente à direita (em direção às credenciais)
2. Nome do instrutor no topo-direito, caixa alta, 2 linhas max
3. Tag "INSTRUTOR" ou "PROFESSOR HEAD" em pequena faixa colorida acima do nome
4. Lista de 3 credenciais em bullets verticais (direita-centro) com ícones check minimalistas
5. Número-hero (ex: "12 ANOS" ou "8.000 ALUNOS") em amarelo, bottom-right, rotação 0°
6. CTA retangular full-width na base
7. Logo do curso discreto (bottom-left, 8% largura)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: tag "INSTRUTOR" + nome do instrutor centralizado
- 15-55%: retrato grande centralizado (rosto ocupa 40% da altura desta faixa)
- 55-75%: credenciais empilhadas em 3 bullets centralizados
- 75-85%: número-hero em amarelo
- 85-95%: CTA full-width

**16:9:** NÃO SUPORTADO. Retrato vertical + lista de credenciais perde hierarquia em wide. Para banner 16:9 use F340 (Certification/Credential Offer) em versão wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a professional Instructor Spotlight ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal layout):
- Background: solid deep navy {BG_PRIMARY} with subtle 4% film grain, no banding, optional faint thin geometric line in top-right corner
- Left 45% width: photorealistic editorial portrait of {INSTRUCTOR_VISUAL}, bust-up framing, eye-line slightly to the right toward the credentials, soft-box key light from top-left at 45 degrees, gentle fill light from right at 30% opacity, skin in natural tones, background bokeh behind the person, drop shadow at 45 degrees with 25% opacity and 40px blur
- Top-right: instructor name "{INSTRUCTOR_NAME}" in bold uppercase white, Montserrat Bold style, max 2 lines
- Above the name: small colored pill tag "{INSTRUCTOR_TAG}" in vibrant {BADGE_BG} or {BADGE_TEXT} with white text
- Center-right: vertical list of 3 credentials "{CREDENTIAL_1}", "{CREDENTIAL_2}", "{CREDENTIAL_3}" each prefixed with a minimalist white check icon, Inter SemiBold 24-28pt white text
- Bottom-right: hero number "{HERO_STAT}" in massive Montserrat Black condensed {ACCENT}, for example "12 ANOS DE EXPERIÊNCIA" or "8.000 ALUNOS"
- Base bottom strip: full-width {CTA_BG} rectangular CTA button with white uppercase text "{CTA_TEXT}"
- Bottom-left corner: small course logo at 8% width

STYLE:
- Editorial commercial portrait aesthetic, clean minimalist, high-trust tone
- All text solid flat colors with correct spelling mandatory
- Only the portrait has photographic lighting — all UI elements are flat vector
- Premium but approachable, not influencer-selfie
- Scroll-stopping at 200px thumbnail height
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Instructor portrait (face + bust)
2. Instructor name
3. Hero stat number
4. Credentials list
5. CTA
6. Tag pill

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15%: tag "{INSTRUCTOR_TAG}" + instructor name "{INSTRUCTOR_NAME}" centered white uppercase
- Middle (15-55%): enlarged portrait centered, face looking directly at camera, same lighting specs
- Middle-lower (55-75%): 3 centered credential bullets with check icons
- Lower (75-85%): hero stat "{HERO_STAT}" in yellow #FFD60A centered
- Bottom (85-95%): full-width coral CTA button

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Longevidade 55+: Protocolo de Creatina"` |
| `INSTRUCTOR_NAME` | sim | — | `"DR. CARLOS MOREIRA"` |
| `INSTRUCTOR_VISUAL` | sim | — | `"brazilian male doctor, 50s, gray hair, white clinical coat over dark shirt, warm confident expression"` |
| `INSTRUCTOR_TAG` | sim | `"INSTRUTOR"` | `"PROFESSOR"` / `"HEAD COACH"` / `"MENTOR"` |
| `CREDENTIAL_1` | sim | — | `"12 anos tratando longevidade"` |
| `CREDENTIAL_2` | sim | — | `"Ex-pesquisador da USP"` |
| `CREDENTIAL_3` | sim | — | `"Autor de 3 livros best-sellers"` |
| `HERO_STAT` | sim | — | `"8.000 ALUNOS"` |
| `CTA_TEXT` | sim | `"QUERO APRENDER"` | `"INSCREVER AGORA"` |
| `TONE` | sim | `"authoritative-warm"` | `"academic"` / `"charismatic"` / `"authoritative-warm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"coaching"` / `"mentorship"` |
| `PRODUCT_STYLE` | sim | `"premium-educational"` | `"academic"` / `"premium-educational"` / `"playful"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0F172A"` (substitui o azul do fundo) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade direta):**
```
O Dr. Carlos Moreira passou 12 anos pesquisando longevidade no HC-USP.

Agora ele ensina, em 8 aulas, o protocolo que já ajudou 8 mil pessoas acima dos 55 a recuperar força e disposição.

Inscrições abertas até domingo.
```

**Primary Text — Variação B (narrativa + prova):**
```
Quando o Dr. Carlos começou a tratar pacientes 55+, percebeu que quase ninguém sabia COMO usar creatina direito.

Ele virou isso em um curso curto, direto, com protocolo semanal.

Resultado: 8.000 alunos, nota média 4.9.

Conhece o instrutor 👆
```

**Primary Text — Variação C (quebra de objeção):**
```
"Mais um curso de internet?"

Esse é diferente: o instrutor tem 12 anos de pesquisa clínica, não só Instagram.

Dr. Carlos Moreira — ex-HC-USP, autor de 3 livros, 8 mil alunos formados.

Conhece o método.
```

**Título do anúncio (headline):**
- A: `Conheça o Dr. Carlos Moreira`
- B: `12 anos de pesquisa em um curso`
- C: `O médico por trás do Protocolo 55+`

## Variações A/B do Formato

1. **V1 — Retrato à Direita:** inverta o layout (rosto à direita, credenciais à esquerda). Melhor para criativos em que o lead magnet/produto precisa estar ao lado do rosto na narrativa. Mantém a mesma paleta.
2. **V2 — Fundo Claro Premium:** troque fundo azul por off-white #F8F9FA + cor de destaque cinza-azulado #1E3A8A e coral. Percepção "acadêmica / universidade" — bom para público 45+ conservador.
3. **V3 — Split com Aula na Tela:** metade esquerda = retrato; metade direita = mockup de laptop mostrando o instrutor ensinando. Prova de produto + autoridade no mesmo frame.

## Compliance (BR)

- **CDC + Art. 37:** credenciais exibidas devem ser verificáveis — cuidado com "professor da USP" se foi apenas aluno. Use termos exatos ("ex-pesquisador", "convidado", "alumni").
- **Meta Ads:** fotos de pessoas de saúde não podem insinuar cura/diagnóstico médico. Headline focada em "aprender" e "protocolo", nunca em "curar".
- **CFM / Saúde 55+ (Douravita):** se o instrutor é médico registrado, CRM + UF devem aparecer no rodapé do site/landing (não precisa no ad). Nunca prometer "cura da osteoporose" ou similar no visual.

## Export Specs

- Formato: PNG (preferido para pele nítida em texto) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F337-{instrutor-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- Logo do curso em alta resolução (rodapé)
- Selos de imprensa ("Como visto em Veja, Folha")
- CRM / credencial oficial em fonte pequena
- URL / short link
- QR code

## Erros Comuns

1. **Rosto pequeno demais:** se ocupa <30% da altura do frame, perde o gatilho de reconhecimento facial. Cortar do busto para cima sempre.
2. **Credenciais vagas:** "especialista renomado" não converte — usar números e instituições (12 anos, HC-USP, 8.000 alunos).
3. **Sorriso artificial / pose de agência:** expressão precisa parecer confiante e natural, não posada. Fotos LinkedIn-perfeitas reduzem CTR.
