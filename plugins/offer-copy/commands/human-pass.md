---
description: Rodar filtro humano automático (anti-ai + humanizer + dumbify/storytelling) na peça atual.
---

Invoke the **Human Pass** pipeline from `${CLAUDE_PLUGIN_ROOT}/references/human-pass.md` on the
current draft (VSL, advertorial, leads, or hooks).

Default order for sales pieces:
1. `storytelling` if narrative/script history blocks exist
2. `dumbify` if mechanism/teaching/55+ density is high
3. `anti-ai-writing` (full for prose; spoken subset for VSL monologue)
4. `humanizer` (always on final customer-facing copy)
5. Check `briefing/docs/voz.md` hard rules

Do not ask permission. Report a short HUMAN PASS checklist when done.
