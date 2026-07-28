---
description: Escrever advertorial (método Felipe). Pesquisa/brief primeiro — sem brief não escreve.
---

Invoke the `advertorial-copy` skill.

**Offer first:** if there is no confirmed offer brief with **design da oferta**
closed (`offer-research` / `oferta-*-brief.md` + Value Equation + stack +
garantia), run `offer-research` now and stop writing until the user confirms
**the offer**. See `${CLAUDE_PLUGIN_ROOT}/references/offer-design.md`.
Do not invent mechanism, stack, pain, or proof.

Then write the advertorial. Load voice/avatar and compliance refs when present.

**Automatic Human Pass (required before delivery):** follow
`${CLAUDE_PLUGIN_ROOT}/references/human-pass.md` — `dumbify` (mechanism/science) →
`anti-ai-writing` (full) → `humanizer` → voz.md. Apply anti-ai+humanizer to
each lead variant and ad hooks. Do not skip.
