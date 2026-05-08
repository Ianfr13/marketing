---
id: F305
template_version: 2.0
name: Business / Entrepreneur Account
category: Finance
subcategory: Business Banking
industry: finance
ad_type: static
angles:
- produtividade
- sem-taxa
- crescimento
- empreendedorismo
funnel_stages:
- tofu
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- app-install
- conversao-direta
avoid_for:
- consumer-focused
- premium-luxo
event_tags:
- mei-deadline
- tax-season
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
    supported: true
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  unsupported:
  - id: gdn_mobile_banner
    reason: 320x50 sem espaço para benefícios+CTA
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BADGE_BG: '#F97316'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#F97316'
  CTA_TEXT: '#FFFFFF'
---

# Business / Entrepreneur Account

Anúncio estático de conta PJ / MEI / para empreendedores com ênfase em zero-taxa e ferramentas de gestão. TOFU/MOFU para captura de lead de fintech PJ ou banco digital de business.

## Psicologia

- **Libertação da burocracia:** ver "sem taxa" e "abre em 5 min" ativa alívio pra quem tem trauma de banco tradicional.
- **Identidade aspiracional:** linguagem "empreendedor/dono do próprio negócio" cria pertencimento tribal.

## Visual DNA

**Paleta:** Fundo preto (#0A0A0A) ou azul-business (#0F172A); destaque laranja-empreendedor (#F97316) ou verde-money (#10B981); texto branco (#FFFFFF); CTA laranja sólido.

**Tipografia:** Headline Montserrat Bold 40pt caps; Números Anton Black; Body Inter Regular 18pt; CTA Montserrat SemiBold 22pt.

**Iluminação:** laptop/celular com tela do app em foco; luz frontal soft + rim light lateral. Ícones flat coloridos para features (pix, boleto, maquininha).

**Fundo:** sólido ou com textura sutil de gráfico crescente (4% opacity).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top-center: headline "{HEADLINE}"
2. Centro-esquerda: hand segurando celular com tela do app PJ
3. Centro-direita: bullet list de 3-4 benefícios com ícones: "Pix grátis ilimitado", "Boleto sem taxa", "Maquininha inclusa"
4. Destaque badge: "R$ 0,00 taxa de manutenção"
5. Rodapé: CTA laranja full-width

**9:16 (vertical):**
- Top 15%: headline
- 15-40%: celular/laptop com app
- 40-70%: lista de benefícios
- 70-85%: CTA
- 85-100%: tag BACEN + tipo-conta

**16:9 (yt_masthead, taboola):** SUPORTADO. Dispositivo à esquerda, benefícios+CTA à direita. Feel institucional aceito em native.

## Prompt Template Nano Banana Pro

### Base (1:1 e 4:5)

```nano-banana-template
Create a business/entrepreneur banking ad in {ASPECT_RATIO} aspect ratio for {BANK_NAME}.

COMPOSITION (horizontal layout):
- Background: deep business {BG_PRIMARY} solid with subtle growth-chart pattern at 4% opacity
- Top-center: headline "{HEADLINE}" in white Montserrat Bold uppercase, 2 lines max
- Center-left (40% width): photorealistic hand holding a modern smartphone showing the {BANK_NAME} PJ app interface with dashboard visible, soft frontal lighting plus rim light from left
- Center-right: vertical list of 4 benefit items, each with a flat colored icon (PIX icon, barcode/boleto icon, card reader icon, graph icon) and bold white label "{BENEFIT_LIST}"
- Floating badge above benefits: {BADGE_BG} circle with {BADGE_TEXT} text "R$ 0 / taxa mensal" rotated -8 degrees
- Bottom strip: full-width {CTA_BG} CTA button with white bold text "{CTA_TEXT}"
- Below CTA: small tag "{BANK_NAME} - {ACCOUNT_TYPE} - BACEN autorizado"

STYLE:
- Business-focused fintech aesthetic, confident and productive
- All text solid flat, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Phone with app
2. Zero-fee badge
3. Headline
4. Benefit list
5. CTA
6. BACEN tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top 15%: Headline
- 15-40%: Phone with app centered
- 40-70%: Benefits list vertical
- 70-85%: Orange CTA
- 85-100%: BACEN tag

Everything else identical to base.
```

### Override 16:9 (Masthead/Taboola)

```
Replace COMPOSITION with landscape:
- Left 45%: Phone/laptop with app
- Right 55%: Headline + benefits list + CTA stacked
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BANK_NAME` | sim | — | `"Nubank PJ"` / `"Stone"` |
| `PRODUCT_STYLE` | sim | `"business-fintech"` | `"business-fintech"` |
| `PRODUCT_CATEGORY` | sim | `"business-banking"` | `"business-banking"` |
| `ACCOUNT_TYPE` | sim | — | `"Conta PJ MEI"` |
| `HEADLINE` | sim | — | `"CONTA PJ\nQUE NÃO COBRA TAXA"` |
| `BENEFIT_LIST` | sim | — | `"PIX ilimitado grátis, Boleto R$0, Maquininha inclusa, Emissão de NF"` |
| `CTA_TEXT` | não | `"ABRIR MINHA CONTA"` | `"CADASTRAR MEU CNPJ"` |
| `TONE` | sim | `"empowering"` | `"empowering"` / `"pragmatic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (pain-agitate):**
```
"Conta PJ grátis" no banco tradicional: R$ 40/mês de manutenção escondido.

Na nossa: R$ 0,00. Real. Pra sempre.

+ PIX ilimitado, boleto grátis, maquininha sem aluguel.
```

**Primary Text — Variação B (pragmática):**
```
Abra sua conta PJ em 5 minutos pelo celular.

- MEI, ME, LTDA e SA
- Sem taxa de manutenção
- Emite nota fiscal no app
- Cartão físico + virtual grátis
```

**Primary Text — Variação C (comunidade):**
```
+ de 500 mil empreendedores já migraram.

Não é coincidência — é a conta PJ que realmente cabe no seu bolso.
```

**Título do anúncio (headline):**
- A: `Conta PJ sem taxa`
- B: `Abre em 5 min no celular`
- C: `PIX ilimitado grátis`

## Variações A/B do Formato

1. **V1 — Hero Ícone Moedinha:** substitui celular por ilustração flat de moeda/cofre sorrindo. Menos realista, mais playful — melhor em audiência MEI jovem.
2. **V2 — Black Friday Edition:** fundo preto + orange accent extra + headline "BONUS DE ABERTURA: R$ 50". Para campanha sazonal.
3. **V3 — Dashboard Focus:** em vez de celular, screen recording estático do dashboard financeiro (gráficos + saldo). Mais funcional, menos emotivo.

## Compliance (BR)

- **BACEN:** distinção obrigatória entre "conta corrente" (bancos) e "conta de pagamento" (IPs) — não usar termos trocados.
- **Meta Ads:** disclosure CNPJ + domínio verificado.
- **CDC:** "grátis" deve ser grátis sem pegadinha — se taxa aparece após N movimentações, informar.

## Export Specs

- Formato: PNG ou JPG 90%, <1MB
- Color space: sRGB
- DPI: 72
- Nome do arquivo: `F305-{bank-slug}-{type}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo BACEN + CNPJ da IP
- Stores Google/Apple badges
- Fine print "Condições podem mudar"
- URL + QR code
- Ícones oficiais PIX (Banco Central vetorial)

## Erros Comuns

1. **Benefícios vagos ("tudo grátis"):** empreendedor é cético — listar 4 bullets específicos e mensuráveis.
2. **Celular com app genérico:** tela precisa parecer do app real — se for mock, MEI detecta como stock image e engaja 40% menos.
3. **CTA consumer ("Baixar o app"):** PJ responde a "Abrir conta" ou "Cadastrar CNPJ" — consumer-speak reprova CPA.
