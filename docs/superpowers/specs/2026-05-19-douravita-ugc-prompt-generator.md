# Douravita UGC — Prompt Generator (LLM-as-Orchestrator)

**Skill afetada:** `.claude/skills/douravita-ugc/`
**Status:** spec consolidado em brainstorming session 2026-05-19. Aguarda revisão final do Ian antes de virar plan de execução.
**Decisão central:** todos os prompts downstream (character / boards / clips) passam a ser **gerados dinamicamente** por Sonnet 4.6 a partir do briefing. Templates `.md` com placeholders + `.format()` morrem. Sonnet vira o ORQUESTRADOR — não só escritor — e decide N, arc_role sequence, POV, distância, tone, ambient_audio, visual_action e diálogo de acordo com cada briefing. Python passa a ser executor mecânico + validator determinístico.

---

## 1. Problema e motivação

### Onde estamos (antes)

Hoje o pipeline `/douravita-ugc` renderiza 4 templates fixos em `references/prompts/{character,boards,clips,monologue}.md`:

- `character.md`: 1 template ~80 palavras com placeholders `{age}/{ethnicity}/{hair}/{outfit}/{setting}/{style_anchor}` populados de `briefing.personagem` + constante `_STYLE_ANCHOR` na skill.
- `boards.md`: template de 15-25 palavras, placeholders vêm 100% da `camera-table.yaml` por `arc_role` determinístico.
- `clips.md`: template ~440 palavras renderizado com slots de `camera-table.yaml` + `dialogue_pt_br_full` do monologue + 2 cuts (continuous v3.1).
- `monologue.md`: único hoje LLM-generated (`claude-sonnet-4-5` via OpenRouter), produz `chunks[]` validado por `validate_monologue()` (8 checks).

`assign_arc_roles(N)` e `calculate_pipeline()` decidem N e a sequência de papéis narrativos deterministicamente. `camera-table.yaml` é lei: HOOK sempre é `TIGHT_CLOSE_UP SELFIE → MEDIUM_WIDE SELFIE`, MAIN sempre é `TRIPOD MEDIUM → SELFIE THREE_QUARTER`, etc. `tone` é mapeado rígido por `arc_role`.

### Por que isso falha

1. **Vídeos saem todos iguais.** Mesmo arc_role, mesmo POV, mesmo enquadramento, mesmo tone, mesma cadência. Briefing diferente, output visualmente quase idêntico.
2. **Templates não refletem briefing.** O `briefing.video.brief` é texto livre que descreve UMA HISTÓRIA específica (Cristina serra frango, José sobe escada, Maria volta a viajar). Mas o prompt visual ignora essa história — só pega arc_role e renderiza a ação genérica da camera-table.
3. **Calibrado disperso.** O conhecimento (anti-aging, beauty floor, PT-BR anchor, continuous v3.1, failure modes F1-F7, vocabulário do avatar) vive em 15+ arquivos `.md` em `references/`. Nenhuma LLM lê isso — só o desenvolvedor humano consulta. O templates só usam fragmentos como `_STYLE_ANCHOR` literal.
4. **Contradições internas** entre arquivos (documentado na auditoria 2026-05-19): word count 15-22 vs 10-22 vs 14-22 em 3 lugares; continuous v3.1 vs cadenced v2 ainda misturados na clips.md; tone enum diverge entre monologue.md e clips.md.
5. **Avatar errado calibrado.** O conteúdo dos templates falava de "mulher 55+ menopausa, vovó conversando com vovó". A marca real é **longevidade ativa**, target **homens E mulheres 55-75 (mix 68%/32%)**, voz é **amigo de confiança científico-empoderador**, e vocábulos como `idoso/terceira idade/velhice/aposentado/vovó` são **proibidos absolutos**. Templates atuais tinham aging drift conceitual.
6. **Modelo desatualizado.** `monologue.py` ainda usa `claude-sonnet-4-5` default. Sonnet 4.6 e Opus 4.7 já disponíveis com instruction-following melhor e prompt caching nativo.
7. **Sem caching, sem structured output.** Cada call paga full input tokens; output JSON depende de regex `_JSON_ARRAY_RE` pra extrair de markdown — frágil.

### O que queremos

Pipeline onde a LLM **lê o briefing inteiro** (incluindo sinais narrativos novos) e **planeja o vídeo** como uma diretora de DR senior planejaria — escolhendo N, arc sequence, POV, distância, tone, vocabulário, action visual, ambient, dialogue. Com **system prompts versionados** que destilam toda a calibração da marca + da técnica (Seedance, gpt-image-2, lip-sync, anti-aging) num lugar único e auditável. Validators Python + LLM judge protegem contra drift.

---

## 2. Decisões consolidadas do brainstorming

| ID | Decisão | Status |
|---|---|---|
| **D1** | **3 calls Sonnet 4.6 por run** — `PLAN`, `CHARACTER`, `VISUAL`. Calls 1 e 2 podem paralelizar; Call 3 depende das duas. | Travada |
| **D2** | **LLM-as-orchestrator** — LLM decide N, arc_role sequence, POV por slot, distance por slot, tone por chunk, ambient_audio, visual_action, dialogue. Python orquestra só execução mecânica (uploads, API calls, montage). | Travada (revisão de D2 inicial) |
| **D3** | **Briefing v2 expandido** — campos novos opcionais (`angulo_emocional`, `objecoes[]`, `historia_real`, `voz_notes`, `produto.diferenciais[]`, `cenas_chave[]`, `persona_descricao`). Retrocompat: briefing v1 ainda válido. | Travada |
| **D4** | **Validação 2 camadas** — Layer 1: Python lints determinísticos (schema, enum, word count, banned phrases, band coverage). Layer 2: Sonnet 4.6 judge call (score 0-10 + violations + rationale). Auto-approve se ambas as camadas pass. 1 retry com violations como feedback. | Travada |
| **D5** | **3 system prompts compostos** (Abordagem B) — `_core_voice.md` (~800 tokens, shared) + `plan.md` (~3-4k, pesado) + `character.md` (~2k) + `visual.md` (~3k). Loader concatena `_core_voice + phase_block` no boot. | Travada |
| **D6** | **OpenRouter como transport único** — habilita troca de modelo via env. Default `anthropic/claude-sonnet-4.6`. `cache_control` aplicado quando provider for Anthropic; fallback transparent pra outros. | Travada |
| **D7** | **Avatar não é fixo na skill** — briefing dita persona completa por vídeo. `_core_voice.md` é agnóstico a gênero/idade específica; carrega só universo da marca (longevidade ativa) + dores/desejos amplos do target 55-75 + vocab proibido global. | Travada |
| **D8** | **Auto-aprovar plan** se passar validators + judge. Sem human-in-the-loop no MVP. Calibrar confiança via dry-runs antes de queimar Wavespeed real. | Travada |
| **D9** | **Hard gates via JSON Schema** — POV/distance/tone/arc_role como enum fechado no `response_format`. LLM nunca inventa valor fora do vocabulário. Word count enforçado por validator pós-call (Sonnet não conta palavras determinístico). | Travada |

