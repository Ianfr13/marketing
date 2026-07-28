# Brief de anúncio — [ID]  (ex.: A3 = ângulo A, 3ª peça da leva)

> Um por criativo. É anúncio de **teste** — copy mínima, o que importa é o
> hook + a estrutura + a imagem. Salvar em `.offer/<oferta>/briefing/ads/anuncio-[ID].md`.

## Identificação
- **ID:** [A1 … A5 / B1 … B5 — letra = ângulo, número = posição na sequência]
- **Ângulo:** [nome do ângulo] · **Persona-alvo:** [apelido da persona]
- **Posição na leva:** [3/5] · **Continua o:** [ID anterior] · **Entrega pro:** [ID seguinte]
- **Etapa do funil:** TOFU (1–2) | MOFU (3–4) | BOFU (5)
- **Função:** [dor/clickbait · conteúdo/CPM · mecanismo · prova · oferta+garantia]
- **Público:** [frio · engajou 1–2 · visitou site · checkout aberto]

## Costura com a leva (sem isso o criativo não entra)
- **Loop que FECHA** (pergunta que o anterior deixou no ar): "…"
- **Loop que ABRE** (o que o próximo responde): "…"
- **Degrau de consciência:** [problema · problema→solução · solução · produto · mais consciente]
- **Formato do criativo:** [depoimento · antes-depois · texto-dominante · produto-em-uso ·
  comparacao · lista-numerada · ugc-selfie · captura-de-conversa · grafico-simples ·
  close-de-detalhe · demonstracao · bastidor] — **tem que ser diferente das outras 4
  peças da leva**. Cinco variações da mesma imagem viram cluster de Entity-ID no Meta.
- **Referência própria:** cada peça usa uma referência diferente. **Nenhuma peça é input
  de outra** — não existe herança visual entre elas.

## Copy do anúncio
- **Hook / headline** (1 linha, **máx. 80 caracteres** — é o texto que vai na arte): "…"
  - Molde usado: [nº/nome do molde em construcao-de-promessa.md]
  - Fonte da frase (VoC/brief): [url ou "brief"]
- **Texto primário** (2–4 linhas, tom da marca): …
- **CTA:** [Saiba mais · Quero entender · Quero começar · …]
- **Passou pelo Human Pass?** [sim/não — anti-ai + humanizer]

