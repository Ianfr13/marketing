---
id: F346
template_version: 2.0
name: Money-Back Guarantee
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
angles: [risk-reversal, garantia, trust-building, objection-handling]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, objection-handling, retargeting, trust-building]
avoid_for: [tofu-cold, produto-impossivel-reembolsar, hard-sell-flash]
event_tags: [launch, evergreen, cohort-open, black-friday]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "16:9 — selo circular dominante não acomoda em wide" }
    - { id: taboola_midarticle,     reason: "16:9 — layout centralizado não escala" }
    - { id: yt_masthead,            reason: "16:9 — selo de garantia perde presença em wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — selo + texto de condições ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — selo ilegível em thumb" }
---

# Money-Back Guarantee

Anúncio estático centrado em um selo grande de garantia de reembolso (7, 15 ou 30 dias) + explicação curta de como funciona + CTA. É um formato de reversão de risco: o prospect vê que pode testar sem medo e o custo de decidir cai dramaticamente. Usar em MOFU/BOFU, especialmente em retargeting que abandonou checkout.

## Psicologia

- **Reversão de risco (risk-reversal):** se pode pedir dinheiro de volta, a decisão deixa de ser "comprar" e vira "experimentar" — barreira psicológica cai 50-70%.
- **Confiança projetada:** uma marca que oferece garantia parece segura do próprio produto — mais do que reviews ou selos institucionais.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-escuro profundo #064E3B ou azul-marinho #0F172A com degradê sutil
- Selo principal: dourado #D4AF37 circular grande com texto navy #0F172A central
- Borda do selo: dourada com textura de moeda (serrilhada estilo selo oficial)
- Texto principal: branco puro #FFFFFF
- Destaque numérico ("7 DIAS" ou "30 DIAS"): amarelo impacto #FFD60A dentro do selo
- CTA: coral #E94560 ou dourado sólido
- Ícone de escudo/cadeado: branco sobre o selo para reforçar confiança

**Tipografia:**
- Selo "GARANTIA" topo: Montserrat Black 28-36pt caixa alta (arco superior do selo)
- Número de dias (dentro do selo): Montserrat Black condensed 120-160pt
- "DIAS DE GARANTIA" no selo: Inter Bold 20-24pt caixa alta
- Headline: Montserrat Bold 44-52pt caixa alta
- Bullets de condições: Inter SemiBold 20-24pt
- CTA: Montserrat Bold 28pt

**Iluminação do selo:** selo circular com brilho metálico (specular highlight no canto superior esquerdo), sombra circular sob (ângulo 45°, blur 32px, preto 30%). Textura sutil de gravura/moeda na borda para parecer selo oficial. Anel externo decorativo com padrão pequeno.

**Fundo:** verde-escuro ou navy sólido com **4% noise** + elementos sutis de confiança (ícone de escudo/cadeado muito leve ao fundo a 5% opacidade).

**Saturação:** fundo dessaturado escuro; dourado em saturação máxima (chama a atenção); amarelo vibrante no número central.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Selo dourado GIGANTE dominando o lado esquerdo (50% da largura), centralizado verticalmente
2. Headline no topo-direito em 2 linhas ("TESTE SEM RISCO / POR 7 DIAS")
3. 2-3 bullets curtos à direita explicando condições:
   - "Não gostou? Devolvemos 100%"
   - "Sem pergunta, sem burocracia"
   - "Contato direto pelo WhatsApp"
4. Micro-texto legal abaixo: "*aplicam-se termos da landing"
5. CTA full-width na base
6. Logo bottom-left 8%

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: headline curta centralizada
- 12-60%: selo dourado dominante centralizado
- 60-80%: 3 bullets empilhados centrados
- 80-90%: CTA full-width

**16:9:** NÃO SUPORTADO. Selo circular dominante perde em wide. Para 16:9 usar F132 (Feature Comparison Bar) adaptado com selo no canto.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Money-Back Guarantee ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal layout):
- Background: deep forest green #064E3B or navy #0F172A with 4% film grain and faint shield/lock icon watermark at 5% opacity
- Left 50% width, vertically centered: massive gold #D4AF37 circular guarantee seal (occupying 80% of column height), with serrated coin-style outer border, subtle metallic specular highlight in top-left quadrant, drop shadow at 45 degrees 30% opacity 32px blur
  - Seal inner content: arc of "GARANTIA" in Montserrat Black uppercase navy 28-36pt along the top, then huge central "{GUARANTEE_DAYS}" in Montserrat Black condensed 120-160pt yellow #FFD60A, below it "DIAS" in Inter Bold uppercase 20-24pt navy, small shield or lock icon at the very bottom of the seal
- Right 50%: headline "{AD_HEADLINE}" in white bold uppercase Montserrat Bold, 2 lines max, at the top
- Below headline: vertical list of 3 condition bullets "{CONDITION_1}", "{CONDITION_2}", "{CONDITION_3}" each prefixed with a small gold check icon, Inter SemiBold 20-24pt white
- Micro legal text "{LEGAL_MICRO}" in smaller Inter Regular gray italic
- Bottom strip: full-width coral #E94560 rectangular CTA button with white bold uppercase text "{CTA_TEXT}"
- Bottom-left: small course logo at 8% width