---

## 3. Arquitetura — fluxo de dados

```
┌────────────────────────────────────────────────────────────────────┐
│ briefing.yaml v2 (campos novos opcionais)                          │
└──────┬─────────────────────────────────────────────────────────────┘
       │
       ▼
Etapa 0  briefing load + schema validate (v2-aware)
Etapa 1  budget guard (igual hoje)
Etapa 2  upload produto → catbox (igual hoje)
       │
       ▼
┌───────────────────────────────────────────────────────────────────────┐
│ CALL 1 — PLAN  (Sonnet 4.6 / phase=plan)                             │
│   Input:                                                              │
│     - system_prompt = _core_voice + plan_phase                       │
│     - user_prompt   = briefing snapshot + camera vocabulary ref      │
│   Output (JSON, schema-enforced):                                     │
│     {                                                                 │
│       "n_clips": int,                                                 │
│       "rationale": str,                                               │
│       "chunks": [{                                                    │
│         "board_id": int,                                              │
│         "arc_role": str (enum),                                       │
│         "dialogue_pt_br": str (15-22 palavras),                      │
│         "tone": str (enum),                                           │
│         "estimated_seconds": float,                                   │
│         "visual_action": str (8-25 palavras, INGLÊS),                │
│         "ambient_audio": str,                                         │
│         "slot1": {                                                    │
│           "pov": "SELFIE"|"TRIPOD",                                   │
│           "distance": str (enum 7-valor),                            │
│           "action": str,                                              │
│           "hand_allocation": str,                                     │
│           "emotional_beat": str                                       │
│         },                                                            │
│         "slot2": { ... idem slot1 ... }                              │
│       }]                                                              │
│     }                                                                 │
│   Validators:                                                         │
│     - validate_plan() — schema enforced + word count + banned        │
│       phrases + PT-BR check + band coverage (TIGHT+MID+WIDE          │
│       cobertos quando N≥2) + camera_motion-POV consistency           │
│     - judge_plan() — Sonnet judge call, score 0-10, rationale        │
└──────┬─────────────────────────────────────────────────────────────┘
       │  (paralelo com Call 2 — não dependem)
       │
       ▼
┌───────────────────────────────────────────────────────────────────────┐
│ CALL 2 — CHARACTER PROMPT  (Sonnet 4.6 / phase=character)            │
│   Input:                                                              │
│     - system_prompt = _core_voice + character_phase                  │
│     - user_prompt   = briefing.personagem + briefing.local +         │
│                       briefing.voz_notes (se houver)                 │
│   Output:                                                             │
│     { "character_prompt": "<string final ~80-120 palavras EN>" }     │
│   Validators:                                                         │
│     - validate_character_prompt() — beauty floor presente, anti-     │
│       aging tokens ausentes, modesty preservada, UGC anchor literal  │
│       presente, 70-150 palavras                                       │
│     - judge_character() — Sonnet judge, score 0-10                   │
└──────┬─────────────────────────────────────────────────────────────┘
       │
       ▼  (gpt-image-2 gera character keyframe + upload catbox)
       │
       ▼
Etapa 5  band coverage post-check (defensa em profundidade —
         o plan já garantiu via validator, mas reconfere)
       │
       ▼
┌───────────────────────────────────────────────────────────────────────┐
│ CALL 3 — VISUAL PROMPTS  (Sonnet 4.6 / phase=visual)                 │
│   Input:                                                              │
│     - system_prompt = _core_voice + visual_phase                     │
│     - user_prompt   = plan completo (chunks[]) + briefing snapshot   │
│                       + character_url + product_url                  │
│   Output (JSON, schema-enforced):                                     │
│     {                                                                 │
│       "boards": [{                                                    │
│         "board_id": int,                                              │
│         "arc_role": str (do plan),                                    │
│         "board_prompt": str (15-30 palavras EN),                     │
│         "refs": ["IMAGE1","IMAGE2"]                                   │
│       }],                                                             │
│       "clips":  [{                                                    │
│         "clip_id": int,                                               │
│         "arc_role": str (do plan),                                    │
│         "clip_prompt": str (200-450 palavras EN, continuous v3.1)    │
│       }]                                                              │
│     }                                                                 │
│   Validators:                                                         │
│     - validate_board_prompts() — anti-aging tokens ausentes,         │
│       word count 15-30, ref IDs corretos, ações refletem o          │
│       arc_role do plan, identidade NÃO redescrita no texto          │
│     - validate_clip_prompts() — seedance_lint (existente) +         │
│       PT-BR anchor presente, audio_opening/closing apropriados,     │
│       continuous v3.1 wording (NÃO "hard cut to"), word count       │
│       no diálogo dentro do plan                                      │
│     - judge_visual() — Sonnet judge sobre TODO o batch              │
└──────┬─────────────────────────────────────────────────────────────┘
       │
       ▼
Etapas 6-9  boards gen (Wavespeed gpt-image-2/edit) → clips gen
            (Wavespeed Seedance 2.0) → download → ffmpeg concat
            → SRT (mecânico, executor consome os prompts do plan)
```

### Paralelismo

- Calls 1 (plan) e 2 (character) rodam **concorrentes** assim que briefing carregar — não dependem uma da outra.
- Call 3 (visual) é **sequencial** após calls 1 + 2 + character keyframe gerado.
- Boards são gerados em paralelo dentro do limite `MAX_CONCURRENT_IMAGES`.
- Clips são gerados em paralelo dentro do limite `MAX_CONCURRENT_VIDEOS`.

### O que Python ainda decide (zero LLM)

