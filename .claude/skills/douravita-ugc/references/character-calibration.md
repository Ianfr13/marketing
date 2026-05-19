# Calibração de Personagem UGC — Do v1.0 ao v3.0

> Provider atualizado: Lumalabs `uni-1-max` — ver MIGRATION.md.

**Objetivo:** Chegar ao look UGC autêntico o mais rápido possível através
de iteração sistemática. Sem isso, você vai gastar USD gerando
personagens que parecem editoriais de moda ou fotos de stock.

---

## O problema central

Modelos de geração de imagem têm um "prior" muito forte para beleza editorial.
Quando você pede "mulher atraente na cozinha", o modelo consulta milhões de
fotos de campanhas publicitárias, editoriais de revista e fotos de stock —
e entrega isso.

UGC é o oposto disso. É a foto que uma pessoa real tira de si mesma no celular.
Iluminação imperfeita. Enquadramento levemente torto. Poros visíveis. Fundo
naturalmente desfocado como qualquer câmera de celular faz.

O desafio não é "fazer parecer pior". É "fazer parecer diferente" — real,
não produzido.

---

## Os dois eixos que você precisa calibrar

### Eixo 1: Beleza estrutural vs. Autenticidade de textura

```
EDITORIAL ←————————————————————→ UGC AUTÊNTICO

"glowing skin,                    "natural skin texture,
flawless complexion,              visible pores,
radiant beauty"                   age-appropriate unevenness,
                                  no smooth-skin filter"
```

Você precisa ficar no terço direito desse eixo.
Mas se ir longe demais para a direita, o modelo gera qualidade baixa —
a pessoa parece doente ou mal iluminada.

O ponto certo: estrutura facial forte (beleza editorial) com textura de pele
real (autenticidade UGC). São coisas diferentes e podem coexistir.

### Eixo 2: Pose editorial vs. Geometria de selfie

```
EDITORIAL ←————————————————————→ SELFIE REAL

"centered composition,            "slightly off-center,
straight-on portrait,             casual handheld tilt,
flattering angle,                 arm extended toward lens,
professional framing"             slightly imperfect framing"
```

O modelo tende fortemente para o lado esquerdo. A geometria de selfie
precisa ser instrução explícita, não sugestão.

---

## O experimento de calibração — 30 gerações sistemáticas

### Estrutura do experimento

Não gere 30 personagens com prompts diferentes aleatoriamente.
Gere em grupos de 3, variando UMA variável por vez.

> **Mecanismo de variação na nova stack:** Higgsfield tinha "Variety Roll"
> (knob de entropia OS-level). Lumalabs `uni-1-max` **não tem seed nem
> variety roll** — cada chamada já é estocástica e produz output diferente.
> A variação agora vem de três alavancas:
> 1. **Frasing do prompt** — variar idade, etnia, cabelo, outfit, setting na descrição
> 2. **Presença/ausência de `image_ref`** — sem refs gera mais variação; com 1 ref ancora identidade prévia
> 3. **Repetir a mesma call N vezes** — sem seed, 3 calls iguais já produzem 3 candidatos distintos

```
Grupo 1-3:   Baseline — prompt mínimo, sem refs, 3 calls iguais (variação natural)
Grupo 4-6:   Adiciona beauty floor (as 4 frases âncora)
Grupo 7-9:   Adiciona iPhone selfie geometry
Grupo 10-12: Adiciona proibição de termos editoriais
Grupo 13-15: Adiciona natural lighting rules
Grupo 16-18: Combina tudo acima
Grupo 19-21: Testa com target 20-30 anos
Grupo 22-24: Testa com target 40-50 anos
Grupo 25-27: Testa com target 60+ anos
Grupo 28-30: Testa com overrides de nicho (atlética, executiva, casual)
```

### O que observar em cada geração

Para cada imagem gerada, registre numa tabela simples:

| ID | Grupo | Parece editorial? (1-5) | Parece selfie real? (1-5) | Pele retocada? (S/N) | Geometria selfie? (S/N) | O que causou o problema |
|---|---|---|---|---|---|---|

1 = muito editorial / 5 = muito UGC real

### O que você está procurando

Uma combinação de frases que consistentemente produz:
- Score editorial: 1-2
- Score selfie real: 4-5
- Pele retocada: N
- Geometria selfie: S

Quando encontrar essa combinação que funciona 2 de 3 vezes consecutivas
dentro do mesmo grupo — você achou seu baseline de personagem.

---

## As variáveis a testar sistematicamente

### Variável 1: Como descrever a câmera

Teste estas variações em grupos separados:

```
Versão A (editorial — evitar):
"portrait photography, professional headshot"

Versão B (neutra — baseline):
"iPhone photo"

Versão C (boa):
"Self-portrait selfie shot on iPhone front-facing camera
held by the subject at arm's length"

Versão D (melhor):
"Self-portrait selfie shot on iPhone front-facing camera
held by the subject at arm's length — head and shoulders fill
the frame, casual handheld framing, slight natural tilt,
slightly off-center, slightly imperfect, not posed"

Versão E (completa):
[Versão D] + "Phone-sensor grain and realistic skin texture
preserved, no retouch, no smooth-skin filter. Authentic UGC
creator phone selfie, NOT editorial portrait, NOT fashion magazine."
```

