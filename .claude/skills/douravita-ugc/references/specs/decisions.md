# Decisions — Vocab, processo, gates

> Decisões canônicas que fecham os gaps e conflitos identificados na auditoria
> da migração Higgsfield → Lumalabs + Wavespeed. Implementação (`skill.py`,
> `steps/*.py`, `api/*.py`) e documentação derivam **daqui** — se um doc
> conflitar com este arquivo, este arquivo ganha e o doc precisa de patch.
>
> Companion file: `references/specs/contracts.md` (assinaturas + payloads das
> funções públicas do pipeline). Coordene mudanças entre os dois.

---

## Sumário de decisões

| # | Decisão | Gap fechado |
|---|---|---|
| 1 | Arc role canonical vocabulary (atoms) | GAP 5 |
| 2 | `assign_arc_roles(N)` é determinístico, vive no orquestrador | GAP 10 |
| 3 | Glossário Board / Frame / Clip / Cut / Slot / Sheet | GAP 8 + Conflict 1 |
| 4 | Handoff monólogo → clip prompt (payload + função) | Process Gap E |
| 5 | `validate_monologue()` — 6 critérios objetivos | GAP 11 |
| 6 | URL TTL chaining — catbox.moe como host estável | GAP 9 |
| 7 | Calibration budget recalc | GAP 12 |
| 8 | 3-slot deprecated em definitivo | Conflict 1 |
| 9 | Word density 20-30 palavras/clip aceito como feature | Conflict 2 |
| 10 | `PipelineState` schema canônico | gap analise |
| 11 | "Severe drift" threshold = `K ≤ floor(N/3)` | gap analise |

---

## Decisão 1 — Arc role canonical vocabulary

### Contexto

Três dialetos coexistem hoje:

- **Narrative-stage** (em `source/processo_escrita_monologo.md` e
  `references/monologue-writing.md`): `HOOK / PROBLEMA / SOLUÇÃO / PROVA /
  CTA`. Cinco estágios narrativos.
- **Composite-enum** (em `README.md`, `boards-calibration.md`,
  `references/prompts/monologue.md`): valores compostos como
  `HOOK+SETUP`, `APPLY+CLOSER`, mais átomos `FULL_ARC / CLOSER / HOOK /
  MAIN / REVEAL / APPLY`.
- **Code atoms** (em `orchestrator-spec.md::calculate_pipeline()`):
  `HOOK, SETUP, MAIN, REVEAL, APPLY, CLOSER, FULL_ARC`.

### Decisão

**O código manda. Atoms são canônicos. Narrative-stage é apenas vocabulário
explicativo em docs longos — sempre referenciar o atom equivalente.**

### Tabela canônica de atoms

| Atom | Descrição (1 linha) |
|---|---|
| `HOOK` | Gancho emocional / identificação imediata nos primeiros segundos do vídeo. |
| `SETUP` | Estabelece o problema/contexto com que o target se identifica (dor, fase de vida). |
| `MAIN` | Beat explicativo/narrativo — descoberta, rotina, contexto adicional. Cap de tempo do meio do vídeo. |
| `REVEAL` | Virada — o resultado inesperado, o momento de mudança percebida. |
| `APPLY` | Cena concreta do dia-a-dia onde o resultado se manifesta (caminhada, exame, gesto). |
| `CLOSER` | Convite suave/CTA com responsabilidade ("conversa com seu médico"). |
| `FULL_ARC` | (Apenas N=1) Comprime hook → setup → main → reveal → apply → closer em 20-30 palavras. |

> **Composite values** (`HOOK+SETUP`, `APPLY+CLOSER`) são **shortcuts
> legitimos** quando N=2 e a estrutura precisa empacotar 2 atoms num
> board só. Manter no enum mas considerá-los açúcar sintático em cima dos
> atoms — `HOOK+SETUP` ≡ um board que cobre os dois atoms na mesma
> dialogue chunk.

### N → arc_roles[] (cópia direta de `calculate_pipeline()`)

Fonte: `references/orchestrator-spec.md` linhas 377-391. Reproduzido aqui
para fácil referência — se o código mudar, este bloco precisa de patch.

| N | `arc_roles[]` |
|---|---|
| 1 | `["FULL_ARC"]` |
| 2 | `["HOOK+SETUP", "APPLY+CLOSER"]` |
| 3 | `["HOOK", "MAIN", "CLOSER"]` |
| 4 | `["HOOK", "REVEAL", "APPLY", "CLOSER"]` |
| 5+ | `["HOOK"] + ["MAIN"]×(N-2) + ["CLOSER"]`, com o `MAIN` do meio (índice `len(middle)//2`) substituído por `"REVEAL"` se `len(middle) ≥ 2` |

> Implementação atual cobre 5 schemas (N=1, 2, 3, 4, ≥5). Verificada na
> spec linha 361-392.

### Narrative-stage → atom translation

Tabela para quem está lendo `processo_escrita_monologo.md` (que usa o
vocabulário narrativo antigo) e precisa mapear pro atom dialect:

| Narrative stage (docs) | Atom equivalente (code) |
|---|---|
| HOOK | `HOOK` |
| PROBLEMA | `SETUP` (ou `HOOK+SETUP` quando N=2 condensa os dois) |
| SOLUÇÃO | `MAIN` (descoberta + rotina) |
| PROVA | `REVEAL` (virada/resultado) + `APPLY` (cena concreta) |
| CTA | `CLOSER` |

### Hard rule

- **Código (`steps/*.py`, schemas JSON, prompts enviados a API)**: usa
  atoms. Sem exceção.
