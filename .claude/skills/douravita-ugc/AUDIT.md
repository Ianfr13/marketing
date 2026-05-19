# Audit — douravita-ugc skill

> Audit feito em 2026-05-18 contra padrões skill-creator (`/root/.claude/skills/skill-creator/SKILL.md`) + convenções Claude Code, comparando com skills-irmãs (`generate-ad`, `advertorial-copy`) deste mesmo repo.

---

## Sumário executivo

- **Estrutura geral está sólida.** SKILL.md (247 linhas) cabe no orçamento (~500) e funciona como hub de navegação; progressive disclosure está bem desenhado em três camadas (frontmatter → SKILL.md → references/{prompts,specs}).
- **YAML frontmatter é exemplar** — description é pushy, lista 13+ gatilhos positivos, 5 anti-gatilhos com skills concorrentes nomeadas, inclui regra de desambiguação UGC vs VSL. É a frontmatter mais bem calibrada das três skills do repo.
- **Dois bugs duros de cross-reference que precisam atenção:** (a) `references/INDEX.md` está desatualizado — não lista `camera-playbook.md`, `speech-quality.md`, `prompts/*.md` nem `specs/*.md` (7 arquivos faltando); (b) `scripts/.env.example` e `scripts/config.py` ainda dizem `HIGGSFIELD_API_KEY` enquanto todo o resto migrou para `LUMA_AGENTS_API_KEY` + `WAVESPEED_KEY` — vai quebrar o pipeline assim que alguém implementar.
- **Vocabulário slot/sheet ainda vaza em arquivos vivos.** Decisão 3 fala "drop em definitivo de slot/sheet", mas `references/decisions.md` (log histórico) e `references/opening-examples.md` reusam "slot" sem flag de deprecação, `references/camera-playbook.md` usa "Slot 1/2/3" como vocabulário ativo, e até `references/specs/contracts.md` e `references/prompts/boards.md` falam em "slot 1 / slot 2 / slot 3" como rótulo de refs (o que é semanticamente diferente de "slot 9:16 dentro de canvas 16:9", mas o glossário não distingue → colisão).
- **Scripts são esqueletos puros** — 13 arquivos Python, todos ≤8 linhas, cada um com docstring apontando spec + `# TODO`. Layout correto, mas `api/higgsfield.py` ainda existe (deveria ser `lumalabs.py` + `wavespeed.py` conforme MIGRATION.md e specs). Não dá pra rodar `python scripts/skill.py` hoje.
- **Sem evals/** — skill tem outputs verificáveis (MP4 + SRT + state.json) e bate o critério skill-creator para incluir test cases, mas não há `evals/evals.json`. Aceitável enquanto o pipeline não estiver implementado, mas deveria ser planejado.

---

## A. YAML frontmatter

- ✓ `name: douravita-ugc` bate com folder
- ✓ `description` muito robusta (~12 linhas efetivas) — provavelmente a melhor do repo: 13+ gatilhos positivos ("gerar vídeo UGC", "criar UGC", "review talking-head", nomes de provider Lumalabs/uni-1-max/Wavespeed/Seedance, suplementos específicos), 5 subcomandos como triggers, 5 anti-gatilhos com skills concorrentes nomeadas (generate-ad, vsl-copywriting, advertorial-copy, email-sequence, canais), e regra explícita de desambiguação UGC vs VSL ("UGC é curto 15-220s com 1 criadora; VSL é vídeo longo 5min+ com narrador").
- ✓ `argument-hint: "[subcomando] [args]"` presente
- ✓ `allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Task` — mesmo conjunto de `generate-ad`. Mínimo razoável para um orquestrador que invoca subagentes e roda Python.

**Issues:** nenhum. Frontmatter é referência para outras skills.

---

## B. Progressive disclosure

- ✓ SKILL.md = 247 linhas — bem abaixo do teto de 500.
- ✓ Camadas hierárquicas: SKILL.md → `references/` (15 docs flat) → `references/prompts/` (4 templates) → `references/specs/` (3 contratos canônicos).
- ✓ SKILL.md é navegação, não conteúdo — cada seção curta aponta para o doc detalhado.
- ⚠️ Arquivos grandes (>300 linhas) sem TOC explícito:
  - `references/orchestrator-spec.md` (995L) — abre com seção "Arquitetura geral" mas não tem TOC navegável.
  - `references/specs/contracts.md` (1088L) — tem `## Sumário` em tabela na linha 11 (✓ bom).
  - `references/specs/decisions.md` (821L) — tem `## Sumário de decisões` (✓ bom).
  - `references/claude-code-guide.md` (923L), `references/camera-playbook.md` (770L), `references/speech-quality.md` (713L), `references/production-gaps.md` (673L), `references/pipeline-overview.md` (611L) — todos passam de 500L sem TOC explícito.
- ✓ SKILL.md aponta com guidance ("MUST READ antes de gerar qualquer board ou clip" em INDEX.md sobre camera-playbook).

**Issues:**
- Adicionar TOC no topo dos 5 arquivos sem TOC (orchestrator-spec, claude-code-guide, camera-playbook, speech-quality, production-gaps, pipeline-overview).
- `references/claude-code-guide.md` (923L) é o maior. Considerar dividir.

---

## C. File organization

- ✓ Diretório segue a convenção Claude Code: `SKILL.md` na raiz, `references/`, `scripts/`. Não tem `assets/` (não precisa — vídeos finais saem em `output/`).
- ✓ `INDEX.md` existe em `references/`.
- ⚠️ `scripts/` tem entry point claro (`skill.py`) mas:
  - `api/higgsfield.py` (6 linhas) é vestigial — MIGRATION.md e specs/contracts.md já apontam para `api/lumalabs.py` + `api/wavespeed.py`. Esses dois arquivos **não existem ainda**.
  - `api/__init__.py` tem só `"""Camada de API — seleciona implementação real ou mock conforme MOCK_MODE."""` (1 linha). OK como stub.
  - Falta `api/tmpup.py` (referenciado em `specs/contracts.md` para `host_public_url`) e `steps/nsfw_retry.py` (referenciado em `specs/contracts.md` para os 3 tiers de NSFW retry) e `steps/_prompts.py` (referenciado para `_load_prompt_template`).
- ✓ `source/` (16 docs, 8059L total) imutável, claramente separado do material vivo.

**Issues:**
- Arquivos planejados mas ausentes em `scripts/`: `api/lumalabs.py`, `api/wavespeed.py`, `api/tmpup.py`, `steps/nsfw_retry.py`, `steps/_prompts.py`.
- `api/higgsfield.py` deveria ser deletado ou ter comentário "DEPRECATED — ver MIGRATION.md" (atualmente só tem docstring genérica + TODO).
- Sem `logs/` (referenciado em SKILL.md como destino dos arquivos de calibração `logs/calibracao_personagem/`, `logs/calibracao_boards/`, `logs/calibracao_clips/`). Aceitável — diretório é criado em runtime.
- Sem `output/` (idem, criado em runtime).

---

## D. Cross-reference integrity

**Em SKILL.md** — todos os 19 ponteiros resolvem para arquivos existentes (✓). Conferido contra `find references/ -name "*.md"`.

**Em `references/INDEX.md`** — **desatualizado**. Lista só 14 dos 22 arquivos em `references/`. Faltam:
- ✗ `camera-playbook.md` (770L — **MUST READ** segundo SKILL.md e prompts/boards.md)
- ✗ `speech-quality.md` (713L — **MUST READ** segundo prompts/clips.md e prompts/monologue.md)
- ✗ `prompts/character.md`, `prompts/boards.md`, `prompts/clips.md`, `prompts/monologue.md`
- ✗ `specs/decisions.md`, `specs/contracts.md`, `specs/ffmpeg-contracts.md`

Quando uma reference nova é criada, o ponteiro do INDEX precisa ser adicionado — caso contrário um leitor que cair em INDEX.md não descobre os arquivos canônicos.

**Em `references/specs/contracts.md`** — pontos para `references/nsfw-handling.md` (✓), `references/specs/decisions.md` (implícito via "Companion file"), e módulos `scripts/...` que não existem ainda (esperado — esquema esperando implementação).

**Em `references/specs/ffmpeg-contracts.md`** — aponta para `references/production-gaps.md` §3/§4/§6 (✓ arquivo existe; não verifiquei se as seções §3/§4/§6 batem).

**Em `references/prompts/boards.md`** — referencia `references/boards-calibration.md` (✓), `camera-playbook.md` (✓).

**Em `references/decisions.md` (histórico)** — conflito de nome com `references/specs/decisions.md` (canônico). SKILL.md flag isso ("log histórico — não confundir com specs/decisions.md") mas o ambiente de cross-reference é confuso.

**Em `scripts/*.py`** — todos apontam para "references/orchestrator-spec.md (seção X)" mas:
- `scripts/config.py` diz `(HIGGSFIELD_API_KEY, MOCK_MODE)` — dessincronizado com migration.

---

## E. Vocabulary consistency

### Provider names (✓ quase consistente)

- `Lumalabs uni-1-max` aparece consistentemente em SKILL.md, MIGRATION.md, specs, prompts.
- `Wavespeed Seedance 2.0 i2v` consistente. Variantes (`seedance-2.0`, `seedance-2.0-fast`) marcadas onde relevante.
- `Higgsfield` aparece em: `references/claude-code-guide.md:47,67` (texto "Higgsfield API" + env var `HIGGSFIELD_API_KEY`), `references/production-gaps.md:16,298` (estados de polling Higgsfield + URLs CloudFront), `MIGRATION.md` (esperado — é o doc da migração), `source/` (esperado — imutável). **Não esperado**: claude-code-guide e production-gaps são docs vivos e ainda falam em Higgsfield.

### Env vars (✗ inconsistente em pontos críticos)

- ✓ SKILL.md, MIGRATION.md, orchestrator-spec.md, specs/contracts.md: `LUMA_AGENTS_API_KEY` + `WAVESPEED_KEY`.
- ✗ `scripts/.env.example` lista apenas `HIGGSFIELD_API_KEY=` (sem Luma/Wavespeed).
- ✗ `scripts/config.py` docstring: "Carrega variáveis de ambiente (HIGGSFIELD_API_KEY, MOCK_MODE)".
- ✗ `references/claude-code-guide.md:67`: `HIGGSFIELD_API_KEY=hf_...`.

**Esse gap quebra o pipeline ao primeiro `python scripts/skill.py` real.**

### slot/cut/board/frame/sheet

Decisão 3 (em `references/specs/decisions.md`) determina:
- **Board / Frame**: ativos (1 PNG 9:16).
- **Clip**: ativo (1 MP4 ≤15s).
- **Cut**: deprecated — opcional avançado.
- **Slot / Sheet**: deprecated — não usar.

**Status real nos arquivos vivos:**
- ✓ `SKILL.md` segue.
- ✓ `references/prompts/boards.md`: tem "Decisão de design: foi descartado" claro.
- ⚠️ `references/prompts/boards.md` **continua usando "slot 1 / slot 2 / slot 3"** como rótulo dos refs Luma (face/prev_board/product). Isso é semanticamente diferente de "slot 9:16 dentro de canvas 16:9", mas o termo é o mesmo. A Decisão 3 não distingue "slot como subdivisão de canvas" de "slot como índice de ref array". Vocabulário não é unívoco.
- ⚠️ `references/specs/contracts.md` linhas 551–711: usa "slot 1 = face, slot 2 = prev, slot 3 = product" extensivamente. Mesma colisão.
- ✗ `references/specs/ffmpeg-contracts.md:307` usa "slot puramente físico, sem fala" — neste caso parece referir-se a "clip slot" no array, mais um sentido novo.
- ✗ `references/camera-playbook.md` (770L) usa "Slot 1/2/3" como **vocabulário ativo** (linhas 99, 147, 181, 187, 203, 206, 210, 214) — tabela inteira de "ABERTURA (Slot 1)", "DESENVOLVIMENTO (Slot 2)", "FECHAMENTO (Slot 3)". Isso reflete o modelo 3-slot deprecated e contradiz Decisão 3.
- ✗ `references/decisions.md` (log histórico): linhas 27, 31, 33, 146, 220 ainda falam de "boards (imagens 16:9 com 3 slots)" sem flag de deprecação. SKILL.md marca o arquivo como "log histórico" — aceitável **se** o leitor souber. Mas o nome "decisions.md" colide com "specs/decisions.md" (canônico) e o conflito não é óbvio.
- ✗ `references/opening-examples.md` linhas 107–258: tem seção "Sistema de Boards — Storyboard 3 Slots para Seedance" usando linguagem 3-slot ativa. Não há header "DEPRECATED".
- ✗ `references/calibration-log-template.md:223`: "8 de 10 com 3 ações físicas diferentes nos slots".

**Veredito:** o gap mapper estava certo. A unificação Decisão 3 não foi propagada. Para um leitor novo, `camera-playbook.md` e `opening-examples.md` ensinam o vocabulário deprecated como se fosse ativo.

---

## F. Description triggering effectiveness

Comparação direta com skills-irmãs:

| Critério | douravita-ugc | generate-ad | advertorial-copy |
|---|---|---|---|
| Gatilhos positivos explícitos | 13+ | 8 | 6 |
| Anti-gatilhos com skill nomeada | 5 | 0 | 4 |
| Regra de desambiguação | sim (UGC vs VSL) | não | sim (advertorial vs VSL) |
| Subcomandos como triggers | 5 (`/douravita-ugc ...`) | 6 (`/generate-ad ...`) | 0 |
| Comprimento | ~12 linhas efetivas | ~3 linhas | ~7 linhas |
| Tom "pushy" | sim, sem ser misleading | sim | sim |

**Veredito**: douravita-ugc tem a descrição mais bem calibrada das três. Cobre named providers (Lumalabs, uni-1-max, Wavespeed, Seedance), nomes de suplemento Douravita (creatina, ômega, colágeno), produto vertical (talking-head, testemunho, depoimento), formato (9:16, vertical, criadora 55+), e anti-gatilhos explícitos. Difícil melhorar.

---

## G. Test-cases / evals presence

- ✗ Sem `evals/` folder.
- ✗ Sem `evals/evals.json`.

Por critério skill-creator: pipelines com outputs verificáveis (MP4 + SRT + state.json) **beneficiam de test cases**. Esta skill encaixa:
- Pode-se rodar `MOCK_MODE=true` e validar que `pipeline_state.json` tem N boards/N clips para uma duração D.
- Pode-se validar que `validate_monologue()` rejeita uma frase com banned phrase ANVISA.
- Pode-se validar smoke run end-to-end MOCK em <30s.

**Recomendação**: criar `evals/evals.json` com 3-5 prompts antes da Wave 3 (implementação), para que possam servir de definition-of-done. Exemplos:
1. "/douravita-ugc iniciar --product fake.jpg --duration 30 --brief 'creatina menopausa'" → state.json com 2 boards/2 clips.
2. "/douravita-ugc calibrar-personagem" + MOCK_MODE → para após etapa 3.
3. "/douravita-ugc retomar" depois de matar pipeline na etapa 5 → continua da etapa 6.

---

## H. Scripts skeleton

- ✓ Todos os 13 arquivos têm docstring apontando para a spec exata (`references/orchestrator-spec.md (seção X)`).
- ✓ `# TODO: implementar` marcado em 11 dos 13 (os 2 `__init__.py` não precisam).
- ✓ Layout correto: `api/` (3 arquivos) + `steps/` (6 arquivos) + raiz (`skill.py`, `config.py`, `state.py`, `requirements.txt`, `.env.example`).
- ✓ `requirements.txt` listado, lista 3 pacotes (`requests`, `python-dotenv`, `ffmpeg-python`) + comentário "ffmpeg precisa estar instalado no sistema".

**Issues:**
- `api/higgsfield.py` (6L) é dead code mascarado — o docstring fala em "Cliente HTTP real para a Higgsfield API" sem flag DEPRECATED. Já que MIGRATION.md diz "deletar ou deixar como dead code documentado", marcar explicitamente.
- Sem `api/lumalabs.py`, `api/wavespeed.py` (esperados pela MIGRATION.md e specs/contracts.md).
- Sem `api/tmpup.py` (esperado por `specs/contracts.md` para `host_public_url`).
- Sem `steps/nsfw_retry.py` (esperado por `specs/contracts.md` Decisão 3 — tier-1/2/3 retries).
- Sem `steps/_prompts.py` (esperado por `specs/contracts.md` para `_load_prompt_template`).
- `config.py` docstring desatualizada (`HIGGSFIELD_API_KEY` → deveria ser `LUMA_AGENTS_API_KEY, WAVESPEED_KEY`).
- `.env.example` só lista `HIGGSFIELD_API_KEY=` e `MOCK_MODE=` — falta tudo o que MIGRATION.md linha 113-124 lista (LUMA_AGENTS_API_KEY, WAVESPEED_KEY, LUMA_POLL_INTERVAL, WAVESPEED_POLL_INTERVAL, MAX_CONCURRENT_IMAGES, MAX_CONCURRENT_VIDEOS, JOB_TIMEOUT) e do que SKILL.md linha 119 menciona (NSFW_REBUILD_THRESHOLD).

---

## I. Documentation completeness

- ✓ SKILL.md cobre: fontes da verdade, subcomandos com exemplo CLI, argumentos principais, fluxo das 9 etapas, estado/retomada, custos+MOCK_MODE, NSFW handling, calibração (ordem das 3 fases), hosting limitation, glossário canônico, troubleshooting, layout de arquivos.
- ✓ Tabelas troubleshooting em SKILL.md (linhas 198–206) cobrem 7 sintomas reais.
- ⚠️ Setup/install não tem seção dedicada — está espalhado:
  - `ffmpeg` exigido (mencionado em troubleshooting + requirements.txt comentário).
  - `LUMA_AGENTS_API_KEY` precisa ser criado (mencionado em MIGRATION.md, não em SKILL.md "Setup").
  - `WAVESPEED_KEY` precisa de tier ≥ Silver (mencionado em MIGRATION.md, não em SKILL.md).
  - Sem `## Setup` ou `## Installation` no SKILL.md.
- ✗ Sem README.md na raiz da skill (existe `README.md` em `source/` mas é doc histórico). Aceitável — SKILL.md é o doc de entrada para Claude Code.
- ⚠️ Custos: tabela em SKILL.md cobre 5 durações; `MIGRATION.md` repete com detalhe. Bom.
- ⚠️ Assumption escondida: "Infisical (SessionStart hook)" auto-exporta keys — sai numa única tabela de troubleshooting. Operador externo (não Ian) não saberia. Aceitável para skill interna Douravita; documentar se for empacotar.

---

## J. Production readiness

**Critical TODOs flagged:**
- ✓ tmpup OAuth issue **bem documentado** em SKILL.md "Hosting limitation (atual)" (linha 174–181), MIGRATION.md, e `specs/decisions.md` Decisão 6. Fallback ativo descrito (base64 inline + Luma presigned reuse). Roadmap (endpoint API ou R2/S3) está no doc.
- ✓ Wavespeed NSFW keyword "UNKNOWN" flagged em SKILL.md (linha 161), `MIGRATION.md` (open questions), `specs/contracts.md` (Wavespeed detection é heurística).
- ✓ Wavespeed tier do `WAVESPEED_KEY` precisa ser ≥ Silver — em MIGRATION.md, não em SKILL.md.

**Open questions tracking:**
- MIGRATION.md tem seção "Open questions (probar com API real antes de lockar)" com 9 itens — formato bom.
- `references/production-gaps.md` tem 673 linhas listando gaps.
- Não há `OPEN_QUESTIONS.md` central — aceitável.

**Bloqueadores para rodar `python scripts/skill.py` hoje:**
1. Toda a implementação está em stubs — 13 arquivos com `# TODO`.
2. `api/lumalabs.py`, `api/wavespeed.py`, `api/tmpup.py` não existem.
3. `steps/nsfw_retry.py`, `steps/_prompts.py` não existem.
4. `.env.example` aponta para env vars erradas.
5. Provavelmente faltam outros módulos não-óbvios (`lib/external_guard.py` mencionado mas não em scripts/).

---

## File inventory

| Path | Lines | Status | Notes |
|---|---:|---|---|
| `SKILL.md` | 247 | ✓ ok | Hub bem formado |
| `MIGRATION.md` | 233 | ✓ ok | Doc de transição clara |
| `references/INDEX.md` | 18 | ✗ desatualizado | Falta 7 arquivos |
| `references/pipeline-overview.md` | 611 | ⚠️ sem TOC | Grande |
| `references/orchestrator-spec.md` | 995 | ⚠️ sem TOC | Maior; já tem `MIGRATION.md` anotado |
| `references/camera-playbook.md` | 770 | ⚠️ vocab + sem TOC | Usa "Slot N" como vocab ativo |
| `references/speech-quality.md` | 713 | ⚠️ sem TOC | Grande |
| `references/monologue-writing.md` | 518 | ⚠️ sem TOC | Tem nota de provider migrado |
| `references/nsfw-handling.md` | 509 | ✓ | NSFWError declarado canonicamente |
| `references/clips-calibration.md` | 449 | ✓ | |
| `references/specs/ffmpeg-contracts.md` | 373 | ✓ | |
| `references/boards-calibration.md` | 338 | ✓ | |
| `references/calibration-log-template.md` | 328 | ⚠️ vocab | "slots" em linha 223 |
| `references/opening-examples.md` | 316 | ✗ vocab | Seção 3-slot ativa, sem header DEPRECATED |
| `references/character-calibration.md` | 286 | ✓ | |
| `references/prompts/monologue.md` | 281 | ✓ ok | Status: mid-edit |
| `references/decisions.md` | 243 | ⚠️ histórico | Nome colide com specs/decisions.md |
| `references/prompts/clips.md` | 210 | ✓ ok | Status: mid-edit |
| `references/prompts/boards.md` | 157 | ⚠️ vocab | "slot N" como rótulo de ref |
| `references/prompts/character.md` | 76 | ✓ | |
| `references/specs/decisions.md` | 821 | ✓ | Canonical decisions |
| `references/specs/contracts.md` | 1088 | ⚠️ vocab | "slot N" extensivo como label de ref |
| `references/production-gaps.md` | 673 | ⚠️ Higgsfield | Linhas 16, 298 ainda falam Higgsfield |
| `references/reference-files-guide.md` | 505 | ✓ | |
| `references/claude-code-guide.md` | 923 | ✗ Higgsfield | Linhas 47, 67 — `HIGGSFIELD_API_KEY=hf_...` |
| `scripts/skill.py` | 8 | ⚠️ stub | TODO |
| `scripts/config.py` | 6 | ✗ stub | Doc desatualizada (Higgsfield) |
| `scripts/state.py` | 6 | ⚠️ stub | TODO |
| `scripts/.env.example` | 7 | ✗ obsoleto | Lista `HIGGSFIELD_API_KEY` apenas |
| `scripts/requirements.txt` | 7 | ✓ ok | |
| `scripts/api/__init__.py` | 1 | ✓ stub | |
| `scripts/api/mock.py` | 6 | ⚠️ stub | TODO |
| `scripts/api/higgsfield.py` | 6 | ✗ vestigial | Devia ser deletado/flagged DEPRECATED |
| `scripts/api/lumalabs.py` | — | ✗ ausente | Esperado por MIGRATION + specs |
| `scripts/api/wavespeed.py` | — | ✗ ausente | Idem |
| `scripts/api/tmpup.py` | — | ✗ ausente | Esperado por specs/contracts.md |
| `scripts/steps/__init__.py` | 1 | ✓ stub | |
| `scripts/steps/{boards,character,clips,monologue,montage,product}.py` | 7–8 | ⚠️ stub | TODOs |
| `scripts/steps/nsfw_retry.py` | — | ✗ ausente | Esperado por specs/contracts.md |
| `scripts/steps/_prompts.py` | — | ✗ ausente | Idem |
| `source/*.md` | 8059 total | ✓ imutável | 16 arquivos, intocados |

---

## Cross-reference matrix

| Source doc | References (key) | Status |
|---|---|---|
| SKILL.md → references/specs/decisions.md | "fonte canônica de vocabulário" | ✓ resolvido |
| SKILL.md → references/specs/contracts.md | "assinaturas tipadas" | ✓ resolvido |
| SKILL.md → references/specs/ffmpeg-contracts.md | "operações ffmpeg" | ✓ resolvido |
| SKILL.md → references/decisions.md | "log histórico (não confundir)" | ✓ resolvido + flag |
| SKILL.md → references/orchestrator-spec.md | "contrato do skill.py" | ✓ resolvido |
| SKILL.md → references/prompts/{character,boards,clips,monologue}.md | "templates versionados" | ✓ todos existem |
| SKILL.md → MIGRATION.md | "histórico Higgsfield" | ✓ resolvido |
| INDEX.md → references/* | listado 14 dos 22 docs | ✗ desatualizado |
| INDEX.md → camera-playbook.md | "MUST READ antes de gerar board/clip" | ✓ presente no INDEX |
| INDEX.md → speech-quality.md | — | ✗ ausente |
| INDEX.md → prompts/* | — | ✗ ausentes (4) |
| INDEX.md → specs/* | — | ✗ ausentes (3) |
| specs/contracts.md → references/nsfw-handling.md | NSFWError declarada lá | ✓ |
| specs/contracts.md → scripts/api/lumalabs.py | "Módulo proposto" | ⚠️ módulo ainda não existe |
| specs/contracts.md → scripts/api/tmpup.py | `host_public_url` | ⚠️ módulo ainda não existe |
| specs/contracts.md → scripts/steps/nsfw_retry.py | tier-1/2/3 retries | ⚠️ módulo ainda não existe |
| specs/contracts.md → scripts/steps/_prompts.py | `_load_prompt_template` | ⚠️ módulo ainda não existe |
| specs/ffmpeg-contracts.md → references/production-gaps.md §3/§4/§6 | drift/codec/SRT | ⚠️ arquivo existe, não verifiquei seções |
| prompts/boards.md → camera-playbook.md | "MUST READ" | ✓ |
| prompts/clips.md → speech-quality.md | "MUST READ" | ✓ |
| prompts/monologue.md → speech-quality.md | "MUST READ" | ✓ |
| scripts/config.py → references/orchestrator-spec.md | "Carrega variáveis (HIGGSFIELD_API_KEY)" | ✗ env vars erradas |
| scripts/.env.example → MIGRATION.md | env vars listadas | ✗ obsoleto |
| scripts/api/higgsfield.py → references/orchestrator-spec.md | "Cliente HTTP real" | ✗ provider antigo |
| MIGRATION.md → plugins/nanobanana/skills/generate-ad/lib/external_guard.py | reaproveitar budget guard | ⚠️ caminho externo, não verifiquei |

---

## Orphan files (presentes mas nunca referenciados)

Conferido contra menções em SKILL.md, INDEX.md, specs/decisions.md, specs/contracts.md, prompts/*.md:

- **`references/speech-quality.md`** — referenciada em SKILL.md, prompts/clips.md, prompts/monologue.md, mas **ausente do INDEX.md**.
- **`references/camera-playbook.md`** — idem, referenciada em SKILL.md e prompts/boards.md, mas **ausente do INDEX.md**.
- **`references/prompts/*.md`** (4 arquivos) — referenciados em SKILL.md, mas ausentes do INDEX.md.
- **`references/specs/*.md`** (3 arquivos) — idem.

Não há órfãos completos — todos os arquivos existem porque alguém aponta para eles em algum lugar. Mas 9 arquivos só são descobertos via SKILL.md, não via INDEX.md (que é o hub natural para navegação de references).

---

## Missing files (referenced but absent)

- `scripts/api/lumalabs.py` — referenciado em MIGRATION.md, orchestrator-spec.md, specs/contracts.md.
- `scripts/api/wavespeed.py` — idem.
- `scripts/api/tmpup.py` — referenciado em specs/contracts.md.
- `scripts/steps/nsfw_retry.py` — referenciado em specs/contracts.md.
- `scripts/steps/_prompts.py` — referenciado em specs/contracts.md.
- `lib/external_guard.py` (na raiz do projeto ou em scripts/lib/) — referenciado em SKILL.md linha 125 e MIGRATION.md "Budget guard recomendado". Caminho exato ambíguo.
- `logs/calibracao_{personagem,boards,clips}/` — referenciados em SKILL.md mas criados em runtime; ok.
- `output/` — idem.

---

## Top 10 priority fixes

1. **Corrigir env vars em `scripts/.env.example` e `scripts/config.py`** — `HIGGSFIELD_API_KEY` → `LUMA_AGENTS_API_KEY` + `WAVESPEED_KEY`. Adicionar as 5 vars opcionais que MIGRATION.md lista (`LUMA_POLL_INTERVAL`, `WAVESPEED_POLL_INTERVAL`, `MAX_CONCURRENT_IMAGES`, `MAX_CONCURRENT_VIDEOS`, `JOB_TIMEOUT`) + `NSFW_REBUILD_THRESHOLD` que SKILL.md menciona. **Bloqueador hard de runtime.**
2. **Atualizar `references/INDEX.md`** para listar os 8 arquivos faltantes: `camera-playbook.md`, `speech-quality.md`, `prompts/*.md` (4), `specs/*.md` (3). INDEX é o hub natural — sem isso, leitor não descobre canon.
3. **Resolver vocabulário "Slot" em `references/camera-playbook.md`** — tabela inteira "Slot 1/2/3 = ABERTURA/DESENVOLVIMENTO/FECHAMENTO" reflete modelo 3-slot deprecated. Renomear para "Frame 1/2/3" ou "Beat 1/2/3" ou "Position 1/2/3 dentro de 1 clip", e marcar Decisão 3 inline.
4. **Resolver colisão de "slot" em `references/specs/contracts.md` e `references/prompts/boards.md`** — "slot 1 = face ref" não é a mesma coisa que "slot 9:16 dentro de canvas 16:9", mas o glossário não distingue. Renomear "slot N" para "ref N" / "ref position N" / "image_ref[N]".
5. **Marcar `references/opening-examples.md` linhas 107–258 como `> ⚠️ DEPRECATED — modelo 3-slot antigo, ver specs/decisions.md Decisão 3`** ou mover para `source/`.
6. **Limpar referências Higgsfield em docs vivos** — `references/claude-code-guide.md:47,67` (deve dizer Lumalabs/Wavespeed), `references/production-gaps.md:16,298` (estados Higgsfield → Luma/Wavespeed).
7. **Deletar ou explicitamente DEPRECATAR `scripts/api/higgsfield.py`** — docstring atual ("Cliente HTTP real para a Higgsfield API") mente sobre o estado da skill.
8. **Adicionar TOC no topo dos 5 arquivos >500L sem TOC** — `claude-code-guide.md` (923L), `camera-playbook.md` (770L), `speech-quality.md` (713L), `production-gaps.md` (673L), `pipeline-overview.md` (611L), `orchestrator-spec.md` (995L). Skill-creator recomenda TOC para >300L.
9. **Renomear `references/decisions.md` para `references/decisions-history.md`** (ou similar) para eliminar a colisão com `references/specs/decisions.md`. SKILL.md já flag, mas o nome de arquivo continua confuso.
10. **Criar `evals/evals.json` com 3-5 test cases MOCK** antes de Wave 3 implementar scripts. Definition-of-done escrita = teste rodável. Sugestões: smoke `--duration 30 MOCK`, `--only-character`, `--resume` after kill-on-step-5.

---

## Comparison to generate-ad

`generate-ad` e `douravita-ugc` têm shape similar — ambos são skills orquestradoras (Read/Write/Edit/Bash/Glob/Grep/Task), ambos rodam pipeline multi-etapa via `scripts/`, ambos delegam para subagentes via Task. Diferenças relevantes: `generate-ad` tem **subagent specs em `agents/`** (research-agent.spec.md, copy-agent.spec.md, design-agent.spec.md) explicitamente listados, JSON Schema em `references/agent-tools.json` para validação programática de output de subagentes, e a frase "Subagentes leem suas próprias specs ao serem invocados" como decisão arquitetural clara. `douravita-ugc` menciona Task como ferramenta mas **não tem `agents/` folder** — invocações são implícitas no `monologue.py` ("LLM segmenta texto"). `generate-ad` tem `DESIGN.md` e `ORCHESTRATION.md` no root como contratos formais; `douravita-ugc` consolida isso em `references/specs/{decisions,contracts,ffmpeg-contracts}.md` — solução defensável, mas inflacionou os tamanhos (821L + 1088L vs DESIGN/ORCHESTRATION ~500L cada em generate-ad). `douravita-ugc` faz **melhor** que generate-ad em: description triggering (mais pushy, mais anti-gatilhos), troubleshooting table no SKILL.md, glossário canônico inline. Faz **pior**: trace_id auto-propagation (presente em generate-ad SKILL.md linhas 24–55, ausente aqui), agents/ subagent specs (ausentes aqui — só Task implícito), e maturidade de implementação (generate-ad é production-running, douravita-ugc é spec-only).

---

## Production readiness verdict

**Ninguém pode rodar `python scripts/skill.py` hoje.** Todos os 13 arquivos Python são stubs de 1–8 linhas com `# TODO`. Mesmo se alguém preencher os stubs hoje, hitting `# TODO` cedo seria o problema menor — antes disso, o pipeline quebra por env-var (lê `HIGGSFIELD_API_KEY` em `.env.example`, não acha; código de spec espera `LUMA_AGENTS_API_KEY` + `WAVESPEED_KEY`). Adicionalmente, 5 módulos esperados pelas specs (`api/lumalabs.py`, `api/wavespeed.py`, `api/tmpup.py`, `steps/nsfw_retry.py`, `steps/_prompts.py`) não existem como arquivos. Para landing real: (1) fix env vars (Top 10 fix #1), (2) criar os 5 módulos ausentes, (3) implementar conforme `references/specs/contracts.md` (signatures já especificadas function-by-function), (4) MOCK_MODE end-to-end primeiro, (5) primeira execução real `--duration 30` (~$7.50 conforme tabela) com `WAVESPEED_KEY` tier Silver+ confirmado. Specs estão maduras o suficiente — uma vez resolvido o vocabulário de "slot" e o INDEX desatualizado, alguém com tempo dedicado consegue a implementação em ~3-5 dias.
