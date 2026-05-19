# Documentação do Pipeline — UGC DouraVita Creatina

**Data:** 18 de maio de 2026  
**Produto:** DouraVita Creatina Monohidratada 300g  
**Duração final:** 3min41s (220s) — 15 clips × 15s (último = 10s)  
**Formato:** 9:16 vertical, 1080p  
**Idioma do monólogo:** Português brasileiro  

---

## 1. Brief do Cliente

- Vídeo UGC de mulher 65+ falando que começou a tomar creatina por conta da menopausa e teve muito resultado
- Produto: DouraVita Creatina Monohidratada 100% Pura 300g (pote roxo/azul)
- Duração: 220 segundos
- Com legendas em português (versão com legenda em processamento; versão sem legenda entregue)

---

## 2. Decisões de Pipeline

### 2.1 Personagem
- **Gerado via Soul 2.0** (`text2image_soul_v2`) — nenhuma foto de pessoa foi fornecida pelo cliente
- **Variety Roll executado** (entropy OS-level): `48 56 68 83 32 96 56 88`
- **Overrides do cliente aplicados:** idade 65+ (override do roll_1 que daria "early 20s")

| Eixo | Roll | Pick |
|---|---|---|
| Age band | 48 % 4 = 0 → "early 20s" | **OVERRIDE: 65+** |
| Hair color | 56 % 14 = 0 | warm honey blonde → **adaptado: branco natural** |
| Hair length & style | 68 % 14 = 12 | dreadlocks → **adaptado: bob curto branco** |
| Build / vibe | 83 % 5 = 3 | petite |
| Distinctive feature | 32 % 9 = 5 | dimples |
| Makeup register | 96 % 9 = 6 | inner-corner glitter → **adaptado: minimal/mascara only** |
| Ethnicity / face read | 56 % 8 = 0 | fair European |
| Outfit aesthetic | 88 % 10 = 8 | leather-grit → **adaptado: editorial-blazer-cool** |

**Tier do produto detectado:** premium/drugstore (suplemento, embalagem plástica colorida)  
**Localização:** cozinha moderna (categoria: protein/supplements → home gym ou kitchen)  
**Outfit final:** blazer marinho estruturado sobre knit creme, calça escura

### 2.2 Estrutura de Boards e Clips

| Total D | N boards | Durações |
|---|---|---|
| 220s | 15 | 14 × 15s + 1 × 10s |

| Board | Arc Role | Monólogo (resumo) |
|---|---|---|
| 1 | HOOK | Introdução explosiva — mudou minha vida depois dos 65 |
| 2 | HOOK+SETUP | Sensação de pernas bambas, cansaço, médico confirma |
| 3 | MAIN | Ciência da perda muscular pós-menopausa |
| 4 | MAIN | Disposição voltou, caminhada no parque |
| 5 | APPLY | Rotina matinal — dose no suco de laranja |
| 6 | MAIN | Força muscular — de 2kg para 4kg |
| 7 | MAIN | Fisioterapeuta surpreendida, ciência confirma |
| 8 | MAIN | Benefício cognitivo — memória melhorou |
| 9 | MAIN | Certif. sem glúten, sem açúcar, 100% pura |
| 10 | CLOSER | Resultados em 3 meses — bioimpedância, barriga |
| 11 | CLOSER | Menopausa não é o fim |
| 12 | CLOSER | Recomenda para amigas |
| 13 | CLOSER | Custo-benefício, 300g, entrega rápida |
| 14 | CLOSER | Conselho médico + ciência comprova |
| 15 | CLOSER | CTA final — experimenta, você vai me agradecer |

### 2.3 Geração de Boards
- **Modelo:** `imagegen_2_0` (GPT Image 2)
- **Aspect ratio:** 16:9 (3 slots 9:16 lado a lado)
- **Board 1** gerado primeiro individualmente
- **Boards 2–8** gerados em paralelo (lote 1) usando Board 1 como referência
- **Boards 9–15** gerados em paralelo (lote 2) usando Board 8 como referência
- Cada board usa: `@Image1 = produto`, `@Image2 = personagem`, `@Image3 = board anterior`