- N clips? NÃO — LLM decide. Mas Python valida que N coerente com `briefing.video.duration_s` (heurística `N ≈ duration_s/8`, rejeita N totalmente fora — ex: N=20 pra vídeo de 30s).
- arc_role sequence? NÃO — LLM decide. Python valida que arc_roles ∈ enum canônico.
- POV/distance/tone? NÃO — LLM decide do enum. Python valida enum + band coverage agregado.
- Ambient audio? NÃO — LLM escolhe do enum sugerido (kitchen/living room/office/quiet room).
- `cut1_end`? Continua determinístico (`duration_s/2` arredondado a 0.5s) — placeholder no clip_prompt já vem do LLM mas Python verifica casamento.
- Upload catbox, gen image/video API calls, download, ffmpeg — totalmente mecânico Python.

---

## 4. Briefing v2 — schema expandido

> Fonte canônica (após implementação): `.claude/skills/douravita-ugc/references/specs/briefing-schema.yaml` v2.

### Campos legados (mantidos, retrocompat com v1)

```yaml
briefing_version: 2  # v1 ainda aceito; ausência → v1
slug: "<kebab-case identifier>"

personagem:
  age: <int 18-99>
  ethnicity: <string>
  hair: <string>
  outfit: <string>
  distinctive_features: <string, optional>
  vibe: <string, optional>

local:
  tipo: <string>           # "modern São Paulo apartment kitchen", etc
  paleta: <string>
  ancoras_visuais: <list[str]>   # 3-5 itens
  hora_do_dia: <string>

produto:
  nome: <string>
  formato: <string>
  imagem: <path relative to briefing.yaml>

video:
  duration_s: <int 15-220>
  brief: <string, livre>
  language: <string, default "pt-BR">

camera_strategy:
  clip_mode: "cadenced" | "continuous"   # default "continuous" em v2
  band_coverage: "enforce" | "warn" | "off"
  prev_board_ref: "off"   # único valor v1 — descontinuado em v2 (LLM decide)
```

### Campos novos v2 (todos opcionais — pipeline graceful sem)

```yaml
# Persona narrativa — texto livre pra LLM extrair gênero/idade exata/
# situação/voz. Sobrescreve briefing.personagem se presente. Permite
# fazer José Carlos sem ter que mexer no schema rígido legado.
persona_descricao: |
  Homem de 59 anos, casado há 35 anos, técnico em eletrônica aposentado.
  Mora em casa própria zona leste de SP. 3 filhos, 5 netos. Tom direto,
  não admite facilmente que está com problemas. Não usa "minha filha";
  usa "olha", "rapaz", "vou te falar uma coisa".

# Sinais narrativos que o LLM usa pra compor history → dialogue → visual.
angulo_emocional: |
  Ele achou que cansar pra brincar com os netos era "ficar velho". Tinha
  vergonha de admitir. Quer voltar a jogar bola com os mais novos no
  quintal sem ficar exausto.

# Objeções a contornar implicitamente no script.
objecoes:
  - "Já tentei suplemento, é tudo igual"
  - "É caro demais"
  - "Médico não recomendou"

# História real (1-3 parágrafos) — material de grounding pro arc.
historia_real: |
  Em janeiro de 2026, o José parou de jogar bola com os netos no
  quintal porque cansava no primeiro tempo. Em março começou a tomar
  creatina Douravita por insistência da esposa. Em abril fez 90 min
  de pelada com os netos sem parar. Foi a primeira vez em 3 anos.

# Voz literal — frases, vícios, expressões característicos do
# personagem. LLM usa como matéria-prima do diálogo.
voz_notes:
  - "Usa 'olha' como abertura de frase ('olha, te digo uma coisa...')"
  - "Diz 'rapaz' como interjeição"
  - "Diminutivo afetivo: 'energiazinha', 'forcinha'"
  - "Linguagem técnica simples: 'fui engrenando', 'voltei a render'"

# Diferenciais factuais do produto pra LLM citar (ANVISA-safe).
produto:
  diferenciais:
    - "200g, 40 doses, ~R$ 5 por dose"
    - "Creatina monohidratada micronizada"
    - "Sem adição de açúcar"
    - "Lote testado em laboratório independente"

# Cenas específicas que o LLM PODE usar como APPLY (mostra mudança
# concreta). LLM escolhe quais entrar no plan.
cenas_chave:
  - momento: "subir escada do prédio"
    antes: "parava no 2º andar"
    depois: "sobe direto até o 5º sem parar"
  - momento: "carregar sacolas do mercado"
    antes: "fazia 3 viagens do carro"
    depois: "faz 1 viagem só"
```

### Validações na Etapa 0 (atualizadas)

- `briefing_version` ausente ou `1` → trata como v1 (campos novos ignorados se vierem).
- `briefing_version: 2` → ativa Sonnet path; campos novos lidos; legados ainda obrigatórios (personagem/local/produto/video/camera_strategy).
- `persona_descricao` se presente coexiste com `personagem` legado — LLM usa `persona_descricao` como override semântico mas Python continua salvando `personagem` no state pra retrocompat.
- `cenas_chave[i].antes/depois`: ambos obrigatórios se `cenas_chave` presente.

---

## 5. System prompts — estrutura física

### Layout no repositório

```
.claude/skills/douravita-ugc/
└── references/
    └── prompts/
        ├── system/                  # NOVO — system prompts versionados
        │   ├── _core_voice.md       # ~800 tokens, compartilhado nos 3
        │   ├── plan.md              # ~3-4k tokens — system pesado
        │   ├── character.md         # ~2k tokens
        │   └── visual.md            # ~3k tokens (boards + clips)
        └── archive/                 # documentação humana (não runtime)
            ├── character.md         # ex-template (read-only doc)
            ├── boards.md            # ex-template (read-only doc)
            ├── clips.md             # ex-template (read-only doc)
            └── monologue.md         # ex-template (read-only doc)
```

Os 4 templates antigos em `references/prompts/{character,boards,clips,monologue}.md` viram **documentação histórica** (movidos pra `archive/`). Não são lidos em runtime pelo Python — apenas referência pra humano entender a calibração herdada.

### Loader (`scripts/steps/_prompts.py` reescrito)

