# Calibração de Boards UGC — Do v1.0 ao v3.0

> **Vocabulário canônico:** ver [`references/specs/decisions.md`](specs/decisions.md) (Decisão 3 — glossário Board/Frame/Clip) e [`references/camera-playbook.md`](camera-playbook.md) (3 eixos POV/distância/energia, 7 níveis de distância, regra dos 3 bands, cadências por arc role).
>
> **Reconciliação:** versões antigas deste doc tratavam SELFIE/TRIPOD/MACRO como três "shot types" paralelos. Adotamos agora a separação canônica do playbook: **POV** = `SELFIE` ou `TRIPOD` (apenas 2 valores), **distância** = uma das 7 (incluindo `MACRO` como distância máxima). MACRO sempre roda em TRIPOD (exige 2 mãos). Onde este doc menciona "MACRO" como shot type, leia como "distância MACRO em POV TRIPOD".
>
> Provider atualizado: Lumalabs `uni-1-max` (`type: image`, `aspect_ratio: 9:16`, `image_ref: []`) — ver MIGRATION.md.

**Objetivo:** Entender o threshold exato de instrução que faz o `uni-1-max`
gerar um keyframe com framing, ação e expressão certos — e não uma versão
genérica do board anterior.

**Unidade canônica:** 1 board = 1 PNG 9:16 = input do campo `image` de
exatamente 1 clip Seedance. Sem canvas 16:9, sem slots internos, sem
composição 3-slot. Variação de framing acontece **entre boards** (board K
em TIGHT, board K+1 em MID, board K+2 em WIDE); a cadência POV/distância
**dentro** de um clip de 15s é responsabilidade do prompt de clip (ver
`references/prompts/clips.md`), não do board.

---

## O problema central

Cada board precisa ser um único frame 9:16 que carrega um beat narrativo
específico (um arc role, uma expressão, uma ação). O problema é que modelos
de geração de imagem são naturalmente conservadores — preferem consistência
a variação. Se você não instruir explicitamente o framing, distância e ação
que aquele board exige, vai receber sempre um "medium close-up de cabeça e
ombros" genérico — o framing de menor risco para o modelo.

O segundo problema: o modelo não entende física de câmera de forma nativa.
Ele não sabe que "selfie" implica um braço estendido e uma mão ocupada. Você
precisa ensinar isso via instrução explícita.

A variação de framing/POV/ação acontece **entre boards** (board K em TIGHT
SELFIE, board K+1 em MEDIUM TRIPOD, board K+2 em WIDE SELFIE), seguindo a
cadência por arc role do `camera-playbook.md`. A regra dos 3 bands aplica-se
à **sequência de N boards** do pipeline, não a 3 zonas dentro de uma imagem.

---

## Os três problemas que aparecem em boards v1.0

### Problema 1: Framings idênticos entre boards consecutivos

Você pede N boards e recebe N "medium close-up de cabeça e ombros". O
conteúdo muda (expressão, produto, gesto) mas a câmera nunca se move.

**Por que acontece:** O medium close-up é o framing de menor risco para o modelo.
Mostra o rosto claramente, mostra o produto, não corta nada importante.

**Como resolver:**
Especificar `{shot_type}` distinto por board explicitamente E garantir que a
sequência cubra pelo menos um TIGHT, um MID e um WIDE entre os N boards
(regra dos 3 bands aplicada à sequência completa do pipeline).

### Problema 2: Mesma ação em todos os boards

A personagem segura o produto em todos os frames. Ângulo diferente, expressão
diferente, mas a ação física é idêntica.

**Por que acontece:** O modelo otimiza para consistência do produto (angle lock)
e acaba congelando a ação junto com o ângulo.

**Como resolver:**
Especificar `{action}` separadamente em cada board. Não "segurando o produto"
como estado — mas "abre a tampa" / "coloca no pulso" / "mostra o resultado"
como ações diferentes entre boards.

### Problema 3: Produto em escala errada

O produto aparece 2-3x maior que seria na vida real. O rótulo fica perfeitamente
legível porque o modelo "sabe" que você quer que o rótulo apareça.

**Por que acontece:** O modelo foi treinado com muitas fotos de produto onde
o produto é o herói e ocupa o frame inteiro. Esse prior é forte.

**Como resolver:**
Especificar o tamanho real em centímetros E a instrução de que a câmera se
aproxima se necessário — o produto não cresce.

