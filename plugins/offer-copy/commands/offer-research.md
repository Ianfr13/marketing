---
description: SEMPRE o primeiro passo — research + design da oferta + brief (antes de VSL/advertorial).
---

Invoke the `offer-research` skill. This is **step 1 of every offer** in this
plugin. The work is **making the offer**, not collecting swipes.

Do not hand off to writing until:
1. Research (clássicos + SwipeFlow if available) is done  
2. **Design da oferta** is closed (Value Equation + stack + garantia + nome)  
   — see `${CLAUDE_PLUGIN_ROOT}/references/offer-design.md`  
   Assim que o **nome** fechar, renomeia a pasta da oferta:
   `mv .offer/nova-oferta .offer/<slug-do-nome>` (se ainda estava como `nova-oferta`).  
3. Brief is saved  
4. User confirms **the offer** (deal, equation, guarantee, mechanism, format)

**Primary:** `classic-sales-letters` (cartas DR — swiped.co/classics + Firecrawl).  
**Secondary:** SwipeFlow MCP for modern VSLs if connected.  
**Gate:** Hormozi offer design — never skip.

Deliver a complete offer brief (template with ★ DESIGN DA OFERTA), save it in the
**active offer workspace** as
`.offer/<oferta>/briefing/oferta-[produto]-[angulo]-brief.md` (no offer name yet →
`.offer/nova-oferta/`; renamed with `mv` once the name is settled). This is the
path `/offer-copy:vsl`, `/offer-copy:advertorial` and `/offer-copy:ads` read from — a brief saved anywhere else is
invisible to them. House-level docs (`briefing/docs/voz.md`, `avatar.md`,
`objecoes.md`) stay where they are; they are inputs, not outputs.

Then show a short summary focused on the **deal + value equation + guarantee +
mechanism + format**, ask for confirmation, then stop — writing is a separate
step (`/offer-copy:vsl` or `/offer-copy:advertorial`).