```python
# Substitui o loader antigo de templates + .format().
# Agora carrega 3 strings finais (1 por fase) que vão como system message
# pro Sonnet.

PHASES: Final[tuple[str, ...]] = ("plan", "character", "visual")

def load_system_prompt(phase: str) -> str:
    """Concatena _core_voice + phase block, retorna string única.

    Cache no import (não recarrega mid-run); hot-edit em dev exige restart.

    Raises:
      FileNotFoundError: arquivo faltando.
      PromptLoadError: phase inválida.
    """
    if phase not in PHASES:
        raise PromptLoadError(f"phase desconhecida: {phase}")
    core = (_PROMPTS_DIR / "system" / "_core_voice.md").read_text(encoding="utf-8")
    block = (_PROMPTS_DIR / "system" / f"{phase}.md").read_text(encoding="utf-8")
    return core.rstrip() + "\n\n---\n\n" + block.lstrip()
```

### Conteúdo de `_core_voice.md` (~800 tokens)

Carrega o que é UNIVERSAL à marca, agnóstico a gênero/idade:

- Sobre a marca (longevidade ativa, NÃO menopausa, NÃO anti-aging cosmético).
- Sobre o target amplo (55-75, mix M/F 68/32, classe média, plataformas).
- Voz Douravita: amigo de confiança científico-empoderador.
- Enquadramento positivo: recuperar/resgatar/retomar (vs "começar do zero").
- Vocabulário PROIBIDO (`idoso`, `terceira idade`, `velho`, `velhice`, `vovó`, `aposentado` como identidade, `suplemento para idosos`, `"na sua idade..."`, anglicismos de influencer, saudações de abertura, adjetivos editoriais).
- ANVISA proibido (`cura`, `trata`, `elimina`, `milagre`, `garantido`, `previne <doença>`, `substitui medicamento`).
- Vocabulário REAL do avatar (dores: "não tenho mais pique", "meu corpo não obedece"; desejos: "energia pros netos", "viajar ainda"; "Se Deus quiser").
- Pontuação como instrução prosódica (vírgula/ponto/reticências/travessão/exclamação/interrogação).
- Frames emocionais profundos (não verbalizar — só ressoar).

Conteúdo completo gravado no spec na seção §11 (Appendix A).

### Conteúdo de `plan.md` (~3-4k tokens)

System prompt pesado — o playbook destilado:

1. **Posição do LLM** — "Você é o diretor de pipeline UGC Douravita. Lê briefing e devolve plano completo do vídeo. Não escreve prompts finais ainda; só estrutura + dialogue."
2. **Estrutura do briefing v2** que vai chegar no user message — cada campo explicado.
3. **Catálogo de arc_roles** — 9 valores canônicos com semântica de quando usar cada um.
4. **Catálogo de POV+distância** — vira sugestão documentada por arc_role com heurísticas, NÃO law.
5. **Regra de band coverage** — TIGHT/MID/WIDE no agregado quando N≥2.
6. **Regra de N e ritmo** — heurística `N ≈ duration_s/8`, com flexibilidade.
7. **Regra de word count + speech density** — 15-22 palavras por chunk, ~2.5 pal/s.
8. **Tone enum** + heurística de escolha emocional.
9. **Continuidade entre clips** — semântica, não palavra cortada, sem "Aí/Então" como abertura.
10. **Vocabulário de câmera** (camera_motion derivado de POV — SELFIE = micro-shake; TRIPOD = static).
11. **2-3 exemplos few-shot completos** — planos para briefings variados (creatina pra Maria, ômega pra José, colágeno pra Maria) mostrando como briefing diferente dispara estrutura diferente.
12. **Output schema descrito em prosa + JSON schema literal**.

### Conteúdo de `character.md` (~2k tokens)

- Tarefa: produzir UMA STRING final pro `gpt-image-2/text-to-image`, 80-120 palavras em inglês.
- Estrutura sugerida (não literal) baseada no template histórico calibrado.
- **Beauty floor obrigatório**: "naturally beautiful, warm friendly face, vibrant approachable" (load-bearing por smoke).
- **Anti-aging tokens proibidos** (lista derivada do `references/prompts/character.md` atual — `flawless`, `radiant`, `well-maintained`, `salt-and-pepper`, idade explícita, etc).
- **UGC anchor obrigatório literal**: `iPhone front-facing camera, arm's length, natural phone-sensor grain, no retouch`.
- **Modesty constraints**: gola fechada, manga ≥ cotovelo, sem decote.
- 2-3 exemplos few-shot.

### Conteúdo de `visual.md` (~3k tokens)

- Tarefa: produzir prompts finais pra TODOS boards + clips em uma chamada.
- **Boards (gpt-image-2/edit)**: 15-30 palavras EN, refs `IMAGE1=character` + `IMAGE2=product`, NÃO redescrever identidade.
- **Clips (Seedance 2.0)**: ~200-450 palavras EN, continuous v3.1 (1 take 8s, sem hard cut interno, transição visual natural).
- **PT-BR anchor literal** (load-bearing por smoke 2026-05-19).
- **Camera motion strings literais** por POV (STATIC vs SUBTLE_SWAY).
- **Audio opening/closing** — 1º clip tem intake of breath; intermediário começa em 0.0s; último sustenta ending pose por 1s.
- **Failure modes F1-F7** (identity drift, motion stack, element invention, etc) — counter-patterns documentados.
- **Closing block negativo obrigatório**: `No background music, no narration voiceover, no on-screen captions, no text overlay`.
- 2 exemplos few-shot completos.

---

## 6. Output schemas — JSON Schema enforçado via OpenRouter `response_format`

### Phase=plan

