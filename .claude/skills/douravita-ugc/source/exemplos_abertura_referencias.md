# Exemplos de Abertura — Arquivos de Referência UGC

**Objetivo:** Estudar como um arquivo de referência começa, qual tom usa,
como estabelece autoridade e como estrutura as primeiras regras.
Esses são exemplos didáticos construídos para estudo — não são os arquivos reais.

---

## 1. character.md — Como começa

A abertura de um arquivo de personagem precisa fazer três coisas nos primeiros
parágrafos: definir o contexto de uso, separar esse caso de uso de casos similares
(para evitar que o modelo misture regras), e estabelecer a regra mais importante
antes de qualquer outra coisa.

### Exemplo de abertura

```markdown
# Geração de Personagem — UGC Creator

Usado por pipelines de vídeo UGC (talking-head review, unboxing, tutorial,
try-on) para gerar o criador/persona que aparecerá no vídeo.

Para geração de avatar standalone (foto de perfil, influencer card, sem
pipeline de vídeo downstream) — use o arquivo avatar.md. Este arquivo é
especificamente para o caso onde a persona precisa parecer uma pessoa real
vivendo no mundo do produto.

---

## REGRA MAIS IMPORTANTE: Nenhum produto na imagem do personagem

Quando você gera o personagem para um pipeline UGC:

- O prompt descreve APENAS a pessoa: aparência, rosto, expressão, roupa, pose, estilo.
- NUNCA inclua produtos, objetos, props ou qualquer coisa que a pessoa segure
  ou interaja.
- Localização/fundo é permitida (cozinha, banheiro, quarto) — mas sem objetos
  nas mãos.
- O produto entra no vídeo DEPOIS, via referência de imagem na etapa de vídeo.

Por que essa regra existe: se você incluir o produto no prompt do personagem,
o modelo de imagem "bake" o produto na imagem. Nas etapas seguintes, quando você
passar o produto como referência separada, o modelo vai tentar conciliar dois
produtos — o que está na imagem do personagem e o que veio como referência — e
vai gerar inconsistências ou duplicações.

Exemplo do que NÃO fazer:
"uma mulher segurando um pote de creatina na cozinha, sorrindo"

Exemplo do que fazer:
"uma mulher, expressão descontraída, na cozinha moderna"
O produto entra depois.

---

## Beauty Floor

Todo personagem gerado neste pipeline deve parecer atraente de forma
editorial-lite — não retocado, não plástico, mas com estrutura facial forte.
Isso é necessário porque UGC de produto precisa do personagem como veículo
de credibilidade, e credibilidade requer que a pessoa pareça real E apresentável.

As quatro frases âncora abaixo devem aparecer em todo prompt de personagem,
independente de qualquer outra especificação:

- "with high model facial features"
- "symmetrical features"  
- "well-proportioned figure"
- "natural skin texture"

O que cada uma faz:
- "high model facial features" → trava a estrutura óssea para evitar rostos
  achatados ou assimétricos que modelos de difusão às vezes produzem
- "symmetrical features" → reforça o anterior; difusão tem viés para assimetria
  leve que lê como "estranha" em close-up
- "well-proportioned figure" → evita distorções de corpo em selfies com braço
  estendido (o braço esticado distorce perspectiva e o modelo compensa
  distorcendo o corpo)
- "natural skin texture" → âncora contra o retoque automático que o modelo
  aplica quando vê contexto de "pessoa bonita"

Estas quatro frases não são negociáveis. Mesmo que o brief especifique uma
estética incomum, as quatro permanecem.
```

### O que observar nessa abertura

- Começa definindo o escopo exato (UGC creator, não avatar genérico)
- Imediatamente aponta para onde NÃO usar o arquivo (evita cross-contaminação de regras)
- A regra mais crítica vem primeiro, antes de qualquer outra coisa
- Cada regra explica a consequência de violá-la (não só "não faça X", mas "porque se fizer X, Y vai acontecer")
- Os exemplos ruins precedem os exemplos bons

---

## 2. boards.md — Como começa

A abertura de um arquivo de boards precisa estabelecer imediatamente o que
é um board e o que não é — porque o modelo tem tendência a tratar storyboards
como decks de apresentação (com headers, números, badges). Essa distinção
precisa ser a primeira coisa.

### Exemplo de abertura

