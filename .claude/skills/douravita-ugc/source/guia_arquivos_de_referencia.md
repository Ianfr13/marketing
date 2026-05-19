# Como Construir Arquivos de Referência para um Pipeline de Geração de Vídeo

**Objetivo:** Entender como projetar um sistema de referências que um LLM usa para
executar pipelines complexos de geração de imagem e vídeo de forma consistente.

---

## O que é um arquivo de referência nesse contexto

Um arquivo de referência é um documento Markdown que o LLM lê antes de executar
uma etapa específica do pipeline. Ele não é código — é conhecimento operacional
estruturado que o modelo usa como sistema de regras durante a execução.

A diferença entre um pipeline que funciona e um que não funciona está quase
inteiramente na qualidade desses arquivos. O modelo de linguagem é inteligente,
mas sem regras explícitas ele preenche lacunas com defaults estatísticos — e os
defaults de LLMs para prompts de imagem e vídeo são ruins para UGC.

---

## Os três arquivos que sustentam o pipeline UGC

```
references/
├── character.md      # como gerar o personagem
├── boards.md         # como gerar os storyboards
└── clip_prompt.md    # como escrever os prompts de vídeo
```

Cada arquivo tem uma responsabilidade única e é carregado apenas na etapa
que precisa dele. Isso mantém o contexto do LLM limpo.

---

## Como projetar o character.md

### O que esse arquivo precisa resolver

O problema central da geração de personagem para UGC é que modelos de imagem
tendem a gerar "pessoa bonita genérica" — simétrica, retocada, iluminada como
editorial de moda. UGC precisa do oposto: pessoa real tirando selfie no celular.

O arquivo precisa resolver três tensões:

**1. Atratividade vs. autenticidade**
A pessoa precisa ser atraente (performance de ad) mas parecer real (credibilidade UGC).
A solução é separar os dois: ancorar beleza estrutural ("high model facial features",
"symmetrical features") mas proibir linguagem de retoque ("glowing skin", "flawless").

**2. Variedade vs. consistência**
Cada personagem gerada precisa ser diferente entre clientes/campanhas, mas consistente
dentro do mesmo pipeline. A solução é um sistema de variação controlada — pools de
opções com seleção aleatória — executado antes do prompt ser escrito.

**3. Liberdade criativa vs. filtros NSFW**
Modelos de imagem e vídeo têm filtros que cancelam jobs com certas combinações de
pose + roupa. O arquivo precisa de linguagem explícita de cobertura em toda descrição
de outfit, não como censura, mas como proteção do pipeline.

### Seções que o arquivo deve ter

```markdown
## Beauty Floor
O que garante que o personagem é sempre atraente sem parecer retocado.
Quatro frases âncora que aparecem em todo prompt.
Por que cada uma existe.

## Variety System
Como funciona a rotação de características.
Os pools de opções para cada eixo (idade, cabelo, cor, build, etc).
A instrução para usar entropia real (não pseudoaleatório do LLM).
O mapeamento de roll → pool.

## Product Tier → Location → Wardrobe Matrix
Tabela: categoria de produto × tier → localização padrão → outfit base.
Por que cada combinação faz sentido narrativamente.
Casos especiais (outdoor, veículos, etc).

## Universal Outfit Modesty
Por que existe (filtros NSFW, não pudor).
A tripla obrigatória que vai em todo outfit.
Regras por tipo de peça (camisa, robe, top atlético, etc).
O que acontece se ignorar (job cancelado mid-pipeline).

## Camera & Atmosphere — iPhone UGC
O que torna uma foto parecer selfie de criador vs. editorial.
Frases obrigatórias que ancoram o estilo.
Frases proibidas que viram o render para editorial.
Expressões aprovadas vs. proibidas.
O closing block que vai no final de todo prompt.

## Lighting Rules
Por que "golden hour" é proibido em UGC.
O que usar no lugar.
Como descrever luz de forma que o modelo entenda direção + qualidade.

## Prompt Structure
O template completo preenchível.
Exemplo real de cada categoria de produto.

## Tool Call
Parâmetros exatos da API.
Por que enhance_prompt: false (o enhancer destrói o trabalho).
```

