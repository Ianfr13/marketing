# Calibração de Clips Seedance — Do v1.0 ao v3.0

> **Custo de calibração revisado:** ver [`references/specs/decisions.md`](specs/decisions.md) Decisão 7 — orçamento canônico é **30 gerações com `seedance-2.0-fast`** + **5 gerações com `seedance-2.0` standard** como sanity check (total ~$108 vs ~$360 do plano antigo).
>
> **Default canônico:** 1 clip de 15s = **1 take contínuo** com lip-sync, **sem hard cuts internos**. O marcador `"Hard cut to."` e o vocabulário `Cut 1 / Cut 2 / Cut 3` são **deprecated** (ver Decisão 3 — lip-sync do Seedance degrada em cima de cortes mid-clip; review autêntico de avó no IG é take contínuo com micro-pausas). Hard cut interno fica como advanced/opcional, raramente usado.
>
> **Vocabulário de câmera:** ver [`references/camera-playbook.md`](camera-playbook.md) — fonte canônica dos 3 eixos (POV/distância/movimento), das 4 categorias de movimento within-cut (STATIC/SUBTLE_SWAY/SLOW_PUSH/MACRO_CUT), das cadências por arc role e do exemplo completo de prompt de 15s.
>
> Provider atualizado: Wavespeed `bytedance/seedance-2.0/image-to-video` — ver MIGRATION.md.
> Endpoint submit: `POST https://api.wavespeed.ai/api/v3/bytedance/seedance-2.0/image-to-video`.
> Variante opcional: `seedance-2.0-fast` (~17% mais barata, mesma qualidade aparente — **default na calibração** por Decisão 7).
> Auth: `Authorization: Bearer ${WAVESPEED_KEY}` (já existe no Infisical).
> `generate_audio: true` é o mesmo param da Higgsfield — comportamento idêntico (voiceover + lip-sync PT-BR).

**Objetivo:** Entender o threshold exato de densidade de prompt que faz
o Seedance gerar vídeo com movimento real — e não uma imagem se movendo.

---

## O problema central

O Seedance 2.0 i2v recebe dois sinais simultâneos:
- A imagem (board 9:16) passada no campo `image: <url>`
- O `prompt` de texto (instrução de movimento + diálogo PT-BR inline)

Se o prompt for esparso, o sinal da imagem domina — o resultado é um vídeo
que parece a imagem do board com um leve morphing. Tecnicamente é um vídeo,
mas não tem a energia de um clip UGC real.

Se o prompt for denso o suficiente, ele domina o sinal da imagem — o resultado
tem movimento real, expressões evoluindo dentro do corte, energia de performance.

Encontrar esse threshold é o objetivo da calibração.

---

## A distinção mais importante: estado vs. movimento

Essa distinção é o coração de tudo. Antes de calibrar qualquer outra variável,
você precisa internalizar essa diferença.

### Estado (o que não funciona)

Estado descreve como as coisas estão num momento fixo:

```
"She holds the product and smiles at the camera."
"She stands in the kitchen looking confident."
"She presents the product to the lens."
```

O modelo de vídeo interpreta isso como uma pose que precisa ser mantida
durante toda a duração do corte. O resultado é quase estático.

### Movimento (o que funciona)

Movimento descreve o que MUDA durante o corte:

```
"Her grip tightens on the product as she leans forward, weight shifting
to her left foot, eyebrows rising as she builds to the key word —
then a quick involuntary head shake as she catches the emotion,
recovering composure in the last second of the cut."
```

O modelo de vídeo tem agora uma sequência de eventos para animar.
O corte vai parecer vivo porque tem coisas acontecendo ao longo do tempo.

### O teste prático

Pegue qualquer frase do seu prompt de corte e pergunte:
"Consigo desenhar isso como imagem estática?"

Se sim — é estado. Reescreva como progressão temporal.
Se não — é movimento. Está correto.

---

## Os elementos obrigatórios por clip (continuous take)

Cada clip de 15s é um único take contínuo. Sem os elementos abaixo, o take
fica estático. Com eles, tem chance de ser bom.

### Elemento 1: 5+ micro-beats específicos

Micro-beats são movimentos físicos concretos distribuídos ao longo do take.
Não sentimentos, não estados — ações físicas discretas.

```
Fraco (estado):
"She looks excited and holds the product"

Forte (micro-beats):
"jaw drops wide, eyes blown open, eyebrows shoot skyward,
 shoulders jerk back slightly then snap forward,
 fingers tighten on the product"
```