Resultado esperado: A < B < C < D < E em termos de autenticidade UGC.
Se D e E produzirem resultados similares para o seu caso — use D (mais curto).
Se C já for suficiente — registre isso e não adicione complexidade desnecessária.

### Variável 2: Como descrever a pele

```
Versão A: "beautiful skin" → sempre gera retoque
Versão B: "natural skin" → melhora mas ainda pode retocar
Versão C: "natural skin texture, visible pores" → bom
Versão D: "natural skin texture, visible pores, natural unevenness" → melhor
Versão E: "natural skin texture, visible pores, natural unevenness,
           no retouch, no smooth-skin filter" → mais consistente
```

### Variável 3: Como descrever a expressão

Esse é onde mais gente erra. "Smiling at the camera" produz foto de passaporte.

```
Versão A (evitar): "smiling at the camera"
Versão B (evitar): "warm smile, looking at camera"
Versão C (ok): "natural expression"
Versão D (bom): "mid-thought, slight half-smile, eyes glancing slightly off-lens"
Versão E (melhor): "caught mid-laugh, soft natural laugh, head slightly tilted"
Versão F (melhor): "mid-action expression — in the middle of saying something, not posing"
```

Teste pelo menos 3 expressões diferentes para cada persona target.
Algumas expressões funcionam melhor para certos targets que outros.

### Variável 4: Como descrever a iluminação

```
Versão A (proibido): "golden hour lighting"
Versão B (proibido): "warm natural light"
Versão C (ok): "natural light"
Versão D (bom): "soft natural daylight"
Versão E (melhor): "soft natural daylight from the left window"
Versão F (melhor): "soft natural daylight streaming in from the left —
                    neutral cool, no warm cast, no retouched glow"
```

O "from the left" importa — dá direção à luz que torna a cena mais real.
Luz sem direção parece estúdio.

---

## Calibração específica por faixa etária

Cada faixa etária tem um problema específico diferente:

### 20-30 anos
**Problema principal:** O modelo gera influencer de Instagram, não criadora UGC.
Muito produzida, muito perfeita.

**O que adicionar ao prompt:**
```
"like a real person, not an influencer"
"casual, not styled"
"imperfect framing as if she just turned the camera on"
```

**O que NÃO adicionar:** Qualquer menção a "beautiful", "attractive", "gorgeous"
— já está implícito nas beauty floor anchors. Adicionar mais beleza explícita
vai para o lado editorial.

### 40-50 anos
**Problema principal:** O modelo ou rejuvenesce para parecer 30 anos, ou
exagera na idade para parecer 60.

**O que adicionar:**
```
"in her mid-40s, with natural age-appropriate features"
"laugh lines visible, natural aging, not retouched"
"clearly in her 40s, not younger"
```

**Dica:** Especificar "clearly in her 40s" e não só "in her 40s" força o modelo
a não rejuvenecer.

### 60+ anos
**Problema principal:** O modelo gera ou uma vovó de publicidade (cabelos
perfeitamente brancos, sorriso sereno, avental) ou rejuvenesce para 50.

**O que adicionar:**
```
"in her mid-to-late 60s"
"visible age lines that read as lived-in and real"
"white or silver hair, natural"
"age-appropriate texture preserved, no smoothing filter"
"NOT a grandmother stereotype, a real active woman in her 60s"
```

**O "NOT a grandmother stereotype"** é importante — sem isso o modelo
gera a versão publicitária de avó, não uma mulher real de 65 anos.

---

## Como documentar o que funciona

Crie um arquivo `character_calibration_log.md` com esta estrutura:

```markdown
## Geração #001
Data: 2026-05-18
Prompt usado: [texto completo]
Resultado: [link ou path da imagem]
Score editorial: 2
Score selfie real: 4
Pele retocada: N
Geometria selfie: S
Observação: Expressão ficou muito séria. Tentar expressão de mid-laugh.
Ação: Próxima geração trocar expressão.

## Geração #002
...
```

Isso parece burocrático. Mas depois de 30 gerações, você vai ter um log
que vale muito mais que qualquer guia — porque é calibrado para o seu
caso específico, com o seu target, com o seu produto.

---

## O sinal de que você terminou a calibração

Você terminou quando conseguir gerar 3 personagens seguidas, sem mudar o
prompt, e todas as 3:

1. Parecerem pessoas diferentes (variação natural Luma funcionando — 3 calls iguais geram 3 candidatos distintos)
2. Parecerem selfies reais, não fotos de stock
3. Não terem pele retocada
4. Tiverem geometria de selfie (braço visível na borda, enquadramento levemente torto)
5. Terem expressão capturada mid-moment, não posada para câmera
6. **Identidade consistente** quando passar a melhor como `image_ref` numa segunda call (validar consistência via ref antes de partir pra boards)
7. **Idade crível** (override de idade respeitado, sem rejuvenescimento implícito)
8. **Outfit modesto** (sem disparar `failure_code: content_moderated`)

Quando isso acontecer 2 vezes seguidas — você tem seu `character.md` v1.0 calibrado.

---

*Fase 2 do processo de calibração — construir após o pipeline estar funcionando*

