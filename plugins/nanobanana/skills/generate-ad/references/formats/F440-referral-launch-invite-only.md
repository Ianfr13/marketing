---
id: F440
template_version: 2.0
name: Referral Launch / Invite-Only
category: Launches & Crowdfunding
subcategory: Referral & Invite-Gated
industry: multi
ad_type: static
angles: [exclusividade, referral, gatekeeping, rede-social]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [launch, growth-viral, community-building, lead-gen]
avoid_for: [flash-sale, cold-impulse, high-ticket-b2b]
event_tags: [launch, referral, invite-only, waitlist]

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
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — convite de rede viola diretriz editorial" }
    - { id: taboola_feed_square,    reason: "Native — estética de ticket/convite parece promo" }
    - { id: taboola_midarticle,     reason: "Native — invite-only fora de contexto editorial" }
    - { id: yt_masthead,            reason: "Vertical-first, wide corta o ticket visual" }
    - { id: gdn_leaderboard,        reason: "728x90 — ticket + código + CTA não lêem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res perde detalhe do ticket e código" }
    - { id: fb_marketplace,         reason: "Marketplace espera ativo comercial aberto, não invite-only" }
---

# Referral Launch / Invite-Only

Anúncio estático com estética de ingresso/convite digital, campo de código simulado, e a proposta de "entre pela indicação de alguém que já está dentro". Lista de espera viralizada por convite. Usar para lançamentos com estratégia de crescimento por rede, fintechs, apps, comunidades pagas e produtos com ciclo de confiança alta.

## Psicologia

