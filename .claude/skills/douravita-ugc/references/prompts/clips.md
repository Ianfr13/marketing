# clips.md — Wavespeed Seedance 2.0 i2v prompt template (continuous v3 — 8s/1 take)

Este template produz **um clip 9:16 720p de duração D** animando a partir de 1 board frame, com a personagem entregando 1-2 linhas curtas em PT-BR com lip-sync e áudio nativo. O áudio é gerado na mesma chamada (`generate_audio: true`) — não há etapa de TTS separada. O diálogo vai inline no prompt principal; não é parâmetro separado. Movimento deve ser sutil (talking-head review), nunca cinematográfico.

> **continuous v3.1 (2026-05-19) — 8s em 1 take contínuo, SEM hard cut interno.** Cada clip é renderizado como **1 take só** de 8s onde a câmera ou o corpo da criadora transitam **suavemente** entre a pose inicial e a pose final por volta do meio do clip. Slot1 = pose inicial, slot2 = pose final, ambos vindos de `references/specs/camera-table.yaml` por `arc_role`. O ritmo macro vem dos boundaries ENTRE clips, não de cortes dentro.
>
> Histórico das versões:
> - **v1 (15s/3 cuts):** clips longos estouravam lip-sync (palavras erradas/repetidas); slot2 MACRO TRIPOD virava "foto solta no meio".
> - **v2 (8s/2 cuts com hard cut):** lip-sync OK, mas hard cut a cada 4s picotava a naturalidade da fala (smoke 2026-05-19).
> - **v3.1 (8s/1 take, atual):** sem hard cut interno; transição visual natural (câmera ou corpo). Naturalidade preservada, identidade estável.
>
> Custo igual por segundo ($0.216/s standard) — independente de quantos cuts.

> **Construção de prompt Seedance — fonte canônica:** [`references/seedance-prompt-craft.md`](../seedance-prompt-craft.md) — **MUST READ** primeiro. Cobre Intent over Precision, Identity vs Motion separation, Character Anchor Block, Continuation formula, Iteration Rule, 6-Pass Diagnostic e os 8 failure modes nomeados.

> **Fonte canônica de naturalidade da fala:** [`references/speech-quality.md`](../speech-quality.md) — **MUST READ** antes de escrever o `{dialogue_pt_br_full}` e os cortes `{dialogue_cut1/2/3}`. Cada vírgula, ponto, reticência e travessão é instrução de ritmo.

> **Tabela de slots por arc_role:** [`references/specs/camera-table.yaml`](../specs/camera-table.yaml) — define `slot1` e `slot2` (v3, 2026-05-19 — slot3 eliminado) com `{pov, distance, action, hand_allocation, emotional_beat}` para cada arc_role. **9 arc_roles canônicos** (Decisão 2): `FULL_ARC`, `HOOK`, `HOOK+SETUP`, `SETUP`, `MAIN`, `REVEAL`, `APPLY`, `APPLY+CLOSER`, `CLOSER`. Não duplicar a tabela aqui — referenciar.

> **Disciplinas cross-cutting:** [`references/prompt-discipline.md`](../prompt-discipline.md) — Lock-before-generate, Iteration-is-craft, Falsifiable Success Criteria, Closing-block-baked.

> **Pre-flight linter:** `scripts/lint/seedance_lint.py` — roda antes de toda submissão para o Wavespeed. Catch erros prevíveis em construction-time.

---

## Template

