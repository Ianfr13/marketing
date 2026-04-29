# Conflict Detection Report

Mode: new (net-new bootstrap, no pre-existing .planning/ context)
Inputs: 11 classified docs (0 ADR, 7 SPEC, 0 PRD, 2 DOC + 2 SPEC overrides via manifest)
Precedence applied: ADR > SPEC > PRD > DOC (with per-doc override)
Cross-ref cycles detected: 1 (informational — see INFO)

---

### BLOCKERS (0)

No LOCKED-vs-LOCKED contradictions. No `UNKNOWN`-confidence-low classifications.
No cross-reference graph cycles among precedence-bearing decision claims.
The corpus is internally consistent on hard architectural commitments.
Synthesis is unblocked.

---

### WARNINGS (3)

[WARNING] Conflicting `--verify-evidence` policy for C20 (evidence link HTTP check)
  Found: DESIGN.md §0.1 "Severity C20 Evidence links — Sempre verifica (estrito)"
    source: plugins/nanobanana/skills/generate-ad/DESIGN.md (precedence 0)
  Found: DESIGN.md §9 item 9 "Verificação de evidence links (C20) — opt-in via --verify-evidence
    (estudos científicos linkrottam). Confirmar."
    source: plugins/nanobanana/skills/generate-ad/DESIGN.md §9 (same doc, "decisões pendentes")
  Impact: §0.1 is in the "Decisões tomadas" table; §9 is in the "Decisões pendentes" list. Same
    document holds both a strict-always claim and an open-question favoring opt-in. Synthesis
    captured the strict-always reading as D-014 but the contradiction inside the source means
    operator sign-off is needed before treating as final. Roadmapper should NOT ship a generator
    that runs HTTP-checks every time without confirming, since link-rot in scientific evidence
    is a real operational concern flagged by the operator themselves in §9.
  Resolution path: Operator confirms one of:
    (a) C20 strict every run, no opt-in, eat the link-rot pain → drop §9 item 9
    (b) C20 has `--verify-evidence` flag (default off in dev, on in prod) → revise §0.1 row
  Surfaces in: decisions.md D-014 with "note" pointing here

[WARNING] Conflicting NLP backend default for Phase 0 dedup/sentiment
  Found: DESIGN.md §0.1 "NLP Fase 0 — 100% Gemini (embedding + sentiment)"
    source: plugins/nanobanana/skills/generate-ad/DESIGN.md (precedence 0)
  Found: DESIGN.md §9 item 4 "NLP local vs Gemini Flash — sentence-transformers local pesa
    ~500MB modelo + 1GB RAM. Gemini Flash mais lento e caro mas zero deps. Decisão: local
    por padrão."
    source: plugins/nanobanana/skills/generate-ad/DESIGN.md §9 (same doc)
  Impact: §0.1 is decided ("Decisões tomadas"); §9 says the opposite is the default. Synthesis
    captured §0.1 as D-009 (Gemini-only) since it's in the decisions table, but the §9 row
    will mislead any implementer who jumps to that section first. research-agent.spec.md §3.5
    mentions cosine ≥0.92 via "Gemini embedding-004" which aligns with §0.1 — so the
    implementation-side spec corroborates the §0.1 reading. §9 appears to be stale.
  Resolution path: Operator confirms Gemini-only and §9 item 4 is removed; OR operator picks
    local sentence-transformers and §0.1 NLP row + research-agent.spec.md §3.5 are revised.
  Surfaces in: decisions.md D-009 with "note" pointing here

[WARNING] Cost projection ~$65/campaign is contingent on a missing artifact
  Found: DESIGN.md §0.4 cost recalc table claims copy $25 / design $15 / total ~$65/campanha
    "(com cache_control 85% hit rate)"
    source: plugins/nanobanana/skills/generate-ad/DESIGN.md §0.4
  Found: ORCHESTRATION.md §3 SLAs uses target costs $66 (copy) / $150 (design) / $241 (total)
    source: plugins/nanobanana/skills/generate-ad/ORCHESTRATION.md §3
  Found: Memory observation 3424 (Apr 25, 2026 8:05p) "DESIGN.md custo Copy $25 assume 85%
    cache hit rate — projeção depende dos playbook.md ausentes"
  Found: D-023 pivot subsequently states Anthropic costs are absorbed by Claude Pro/Max
    subscription and tracked outside the plugin (DESIGN.md §0.3.5)
  Impact: Three different cost narratives coexist:
    1. Pre-review: $241/campaign with Anthropic billed
    2. Post-review with cache: $65/campaign IF playbook.md exists with 85% hit rate
    3. Post-pivot: ~$25/campaign external-only (Anthropic absorbed)
    The "saved" cache cost relies on `playbook.md` files that the corpus admits do not yet
    exist. ORCHESTRATION.md §3 uses the un-cached numbers. Roadmapper plans should not promise
    $65 totals without first scoping playbook.md authorship.
  Resolution path: Either (a) plan playbook.md authorship as an explicit milestone before any
    cost SLA narrows below ORCHESTRATION.md §3 figures, or (b) accept ORCHESTRATION.md §3
    targets ($66 copy / $150 design) as the planning baseline and reduce only after measurement.
  Surfaces in: decisions.md D-050; constraints.md CON-budget; context.md "Cost model".

---

### INFO (4)