- **Gatekeeping + prestígio de rede:** "só entra por indicação" transforma o produto em clube, multiplicando valor percebido mesmo sem mudar preço.
- **Social proof transitivo:** "fulano me indicou" transfere confiança diretamente — mais poderoso que review porque tem rosto/nome conhecido por trás.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto elegante (#0D0D0D) ou creme sofisticado (#F7F2E8)
- Ticket/convite: fundo contrastante (off-white sobre preto OU preto sobre creme), com textura de papel perfurado
- Texto "INVITE-ONLY" / "SOMENTE POR INDICAÇÃO": dourado (#C9A15C) ou verde musgo (#4B5D3E)
- Campo de código: mono-espaço, outline fino
- Texto principal: preto grafite ou branco
- CTA: preto sólido OU dourado outline

**Tipografia:**
- Tag "INVITE-ONLY": DM Mono Bold uppercase letter-spacing +300
- Nome do programa/produto: Playfair Display SemiBold (editorial) OU Space Grotesk Bold (tech)
- Campo de código: JetBrains Mono Bold, letra grande
- Instruções: Inter Medium
- CTA: Inter SemiBold uppercase

**Iluminação:** se fundo preto, rim light sutil nas bordas do ticket simulando spotlight de galeria. Se fundo creme, soft shadow editorial embaixo do ticket (ângulo 30°, blur 50px, opacidade 15%) para sensação de papel real sobre mesa.

**Fundo:** preto elegante com noise 4% OU creme com textura sutil de papel cotton. Ticket central flutuando com drop shadow. Opcional: bordas perfuradas no ticket (simulando picote de ingresso).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Centro: grande "ticket" ou "cartão convite" retangular (75% da largura, 70% da altura), com textura de papel
2. Topo do ticket: header "INVITE-ONLY" + nome do programa/produto
3. Meio do ticket: subheadline curta ("Só entra quem foi indicado.")
4. Campo simulado para código de convite em mono-espaço (caixa outline com "CÓDIGO DO CONVITE: ________")
5. Pequeno texto abaixo: "Tem um código? Entre. Não tem? Entre na lista de espera."
6. Rodapé do ticket: serial number em pequeno mono ("No. 00847 / 10.000")
7. CTA retangular abaixo do ticket ("USAR MEU CÓDIGO") + link alternativo ("entrar na lista →")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-10%: tag INVITE-ONLY
- 10-75%: ticket em formato vertical ocupando maior parte do frame
- 75-82%: instrução abaixo do ticket
- 82-92%: CTA
- 92-100%: link alternativo (lista de espera)

**16:9:** NÃO SUPORTADO. Ticket/convite exige composição quadrada/vertical. Para placement wide, usar F434 (Live Launch).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an elegant Referral / Invite-Only launch ad in {ASPECT_RATIO} aspect ratio for {PROGRAM_NAME}, with the visual language of a premium club invitation card or concert ticket.

COMPOSITION (horizontal layout):
- Background: {BACKGROUND_TONE} (elegant black #0D0D0D OR sophisticated cream #F7F2E8) with subtle 4% grain or cotton-paper texture
- Center 12-85% width, 15-80% height: a large rectangular "invite ticket" card with:
  - Card surface color: opposite of background ({CARD_TONE} — off-white on dark bg OR dark graphite on cream bg)
  - Subtle paper/card texture
  - Perforated edge detail on left and right sides (simulated ticket stub)
  - Thin border in gold #C9A15C or moss green #4B5D3E
- On the ticket, top section 15-25%: "INVITE-ONLY" tag in DM Mono Bold uppercase letter-spacing +300, gold or green, plus program name "{PROGRAM_NAME}" in Playfair Display SemiBold OR Space Grotesk Bold
- On the ticket, middle section 25-55%: subheadline "{SUBHEADLINE}" (e.g. "Só entra quem foi indicado.") in Inter Medium centered
- On the ticket, lower-middle 55-75%: simulated code input field — a rectangular outlined box with "CÓDIGO DO CONVITE:" label above and "________" placeholder in JetBrains Mono Bold uppercase, letter-spacing to suggest individual character slots
- On the ticket, lower section 75-88%: small explanatory line "{INSTRUCTION_TEXT}" (e.g. "Tem código? Entre agora. Não tem? Lista de espera abaixo.")
- On the ticket, bottom 88-95%: serial number "{SERIAL_NUMBER}" (e.g. "No. 00847 / 10.000") in DM Mono small light gray
- Below the ticket (outside it), bottom 5-12%: solid rectangular CTA button in black #111111 or gold outline, white text "{CTA_PRIMARY}"
- Very bottom: small text link "{CTA_SECONDARY}" (e.g. "entrar na lista de espera →") in light gray or underlined text
- Ticket casts soft drop shadow beneath it (30 degrees, 50px blur, 15% opacity)

STYLE:
- Private club / exclusive invitation aesthetic — confident, calm, collectible
- Ticket must look like a real physical card with paper texture and perforation detail
- Code input field must look plausibly interactive (but static visual)
- All text in solid flat colors, correct spelling mandatory
- Hierarchy: INVITE-ONLY tag > program name > code field > CTA > serial
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Ticket with INVITE-ONLY tag and program name
2. Code input field
3. Primary CTA button
4. Subheadline
5. Secondary CTA link
6. Serial number (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical ticket layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 0-10%: INVITE-ONLY tag floating above ticket
- Middle 10-75%: vertical ticket, full width of safe area, all elements stacked top-to-bottom inside ticket
- 75-82%: instruction below ticket
- 82-92%: primary CTA button
- 92-100%: secondary CTA link

Everything else (palette, texture, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PROGRAM_NAME` | sim | — | `"CLUBE DOURAVITA"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial-club"` | `"editorial-club"` / `"tech-startup"` |
| `SUBHEADLINE` | sim | — | `"Só entra quem foi indicado."` |
| `INSTRUCTION_TEXT` | sim | — | `"Tem código? Entre agora. Não tem? Lista de espera abaixo."` |
| `SERIAL_NUMBER` | sim | — | `"No. 00847 / 10.000"` |
| `BACKGROUND_TONE` | sim | `"elegant-black"` | `"elegant-black"` / `"sophisticated-cream"` |
| `CARD_TONE` | sim | — | `"off-white"` (se bg preto) / `"dark-graphite"` (se bg creme) |
| `CTA_PRIMARY` | sim | `"USAR MEU CÓDIGO"` | `"ENTRAR COM CONVITE"` |
| `CTA_SECONDARY` | sim | `"entrar na lista de espera →"` | `"quero receber convite"` |
| `TONE` | sim | `"private-club"` | `"private-club"` / `"tech-beta"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (gatekeeping direto):**
```
Abrimos o CLUBE DOURAVITA em modo invite-only.

10.000 vagas. Só entra quem tem código de alguém que já está dentro.

Membros recebem: preço fundador, acesso antecipado a lançamentos, convites pra lives privadas.

Tem código? Link na bio.
```

**Primary Text — Variação B (lista de espera):**
```
Não é pra qualquer um. É pra quem foi indicado.

Se você não tem código, entra na lista de espera e, quando algum membro liberar um convite pra você, a gente te avisa.

Paciência e rede importam mais que pressa aqui.
```

**Primary Text — Variação C (viralizador):**
```
Membro do Clube Douravita tem 3 códigos pra distribuir.

Se você recebeu um? Boas-vindas. Não dá pra recusar esse tipo de indicação.
Se você não recebeu? Lista de espera aberta.
```

**Título do anúncio (headline):**
- A: `Clube Douravita — só por convite`
- B: `Só entra quem foi indicado`
- C: `10.000 vagas. Código obrigatório.`

## Variações A/B do Formato

1. **V1 — Cartão Corporativo Tech:** trocar ticket perfurado por cartão sóbrio estilo Apple Card ou cartão de banco digital, em preto com detalhes metálicos. Bom para posicionamento tech/fintech.
2. **V2 — Convite Manuscrito:** substituir ticket impresso por convite em papel cotton com caligrafia à mão, estética de casamento/evento premium. Transfere hospitalidade, bom para serviços premium.
3. **V3 — Terminal Hacker:** ticket substituído por interface de terminal verde fosforescente "ENTER ACCESS CODE: _", fundo preto total. Ultra-tech, bom para produtos dev/cyber.

## Compliance (BR)

- **CDC + Art. 37:** "invite-only" deve ser real — se a URL aceita qualquer código ou cadastro livre, é propaganda enganosa. Sistema precisa validar códigos de convite.
- **Meta Ads:** programas de indicação com recompensa monetária devem ter termos publicados. Meta aprova desde que seja transparente.
- **ANVISA (suplemento Douravita):** clube de acesso não pode implicar fórmula diferenciada para membros — produto é o mesmo, o que muda é preço/acesso.

## Export Specs

- Formato: PNG (preserva textura do ticket e borda perfurada) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F440-{programa-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code
- Logo pequeno da marca (rodapé)
- Legal fine print ("*regulamento do programa em site/clube")
- URL / short link
- Código real de indicação (merge dinâmico por CRM)
- Selos regulatórios

## Erros Comuns

1. **Ticket genérico sem personalidade:** se o ticket parece um retângulo com texto, o conceito de "convite exclusivo" se perde. Precisa de textura de papel, borda perfurada, serial number.
2. **Sem mecanismo real de convite no backend:** o ad promete exclusividade; se o site aceita qualquer cadastro, a promessa quebra na primeira fricção. Backend precisa validar códigos.
3. **Campo de código invisível ou confuso:** se o viewer não entende que é um campo para digitar, não clica. O mock do campo precisa parecer um input real com label claro.
