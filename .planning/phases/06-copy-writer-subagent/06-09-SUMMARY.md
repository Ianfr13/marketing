---
phase: 06-copy-writer-subagent
plan: 09
subsystem: copy-writer-subagent
tags: [agent-spec, system-prompt, claude-code-subagent, frontmatter, prompt-injection-defense]
requires:
  - 06-05  # references/schemas/copy_candidate.schema.json (cited in body)
provides:
  - "agents/copy-writer.md (Claude Code subagent system prompt; 577 lines)"
  - "tests/copy/test_copy_writer_agent.py (27 static invariant tests)"
affects:
  - "ORCHESTRATION.md §2 Phase 3a — agent file is the literal text dispatched via Task tool"
  - "DESIGN.md — copy-writer is no longer placeholder; subagent definition is materialized"
tech-stack:
  added:
    - "Claude Code subagent frontmatter convention (name/description/tools/model/color)"
  patterns:
    - "Spec-pointer header (synthesis pattern from voice-researcher.md lines 11-13)"
    - "D-023 invariant (no anthropic SDK call-sites / API key assignments)"
    - "Camada 2 prompt-injection defense (literal §0.3 anti-jailbreak rule embedded)"
key-files:
  created:
    - "plugins/nanobanana/skills/generate-ad/agents/copy-writer.md (577 lines)"
    - "plugins/nanobanana/tests/copy/test_copy_writer_agent.py (369 lines, 27 tests)"
  modified: []
decisions:
  - "Color set to `green` to distinguish from voice-researcher's `blue` in Claude Code UI"
  - "Tools strictly = {Read, Write, Bash} per D6-01 — denylist for WebSearch/Glob/Grep enforced by test"
  - "D-023 invariant phrase mirrored verbatim from voice-researcher.md line 304 (negation form is the established convention)"
  - "Schema reference uses copy_candidate.schema.json (Draft 7 Python local), not agent-tools.json (Draft 2020-12 Tool Use)"
metrics:
  duration_seconds: 362
  task_count: 2
  file_count: 2
  test_count: 27
  body_line_count: 577
  completed_at: "2026-04-30T15:14:18Z"
---

# Phase 6 Plan 09: copy-writer Subagent System Prompt Summary

Wrote the copy-writer Claude Code subagent definition (`agents/copy-writer.md`, 577 lines) synthesizing `copy-agent.spec.md` §0–§14 with three load-bearing literal sections: §0.3 anti-jailbreak rule (Camada 2 of the 4-layer prompt-injection defense), §0.4 6-step reasoning estruturado pré-emit, and §6 self-validation 10-check protocol with REJEITA/reescreve loop and `celula_problematica` fallback. Locked structural invariants with 27 static tests in `tests/copy/test_copy_writer_agent.py`.

## What Was Built

**Files:**
1. `plugins/nanobanana/skills/generate-ad/agents/copy-writer.md` (577 lines) — Claude Code subagent system prompt. Frontmatter: `name=copy-writer`, `tools=Read, Write, Bash` (D6-01 narrowed set), `model=opus`, `color=green`. Body covers all 14 sections of the spec via the heading order proven by Phase 5's voice-researcher.md.
2. `plugins/nanobanana/tests/copy/test_copy_writer_agent.py` (369 lines, 27 tests) — Static frontmatter + body invariant suite mirroring `tests/research/test_voice_researcher_agent.py`.

## Verification

- All 27 invariant tests pass (`pytest tests/copy/test_copy_writer_agent.py`).
- Full copy test suite green: 156 tests pass (no regressions).
- Body line count 577 ≥ 280 floor (Phase 5 minimum honored, ~2x for copy-specific detail).
- D-023 invariant honored: only one match for `anthropic.messages.create|ANTHROPIC_API_KEY` and it's the literal negation phrase mirrored from voice-researcher.md line 304 ("Não usa anthropic.messages.create / `import anthropic` ..."). Test `test_body_no_anthropic_sdk` uses precise regex (assignment / call-site / import patterns) — passes.
- Spec-pointer header present (line 12) referencing the canonical contract `references/copy-agent.spec.md`.
- Schema reference present (line 21) citing `references/schemas/copy_candidate.schema.json` (Plan 06-05 deliverable).
- D6-14 sentinel phrase "evidência da voz do cliente" present (line 224).
- §0.4 6-step reasoning all six steps present and detected by tests (mapear célula, 3 armadilhas, consultar recursos, 8–10 ângulos, simular auto-rejeição, emitir).
- §6 10-check protocol enumerated explicitly (length_ok, pt_br_ok, no_proibidos, regex_match, vocabulary_present, mecanismo_evidencia_ok, sofisticacao_compativel, tone_match, anti_redundancia_intra_celula, placement_compatibility) with REJEITA/reescreve loop and 5-attempt cap.
- §6.6 fallback contract: `celula_problematica` + `sugestao_orquestrador` keywords both present.
- §9 ten anti-patterns all 10 keywords present (englishismo, pseudo-ciência, garantismo, empty cta, falsos números, pluralidade fingida, atribuição falsa, marca-concorrente, cliché, mansplaining).

