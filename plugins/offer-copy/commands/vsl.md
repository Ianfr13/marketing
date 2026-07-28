---
description: Escrever VSL (Método Derick). Pesquisa/brief primeiro — sem brief não escreve.
---

Invoke the `vsl-copywriting` skill.

**Offer first:** if there is no confirmed offer brief with **design da oferta**
closed (`offer-research` / `oferta-*-brief.md` + Value Equation + stack +
garantia), run `offer-research` now and stop writing until the user confirms
**the offer** (not only the mechanism). See `${CLAUDE_PLUGIN_ROOT}/references/offer-design.md`.
Do not invent mechanism, stack, or price.

Then write the VSL. Load `briefing/docs/voz.md`, `avatar.md`, `objecoes.md` when present.

**Formato quiz → VSL:** if the funnel is quiz-based (VSL as the diagnostic result of a
quiz), follow `${CLAUDE_PLUGIN_ROOT}/references/formato-quiz-vsl.md` — short truth-only VSL (no invented
persona), quiz slots, result page, and the quiz→VSL loop map.

**Automatic Human Pass (required before delivery):** follow
`${CLAUDE_PLUGIN_ROOT}/references/human-pass.md` — `storytelling` → `dumbify` (mechanism) →
`anti-ai-writing` (spoken subset) → `humanizer` → voz.md. Do not skip.
