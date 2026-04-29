---
phase: 05-voice-researcher-subagent
plan: 08
subsystem: voice-researcher-subagent
tags: [agent, prompt, claude-code, plugin, d-023]
requires:
  - 05-02   # schemas referenced (voz_cliente.schema.json)
  - 05-05   # scripts/research_voice.py exists at the path the agent cites
  - 05-06   # scripts/classify_quotes.py exists at the path the agent cites
  - 05-07   # scripts/validate_research_external.py — soft dep (Wave-3 sibling, may run in parallel)
provides:
  - voice-researcher subagent definition (Markdown + frontmatter) consumed by Claude Code Task tool dispatcher
  - Static-check test bench locking the agent contract (12 assertions)
affects:
  - Plan 05-09 (run_research_agent.py) — depends on this file existing as `subagent_type=voice-researcher`
  - Future copy-writer / design-writer prompts (sister artifacts not yet created)
tech-stack:
  added: []
  patterns:
    - Claude Code subagent definition convention (frontmatter: name/description/tools/model/color)
    - D-023 plugin pivot — agent runs inside Claude Code's Task tool harness; no anthropic SDK / API key in body
    - Static contract tests via grep+regex+yaml.safe_load (no runtime LLM exercise)
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/agents/voice-researcher.md
    - plugins/nanobanana/tests/research/test_voice_researcher_agent.py
  modified: []
decisions:
  - "Agent body synthesizes spec sections 1-13 (operational); skips meta sections 0/8/9/12/14 per execution rules note in plan prompt"
  - "Soft skip on Plan-07 disk check: agent references validate_research_external.py path verbatim (contractual for Plan 09 dispatch); test pytest.skip()s the disk-existence check until Plan 05-07 lands the file"
  - "Frontmatter uses comma-separated `tools` string (matches sibling agents in plugins/nanobanana/agents/*.md, e.g. copy-writer.md)"
  - "Anti-patterns and self-validation lists embedded verbatim from spec sections 9 and 6"
metrics:
  duration_minutes: 12
  completed_date: 2026-04-29
  tasks_total: 2
  tasks_completed: 2
  files_created: 2
  files_modified: 0
  tests_added: 12
  tests_passing_total: 157
---

# Phase 5 Plan 08: Voice-Researcher Subagent Definition — Summary

**One-liner:** Author the Claude Code subagent file `agents/voice-researcher.md` per D-023 plugin pivot — synthesizes research-agent.spec.md sections 1-13 (LGPD, dedup ≥0.92, bucket floor 60%, cache_safe, prompt-injection sanitization, 10-step workflow) into an operational system prompt with frontmatter; locks the contract with 12 static-check pytest assertions.

## Outcome

Plan 09 (`run_research_agent.py`) now has a concrete `subagent_type="voice-researcher"` to dispatch via the Claude Code Task tool. The agent body cites the three Phase-5 script paths verbatim (`scripts/research_voice.py`, `scripts/classify_quotes.py`, `scripts/validate_research_external.py`) and embeds the spec's hard constraints + 10-check self-validation + 10 anti-patterns. Static tests guard against drift (e.g., accidental `import anthropic` or assignment of `ANTHROPIC_API_KEY` would fail CI).

## Tasks Executed

| # | Task | Type | Commit | Files |
|---|------|------|--------|-------|
| 1 | Author `agents/voice-researcher.md` synthesizing the 14-section spec | feat | `c06828d` | `plugins/nanobanana/skills/generate-ad/agents/voice-researcher.md` (354 lines) |
| 2 | `test_voice_researcher_agent.py` — static checks on agent .md (TDD-style, 8 assertion areas → 13 collected tests) | test | `84dc9d2` | `plugins/nanobanana/tests/research/test_voice_researcher_agent.py` (262 lines) |

## Agent File Structure (354 lines)

### Frontmatter
```yaml
name: voice-researcher
description: Pesquisa voz do cliente para campanhas DR brasileiras (suplementos 50+) ...
tools: Bash, Read, Write, Glob, Grep, WebSearch
model: opus
color: blue
```

