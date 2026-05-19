# References — Douravita UGC

Índice canônico de todas as referências da skill, agrupadas por categoria.
Stack atual: **Lumalabs uni-1-max** (personagem + boards) + **Wavespeed Seedance 2.0 i2v** (clips). Ver `MIGRATION.md` na raiz da skill.

## Specs canônicos

Fonte da verdade. Implementação (`skill.py`, `steps/*.py`, `api/*.py`) e demais docs derivam **daqui** — divergência é bug.

| Arquivo | O que cobre | Quando consultar |
|---|---|---|
| [specs/decisions.md](specs/decisions.md) | Decisões canônicas pós-migração: vocabulário Board/Frame/Clip (Decisão 3), modelo i2v Wavespeed (Decisão 1), 1 take contínuo (Decisão 3), gates de qualidade (Decisão 5), NSFW handling (Decisão 6). 11 decisões numeradas. | Antes de qualquer mudança estrutural ou para resolver conflitos entre docs. |
| [specs/contracts.md](specs/contracts.md) | Contratos função-a-função dos helpers chamados pelo orquestrador (`scripts/`). Signature, comportamento, inputs/outputs, edge cases, exemplos. | Implementar ou modificar qualquer função em `scripts/`. |
| [specs/ffmpeg-contracts.md](specs/ffmpeg-contracts.md) | Contratos das funções de montagem ffmpeg + SRT (`scripts/steps/montage.py`): download/verify (etapa 7), concat (etapa 8), SRT Whisper (etapa 9). | Implementar ou depurar a montagem final, drift de áudio, codec mismatch. |
| [orchestrator-spec.md](orchestrator-spec.md) | Spec do `skill.py`: CLI, mock mode, persistência de estado, retomada, módulos `api/` e `steps/`. | Implementar ou depurar `skill.py` e qualquer módulo em `scripts/`. |

## Prompts runtime

Templates enviados às APIs (Lumalabs / Wavespeed / Claude). Consumidos por `steps/*.py`.

| Arquivo | O que cobre | Quando consultar |
|---|---|---|
| [prompts/character.md](prompts/character.md) | Template Lumalabs uni-1-max para gerar o character keyframe (9:16, full-body / 3/4, fundo neutro, sem produto). Output = face ref usada em todos os boards. | Etapa 2 — gerar personagem. |
| [prompts/boards.md](prompts/boards.md) | Template Lumalabs uni-1-max para gerar 1 storyboard frame 9:16 por linha do monólogo. Preserva continuidade via refs. | Etapas 5/6 — gerar boards. |
| [prompts/clips.md](prompts/clips.md) | Template Wavespeed Seedance 2.0 i2v: 1 clip 9:16 720p por board, com áudio nativo + lip-sync inline (sem TTS separado). | Etapa 7 — gerar clips. |
| [prompts/monologue.md](prompts/monologue.md) | Template LLM (Claude, PT-BR) que devolve JSON com array `{board_id, arc_role, dialogue_pt_br, tone, estimated_seconds}`. | Etapa 4 — gerar/regenerar monólogo segmentado. |

## Playbooks de prompt (MUST READ antes de gerar)

Vocabulário e disciplinas que os prompts runtime referenciam.

