# Documentação do Pipeline — UGC DouraVita Creatina

> **Vocabulário canônico:** ver [`references/specs/decisions.md`](specs/decisions.md) (Decisão 3 — glossário Board/Frame/Clip) e [`references/camera-playbook.md`](camera-playbook.md) (3 eixos POV/distância, 7 distâncias, cadências por arc role).
>
> **Unidade canônica:** 1 board = 1 PNG 9:16 = input de 1 clip Seedance. Sem canvas 16:9, sem 3-slot composition. N boards = `floor(duration_seconds / 15)`.

**Data:** 18 de maio de 2026
**Produto:** DouraVita Creatina Monohidratada 300g (caso usado como exemplo concreto deste pipeline; durações suportadas vão de 15s a 220s — ver tabela de custos)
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
> Provider atualizado: Lumalabs `uni-1-max` — ver MIGRATION.md
- **Gerado via Lumalabs `uni-1-max`** (`type: image`, `aspect_ratio: 9:16`) — nenhuma foto de pessoa foi fornecida pelo cliente
- **Variação por prompt + refs:** sem `variety roll` Higgsfield-specific. Cada chamada gera output único (Luma não tem seed). Geramos **2-3 candidatos** variando frasing de prompt (idade, etnia, cabelo, outfit, setting) e presença/ausência de `image_ref`. Escolhemos o melhor manualmente.
- **Overrides do cliente aplicados:** idade 65+ (override do default que daria mulher mais jovem)

> Histórico — eixos derivados de variety roll (Higgsfield). Mantidos como referência conceitual; agora os eixos viram **variações de prompt** para gerar 2-3 candidatos Luma.

| Eixo | Decisão final |
|---|---|
| Age band | 65+ (override explícito do cliente) |
| Hair color | branco natural |
| Hair length & style | bob curto branco |
| Build / vibe | petite |
| Distinctive feature | dimples |
| Makeup register | minimal / mascara only |
| Ethnicity / face read | fair European |
| Outfit aesthetic | editorial-blazer-cool |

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
> Provider atualizado: Lumalabs `uni-1-max` — ver MIGRATION.md.
> Vocabulário canônico (shot vocab, POV, distâncias): `references/camera-playbook.md`.
- **Modelo:** `uni-1-max` (`type: image`)
- **Aspect ratio:** 9:16 (single frame por board — 1 board = 1 PNG 9:16 = input do campo `image` de 1 clip Seedance, razão N=N)
- **Board 1** gerado primeiro individualmente (refs: produto + personagem)
- **Boards 2–N** gerados em paralelo usando o board anterior como referência adicional
- Cada board passa um `image_ref: [...]` array com **1-3 URLs** (face, board anterior se K>1, produto se aplicável). Prompt **rotula explicitamente** o role de cada ref: *"First ref is the character's face — preserve identity exactly. Second is the previous frame for visual continuity."*

### 2.4 Geração de Clips
> Provider atualizado: Wavespeed Seedance 2.0 i2v — ver MIGRATION.md
- **Endpoint:** `POST https://api.wavespeed.ai/api/v3/bytedance/seedance-2.0/image-to-video`
- **Modelo:** `bytedance/seedance-2.0/image-to-video` (variante `seedance-2.0-fast` ~17% mais barata, opcional)
- **Aspect ratio:** 9:16
- **Resolução:** 720p (default; subir pra 1080p sob demanda)
- **Áudio:** `generate_audio: true` (mesmo nome de param, mesma semântica — voiceover + lip-sync PT-BR inline no `prompt`)
- **Clips 1–N** submetidos em paralelo após boards correspondentes prontos (limite `MAX_CONCURRENT_VIDEOS=8`)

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

## 4. Prompt do Personagem (Lumalabs uni-1-max)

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

**Parâmetros (Luma):** `model: uni-1-max` | `type: image` | `aspect_ratio: 9:16` | `output_format: png` | `image_ref: []` (sem refs no personagem inicial; ou 1 ref se reusar personagem prévia)

> Nota de upload: o PNG do produto não vai como `media_input` upload (Higgsfield). Hospedar em URL pública (R2/S3/CDN) ou passar como base64 inline (Luma exige um dos dois; max 50MB).

---

## 5. Prompts dos Boards (Lumalabs uni-1-max)