- **Docs prosa explicativa**: pode usar narrative-stage mas **deve
  referenciar o atom equivalente** na primeira menção (ex.: "PROBLEMA
  (atom `SETUP`)").
- **LLM monologue writer** recebe atoms via `{arc_roles}` no prompt e
  devolve `arc_role: "<atom>"` exato no JSON output. Validador rejeita
  qualquer string fora do enum de atoms.

---

## Decisão 2 — `assign_arc_roles(N)` é determinístico

### Contexto

Quem decide o mapping N → arc_roles? LLM? Usuário? Código?

### Decisão

**Orquestrador. Determinístico. Sem input do LLM.**

A função `calculate_pipeline(duration_seconds) -> (n, durations, arc_roles)`
em `orchestrator-spec.md` (linhas 361-392) é a **única autoridade**. Roda
em CPU local, sem chamada de API, sem stochasticity.

### Fluxo

1. Usuário passa `--duration D` (ex.: 30, 60, 120, 220).
2. `calculate_pipeline(D)` → `n=floor(D/15)` (com ajuste pro último clip),
   `durations=[15]×(n-1)+[remainder]`, `arc_roles=[...]` per tabela acima.
   Ex.: D=60 → `n=4, durations=[15,15,15,15], arc_roles=["HOOK","REVEAL","APPLY","CLOSER"]`.
   Ex.: D=220 → `n=15, durations=[15]×14+[10]`.
3. Orquestrador injeta `arc_roles` no prompt do monologue writer LLM como
   array fixo na ordem dos boards.
4. LLM escreve **1 dialogue chunk por arc_role**, na ordem recebida, sem
   alterar a sequência.
5. Validador (`validate_monologue`) confere que `arc_role` de cada chunk
   bate exatamente com `arc_roles[board_id-1]`.

### Implicações

- LLM **não pode** "decidir" que prefere `HOOK / SETUP / SETUP / MAIN ...`
  — recebe o array e cumpre.
- Override manual via env var não está previsto. Se quiser estrutura
  customizada, criar variante de `calculate_pipeline` ou patchar a função.
- Testes unitários: snapshot test em cima de `calculate_pipeline` para
  N ∈ {1, 2, 3, 4, 5, 8, 15, 30}.

---

## Decisão 3 — Glossário Board / Frame / Clip / Cut / Slot / Sheet

### Contexto

Termos sobrepostos espalhados pelos docs. Confusão acumulada da era
Higgsfield (canvas 16:9 com 3 slots) sobrevivendo na era Luma+Wavespeed
(frames 9:16 únicos).

### Decisão — glossário canônico

| Termo | Definição canônica | Status |
|---|---|---|
| **Board** | 1 PNG **9:16**, gerado pelo Luma `uni-1-max`, input do campo `image` de exatamente 1 clip Seedance. | **ATIVO** — usar em code, prompts, docs novos. |
| **Frame** | Sinônimo de Board. Aceitar em prosa de docs; preferir "board" em código e prompts. | **ATIVO** — sinônimo permitido. |
| **Clip** | 1 MP4 de até 15s, com áudio sincronizado, output do Wavespeed Seedance 2.0 i2v. | **ATIVO** — usar em code, prompts, docs. |
| **Cut** | Hard cut **interno** dentro de um clip (era Higgsfield + Seedance 1.x). | **DEPRECATED** — não usar em prompts novos; ver Decisão 9. |
| **Slot** | Subdivisão 9:16 dentro de um canvas 16:9 board (era 3-slot). | **DEPRECATED** — remover de prompts e validação. |
| **Sheet** | Canvas 16:9 contendo múltiplos slots (era 3-slot). | **DEPRECATED** — não há mais canvas composto. |

### Hard rules

- **1 Board = 1 PNG 9:16 = 1 Clip Seedance.** Razão N=N. Sem composição
  interna de slots.
- **Dentro de um clip de 15s**: default é **1 take contínuo**, sem hard
  cut interno. Justificativa: lip-sync do Seedance degrada em cima de
  cortes mid-clip, e o look UGC autêntico (review de avó no IG) é take
  contínuo com micro-pausas (sip, olhada pro produto), não vídeo editado
  com 3 cortes.
- **Marcador "Hard cut to."** vira **opcional/avançado** — usar só
  quando se quiser explicitamente um corte abrupto dentro do clip (raro;
  default off).

### Onde os termos deprecated ainda aparecem

Os arquivos abaixo ainda referenciam slot/cut/sheet e precisam de patch
(ver lista no final, Decisão 8):

- `references/boards-calibration.md` — todo o texto sobre 3 slots,
  TIGHT/MID/WIDE band coverage **interno por slot**, hand allocation por
  POV de slot.
- `references/clips-calibration.md` — "três cortes" (Cut 1/2/3),
  evolução de expressão entre cortes, marcador "Hard cut to.".
- `references/monologue-writing.md` — exemplo com Slot 1/Slot 2/Slot 3
  dentro de um board.
- `source/exemplos_abertura_referencias.md` — 3-slot ainda no exemplo.
- `references/pipeline-overview.md` — menção ao canvas 16:9.

### Migração de vocabulário em prompts

Trechos antigos do tipo:

> "Slot 1 — TIGHT CLOSE-UP: ... Slot 2 — MEDIUM: ... Slot 3 — WIDE: ..."

passam a ser **vocabulário para o board único**, não três zonas dentro
de uma imagem. Ou seja:

- Board K usa **um** framing (TIGHT, MID ou WIDE) por vez.
- Variação de framing acontece **entre boards** (board 1 TIGHT, board 2
  MID, board 3 WIDE), não dentro de um board.
- Band coverage continua sendo uma regra **da sequência de N boards**:
  pelo menos 1 TIGHT, 1 MID, 1 WIDE entre os N boards.

---

## Decisão 4 — Handoff monólogo → clip prompt

### Contexto

O monologue writer LLM devolve JSON. O orquestrador injeta cada chunk no
prompt do Seedance. O contrato exato dessa transformação não está
explicitado em nenhum doc.

### Decisão

Existe **uma função única** que monta o payload do Wavespeed a partir do
chunk do monólogo + URL do board:

```
monologue_to_clip_payload(
    monologue_chunk: dict,   # 1 item do array devolvido pelo LLM
    board_url: str,          # public URL do board correspondente (catbox-hosted)
    duration_s: int          # vem de calculate_pipeline()[1][k-1]
) -> dict                    # Wavespeed POST body, pronto pra requests.post()
```

> A assinatura definitiva (typed) vive em `references/specs/contracts.md`.
> Esta decisão fixa o **comportamento** — o que entra, o que sai, e como.

### Comportamento

1. Recebe `monologue_chunk = {board_id, arc_role, dialogue_pt_br, tone,
   estimated_seconds}`.
2. Recebe `board_url` (já estável — ver Decisão 6).
3. Recebe `duration_s` (5..15).
4. Constrói o `prompt` em **inglês** (motion direction + style), com o
   diálogo PT-BR **inline** dentro do prompt:
   ```
   {motion_direction_en}
   She speaks in Portuguese with a warm Brazilian accent:
   "{dialogue_pt_br}"
   {style_suffix_en}
   ```
5. Devolve dict com shape:
   ```json
   {
     "image": "{board_url}",
     "prompt": "{built prompt}",
     "duration": {duration_s},
     "aspect_ratio": "9:16",
     "resolution": "720p",
     "generate_audio": true
   }
   ```

### Hard rules

- `dialogue_pt_br` **vai inline no `prompt`**. Não existe param separado
  "audio_text" / "voiceover" — o Seedance lê o texto entre aspas no
  prompt e sintetiza.
- A frase âncora antes do diálogo é exatamente: `She speaks in
  Portuguese with a warm Brazilian accent:`. Mudar essa string requer
  re-calibração de clips (afeta sotaque + cadência).
- Aspas que delimitam o diálogo são `"..."` (ASCII double quote, escape
  em JSON). Não usar `“...”` smart quotes.
- Pontuação dentro do `dialogue_pt_br` é **load-bearing** para ritmo
  (vírgula = pausa curta, ponto = pausa média, travessão = revelação).
  Validador não corrige — só rejeita se faltar.

### Exemplo concreto

Input chunk (do monologue writer):

```json
{
  "board_id": 4,
  "arc_role": "REVEAL",
  "dialogue_pt_br": "Depois de três semanas, a disposição voltou. De verdade.",
  "tone": "pleasantly surprised",
  "estimated_seconds": 6.1
}
```

Input `board_url`: `https://files.catbox.moe/abc123.png`
Input `duration_s`: 15

Output (Wavespeed POST body):

```json
{
  "image": "https://files.catbox.moe/abc123.png",
  "prompt": "Brazilian woman, 65 yo, kitchen, mid-conversation, weight shifts forward as a small surprised smile breaks through, brows lifting briefly before settling. She speaks in Portuguese with a warm Brazilian accent: \"Depois de três semanas, a disposição voltou. De verdade.\" Natural lip-sync, calm cadence, slight nod at the end. UGC iPhone selfie aesthetic, warm afternoon light, no camera shake.",
  "duration": 15,
  "aspect_ratio": "9:16",
  "resolution": "720p",
  "generate_audio": true
}
```

> O `motion_direction_en` e `style_suffix_en` vêm dos templates em
> `references/prompts/clips.md`. A função de handoff só **costura**.

---

## Decisão 5 — `validate_monologue()` — 6 critérios objetivos

### Contexto

Outras etapas (character, boards, clips) têm critérios numéricos de
graduação (score 1-5, % de problemas de mão, etc). Monólogo é "vibe" no
estado atual. Sem critério objetivo, o monólogo passa por revisão
humana ad-hoc e a calibração fica não-replicável.

### Decisão

Função pura:

```
validate_monologue(
    chunks: list[dict],         # output do LLM
    arc_roles: list[str],       # de calculate_pipeline()
    total_duration_s: int       # de --duration
) -> tuple[bool, list[str]]     # (passed, violations[])
```

> A assinatura tipada vive em `contracts.md`. Esta decisão fixa o
> **comportamento** — os 6 checks e seus thresholds.

### Os 6 checks

#### Check 1 — Word count por chunk

- **Regra**: `28 ≤ word_count(dialogue_pt_br) ≤ 38` por chunk (estrito —
  sem tolerância).
- **Justificativa**: lip-sync do Seedance degrada > 10s de fala
  contínua, mas as faixas anteriores deixavam silêncio morto inviável
  no clip de 15s — 10-20 palavras = 5-7s de silêncio, 20-30 palavras =
  ~5s de silêncio (feedback de produção 2026-05-18). 28-38 palavras
  ≈ 12-14s de fala em PT-BR pausado (≈ 2.3 pal/s), ocupando quase
  todo o clip de 15s e deixando apenas 1-3s de visual beat de
  abertura/fechamento. Densidade alvo ~2.3 palavras/seg de fala.
- **Tolerância**: zero — range estrito 28-38.
- **Violação**: `"chunk[K]: word count {n} outside [28, 38]"`.

#### Check 2 — First word rule

- **Regra**: nenhuma palavra proibida na **primeira palavra** de
  `dialogue_pt_br`. Conjunto proibido (case-insensitive):
  ```
  OK, Okay, Olá, Oi, Bom, Pessoal, Gente, Então, Alright, So, Yeah,
  Um, Well, Like, Wait, E aí, Eai
  ```
- **Soft cap**: começar com "Eu" em **≤ 30%** das chunks
  (1 em 3). Acima disso = todas as chunks soam egocêntricas e o video
  perde variação rítmica.
- **Justificativa**: clips UGC reais começam mid-thought, não com
  warmup de gravação. Regra herdada de
  `source/processo_escrita_monologo.md`.
- **Violação**: `"chunk[K]: first word '{word}' is banned"` ou
  `"first-word 'Eu' exceeds 30% threshold ({n}/{total})"`.

#### Check 3 — Banned phrases (ANVISA + AI-giveaway)

- **Regra**: nenhuma chunk contém (substring case-insensitive, com
  diacritics-insensitive matching):
  ```
  ANVISA: cura, trata, elimina doença, previne diabetes,
  previne alzheimer, substitui medicamento, milagre, garantido,
  comprovado clinicamente
  AI-giveaway: obcecada, game changer, must-have, mudou minha vida,
  recomendo muito, você precisa, garanta o seu, melhor produto,
  dez em dez, 100% garantido
  ```
- **Justificativa**: ANVISA → risco regulatório. AI-giveaway →
  matam a autenticidade UGC. Ambos zero-tolerance.
- **Violação**: `"chunk[K]: contains banned phrase '{phrase}'"`.

#### Check 4 — Arc role coverage

- **Regra**: `len(chunks) == len(arc_roles)` e
  `chunk[i]["arc_role"] == arc_roles[i]` para todo i.
- **Justificativa**: orquestrador determinou a sequência (Decisão 2);
  LLM cumpre. Mismatch = LLM remapou ou inventou role = bug.
- **Violação**: `"chunk[K]: arc_role '{got}' != expected '{want}'"` ou
  `"chunk count {n} != arc_roles count {m}"`.

#### Check 5 — Total word count matches duration

- **Regra**: `total_words = sum(word_count(chunk[i].dialogue_pt_br))`
  deve satisfazer:
  ```
  total_duration_s × 1.6  ≤  total_words  ≤  total_duration_s × 2.6
  ```
  Banda: ~1.6-2.6 palavras/segundo de vídeo total (atualizada
  2026-05-18 para acomodar Check 1 = 28-38 palavras/clip 15s).
- **Forma da fórmula**: `(duration_seconds × 1.6) to (duration_seconds × 2.6)`
  palavras.
- **Justificativa**: para 60s o intervalo é 96..156 palavras; para 220s é
  352..572 palavras. Bate com a regra "N clips × 28-38 palavras" do Check 1
  (com folga).
- **Violação**: `"total words {n} outside [{lo}, {hi}] for duration {d}s"`.

#### Check 6 — Single voice (PT-BR)

- **Regra**: `dialogue_pt_br` em PT-BR. Sem contaminação de:
  - PT-PT (substring "tu" sozinho, "estás", "lê-se", "cá", "moço",
    "rapariga")
  - Inglês (qualquer palavra inglesa não-loanword: detectar via lista
    branca de loanwords aceitas como "internet", "WhatsApp", "site",
    "show" — e proibir o resto).
- **Justificativa**: target é mulher brasileira 55+; contaminação quebra
  imersão e mistura sotaque no Seedance.
- **Violação**: `"chunk[K]: PT-PT or English contamination: '{token}'"`.

### Output

```python
def validate_monologue(chunks, arc_roles, total_duration_s):
    violations = []
    # check 1..6 → append violations
    return (len(violations) == 0, violations)
```

Orquestrador chama após cada generation; se `passed == False`, faz **1
retry** com `violations` passadas como feedback no prompt do LLM. Se
falhar segunda vez, aborta pipeline com lista de violations.

---

## Decisão 6 — URL TTL chaining (catbox.moe como host estável)

### Contexto

Luma presigned TTL = 1h. Wavespeed presigned TTL = UNKNOWN, tratado como
<24h. Pipeline de 15 boards pode levar 30-60min só na etapa de boards.
Board 12 precisa de board 1 como ref de continuidade → se URL do board 1
expirou, generation falha.

Plano original previa um asset host interno da Douravita. Após probe, o
host era Google-OAuth-gated sem API pública (ver
`references/specs/contracts.md` seção "Histórico — host interno
descartado"). Swap pra **catbox.moe** — API aberta, sem auth
obrigatória, URLs permanentes.

### Decisão

**Cada output gerado por Luma ou Wavespeed é imediatamente:**

1. Baixado pra disco local (`{output_dir}/board_{K}.png` ou
   `clip_{K}.mp4`).
2. Re-uploaded para `catbox.moe` via
   `POST https://catbox.moe/user/api.php` com form-data
   `reqtype=fileupload` + `fileToUpload=@<local_path>` (opcional
   `userhash=<CATBOX_USERHASH>` pra tie-a-conta).
3. URL retornada (corpo plain-text da resposta 200 OK, formato
   `https://files.catbox.moe/<id>.<ext>`) vira a **única** URL
   persistida em `state.boards[K].public_url` (ou
   `state.clips[K].public_url`).
4. **Nunca** passar URL presigned do Luma/Wavespeed como ref em calls
   subsequentes. Sempre URL catbox.

### TTL assumptions

- **catbox.moe**: **permanente** — arquivos ficam acessíveis até serem
  manualmente deletados (anon) ou pela conta dono (com `userhash`). Sem
  TTL relevante para o pipeline.
- **Luma presigned**: 1h. Usar apenas durante a janela de download
  imediatamente após `state == "completed"`.
- **Wavespeed presigned**: <24h (probar). Mesmo tratamento que Luma.

Como catbox é permanente, **não há TTL chaining a gerenciar** — uma vez
hospedado, a URL serve ad infinitum (custo: exposure pública).

### State schema impacto

Cada item em `boards[k]` e `clips[k]` ganha campos:

```json
{
  "gen_id": "gen_abc...",
  "provider": "lumalabs" | "wavespeed",
  "local_path": "/output/board_4.png",
  "public_url": "https://files.catbox.moe/abc123.png",
  "cost_usd": "0.115",
  "created_at": "2026-05-18T14:23:01Z",
  "arc_role": "REVEAL",     // só boards
  "retry_count": 0
}
```

> Não há campo `provider_url` (URL presigned do Luma/Wavespeed) — ela
> é descartada após download. Se precisar pra debug, vai em
> `nsfw_log[]` apenas no caso de falha.

### Workflow concreto (board K)

```
1. luma.submit(prompt, refs=[char_url, prev_board_url])  # both catbox
2. luma.poll(gen_id) → presigned_url (TTL=1h)
3. download(presigned_url, local_path=output/board_K.png)
4. catbox_url = upload_to_catbox(local_path, userhash=os.getenv("CATBOX_USERHASH"))
5. state.set_board(K, gen_id, public_url=catbox_url, local_path=local_path, ...)
6. future calls usam catbox_url
```

### Trade-off

`catbox.moe` torna o arquivo **público permanente**. Refs de personagem,
boards intermediários e clip final ficam acessíveis por qualquer um com
a URL. IP da Douravita exposto. Aceitar como custo interino; migrar pra
R2/S3 com presigned URLs (TTL curto + auth) quando virar bloqueante
(ex.: campanhas de produto não-lançado, criadora reutilizável que não
deve vazar).

### Fallback secundário

Se catbox.moe estiver down (raro mas possível — serviço gratuito), o
pipeline degrada para **base64 inline** no `image_ref` do Luma
(`{"data": "<b64>", "media_type": "image/png"}`, até 50MB total no
payload). Não funciona pro campo `image` do Wavespeed (URL
obrigatória) → essa etapa fica bloqueada até catbox voltar OU
swap para R2/S3.

---

## Decisão 7 — Calibration budget recalc

### Contexto

Plano antigo (era Higgsfield):
- 30 personagens × ?? = barato
- 50 boards × ?? = barato
- 100 clips × ?? = barato

Plano novo (Luma+Wavespeed Standard):
- 30 char × $0.10 = **$3.00** ✓
- 50 boards × $0.115 = **$5.75** ✓
- 100 clips × $3.60 = **$360.00** ❌ explode o budget

### Decisão

| Fase | N (real) | Model | Unit cost | Phase total | Mock substitute |
|---|---|---|---|---|---|
| Character | 30 | Luma `uni-1-max` | $0.10 | **$3.00** | 30× MockLuma calls (free) |
| Boards | 50 | Luma `uni-1-max` | $0.115 | **$5.75** | 50× MockLuma calls (free) |
| Clips — fast bulk | 30 | Wavespeed `seedance-2.0-fast` | $3.00 | **$90.00** | 30× MockWavespeed calls (free) |
| Clips — standard sanity | 5 (vencedores do bulk) | Wavespeed `seedance-2.0` (standard) | $3.60 | **$18.00** | n/a — só roda em real |
| **TOTAL calibração real** | | | | **$116.75** | |

vs old plan ~$360+ → economia de **~$245**.

### Hard rules

1. **MOCK_MODE pass primeiro.** Todo o end-to-end roda em mock antes de
   qualquer cent ser gasto. Validar:
   - `calculate_pipeline()` para N ∈ {1, 2, 4, 8, 15}
   - Geração de monólogo + `validate_monologue()`
   - Boards encadeados com refs
   - Clips com payload correto
   - Montagem + SRT
2. **Clips em Fast por default na calibração.** Standard só pra
   sanity-check dos 3-5 finalistas (após calibração de prompts já estar
   estabilizada).
3. **Budget guard ativo desde o primeiro real call.** Hard cap em USD por
   provider, configurado em `external_guard.py`:
   - `lumalabs`: target $5, hard cap $15 (calibração)
   - `wavespeed`: target $90, hard cap $130 (calibração)
4. **Sem batch real > 5 antes de mock passar.** Bug em mock que escapa
   pro real custa $$ — não vale economia de tempo.

### Decisão sobre Fast vs Standard

`seedance-2.0-fast` é ~17% mais barato e (segundo MIGRATION.md linha 98)
"mesma qualidade aparente — vale testar". Usar como **default da
calibração** + 1 par lado-a-lado nos primeiros 3 clips para confirmar.
Se Fast for "good enough", usar também em produção.

---

## Decisão 8 — 3-slot deprecated em definitivo

### Contexto

Já coberto na Decisão 3. Reforço aqui porque a auditoria do patcher
deixou o 3-slot como "histórico/opcional" — explicitar que NÃO é opcional;
é deprecated.

### Decisão

**Drop completo do conceito 3-slot dentro de um board.** Nenhum prompt
novo, nenhuma calibração nova, nenhum exemplo novo usa slots
internos. Vocabulário tight/mid/wide migra para "framing do board
único" + "variação **entre** boards".

### Arquivos com referências stale a 3-slot (precisam de patch follow-up)

- `references/boards-calibration.md` — todo o texto sobre 3 slots
- `references/clips-calibration.md` — Cut 1/2/3 vocabulary
- `references/monologue-writing.md` — exemplo Slot 1/Slot 2/Slot 3
- `references/pipeline-overview.md` — descrição do canvas 16:9
- `source/exemplos_abertura_referencias.md` — exemplos com 3 slots
- `source/calibracao_boards.md` — mesma calibração em PT
- `source/processo_escrita_monologo.md` — referências a slots

(Lista de patches no final.)

---

## Decisão 9 — Word density 20-30 palavras/clip aceito como feature

### Contexto

Source `processo_escrita_monologo.md` linhas 22-51: regra ~2.3
palavras/s × 15s = **33-35 palavras por board**. Primeira versão da
migração: **10-20 palavras por clip de 15s**. Smoke test real
(2026-05-18) mostrou que 10-20 deixava 5-7s de silêncio inviável
dentro do clip — sensação de "criadora muda no meio do review".
Versão atual: **20-30 palavras por clip de 15s** (constraint de
lip-sync do Seedance respeitado, mas densidade de fala próxima do
natural).

Patcher notou: 30-40% do clip ainda é beat visual sem fala. É aceitável?

### Decisão

**Sim — é feature, não bug.** Reviews autênticos de mulher 55+ no
Instagram **já** pacing assim: sip d'água, olhada pro produto, pausa
pensando, fala curta, outra pausa, fala curta de novo. Tentar encher
15s com 33-35 palavras dá look de leitura de roteiro / commercial
voice-over, exatamente o que estamos evitando.

### Pacing canônico por clip de 15s

```
0.0 – 0.5s  : olhar pra câmera, leve respiração (silent beat)
0.5 – 5.5s  : Linha 1, 10-13 palavras (≈ 5s de fala)
5.5 – 7.0s  : visual beat curto — leve olhada pro produto (silent)
7.0 – 12.0s : Linha 2-3, 10-15 palavras (≈ 5s de fala)
12.0 – 15.0s : closing visual beat — sorriso final, eye contact (silent)
```

- **Total fala**: ≤ 11s (limite seguro de lip-sync com pausas internas).
- **Total dialogue word count**: 20-30 palavras (binding constraint do
  Check 1 da Decisão 5).
- **Beats silenciosos**: ~3-4s, distribuídos em 2-3 ilhas (abertura, meio
  curto, fechamento).

### Implicações no prompt do clip

O `motion_direction_en` que o `monologue_to_clip_payload` (Decisão 4)
injeta deve **explicitamente** mencionar beats:

- "She glances at the product before speaking"
- "She pauses briefly mid-sentence, looking down at the jar"
- "Final beat: she looks back at the camera, soft smile, no words"

Sem isso, Seedance enche os 15s com fala contínua e quebra lip-sync.

---

## Decisão 10 — `PipelineState` schema canônico

### Contexto

`source/orquestrador_skill_py.md` tem um schema antigo (sem
`cost_usd`, sem `provider`, refs como `image_job` id). O patcher
adicionou os campos de custo/provider em `references/orchestrator-spec.md`
linhas 184-292. Há ambiguidade.

### Decisão

**O schema em `orchestrator-spec.md` é canônico.** Versão completa
abaixo, com cada campo descrito.

```python
{
  "started_at": "ISO8601",          # timestamp do init do pipeline
  "last_completed_step": str,        # uma de: "saldo", "product", "character",
                                     # "monologue", "boards", "clips",
                                     # "download", "montage", "srt"
  "trace_id": str,                   # uuid pra correlation com logs do guard
  "product": {
    "local_path": str,               # caminho local do PNG
    "public_url": str,               # URL catbox
    "uploaded_at": "ISO8601"
  },
  "character": {
    "gen_id": str,                   # ID Luma OU "user-provided"
    "provider": str,                 # "lumalabs" | "user"
    "local_path": str,
    "public_url": str,               # catbox
    "cost_usd": str,                 # Decimal serializado
    "created_at": "ISO8601",
    "candidate_idx": int             # qual dos 2-3 candidatos foi escolhido (0..N-1)
  },
  "monologue": {
    "chunks": [
      {
        "board_id": int,             # 1..N
        "arc_role": str,             # atom da Decisão 1
        "dialogue_pt_br": str,
        "tone": str,                 # warm | confiding | ...
        "estimated_seconds": float
      }
    ],
    "validated": bool                # passou validate_monologue?
  },
  "boards": {
    "1": {
      "gen_id": str,
      "provider": "lumalabs",
      "local_path": str,
      "public_url": str,             # catbox
      "cost_usd": str,
      "created_at": "ISO8601",
      "arc_role": str,               # atom
      "retry_count": int             # nsfw + falhas técnicas
    },
    "2": {...},
    ...
  },
  "clips": {
    "1": {
      "gen_id": str,
      "provider": "wavespeed",       # "wavespeed-fast" | "wavespeed-standard"
      "local_path": str,             # .mp4 baixado
      "public_url": str,             # catbox (se hosted) ou null se só local
      "cost_usd": str,
      "created_at": "ISO8601",
      "retry_count": int
    },
    "2": {...},
    ...
  },
  "nsfw_log": [
    {
      "phase": str,                  # "character" | "board" | "clip"
      "item_id": int,                # 0 para character; k para board/clip
      "provider": str,
      "tier": int,                   # 1, 2, ou 3 (Decisão NSFW retry sequence)
      "failure_code": str,           # "content_moderated" etc.
      "request_id": str,             # X-Request-Id do response
      "timestamp": "ISO8601"
    }
  ],
  "cost_total_usd": str,             # Decimal acumulado, soma de todos cost_usd
  "final_video": {
    "local_path": str,
    "srt_path": str,
    "completed_at": "ISO8601"
  }
}
```

### Hard rules

- **Decimals serializam como string.** Sempre. JSON nativo não tem
  Decimal; usar `default=str` no `json.dump`.
- **Campos None viram `null` no JSON.** OK.
- **`last_completed_step` é a chave do resume.** `--resume` lê esse
  campo e pula tudo até o próximo passo.
- **Não há `provider_url` (presigned)** — só `public_url` (catbox
  estável). Ver Decisão 6.
- **`retry_count`** incrementa em qualquer regen (NSFW, falha técnica,
  validation fail).
- **Backwards-compat**: state antigo do Higgsfield (sem `provider`/
  `cost_usd`) é **incompatível** — migration de state não é prioritário,
  só rodar pipelines novos.

---

## Decisão 11 — "Severe drift" threshold

### Contexto

`references/nsfw-handling.md` linhas 364-403 oferece Opção A (regenerar
boards anteriores quando personagem regenerou) vs Opção B (aceitar
drift visual). Fronteira é vaga: "se aconteceu cedo, regenera; se
aconteceu tarde, aceita."

### Decisão

**Threshold numérico: regenerar prior boards se `K ≤ floor(N/3)`.
Caso contrário, aceitar drift e seguir a partir de K.**

### Justificativa

- **N=15, K=5** → `floor(15/3)=5`, `K ≤ 5` → regenerar (custo: 4 boards
  × $0.115 ≈ $0.46).
- **N=15, K=6** → `K > 5` → aceitar drift (regenerar 5 boards
  + 5 clips se já feitos = $0.58 + $18 = caro demais pra 33% do vídeo).
- **N=15, K=10** → óbvio: aceitar drift (regenerar 9 boards seria
  desperdício; viewer não nota mudança sutil aos 67% do vídeo).
- **N=4, K=1** → `floor(4/3)=1`, `K ≤ 1` → regenerar (board 0
  era o character mesmo; só refazer board 1 com novo char).
- **N=4, K=2** → `K > 1` → aceitar drift (regenerar 1 board pra
  consistência total não vale o tempo).

### Override

Env var `NSFW_REBUILD_THRESHOLD` (int, default = `floor(N/3)`) permite
override por execução. Útil pra:
- Testes (forçar threshold=0 = nunca regenerar)
- Pipelines críticos (forçar threshold=N = sempre regenerar)

### Implementação

```python
def should_rebuild_prior_boards(k_failed: int, n: int) -> bool:
    threshold = int(os.getenv("NSFW_REBUILD_THRESHOLD", n // 3))
    return k_failed <= threshold
```

### Logging

Toda decisão (rebuild ou drift) entra em `nsfw_log[]` com campo
`drift_decision: "rebuilt" | "accepted"` e o threshold usado, pra
post-mortem.

---

## Apêndice — Follow-up patches necessários

Arquivos `references/` e `source/` que precisam de patch para refletir
estas decisões (separar do PR principal):

| Arquivo | Decisões afetadas | Patch necessário |
|---|---|---|
| `references/monologue-writing.md` | 3, 8, 9 | Linhas 265-301 (exemplo com Slot 1/2/3) → reescrever para board único; reforçar 10-20 palavras como canônico; remover "3 cuts internos do clip" da Regra 6. |
| `references/boards-calibration.md` | 3, 8 | Todo o texto de "três slots" → reescrever para "board único 9:16" + variação entre boards. Band coverage (tight/mid/wide) vira regra **entre** boards, não dentro de board. |
| `references/clips-calibration.md` | 3, 8 | "Cut 1 / Cut 2 / Cut 3" → "abertura / meio / fechamento do clip (continuous take)". Marcador "Hard cut to." vira opcional/avançado. Score de movimento mantido. |
| `references/pipeline-overview.md` | 3, 8 | Remover menção a canvas 16:9 / 3-slot composition. |
| `references/prompts/monologue.md` | 1 | Confirmar enum de `arc_role` na seção de schema (já está OK; double-check). |
| `references/prompts/boards.md` | 3, 8 | Reescrever templates de prompt Luma para board único 9:16; remover instruções de "3 slots". |
| `references/prompts/clips.md` | 3, 4, 9 | Atualizar para refletir "continuous take" + handoff explícito do `dialogue_pt_br` inline + pacing dos beats. |
| `references/nsfw-handling.md` | 11 | Substituir Opção A vs B vago por `K ≤ floor(N/3)` numérico. |
| `source/processo_escrita_monologo.md` | 1, 9 | Reconciliar densidade 33-35 → 10-20 palavras; ANVISA fica; mapear narrative-stages aos atoms. (Source files são "histórico" — patch opcional, mas se atualizar, anotar reconciliação.) |
| `source/orquestrador_skill_py.md` | 10 | State schema antigo → apontar para `orchestrator-spec.md`. |
| `source/calibracao_boards.md` | 3, 8 | Mesmas mudanças de boards-calibration.md. |
| `source/calibracao_clips.md` | 3, 8 | Mesmas mudanças de clips-calibration.md. |
| `source/exemplos_abertura_referencias.md` | 3, 8 | Atualizar exemplos pra board único 9:16. |
| `source/processo_nsfw.md` | 11 | Reconciliação A/B → threshold. |
| `SKILL.md` (root) | 3, 5, 6 | Mencionar catbox.moe hosting, validate_monologue gate, glossário canônico. |

---

*Decisions doc — fechando 11 gaps/conflicts da migração Higgsfield → Luma+Wavespeed. Versão 1.0 — 2026-05-18.*

---

## Decisão 12 — Multi-local com ranges disjuntos (additive 2026-05-20)

### Contexto

Vídeos longos (146s+) precisam atravessar mais de um ambiente (ex: chácara externa → cozinha rústica). Schema v1 tem `local` (objeto único) — não suporta isso.

### Decisão

Adicionar campo **opcional** `locais[]` ao briefing. Cada local declara `slug`, `tipo`, `paleta`, `ancoras_visuais` (3-5), `hora_do_dia`, **e** `boards: [K, K+1, ...]` — a lista de boards (1-indexed) que pertencem a esse local.

**Regras (validadas em `briefing.py::_validate_locais_optional`):**

- Lista não-vazia.
- Cada `boards[]` é subconjunto de `[1..N]` onde N = `n_clips_for(duration_s)` (= 1 se ≤15s; senão `floor(duration_s/15)` + 1 se remainder).
- **União exata + disjunta**: união de todos os `boards[]` cobre `[1..N]` sem repetição.
- `slug` é kebab-case.

Quando `locais[]` ausente → fallback legacy (campo `local` single — comportamento idêntico v1).

### Helpers públicos (briefing.py)

- `n_clips_for(duration_s) -> int` — calcula N a partir da duração.
- `local_for_board(briefing, K) -> dict` — retorna o local que contém K (ou legacy single).
- `is_transition_board(briefing, K) -> bool` — True se K é último do local A E K+1 está em B != A.
- `next_local_for_board(briefing, K) -> dict | None` — local de K+1 ou None.

### Propagação no pipeline

- Etapa 4 (monologue): `_inject_local_slugs_if_multilocal` mutação in-place adiciona `chunk[i]["local_slug"]`.
- Etapa 5 (boards): `state.set_board(..., local_slug, extra_ref_names, is_transition_board)` enriquece o entry.
- State JSON tem campo `local_slug` por board/chunk apenas quando `locais[]` foi declarado (omitido em legacy).

### ABORT codes

- `[ABORT 0.12]` — schema de `locais[]` inválido (lista, campos, slug, ancoras).
- `[ABORT 0.13]` — cobertura (overlap, incompleta, board fora de [1..N]).

---

## Decisão 13 — `clip_mode` enum oficial + tracking_shot (additive 2026-05-20)

### Contexto

V1 só aceitava `clip_mode: "cadenced"` (hard cuts foi droppado na v3.1 — virou continuous v3.2). Para vídeos com plano-sequência (camera viajando com personagem entre ambientes), o template de 2 slots fixos não funciona bem.

### Decisão

`camera_strategy.clip_mode` aceita 3 valores (validados em `_validate_v2_optional_fields`):

| Valor | Comportamento | Status |
|---|---|---|
| `cadenced` | Template continuous v3.2 atual (2 slots, transição POV sutil mid-clip) | **Default v1 legacy** |
| `continuous` | **Alias de `cadenced`** — mesmo template, nome moderno | Novo (additive) |
| `tracking_shot` | Camera override: ambos slots = "smooth handheld tracking shot, camera follows subject through space, single continuous take" | Novo (additive) |

Helper público `resolve_clip_mode(briefing) -> str` normaliza:

- `continuous` → `cadenced` (alias)
- Demais valores passam direto (`cadenced`, `tracking_shot`).

### Implementação atual

`_build_clip_template_vars` (clips.py) sobrescreve `slot1_camera_motion` + `slot2_camera_motion` com a string tracking quando `resolve_clip_mode(briefing) == "tracking_shot"`. Não há template fork — mesmo `clips.md`, só placeholders diferentes.

### Trade-off

Tracking_shot não foi testado em REAL — lip-sync sob camera movement agressivo é incógnita. Smoke MOCK valida apenas o caminho do prompt. Ian deve smoke real específico antes de produção.

### ABORT codes

- `[ABORT 0.4]` — `clip_mode` fora de `{cadenced, continuous, tracking_shot}`.

---

## Decisão 14 — Multi-ref Seedance ladder + fallback (additive 2026-05-20)

### Contexto

Vídeo de produto que envolve propriedade adicional (ex: leitão na mão da senhora antes da cozinha) precisa de continuidade visual do prop entre boards e clips. v1 passa só `[character_url, product_url]` pro `gpt-image-2/edit` e só `image=board_url` pro Seedance i2v — sem mecanismo pra refs extras.

### Decisão

#### Schema (briefing.yaml)

Adicionar campo **opcional** `boards_overrides{K}` (dict K → override). Cada override pode ter `extra_refs[]`:

```yaml
boards_overrides:
  4:
    extra_refs:
      - path: "./assets/leitao-cru.jpg"
        role: "object"           # ∈ {object, style, environment}
        name: "leitao"            # slug — identifica no pool global
```

**Regras (validadas em `_validate_boards_overrides_optional`):**

- Dict K → override; K em `[1..N]`.
- `extra_refs[]` cap **2** (gpt-image-2/edit total cap 4 = char + product + 2 extras).
- Cada item: `path` (resolvido absoluto no `load_briefing`), `role` (enum 3 valores), `name` (slug).

#### Propagação

- Etapa 2 (product): `_upload_extra_refs` itera todos os `extra_refs` únicos (deduped por name), sobe pra catbox, persiste em `state.extra_refs[name]`.
- Etapa 5 (boards): `build_board_image_refs(state, K)` anexa `state.get_extra_refs_for_board(briefing, K)` no fim da lista de refs do `gpt-image-2/edit`. Cap total 4.
- Etapa 7 (clips): `_submit_clip_dispatch` decide endpoint baseado em `state.get_extra_refs_for_board(briefing, K)`:
  - Vazio → `submit_clip` (i2v) — endpoint_used = `"image-to-video"`.
  - Não-vazio → `submit_reference_clip` (multi-ref) — endpoint_used = `"reference-to-video"`.

#### Endpoint reference-to-video (otimista, NÃO validado em REAL)

`POST https://api.wavespeed.ai/api/v3/bytedance/seedance-2.0/reference-to-video`

Payload flat:
```json
{
  "prompt": "...",
  "image": "<first_frame_url>",
  "reference_images": ["<r1>", "<r2>"],
  "duration": 15, "aspect_ratio": "9:16", "resolution": "720p",
  "generate_audio": true
}
```

#### Fallback automático

Se `submit_reference_clip` levanta `APIError` (4xx persistente), `_submit_clip_dispatch` automaticamente:

1. Loga `state.log_warning("clips", K, "multiref_fallback", <reason>)`.
2. Chama `submit_clip` (i2v single-ref) ignorando extras.
3. Retorna `endpoint_used = "image-to-video (fallback)"`.

Pipeline NÃO aborta — completa com refs extras descartadas naquele clip. Smoke do Ian valida se endpoint existe e ajusta payload se necessário.

### ABORT codes

- `[ABORT 0.15]` — schema de `boards_overrides` inválido (dict, key range, lista, cap).
- `[ABORT 0.16]` — `extra_ref` item inválido (path/role/name).

---

## Patches a decisões existentes

### Patch Decisão 3 (glossário)

Adicionar ao glossário canônico:

| Termo | Definição canônica | Status |
|---|---|---|
| **Local** | 1 entrada em `briefing.locais[]` com `slug` + ambiente + boards atribuídos. Quando `locais[]` ausente, usa `briefing.local` (single) — slug=`"default"`. | **ATIVO** v2 additive |
| **Extra Ref** | 1 imagem adicional declarada em `briefing.boards_overrides[K].extra_refs[]`. Sobe pra catbox uma vez (deduped por name) e é referenciada em board (gpt-image-2/edit ref 3+) e clip (reference-to-video). | **ATIVO** v2 additive |

Atualizar regra: "**1 Board = 1 PNG 9:16 = 1 Clip Seedance**" → "**1 Board = 1 PNG 9:16; 1 Clip Seedance pode consumir 1-3 refs (board + 0-2 extras)**".

### Patch Decisão 6 (catbox)

Adicionar ao fluxo de upload: além de `character`, `product`, `boards[K]`, `clips[K]`, também sobem pra catbox os `extra_refs` (deduped por `name`). Persistem em `state.extra_refs[name].public_url` durante a Etapa 2.

---

*Decisions 12-14 adicionadas 2026-05-20 (modo additive — pos brainstorm). Spec: docs/superpowers/specs/2026-05-20-ugc-pipeline-v2-multiref-continuous-multilocal-design.md.*

---

## Decisão 15 — Crossfade entre clips padrão na montage (2026-05-20)

### Contexto

Concat v1 era stream-copy puro (`ffmpeg -c copy`) — hard cuts crus entre os N clips Seedance. Validado em REAL com dona-rosa (146s, 18 clips), o resultado tinha cortes secos a cada ~8s que quebravam o ritmo UGC. Crossfade dissolve (`xfade=fade` + `acrossfade`) testado manualmente com 0.3s entre clips: **ganho qualitativo grande**, sem perda de timing de fala.

### Decisão

`montage.concat_clips()` ganha parâmetro `xfade_duration_s` (default = `XFADE_DEFAULT_S = 0.3`). Pipeline aplica xfade entre clips **por padrão** quando:

1. `xfade_duration_s > 0` (configurável via env `XFADE_DURATION_S=0` pra desligar).
2. `len(clip_paths) >= 2` (1 clip não tem transição pra fazer).
3. `_detect_xfade_support()` retorna True (ffmpeg ≥ 4.3).

Quando aplicado:
- Re-encode obrigatório (xfade não funciona com `-c copy`).
- 17 filtros de `xfade=transition=fade:duration=0.3:offset=<cumulative>` + 17 de `acrossfade=d=0.3` no `filter_complex`.
- Duração final = `sum(clip_durations) - (N-1) * xfade_duration_s`.
- Output mantém codec canônico (`libx264 CRF 18`, `aac 192k`, `+faststart`).

### Fallback

Se `xfade_duration_s > 0` mas `_detect_xfade_support()` retorna False (sistema com ffmpeg ≤ 4.2.x):

- Log warning: `"FFMPEG_BIN=ffmpeg não suporta filtro xfade. Caindo pra concat raw."`
- Cai pra fast-path (`-c copy`) ou reencode canônico.
- Pipeline completa, só sem o crossfade.

### Resolução do binário ffmpeg (zero setup)

`montage.py::_resolve_ffmpeg_bin()` resolve preguiçoso na primeira chamada e cacheia o resultado por process. Ordem:

1. **`FFMPEG_BIN` env** — override explícito (opt-in, raramente necessário).
2. **Cache local** — `~/.cache/douravita-ugc/ffmpeg-static/ffmpeg-*-amd64-static/ffmpeg`. Reusa download anterior.
3. **`ffmpeg` do PATH** — se já é ≥ 4.3 (suporta xfade).
4. **Lazy download** — baixa <https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz> (~80MB) pra cache local, extrai, valida xfade support. Demora ~30s na primeira run; idempotente nas subsequentes.

Resultado: usuário rodando em qualquer Ubuntu 20.04+ (que só tem ffmpeg 4.2) pega o xfade default sem precisar fazer nada além de `python3 scripts/skill.py ...`. Sistemas com ffmpeg moderno no PATH (Ubuntu 22.04+) usam o do PATH direto sem download.

Se download falhar (sem rede, mirror down), pipeline degrada graciosamente pro concat raw (warning + continue).

### Validação REAL

Pipeline dona-rosa 2026-05-20:
- v1 raw concat: 147.27s, 93.3MB, 17 hard cuts.
- v2 xfade 0.3s: 142.17s, 65-95MB (depends preset/crf), 17 dissolves de 0.3s.
- Ian aprovou v2 como default ("ficou muito melhor e mais suave").

### Implementação

- `montage.py::_detect_xfade_support()` — cached por process via `_xfade_support_cache`.
- `montage.py::_xfade_cmd(clips, output, xfade_d)` — builder do filter_complex chain.
- `montage.py::_probe_duration_s(p)` — ffprobe wrapper pra durações exatas.
- `concat_clips()` escolhe entre `xfade | copy | reencode` na ordem de preferência.
- `_apply_fadeout` continua aplicando fade-out 0.5s no final absoluto.

### Customização futura (não implementado)

`xfade=transition=fade` é cross-dissolve simétrico. Outras opções aceitas pelo filtro (`fadeblack`, `wipeleft`, `slideup`, `circleopen`, etc — ~50 tipos) ficam pra exposição via param quando precisar variar.

---

*Decisão 15 adicionada 2026-05-20 (pós-validação REAL dona-rosa). Implementação: `scripts/steps/montage.py::concat_clips`.*