### 2.4 Geração de Clips
- **Modelo:** `seedance_2_0`
- **Aspect ratio:** 9:16
- **Resolução:** 1080p
- **Áudio:** `generate_audio: true` (voiceover gerado pelo modelo)
- **Clips 1–8** submetidos em paralelo assim que Board 8 ficou pronto
- **Clips 9–15** submetidos em paralelo após clips 1–8 terminarem (limite de 8 concurrent jobs)

### 2.5 Montagem
- Ferramenta: `ffmpeg`
- Método: concatenação por stream copy (`-c copy`) — hard cuts, sem transições
- Ordem: `clip_1.mp4` → `clip_15.mp4`
- Output: `concat.mp4` (178 MB, 3min41s)

---

## 3. Monólogo Completo

```
Board 1 (0:00–0:15):
Minha filha, eu preciso te contar uma coisa que mudou minha vida depois dos 65.
Quando a menopausa chegou, eu achei que era o fim — os fogachos, o cansaço,
o músculo indo embora. E então uma amiga me falou da creatina DouraVita.

Board 2 (0:15–0:30):
Sabe aquela sensação de acordar com as pernas bambas, sem disposição nenhuma?
Era o meu dia todo. Eu não conseguia nem carregar as sacolas do mercado sem me sentir esgotada.
Fui falar com meu médico e ele confirmou: a menopausa acelera a perda muscular.

Board 3 (0:30–0:45):
Ele explicou que depois da menopausa, a gente perde massa muscular muito mais rápido.
E a creatina monohidratada pura como essa da DouraVita é justamente o que o músculo
precisa para se recuperar. Então comecei a tomar todo dia.

Board 4 (0:45–1:00):
A primeira coisa que eu notei foi que a minha disposição voltou.
Depois de uns 20 dias tomando todos os dias, eu fui fazer caminhada e não senti aquela fadiga de sempre.
Consegui ir até o fim do parque sem parar — coisa que não conseguia fazia meses.

Board 5 (1:00–1:15):
Eu tomo uma dose pela manhã, misturada no meu suco de laranja.
A creatina da DouraVita não tem cheiro, não tem gosto, e dissolve completinho.
Não fica aquele rastro de pó no fundo do copo, que eu detestava de outros suplementos.

Board 6 (1:15–1:30):
Mas o que me surpreendeu mais foi a força. Eu faço musculação duas vezes por semana —
antes eu mal conseguia levantar halteres de dois quilos.
Depois de um mês com a creatina, já estava fazendo quatro quilos sem problema.

Board 7 (1:30–1:45):
Minha fisioterapeuta até me perguntou o que eu tinha mudado na rotina
porque o meu equilíbrio melhorou muito. Eu falei: creatina, minha filha!
Ela deu risada, mas confirmou que a ciência apoia o uso para mulheres na menopausa.

Board 8 (1:45–2:00):
Outra coisa que ninguém te conta é que a creatina ajuda o cérebro também.
Eu estava muito esquecida — colocava o celular em todo canto, esquecia nome de pessoa.
Depois de algumas semanas, notei que a memória ficou mais viva. Parece exagero, mas é real.

Board 9 (2:00–2:15):
E olha a embalagem da DouraVita — cem por cento pura, sem glúten, sem açúcar, com certificação.
Isso foi muito importante pra mim porque eu sou intolerante ao glúten.
Não precisei me preocupar com nada.

Board 10 (2:15–2:30):
Três meses tomando e eu posso dizer: perdi quase três centímetros de barriga,
minhas roupas vestiram diferente, e o médico na última consulta ficou surpreso
com o resultado da bioimpedância — mais massa magra do que na consulta anterior.

Board 11 (2:30–2:45):
Minha filha, quando você chega na menopausa, você começa a achar que o corpo não tem mais jeito.
Que é só ladeira abaixo. Mas não é verdade.
Com a creatina certa e um pouquinho de exercício, o corpo responde.

Board 12 (2:45–3:00):
Recomendo para todas as minhas amigas que estão passando pela menopausa.
Já falei para a minha irmã, para a minha vizinha, para a turma da hidroginástica.
Todas começaram e estão sentindo diferença também.

Board 13 (3:00–3:15):
O pote tem trezentos gramas e dura bastante porque a dose diária é pequena.
Vale muito o que você paga. E você encontra no site da DouraVita
com entrega rápida — recebi em dois dias aqui em casa.

Board 14 (3:15–3:30):
Se você está em dúvida, conversa com o seu médico.
Mas fala assim: eu quero começar a tomar creatina monohidratada pura.
Porque a ciência já comprovou que faz diferença, especialmente para mulheres depois dos cinquenta.

Board 15 (3:30–3:40):
Então é isso, minha querida. Menopausa não é o fim — é um novo começo.
E a DouraVita Creatina foi parte do meu recomeço. Experimenta. Você vai me agradecer.
```