### A copy sai do benchmark + dos fundamentos (nada é travado)

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/ads_copy.py .offer/<oferta> --persona "<persona>"
```

Devolve três coisas de uma vez:

1. **material** — dor, fala do avatar, mecanismo, prova, oferta, objeção, trava,
   cada item **com a fonte** (é o que vai em `Fonte da frase`);
2. **benchmark** — o que os anúncios que estão rodando fazem (de
   `banco-referencias.json`). O formato do criativo sai daqui. **Nome livre**:
   se o benchmark é print de comentário do TikTok, o formato é
   `print-de-comentario-do-tiktok` e ponto;
3. **fundamentos** — os 28 moldes de promessa com lacuna pra preencher.

O hook sai de um molde preenchido com o material real — não do zero, não
inventado. Escreva o anúncio inteiro: headline, texto primário e CTA.

O validador não trava nada disso. Ele **avisa** quando a copy contraria a
referência que a própria peça declarou em `reference_analysis`: referência que é
fala de alguém (print, depoimento, selfie) com copy de narrador; referência com
número/ranking e hook sem dado; arte dominada por texto com headline de 90
caracteres. E avisa a expectativa de etapa — topo vende problema, meio o
mecanismo, fundo a oferta com CTA de ação. Tudo isso é decisão sua.

**Erro mesmo** só o que é leva se repetindo: mesmo texto primário em duas peças,
mesmo CTA nas cinco, mesmo hook, mesma referência, mesmo sujeito/paleta/estilo.

## Estrutura de referência (escolhida na página de seleção)
- **Peça de referência (URL):** [swipeflow url]
- **Imagem de referência (URL do asset):** [url — vira `image` do edit]
- **Estrutura roubada:** [layout · hook visual · posição do texto · tipo de prova · CTA]
- **Manter da referência:** [enquadramento/layout/…]
- **Trocar:** [pessoa · cenário · produto · texto]

## Prompt de imagem — **JSON, em inglês, todos os campos**

> É JSON de propósito: o validador confere chave por chave, então campo esquecido
> ou vago não passa. Cole o JSON inteiro (minificado ou não) como o `prompt` da
> chamada. Só `text_on_image.headline` fica em pt-BR — é o texto que vai na arte.
> Quanto mais específico o valor, menos o modelo inventa.

```json
{
  "id": "A3",
  "aspect": "1024*1280",
  "task": "edit this reference image into a Brazilian-market static ad",
  "creative_format": "depoimento",
  "reference_analysis": {
    "reference_file": "refs/A3.jpg",
    "layout": "single subject left third, headline banner across the top",
    "composition": "medium shot, subject facing camera, product bottom-right",
    "text_position": "headline top, small proof line under the subject",
    "proof_element": "before/after split with a circled number",
    "why_it_works": "the eye lands on the face, then the headline, then the proof"
  },
  "subject": {
    "age": 62,
    "gender": "woman",
    "ethnicity": "Brazilian, warm mid-tone skin",
    "hair": "silver, shoulder-length, natural texture",
    "build": "fit and active, upright healthy posture",
    "expression": "genuine relaxed smile, eyes engaged",
    "wardrobe": "casual activewear, teal top, no visible brand logos"
  },
  "action": "climbing a residential staircase with ease, one hand lightly off the rail",
  "setting": "bright home stairwell, clean and uncluttered, everyday Brazilian home",
  "lighting": "soft natural daylight, warm, no harsh shadows",
  "camera": "85mm portrait, shallow depth of field, eye-level, photoreal",
  "style": "FROM THIS PIECE'S REFERENCE — lighting/grain/finish you saw on the ref file, never a shared leva look",
  "text_on_image": {
    "headline": "HOOK EM PT-BR, igual ao da copy",
    "placement": "top third",
    "treatment": "bold, high-contrast, fully legible, no gibberish characters",
    "support_text": "botao: Quero entender · bullets: mais firmeza, 8 min por dia"
  },
  "palette": "FROM THIS PIECE'S REFERENCE — the colors you read on the ref file for THIS ad only, never a shared leva palette",
  "keep_from_reference": ["layout", "framing", "text placement"],
  "change_from_reference": ["replace the person with the subject above", "new setting", "our product"],
  "negative": [
    "no distorted hands",
    "no fake-looking faces",
    "no unreadable text",
    "no logo, packaging or product label from any other brand",
    "no invented testimonial, quote, customer name or location",
    "no text copied or translated from the reference image",
    "no physical product, bottle, jar, box or packaging",
    "no frailty, illness, or a person who looks unwell"
  ]
}
```

- `aspect`: `1024*1024` (1:1 feed) · `1024*1280` ou `1024*1536` (4:5 e 2:3 feed) · `1080*1920` (9:16 stories).
- `reference_analysis`: **baixe a referência pra `refs/[ID].jpg` e leia a imagem**
  (Read no arquivo) antes de escrever o prompt. Descreva o que você viu, não o que
  a URL sugere. O validador exige que o arquivo exista em disco.
- `palette` e `style`: saem da referência **DAQUELA** peça (a que você leu em
  `reference_analysis.reference_file`), nunca de um bloco de direção de arte
  compartilhado pela leva. Mesma paleta/estilo em 10 peças = cluster de Entity-ID.
- `creative_format`: igual ao campo do brief e **único na leva** — peça nenhuma
  herda de peça nenhuma, e cada uma edita a referência dela.
- **`support_text`: escreva TODO texto que não é a headline** — botão, bullets,
  selo, preço. Sem isso o modelo copia o da referência: no teste o botão saiu em
  espanhol ("OBTÉN TU IMPRIMIBLE GRATIS") e os três bullets do concorrente vieram
  traduzidos como se fossem claims nossos.
- **Hook com acento.** A arte sai literalmente como você escreveu: `forca sem ir
  ao chao` virou tipografia de 200px sem acento nenhum.
- **Compliance da imagem:** vitalidade/aspiração; nunca fragilidade, doença, "velhice"; sem cura/milagre.
- **Oferta digital = zero produto físico** em qualquer peça: nada de frasco, pote,
  caixa, cápsula, embalagem ou entrega. O validador detecta pelo briefing (forma do
  produto, não o veículo) e cobra a trava no `negative`. Oferta de suplemento:
  `ads_validate.py <dir> --fisico`.
- **`depoimento` só com depoimento REAL**: `Fonte da frase` tem que ter a URL do
  depoimento aprovado, senão o validador recusa. Sem asset, escolha outro formato —
  no teste o modelo assinou "Lúcia, 62 anos, Belo Horizonte, MG" do nada.

## Geração
- **Chamada:** `image_to_image(image=<a referência DESTA peça>, images=[], model="openai/gpt-image-2/edit", prompt=<acima>, output_directory=".offer/<oferta>/briefing/ads/gen")`
  - sem referência → `text_to_image(model="openai/gpt-image-2/edit", prompt=<acima>, size=<aspect>)`
  - as 5 peças **rodam em paralelo** — nenhuma espera pela outra, porque nenhuma
    depende do resultado da outra
- **Arquivo gerado:** `.offer/<oferta>/briefing/ads/gen/[ID].png`
- **Resultado:** [aprovado / regerar — o que ajustar no prompt]