STYLE:
- Premium trust-seal aesthetic, notary/official-document visual codes
- All text solid flat colors with correct spelling mandatory
- Only the seal has realistic metallic depth and highlight — all other UI flat vector
- Gold dominant on seal, yellow inside, dark green/navy background for gravitas
- Scroll-stopping at 200px thumbnail height
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Guarantee seal
2. Headline
3. Condition bullets
4. CTA
5. Legal micro text
6. Logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 12%: headline "{AD_HEADLINE}" centered white uppercase
- Middle (12-60%): enlarged gold guarantee seal centered, same metallic specs
- Middle-lower (60-80%): 3 condition bullets centered with gold check icons
- Bottom (80-90%): full-width coral CTA button

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Protocolo 55+ Douravita"` |
| `AD_HEADLINE` | sim | — | `"TESTE SEM RISCO\nPOR 7 DIAS"` |
| `GUARANTEE_DAYS` | sim | `"7"` | `"7"` / `"15"` / `"30"` |
| `CONDITION_1` | sim | — | `"Não gostou? Devolvemos 100%"` |
| `CONDITION_2` | sim | — | `"Sem pergunta, sem burocracia"` |
| `CONDITION_3` | sim | — | `"Reembolso direto via WhatsApp"` |
| `LEGAL_MICRO` | sim | `"*aplicam-se termos da landing"` | `"*condições completas em douravita.com.br/garantia"` |
| `CTA_TEXT` | sim | `"TESTAR SEM RISCO"` | `"INSCREVER COM GARANTIA"` / `"COMEÇAR PROTEGIDO"` |
| `TONE` | sim | `"confident-reassuring"` | `"confident-reassuring"` / `"premium-official"` / `"friendly-safe"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"coaching"` / `"mentorship"` |
| `PRODUCT_STYLE` | sim | `"premium-trust"` | `"premium-trust"` / `"editorial"` / `"bold"` |
| `SEAL_COLOR_OVERRIDE` | não | `"#D4AF37"` (dourado) | `"#10B981"` (verde) / `"#1E3A8A"` (azul oficial) |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (reversão de risco direta):**
```
Você tem 7 dias pra testar o Protocolo 55+ sem perder nada.

Entrou, achou que não é pra você — manda mensagem, devolvemos o valor inteiro. Sem pergunta, sem formulário.

O risco fica com a gente.

👆 Testar agora
```

**Primary Text — Variação B (quebra de ceticismo):**
```
"E se eu não me adaptar?"

Entendi. Por isso o Protocolo 55+ tem 7 dias de garantia — se você não curtir, devolvemos tudo. Não é promoção, é o padrão do curso.

Entra, testa, decide com calma 👆
```

**Primary Text — Variação C (empática):**
```
Tem gente que pensa "e se eu comprar e não conseguir fazer?"

Por isso existem os 7 dias. Você entra, assiste as 2 primeiras aulas, mexe na comunidade. Se não fizer sentido — pede reembolso.

A gente prefere que você teste a ficar em dúvida pra sempre.
```

**Título do anúncio (headline):**
- A: `7 dias de garantia total`
- B: `Não gostou? Devolvemos 100%`
- C: `Teste o Protocolo sem risco`

## Variações A/B do Formato

1. **V1 — 30 Dias Premium:** troque para 30 dias, selo maior ainda, fundo preto absoluto + selo dourado. Percepção "garantia forte demais pra ser golpe" — bom para ticket acima de R$ 2.000.
2. **V2 — Selo Verde Moderno:** troque dourado por verde-esmeralda #10B981 como cor do selo. Estética "startup confiável / checkmark tech" — para público mais jovem e tech.
3. **V3 — Selo + Testemunho Mini:** adicione mini-foto + quote curto de um aluno que pediu reembolso e foi atendido ("Testei 5 dias, não rolou pra mim. Eles devolveram sem questionar. Voltei meses depois e cursei até o fim."). Prova social de que a garantia funciona na prática.

## Compliance (BR)

- **CDC + Art. 49 (direito de arrependimento):** compras online de serviço têm por lei 7 dias de arrependimento — anunciar 7 dias é só cumprir a lei, não é diferencial legal. Se anuncia MAIS que 7 (15, 30, 60), aí vira diferencial real.
- **CDC + Art. 37:** condições de reembolso precisam ser efetivamente cumpridas. "Sem burocracia" não pode exigir formulário de 20 campos depois.
- **Meta Ads:** garantia anunciada deve ser honrada. Um reembolso negado gera denúncia → conta pode cair.
- **Saúde 55+ (Douravita):** garantia do curso é separada de eventual produto físico (suplemento). Deixar claro a qual item se aplica.

## Export Specs

- Formato: PNG (preferido para detalhes do selo) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F346-garantia-{dias}dias-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- Link clicável para termos de reembolso
- Logo alta-resolução
- Disclaimer legal completo em 10pt
- URL / short link
- QR code

## Erros Comuns

1. **Selo pequeno demais:** se o selo não ocupa ≥40% da largura, deixa de ser o elemento de ancoragem visual do formato. Ele TEM que dominar.
2. **Prometer "100% de satisfação" sem método claro:** garantia sem prazo definido é vazia. Sempre número de dias + canal de solicitação ("WhatsApp oficial").
3. **Tom defensivo tipo "a gente honra":** soa inseguro. Linguagem confiante ("o risco fica com a gente") performa melhor.