---

## 4. Prompt do Personagem (Soul 2.0)

```
A woman in her mid-to-late 60s, natural unguarded face, soft neutral expression not smiling at
the camera, with high model facial features, symmetrical features, well-proportioned figure,
natural skin texture, petite build, with short natural white hair with gentle waves framing her
face, soft dimples, light minimal makeup with a touch of mascara only, fair European complexion,
visible age lines that read as lived-in and real, standing in a bright modern kitchen.

Soft natural window light streams in from the left across her face — clean, neutral, no warm cast,
no retouched glow. Skin texture is real, with visible pores and natural unevenness —
age-appropriate texture preserved, no smoothing filter.

She wears a structured dark navy fitted jacket layered over a cream fitted knit with a modest crew
neckline, no V-cut, fully covering chest and torso, paired with well-cut dark trousers — top fully
closed at the front, fabric meeting at the collarbone, classic high-coverage fit.

The kitchen background features white cabinetry with stainless steel handles, a marble-look
countertop, small potted herbs on the windowsill, and soft recessed lighting. Color palette
dominated by whites, creams, and subtle warm wood accents.

Casual handheld iPhone selfie taken by her at arm's length — head and shoulders fill the frame,
slight natural tilt, slightly off-center, intuitive composition, captured mid-moment. Subject in
clear focus with the background naturally falling out as in any phone photo.

Self-portrait selfie shot on iPhone front-facing camera held by the subject at arm's length.
Phone-sensor grain and realistic skin texture preserved, no retouch, no smooth-skin filter.
Authentic UGC creator phone selfie, NOT editorial portrait, NOT fashion magazine.
```

**Parâmetros:** `model: text2image_soul_v2` | `aspect_ratio: 3:4` | `quality: 1080p` | `enhance_prompt: false`

---

## 5. Prompts dos Boards (imagegen_2_0)

> Todos os boards usam o mesmo sistema base: `@Image1 = produto`, `@Image2 = personagem`, `@Image3 = board anterior (K>1)`. Instrução de preservação: identidade, cozinha, roupa, iluminação.

### Board 1 — HOOK (15s)
**Arc:** Gancho explosivo — "isso mudou minha vida"

```
@Image1 is the product reference (DouraVita Creatina pote roxo 300g). ANGLE LOCK: product shows
only the visible front-facing side from @Image1. @Image2 is the character reference. The same
person appears in every slot with identical face, hair, body, and identity.

A single horizontal storyboard sheet composed of exactly three equal-size 9:16 vertical slots
arranged in one row, total sheet aspect 16:9. Arc role: HOOK. Board 1 of 15.

Setting: bright modern kitchen with white cabinetry, marble-look countertop, herbs on windowsill.
Soft neutral daylight from left window. No warm cast, no golden hour.

Slot 1 — TIGHT CLOSE-UP SELFIE: jaw dropped wide, eyes blown fully open in explosive shock-gasp,
one hand free holding DouraVita Creatina pote upright at chest height toward lens. Wild open-mouth
scream-gasp, eyebrows shooting skyward, head slightly tilted. Product front label fully visible.

Slot 2 — MEDIUM TRIPOD: holding pote with both hands presenting forward at waist-level. Eyebrows
raised, mid-thought expression, mouth open mid-sentence. ANGLE LOCK front-facing label, 12cm scale.

Slot 3 — THREE-QUARTER WIDE SELFIE: waist-up, one hand extended with product toward lens, other
arm partially visible at edge. Anticipation expression, slight forward lean.

Rendering rules: 3 slots 9:16, white gutters, no text, no captions, no watermarks, no deformed hands.
```

### Board 2 — HOOK+SETUP (15s)
**Arc:** Problema — cansaço, pernas bambas, médico confirma