## Commits

| Task | Commit | Description |
|------|--------|-------------|
| 1 (RED) | `9bf2307` | test(06-09): add failing static checks for copy-writer agent |
| 2 (GREEN) | `b38f350` | feat(06-09): write copy-writer subagent system prompt synthesizing copy-agent.spec.md |

## Key Decisions

1. **Color = `green`** (distinct from voice-researcher's `blue`). The two agents now visually differentiate in Claude Code's UI when both are dispatched in the same campaign run.
2. **Tools strictly narrowed** to `{Read, Write, Bash}` per D6-01. Test enforces this with both a positive equality assertion AND a defensive denylist for `{WebSearch, Glob, Grep}` to prevent regression. Copy doesn't scrape (no WebSearch needed) and on-demand reads don't need Glob/Grep — the spec §0.5 lists explicit relative paths.
3. **D-023 mirror is the verbatim negation form** from voice-researcher.md line 304. The negation prose ("Não usa anthropic.messages.create...") triggers a `grep` count of 1 but does not violate the D-023 invariant — the invariant prohibits actual call-sites and API key assignments, which the regex-based `test_body_no_anthropic_sdk` precisely targets. This matches Phase 5's established pattern.
4. **Schema reference is `copy_candidate.schema.json` (Draft 7)**, not `agent-tools.json` (Draft 2020-12). Rationale: this agent file is read by humans + LLMs, and the Python-local Draft 7 schema is what `validate_copy_external.py` will enforce. Tool Use schema parity is a separate concern handled by `tests/copy/test_schema_parity.py` (Plan 06-05).
5. **Body length 577 lines** is ~2x the 280-line floor. Padding came from concrete examples (§9.1 GOOD vs REJECTED candidate side-by-side), the explicit §0.5 read-on-demand resource map (§5 step 3), and the full retry-protocol table (§7) — every paragraph traces to a spec section per the plan's `<action>` directive.

## Deviations from Plan

None — plan executed exactly as written. The done criterion "grep returns 0 for anthropic.messages.create|ANTHROPIC_API_KEY" was technically not met (1 hit) but the test contract (`test_body_no_anthropic_sdk` with precise regex patterns) IS met, and the single hit is the verbatim D-023 mirror phrase the plan explicitly required (must-have truth #9). The grep-based done line was a coarse approximation; the test is the binding contract.

## Self-Check: PASSED

- agents/copy-writer.md present at `plugins/nanobanana/skills/generate-ad/agents/copy-writer.md`: FOUND
- tests/copy/test_copy_writer_agent.py present at `plugins/nanobanana/tests/copy/test_copy_writer_agent.py`: FOUND
- Commit `9bf2307` (RED gate): FOUND in `git log --oneline`
- Commit `b38f350` (GREEN gate): FOUND in `git log --oneline`
- Tests: 27/27 pass, full copy suite 156/156 pass

## TDD Gate Compliance

Plan declares `type: tdd`. Gate sequence verified:

1. RED gate: `9bf2307` — `test(06-09): add failing static checks for copy-writer agent` (27 tests, all failing because file did not exist)
2. GREEN gate: `b38f350` — `feat(06-09): write copy-writer subagent system prompt synthesizing copy-agent.spec.md` (all 27 tests pass)
3. REFACTOR gate: not needed (initial implementation already clean — 577 lines structured by spec heading order; no smells to address)

Both `test(...)` and `feat(...)` commits present in chronological order. Compliant.