A especificidade importa. "Eyebrows raise" é mais fraco que "eyebrows
shoot skyward". O modelo responde melhor a linguagem hiperbólica e física
do que a linguagem emocional abstrata.

**Por que 5+?**
Testado empiricamente. Com 1-2 micro-beats, o modelo faz a ação e congela.
Com 3-4, tem movimento mas parece ensaiado. Com 5+, tem material suficiente
para animar durante toda a duração do take sem repetir. O número exato pode
variar para o seu modelo — teste e documente.

### Elemento 2: Pelo menos 1 within-take motion beat

Algo que progride OU muda dentro do take. Não micro-beats simultâneos —
uma evolução temporal ao longo dos 15s.

```
"weight shifts forward as she brings the product closer" → progressão espacial
"a burst of laughter breaking mid-sentence" → quebra de estado emocional
"brows furrow then release as she finds the words" → evolução de expressão
"the grin starts contained and explodes in the last 2 seconds" → desenvolvimento
```

Sem isso, todos os micro-beats acontecem simultaneamente no início do take
e o resto é estático.

### Elemento 3: Evolução de expressão dentro do take

Não pode ser a mesma expressão do começo ao fim. O modelo vai copiar a
expressão do board se você não especificar evolução temporal.

```
Ruim:
"excited expression throughout the 15s"  ← estático

Bom (evolução dentro de um take contínuo):
"opens with a held breath, then eyebrows shoot upward in shock-gasp,
 mouth stays open in mid-laugh as she finds the words, settles into
 a soft grin in the final 3 seconds — continuous take, no hard cut"
```

> **Histórico — `Cut 1/2/3` vocabulary (deprecated):** versões anteriores
> deste doc dividiam o clip em três cortes internos com marcador
> `"Hard cut to."`. Esse padrão foi descontinuado (ver Decisão 3 — lip-sync
> degrada em hard cuts). Mantido apenas como **opção avançada** quando o
> beat exige corte abrupto explícito.

---

## O experimento de calibração — 30 fast + 5 standard sanity check

Per Decisão 7, o orçamento de calibração canônico é:

- **30 gerações com `seedance-2.0-fast`** (~$3.00/clip → ~$90 total) — explora
  variações de prompt em volume.
- **5 gerações com `seedance-2.0` standard** (~$3.60/clip → ~$18 total) —
  sanity check dos 3-5 finalistas para confirmar que Fast é "good enough".

Total real: ~$108. Clips de 4-6s para variáveis isoladas (mais barato),
clips de 15s só para os finalistas.

### Estrutura do experimento (30 fast + 5 standard)

```
Grupo 1-3:   Baseline — um parágrafo de texto, sem estrutura
Grupo 4-6:   Adiciona Style & Mood
Grupo 7-9:   Adiciona micro-beats (1-2 por take)
Grupo 10-12: Aumenta micro-beats (5+ por take)
Grupo 13-15: Adiciona within-take motion beats
Grupo 16-18: Adiciona evolução temporal de expressão dentro do take
Grupo 19-21: Adiciona unguarded micro-beat
Grupo 22-24: Adiciona linguagem de POV correta (selfie vs tripod)
Grupo 25-27: Testa densidade máxima (tudo junto)
Grupo 28-30: Testa continuidade entre clips consecutivos
Sanity (standard) 1-5: Os 5 melhores prompts dos 30 fast, agora em
                       seedance-2.0 standard para validar que Fast já
                       cobre o nível desejado.
```

### O que registrar em cada clip

```markdown
## Clip #001
Grupo: baseline
Variante: seedance-2.0-fast
Duração: 6s
Prompt: [texto completo]
Board usado: [link]
Resultado: [link]

Análise:
- Take parece vídeo ou foto se movendo? foto se movendo
- Expressão evolui dentro do take? não
- Micro-beats visíveis? 0-1
- Áudio sincronizado com movimento labial? sim (70%)
- Problema principal: estático, sem evolução

Densidade atual: 1/5
Próxima mudança: adicionar micro-beats
```

---

## As variáveis críticas a testar

### Variável 1: Densidade de micro-beats

Gere o mesmo clip 5 vezes variando apenas o número de micro-beats por take:

```
1 micro-beat por take → score de movimento esperado: 1-2/5
2 micro-beats por take → 2-3/5
3 micro-beats por take → 3/5
5 micro-beats por take → 3-4/5
7 micro-beats por take → 4/5
10 micro-beats por take → 4-5/5 (mas prompt fica muito longo)
```