### O insight mais importante do character.md

O sistema de variação precisa usar entropia real do sistema operacional, não
pedir ao LLM para "escolher aleatoriamente". LLMs não são aleatórios — têm
distribuições de probabilidade que favorecem fortemente certas combinações.

"Escolha aleatoriamente uma cor de cabelo" → o modelo escolhe loiro ou castanho
quase sempre. Com `secrets.randbelow(100)` em Python, qualquer cor tem chance igual.

O arquivo deve documentar isso explicitamente e incluir o comando bash/python
que o LLM deve executar antes de compor o prompt.

---

## Como projetar o boards.md

### O que esse arquivo precisa resolver

Um board é um storyboard de 3 frames para um clip de vídeo. O arquivo precisa
transformar um LLM genérico em um diretor de arte que entende:

- Continuidade narrativa entre 3 momentos num clip de 15s
- Diversidade de enquadramento (não pode ser "cabeça e ombros" nos 3 slots)
- Física de câmera (selfie vs tripod, alocação de mãos)
- Física de produto (escala real, ângulo consistente, mecânicas de abertura)
- Energia de performance (expressões diferentes em cada slot)

### A regra de design mais importante

**O arquivo precisa ser um sistema de restrições, não um menu de opções.**

A diferença:

Menu de opções: "Você pode usar SELFIE ou TRIPOD dependendo da ação"
→ O LLM vai escolher selfie sempre porque é mais simples de descrever

Sistema de restrições: "Se a ação requer 2 mãos livres → Tripod obrigatório.
Se a ação tem 1 objeto na mão livre e o personagem está falando → Selfie.
Se selfie tem 2 objetos → INVÁLIDO, reescrever como Tripod."
→ O LLM segue a árvore de decisão e chega no resultado correto

Restrições são mais fortes que sugestões. Cada regra deve ser formulada como
"NUNCA X" ou "SEMPRE Y quando Z" — nunca como "prefira X" ou "considere Y".

### Seções que o arquivo deve ter

```markdown
## Core Principle
O que é um board e o que não é.
A distinção crítica: não é apresentação, é storyboard de produção.
O que acontece se o modelo tratar como deck de slides.

## Inputs
Lista dos inputs possíveis e o que cada um faz.
Ordem de precedência: qual input ganha quando há conflito.

## Input Tiers
Como classificar o brief do usuário em Auto/Guided/Director.
O que o modelo faz diferente em cada tier.
Por que isso importa (Director tier = mapear beats do usuário 1:1).

## Product Understanding
Como analisar produto por imagem vs. por descrição vs. sem produto.
O que extrair: categoria, material, aplicador, mecânica, tamanho real.
O que é "forbidden actions" — física impossível específica por material.

## Character Reference Rules
Por que o personagem nunca é re-descrito (já veio como imagem).
Como referenciar: "the same person from the character reference image".
Quando o outfit pode mudar entre slots.

## Setting and Lighting Logic
Herdar do personagem vs. definir novo.
Como herdar de board anterior (K>1).
Fallbacks por categoria de produto.

## Story Arc Across 3 Slots
Tabela de arc roles → papel de cada slot.
Regra: slot 1 não precisa mostrar o produto.
O produto entra no slot onde a narrativa o entrega.

## Slot Action Diversity — OBRIGATÓRIO
A regra mais violada sem esse arquivo.
Os 3 slots DEVEM mostrar 3 ações físicas diferentes.
"Mesma pose com variação de ângulo" = INVÁLIDO.
Tabela de ações padrão por arc role.

## Camera Distance Variation — OBRIGATÓRIO
Os 3 slots DEVEM usar 3 distâncias diferentes.
Obrigatório: 1 TIGHT, 1 MID, 1 WIDE nos 3 slots.
Se todos forem "medium close-up" = reescrever.
Por que isso importa (o viewer precisa sentir a câmera em 3 lugares).

## Camera POV and Hand Allocation
A árvore de decisão selfie vs. tripod.
A regra das mãos (selfie = 1 ocupada, 1 livre).
O que "tripod" significa na prática (câmera não existe no frame).
Os casos especiais (outdoor, walking, etc).

## Safe Interaction Verbs
Por material de embalagem: o que pode e o que quebra física.
Vidro/plástico rígido: segurar, apresentar, tocar levemente.
Vidro/plástico rígido: NUNCA espremer, torcer, deformar.

## Product Angle Lock and Realistic Scale
ANGLE LOCK: definição, instrução literal, por que existe.
Realistic Scale: tamanho real em cm por categoria.
A instrução que vai em todo prompt: câmera se aproxima, produto não cresce.

## Product Placement Logic
Visível quando a ação exige. Escondido ou ausente quando não.
As 3 configurações permitidas (na mão, dentro de bolsa fechada, ausente).
As configurações proibidas (meio saindo da bolsa, balançando, parcial).

## Product Interaction Sequences
A sequência física exata por tipo de produto.
Por que "abre" é insuficiente — o modelo precisa de: pega base →
levanta tampa → tampa desaparece → pressiona bico.
Regra: após remoção, tampa nunca volta.

## Human Performance Direction
O menu de micro-behaviors por registro de energia.
Pattern B (hyped) vs. outros padrões — quando usar cada um.
Por que expressão idêntica nos 3 slots mata o board.
Anti-patterns que nunca funcionam.

## Sheet Layout
As dimensões exatas que vão em todo prompt.
Por que especificar "thin white gutters" e não só "separados".
O que acontece se o modelo não receber instrução de layout precisa.

## Rendering Rules
O bloco final obrigatório em todo prompt.
Cada regra individual e por que existe.
O que acontece quando cada uma é omitida.

## Output Format
JSON ou texto puro?
Por que JSON (facilita parsing programático do prompt resultante).
Os campos obrigatórios na resposta.
```