```
[+ @Image3 board anterior] Preservar identidade, cozinha, roupa, iluminação exatamente.
Board 2 de 15. Arc: HOOK+SETUP.

Slot 1 — TIGHT CLOSE-UP SELFIE: wide-eyed mock-gasp, mão livre segurando pote, expressão de
revelação — "sabe aquela sensação".

Slot 2 — MEDIUM CLOSE-UP SELFIE: ambas as mãos levemente abertas em gesto de explicação sem o
produto, expressão intensa comunicando cansaço/problema, boca aberta mid-sentence.

Slot 3 — MEDIUM TRIPOD: segurando pote com as duas mãos apresentando para câmera, expressão
séria-nodding confirmando o problema, label frontal visível.
```

### Board 3 — MAIN (15s)
**Arc:** Ciência da creatina pós-menopausa

```
[+ @Image3 board anterior]
Slot 1 — MEDIUM SELFIE: apontando para o produto com dedo livre, expressão de conhecimento médico.
Slot 2 — TIGHT CLOSE-UP TRIPOD: close nas mãos segurando o pote, label frontal claramente visível.
Slot 3 — THREE-QUARTER WIDE SELFIE: expressão confiante, produto numa mão estendido levemente.
```

### Board 4 — MAIN (15s)
**Arc:** Disposição voltou, caminhada no parque

```
[+ @Image3 board anterior]
Slot 1 — MEDIUM SELFIE: expressão de surpresa positiva e energia, pote levantado, boca aberta.
Slot 2 — MEDIUM CLOSE-UP TRIPOD: ambas as mãos abertas em gesto de vitória/celebração, produto
apoiado na bancada atrás.
Slot 3 — TIGHT CLOSE-UP SELFIE: rosto dominando frame, entusiasmo explosivo, cabeça jogada para
trás em alegria, olhos arregalados.
```

### Board 5 — APPLY (15s)
**Arc:** Rotina matinal — mistura no suco

```
[+ @Image3 board anterior]
Slot 1 — MEDIUM TRIPOD: copo de suco numa mão, pote DouraVita na outra, explicando rotina.
Slot 2 — MACRO TRIPOD: close extremo — colher medidora com pó sendo adicionada ao copo.
Produto DouraVita visível ao fundo desfocado.
Slot 3 — MEDIUM CLOSE-UP SELFIE: segurando copo misturado, expressão satisfeita, pote na bancada atrás.
```

### Board 6 — MAIN (15s)
**Arc:** Força muscular — de 2kg para 4kg

```
[+ @Image3 board anterior]
Slot 1 — TIGHT CLOSE-UP SELFIE: expressão de surpresa genuína, pote na mão, boca aberta animada.
Slot 2 — MEDIUM TRIPOD: simulando gesto de levantar halteres, expressão de esforço e conquista.
Slot 3 — THREE-QUARTER WIDE SELFIE: postura confiante, pote estendido para câmera, expressão de orgulho.
```

### Board 7 — MAIN (15s)
**Arc:** Fisioterapeuta surpreendida

```
[+ @Image3 board anterior]
Slot 1 — MEDIUM CLOSE-UP SELFIE: gesticulando animadamente contando sobre a fisioterapeuta.
Slot 2 — MEDIUM TRIPOD: ambas as mãos abertas em gesto enfático de explicação, expressão confiante.
Slot 3 — TIGHT CLOSE-UP SELFIE: expressão de cumplicidade, ligeiro sorriso de quem sabe um segredo.
```

### Board 8 — MAIN (15s)
**Arc:** Benefício cognitivo — memória

```
[+ @Image3 board anterior]
Slot 1 — MEDIUM SELFIE: tocando a têmpora com um dedo (gesto cérebro/memória), boca aberta.
Slot 2 — MEDIUM CLOSE-UP TRIPOD: gesticulando "tudo mais claro/vivo", olhos arregalados.
Slot 3 — TIGHT CLOSE-UP SELFIE: expressão de convicção total, sobrancelhas levantadas.
```

### Boards 9–15 — CLOSER (15s cada, Board 15 = 10s)