Encontre o ponto onde aumentar mais não muda significativamente o score.
Esse é o seu número ideal.

### Variável 2: Especificidade dos micro-beats

Compare estas versões do mesmo beat:

```
Versão A (vaga):   "she looks surprised"
Versão B (física): "her eyebrows shoot upward"
Versão C (física + intensidade): "her eyebrows shoot skyward in a full
                                  mock-gasp, forehead creasing"
Versão D (física + intensidade + duração): "her eyebrows shoot skyward
  in a full mock-gasp, forehead creasing, held for a beat before
  releasing into a wide grin"
```

Resultado esperado: A produz expressão estática.
B produz movimento mas genérico.
C produz movimento específico e visível.
D produz movimento com arco temporal.

### Variável 3: Linguagem TRIPOD vs. SELFIE

Esse é o teste mais importante para evitar artefatos.

Para takes TRIPOD, teste quais palavras causam movimento de câmera indesejado:

```
"slight camera movement" → câmera treme (problema)
"handheld feel" → câmera treme (problema)
"natural movement" → câmera treme às vezes (problema intermitente)
"locked-off on tripod" → câmera estática (correto)
"completely static, frozen frame" → câmera estática (correto)
"zero camera movement of any kind" → câmera estática (mais consistente)
"no shake, no drift, no breathing wobble" → explícito o suficiente
```

Para takes SELFIE, teste quais palavras fazem aparecer o celular no frame:

```
"she holds her phone" → celular aparece no frame (problema)
"she takes a selfie" → celular aparece no frame (problema)
"front-facing camera" → ok (câmera é o ponto de vista, não objeto)
"she holds the phone at arm's length" → às vezes aparece (problema intermitente)
"iPhone front-facing camera POV" → ok na maioria
```

### Variável 4: Marcadores de corte interno (deprecated — opcional avançado)

> Histórico: versões anteriores deste doc recomendavam o marcador
> `"Hard cut to."` como default, dividindo o clip em 3 cortes. **Não usar
> como default.** Per Decisão 3, o clip de 15s é **1 take contínuo** (lip-sync
> degrada em hard cuts mid-clip).

Se ainda assim precisar de hard cut explícito (caso raro, advanced):

```
Sem marcador → take contínuo, lip-sync limpo (CANONICAL)
"cut to" → cut sutil
"Hard cut to." → cut abrupto (com maiúscula e ponto, formato validado historicamente)
```

Antes de adicionar um hard cut, validar com um sanity test de 5 clips se o
beat realmente exige corte abrupto — quase sempre micro-pausas (sip, olhada
pro produto) cobrem a função melhor.

### Variável 5: Distribuição do áudio pelos cortes

> **Constraint Wavespeed Seedance:** lip-sync degrada >10s de fala contínua.
> Manter diálogo em **5-10 palavras × max 2 linhas por clip de 15s** (ver
> `references/monologue-writing.md` para regra completa).

Diálogo PT-BR vai **inline no `prompt`** (não é param separado). Padrão:
`She speaks in Portuguese: "..."`.

Teste estas abordagens de áudio:

```
Abordagem A — Monólogo inteiro numa frase longa (>10s de fala):
prompt: "...She speaks in Portuguese: \"[texto longo único]\""
→ Lip-sync desincroniza nos últimos segundos. Não use.

Abordagem B — 2 linhas curtas com pausa (CANONICAL):
prompt: "...She speaks in Portuguese: \"[linha 1, ~5-7 palavras]. [linha 2, ~5-7 palavras].\""
→ Take contínuo com micro-pausa natural entre linhas. Melhor pacing
   pra avó no IG (sip, olhada pro produto entre frases).
```

### Exemplo de body Wavespeed

```json
{
  "image": "https://cdn.../board-01.png",
  "prompt": "Style & Mood: UGC iPhone aesthetic, continuous take, TIGHT SELFIE handheld. ... She speaks in Portuguese: \"Olha o que mudou na minha vida. De verdade.\"",
  "duration": 15,
  "aspect_ratio": "9:16",
  "resolution": "720p",
  "generate_audio": true
}
```

Headers: `Authorization: Bearer ${WAVESPEED_KEY}`, `Content-Type: application/json`.
Submit retorna `{data: {id, status: "created"}}`. Polling em `GET /api/v3/predictions/{id}` até `status == "completed"`.

---

## O "unguarded micro-beat" — por que é transformador

Sem instrução específica, o modelo gera performances perfeitas.
Cada micro-beat executado com precisão, sem hesitação, sem recuperação.