### O insight mais importante do boards.md

A seção de **Camera Distance Variation** é onde a maioria das implementações falha.

Sem ela, o modelo gera 3 slots de "medium close-up" — a distância mais segura e
confortável. O resultado parece uma foto em 3 variações, não um storyboard com
progressão narrativa.

A regra precisa ser: "Os 3 slots DEVEM cobrir pelo menos um TIGHT BAND
(TIGHT CLOSE-UP ou MACRO), um MID BAND (MEDIUM CLOSE-UP ou MEDIUM) e um WIDE BAND
(THREE-QUARTER, WAIST-UP ou FULL-BODY WIDE). Se todos os 3 estiverem no mesmo band
— reescrever."

Isso força diversidade visual que o modelo não produz naturalmente.

---

## Como projetar o clip_prompt.md

### O que esse arquivo precisa resolver

O clip_prompt.md é o arquivo mais complexo dos três porque precisa transformar
uma imagem estática (o board) num prompt de vídeo que instrui o Seedance sobre
movimento, áudio e performance — coisas que a imagem não pode comunicar.

O desafio central: se o prompt for esparso, o Seedance copia os frames do board
literalmente e o resultado parece uma imagem se movendo. O prompt precisa ser
denso o suficiente para dominar o sinal da imagem de referência.

### A regra de design mais importante

**Cada corte deve descrever movimento, não estado.**

Ruim (estado): "She holds the product and smiles at the camera"
→ Seedance congela nessa posição por toda a duração do corte

Bom (movimento): "Her fingers tighten around the product as she leans forward,
weight shifting to the left foot, eyebrows shooting up as she lands the key word,
then a quick head tilt right as she recovers composure"
→ Seedance tem material para animar durante todo o corte

A regra: "Se uma frase do seu Cut poderia ser uma legenda da imagem do board,
você está descrevendo estado. Reescreva como movimento, transição ou evolução."

### Seções que o arquivo deve ter