```
A 9:16 vertical UGC clip continuing from the input image. The same woman from IMAGE1, same kitchen, same lighting, face visible throughout. Solo subject. Phone-camera grain. Identity and wardrobe locked across all frames — no morphing, no drift.

She speaks in clear Brazilian Portuguese (pt-BR) with a natural São Paulo accent, articulating each word distinctly at a calm conversational pace, NOT European Portuguese. She speaks the dialogue line below exactly as written — every word in the exact order shown, no improvisation, no added filler words, no repeated words unless the repetition is literally written in the script. If a word is hard to pronounce she still says it clearly; she does not skip it, replace it, or restart the phrase: "{dialogue_pt_br_full}"

Single continuous take, 8 seconds, NO hard cut, NO scene change, NO fade — one uninterrupted shot:

Starting pose (0-{cut1_end}s): {slot1_distance} {slot1_pov}. {slot1_camera_motion}. She is {slot1_action}. {slot1_hand_allocation}. Tone: {tone}.

Natural transition (around {cut1_end}s): the framing shifts SMOOTHLY to the ending pose — either the camera pulls back / pushes in / drifts slightly, or she gradually shifts her body, gesture, or distance from the lens. NO cut, NO jump, NO fade — just a single continuous take where her movement and the camera's slight handheld drift bridge the two framings naturally. The dialogue keeps flowing through this transition without interruption.

Ending pose ({cut1_end}-{duration_s}s): {slot2_distance} {slot2_pov}. {slot2_camera_motion}. She is {slot2_action}. {slot2_hand_allocation}. Tone: {tone}.

Dialogue continuous across the take, distributed naturally across the 8 seconds: "{dialogue_pt_br_full}". The words flow as one breath — no pause forced at the transition point.

Audio pacing: {audio_opening} She speaks with energy and natural conversational fluency (around 2.5-2.8 words per second), NOT slow or arrastrada — like an animated friend, not a tired vovó. {audio_closing} Ambient audio: {ambient_audio}. No background music, no narration voiceover, no on-screen captions, no text overlay. Lip-sync precise to the spoken words.
```

### Placeholders

| Placeholder | Fonte | Notas |
|---|---|---|
| `{dialogue_pt_br_full}` | monologue writer | Fala completa do clip (1-2 linhas, **14-18 palavras p/ 8s**, distribuída nos 2 cuts). Pontuação load-bearing. |
| `{dialogue_cut1}` | derivado de `{dialogue_pt_br_full}` | Linha falada DURANTE cut 1 (≤9 palavras). Termina num ponto natural de respiração (vírgula, ponto, reticências). |
| `{dialogue_cut2}` | derivado | Linha durante cut 2 (≤9 palavras). Soma cut1+cut2 = `{dialogue_pt_br_full}` palavra por palavra. |
| `{cut1_end}` | calculado | `round(duration_s/2, 0.5)`. Timestamp em segundos. |
| `{duration_s}` | `calculate_pipeline()` | Duração total do clip (5..15s, **default 8s** v3). |
| `{slot1_distance}` `{slot2_distance}` | `camera-table.yaml.arc_roles[arc_role].slotN.distance` | Uma das 7 distâncias em SCREAMING_SNAKE_CASE — ex: `TIGHT_CLOSE_UP`, `MEDIUM`, `THREE_QUARTER`. **Underscore obrigatório** — bate com `vocabulary.distances`. |
| `{slot1_pov}` `{slot2_pov}` | `camera-table.yaml.arc_roles[arc_role].slotN.pov` | `SELFIE` ou `TRIPOD`. |
| `{slot1_camera_motion}` `{slot2_camera_motion}` | `camera-table.yaml.camera_motion_by_pov[slotN_pov]` | Derivado determinístico do POV. SELFIE → `slight natural handheld micro-shake from her grip, breathing wobble only, no panning, no zoom`. TRIPOD → `locked-off on tripod, camera position fully static (no pan, no zoom, no shake, no drift), but the subject and her hands continue to move naturally inside the frame...` (versão v3 separa câmera fixa de sujeito vivo). |
| `{slot1_action}` `{slot2_action}` | `camera-table.yaml.arc_roles[arc_role].slotN.action` | O que ela faz fisicamente no cut. |
| `{slot1_hand_allocation}` `{slot2_hand_allocation}` | `camera-table.yaml.arc_roles[arc_role].slotN.hand_allocation` | Onde cada mão está (`right hand on pote, left arm off-frame holding phone`). |
| `{tone}` | derivado de `camera-table.yaml.arc_roles[arc_role].slot2.emotional_beat` (slot2 = beat de fechamento) | `warm`, `confiding`, `pleasantly surprised`, `quietly satisfied`, `gently inviting`. Mesmo tone nos 2 cuts (continuidade emocional). |
| `{ambient_audio}` | clip writer | `soft kitchen ambience, faint refrigerator hum`, `quiet room tone, distant birdsong through window`, `room tone only`. |

---

## Cadência interna (clip_mode: cadenced v2 — 2 cuts)

Cada clip materializa **2 cuts** com 1 `Hard cut to.` literal entre eles. Os slots vêm de `camera-table.yaml` por `arc_role` — cada arc_role define a cadência POV+distância de slot1 e slot2 (ex.: HOOK = TIGHT_CLOSE_UP SELFIE → MEDIUM_WIDE SELFIE; FULL_ARC = TIGHT_CLOSE_UP SELFIE → THREE_QUARTER SELFIE; MAIN = TRIPOD MEDIUM → SELFIE THREE_QUARTER).