| Board | Slots (resumo) |
|---|---|
| 9 | Selfie apontando selos → Macro label "Sem glúten / Sem açúcar / 100% Pura" → Wide polegar para cima |
| 10 | Tight close vitória anunciando resultados → Medium hands-on-hips pose → Medium pote no ombro |
| 11 | Mão no coração "menopausa não tem jeito" → Tripod braços abertos "não é verdade!" → Tight close esperança |
| 12 | Selfie contando nos dedos as amigas → Tripod dupla celebração → Wide pote estendido recomendação |
| 13 | Tight apontando pote valor → Macro "300g" no label → Selfie dedo para cima indicando site |
| 14 | Selfie gesto de médico → Tripod ambas as mãos no pote convicção → Tight "a ciência já comprovou" |
| 15 | Selfie mão no coração finalização → Tripod pote levantado triunfante → Wide sorriso final CTA |

---

## 6. Prompts dos Clips Seedance 2.0

> Todos os clips seguem a mesma estrutura base abaixo. Parâmetros fixos:
> `model: seedance_2_0` | `aspect_ratio: 9:16` | `duration: 15s (clip 15: 10s)` | `resolution: 1080p` | `generate_audio: true`
> Medias: `@board_K (image_job)` + `@personagem (image_job)` + `@produto (media_input)`

### Estrutura base de cada prompt Seedance:

```
Style & Mood: UGC iPhone aesthetic, soft neutral daylight in bright modern kitchen,
MIXED: starts SELFIE handheld intimate, hard-cuts to TRIPOD locked-off,
hard-cuts back to SELFIE handheld, social media vertical format.

Narrative Summary: [descrição do arco do clip] performed by an INSANELY hyped creator
with explosive screaming energy throughout.

Dynamic Description:
Cut 1 (0-4.5s) — [FRAMING] [POV]: [ação + micro-beats + expressão + alocação de mãos]. Hard cut to.
Cut 2 (4.5-9.5s) — [FRAMING] [POV]: [ação + micro-beats + expressão]. Hard cut to.
Cut 3 (9.5-15s) — [FRAMING] [POV]: [ação + micro-beats + expressão].

Static Description: Bright modern kitchen with white cabinetry, marble-look countertop.
Soft neutral daylight from the left. No warm cast.

Audio: She speaks to camera, iPhone microphone audio with natural room tone.
[*bracketed sounds* apenas no clip 1]: "[monólogo do board]"

Facial features clear and undistorted, consistent clothing throughout.
Shot on iPhone, natural lighting, social media aesthetic,
[handheld micro-shake / locked-off frozen frame / MIXED per POV].
No on-screen text, no subtitles, no captions, no watermarks.
```

### Detalhes por clip:

| Clip | POV Cadence | Narrative Summary | Sounds (K=1) |
|---|---|---|---|
| 1 | SELFIE → TRIPOD → SELFIE | Explosive hook — mudou minha vida depois dos 65 | `[*explosive gasp*] [*barely-contained scream*] [*hyped yelp*]` |
| 2 | SELFIE → TRIPOD → SELFIE | Sintomas menopausa — pernas bambas, esgotamento, médico confirma | — |
| 3 | SELFIE → TRIPOD → SELFIE | Ciência creatina pós-menopausa, começou a tomar | — |
| 4 | SELFIE → TRIPOD → SELFIE | Disposição voltou, caminhada no parque sem parar | — |
| 5 | TRIPOD → MACRO TRIPOD → SELFIE | Rotina matinal — mistura no suco, sem gosto/cheiro | — |
| 6 | SELFIE → TRIPOD → SELFIE | Força de 2kg para 4kg — double bicep flex | — |
| 7 | SELFIE → TRIPOD → SELFIE | Fisioterapeuta surpreendida, ciência confirma | — |
| 8 | SELFIE → TRIPOD → SELFIE | Memória melhorou — benefício cognitivo | — |
| 9 | SELFIE → MACRO TRIPOD → SELFIE | Certificações — sem glúten, sem açúcar, 100% pura | — |
| 10 | SELFIE → TRIPOD → SELFIE | 3 meses: -3cm barriga, roupas, bioimpedância | — |
| 11 | SELFIE → TRIPOD → SELFIE | Menopausa não é o fim — corpo responde | — |
| 12 | SELFIE → TRIPOD → SELFIE | Recomenda para irmã, vizinha, hidroginástica | — |
| 13 | SELFIE → MACRO TRIPOD → SELFIE | 300g, custo-benefício, entrega em 2 dias | — |
| 14 | SELFIE → TRIPOD → SELFIE | Conselho médico + ciência comprovou | — |
| 15 | SELFIE → TRIPOD → SELFIE | CTA final — experimenta, você vai me agradecer (10s) | — |