```markdown
## Inputs
O que o modelo recebe: imagem do board, imagem do personagem,
imagem do produto (opcional), metadados (K, N, duração, arc_role, monólogo).

## Output Format
JSON com campo único "prompt".
Por que não texto livre (parsing mais confiável).

## Prompt Structure
Os 7 blocos obrigatórios em ordem:
1. Style & Mood
2. Narrative Summary
3. Dynamic Description (3 cortes)
4. Static Description
5. Audio
6. Quality Suffix

## Step 1 — Read the Board
O que extrair por slot: POV, framing, ação, produto, expressão.
A distinção crucial: não contradizer o board, mas não transcrever.
A regra de estado vs. movimento.

## Step 2 — POV Cadence
Como traduzir os POVs dos 3 slots em linguagem Style & Mood.
As 3 variantes: all SELFIE / all TRIPOD / MIXED.
A cadência padrão FULL_ARC: SELFIE → TRIPOD → SELFIE e por que.

## Step 3 — Time-Slicing
Como distribuir a duração do clip nos 3 cortes.
Por que back-loaded (Cut 3 ligeiramente mais longo = payoff tem mais tempo).
A tabela de splits padrão por duração total.

## Step 4 — Action Language Per Cut
A diferença entre linguagem TRIPOD e SELFIE.
Palavras proibidas em cortes TRIPOD (handheld, shake, drift).
Palavras proibidas em cortes SELFIE (mirror, phone in hand, phone screen).
Hand allocation por tipo de corte.
As sequências físicas exatas por tipo de produto.
O conceito de cinematic specificity: 5+ micro-beats por corte.
O menu de micro-beats dividido por registro de energia.
O "unguarded micro-beat" — por que performances perfeitas parecem IA.
O "playful improv beat" — o momento de leveza que humaniza o criador.
Anti-patterns: o que nunca escrever em nenhum corte.
Os marcadores de corte obrigatórios: "Hard cut to." (literal).

## Step 5 — Audio / Monologue
Como distribuir o monólogo pelos 3 cortes.
K=1: sons não-verbais entre colchetes antes da fala.
K>1: audio começa mid-thought, sem saudações ou re-introduções.
Openers proibidos (primeira palavra — regra posicional).
Frases proibidas por serem AI giveaways.
O que usar no lugar (linguagem sensorial específica).

## Step 5b — Product Action Logic
Uma ação de produto por corte — máximo.
Sequências de remoção de tampa: a tampa sai primeiro, depois a ação.
Após remoção: tampa nunca volta, nunca é descrita de novo.
Body-part target lock: perfume → pulso/pescoço, batom → lábios, etc.
O "quirk beat" — a mancha de batom, a espuma no lábio, o resíduo de comida.
Quando incluir e quando não incluir.
Frases de ação proibidas (sprays again, presses repeatedly).

## Step 6 — Static Description
1-2 frases de cenário, materiais, luz.
Nunca golden hour. Nunca warm sunset. Sempre neutro.

## Step 7 — Quality Suffix
O bloco final por tipo de POV.
Por que a linguagem de movimento precisa corresponder ao POV cadence.
Se SELFIE: "slight natural handheld micro-shake from her grip".
Se TRIPOD: "locked-off camera on tripod, absolutely static, zero camera movement".
Se MIXED: as duas linguagens separadas por tipo de corte.

## Universal Rules
As regras que valem para todos os cortes independente de tudo:
- Angle lock do produto
- Uma instância do produto (nunca multiplicar)
- Sem espelhos/reflexos
- Sem celular visível no frame
- Personagem não sai do frame a menos que a cena exija
- Máximo 3 personagens por cena
- Máximo 4 beats visuais por cena

## Self-Check Before Outputting
Uma checklist que o LLM percorre antes de gerar a resposta.
Cada item é uma regra crítica que pode falhar silenciosamente.
O modelo deve verificar cada item e só responder quando todos passam.
```

### O insight mais importante do clip_prompt.md

A seção **Self-Check Before Outputting** é o que separa um arquivo de referência
bom de um excelente.

Sem ela, o modelo gera o prompt e entrega. Com ela, o modelo percorre uma lista
de verificação antes de responder — e frequentemente descobre que violou uma regra
(repetiu expressão entre cortes, esqueceu os marcadores "Hard cut to.", usou
linguagem de movimento em corte tripod, etc.) e se auto-corrige antes de você
sequer ver o output.

