# seedance-prompt-craft.md — Construção de prompts Seedance 2.0 para UGC talking-head

Material destilado e adaptado de **OSideMedia/higgsfield-ai-prompt-skill v3.7.9** (`SKILL.md`, `DISCIPLINE.md`, `skills/higgsfield-prompt/SKILL.md`, `skills/higgsfield-seedance/SKILL.md`, `skills/higgsfield-soul/SKILL.md`, `FAILURE-MODES.md`). Conteúdo recortado para o nosso caso de uso:

- **1 personagem** (mulher 55+, target menopausa/longevidade Douravita)
- **9:16 vertical**, take contínuo, talking-head review
- **Wavespeed-hosted Seedance 2.0 i2v** (image-to-video, 720p, com áudio nativo PT-BR)
- Modo de prompt sempre **Reference-Based** (cada clip parte de 1 board PNG) ou **Continuation** (board K → board K+1)

> Mesma família de modelo (Seedance 2.0) que a doc-fonte usa via Higgsfield. Runtime, auth e payload diferem (nosso runtime é Wavespeed). As técnicas de **construção de prompt** transferem 1:1.

---

## Princípios cardinais

### 1. Intent over Precision

Conte ao modelo **O QUE** você quer e **COMO** deve sentir, não cada micro-detalhe. Prompts curtos (30-100 palavras de instrução + 1-2 frases de diálogo) consistentemente entregam mais do que prompts longos. O modelo é um diretor com quem você colabora, não um engine de renderização que você comanda.

**Aplicação UGC.** Cada clip Seedance no nosso pipeline deve ficar entre **80 e 180 palavras** de prompt total (instrução + diálogo). Acima de 220, o text encoder hard-fails. Abaixo de 30, o modelo não tem cena para interpretar.

### 2. Filmmaker not Friend — voz de quem escreve o prompt

O filtro do Seedance compara duas vozes:

- **"Filmmaker"** — descreve uma cena (palette, lente, luz, atmosfera, câmera nomeada). Tende a passar.
- **"Friend"** — descreve um assunto sem nada em volta. Tende a falhar.

Para nós, o prompt precisa soar como um diretor escrevendo um shot: `She speaks in Brazilian Portuguese with a warm natural accent: "..."` é o miolo da fala; tudo em volta (luz, câmera, ambiente, comportamento físico) constrói a cena que o filtro lê.

### 3. Lock-before-generate

Decisões de personagem, cena, câmera, luz e cobertura ficam **travadas antes** de submeter o clip — não durante. Decisões tomadas durante o loop de iteração derivam da intenção original; decisões tomadas antes funcionam como âncoras contra as quais o loop testa.

No nosso pipeline isso significa: o **Character Anchor Block** (abaixo) é definido na fase de calibração de personagem (Fase 1) e re-aplicado em todo clip. POV/distância/movimento vem do `camera-playbook.md` antes do prompt ser escrito.

---

## Identity vs Motion — separação obrigatória

Cada prompt de clip tem **dois blocos lógicos**. Misturá-los faz o rosto morfar mid-clip:

### Identity Block — descritores estáticos apenas

**Inclui:** características de face e idade, build/postura, roupa, marcas distintivas, palette pessoal.
**NÃO inclui:** verbos, câmera, velocidade, tempo, ambiente em mudança.

### Motion Block — temporal e câmera apenas

**Inclui:** movimento de câmera, ação física da personagem, ritmo, mudanças no ambiente, áudio.
**NÃO inclui:** repetição da aparência da personagem.

### Exemplo (UGC review)

Errado (mixed) — face deriva durante o clip:

```
A 55-year-old Brazilian woman with warm brown eyes and grey-streaked hair
in a beige cardigan sits in her kitchen as the camera holds on her warm
brown eyes and grey-streaked hair while she lifts the supplement bottle...
```

Certo (separado) — identidade trava:

```
[Identity] The same woman from the input image — warm brown eyes,
grey-streaked shoulder-length hair, beige cotton cardigan, no makeup,
sitting in the same kitchen with the same window light.

[Motion] She holds the bottle at chest height, label facing the lens.
Subtle handheld sway, breathing wobble only. She speaks in Brazilian
Portuguese with a warm natural accent: "...".
```