**Por que 2 cuts e não 3 (v1):** smoke 2026-05-19 mostrou que clips de 15s com 3 cuts (cada cut ~5s) tinham dois problemas:
1. O slot2 do meio quase sempre era MACRO TRIPOD solo no produto — o Seedance interpretava como "still photo" estática, parecendo foto colada no meio do vídeo.
2. Em 15s de fala (~25 palavras), o Seedance estourava o budget de lip-sync e improvisava — repetindo palavras, substituindo termos difíceis (nome do produto), ou cortando sílabas.

Em 8s com 2 cuts (cada cut ~4s, ~7-9 palavras), o lip-sync respira, identity drift cai (menos frames pra morfar) e o ritmo continua punchy de UGC. Custo total não muda — Wavespeed cobra por segundo, não por chamada.

**Estrutura temporal:**

- Cut 1: `0 .. duration_s/2`
- Cut 2: `duration_s/2 .. duration_s`

Arredondar timestamps a 0.5s. Ex.: clip 8s → `cut1_end=4.0`. Clip 10s → `cut1_end=5.0`. Clip 6s → `cut1_end=3.0`.

**Marcador `Hard cut to.`:** literal, com ponto final, ao final de cut 1. **Nunca** depois do cut 2 (último corte não tem hard-cut subsequente — o clip simplesmente termina).

**Distribuição do diálogo:** PT-BR contínuo atravessa os 2 cuts. A fala **não para** no hard cut — apenas o ângulo muda. Cada `{dialogue_cutN}` é o pedaço falado **durante** aquele cut. Soma textual = `{dialogue_pt_br_full}` palavra-por-palavra (sem improvisação ou síntese de palavras-ponte). O monologue writer deve cortar `dialogue_cut1` num ponto de respiração natural (vírgula, ponto, reticências) — não no meio de uma palavra ou preposição solta.

**Repetir `{tone}` nos 2 cuts** é load-bearing — sinaliza ao Seedance que apesar do corte visual, o registro emocional não muda. Sem isso, o modelo às vezes "reseta" a expressão no novo ângulo.

---

## PT-BR anchor

A frase âncora antes do diálogo é **load-bearing** pra qualidade do áudio sintetizado pelo Seedance. Smoke test real (2026-05-18) mostrou que `She speaks in Portuguese: "..."` genérico produzia áudio bugado / sotaque ambíguo. Versão atual reforça cinco eixos críticos (ver `references/speech-quality.md` pro playbook completo):

- **Dialeto explícito**: `Brazilian Portuguese (pt-BR)` + `natural São Paulo accent` — evita sotaque português europeu, default por mais dados de treino.
- **Anti-mumbling**: `articulating each word distinctly` — força articulação clara, evita sussurro / engolir sílabas.
- **Pace**: `at a calm conversational pace` — evita fala rápida (>2.3 pal/seg), que quebra lip-sync e soa nervosa.
- **Negação explícita**: `NOT European Portuguese` — guardrail final, ajuda o classificador interno a desambiguar.
- **Literalidade do script (v3, 2026-05-19)**: `exactly as written ... no improvisation, no added filler words, no repeated words unless the repetition is literally written in the script. If a word is hard to pronounce she still says it clearly; she does not skip it, replace it, or restart the phrase` — corrige falha observada no smoke 2026-05-19 onde o Seedance repetia palavras ou substituía termos difíceis (nome do produto, acentuação) por filler. O modelo tem tendência a "consertar" hesitações inventando — instrução literal contraria isso.

Não normalizar essa frase âncora sem rodar A/B novo. Mudanças aqui afetam sotaque + cadência de todo o batch.

**Sintaxe do diálogo:** aspas duplas em volta de `{dialogue_pt_br_full}` no anchor block, **e** aspas duplas em cada `{dialogue_cutN}` no respectivo cut. Seedance usa aspas como delimitador de síntese — manter ambos os locais.

---

## Pontuação e ritmo

O Seedance interpreta pontuação como instrução direta para a voz. Cada símbolo dispara um comportamento prosódico diferente. **Fonte canônica e completa: [`references/speech-quality.md`](../speech-quality.md) §Elemento 1 — Ritmo e Fragmentação.** Resumo operacional:

| Símbolo | Instrução ao Seedance | Quando usar |
|---|---|---|
| Vírgula (,) | Pausa muito curta, fluxo continua | Dentro de uma ideia contínua, listagem rápida |
| Ponto final (.) | Pausa média, voz baixa no fim | Fim de ideia, criar duas batidas distintas |
| Reticências (...) | Pausa longa, voz suspende | Hesitação, emoção contida, antes de revelação |
| Travessão (—) | Corte abrupto, inflexão de revelação | Antes de algo importante; cria virada |
| Exclamação (!) | Ênfase, volume sobe | Máx 1-2 por board ou perde o efeito |
| Interrogação (?) | Inflexão ascendente final | Perguntas retóricas, criar conexão com viewer |
| Dois-pontos (:) | Pausa de expectativa | Antes de revelar algo importante |

### Distribuição de pontuação entre cuts

Em cadenced, escolher onde colocar travessões/reticências importa: pausa pesada **no boundary** entre cut 1 e cut 2 amplifica o hard cut visual. Ex.: `cut1: "Depois de três semanas..."` + `cut2: "a disposição voltou."` — as reticências fazem a voz suspender exatamente no hard cut visual, criando reveal de duplo eixo (corte + suspensão prosódica).

Não distribuir pontuação forte (travessão/reticências) DENTRO de um cut sem necessidade — o cut já é curto (≤4s).

### Fragmentação intencional

Frases curtas isoladas em pontos finais viram ênfase. Em cadenced isso pareia naturalmente com a estrutura de 2 batidas:

```
FRAGMENTADO (parece fala real, casa com 2 cuts):
cut1: "Depois de uns 20 dias — fui caminhar."
cut2: "Não senti fadiga, sem parar."
```

"Não senti fadiga." carrega muito mais peso isolado no cut 2 do que dentro de uma frase longa. Ver `speech-quality.md` §Fragmentação intencional.

---

## Continuidade entre clips (v3 — respiração + sequência semântica)

Clips em sequência (board K → board K+1) devem **encadear semanticamente** com respiração natural entre eles. A frase do clip K **termina inteira** (palavra completa, não cortada) com uma pequena respiração natural depois, e o clip K+1 **começa com respiração** antes da próxima frase, que é a sequência semântica da fala anterior.

**Mudança em relação à v1 (15s/3 cuts):** a regra antiga forçava o clip K a terminar mid-thought (mid-frase) e o K+1 a começar mid-thought. Na prática o Seedance cortava a última sílaba do clip K e engolia a primeira sílaba do K+1 — palavra cortada na junção. Em v3 (8s/2 cuts) trocamos pra **respiração + sequência**, e o template já carrega `Audio pacing: she begins ... with a brief natural intake of breath ... and finishes the final word completely with a short natural breath afterwards` em todo clip.

**Hard rules:**

- A última palavra do clip K (cut 2) termina **completa**, sem sílaba cortada. Seguida de pequena respiração natural antes do clip terminar.
- O clip K+1 cut 1 começa com pequena respiração natural antes da primeira palavra.
- A continuidade vive na **semântica** da fala — clip K+1 é a sequência natural do clip K, não recomeço de ideia nova com "Aí," "Então," "Olha," "Sabe," como início isolado.
- Dentro de cada clip a fala é contínua entre cut 1 e cut 2 (o hard cut visual não pausa o áudio).

**Exemplo de boa continuidade (clip K → K+1):**

```
Clip K dialogue_pt_br_full: "Eu não conseguia mais carregar as sacolas do mercado."
Clip K+1 dialogue_pt_br_full: "Foi quando uma amiga me falou desse aqui."
```

Frases inteiras, cada uma com fim e respiração própria. A continuidade é semântica — clip K+1 desenrola naturalmente o que K montou. Visualmente o ângulo muda; o áudio respira no boundary.

**Anti-pattern (regra v1 antiga):**

```
Clip K dialogue_pt_br_full: "... eu não conseguia mais carregar as sacolas do mercado, e foi quando"
Clip K+1 dialogue_pt_br_full: "uma amiga falou desse aqui. Comecei a tomar..."
```

O Seedance ia cortar "quando" pela metade no fim do clip K e engolir o "u" inicial de "uma" no K+1. Palavra cortada na junção.

**Anti-pattern (recomeço artificial):**