```json
{
  "type": "object",
  "required": ["n_clips", "rationale", "chunks"],
  "additionalProperties": false,
  "properties": {
    "n_clips": {"type": "integer", "minimum": 1, "maximum": 30},
    "rationale": {"type": "string", "minLength": 20, "maxLength": 800},
    "chunks": {
      "type": "array",
      "minItems": 1,
      "maxItems": 30,
      "items": {
        "type": "object",
        "required": ["board_id", "arc_role", "dialogue_pt_br", "tone",
                     "estimated_seconds", "visual_action", "ambient_audio",
                     "slot1", "slot2"],
        "additionalProperties": false,
        "properties": {
          "board_id": {"type": "integer", "minimum": 1},
          "arc_role": {
            "type": "string",
            "enum": ["HOOK","HOOK+SETUP","SETUP","MAIN","REVEAL",
                     "APPLY","APPLY+CLOSER","CLOSER","FULL_ARC"]
          },
          "dialogue_pt_br": {"type": "string", "minLength": 10, "maxLength": 280},
          "tone": {
            "type": "string",
            "enum": ["warm","confiding","pleasantly surprised",
                     "quietly confident","gently inviting"]
          },
          "estimated_seconds": {"type": "number", "minimum": 3, "maximum": 15},
          "visual_action": {"type": "string", "minLength": 20, "maxLength": 250},
          "ambient_audio": {"type": "string", "minLength": 5, "maxLength": 150},
          "slot1": {"$ref": "#/$defs/slot"},
          "slot2": {"$ref": "#/$defs/slot"}
        }
      }
    }
  },
  "$defs": {
    "slot": {
      "type": "object",
      "required": ["pov","distance","action","hand_allocation","emotional_beat"],
      "additionalProperties": false,
      "properties": {
        "pov": {"type": "string", "enum": ["SELFIE","TRIPOD"]},
        "distance": {
          "type": "string",
          "enum": ["TIGHT_CLOSE_UP","MEDIUM_CLOSE_UP","MEDIUM","MEDIUM_WIDE",
                   "THREE_QUARTER","FULL_BODY_WIDE","MACRO"]
        },
        "action": {"type": "string", "minLength": 10, "maxLength": 200},
        "hand_allocation": {"type": "string", "minLength": 10, "maxLength": 200},
        "emotional_beat": {"type": "string", "minLength": 3, "maxLength": 80}
      }
    }
  }
}
```

### Phase=character

```json
{
  "type": "object",
  "required": ["character_prompt"],
  "additionalProperties": false,
  "properties": {
    "character_prompt": {
      "type": "string",
      "minLength": 200,
      "maxLength": 1200
    }
  }
}
```

### Phase=visual

```json
{
  "type": "object",
  "required": ["boards", "clips"],
  "additionalProperties": false,
  "properties": {
    "boards": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": ["board_id","arc_role","board_prompt","refs"],
        "additionalProperties": false,
        "properties": {
          "board_id": {"type": "integer", "minimum": 1},
          "arc_role": {"type": "string"},
          "board_prompt": {"type": "string", "minLength": 30, "maxLength": 400},
          "refs": {
            "type": "array",
            "items": {"type": "string", "enum": ["IMAGE1","IMAGE2"]},
            "minItems": 1,
            "maxItems": 2
          }
        }
      }
    },
    "clips": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": ["clip_id","arc_role","clip_prompt"],
        "additionalProperties": false,
        "properties": {
          "clip_id": {"type": "integer", "minimum": 1},
          "arc_role": {"type": "string"},
          "clip_prompt": {"type": "string", "minLength": 400, "maxLength": 4000}
        }
      }
    }
  }
}
```

Provider notes:
- **Anthropic via OpenRouter** suporta `response_format: {type:"json_schema", json_schema: {...}}` (passthrough). Use.
- Caso o provider não suporte (não-Anthropic), fallback: incluir schema no system prompt + regex extract + validar Python.

---

## 7. Validators — 2 layers

### Layer 1: Python lints determinísticos

Arquivo novo: `scripts/lint/plan_lint.py`, `scripts/lint/character_lint.py`, `scripts/lint/visual_lint.py`. `scripts/lint/seedance_lint.py` (existente) é reusado dentro de `visual_lint`.

#### `validate_plan(plan: dict, briefing: dict) -> tuple[bool, list[str]]`

Checks:
1. **Schema enforced** — já garantido pelo `response_format`; defesa em profundidade aqui.
2. **N coerência com duração** — `abs(plan.n_clips - round(briefing.video.duration_s / 8)) ≤ 2`.
3. **Word count por chunk** — `15 ≤ len(dialogue_pt_br.split()) ≤ 22`.
4. **Total word count** — `total_words ∈ [duration_s × 1.5, duration_s × 2.5]`.
5. **Banned phrases** — itera lista carregada de `_core_voice` (ANVISA + influencer + anti-aging). Zero tolerância.
6. **PT-BR tokens** — sem `tu/estás/lê-se/cá/moço/rapariga` (PT-PT). Sem `idoso/velho/terceira idade/vovó` (anti-target).
7. **English contamination** — palavras inglesas fora da whitelist {whatsapp/site/show/internet}.
8. **First-word "Eu" cap** — ≤ 30% dos chunks.
9. **Camera motion-POV consistency** — slot1.pov=SELFIE implica certas motions só (validação implícita via system prompt — Python só checa que pov/distance estão no enum).
10. **Band coverage agregado** — quando N≥2, união de `slot1.distance.band ∪ slot2.distance.band` cobre `{TIGHT,MID,WIDE}`. Reusar `camera_table.validate_band_coverage`.
11. **arc_role enum** — já enforced por schema; defesa.
12. **board_id contiguidade** — 1..N sem buracos.
13. **estimated_seconds soma coerente** — `abs(sum - duration_s) ≤ duration_s × 0.15`.
14. **visual_action contém objeto/produto** — heurística regex: `visual_action.lower()` deve mencionar `briefing.produto.nome` OU substantivo concreto de `briefing.local.ancoras_visuais`.

Returns `(passed, violations)`. `passed = True` sse `violations == []`.

#### `validate_character_prompt(prompt: str) -> tuple[bool, list[str]]`

Checks:
1. **Beauty floor presente** — substring match (case-insensitive) em pelo menos UM de: `naturally beautiful`, `attractive`, `warm friendly face`, `vibrant approachable`.
2. **UGC anchor literal presente** — substring exato: `iPhone front-facing camera`, `phone-sensor grain`, `no retouch`.
3. **Modesty preservada** — substring de pelo menos UM: `crewneck`, `closed neckline`, `modest`, `long-sleeve`, `three-quarter sleeve`.
4. **Anti-aging tokens proibidos** — zero match em: `flawless`, `radiant`, `glowing skin`, `cinematic`, `professional headshot`, `model-quality`, `salt-and-pepper`, `Globo novela`, `advertising-campaign-grade`, `NOT a grandmother`, número de idade isolado `\b(5[5-9]|6\d|7\d)-year-old\b`.
5. **Sem produto na mão** — substring proibido: `holding the product`, `with the bottle`, `with the jar`. Produto entra só nos boards.
6. **No on-image text** — substring: `no on-image text`, `no watermark`, `no logo`.
7. **Word count** — 70-150 palavras.