Quando se usa Reference-Based prompt mode (sempre, no nosso caso), a identidade está **na imagem de input**, não no texto. O Identity Block do prompt deve **referenciar** a personagem da imagem, não re-descrever cada feature. Re-descrever convida o modelo a reinterpretar.

---

## Character Anchor Block (per-shot)

Adaptado de `skills/higgsfield-soul/SKILL.md` § Character Anchor Block. A versão completa lista 10 atributos por personagem em frame; para UGC mono-personagem, **6 são load-bearing**:

1. **Identity** — "the same woman from the input image" (referência ao board, não re-descrição)
2. **Body orientation** — encarando câmera / 3/4 / perfil
3. **Pose** — sentada, em pé, apoiada
4. **Gaze direction** — olhando direto na lente / olhando para o produto na mão / olhar baixando entre frases
5. **Contact points** — onde o corpo encosta no mundo (braços apoiados na mesa, garrafa na mão direita, costas no encosto da cadeira)
6. **Facial register** — composed / pleasantly surprised / quietly confident / confiding

Inserir antes da Dynamic Description (ação + câmera + diálogo). Mantém identidade visível ao Seedance sem provocar drift.

Para mudanças de estado (cansada na abertura → animada no reveal), gerar um **anchor sheet separado por estado** durante a calibração de personagem (Fase 1) — não tentar segurar a transição por texto-only.

---

## Physics Language — verbos que o Seedance renderiza

O modelo responde a **consequências físicas observáveis**, não a palavras de humor.

| Slop (mood word) | Physics replacement |
|---|---|
| `she looks happy` | `corners of mouth lifting, eyes softening at the edges` |
| `she sounds tired` | `chest rising slower, voice dropping at sentence ends` |
| `she feels relieved` | `shoulders dropping, exhale before the next line` |
| `she looks confident` | `chin level, gaze locked on the lens, hands still in lap` |
| `dramatic pause` | `she holds the look for one beat before speaking` |
| `powerful delivery` | `voice lands on the last word, eyes don't blink through it` |

**Regra dura:** descreva o que a câmera pode ver e o microfone pode capturar. Sem cheiro, sabor, ou pensamento interno. O modelo não renderiza essas coisas — e o que ele renderiza no lugar é ruído.

Decomposição completa em 8 canais (breath / eye behavior / jaw tension / loss of focus / scanning pattern / delayed recovery / control attempt / emotional residue) está em `speech-quality.md` e em `camera-playbook.md`.

---

## Anti-Slop Vocabulary

Palavras que adicionam zero informação e queimam tokens. Cortar de qualquer prompt de clip:

| Slop | Replace with |
|---|---|
| `beautiful` | descrever o que faz a cena específica |
| `stunning` | descrever o que torna a imagem marcante |
| `cinematic` | nomear lente, câmera, palette, luz |
| `dynamic` | `subtle handheld sway` / `slow gentle push-in` |
| `dramatic` | nomear o beat físico (`pause, single breath, then the line`) |
| `epic` | (deletar — UGC nunca é épico) |
| `mesmerizing` | (deletar) |
| `flawlessly` | (deletar) |
| `cinematic camera movement` | `static locked-off` / `slight handheld breath` |
| `cool transition` | (UGC não tem transição — é hard cut) |

Marketing-adjective stacks (`epic, beautiful, cinematic masterpiece`) correlacionam com flag do filtro porque sinalizam intenção vaga.

---

## Anti-bombast paradox

A regra anti-slop pode escorregar para bombast sobre restrição (`our rigorous discipline of production-direction register`). Aplica-se a si mesma: descreva a regra no mesmo registro plano que ela pede. Demonstre via BAD/GOOD, não via auto-elogio.

---

## SCELA — áudio + diálogo no Seedance

Seedance 2.0 i2v com `generate_audio: true` sintetiza voz a partir de diálogo inline no `prompt`. Formato canônico para nosso pipeline:

```
She speaks in Brazilian Portuguese with a warm natural accent: "{dialogue_pt_br}"
```

- Aspas duplas são o delimitador da síntese.
- Idioma + sotaque vêm **antes** da aspa abre. Sem isso o modelo pode entregar PT-PT ou sotaque genérico.
- Pontuação dentro da fala é **load-bearing** — vírgula/ponto/reticências/travessão geram prosódia diferente (ver `references/prompts/clips.md` § Pontuação e ritmo).
- Densidade: ~2.3 palavras/segundo PT-BR conversacional. ≤ 25 palavras por clip de 15s, ≤ 10s de fala efetiva para lip-sync limpo.
- Ambient audio descrito como track paralelo: `Ambient audio: soft kitchen ambience, faint refrigerator hum.`
- **Sem música**, sem narrador off-screen, sem captions — todos esses queimam o tom UGC. Negar explicitamente: `No background music, no narration voiceover, no on-screen captions.`