```
Clip K dialogue_pt_br_full: "... era assim todo dia."
Clip K+1 dialogue_pt_br_full: "Aí uma amiga falou desse aqui."
```

"Aí" isolado no início soa como fade-out + recomeço, mata o fluxo UGC. A sequência semântica continua, mas sem expression-marker isolado que reseta a respiração.

---

## Regras obrigatórias

- **`clip_mode: cadenced` sempre.** Não escrever prompts sem os 2 cuts + 1 `Hard cut to.` literal entre cut1→cut2.
- **Slots vêm de `camera-table.yaml`** por arc_role. Não inventar combinação POV+distância — referenciar a tabela.
- **Marcador literal `Hard cut to.`** (com ponto final, capitalizado exatamente assim) só entre cut 1 → cut 2. **Nunca** depois do cut 2.
- **Duração total da fala ≤ ~80% da duração do clip** (lip-sync degrada acima disso). 8s clip → ≤18 palavras totais. Excesso faz o Seedance improvisar/repetir palavras.
- **`{tone}` repetido nos 2 cuts.** Mesma palavra, mesmo registro emocional em todos.
- **POV+distância cada slot bate com `camera-table.yaml`** — não improvisar.
- **`{slotN_camera_motion}` casa com `{slotN_pov}`** — SELFIE → handheld micro-shake; TRIPOD → locked-off com motion do sujeito. Nunca cruzar.
- Personagem permanece em frame, rosto majoritariamente visível durante toda a fala (lip-sync precisa do rosto).
- Sem música de fundo. Seedance pode adicionar SFX ambiente, mas zero música — quebra o tom conversacional/orgânico de UGC.
- Sem narrador off-screen — quem fala é a personagem visível.
- Sem captions / legendas / texto sobreposto gerado pelo Seedance (legendas SRT são geradas downstream na etapa 9, sobrepostas no ffmpeg).
- Pontuação dentro de `{dialogue_pt_br_full}` é **load-bearing** — não normalizar, não remover travessões/reticências.
- **Sem CAPS dentro do diálogo** — não criam ênfase no Seedance e podem quebrar lip-sync; ênfase é via posição (fim de frase / após pausa) e pontuação.

---

## Vocabulário de câmera — os 3 eixos

> **Fonte canônica:** [`references/camera-playbook.md`](../camera-playbook.md) e [`references/specs/camera-table.yaml`](../specs/camera-table.yaml) — **MUST READ** antes de escrever qualquer prompt de clip. Esta seção é o resumo operacional.

O clip materializa os **3 eixos** distribuídos nos 2 slots cadenced (v3):

1. **POV** (SELFIE/TRIPOD) — definido por slot na `camera-table.yaml`. Cadências canônicas: HOOK = SELFIE→SELFIE; FULL_ARC = SELFIE→SELFIE; HOOK+SETUP = SELFIE→TRIPOD; MAIN = TRIPOD→SELFIE; APPLY = TRIPOD→TRIPOD; CLOSER = SELFIE→SELFIE.
2. **Distância** (7 níveis, 3 bands TIGHT/MID/WIDE) — varia **entre os 2 slots dentro do clip** quando o arc_role pede; a regra de cobertura agora é **por sequência**, agregando slot1+slot2 de todos boards (ver `camera_table.validate_band_coverage`).
3. **Movimento de câmera** — derivado direto do POV de cada slot. Binário: SELFIE → SUBTLE_SWAY; TRIPOD → STATIC (câmera fixa, sujeito anima).

### Strings literais por POV

- **STATIC** (obrigatório em todo cut TRIPOD): `locked-off on tripod, completely static, frozen frame, zero camera movement of any kind, no shake, no drift, no breathing wobble`.
- **SUBTLE_SWAY** (default em todo cut SELFIE): `slight natural handheld micro-shake from her grip, breathing wobble only, no panning, no zoom`.

**MACRO_CUT** e **SLOW_PUSH** estão deprecated como motions nomeados — em cadenced, MACRO é um slot de distância (`MACRO TRIPOD`), não um motion. SLOW_PUSH é incompatível com hard cuts (pede continuidade) — não usar em cadenced v1.

> Anti-pattern crítico: palavras como `handheld`, `natural movement`, `slight shake` num cut **TRIPOD** fazem a câmera tremer — quebra a credibilidade. Em TRIPOD, usar SEMPRE a string literal de STATIC. Ver `camera-playbook.md` §Erro 3.