---

## O experimento de calibração — 50 gerações sistemáticas

Cada geração = 1 board (1 PNG 9:16). N boards = `floor(duration_seconds / 15)`
— para um pipeline de 30s temos N=2 boards, para 60s N=4, e assim por diante.
A calibração roda **boards individuais** variando o prompt e depois testa
encadeamento (boards consecutivos com ref do anterior).

### Estrutura do experimento

```
Grupo 1-5:   Baseline — prompt mínimo, single 9:16 frame
Grupo 6-10:  Adiciona especificação de framing (TIGHT/MID/WIDE)
Grupo 11-15: Adiciona especificação de ação física
Grupo 16-20: Adiciona regra de band coverage aplicada a sequências de 3 boards
Grupo 21-25: Adiciona POV (SELFIE/TRIPOD) por board
Grupo 26-30: Adiciona hand allocation rule
Grupo 31-35: Adiciona angle lock e escala real do produto
Grupo 36-40: Adiciona rendering rules completas
Grupo 41-45: Testa com arc roles diferentes (HOOK vs CLOSER vs FULL_ARC)
Grupo 46-50: Testa encadeamento (board K+1 referenciando board K)
```

### O que registrar em cada board

```markdown
## Board #001
Grupo: baseline
Arc role: HOOK
Prompt: [texto]
Resultado: [link]

Análise:
- Framing observado: medium close-up
- Framing esperado: TIGHT CLOSE-UP SELFIE (HOOK arc role)
- Ação: segura produto (esperado: gesto explícito de hook)
- Produto escala: 2x maior que real
- POV: SELFIE ok
- Mãos: 3 mãos visíveis ← problema crítico

Problema principal: framing genérico em vez do TIGHT do arc role
Próxima mudança: forçar `{shot_type}` explícito por board
```

---

## As variáveis críticas a testar

### Variável 1: Como especificar framing por board

```
Versão A (não funciona):
"enquadramento variado"

Versão B (ok):
"close-up" / "médio" / "aberto" (depende do arc role)

Versão C (bom):
"TIGHT CLOSE-UP" / "MEDIUM" / "THREE-QUARTER WIDE" — derivado da
tabela `arc role → distance band` do camera-playbook.

Versão D (melhor):
[Versão C] + regra dos 3 bands aplicada à sequência: "Across the N
boards of this pipeline, at least one frame must be TIGHT BAND
(TIGHT CLOSE-UP ou MACRO), at least one MID BAND (MEDIUM CLOSE-UP
ou MEDIUM), at least one WIDE BAND (THREE-QUARTER, MEDIUM-WIDE,
ou FULL-BODY WIDE). Se todos os N boards estiverem no mesmo band —
calibração inválida."
```

### Variável 2: Como especificar ação física

```
Versão A (não funciona):
"mostrando o produto"

Versão B (ok):
"abrindo a tampa" / "apontando para o label" / "colocando no copo"

Versão C (bom):
"Board K [SELFIE]: produto visível na mão direita ao nível do peito,
 mão esquerda segura o celular fora do frame.
 Board K+1 [TRIPOD]: ambas as mãos livres seguram o produto, polegar
 direito levanta a tampa.
 Board K+2 [SELFIE]: produto estendido em direção à lente na mão direita,
 mão esquerda faz gesto de aprovação."

Versão D (melhor):
[Versão C] + alocação explícita de mãos + instrução de que
a personagem tem EXATAMENTE duas mãos
```

### Variável 3: Hand allocation — a regra mais violada

Sem instrução explícita de mãos, o modelo vai gerar:
- Personagens com três mãos
- Produtos flutuando sem mão segurando
- Dois objetos numa mão em POV selfie
- Mão segurando produto + celular ao mesmo tempo em selfie

O que testar:

```
Versão A (sem instrução):
→ Observar quantas gerações têm problemas de mão

Versão B (instrução geral):
"A personagem tem exatamente duas mãos"

Versão C (instrução por POV):
"Selfie POV: uma mão segura o celular (fora do frame ou
 borda do frame visível), apenas uma mão disponível para ação.
 NUNCA dois objetos na mão livre em selfie POV."

Versão D (instrução por board):
"Board [SELFIE]: mão esquerda segura celular fora do frame,
 mão direita segura [objeto]."
 "Board [TRIPOD]: ambas as mãos livres para [ação]."

Versão E (completa):
[Versão D] + "The character has exactly two hands. No third arm,
no extra hand, no impossible grip."
```