---

## Continuation Prompt Formula — board K → board K+1

Quando o clip K+1 herda continuidade visual do clip K (mesma cozinha, mesma luz, mesma roupa, energia continua), use o padrão Continuation. Cinco regras:

1. **Last-frame anchor.** Abra com 1 frase descrevendo o que a câmera vê no último frame do clip K (pose, posição em frame, para onde olha). `Continuing from the prior clip — the woman holds the bottle at chest height, eyes lowered.`
2. **Identity anchor.** Cole o Character Anchor Block verbatim. Não parafrasear, não encurtar — a fronteira do clip é onde identidade deriva.
3. **Prior clip como memória secundária.** Nomeie o que aconteceu em 1 linha: `following the moment she finished her last sentence`. Não re-descreva a ação em detalhe.
4. **Imediata continuação.** A nova ação começa **no frame seguinte ao último do clip anterior**. Sem time skip, sem fade.
5. **Sem repeat da ação.** Se o clip K terminou com ela levantando a garrafa, o clip K+1 NÃO descreve ela levantando a garrafa. Descreve o que ela faz com a garrafa agora.

No nosso pipeline, o "last-frame anchor" é literalmente o board K+1 (imagem de input do Seedance). O Reference-Based prompt mode já carrega o frame; o texto reforça que esse frame é o ponto de partida e nomeia o beat anterior.

---

## Iteration Rule — uma variável por regeneração

Quando um clip volta close-but-not-right e você quer regenerar, mude **exatamente uma variável** por tentativa. Pose / luz / tom da fala / movimento de câmera / pontuação do diálogo / framing — escolha a que está errada, mude só essa, regenera.

**Por que importa:** se você muda duas e o resultado melhora, você não sabe qual mudança drove o ganho. Se piora, você não sabe qual quebrou. Você gastou um credit e aprendeu nada.

**Exceção:** uma vez que o prompt está locado e você está variando para exploração estilística (3 versões de luz numa cena já aprovada), batchear mudanças tudo bem. A regra vale durante **refinement**, não durante **fan-out**.

### Fluxo:

1. Gere a baseline (1 clip).
2. Identifique o que está errado — escolha **uma** coisa específica.
3. Mude só essa variável; deixe o resto intacto.
4. Regenere.
5. Compare contra baseline — a mudança moveu o resultado como esperado?
6. Trave a mudança. Identifique o próximo problema. Repita.

Se você sente vontade de "consertar tudo de uma vez", pare e pergunte qual fix importa mais. Esse vai nessa regen; o resto espera.

---

## 6-Pass Diagnostic Sequence — quando você não sabe o que está errado

Quando um clip está vagamente off e você não consegue nomear por quê, rode esses 6 passes em ordem. Cada um isola uma variável.

| Pass | Variável | Pergunta para clip UGC |
|---|---|---|
| 1 | Subject | A personagem está descrita pelo board (imagem input) ou o texto está tentando re-descrevê-la e introduzindo drift? |
| 2 | Action | A ação física (o que ela faz com mãos / corpo) é concreta e única para o clip? |
| 3 | Camera | O movimento de câmera está nomeado com a string literal (`static locked-off` / `subtle handheld sway` / `slow gentle push-in`) ou implícito? |
| 4 | Style (luz/palette) | A luz e o tom de palette estão ancorados (`window light from screen-left, warm afternoon palette`) ou só adjetivos? |
| 5 | Audio | A fala tem idioma + sotaque + aspas? Pontuação está intencional? Ambient audio está nomeado? |
| 6 | Output | `duration / aspect_ratio / resolution / generate_audio` estão setados deliberadamente para o que esse clip precisa? |

**Como usar:** comece em Pass 1. Se afinar o subject melhora o resultado, achou sua variável — volta pro Iteration Rule loop. Se não, trava o subject, avança pra Pass 2. A ordem importa: tokens early-prompt (subject, action) dominam; a maioria das falhas mora em Pass 1 ou 2.