### Body sections (PT-BR)
1. **Identidade** — Pesquisador sênior 55+ DR; orquestrador, não LLM puro; produz 7 arquivos
2. **Inputs Esperados** — briefing + cache global TTL 90d
3. **Constraints Inegociáveis (LOCKED)** — 10 sub-itens (LGPD, atribuição, idioma PT-BR, length 40-2000, dedup ≥0.92, volume balanceado, persona ≥10, concorrente ≥10, cache integridade, custo $25)
4. **Imunidade a Prompt Injection** (spec §0.3) — padrões a sanitizar + flag `flags.suspicious: true`; orquestrador wrappa em `<quote_data>` (não o agente)
5. **Workflow Determinístico (10 passos)** — Cache check → Exploração WebSearch → research-config.yaml → Apify → Classify → Síntese (7 arquivos) → Self-validation → Validador externo → Cache save → Reporte
6. **Retry Protocol** (spec §7) — 7 cenários
7. **Iteração Entre Campanhas** (spec §10) — re-invocação, nicho relacionado, validação cross-batch
8. **O Que Você NÃO Faz** — copy/design/inventar quotes/anthropic SDK/pular self-validation
9. **Anti-patterns Globais** — 10 numerados (spec §9)
10. **Glossário** — 10 termos (spec §13)
11. **Contrato Canônico** — referências a spec, agent-tools.json, schemas, ORCHESTRATION.md, DESIGN.md

## Static-Check Test Approach

`test_voice_researcher_agent.py` (262 lines, 13 collected tests):

| Test | Asserts |
|------|---------|
| `test_agent_file_exists` | File present at `agents/voice-researcher.md`, ≥280 lines |
| `test_frontmatter_valid` | yaml.safe_load OK; `name == "voice-researcher"`; description ≥40 chars; required tools `{Bash, Read, Write, Glob, Grep, WebSearch}` all present |
| `test_no_anthropic_api_key_usage` | `ANTHROPIC_API_KEY = "..."` absent (assignment-pattern, not negation prose); no `anthropic.messages.create(`; no `anthropic.Anthropic(`; no `import anthropic`; no `client.messages.create(`; no `tool_choice: {type: "tool"}` |
| `test_script_path_referenced[research_voice.py]` | Substring present in body |
| `test_script_path_referenced[classify_quotes.py]` | Substring present in body |
| `test_script_path_referenced[validate_research_external.py]` | Substring present in body |
| `test_referenced_script_exists_on_disk[research_voice.py]` | File exists (Plan 05-05) |
| `test_referenced_script_exists_on_disk[classify_quotes.py]` | File exists (Plan 05-06) |
| `test_validate_research_external_referenced_even_if_pending` | Reference present in body; soft `pytest.skip()` on disk-existence (Plan 05-07 may run in parallel) |
| `test_self_validation_10_checks_listed` | Within self-validation section, items 1–10 all enumerated |
| `test_hard_constraints_lgpd_present` | Body mentions `LGPD`, `PII`, `cache_safe`, and dedup threshold (`≥0.92` or `cosine ... 0.92`) |
| `test_anti_patterns_listed` | ≥10 numbered items in Anti-patterns section |
| `test_no_real_secrets_committed` | No `*_(KEY|TOKEN|SECRET)="..."` literals; no `apify_api_*` token; no `AIza*` Google key |

**Result:** 12 passed, 1 skipped (Plan 05-07 disk-existence soft skip).

## Test Count Delta

- Before: 145 tests in `tests/research/`
- After:  157 tests (+12 from this plan, all passing; +1 skipped pending Plan 05-07)

Run: `cd plugins/nanobanana && /root/projects/marketing/.venv-nanobanana/bin/python -m pytest tests/research/ -q` → `157 passed in 15.11s`.

## Deviations from Plan

None — plan executed as written.

The Plan 05-07 dependency (validate_research_external.py existence) was handled gracefully by `pytest.skip()` rather than failing — the agent contract reference is preserved verbatim, and when Plan 05-07 commits the script the test will auto-promote from skip to pass with no agent-file changes required.

## Self-Check: PASSED

- `plugins/nanobanana/skills/generate-ad/agents/voice-researcher.md` — FOUND (354 lines, ≥280)
- `plugins/nanobanana/tests/research/test_voice_researcher_agent.py` — FOUND (262 lines, ≥80)
- Commit `c06828d` (feat 05-08) — FOUND in `git log`
- Commit `84dc9d2` (test 05-08) — FOUND in `git log`
- Final pytest run on full research suite: 157 passed, 1 skipped, 0 failed

## Next

- Plan 05-07 (sibling Wave 3) lands `scripts/validate_research_external.py` → the soft-skipped disk-existence test promotes to pass automatically.
- Plan 05-09 builds `scripts/run_research_agent.py` which dispatches via Task tool with `subagent_type="voice-researcher"` reading the body of this file.