Isso parece bom na teoria. Na prática parece robótico.

Criadores reais cometem micro-erros o tempo todo:
- Perdem o fio do pensamento por meio segundo
- Olham levemente para o lado enquanto buscam a palavra
- Dão uma risadinha involuntária no meio de uma frase séria
- Fazem um gesto que começou maior do que deveria

Incluir UM desses por clip muda dramaticamente a autenticidade percebida.

```
Exemplos de unguarded beats:
"a quick involuntary glance up-left as she searches for the word,
 then snaps back to lens with renewed conviction"

"a burst of genuine laughter breaking mid-sentence that she
 doesn't fully suppress, catching herself after half a second"

"a micro-hesitation — lips part then close again before
 she finds the right phrasing"

"she starts a gesture with her free hand, realizes it's going
 too big, and pulls it back to something smaller"
```

Teste clips com e sem esse beat para verificar a diferença de percepção.

---

## Calibração específica para clips longos (15 segundos)

Clips de 15 segundos são mais difíceis que clips de 4-6 segundos por um motivo:
o Seedance precisa manter coerência de identidade, iluminação e cenário durante
muito mais frames.

### Problemas específicos de clips longos

**Identity drift:** A personagem parece levemente diferente no final do clip
versus o início. Cabelo muda de posição, iluminação muda de tom.

**Como mitigar:**
```
"Facial features clear and undistorted throughout the entire clip.
Consistent lighting from start to finish. No identity drift."
```

**Audio desync:** A fala começa a desincronizar com o movimento labial
nos últimos 5 segundos do clip.

**Como mitigar:**
Dividir o monólogo em frases mais curtas com pausas naturais. O modelo
sincroniza melhor com pausas do que com texto contínuo longo.

---

## Como medir o score de movimento

Para cada clip gerado, avalie numa escala de 1-5:

```
1 — Imagem se movendo. Nenhuma evolução perceptível. Parece gif.
2 — Movimento mínimo. Uma ou duas ações físicas mas sem progressão.
3 — Movimento razoável. Ações visíveis mas parece ensaiado.
4 — Movimento bom. Expressões evoluindo, micro-beats visíveis, parece vivo.
5 — Movimento excelente. Parece clip real de criador UGC. Imperfeições naturais.
```

Seu objetivo é consistentemente 4+.
Score 5 vai acontecer às vezes — documente o prompt desse clip em detalhes.
Score 1-2 depois da calibração = tem algo errado no pipeline, não só no prompt.

---

## O sinal de que você terminou a calibração de clips

Você terminou quando em 10 clips consecutivos:

1. Pelo menos 8 têm score de movimento 4+
2. Nenhum tem câmera tremendo em takes TRIPOD
3. Nenhum tem celular aparecendo no frame em takes SELFIE
4. O take é contínuo, sem hard cuts internos visíveis (lip-sync limpo do início ao fim)
5. A expressão evolui dentro do take em pelo menos 7 dos 10 clips
6. O áudio está sincronizado com o movimento labial em pelo menos 7 dos 10

Quando isso acontecer — você tem seu `clip_prompt.md` v1.0 calibrado.

---

## Como acelerar o processo

### Use clips curtos para calibrar variáveis isoladas

Um clip de 4 segundos custa menos e processa mais rápido que um de 15 segundos.
Para testar se uma mudança de prompt melhora os micro-beats, você não precisa
de 15 segundos — 4 segundos são suficientes para ver se o movimento melhorou.

Reserve clips de 15 segundos para os últimos grupos (86-100) quando o prompt
já estiver bem calibrado.

### Batch testing

Em vez de gerar um clip por variação, gere 3 do mesmo prompt em paralelo.
Resultados de geração de vídeo têm variância natural — o mesmo prompt pode
produzir resultados diferentes. Com 3 amostras você consegue separar
"o prompt é bom mas a geração foi ruim" de "o prompt é ruim".

### Priorize os problemas de maior impacto

Se tivesse que escolher só uma variável para calibrar primeiro — escolha
a densidade de micro-beats. É a que mais impacta o score de movimento.

Em segundo lugar: a linguagem TRIPOD vs SELFIE (Variável 3). Câmera
tremendo em TRIPOD ou celular aparecendo em SELFIE são os artefatos que
mais matam credibilidade do clip.

Em terceiro: o within-take motion beat. É o que separa "personagem fazendo
coisas" de "personagem com vida própria" — dentro do take contínuo de 15s.

---

*Fase 4 do processo de calibração — após boards calibrados*