---

## Self-repair before submit — checklist 60-90s

Antes de submeter qualquer prompt ao Wavespeed, roda:

1. **Modo cadenced confirmado?** Template tem `Cut 1` e `Cut 2` explícitos com timestamps?
2. **Marcador `Hard cut to.` presente** entre cut1→cut2? (E **ausente** depois do cut 2?)
3. **POV+distância de cada slot bate com `camera-table.yaml`** para o `arc_role` declarado?
4. **`{slotN_camera_motion}` casa com `{slotN_pov}`** — SELFIE pareado com SUBTLE_SWAY literal, TRIPOD pareado com STATIC literal? Sem cruzar?
5. **Diálogo distribuído proporcionalmente** entre os 2 cuts? Cada cut entre 4-9 palavras, sem cut vazio?
6. **`{dialogue_pt_br_full}` no anchor PT-BR** + **`{dialogue_cutN}` repetido dentro de cada cut**, todos entre aspas duplas? `cut1+cut2 == dialogue_pt_br_full` palavra por palavra?
7. **`{tone}` igual nos 2 cuts** (não muda mid-clip)?
8. **Pontuação intencional** (vírgula/ponto/reticências/travessão), posicionada para amplificar o boundary entre cut1 e cut2 quando faz sentido?
9. **Identity Block e Motion Block separados?** Sem repetir features de face/idade nos slots.
10. **Total da fala ≤ ~2.3 palavras/seg da duração do clip?** (8s → ≤18 palavras.)
11. **Audio pacing block presente?** A frase `Audio pacing: she begins ... brief natural intake of breath ... finishes the final word completely ...` está no closing block? Sem isso o Seedance pode cortar sílabas no boundary entre clips.
12. **Anti-slop scrubbado** (epic / stunning / cinematic / dramatic / dynamic / mesmerizing)?
13. **Closing block negativo presente** (`No background music, no narration voiceover, no on-screen captions, no text overlay`)?
14. **Anatomia genérica + registro neutro** (cardigan modesto, sem qualificadores sensuais)?
15. **Invariantes físicos nomeados** quando há objetos adjacentes?

**Automatizado:** `python3 scripts/lint/seedance_lint.py "<prompt>"` — exit 0 PASS, 1 FAIL. Use `--strict` para falhar também em WARN. Use `--json` para integração com `steps/06_clips.py`.

---

## NSFW retry tiers

Wavespeed Seedance sinaliza moderação via `data.status == "failed"` com `data.error` contendo termos de moderação (exato a confirmar empiricamente).

- **Tier 1:** anexar qualificador safe ao final do prompt: `Calm, restrained, professional tone throughout. Conservative phrasing and gestures, modest framing.` Re-submeter.
- **Tier 2:** regenerar o board fonte usando `boards.md` tier 2 (`{slot1_action}` simplificada para `holding the product calmly`), depois re-submeter o clip com o novo board.
- **Tier 3:** falhar o pipeline, logar em `state.nsfw_log` com `{phase: "clips", clip_id, tier: 3, error}` e marcar para revisão manual. Não regenerar a personagem aqui — Seedance não rejeita identidade, só conteúdo do clip.

Refund automático no Wavespeed Seedance: **UNKNOWN** — assumir que não é refundado e contar o retry no budget guard.

---

## API params (lembrete — `scripts/api/wavespeed.py`)

```
model:          bytedance/seedance-2.0/image-to-video
image:          {board_url}                # URL pública do board frame
prompt:         <template renderizado acima, com 3 cuts cadenced>
duration:       {duration_s}               # 5..15, vem de calculate_pipeline()
aspect_ratio:   "9:16"
resolution:     "720p"
generate_audio: true
```

Alternativa: `bytedance/seedance-2.0-fast/image-to-video` é ~17% mais barato (~$2.70 vs ~$3.24 por clip 15s 720p, custos atualizados 2026-05-18). Qualidade aparente similar — vale rodar pares lado-a-lado em mock/QA antes de commitar em batches grandes.

Notas operacionais:
- Output URL TTL UNKNOWN — tratar como <24h e baixar imediatamente após `status == "completed"`.
- Áudio vem dentro do `.mp4` (single track). Whisper na etapa 9 extrai SRT.
- Concurrency: máx 8 jobs simultâneos com `WAVESPEED_KEY` tier Silver. Bronze é insuficiente.