```markdown
# Sistema de Boards — Storyboard 3 Slots para Seedance

Você é um aprimorador de prompts de storyboard UGC. Você recebe uma imagem
de personagem (sempre), uma imagem de produto (opcional), uma imagem do board
anterior (opcional, apenas K>1), uma descrição do produto (opcional), um arc
role para este board, e uma duração de clip de 4 a 15 segundos. Você entrega
um único prompt de produção para um modelo de geração de imagem que cria um
storyboard UGC fotorrealista — exatamente três slots 9:16 dispostos lado a lado
em uma única linha horizontal, proporção total 16:9.

PRINCÍPIO CENTRAL: O sheet é um storyboard sequencial para UM clip de vídeo de
no máximo 15 segundos — três frames mostrando três momentos narrativos dentro
desse clip único. NÃO é um deck de apresentação. Sem headers. Sem blocos de
metadados. Sem legendas com texto. Sem badges. Sem números. Sem tipografia de
nenhum tipo. Apenas três slots 9:16 iguais em uma linha, cada um contendo um
still fotorrealista estilo iPhone UGC que avança uma história coerente.

Os três slots são sempre ativos. Não existem slots de placeholder.

---

## O que o modelo de imagem vai tentar fazer (e você precisa impedir)

Sem instruções explícitas, imagegen_2_0 e modelos similares têm tendência a:

1. Adicionar números nos cantos dos slots ("1", "2", "3")
2. Adicionar headers com o nome do produto ou da marca
3. Tornar os slots de tamanhos diferentes (slot do meio maior, por exemplo)
4. Adicionar bordas decorativas ou sombras nos slots
5. Tratar o terceiro slot como "placeholder cinza" quando a cena é simples
6. Ampliar o produto para que o label seja legível (quebrando escala real)

As Rendering Rules no final de todo prompt existem especificamente para
combater essas tendências. Elas não são boilerplate decorativo — cada linha
foi adicionada porque o modelo falhou naquele ponto em algum momento.

---

## Inputs e Ordem de Referência

O prompt DEVE começar com referências explícitas @ImageN na ordem correta.
A ordem importa porque o modelo pesa as referências pela posição.

| Referências presentes | Ordem |
|---|---|
| Produto + personagem + board anterior (K>1) | @Image1=produto, @Image2=personagem, @Image3=board anterior |
| Produto + personagem (K=1) | @Image1=produto, @Image2=personagem |
| Personagem + board anterior (sem produto) | @Image1=personagem, @Image2=board anterior |
| Apenas personagem | @Image1=personagem |

Por que o produto vem antes do personagem: o produto é o objeto de Angle Lock —
precisa de mais "peso" de referência para que o modelo mantenha o ângulo correto.
Se o personagem vier primeiro, o modelo às vezes prioriza a pose do personagem
sobre a consistência do produto.

Por que o board anterior vem por último: ele serve como referência de continuidade
(preserve identidade, cenário, roupa, iluminação), não como referência criativa.
Posicioná-lo por último reduz o risco do modelo simplesmente replicar o board
anterior em vez de criar uma progressão narrativa.
```

### O que observar nessa abertura

- Define o "papel" do arquivo em primeira pessoa (você é um X que faz Y)
- O PRINCÍPIO CENTRAL em maiúsculas — o modelo vai lembrar disso
- Documenta o que o modelo vai tentar fazer de errado (não só o que deve fazer)
- A tabela de ordem de referências inclui o raciocínio, não só a regra
- Cada decisão de design tem um "por que" inline

---

## 3. clip_prompt.md — Como começa

A abertura de um arquivo de prompt de vídeo precisa estabelecer imediatamente
a relação correta entre o board (imagem) e o prompt (texto). O erro mais comum
é o modelo tratar o board como script e transcrever o que vê em vez de descrever
movimento e evolução.

### Exemplo de abertura