**Não rode os 6 cegamente.** 6 regens custam 6 créditos. Se chegar em Pass 4 sem mover o resultado, o prompt provavelmente precisa de rewrite estrutural, não de iteração.

---

## FAILURE-MODES — 8 falhas nomeadas e os counters

Adaptado de `skills/higgsfield-seedance/FAILURE-MODES.md`. Lista cortada e re-frameada para nosso pipeline UGC. Quando um clip volta com sintoma reconhecível, encontre o nome aqui e aplique o counter — não regenere o mesmo prompt esperando resultado diferente.

### F1. FPS drift / quadro repetido

- **Sintoma.** Clip parece travado / chopped na playback; frame-by-frame mostra quadros idênticos consecutivos onde deveria ter movimento contínuo.
- **Mecanismo.** Seedance nem sempre honra o frame-rate sob carga; preenche timeline com quadros duplicados.
- **Counter.** Reforçar no corpo do prompt: `The video runs at 24 fps. Continuous motion, no repeated frames.` Para clips heróicos, regenerar. Para B-roll, deduplicar no editor.

### F2. Frame-level review é obrigatório

- **Sintoma.** Clip passa no playback normal mas tem 1 quadro ruim — mão flickered, rosto deformado, objeto fora de lugar — que mata o cut.
- **Mecanismo.** Output AI é gerado, não capturado. Cada frame é independente; pode driftar sem warning.
- **Counter.** Tratar todo clip Seedance como **untrusted** até scrub frame-by-frame no editor. Orçar 30-60s de scrub por 10s de clip.

### F3. Failed-generation salvage

- **Sintoma.** Clip volta rejeitado no nível do take — movimento errado, ação colapsa, composição quebra mid-shot.
- **Mecanismo.** Um clip "falho" raramente é falho nos 10s inteiros. Frequentemente tem 1-3s usáveis dentro de um clip descartado.
- **Counter.** Antes de descartar, scrub o take rejeitado e marca o segmento usável. Esse insert de 2s frequentemente serve em outro clip como B-roll / reação.

### F4. NSFW false-positive

- **Sintoma.** Prompt sem conteúdo NSFW volta rejeitado.
- **Mecanismo.** O classificador NSFW do Seedance é probabilístico e tuned conservative; corpos-anatomia específicos, certas roupas, frases sensual-mas-limpas podem tropeçar.
- **Counter UGC.** Para nossa criadora 55+:
  - Generalizar anatomia (`her bare shoulders` → `her shoulders`)
  - Substituir registro sensual (`sultry` → `composed`; `seductive` → `direct`)
  - Trocar `tight-fitting` por `fitted` ou `well-fitting`
  - Detalhes completos em `references/nsfw-handling.md`

### F5. Keyframe-consistency força invenção

- **Sintoma.** Prompt pede elemento que não está no board (ela "pega o produto do balcão"), mas o produto não estava visível no board. Seedance inventa o produto numa posição que contradiz a geometria.
- **Mecanismo.** Seedance trata o board como âncora forte do que existe na cena. Quando o prompt exige elemento ausente, o modelo manufactura placement — frequentemente errado.
- **Counter.** Declarar a ausência explicitamente: `The bottle is not visible in the input frame; it enters the shot when she lifts her hand from below the frame.` Roteia a invenção deliberadamente, não como fallback.

### F6. Physics-state-anchor (objetos adjacentes)

- **Sintoma.** Objeto adjacente se move junto quando não deveria — a tampa voa quando ela pega a garrafa; a outra cápsula salta quando ela pega uma.
- **Mecanismo.** Seedance não tem física simulada. Quando dois objetos estão visualmente adjacentes no frame, o modelo pode interpretar movimento de um como movimento de ambos.
- **Counter.** Nomear o invariante: `The other capsules stay still in the bottle; only the one in her palm moves.` Lê como soft constraint, mas drift cai notavelmente.

### F7. Multi-motion camera overload

- **Sintoma.** Câmera com múltiplas motions empilhadas (handheld + rise + push-in) produz resultado ilegível — viewer não consegue tracking de nenhum movimento.
- **Mecanismo.** Seedance renderiza qualquer motion individual bem; combinar stress o modelo. Atenção humana também não parsa 3 motions simultâneos.
- **Counter UGC.** **Um movimento dominante por clip.** Nosso vocabulário é binário: STATIC (tripod) ou SUBTLE_SWAY (selfie); ocasionalmente SLOW_PUSH em HOOK/REVEAL. Nunca combinar.