Resultado esperado: A tem ~60% de problemas de mão. E tem ~5%.
O threshold em que os problemas caem abaixo de 10% é o mínimo viável.

### Variável 4: Continuidade entre boards (K>1)

Esse é o teste mais importante e o mais ignorado.

Gere board 1, depois gere board 2 referenciando board 1.
Compare: o personagem parece a mesma pessoa? A cozinha é a mesma?
A roupa é idêntica?

```
Versão A (sem instrução de continuidade):
→ Personagem muda de aparência, cozinha muda de layout

Versão B (instrução vaga):
"mantenha consistência com o board anterior"

Versão C (instrução específica):
"Third ref (image_ref[2]) is the previous board. Preserve: identidade facial idêntica,
 mesmo corte e cor de cabelo, mesmo outfit, mesma cozinha com os
 mesmos elementos no fundo, mesma direção de luz."

Versão D (instrução + lista de proibições):
[Versão C] + "NÃO: mudar o corte de cabelo, mudar a cor do blazer,
 adicionar elementos novos na cozinha, mudar a janela de lado."

Body Luma típico:
```json
{
  "model": "uni-1-max",
  "type": "image",
  "prompt": "First ref = product. Second ref = character face — preserve identity. Third ref = previous board for continuity. ...",
  "aspect_ratio": "9:16",
  "output_format": "png",
  "image_ref": [
    {"url": "https://cdn.../product.png"},
    {"url": "https://cdn.../character.png"},
    {"url": "https://cdn.../board-01.png"}
  ]
}
```
```

O teste de continuidade precisa de pelo menos 5 pares de boards (board 1 + 2)
para ser estatisticamente relevante.

---

## Como identificar o threshold de instrução

Para cada variável, você vai observar uma curva assim:

```
Taxa de sucesso
     ^
100% |                    ●————●————●
 80% |              ●
 60% |         ●
 40% |    ●
 20% |●
     +————————————————————————————→
     A    B    C    D    E
     (densidade de instrução)
```

O threshold é o ponto onde a curva para de subir significativamente.
Se D e E dão resultados similares — use D. Mais instrução não ajuda
depois do threshold e começa a criar conflitos internos no prompt.

---

## Os rendering rules — o que cada linha resolve

No final de todo prompt de board vai um bloco de rendering rules.
Cada linha resolve um problema específico. Entender o problema ajuda
a escrever a regra certa.

```
"9:16 vertical, single coherent frame"
→ Resolve: modelo que tenta gerar grid/split panel/storyboard sheet

"No split panels, no grid, no storyboard sheet"
→ Resolve: legado de prompts antigos que pediam canvas 16:9 com slots

"No on-image text of any kind"
→ Resolve: modelo que adiciona números, headers com nome do produto,
  ou legendas descritivas sobre o frame

"No mirror or reflection shots"
→ Resolve: banheiros onde o modelo espelha a personagem no espelho
  da pia, criando dois personagens idênticos

"No deformed hands"
→ Resolve: dedos extras, mãos fundidas, geometria impossível
  (ainda acontece mesmo com essa instrução, mas menos)

"No third arm"
→ Resolve: selfie onde o modelo gera braço do celular + dois braços
  visíveis, totalizando três membros

"Product at realistic real-world scale"
→ Resolve: produto 3x maior que na vida real

"Product placement clean"
→ Resolve: produto meio saindo da bolsa, balançando, parcialmente
  visível, flutuando na borda do frame
```

Quando você observar um problema novo que não está coberto pelas suas
rendering rules — adicione uma linha específica para ele.

---

## O sinal de que você terminou a calibração de boards

Você terminou quando em uma sequência de N boards consecutivos do mesmo
pipeline:

1. Os boards têm framings visualmente distintos cobrindo TIGHT + MID + WIDE
   ao longo da sequência (regra dos 3 bands)
2. Cada board mostra uma ação física específica do seu arc role
3. Nenhum board tem problemas de mão (três braços, objetos impossíveis)
4. O produto está em escala realista em todos os boards onde aparece
5. Boards K>1 mantêm identidade, roupa e cenário do board anterior

Quando isso acontecer com consistência — você tem seu `boards.md` v1.0 calibrado.

---

*Fase 3 do processo de calibração — após personagem calibrada*