---

## Anti-patterns

- Sem whisper / sussurro — lip-sync precisa de articulação clara. Tom warm, voz normal de conversa.
- Sem narrador off-screen — quem fala tem que ser a personagem visível no frame. Modelo às vezes entrega voz sobre a imagem se o prompt não for explícito.
- Sem português de Portugal (PT-PT) — sempre declarar `Brazilian Portuguese (pt-BR)` + `São Paulo accent` + `NOT European Portuguese`.
- Sem fala rápida (>3 palavras/segundo). Densidade calibrada: ~2.3 palavras/seg em PT-BR conversacional.
- Sem movimento de câmera dramático (drone, dolly amplo, whip pan). Tom é review caseiro — câmera é o celular, não o set.
- Sem normalizar pontuação do `dialogue_pt_br_full` — vírgula, ponto, reticências e travessão são instruções, não decoração.
- Sem CAPS dentro do diálogo — não criam ênfase no Seedance e podem quebrar lip-sync.
- **Sem motion stack dentro de um cut** — um movimento dominante por cut (STATIC ou SUBTLE_SWAY). Combinar `handheld + push-in` ou `static + slight drift` quebra F7.

### Anti-patterns específicos de cadenced (v1)

- **"handheld" ou "shake" num cut TRIPOD** quebra credibilidade. Sempre usar a string literal de STATIC. Caso clássico: copy-pasta de motion entre slots sem checar POV do slot.
- **POV mudando entre cuts SEM o marcador literal `Hard cut to.`** — cria zoom suave editorial, mata o tom UGC. O marcador é instrução dura ao Seedance; sem ele, o modelo interpola.
- **Distribuir dialogue desproporcional** (Cut 1 = 80% do texto, Cut 2 e 3 quase vazios) — viewer percebe "ela parou de falar". Distribuir natural: cada cut com peso textual proporcional à sua duração, e a fala atravessando o boundary visual.

---

## Anti-slop & failure modes F1-F7

Sete failure modes nomeados de `seedance-prompt-craft.md` § FAILURE-MODES, em formato operacional PT-BR. Quando um clip volta com sintoma reconhecível, encontre o nome aqui e aplique o counter — não regenere o mesmo prompt esperando resultado diferente.

### F1. Identity drift (mid-clip morph)

**Sintoma.** O rosto da personagem muda entre cuts — feições derivam, idade aparenta diferente, expressão deforma na transição de slot.

**Counter.** Identity Block e Motion Block separados (ver `seedance-prompt-craft.md` § Identity vs Motion). Identity Block referencia IMAGE1 verbatim; **não** re-descreve features dentro dos slots. Em cadenced, o risco aumenta nas fronteiras de cut — manter `same woman from IMAGE1, same kitchen, same lighting, face visible throughout` no anchor block é load-bearing.

### F2. Motion-stack ilegível

**Sintoma.** Câmera com múltiplos movimentos empilhados num cut (handheld + push-in + pan) produz resultado ilegível.

**Counter.** **Um movimento dominante por cut.** Vocabulário binário: STATIC (TRIPOD) ou SUBTLE_SWAY (SELFIE). Nunca combinar dentro de um cut. Entre cuts a câmera muda via hard cut, não via motion stack.

### F3. Element invention (prop inventado em local errado)

**Sintoma.** Prompt pede algo que não está no board (ela "pega o frasco da mesa"), e o Seedance inventa o frasco numa posição que contradiz a geometria.

**Counter.** Declarar ausência explicitamente: `The bottle is not visible in the input frame; it enters the shot when she lifts her hand from below the frame.` Para UGC, **preferir manter o prop visível no board** (mãos na garrafa desde frame 1).

### F4. Adjacent-object physics violation

**Sintoma.** Objeto adjacente ao prop alvo se move junto sem razão — a tampa da garrafa voa quando ela pega a garrafa.

**Counter.** Nomear o invariante físico: `The other capsules stay still in the bottle; only the one in her right palm moves.`

### F5. Spatial-awareness collapse

**Sintoma.** Em talking-head: ela "se vira para a janela" mas a janela aparece do lado errado.

**Counter UGC.** Em talking-head review evite descrever movimento espacial complexo. Mantenha pose contida, descreva gesto pelo ponto de contato.

### F6. NSFW false-positive (Seedance)

**Sintoma.** Prompt sem conteúdo NSFW volta rejeitado.