### F8. Spatial-awareness failures

- **Sintoma.** Em UGC: a personagem se vira "para a janela" mas a janela aparece do lado errado; ela "anda até o balcão" mas a câmera não acompanha; ela "aponta para o produto" e o gesto aterrissa fora de frame.
- **Mecanismo.** Seedance reconstrói geometria de cena a partir do board + texto. Quando o texto pede geometria que o board não mostra, o modelo escolhe um default plausível que frequentemente discorda do que você esperava.
- **Counter UGC.** Em talking-head review evite descrever movimento espacial complexo. Mantenha a personagem em pose contida, mãos em contato com mesa/colo/produto, e descreva o gesto pelo ponto de contato (`her right hand lifts the bottle from her lap`), não pela trajetória.

---

## Self-repair before delivery — checklist 60-90s

Antes de submeter qualquer prompt de clip ao Wavespeed, roda esse checklist. Catches a maioria das falhas preveníveis em construction-time em vez de depois do credit burn.

- **Identity Block separado do Motion Block?** Sem repetir descritores de face/idade no Motion Block.
- **Movimento de câmera é UM (literal string do camera-playbook.md)?** Não combinado.
- **Diálogo PT-BR entre aspas duplas, com idioma+sotaque antes?** `She speaks in Brazilian Portuguese with a warm natural accent: "..."`.
- **Pontuação intencional no diálogo (vírgula/ponto/reticências/travessão)?** Cada símbolo é instrução prosódica.
- **Total da fala ≤ ~2.3 palavras/seg da duração do clip?** 15s clip = ≤ 25 palavras.
- **Anti-slop scrubbado** (epic / stunning / cinematic / dramatic / dynamic / mesmerizing)?
- **Elementos que aparecem pela primeira vez declarados como ausentes do input board** quando aplicável?
- **Invariantes físicos nomeados** quando há objetos adjacentes (outras cápsulas no frasco, outros itens no balcão)?
- **Anatomia genérica + registro neutro** (cardigan modesto, sem qualificadores sensuais)?
- **`No background music, no narration voiceover, no on-screen captions, no text overlay` no negativo explícito?**

Checklist completo via `scripts/lint/seedance_lint.py` (próxima seção do skill).

---

## Falsifiable success criteria — antes de iterar, defina o teste

Defina o que "output bom" significa em termos falsificáveis ANTES de gerar, para que o loop de iteração tenha critério de parada. Sem isso, você racionaliza qualquer saída como aceitável.

Para um clip UGC, critérios típicos:

1. **Identity hold** — a mesma face do board input está visível e estável do primeiro ao último frame (sem morph).
2. **Lip-sync** — boca move de forma plausível pelas sílabas PT-BR audíveis (não precisa ser perfeito; precisa não denunciar).
3. **PT-BR audível** — fala é PT-BR brasileiro, não PT-PT, não inglês com sotaque, não monotônico.
4. **Câmera no contrato** — se o prompt pediu STATIC, a câmera está estática; se pediu SUBTLE_SWAY, sway é sutil; sem motion stack.
5. **Roupa/luz consistente com board** — nada mudou entre board e clip além da animação.

Se o clip falha em qualquer um, é regen — mas só depois de identificar **qual variável** mover (Iteration Rule).

---

## Cross-references

- `references/prompts/clips.md` — template oficial do prompt Seedance para clips UGC + exemplos completos
- `references/camera-playbook.md` — vocabulário canônico de câmera (POV/distância/movimento)
- `references/speech-quality.md` — naturalidade de fala, pontuação, 8 canais de comportamento visível
- `references/nsfw-handling.md` — recovery em 3 tiers
- `references/prompt-discipline.md` — patterns cross-cutting (lock-before-generate, iteration-is-craft, etc.)
- `scripts/lint/seedance_lint.py` — pre-flight linter automatizado

---

## Source attribution

Padrões e formulações derivados de **OSideMedia/higgsfield-ai-prompt-skill v3.7.9** (MIT). Conteúdo destilado e re-frameado para UGC talking-head + Wavespeed-hosted Seedance 2.0 i2v. Soul ID, Cinema Studio, Vibe Motion, multi-character, e templates de gênero (action/horror/sci-fi/romance) foram excluídos por irrelevância ao nosso caso.