A checklist deve ter ~15-20 itens, cada um cobrindo uma falha que você observou
empiricamente — não falhas teóricas, mas coisas que realmente acontecem quando
o arquivo não as menciona.

---

## Como os três arquivos se relacionam

```
character.md
    │
    └── Gera: imagem do personagem (3:4, Soul 2.0)
              │
              ▼
boards.md ◄── personagem + produto
    │
    └── Gera: board K (16:9, imagegen_2_0)
              │
              ▼
clip_prompt.md ◄── board K + personagem + produto + monólogo K
    │
    └── Gera: prompt do clip K
              │
              ▼
          Seedance 2.0 ◄── prompt + board + personagem + produto
              │
              └── Gera: clip_K.mp4
```

Cada arquivo herda contexto do anterior mas não depende do conteúdo interno
do anterior — só dos outputs (IDs de imagem, URLs). Isso permite versionar
cada arquivo independentemente.

---

## Princípios de design que valem para qualquer arquivo de referência

### 1. Restrições > Sugestões
"NUNCA usar golden hour" funciona. "Prefira luz neutra" não funciona.
O LLM trata sugestões como opcionais quando está sob pressão de contexto.

### 2. Por que > O que
Cada regra deve explicar a consequência de violá-la.
"Não use 'glowing skin' [porque aciona o retoque automático e destrói
o look de UGC autentico]" é mais obedecida que "não use 'glowing skin'".

### 3. Exemplos ruins são mais úteis que exemplos bons
Mostrar o prompt errado e o prompt correto lado a lado ensina mais do
que só o correto. O modelo aprende a reconhecer o padrão a evitar.

### 4. Anti-patterns nomeados
Dar nome aos erros comuns ("AI giveaway phrases", "editorial language",
"state description") cria vocabulário interno que o modelo usa na
self-check. Fica mais fácil de detectar e corrigir.

### 5. Defaults explícitos > Defaults implícitos
Se o arquivo não especifica algo, o LLM usa o default estatístico —
que quase sempre é errado para o contexto. Especifique tudo.
Luz: "soft neutral daylight from the left window".
Não: "natural light". Não: "good lighting".

### 6. A self-check é a última linha de defesa
Um arquivo de referência sem self-check é uma especificação.
Com self-check, é um sistema que se auto-valida antes de entregar.
Invista tempo aqui — a maioria dos bugs de pipeline são detectados aqui.

### 7. Versionamento semântico
Trate arquivos de referência como software.
v1.0: funcional básico
v1.1: correção de um anti-pattern descoberto em produção
v2.0: reformulação de uma seção inteira baseada em dados de performance

Quando um vídeo sair errado, identifique qual regra estava faltando
ou mal formulada e atualize o arquivo. Com o tempo, o arquivo fica
muito melhor que qualquer prompt escrito na hora.

---

## Como testar um arquivo de referência

### Teste de estresse de diversidade
Gere 5 personagens em sequência sem nenhum override do usuário.
Se 3 ou mais parecerem a mesma pessoa → o sistema de variação está quebrado.

### Teste de hand count
Gere 3 boards diferentes.
Conte as mãos em cada slot de cada board.
Se qualquer slot de selfie tiver 2 objetos nas mãos → regra de POV falhou.

### Teste de framing
Analise os 3 slots de cada board.
Se todos estiverem na mesma distância de câmera → distance variation falhou.

### Teste de continuidade
Gere boards 1–3 em sequência com referência encadeada.
Compare o personagem nos 3 boards.
Se o rosto, cabelo ou roupa mudou → instrução de preservação está fraca.

### Teste de primeira palavra
Leia os primeiros tokens do áudio de cada clip.
Se começar com "OK", "So", "Alright" → first word constraint falhou.

### Teste de produto
Verifique se o produto aparece do mesmo ângulo em todos os slots.
Se girou, inverteu ou mostrou lado diferente → angle lock falhou.

---

*Guia de design de arquivos de referência para pipelines de geração UGC*  
*Baseado em análise do pipeline ugc-flow executado em produção — maio 2026*