> **Template canônico:** ver [`references/prompts/boards.md`](prompts/boards.md) — 1 board = 1 PNG 9:16, single coherent frame, variáveis `{shot_type}`, `{angle}`, `{product_pose}`, `{action}`, `{emotional_beat}`, `{setting_continuity}`. Vocabulário de POV/distância em [`references/camera-playbook.md`](camera-playbook.md).
>
> Todos os boards passam `image_ref: [face, board_anterior?, produto?]` como array. O prompt rotula os roles explicitamente: *"First ref is the character's face — preserve identity exactly. Second is the previous frame for visual continuity. Third is the product packaging."*

### Mapeamento board → arc role (caso DouraVita Creatina 220s, N=15)

| Board | Arc | POV+distância (slot 1 do clip) | Beat narrativo |
|---|---|---|---|
| 1 | HOOK | TIGHT CLOSE-UP SELFIE | Gancho explosivo — "isso mudou minha vida" |
| 2 | HOOK+SETUP | TIGHT CLOSE-UP SELFIE | Cansaço, pernas bambas, médico confirma |
| 3 | MAIN | MEDIUM SELFIE | Ciência creatina pós-menopausa |
| 4 | MAIN | MEDIUM SELFIE | Disposição voltou, caminhada no parque |
| 5 | APPLY | MEDIUM TRIPOD | Rotina matinal — mistura no suco |
| 6 | MAIN | TIGHT CLOSE-UP SELFIE | Força muscular — de 2kg para 4kg |
| 7 | MAIN | MEDIUM CLOSE-UP SELFIE | Fisioterapeuta surpreendida |
| 8 | MAIN | MEDIUM SELFIE | Benefício cognitivo — memória |
| 9 | CLOSER | MACRO TRIPOD | Selos: sem glúten, sem açúcar, 100% pura |
| 10 | CLOSER | TIGHT CLOSE-UP SELFIE | Resultados em 3 meses — bioimpedância |
| 11 | CLOSER | MEDIUM SELFIE | Menopausa não é o fim — corpo responde |
| 12 | CLOSER | MEDIUM SELFIE | Recomenda para amigas |
| 13 | CLOSER | MACRO TRIPOD | 300g, custo-benefício, entrega rápida |
| 14 | CLOSER | TIGHT CLOSE-UP SELFIE | Conselho médico + ciência |
| 15 | CLOSER | THREE-QUARTER SELFIE | CTA final — experimenta |

Cada board renderiza apenas o **frame inicial** (slot 1 do clip). Os beats
dentro do clip de 15s são responsabilidade do prompt do Seedance (ver
`references/prompts/clips.md`).

> **Histórico — prompts antigos com 3-slot composition:** versões anteriores
> deste doc traziam prompts Luma com `Slot 1 / Slot 2 / Slot 3` dentro de um
> canvas 16:9. Deprecated por Decisão 3. Cópia dos prompts originais fica
> em `source/exemplos_abertura_referencias.md`.

---

## 6. Prompts dos Clips (Wavespeed Seedance 2.0 i2v)

> Provider atualizado: Wavespeed `bytedance/seedance-2.0/image-to-video` — ver MIGRATION.md
> Todos os clips seguem a mesma estrutura base abaixo. Parâmetros fixos:
> `aspect_ratio: 9:16` | `duration: 15` (clip 15: 10) | `resolution: 720p` | `generate_audio: true`
> Body: `image: <board_K URL>` + `prompt: "..."` (diálogo PT-BR vai inline no prompt: `She speaks in Portuguese: "..."`)
> Ref images extras (até 4) suportadas — param name UNKNOWN (provavelmente `reference_images: []`), confirmar na primeira chamada real.

### Estrutura base de cada prompt Seedance:

```
Style & Mood: UGC iPhone aesthetic, soft neutral daylight in bright modern kitchen,
continuous take in [POV] (no hard cut internos), social media vertical format.

Narrative Summary: [descrição do arco do clip] performed by a calm authentic creator
with natural conversational energy.

Dynamic Description (continuous take, 15s):
Opens with [framing inicial + POV], she [ação inicial + micro-beat 1].
Mid-take: [micro-beats 2-4 + within-take motion beat], her expression evolving
from [estado inicial] to [estado final].
Final 3s: [closing beat — olhar pro produto, soft smile, no words].

Static Description: Bright modern kitchen with white cabinetry, marble-look countertop.
Soft neutral daylight from the left. No warm cast.

Audio: She speaks to camera, iPhone microphone audio with natural room tone.
She speaks in Portuguese with a warm Brazilian accent: "[monólogo do board]"

Facial features clear and undistorted, consistent clothing throughout.
Shot on iPhone, natural lighting, social media aesthetic,
[handheld micro-shake for SELFIE / locked-off frozen frame for TRIPOD].
No on-screen text, no subtitles, no captions, no watermarks.
```

### Detalhes por clip (caso DouraVita Creatina 220s, N=15):

| Clip | POV inicial | Narrative Summary |
|---|---|---|
| 1 | TIGHT CLOSE-UP SELFIE | Hook — mudou minha vida depois dos 65 |
| 2 | TIGHT CLOSE-UP SELFIE | Sintomas menopausa — pernas bambas, médico confirma |
| 3 | MEDIUM SELFIE | Ciência creatina pós-menopausa, começou a tomar |
| 4 | MEDIUM SELFIE | Disposição voltou, caminhada no parque sem parar |
| 5 | MEDIUM TRIPOD | Rotina matinal — mistura no suco, sem gosto/cheiro |
| 6 | TIGHT CLOSE-UP SELFIE | Força de 2kg para 4kg |
| 7 | MEDIUM CLOSE-UP SELFIE | Fisioterapeuta surpreendida, ciência confirma |
| 8 | MEDIUM SELFIE | Memória melhorou — benefício cognitivo |
| 9 | MACRO TRIPOD | Certificações — sem glúten, sem açúcar, 100% pura |
| 10 | TIGHT CLOSE-UP SELFIE | 3 meses: -3cm barriga, bioimpedância |
| 11 | MEDIUM SELFIE | Menopausa não é o fim — corpo responde |
| 12 | MEDIUM SELFIE | Recomenda para irmã, vizinha, hidroginástica |
| 13 | MACRO TRIPOD | 300g, custo-benefício, entrega em 2 dias |
| 14 | TIGHT CLOSE-UP SELFIE | Conselho médico + ciência comprovou |
| 15 | THREE-QUARTER SELFIE | CTA final — experimenta, você vai me agradecer (10s) |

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
| Personagem gerada | Lumalabs uni-1-max — mulher 65+, cabelos brancos, blazer marinho, cozinha |
| Boards gerados | 15 boards 9:16 — Lumalabs uni-1-max (image_ref array) |
| Clips gerados | 15 clips 9:16 720p — Wavespeed Seedance 2.0 i2v |

---

## 10. Ferramentas e Modelos Utilizados

| Etapa | Modelo/Ferramenta |
|---|---|
| Personagem | Lumalabs `uni-1-max` (text-to-image, 9:16) |
| Boards | Lumalabs `uni-1-max` (image-to-image com `image_ref` array) |
| Clips de vídeo | Wavespeed `bytedance/seedance-2.0/image-to-video` (`generate_audio: true`) |
| Montagem final | `ffmpeg` (stream copy concat) |
| Legendas | SRT manual + `ffmpeg subtitles filter` (em processamento) |

---

*Pipeline ugc-flow — Lumalabs uni-1-max + Wavespeed Seedance 2.0 i2v (ver MIGRATION.md).*

---

## 11. Custos por vídeo (estimativa)

N boards = N clips = `floor(duration_seconds / 15)`. Tabela com pontos de
referência ao longo da faixa de durações suportadas:

| Duração | Boards | Clips | Subtotal Luma | Subtotal Wavespeed | **Total** |
|---|---|---|---|---|---|
| 15s | 1 | 1 | $0.22 | $3.60 | **~$3.82** |
| 30s | 2 | 2 | $0.33 | $7.20 | **~$7.53** |
| 60s | 4 | 4 | $0.56 | $14.40 | **~$14.96** |
| 120s | 8 | 8 | $1.02 | $28.80 | **~$29.82** |
| 220s | 15 | 15 | $1.83 | $54.00 | **~$55.83** |

Com `seedance-2.0-fast` ≈ −17% no clip. Não inclui retries por NSFW/drift.

