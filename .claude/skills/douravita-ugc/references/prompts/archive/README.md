# Archive — templates pré-migração 2026-05-19

Estes 4 templates eram consumidos por `scripts/steps/_prompts.py` antes
da migração para LLM-as-Orchestrator (spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md).

**Status atual (Phase 5 do migration plan):** os arquivos físicos
permanecem em `references/prompts/{character,boards,clips,monologue}.md`
porque o legacy path (UGC_DYNAMIC_PROMPTS=false default) ainda os usa.
Quando a Fase 4 do migration plan acontecer (flip default + cleanup
post-smoke), estes 4 arquivos serão movidos pra cá e o `_prompts.py`
legacy code removido.

Por enquanto este diretório serve como sentinela documental — sinaliza
ao desenvolvedor que `references/prompts/system/*` é o futuro e que
estes templates são candidatos a deprecation.

A calibração textual destes 4 (beauty floor, PT-BR anchor, continuous
v3.1, F1-F7) foi destilada em `references/prompts/system/{_core_voice,plan,character,visual}.md`.