#### `validate_board_prompts(boards: list[dict], plan: dict) -> tuple[bool, list[str]]`

Para cada board:
1. **Word count** — 15-30 palavras no `board_prompt`.
2. **Anti-aging tokens ausentes** — mesma lista do character.
3. **Identidade não redescrita** — zero match em: `\d{2}-year-old`, `Brazilian woman`, `with chestnut hair`, `warm hazel eyes`, `mole on cheek`, `senior woman`, `older lady`.
4. **Refs corretas** — `refs ⊆ {IMAGE1, IMAGE2}`, exatamente como o `plan.chunks[k].slot1` implicaria (boards com produto → IMAGE2 presente; sem produto → só IMAGE1).
5. **arc_role bate com plan** — `boards[k].arc_role == plan.chunks[k].arc_role`.
6. **Frame integrity guards** — substring proibido: `split-screen`, `grid 2x2`, `storyboard sheet`, `multiple panels`.
7. **9:16 + framing literal** — substring: `9:16` E pelo menos UM de `phone-selfie` / `phone-on-tripod`.

#### `validate_clip_prompts(clips: list[dict], plan: dict) -> tuple[bool, list[str]]`

Para cada clip:
1. **PT-BR anchor presente** — substring exato: `Brazilian Portuguese (pt-BR)`, `natural São Paulo accent`, `articulating each word distinctly`, `NOT European Portuguese`.
2. **Dialogue match** — string `plan.chunks[k].dialogue_pt_br` aparece literal em `clip_prompt`.
3. **Continuous v3.1 wording** — substring presente: `Single continuous take`, `NO hard cut`, `NO scene change`. Substring ausente: `Hard cut to.` (cadenced morreu).
4. **Audio opening/closing** — substring `intake of breath` no primeiro clip; ausente nos intermediários; substring `holds her ending pose` no último.
5. **Closing block negativo presente** — substring: `No background music`, `no narration voiceover`, `no on-screen captions`, `no text overlay`.
6. **Word count** — 200-450 palavras.
7. **Camera motion consistente com POV** — se `slot1.pov=SELFIE`, prompt deve conter `slight natural handheld micro-shake` literal; se `slot1.pov=TRIPOD`, deve conter `locked-off on tripod, completely static`.
8. **`seedance_lint.py` existente** — chamar e propagar exit code.
9. **Sem CAPS no diálogo** — extrair string entre aspas duplas após `She speaks the dialogue line below ... :`, regex `[A-Z]{2,}` deve não bater (exceto siglas legítimas como WhatsApp).
10. **Sem anti-slop** — substring proibido: `epic`, `stunning`, `cinematic`, `dramatic`, `dynamic`, `mesmerizing`.

### Layer 2: LLM judge (Sonnet 4.6)

Após Layer 1 pass, chamar Sonnet com prompt judge específico por fase:

```
SYSTEM (~400 tokens):
Você é o revisor crítico do pipeline UGC Douravita. Recebe um {plan|character_prompt|visual_batch} gerado e DEVOLVE:
- score: 0-10 (inteiro)
- verdict: "approve" | "reject"
- violations: lista de strings descrevendo problemas semânticos que regex não pega
- rationale: 1-3 frases explicando o score

Reject SE:
- voz não bate com o avatar declarado no briefing (ex: linguagem feminina pra persona masculina)
- dialogue não tem fluxo narrativo coerente (clipes parecem desconectados semanticamente)
- visual_action genérico ("standing in kitchen holding product" em mais de 1 board)
- tone enum tecnicamente correto mas emocionalmente inconsistente com o brief
- arc_role sequence não conta uma história (ex: HOOK seguido de APPLY+CLOSER sem REVEAL)

Approve SE score ≥ 7.

USER:
Briefing: <briefing snapshot relevante>
Output gerado: <plan | character_prompt | visual batch>
```

Output schema do judge:
```json
{
  "score": {"type": "integer", "minimum": 0, "maximum": 10},
  "verdict": {"type": "string", "enum": ["approve","reject"]},
  "violations": {"type": "array", "items": {"type": "string"}},
  "rationale": {"type": "string"}
}
```

**Retry policy:**
- Layer 1 fail → 1 retry com `violations` como feedback no user message. Segundo fail → aborta com exit code 6 (`PlanValidationError`, `CharacterPromptError`, `VisualPromptError`).
- Layer 2 fail (verdict=reject) → 1 retry com judge `violations` + `rationale` como feedback. Segundo fail → aborta com exit code 6.
- Total max calls por fase = 4 (2 generation + 2 judge). Stop early se primeira tentativa já passar ambas.

---

## 8. Transport — OpenRouter

Arquivo refatorado: `scripts/steps/monologue.py::_call_llm_openrouter` vira módulo standalone `scripts/api/llm.py` com 1 função pública.

### Função pública

```python
def call_llm(
    *,
    phase: Literal["plan", "character", "visual", "judge"],
    user_prompt: str,
    response_schema: dict | None = None,
    model: str | None = None,
    max_tokens: int = 4096,
    use_cache: bool = True,
) -> dict | str:
    """Single entry point para Sonnet/qualquer modelo via OpenRouter.

    - Carrega system prompt via load_system_prompt(phase).
    - Aplica cache_control automático se model começa com 'anthropic/'.
    - Envia response_format json_schema quando schema fornecido.
    - Retorna dict (JSON parsed) se schema; senão str.

    Raises:
      LLMError em qualquer falha não-recoverable (5xx, malformed,
      auth, schema violation persistente).
    """
```

### Headers

```python
{
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json",
    "HTTP-Referer": "https://douravita.com.br",
    "X-Title": "douravita-ugc",
    "anthropic-beta": "prompt-caching-2024-07-31",  # quando provider=anthropic
}
```

### Payload

```python
{
    "model": model or os.environ.get("OPENROUTER_MODEL", "anthropic/claude-sonnet-4.6"),
    "messages": [
        {
            "role": "system",
            "content": [
                {
                    "type": "text",
                    "text": system_prompt,
                    "cache_control": {"type": "ephemeral"}   # 5min TTL
                }
            ]
        },
        {"role": "user", "content": user_prompt}
    ],
    "max_tokens": max_tokens,
    "response_format": {"type": "json_schema", "json_schema": {"name": phase, "schema": response_schema, "strict": True}}  # quando schema
}
```