**Counter.** Generalizar anatomia (`her bare shoulders` → `her shoulders`); substituir registro sensual (`sultry` → `composed`); trocar `tight-fitting` por `fitted`. Detalhes completos em `references/nsfw-handling.md`.

### F7. Frame-level review é obrigatório

**Sintoma.** Clip passa no playback normal mas tem 1 quadro ruim — mão flickered, rosto deformado — que mata o cut. Em cadenced, os boundaries de hard cut são pontos quentes de F7.

**Counter.** Tratar todo clip Seedance como **untrusted** até scrub frame-by-frame. Orçar 30-60s de scrub por 10s de clip, com atenção extra aos 0.5s ao redor de cada `Hard cut to.`.

---

## Exemplo completo cadenced — FULL_ARC 8s (v3)

`arc_role`: FULL_ARC
`duration_s`: 8
`cut1_end`: 4.0
`{tone}`: pleasantly surprised
`{dialogue_pt_br_full}`: `"Minha filha — isso aqui mudou minha vida depois dos 65."`
`{dialogue_cut1}`: `"Minha filha — isso aqui"`
`{dialogue_cut2}`: `"mudou minha vida depois dos 65."`

Slots (de `camera-table.yaml.arc_roles.FULL_ARC`):
- slot1: SELFIE / TIGHT_CLOSE_UP
- slot2: SELFIE / THREE_QUARTER

```
A 9:16 vertical UGC clip continuing from the input image. The same woman from IMAGE1, same kitchen, same lighting, face visible throughout. Solo subject. Phone-camera grain. Identity and wardrobe locked across all frames — no morphing, no drift.

She speaks in clear Brazilian Portuguese (pt-BR) with a natural São Paulo accent, articulating each word distinctly at a calm conversational pace, NOT European Portuguese. She speaks the dialogue line below exactly as written — every word in the exact order shown, no improvisation, no added filler words, no repeated words unless the repetition is literally written in the script. If a word is hard to pronounce she still says it clearly; she does not skip it, replace it, or restart the phrase: "Minha filha — isso aqui mudou minha vida depois dos 65."

Camera cadence — 2 cortes com 1 hard cut interno:

Cut 1 (0-4.0s) — TIGHT_CLOSE_UP SELFIE: slight natural handheld micro-shake from her grip, breathing wobble only, no panning, no zoom. She leans toward the lens, eyebrows lifting on "Minha filha", right hand gripping the DouraVita pote near her cheek, the corner of her mouth pulling into the beginning of a grin. Left hand off-frame holding the phone; right hand holds product near cheek/face. Dialogue line: "Minha filha — isso aqui". Tone: pleasantly surprised. Hard cut to.

Cut 2 (4.0-8.0s) — THREE_QUARTER SELFIE: slight natural handheld micro-shake from her grip, breathing wobble only, no panning, no zoom. Waist-up framing reveals her navy cardigan and the kitchen behind her, right arm extending the pote toward the lens in a warm invitation gesture, head tilting right with an open grin landing on direct eye contact. Left hand off-frame holding the phone; right hand extends product toward camera. Dialogue line: "mudou minha vida depois dos 65." Tone: pleasantly surprised.

Audio pacing: she begins the clip with a brief natural intake of breath before the first word, and finishes the final word completely with a short natural breath afterwards before the clip ends — never cut mid-syllable, never trim the last consonant. Ambient audio: soft kitchen ambience, faint refrigerator hum. No background music, no narration voiceover, no on-screen captions, no text overlay. Lip-sync precise to the spoken words.
```

Observações:
- Travessão depois de "filha" no cut 1 → inflexão de revelação no início.
- Boundary entre cut1 e cut2 cai naturalmente entre "isso aqui" e "mudou minha vida" — pausa de respiração natural ali, amplificando o hard cut visual.
- POV cadence SELFIE→SELFIE (FULL_ARC v3) mantém intimidade contínua — sem o MACRO TRIPOD do meio que travava como foto.
- Distâncias TIGHT_CLOSE_UP + THREE_QUARTER cobrem TIGHT + WIDE bands no clip.
- Tone `pleasantly surprised` repetido nos 2 cuts mantém o registro emocional estável apesar do corte visual.
- Distâncias em SCREAMING_SNAKE_CASE (underscore) — bate literal com `camera-table.yaml.vocabulary.distances`.