| Arquivo | O que cobre | Quando consultar |
|---|---|---|
| [camera-playbook.md](camera-playbook.md) | **Fonte canônica** do jogo de câmera: 3 eixos (POV/distância/movimento), 7 níveis de distância, regra dos 3 bands, cadências por arc role, hard cuts, anti-patterns. | **MUST READ antes de gerar qualquer board ou clip.** Base de `prompts/boards.md` e `prompts/clips.md`. |
| [seedance-prompt-craft.md](seedance-prompt-craft.md) | Construção de prompt Seedance 2.0 destilada para UGC talking-head: Intent over Precision, Identity vs Motion, Character Anchor Block, Continuation Formula, Iteration Rule, 6-Pass Diagnostic, 8 failure modes nomeados, SCELA audio. | **MUST READ antes de escrever prompt de clip.** Cobre o "como"; `prompts/clips.md` cobre o template. |
| [prompt-discipline.md](prompt-discipline.md) | Disciplinas cross-cutting: Lock-before-generate, Iteration-is-craft, Falsifiable Success Criteria, Single-Variable Iteration, Visual-Marker-Only, Closing-Block-Baked, Anti-Bombast. | Antes de calibração (Fase 1/2/3) e em qualquer loop de regeneração. |
| [monologue-writing.md](monologue-writing.md) | Processo de escrita do monólogo (estrutura, voz, ritmo, gatilhos). | Etapa 4 — escrever ou revisar manualmente. |
| [speech-quality.md](speech-quality.md) | Qualidade de fala UGC: ritmo, pausas, fragmentação, densidade emocional. Ver callout no topo — algumas seções (3 cortes / 27-32 palavras) foram deprecadas pós-migração Wavespeed. | Etapa 7 — calibrar entrega de fala e debugar lip-sync. |
| [nsfw-handling.md](nsfw-handling.md) | Como tratar rejeições NSFW, retries e ajuste de outfit/pose. | Quando board ou clip falhar por NSFW (até 3 retries automáticos). |
| [opening-examples.md](opening-examples.md) | Exemplos de aberturas/hooks de monólogo que funcionaram. | Etapa 4 — buscar referência de hook antes de escrever a abertura. |

## Calibrações

Protocolos das 3 fases de calibração antes de escalar produção.

| Arquivo | O que cobre | Quando consultar |
|---|---|---|
| [character-calibration.md](character-calibration.md) | Protocolo de calibração do personagem (30 gerações, variáveis). | Fase 1 da calibração — antes de produzir em escala. |
| [boards-calibration.md](boards-calibration.md) | Protocolo de calibração dos boards (50 gerações). | Fase 2 — após personagem calibrada. |
| [clips-calibration.md](clips-calibration.md) | Protocolo de calibração dos clips Seedance (100 gerações). | Fase 3 — após boards calibrados. |
| [calibration-log-template.md](calibration-log-template.md) | Template padrão para registrar experimentos de calibração e critérios de graduação. | Toda sessão de calibração — copiar para `logs/calibracao_*/`. |

## Pipeline + integração Claude Code

| Arquivo | O que cobre | Quando consultar |
|---|---|---|
| [pipeline-overview.md](pipeline-overview.md) | Visão completa das 9 etapas (upload → personagem → monólogo → boards → clips → montagem → SRT). | Antes de qualquer subcomando — entender o fluxo de ponta a ponta. |
| [claude-code-guide.md](claude-code-guide.md) | Guia de uso da skill dentro do Claude Code (subcomandos, fluxo conversacional, env vars). | Para entender como o Claude Code dispara cada etapa via skill. |
| [reference-files-guide.md](reference-files-guide.md) | Como construir e manter os arquivos de referência consumidos pelos `steps/`. | Ao criar/editar `character.md`, `boards.md`, `clips.md`. |
| [production-gaps.md](production-gaps.md) | Problemas técnicos conhecidos em produção e workarounds (polling, IDs, download/verify, ffmpeg, TTL de URL). | Ao debugar erros, timeouts, clips corrompidos, drift de áudio. |

## Histórico

Documentos que registram trajetória — úteis para contexto, **não** para decisões ativas.

| Arquivo | O que cobre | Quando consultar |
|---|---|---|
| [pipeline-decisions.md](pipeline-decisions.md) | Log histórico das decisões arquiteturais antigas (Seedance, 15s, boards, etc.) — pré-migração. Para decisões **ativas**, ver `specs/decisions.md`. | Quando questionar uma decisão histórica ou recuperar contexto pré-migração. |
| [INDEX.md](INDEX.md) | Este arquivo. | Sempre — ponto de entrada para o conjunto de referências. |