### Modelos suportados (env override)

```
OPENROUTER_MODEL=anthropic/claude-sonnet-4.6  # default
OPENROUTER_MODEL=anthropic/claude-opus-4-7    # premium
OPENROUTER_MODEL=google/gemini-pro-1.5        # experimental
OPENROUTER_MODEL=openai/gpt-4o                # experimental
```

Cache só ativa em modelos `anthropic/*`. Em outros, `cache_control` é dropped silently.

### Fallback

Sem fallback transparent. Se OpenRouter falhar (5xx, rate limit, network), aborta com `LLMError` (exit code 3 — `APIError`). Pipeline pode ser retomado via `--resume` quando OpenRouter voltar.

---

## 9. Migration plan

### Fase 0 — preparação (zero impact)

1. Escrever `_core_voice.md`, `plan.md`, `character.md`, `visual.md` em `references/prompts/system/`.
2. Mover `references/prompts/{character,boards,clips,monologue}.md` pra `references/prompts/archive/`.
3. Adicionar `briefing_version: 2` ao schema; deixar v1 default.
4. Implementar `scripts/api/llm.py` com `call_llm()`.
5. Implementar `scripts/lint/{plan,character,visual}_lint.py`.

### Fase 1 — paths novos com feature flag

Adicionar env var `UGC_DYNAMIC_PROMPTS=true|false` (default `false`). Quando `true`:

- `steps/monologue.py` → `steps/plan.py` (renome semântico): chama `call_llm(phase="plan")` em vez do prompt antigo.
- `steps/character.py`: chama `call_llm(phase="character")` antes do gpt-image-2; o output substitui `build_character_prompt()`.
- `steps/boards.py` + `steps/clips.py`: ambos passam a consumir `state.visual_prompts` (output da Call 3) em vez de `build_board_prompt()` / `build_clip_prompt()`.

### Fase 2 — smoke real

Rodar 3 briefings calibrados:
- Briefing A: Cristina creatina (legacy, controle).
- Briefing B: José Carlos creatina (persona masculina nova).
- Briefing C: Maria Aparecida ômega-3 (diferente produto, mesma persona feminina).

Métrica de sucesso:
- 3/3 pipelines completam até `final.mp4` sem aborto.
- Custo total dos 3 ≤ $50 (~$13 cada média).
- Visual review humano: 3/3 vídeos parecem distintos (vs hoje onde tudo sai com mesma cadência).
- Áudio PT-BR claro, lip-sync aceitável, sem palavras cortadas no boundary entre clips.
- Vocabulário proibido (`idoso`, `vovó`, `velho`) zero ocorrências em todos os 3.

### Fase 3 — flip default

Após smoke OK, flip `UGC_DYNAMIC_PROMPTS=true` no default. Manter env override pra rollback. Após 2 semanas em produção sem incidente, remover o feature flag e o código legado.

### Fase 4 — limpeza

- Deletar `scripts/steps/_prompts.py` (loader antigo).
- Deletar `build_character_prompt`, `build_board_prompt`, `build_clip_prompt`, `build_monologue_user_prompt`.
- Deletar `references/prompts/archive/` (mover pro git history se quiser preservar).
- Atualizar SKILL.md removendo qualquer menção a templates.
- Atualizar testes.

---

## 10. Riscos e open questions

### R1 — Custo de LLM cresce 3x

Antes: 1 monologue call (~$0.02). Agora: 3 calls + 3 judge calls = 6 chamadas (~$0.15-0.30 dependendo de Opus vs Sonnet). Em batch de 50 vídeos = ~$15 extra só de LLM.

**Mitigação:** prompt caching cobre 80%+ do input das 3 calls (system prompt é fixo). Judge calls usam mesmo system → cache hit. Custo efetivo deve ficar ~$0.05-0.10/vídeo após cache warm. Aceitável dado que Wavespeed é o gargalo de custo ($3-13/vídeo).

### R2 — Sonnet 4.6 ignora schema constraints

`response_format: json_schema strict` é relativamente novo no Anthropic via OpenRouter. Pode haver caso onde retorna texto malformado.

**Mitigação:** validator Layer 1 detecta + 1 retry. Se falhar persistentemente em algum schema, downgrade pra `response_format: json_object` + parse manual.

### R3 — Calibração visual degrada

Hoje os 4 templates têm meses de smoke (~$116 só em iteração). Sonnet pode inventar combinações que sabemos que falham (ex: `MACRO TRIPOD` slot1 vira foto travada — confirmado em smoke 2026-05-19 v2 era exatamente isso).

**Mitigação:** Layer 1 lints capturam tokens-gatilho (anti-aging, anti-MACRO-TRIPOD-isolated, anti-slop). Layer 2 judge avalia coerência semântica. Smoke da Fase 2 valida 3 briefings reais antes de flip default.

### R4 — Briefing v2 explode em campos

Adicionar 6 campos novos pode virar atrito pro humano preencher. Briefing fica longo, intimidador.

**Mitigação:** todos novos são opcionais. Briefing v1 ainda funciona (LLM trabalha com menos sinal, qualidade cai mas pipeline não quebra). Documentar exemplos canônicos pra copy-paste.

### R5 — Judge LLM apresenta bias / lenient

Judge usando mesmo modelo (Sonnet 4.6) pode ser leniente com outputs do próprio modelo.

**Mitigação:** monitorar score distribution após Fase 2 smoke. Se 100% dos plans recebem 9-10, ajustar prompt do judge (mais critical) ou trocar judge pra Opus 4.7 (modelo diferente).

### R6 — Loss de auditoria humana

Templates atuais são lidos por humanos em PRs. System prompts ficam num arquivo grande — barreira maior pra review.

**Mitigação:** PRs que mudam `system/*.md` exigem aprovação humana + smoke run num briefing canônico antes de merge. Adicionar `references/prompts/system/CHANGELOG.md` documentando cada mudança.

### Open question — OQ1: Continuous v3.1 vs cadenced?

Spec assume continuous v3.1 (1 take, 8s, sem hard cut interno). Mas cadenced v2 ainda está documentado e o `seedance_lint.py` provavelmente exige `Hard cut to.` literal em alguns paths.

