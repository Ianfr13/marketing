---
id: F316
template_version: 2.0
name: Service Area / Map Card
category: Local Services
subcategory: Geo-Targeting & Coverage
industry: multi
ad_type: static
angles: [relevancia-local, cobertura, proximidade, atendimento-zona]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [geo-targeting, brand-awareness-local, logistica-entrega, prestador-servico]
avoid_for: [e-commerce-nacional, premium-global, digital-only]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",        aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 — mapa detalhado perde resolução legível" }
    - { id: gdn_leaderboard,        reason: "728x90 — mapa ilegível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — marcadores de bairro viram borrão" }
---

# Service Area / Map Card

Anúncio estático que mostra mapa ilustrado da área de atendimento do negócio local: bairros cobertos, raio de entrega, cidades atendidas. Usa um mapa estilizado (não screenshot de Google Maps) com pins, círculo de raio e lista de bairros. Usar para serviços que dependem de geo: delivery próprio, prestador de serviço que vai até o cliente, clínica com área de visita domiciliar.

## Psicologia

- **Relevância Local = Relevância Pessoal:** o cérebro filtra ofertas por "isso é pra mim?" — ver o próprio bairro no anúncio elimina essa dúvida em <500ms.
- **Prova de Capacidade Operacional:** mostrar a cobertura concreta sinaliza que o negócio opera de verdade, não é só um perfil no Instagram.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde mapa (#E8F5E9) ou off-white (#FAFAF8) simulando papel topográfico
- Mapa: traços minimalistas em cinza médio (#64748B) com ruas principais destacadas em cinza escuro
- Área coberta: overlay verde de marca (#1A5D3A) em 25% opacidade
- Raio de atendimento: círculo tracejado em cor de destaque (#DC2626 vermelho ou #10B981 verde)
- Pins: cor de marca sólida com ícone branco dentro
- Texto principal: cinza escuro (#0F172A)
- CTA: cor contrastante pop

**Tipografia:**
- Headline: Montserrat Bold caixa alta
- Nomes dos bairros: Inter Medium
- Legenda do mapa: Inter Regular small
- CTA: Inter SemiBold caixa alta

**Iluminação do produto:** sem produto físico. Mapa é elemento gráfico flat. Se houver carro de entrega ou ícone do serviço, inclinação 12° e drop shadow leve.

**Fundo:** papel texturizado em 5% opacidade ou grid topográfico (linhas curvas sutis 8% opacidade) simulando mapa antigo estilizado.

**Saturação:** baixa no mapa base, alta apenas nos pins e no círculo de cobertura.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10-20%: Headline "ATENDEMOS SUA REGIÃO?"
2. Meio 22-70%: Mapa estilizado centralizado com pins nos bairros, círculo de raio em destaque, label da cidade
3. Abaixo do mapa (70-82%): Lista em 2 colunas de bairros atendidos (chips ou checklist)
4. 82-90%: Linha de destaque "FRETE GRÁTIS A PARTIR DE R$ 99" ou "VISITAS EM ATÉ 24H"
5. Base: CTA "VERIFICAR MEU CEP" ou "VER SE ATENDEMOS"
6. Top-right: selo "RAIO DE 15KM" ou "5 BAIRROS COBERTOS"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: 250px topo e base
- Top 10-20%: Headline
- 20-60%: Mapa ampliado centralizado
- 60-78%: Lista vertical de bairros (chips empilhados)
- 78-88%: Linha de benefício
- 88-96%: CTA full-width

**16:9 (Taboola / banner wide):** SUPORTADO. Mapa à esquerda (50-55%), headline + lista de bairros + CTA à direita (45-50%). Bom pra campanhas de delivery regional em Taboola.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a service area map static ad in {ASPECT_RATIO} aspect ratio for {BUSINESS_NAME}.

COMPOSITION (horizontal layout):
- Background: warm off-white #FAFAF8 with subtle 5% paper texture and faint curved topographic lines at 8% opacity, no banding
- Top-center (10-20% height): headline "{HEADLINE}" in dark gray #0F172A Montserrat Bold uppercase, max 2 lines
- Center (22-70% height): stylized illustrated map of {CITY_NAME} neighborhood area, clean minimalist cartography — main streets as 2px dark gray lines, secondary streets 1px lighter gray, parks/water subtle green/blue fills at 15% opacity, not a screenshot style but editorial illustration
- Coverage area overlay: brand color #1A5D3A fill at 25% opacity highlighting the service area, with dashed 3px border in accent color {ACCENT_COLOR}
- Dashed circle marking service radius {RADIUS_KM}km around central pin, with label "{RADIUS_KM}KM" inside small white chip
- Solid map pins at each neighborhood with brand color #1A5D3A and white icon inside, totaling {PIN_COUNT} pins
- Below map (72-82%): two-column grid of neighborhood chips "{NEIGHBORHOOD_LIST}" each chip rounded 999px border, light gray fill, dark text, with small green check icon inside
- Mid-lower (82-90%): benefit line "{BENEFIT_LINE}" in dark gray bold uppercase on a subtle light green strip
- Bottom center (90-96%): rectangular CTA button with rounded 12px corners, {CTA_COLOR} fill, white bold uppercase text "{CTA_TEXT}"
- Top-right corner: small pill badge "{COVERAGE_BADGE}" in dark on semi-transparent white

STYLE:
- Editorial map illustration aesthetic, clean minimalist cartography, warm paper texture
- All text uses solid flat colors with correct spelling mandatory
- Map is illustrated not photographic — never screenshot style
- High legibility at thumbnail size
- Mobile-first, scroll-stopping
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Map with coverage area and pins
2. Headline
3. Neighborhood list chips
4. CTA
5. Benefit line
6. Coverage badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): Headline centered
- Middle (20-60%): Enlarged illustrated map centered, same cartography specs
- Lower-middle (60-78%): Neighborhood chips stacked vertically in single column
- 78-88%: Benefit line
- 88-96%: Full-width CTA button

Everything else (palette, typography, map style) identical to base.
```

### Override 16:9 (Taboola / banner wide)

```
Replace COMPOSITION with horizontal split:
- Left 55%: Map illustration full-height with pins and coverage overlay
- Right 45% stack: headline, neighborhood chips list, benefit line, CTA

Palette and typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUSINESS_NAME` | sim | — | `"Delivery Saúde Douravita"` |
| `PRODUCT_CATEGORY` | sim | `"local-service-coverage"` | `"local-service-coverage"` / `"local-delivery"` / `"home-visit"` |
| `PRODUCT_STYLE` | sim | `"editorial-cartography"` | `"editorial-cartography"` / `"modern-app-style"` |
| `HEADLINE` | sim | — | `"ATENDEMOS SEU BAIRRO?"` |
| `CITY_NAME` | sim | — | `"São Paulo — zona oeste"` |
| `RADIUS_KM` | sim | `"15"` | `"5"` / `"15"` / `"30"` |
| `PIN_COUNT` | sim | `"5"` | `"3"` / `"5"` / `"8"` |
| `NEIGHBORHOOD_LIST` | sim | — | `"Pinheiros, Vila Madalena, Jardins, Perdizes, Higienópolis"` |
| `BENEFIT_LINE` | sim | — | `"FRETE GRÁTIS A PARTIR DE R$ 99"` |
| `COVERAGE_BADGE` | sim | — | `"5 BAIRROS • RAIO 15KM"` |
| `ACCENT_COLOR` | não | `"#DC2626"` | `"#DC2626"` / `"#10B981"` |
| `CTA_TEXT` | sim | `"VERIFICAR MEU CEP"` | `"VERIFICAR MEU CEP"` / `"VER SE ATENDEMOS"` |
| `CTA_COLOR` | não | `"#1A5D3A"` | `"#1A5D3A"` / `"#DC2626"` |
| `TONE` | sim | `"informative-local"` | `"informative-local"` / `"warm-community"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direto + lista):**
```
A Douravita entrega em toda a zona oeste de SP — em até 24h.

Pinheiros, Vila Madalena, Perdizes, Jardins, Higienópolis, Pompéia.

Acima de R$ 149 o frete é grátis. Digita seu CEP no site pra confirmar.
```

**Primary Text — Variação B (pergunta aberta):**
```
Mora na zona oeste?

Tem chance boa de a gente entregar na sua porta em menos de 24h — e o frete sai de graça acima de R$ 149.

6 bairros cobertos. Confere o seu aqui.
```

**Primary Text — Variação C (CTA forte):**
```
Douravita entrega na zona oeste em 24h.

Digita seu CEP aqui → e eu te confirmo na hora se passa pela sua rua.
```

**Título do anúncio (headline):**
- A: `Entregamos no seu bairro?`
- B: `Douravita na zona oeste — 24h`
- C: `Confira se entregamos perto de você`

## Variações A/B do Formato

1. **V1 — Foto satélite estilizada:** trocar mapa ilustrado por vista satélite com filtro de cor. Aparência mais concreta, mas perde charme editorial. Usar em marcas mais corporativas.
2. **V2 — Dois mapas lado a lado:** mostrar "antes" (área original) e "agora" (área expandida). Comunica crescimento — ótimo pra anunciar expansão de cobertura.
3. **V3 — Sem lista de bairros:** manter só o mapa com coverage area + CTA grande "VERIFIQUE SEU CEP". Mais limpo, melhor quando lista de bairros é grande demais pra caber.

## Compliance (BR)

- **CDC Art. 31:** se anuncia cobertura, precisa entregar realmente em todos os bairros listados. Não inflar área pra parecer maior — reclamações geram danos morais.
- **Meta Ads:** formato é compatível com geo-targeting restrito — rodar só pros CEPs reais atendidos, não desperdiçar budget em audiência fora da área.
- **Código de Defesa do Consumidor:** prazo de entrega anunciado vira obrigação contratual — se anuncia "24h", precisa cumprir ou compensar.

## Export Specs

- Formato: PNG (mapa tem traços finos que comprimem mal em JPG) ou JPG 95%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F316-{marca-slug}-{cidade-zona}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — overlay via Figma/Canva:
- Seta/ícone do CTA
- QR code do verificador de CEP
- Logo da marca em miniatura
- Disclaimer legal "*cobertura pode variar por rua"
- URL/deep link do verificador
- Ícones de modal de entrega (moto/caminhão) se aplicável

## Erros Comuns

1. **Screenshot de Google Maps:** viola TOS do Google Maps em mídia paga + visualmente destruído. Sempre usar mapa ilustrado ou vetorial licenciado.
2. **Lista de bairros muito longa:** mais de 8 bairros vira ilegível no thumbnail. Se a cobertura é grande, apostar no raio/CEP-checker em vez da lista.
3. **CTA genérico ("Saiba mais"):** formato é de verificação — CTA precisa ser ação direta: "Verificar Meu CEP", "Confirmar Endereço", "Ver Se Atendemos".
