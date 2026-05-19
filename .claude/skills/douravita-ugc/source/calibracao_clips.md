# Calibração de Clips Seedance — Do v1.0 ao v3.0

**Objetivo:** Entender o threshold exato de densidade de prompt que faz
o Seedance gerar vídeo com movimento real — e não uma imagem se movendo.

---

## O problema central

O Seedance 2.0 recebe dois sinais simultâneos:
- A imagem de board (visual estático)
- O prompt de texto (instrução de movimento)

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

## Os três elementos obrigatórios por corte

Sem os três, o corte vai ser fraco. Com os três, tem chance de ser bom.

### Elemento 1: 5+ micro-beats específicos

Micro-beats são movimentos físicos concretos que acontecem no corte.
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
para animar durante toda a duração sem repetir. O número exato pode variar
para o seu modelo — teste e documente.

### Elemento 2: Pelo menos 1 within-cut motion beat

Algo que progride OU muda dentro do corte. Não micro-beats simultâneos —
uma evolução temporal.

```
"weight shifts forward as she brings the product closer" → progressão espacial
"a burst of laughter breaking mid-sentence" → quebra de estado emocional
"brows furrow then release as she finds the words" → evolução de expressão
"the grin starts contained and explodes in the last 2 seconds" → desenvolvimento
```

Sem isso, todos os micro-beats acontecem simultaneamente no início do corte
e o resto é estático.

### Elemento 3: Expressão diferente nos 3 cortes

Não pode ser a mesma expressão em Cut 1, Cut 2 e Cut 3.
O modelo vai copiar a expressão do board se você não especificar evolução.

```
Ruim:
Cut 1: "excited expression"
Cut 2: "excited expression"  ← idêntico
Cut 3: "excited expression"  ← idêntico

Bom:
Cut 1: "wide-eyed shock-gasp, jaw dropped"
Cut 2: "mouth still open mid-laugh, brows skyward"  ← diferente
Cut 3: "massive grin, head slightly thrown back"  ← diferente
```

---

## O experimento de calibração — 100 gerações sistemáticas

100 parece muito. Mas você não precisa gerar 100 clips de 15 segundos.
A maioria dos testes pode ser com clips de 4-6 segundos (mais barato,
mais rápido, mesma informação sobre densidade de prompt).

### Estrutura do experimento

```
Grupo 1-5:   Baseline — um parágrafo de texto, sem estrutura
Grupo 6-10:  Adiciona Style & Mood
Grupo 11-15: Adiciona tempo por corte (Cut 1 0-4.5s, etc.)
Grupo 16-20: Adiciona micro-beats (1-2 por corte)
Grupo 21-25: Aumenta micro-beats (5+ por corte)
Grupo 26-30: Adiciona within-cut motion beats
Grupo 31-35: Adiciona evolução de expressão entre cortes
Grupo 36-40: Adiciona unguarded micro-beat
Grupo 41-45: Adiciona linguagem de POV correta (selfie vs tripod)
Grupo 46-50: Testa densidade máxima (tudo junto)
Grupo 51-55: Testa com áudio simples
Grupo 56-60: Testa com áudio distribuído nos 3 cortes
Grupo 61-65: Testa K=1 com bracketed sounds
Grupo 66-70: Testa K>2 sem saudações
Grupo 71-75: Testa produto com angle lock
Grupo 76-80: Testa produto com escala real
Grupo 81-85: Testa continuidade entre clips (clip 2 seguindo clip 1)
Grupo 86-90: Testa clips de 15s (a duração mais cara e mais difícil)
Grupo 91-95: Testa target 20-30 anos
Grupo 96-100: Testa target 60+ anos
```

### O que registrar em cada clip