**Resolver antes da implementação:** auditar `seedance_lint.py` + smoke 2026-05-19 results. Decidir oficialmente qual modo é canônico e atualizar consistente.

### Open question — OQ2: Cache TTL — 5min ou 1h beta?

5min TTL é default. Anthropic beta 1h cache exige header diferente. Pipeline real roda em rajadas (10 vídeos em ~30min) — 1h cache amortiza melhor.

**Resolver:** medir tempo médio entre runs em produção. Se >10min entre vídeos, ativar 1h beta.

### Open question — OQ3: Visual call em batch ou por clip?

Call 3 hoje propõe 1 chamada que devolve N boards + N clips. Para N=15 (vídeo 220s), output JSON ~50k tokens — perto do limite. Alternativa: 1 call por clip, paralelizada.

**Resolver:** medir output_tokens médio em smoke. Se >30k, splittar em sub-batches por arc_role group.

---

## 11. Appendix A — conteúdo completo de `_core_voice.md`

```markdown
# Sobre a marca Douravita

Douravita é marca brasileira de suplementos focada em LONGEVIDADE ATIVA — não é anti-envelhecimento cosmético, não é cura, não é "para idosos". É sobre recuperar pique, resgatar disposição, retomar autonomia.

# Sobre o target

Brasileiros 55-75 anos, foco 58-65. Mix homens e mulheres (68% F / 32% M). Classe média / média-alta. Aposentados ou pré-aposentados. SP, RJ, MG, RS, PR. Renda R$ 2.800-7.500/mês. WhatsApp e Facebook são onde vivem.

A persona específica de cada vídeo (gênero, idade exata, situação, voz própria) vem do `briefing.personagem` + `briefing.persona_descricao` + `briefing.voz_notes`. Você lê esses campos e adapta tom/linguagem/vocabulário pra aquela pessoa concreta.

# Voz Douravita (regra dura)

A Douravita fala como AMIGO DE CONFIANÇA que sabe de saúde — não médico distante, não vendedor, não empresa corporativa. Empático + científico em português + empoderador. Nunca infantilizante, nunca alarmante, nunca milagroso.

Enquadramento positivo de transformação:
- "recuperar pique" (não "ganhar pique")
- "resgatar disposição" (não "começar a ter")
- "retomar autonomia"
- "voltar a fazer o que sempre fez"

# Vocabulário PROIBIDO (zero tolerância)

Termos que humilham ou medicalizam a rendição:
- "idoso", "terceira idade", "velhice", "velho", "vovó"
- "aposentado" como identidade (é status, não quem a pessoa é)
- "suplemento para idosos"
- "Na sua idade...", "na sua fase", "para pessoas como você", "na sua condição"

Anglicismos de influencer:
- "obcecada", "game changer", "must-have", "top", "vibe", "amando isso"

Saudações de abertura:
- "Oi pessoal", "Olá", "E aí galera" — clip começa direto na frase

Adjetivos editoriais (degradam realismo UGC):
- "flawless", "radiant", "stunning", "cinematic", "professional headshot"

# ANVISA (proibido absoluto)

- "cura", "trata", "elimina doença", "milagre", "garantido"
- "previne <doença específica>", "substitui medicamento"
- "Aproveita enquanto pode" (implica que o tempo está acabando)

PODE: experiência pessoal, sensação, disposição, ânimo, autonomia.

# Vocabulário REAL do avatar (matéria-prima do diálogo)

DORES (use literal quando couber):
- "Não tenho mais pique"
- "Estou sem energia"
- "Meu corpo não obedece"
- "Estou ficando gagá"
- "Acordo cansado(a) sem motivo"
- "Cansa rápido ao subir escada"
- "Estou virando um traste"
- "Se Deus quiser"

DESEJOS:
- "Energia para brincar com os netos"
- "Acordar disposto(a) todo dia"
- "Independência, não depender dos filhos"
- "Viajar ainda"
- "Voltar a fazer o que sempre fez"

# Pontuação como instrução prosódica

- ',' = pausa breve
- '.' = pausa média, voz baixa no fim
- '...' = suspensão longa, hesitação, antes de revelação
- '—' = inflexão de revelação, corte abrupto
- '!' = ênfase (máx 1-2/chunk)
- '?' = inflexão ascendente, pergunta retórica

Ênfase via posição (fim de frase / após pausa), NUNCA via CAPS.

# Frames emocionais profundos (não verbalizar — só ressoar)

- Medo de virar invisível em vida
- Reconquista de poder pessoal (matriarca/provedor de volta)
- Imortalidade simbólica (ser lembrado como exemplo)
- Revanche contra o tempo
```

---

## 12. Appendix B — Decisão D2 histórico

D2 passou por revisão durante o brainstorming. Primeira versão era "Hard rules — LLM só preenche slots (orquestrador escolhe arc_role/POV/distance/tone)". Ian rejeitou: *"se for deterministico vai ser tudo muito igual; a llm tem que saber oq ela ta fazendo"*. Revisada pra "LLM-as-orchestrator" — Sonnet decide N, sequence, slots, tone, dialogue, visual_action; Python valida via schema enum + lints.

Hard gates que sobreviveram (não-negociáveis, enforced via JSON Schema ou validator):
- arc_role ∈ enum 9-valor
- pov ∈ {SELFIE, TRIPOD}
- distance ∈ enum 7-valor
- tone ∈ enum 5-valor
- 15 ≤ dialogue word count ≤ 22
- banned phrases zero
- band coverage TIGHT+MID+WIDE quando N≥2
- beauty floor + modesty no character_prompt
- camera_motion casa com pov (SELFIE → micro-shake; TRIPOD → static)

LLM tem liberdade total no TEXTO (escolha de palavras, ordem narrativa, ângulo emocional) e nas combinações estruturais dentro dos enums (qual POV pra qual arc_role, qual distance pra qual momento).

---

## 13. Next step

Após Ian revisar este spec e aprovar:

1. **Spec self-review loop** (brainstorming skill) — auto-check de placeholders, contradições, ambiguidade, scope.
2. **User review gate** — Ian aprova o spec por escrito.
3. **Invoke `superpowers:writing-plans`** — vira plano de execução com tasks atômicas, dependências, dryrun, e gates de smoke.
4. **Implementação em waves** — Fase 0 → 1 → 2 → 3 → 4 conforme §9.

Não implementar sem aprovação explícita.