[INFO] B5 (audit fix) reverted by P1.2 (multi-LLM review fix) — auto-resolved by recency + same precedence
  Found: DESIGN.md §0.2 B5 "Token economy — Decisão: NÃO dividir specs (qualidade > custo).
    Specs ficam integrais."
    source: plugins/nanobanana/skills/generate-ad/DESIGN.md §0.2 (PE audit pass)
  Found: DESIGN.md §0.4 P1.2 "Spec splitting com cache_control — system_core.md (≤8k tokens)
    carregado como system. playbook.md carregado como user message com cache_control:
    ephemeral. Reverte B5 da auditoria anterior."
    source: plugins/nanobanana/skills/generate-ad/DESIGN.md §0.4 (multi-LLM review pass, same doc)
  Resolution: P1.2 explicitly states it reverts B5. Both have precedence 0; latest pass wins
    by explicit marker ("Reverte B5"). Synthesis applied P1.2 (D-019). No operator action
    required — this is a properly-handled in-document supersession.

[INFO] design-writer per-placement → per-(formato × hook × copy_id) — auto-resolved by P0.6 marker
  Found: ORCHESTRATION.md §2 (Phase 3b) original cell schema referenced `placement` and
    `aspect_ratio` per cell, implying one design call per placement
    source: plugins/nanobanana/skills/generate-ad/ORCHESTRATION.md §2 (initial draft)
  Found: ORCHESTRATION.md §2 Phase 3b annotation "P0.6 fix (2026-04-25, multi-LLM review):
    design-writer NÃO é mais invocado por placement. Uma chamada por (formato × hook × copy_id)
    atende TODOS os placements desse formato."
    source: plugins/nanobanana/skills/generate-ad/ORCHESTRATION.md §2 (P0.6 annotation)
  Found: design-agent.spec.md §0.4 "P0.6 (review multi-LLM 2026-04-25): VOCÊ NÃO EMITE
    COMPOSITION."
    source: plugins/nanobanana/skills/generate-ad/references/design-agent.spec.md §0.4
  Resolution: P0.6 explicitly supersedes earlier per-placement model. All three specs
    (ORCHESTRATION + design + DESIGN) carry the P0.6 fix consistently. Captured as D-026.
    No operator action required.

[INFO] Anthropic Tool Use (B8) partially superseded by D-023 plugin pivot — auto-resolved by recency
  Found: DESIGN.md §0.2 B8 "Anthropic Tool Use em vez de YAML emit — agent-tools.json. API
    enforça schema."
    source: plugins/nanobanana/skills/generate-ad/DESIGN.md §0.2
  Found: DESIGN.md §0.3.5 "Pivot: plugin Claude Code (não sistema standalone) — `tool_choice:
    {type: tool}` e `response.content[0].input parsing` NÃO aplicáveis."
    source: plugins/nanobanana/skills/generate-ad/DESIGN.md §0.3.5
  Resolution: D-023 pivot says agent-tools.json continues as the **external validator** contract
    even though the runtime path no longer goes through Anthropic API directly. ORCHESTRATION.md
    §6 still calls out Tool Use mechanics; agent specs §0.1 still reference `emit_*` tool names.
    Synthesis captured both: D-022 (B8 Tool Use as schema spec) and D-023 (pivot — runtime is
    Task tool / Write tool YAML). No contradiction at the synthesis layer; both compose.

[INFO] Document-level cross-ref graph cycle — informational, no decision impact
  Found: DESIGN.md ↔ ORCHESTRATION.md ↔ {research,copy,design}-agent.spec.md form a cycle
    via "Documentos relacionados / pares" cross-references
    source: cross_refs fields in classifications/*.json
  Resolution: This is a structural cross-link cycle (each spec lists its peers and parents
    so readers can navigate), NOT a decision-precedence cycle. No claim depends on resolving
    another claim transitively. DFS over decision claims rather than navigation links shows
    no semantic cycle. Synthesis proceeded normally on all 7 specs. Documented for transparency
    so future ingest passes don't re-flag this as a pseudo-blocker.

---

## Auto-resolution summary

- Within-document supersessions (B5→P1.2, per-placement→P0.6): handled via in-doc explicit
  markers — no precedence override needed.
- Pivot supersession (B8 partial → D-023): both decisions retained with composition rule
  documented in decisions.md.
- Two genuine pending-decision contradictions inside DESIGN.md (§0.1 vs §9 on C20 and on NLP):
  surfaced as WARNINGS — synthesis chose the §0.1 ("Decisões tomadas") reading as canonical
  but flagged for operator confirmation.
- One cost-projection plausibility concern (D-050) raised because the cited 85% cache_control
  hit rate depends on a not-yet-authored artifact (playbook.md). Surfaced as a WARNING so
  roadmapper does not optimize plans against unverifiable savings.

## Operator review checklist before routing

- [ ] Confirm C20 evidence-link policy: strict-always (D-014) or opt-in flag
- [ ] Confirm Phase 0 NLP: Gemini-only (D-009) or local sentence-transformers default
- [ ] Confirm cost-planning baseline: ORCHESTRATION.md §3 figures (un-cached) until playbook.md
      is authored, OR commit to playbook.md authorship as an explicit milestone

After these three confirmations, routing to gsd-roadmapper is safe.

---

## Operator Resolutions (2026-04-29)

- **C20 evidence-link verification:** OPT-IN flag `--verify-evidence` (default off in dev, on in prod).
  - D-014 to be revised: strict-always reading is REJECTED. §9 item 9 stance prevails.
- **Phase 0 NLP backend:** Gemini-only (embedding + sentiment).
  - D-009 confirmed as authoritative. §9 item 4 marked stale and dropped.
  - research-agent.spec.md §3.5 (cosine ≥0.92 via Gemini embedding-004) corroborates.
- **Cost baseline for planning:** ORCHESTRATION.md §3 figures — $66 copy / $150 design / $241 total per campaign.
  - D-050 cost projection of ~$65 (cache-dependent) is NOT used as planning baseline.
  - playbook.md authorship is NOT mandated as a milestone — cache savings will be measured post-implementation and reductions made empirically.

All three WARNINGS resolved. Ingest is now safe to route to gsd-roadmapper.