---

## 7. Análise do Produto (visual)

| Atributo | Valor detectado |
|---|---|
| Categoria | Suplemento alimentar — creatina em pó |
| Marca | DouraVita |
| Nome | Creatina Monohidratada 100% Pura |
| Peso | 300g |
| Embalagem | Pote rígido plástico roxo/azul escuro, tampa cinza |
| Altura estimada | ~12cm |
| Mecanismo de uso | Abrir tampa rosqueando → colher medidora → misturar em líquido |
| Selos visíveis | Sem glúten, Sem açúcar, 100% Pura |
| Claims | +Força muscular, +Movimento e disposição, Saúde e bem-estar, Vitalidade |
| Tier | Premium/drugstore |
| Localização recomendada | Cozinha moderna |

---

## 8. Arquivo SRT (Legendas Português)

```srt
1
00:00:00,000 --> 00:00:03,500
Minha filha, eu preciso te contar
uma coisa que mudou minha vida

2
00:00:03,500 --> 00:00:07,000
depois dos 65. Quando a menopausa chegou,
eu achei que era o fim —

3
00:00:07,000 --> 00:00:10,500
os fogachos, o cansaço,
o músculo indo embora.

4
00:00:10,500 --> 00:00:15,000
E então uma amiga me falou
da creatina DouraVita.

5
00:00:15,000 --> 00:00:18,500
Sabe aquela sensação de acordar
com as pernas bambas,

6
00:00:18,500 --> 00:00:22,000
sem disposição nenhuma?
Era o meu dia todo.

7
00:00:22,000 --> 00:00:26,000
Eu não conseguia nem carregar
as sacolas do mercado sem me sentir esgotada.

8
00:00:26,000 --> 00:00:30,000
Fui falar com meu médico e ele confirmou:
a menopausa acelera a perda muscular.

9
00:00:30,000 --> 00:00:34,000
Ele explicou que depois da menopausa,
a gente perde massa muscular muito mais rápido.

10
00:00:34,000 --> 00:00:38,000
E a creatina monohidratada pura como essa
da DouraVita é justamente o que o músculo precisa.

11
00:00:38,000 --> 00:00:42,000
Então comecei a tomar todo dia.

12
00:00:42,000 --> 00:00:46,000
A primeira coisa que eu notei
foi que a minha disposição voltou.

13
00:00:46,000 --> 00:00:50,000
Depois de uns 20 dias tomando todos os dias,
eu fui fazer caminhada

14
00:00:50,000 --> 00:00:54,000
e não senti aquela fadiga de sempre.
Consegui ir até o fim do parque sem parar —

15
00:00:54,000 --> 00:01:00,000
coisa que não conseguia fazia meses.

16
00:01:00,000 --> 00:01:04,000
Eu tomo uma dose pela manhã,
misturada no meu suco de laranja.

17
00:01:04,000 --> 00:01:08,000
A creatina da DouraVita não tem cheiro,
não tem gosto, e dissolve completinho.

18
00:01:08,000 --> 00:01:15,000
Não fica aquele rastro de pó no fundo do copo,
que eu detestava de outros suplementos.

19
00:01:15,000 --> 00:01:19,000
Mas o que me surpreendeu mais foi a força.
Eu faço musculação duas vezes por semana —

20
00:01:19,000 --> 00:01:23,000
antes eu mal conseguia levantar
halteres de dois quilos.

21
00:01:23,000 --> 00:01:30,000
Depois de um mês com a creatina,
já estava fazendo quatro quilos sem problema.

22
00:01:30,000 --> 00:01:34,000
Minha fisioterapeuta até me perguntou
o que eu tinha mudado na rotina

23
00:01:34,000 --> 00:01:38,000
porque o meu equilíbrio melhorou muito.
Eu falei: creatina, minha filha!

24
00:01:38,000 --> 00:01:45,000
Ela deu risada, mas confirmou que a ciência
apoia o uso para mulheres na menopausa.

25
00:01:45,000 --> 00:01:49,000
Outra coisa que ninguém te conta
é que a creatina ajuda o cérebro também.

26
00:01:49,000 --> 00:01:53,000
Eu estava muito esquecida —
colocava o celular em todo canto, esquecia nome de pessoa.

27
00:01:53,000 --> 00:02:00,000
Depois de algumas semanas, notei que
a memória ficou mais viva. Parece exagero, mas é real.

28
00:02:00,000 --> 00:02:04,000
E olha a embalagem da DouraVita —
cem por cento pura, sem glúten,

29
00:02:04,000 --> 00:02:08,000
sem açúcar, com certificação.
Isso foi muito importante pra mim

30
00:02:08,000 --> 00:02:15,000
porque eu sou intolerante ao glúten.
Não precisei me preocupar com nada.

31
00:02:15,000 --> 00:02:19,000
Três meses tomando e eu posso dizer:
perdi quase três centímetros de barriga,

32
00:02:19,000 --> 00:02:23,000
minhas roupas vestiram diferente, e o médico
na última consulta ficou surpreso

33
00:02:23,000 --> 00:02:30,000
com o resultado da bioimpedância —
mais massa magra do que na consulta anterior.

34
00:02:30,000 --> 00:02:34,000
Minha filha, quando você chega na menopausa,
você começa a achar que o corpo não tem mais jeito.

35
00:02:34,000 --> 00:02:38,000
Que é só ladeira abaixo.
Mas não é verdade.

36
00:02:38,000 --> 00:02:45,000
Com a creatina certa e um pouquinho de exercício,
o corpo responde.

37
00:02:45,000 --> 00:02:49,000
Recomendo para todas as minhas amigas
que estão passando pela menopausa.

38
00:02:49,000 --> 00:02:53,000
Já falei para a minha irmã,
para a minha vizinha, para a turma da hidroginástica.

39
00:02:53,000 --> 00:03:00,000
Todas começaram e estão sentindo diferença também.

40
00:03:00,000 --> 00:03:04,000
O pote tem trezentos gramas e dura bastante
porque a dose diária é pequena.

41
00:03:04,000 --> 00:03:08,000
Vale muito o que você paga.
E você encontra no site da DouraVita

42
00:03:08,000 --> 00:03:15,000
com entrega rápida —
recebi em dois dias aqui em casa.

43
00:03:15,000 --> 00:03:19,000
Se você está em dúvida,
conversa com o seu médico.

44
00:03:19,000 --> 00:03:23,000
Mas fala assim: eu quero começar
a tomar creatina monohidratada pura.

45
00:03:23,000 --> 00:03:30,000
Porque a ciência já comprovou que faz diferença,
especialmente para mulheres depois dos cinquenta.

46
00:03:30,000 --> 00:03:33,500
Então é isso, minha querida.
Menopausa não é o fim —

47
00:03:33,500 --> 00:03:37,000
é um novo começo. E a DouraVita Creatina
foi parte do meu recomeço.

48
00:03:37,000 --> 00:03:40,000
Experimenta. Você vai me agradecer.
```