```markdown
## Clip #001
Grupo: baseline
Duração: 6s
Prompt: [texto completo]
Board usado: [link]
Resultado: [link]

Análise:
- Cut 1 parece vídeo ou foto se movendo? foto se movendo
- Cut 2 parece vídeo ou foto se movendo? foto se movendo
- Cut 3 parece vídeo ou foto se movendo? levemente animado
- Expressão evolui entre cortes? não
- Micro-beats visíveis? 0-1 por corte
- Áudio sincronizado com movimento labial? sim (70%)
- Hard cuts entre cortes? não — transição suave
- Problema principal: estático, sem evolução

Densidade atual: 1/5
Próxima mudança: adicionar micro-beats
```

---

## As variáveis críticas a testar

### Variável 1: Densidade de micro-beats

Gere o mesmo clip 5 vezes variando apenas o número de micro-beats:

```
1 micro-beat por corte → score de movimento esperado: 1-2/5
2 micro-beats por corte → 2-3/5
3 micro-beats por corte → 3/5
5 micro-beats por corte → 3-4/5
7 micro-beats por corte → 4/5
10 micro-beats por corte → 4-5/5 (mas prompt fica muito longo)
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

Para cortes TRIPOD, teste quais palavras causam movimento de câmera indesejado:

```
"slight camera movement" → câmera treme (problema)
"handheld feel" → câmera treme (problema)
"natural movement" → câmera treme às vezes (problema intermitente)
"locked-off on tripod" → câmera estática (correto)
"completely static, frozen frame" → câmera estática (correto)
"zero camera movement of any kind" → câmera estática (mais consistente)
"no shake, no drift, no breathing wobble" → explícito o suficiente
```

Para cortes SELFIE, teste quais palavras fazem aparecer o celular no frame:

```
"she holds her phone" → celular aparece no frame (problema)
"she takes a selfie" → celular aparece no frame (problema)
"front-facing camera" → ok (câmera é o ponto de vista, não objeto)
"she holds the phone at arm's length" → às vezes aparece (problema intermitente)
"iPhone front-facing camera POV" → ok na maioria
```

### Variável 4: Os marcadores de corte

Teste estas variações para ver qual produz cortes mais abruptos:

```
Sem marcador → transições suaves entre cortes (problema)
"cut to" → melhora
"hard cut" → melhora mais
"Hard cut to." → ainda melhor (com maiúscula e ponto)
"HARD CUT." → similar
```

O ponto e a maiúscula importam porque sinais de pontuação e capitalização
são lidos como ênfase pelo modelo. Teste pelo menos 5 clips com cada variação
antes de concluir.

### Variável 5: Distribuição do áudio pelos cortes

Teste estas abordagens de áudio:

```
Abordagem A — Monólogo inteiro numa linha:
Audio: "[texto completo de 15 segundos numa frase]"
→ O modelo não sabe onde distribuir. Resultado: fala tudo no Cut 1.

Abordagem B — Indicação por corte:
"Cut 1: [texto do corte 1]. Hard cut to.
 Cut 2: [texto do corte 2]. Hard cut to.
 Cut 3: [texto do corte 3]."
Audio: "[texto completo]"
→ Melhor. O modelo entende a distribuição pelo contexto.

Abordagem C — Distribuição explícita:
Audio: "[frase 1 — Cut 1] / [frase 2 — Cut 2] / [frase 3 — Cut 3]"
→ Ainda melhor para textos longos.
```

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

**Cut collapse:** Os hard cuts entre Cut 1, 2 e 3 ficam suaves em vez de abruptos.

**Como mitigar:**
Testar a posição dos marcadores "Hard cut to." — às vezes mover para o
início da frase do próximo corte (em vez do final da frase anterior)
produz cortes mais abruptos.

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
2. Nenhum tem câmera tremendo em cortes TRIPOD
3. Nenhum tem celular aparecendo no frame em cortes SELFIE
4. Os hard cuts entre cortes são abruptos, não suaves
5. A expressão evolui entre os 3 cortes em pelo menos 7 dos 10 clips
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

Em segundo lugar: os marcadores de corte. Hard cuts são o que fazem o
vídeo parecer editado em vez de uma filmagem contínua.

Em terceiro: o within-cut motion beat. É o que separa "personagem fazendo
coisas" de "personagem com vida própria".

---

*Fase 4 do processo de calibração — após boards calibrados*