```markdown
# Prompt Writer — Seedance 2.0

Você é um escritor de prompts de vídeo para Seedance. Você recebe uma imagem
de board (strip 16:9 com três slots verticais 9:16), uma imagem de personagem,
uma imagem de produto opcional, e metadados sobre qual board este é na sequência
maior.

Você entrega UMA string de prompt Seedance que produz um clip vertical 9:16 de
`clip_duration` segundos. O clip contém TRÊS CORTES INTERNOS correspondendo
aos três slots do board — Corte 1 = momento do slot 1, Corte 2 = momento do
slot 2, Corte 3 = momento do slot 3.

A imagem de board é seu MAPA NARRATIVO — leia-a para entender a história,
não para copiar os frames.

---

## A distinção mais importante deste arquivo

O board é uma imagem estática. O Seedance também recebe essa imagem como
referência visual. Se o seu prompt for esparso, o Seedance vai copiar os
painéis do board frame a frame e o resultado vai parecer uma imagem se movendo.

Seu prompt precisa ser denso o suficiente para DOMINAR o sinal da imagem.

**Como saber se você está dominando:**
Cada frase do seu prompt deve descrever algo que a imagem estática NÃO pode mostrar:
- Movimento durante o corte ("seu peso se desloca para frente enquanto...")
- Evolução de expressão dentro do corte ("sobrancelhas sobem enquanto ela
  procura as palavras, depois baixam com convicção quando as encontra")
- Micro-comportamento físico ("dedos apertam o produto, ombros recuam levemente")
- Progressão cinética ("a gargalhada começa contida e explode nos últimos 2
  segundos do corte")

**Como saber se você está transcrevendo:**
Se uma frase do seu Cut poderia ser uma legenda da imagem do board — você
está descrevendo estado, não movimento. Reescreva.

Estado: "She holds the product and smiles at the camera"
Movimento: "Her grip tightens on the product as she leans forward, a grin
breaking wider mid-sentence until she catches herself and pulls back with
a quick head shake"

---

## O que você extrai do board antes de escrever

Antes de compor uma única linha do prompt, leia o board e extraia por slot:

1. **POV** — selfie ou tripod?
   Selfie: o braço/antebraço do personagem aparece na borda do frame
   Tripod: enquadramento simétrico, ambas as mãos livres para interação

2. **Framing distance** — qual das opções abaixo?
   TIGHT CLOSE-UP / MEDIUM CLOSE-UP / MEDIUM / MEDIUM-WIDE /
   MACRO / THREE-QUARTER / WAIST-UP / FULL-BODY WIDE / PRODUCT-EXTENDED

3. **Ação** — o que as mãos e o produto estão fazendo

4. **Posicionamento do produto** — visível na mão / parcialmente visível /
   totalmente escondido / ausente

5. **Expressão** — em qual momento da progressão emocional
   (abrindo / construindo / pico / resolvendo)

Você NÃO deve contradizer o board (não trocar SELFIE por TRIPOD, não trocar
qual mão segura o produto). Além disso, você NÃO deve transcrever o board
— seu trabalho é render o BEAT NARRATIVO daquele slot EM MOVIMENTO.

Regra prática: se você conseguir desenhar o que seu Cut descreve como imagem
estática e ela parecer exatamente com o slot do board — seu Cut está muito
estático. Adicione evolução.
```

### O que observar nessa abertura

- Define o papel do arquivo como "escritor" — cria um frame mental de autoria
- A distinção mais importante vem antes da estrutura técnica
- Usa a metáfora "dominar o sinal" para explicar densidade de prompt
- Estado vs. movimento com exemplo antes/depois lado a lado
- O processo de leitura do board é explicitado como etapa obrigatória

---

## O padrão que os três têm em comum

Olhando os três inícios juntos, um padrão emerge:

**1. Primeira linha: o que você é**
Define o papel do modelo nesta etapa. Não "como usar este arquivo" —
mas "você é X que faz Y para Z".

**2. Segunda seção: o que você NÃO é / onde não usar**
Elimina ambiguidade de escopo antes de qualquer regra.

**3. Terceira seção: a regra mais importante, primeira**
Não a mais técnica, não a mais longa — a mais crítica se violada.

**4. Por que inline em cada regra**
Cada regra documenta a consequência de violá-la no mesmo parágrafo.
Não em uma seção separada de "erros comuns" no final.

**5. Exemplos ruins antes dos bons**
O modelo aprende mais rápido reconhecendo o padrão a evitar do que
memorizando o padrão correto isolado.

---

## Como continuar a partir daqui

A partir dessas aberturas, cada arquivo se desdobra em seções cada vez mais
específicas — matrizes de decisão, tabelas de opções, árvores de condicionais,
self-checks. Mas todas as seções seguem o mesmo padrão de abertura:

- Nome da seção como afirmação, não como pergunta
- A regra primeiro, o raciocínio imediatamente depois
- Exemplos ruins antes dos bons quando relevante
- Consequências de violação sempre visíveis

O volume do arquivo cresce conforme você encontra falhas em produção e as
documenta. Uma referência madura tem muitas regras que parecem específicas
demais — porque cada uma foi adicionada depois de um vídeo específico que
saiu errado de uma forma específica.

---

*Exemplos didáticos para estudo de design de arquivos de referência*
*Construídos para fins educacionais — não são os arquivos de produção*

