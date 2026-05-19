# Calibração de Boards UGC — Do v1.0 ao v3.0

**Objetivo:** Entender o threshold exato de instrução que faz o imagegen_2_0
gerar um storyboard com diversidade real de framing, ação e expressão —
e não três variações da mesma pose.

---

## O problema central

Um board UGC tem três slots que precisam contar uma história em sequência.
O problema é que modelos de geração de imagem são naturalmente conservadores —
preferem consistência a variação. Se você não instruir explicitamente a diversidade,
vai receber três versões do mesmo frame com micro-variações.

O segundo problema: o modelo não entende física de câmera de forma nativa.
Ele não sabe que "selfie" implica um braço estendido e uma mão ocupada. Você
precisa ensinar isso via instrução explícita.

---

## Os três problemas que aparecem em boards v1.0

### Problema 1: Três framings idênticos

Você pede três slots e recebe três "medium close-up de cabeça e ombros".
O conteúdo muda (expressão, produto) mas a câmera nunca se move.

**Por que acontece:** O medium close-up é o framing de menor risco para o modelo.
Mostra o rosto claramente, mostra o produto, não corta nada importante.

**Como resolver:**
Especificar a distância de câmera de cada slot explicitamente E incluir a regra
de band coverage — obrigatório ter pelo menos um TIGHT, um MID e um WIDE nos
três slots.

### Problema 2: Mesma ação nos três slots

A personagem segura o produto nas três fotos. Ângulo diferente, expressão
diferente, mas a ação física é idêntica.

**Por que acontece:** O modelo otimiza para consistência do produto (angle lock)
e acaba congelando a ação junto com o ângulo.

**Como resolver:**
Especificar a ação física de cada slot separadamente. Não "segurando o produto"
como estado — mas "abre a tampa" / "coloca no pulso" / "mostra o resultado" como
ações diferentes.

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

### Estrutura do experimento

```
Grupo 1-5:   Baseline — prompt mínimo, só "3 slots, storyboard UGC"
Grupo 6-10:  Adiciona especificação de framing por slot
Grupo 11-15: Adiciona especificação de ação por slot
Grupo 16-20: Adiciona regra de band coverage (tight/mid/wide)
Grupo 21-25: Adiciona POV cadence (selfie/tripod/selfie)
Grupo 26-30: Adiciona hand allocation rule
Grupo 31-35: Adiciona angle lock e escala real do produto
Grupo 36-40: Adiciona rendering rules completas
Grupo 41-45: Testa com arc roles diferentes (HOOK vs CLOSER vs FULL_ARC)
Grupo 46-50: Testa encadeamento (board 2 referenciando board 1)
```

### O que registrar em cada board

```markdown
## Board #001
Grupo: baseline
Arc role: FULL_ARC
Prompt: [texto]
Resultado: [link]

Análise:
- Slot 1 framing: medium close-up
- Slot 2 framing: medium close-up  ← problema: idêntico
- Slot 3 framing: medium close-up  ← problema: idêntico
- Band coverage: só MID ← fail
- Ação slot 1: segura produto
- Ação slot 2: segura produto  ← problema: idêntico
- Ação slot 3: segura produto  ← problema: idêntico
- Produto escala: 2x maior que real
- POV cadence: todos selfie (ok para baseline)
- Mãos: slot 2 tem 3 mãos ← problema crítico

Problema principal: framing idêntico + ação idêntica
Próxima mudança: especificar framing diferente em cada slot
```

---

## As variáveis críticas a testar

### Variável 1: Como especificar framing

```
Versão A (não funciona):
"três slots com enquadramentos diferentes"

Versão B (ok):
"Slot 1: close-up, Slot 2: médio, Slot 3: aberto"

Versão C (bom):
"Slot 1 — TIGHT CLOSE-UP: [...]
 Slot 2 — MEDIUM: [...]
 Slot 3 — THREE-QUARTER WIDE: [...]"

Versão D (melhor):
[Versão C] + "Os três slots DEVEM cobrir pelo menos um TIGHT BAND
(TIGHT CLOSE-UP ou MACRO), um MID BAND (MEDIUM CLOSE-UP ou MEDIUM),
e um WIDE BAND (THREE-QUARTER, WAIST-UP ou FULL-BODY WIDE).
Se todos os três estiverem no mesmo band — INVÁLIDO."
```

### Variável 2: Como especificar ação física

```
Versão A (não funciona):
"mostrando o produto"

Versão B (ok):
"Slot 1: segurando o produto, Slot 2: abrindo a tampa,
 Slot 3: mostrando o resultado"

Versão C (bom):
"Slot 1: produto visível na mão direita ao nível do peito,
 mão esquerda segura o celular fora do frame [selfie POV]
 Slot 2: ambas as mãos livres seguram o produto, polegar direito
 levanta a tampa [tripod POV]
 Slot 3: produto estendido em direção à lente na mão direita,
 mão esquerda faz gesto de aprovação [selfie POV]"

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
 
Versão D (instrução por slot):
"Slot 1 [selfie]: mão esquerda segura celular fora do frame,
 mão direita segura [objeto]. Slot 2 [tripod]: ambas as mãos
 livres para [ação]. Slot 3 [selfie]: mão direita segura celular
 fora do frame, mão esquerda [ação]."

Versão E (completa):
[Versão D] + "Count hands per slot. The character has exactly
two hands. No third arm, no extra hand, no impossible grip."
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
"@Image3 é o board anterior. Preserve: identidade facial idêntica,
 mesmo corte e cor de cabelo, mesmo outfit, mesma cozinha com os
 mesmos elementos no fundo, mesma direção de luz."

Versão D (instrução + lista de proibições):
[Versão C] + "NÃO: mudar o corte de cabelo, mudar a cor do blazer,
 adicionar elementos novos na cozinha, mudar a janela de lado."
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
"Exactly 3 slots, identical size"
→ Resolve: modelo que gera slot do meio maior "por destaque"

"9:16 each"
→ Resolve: slots que ficam quadrados ou 4:3 quando não especificado

"Single horizontal row"
→ Resolve: modelo que organiza os slots em 2 linhas ou grid 2x2

"Thin white gutters"
→ Resolve: slots sem separação que parecem uma imagem única cortada

"All three slots active"
→ Resolve: terceiro slot que fica cinza/placeholder quando a cena
  é considerada "simples" pelo modelo

"No on-image text of any kind"
→ Resolve: modelo que adiciona números ("1", "2", "3") nos slots,
  ou headers com o nome do produto, ou legendas descritivas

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

Você terminou quando em 5 boards consecutivos:

1. Os três slots têm framings visualmente distintos (tight + mid + wide)
2. Os três slots mostram ações físicas diferentes
3. Nenhum slot tem problemas de mão (três braços, objetos impossíveis)
4. O produto está em escala realista
5. Boards K>1 mantêm identidade, roupa e cenário do board anterior

Quando isso acontecer com consistência — você tem seu `boards.md` v1.0 calibrado.

---

*Fase 3 do processo de calibração — após personagem calibrada*

