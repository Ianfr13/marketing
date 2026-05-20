# Smoke test — Fase 2 do migration plan (D1-D14)

Roda 3 briefings reais com `UGC_DYNAMIC_PROMPTS=true` pra validar o
pipeline novo antes do flip default.

## Pré-requisitos

- `OPENROUTER_API_KEY` no env (Anthropic credits ativos)
- `WAVESPEED_KEY` ativo (Wavespeed credits)
- `TMPUP_API_KEY` (ou fallback catbox)
- ffmpeg instalado

## Briefings

| Slug | Persona | Produto | Briefing.yaml |
|---|---|---|---|
| A — controle | Cristina (62, F) | Creatina | briefings/example-cristina-creatina.yaml |
| B — masculino | José Carlos (59, M) | Creatina | briefings/example-jose-creatina.yaml |
| C — outro produto | Maria Aparecida (62, F) | Ômega-3 | briefings/example-maria-omega.yaml *(criar antes de rodar)* |

## Critério de sucesso

- 3/3 completam até `final.mp4` sem aborto
- Custo total ≤ $50
- Visual review: 3/3 distintos (vs era de templates)
- PT-BR claro, lip-sync OK
- D10: boundaries entre clips visualmente coerentes (pose preservada)
- D11: `state.retry_log[]` populado se houve transient
- D12: uploads vão pra tmpup (não catbox) — exceto fallback
- D13: briefing C com `seedance_model: fast` qualidade similar a standard
- Zero ocorrência de vocab proibido (`idoso`, `vovó`, `velho`) nos diálogos gerados

## Como rodar

```bash
cd .claude/skills/douravita-ugc
bash tests/smoke/run_3_briefings.sh
```

## Análise pós-smoke

Para cada briefing:
- Inspecionar `state.plan` no pipeline_state.json gerado — N, arc_roles, slots batem com expectativa?
- Inspecionar `state.character_prompt` — beauty floor presente? Anti-aging tokens ausentes?
- Inspecionar `state.visual_prompts` — N+1 boards (D10 enforced)?
- Inspecionar `state.retry_log` — quantos retries por phase?
- Visualizar `final.mp4` — boundaries entre clips imperceptíveis? Pose preservada?

Se boundaries forem snappy, abrir OQ4 (end_image_url) — possivelmente migrar Seedance transport pra fal.ai.