---

## 9. Resumo dos Outputs

| Entregável | URL / Local |
|---|---|
| Vídeo final sem legenda (178 MB, 3m41s) | https://d2ol7oe51mr4n9.cloudfront.net/user_2zvM1SMC5INUE9smRGVlLtvdsoP/d3b4741b-47aa-4a53-9dfa-c1a842fc379a.mp4 |
| Arquivo SRT legendas PT-BR | `output/subs.srt` (incluído neste doc — seção 8) |
| Personagem gerada | Soul 2.0 — mulher 65+, cabelos brancos, blazer marinho, cozinha |
| Boards gerados | 15 boards 16:9 (3 slots 9:16) — imagegen_2_0 |
| Clips gerados | 15 clips 9:16 1080p — seedance_2_0 |

---

## 10. Ferramentas e Modelos Utilizados

| Etapa | Modelo/Ferramenta |
|---|---|
| Personagem | `text2image_soul_v2` (Soul 2.0) |
| Boards | `imagegen_2_0` (GPT Image 2) |
| Clips de vídeo | `seedance_2_0` |
| Montagem final | `ffmpeg` (stream copy concat) |
| Legendas | SRT manual + `ffmpeg subtitles filter` (em processamento) |

---

*Gerado por Higgsfield Supercomputer — pipeline ugc-flow*

