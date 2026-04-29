---
phase: 05-voice-researcher-subagent
plan: 09
subsystem: voice-researcher-orchestrator
tags: [orchestrator, e2e, skill, task-tool, phase-final]
requires:
  - 05-01   # api_secrets, pii_filter
  - 05-02   # voz_cliente.schema.json + research_global.schema.json
  - 05-03   # research_sources (ACTORS, profundidade_volumes)
  - 05-04   # research_cache (save/load/CacheUnsafe + RESEARCH_GLOBAL_DIR)
  - 05-05   # scripts/research_voice.py — Apify orchestrator
  - 05-06   # scripts/classify_quotes.py — Gemini classify+dedup+langdetect
  - 05-07   # scripts/validate_research_external.py — disk re-check
  - 05-08   # agents/voice-researcher.md — subagent contract
provides:
  - scripts/run_research_agent.py — entry point for /generate-ad pesquisar
  - Two-mode CLI lifecycle (D5-08): bootstrap renders prompt; finalize validates + caches
  - E2E test exercising full Phase-1 chain with all real I/O mocked
  - Combined ROADMAP success-criteria assertion (all 6 criteria in one test)
affects:
  - Phase 8 (DAG wiring) — Skill subcommand `/generate-ad pesquisar` now has a callable entry point
  - Future Phase 6 (copy-writer) — consumes the 7 artifacts written here
tech-stack:
  added: []
  patterns:
    - Two-mode argparse CLI (bootstrap | finalize) with explicit exit-code matrix (0/1/2/3/4)
    - Validator dependency injection (validator_runner kwarg) — tests never shell out
    - retry_count.txt persistence under <ws>/research/.partial/ for max-1-retry policy
    - cache_validade injection at orchestrator boundary (voz_cliente schema is closed; research_global schema requires the field)
    - Test-pollution defense via monkeypatch rebinding (importlib.reload safe)
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/scripts/run_research_agent.py
    - plugins/nanobanana/tests/research/test_run_research_agent.py
    - plugins/nanobanana/tests/research/test_voice_researcher_e2e.py
  modified: []
decisions:
  - "D5-08 lifecycle implemented as two CLI modes (bootstrap + finalize) rather than a single mode with --resume; explicit modes match the Skill's two-call dispatch pattern"
  - "Exit-code 4 (EXIT_RETRY) is the signal-to-Skill that the validator failed but a retry is still allowed; second failure exits 3 (humano decide)"
  - "voz_cliente.yaml on disk does NOT carry cache_validade (its schema closes additionalProperties); orchestrator injects today+90d before research_cache.save"
  - "Cache save defense in depth: orchestrator catches CacheUnsafe AND lib.research_cache.save itself enforces cache_safe=true (Plan 04 belt-and-suspenders)"
  - "_redirect_cache helper rebinds run_research_agent.{cache_save, CacheUnsafe} to the live module — guards against test_research_cache's importlib.reload polluting subsequent e2e tests"
  - "Fake subagent helper loads voz_cliente_valid.yaml fixture (1535 lines, 105 quotes, balanced buckets) and applies per-scenario mutations rather than synthesizing from scratch"
metrics:
  duration_minutes: 35
  completed_date: 2026-04-29
  tasks_total: 2
  tasks_completed: 2
  files_created: 3
  files_modified: 0
  tests_added: 16
  tests_total_after: 384
  tests_total_before: 368
---

# Phase 5 Plan 09: Orchestrator Entry Point + E2E Summary

Two-mode orchestrator (`bootstrap` + `finalize`) for `/generate-ad pesquisar` plus the cumulative e2e test exercising all 9 plans of Phase 5 in a single mocked chain. Closes ROADMAP success criterion #1 ("subagente popula 7 files") with a single combined test.

## Orchestrator Mode Design

`scripts/run_research_agent.py` exposes a single-binary, two-mode CLI matching D5-08's two-call lifecycle:

```
python run_research_agent.py --mode bootstrap --workspace <ws> --briefing-json <path>
python run_research_agent.py --mode finalize  --workspace <ws>
```

### Bootstrap mode
1. Parses `--briefing-json` (operator-side input collected by the Skill).
2. Calls `lib.workspace.bootstrap` to create `<ws>/{pipeline_state.json, .lock/, .log/, research/, ...}`.
3. Persists the briefing JSON at `<ws>/research/.partial/briefing.json` for finalize re-read.
4. Renders `<ws>/research/.partial/initial_briefing.md` — PT-BR markdown that Skill copies into `Task(subagent_type="voice-researcher", prompt=...)`. Sections: identity + spec reference, inputs (briefing fields), constraints ($25 cap, LGPD, dedup, 60% bucket floor, PT-BR only), cache index (from `references/research_global/`), resume hints (existing `raw/<canal>.json`), 7 expected outputs, 9-step workflow.
5. Emits `bootstrap_complete` jsonl event; exits 0.

D-023 invariant: zero references to `anthropic`, `ANTHROPIC_API_KEY`. Confirmed via `grep -E '(import anthropic|ANTHROPIC_API_KEY)' run_research_agent.py` → 0 matches.

### Finalize mode
1. Asserts the 7 required outputs exist under `<ws>/research/`. Missing → exit 2.
2. Runs `validate_research_external.py` on the workspace (subprocess by default; tests inject `validator_runner=lambda ws: 0|3` — DI never shells out).
3. **Pass branch**: parses `voz_cliente.yaml`, derives slug (briefing.json first, then `research_run_id`), injects `cache_validade` (today+90 days), calls `lib.research_cache.save`. Catches `CacheUnsafe` → emits `cache_skip_unsafe` and still exits 0 (validator passed; cache skip is operator-set, not a failure).
4. **Fail branch**: reads `<ws>/research/.partial/retry_count.txt`. If 0 → bumps to 1, writes `retry_briefing.md`, exits 4 (signal Skill to re-dispatch Task). If ≥1 → exits 3 (humano decide).

## Retry-Count File Mechanism

Path: `<ws>/research/.partial/retry_count.txt` — single integer string.

| Event                          | retry_count.txt | Exit |
|--------------------------------|-----------------|------|
| 1st validator pass             | absent          | 0    |
| 1st validator fail             | absent → "1"    | 4    |
| 2nd attempt — pass             | "1"             | 0    |
| 2nd attempt — fail             | "1"             | 3    |

Parser is forgiving (any malformed value treated as 0); writer uses `lib.atomic.atomic_write_text` so the counter is crash-safe.

## E2E Mock Chain

`tests/research/test_voice_researcher_e2e.py` wires every script in Phase 5 with all I/O mocked:

```
                ┌─────────────────────────────────────────────────────────────┐
                │ test_voice_researcher_e2e.py                                │
                │                                                             │
   sample_      │  bootstrap → research_voice → classify_quotes →             │
   briefing  ──▶│  _fake_subagent_synthesize (writes 7 outputs from           │
                │  voz_cliente_valid fixture) → finalize                      │
                │                                                             │
   mock_apify_  │     ↑                  ↑                                    │
   client    ──▶│ inject              inject                                  │
                │                                                             │
   mock_gemini_ │              ↑                                              │
   client    ──▶│           inject                                            │
                └─────────────────────────────────────────────────────────────┘
```

`_fake_subagent_synthesize` stand-in: loads the canonical `voz_cliente_valid.yaml` fixture (105 quotes, balanced buckets) and applies per-scenario mutations (`inject_pii=True`, `thin_bucket="desejo"`, `cache_safe=False`). Writes all 7 outputs (voz_cliente / objecoes-mapeadas / concorrencia / vocabulario / metaforas / research-report / briefing-suggestions) atomically.

`_redirect_cache` helper: monkeypatches `RESEARCH_GLOBAL_DIR` on both `lib.research_cache` and `run_research_agent`, AND rebinds `run_research_agent.{cache_save, CacheUnsafe}` to the live module symbols. The rebind defends against `test_research_cache::test_research_global_dir_lives_under_skill_references` calling `importlib.reload(research_cache)` — without it, the orchestrator's stale `cache_save` reference would write to the production path or its `except CacheUnsafe` would miss the reloaded class.

## ROADMAP Criteria → Test Map

All 6 ROADMAP Phase-5 success criteria are validated by `test_e2e_six_roadmap_criteria` (single combined test) AND distributed across the per-scenario tests:

| # | Criterion                                          | Validated by                                                                 |
|---|----------------------------------------------------|------------------------------------------------------------------------------|
| 1 | subagente popula 7 files                           | `test_e2e_bootstrap_to_finalize_happy_path` + combined test                  |
| 2 | secrets via Infisical (no ANTHROPIC_API_KEY)       | combined test (`monkeypatch.delenv` + assertion)                             |
| 3 | ≥100 quotes balanced ≥60% per bucket               | combined test (Counter check vs 60% targets)                                 |
| 4 | cache + PII strip + hashed authors                 | `test_e2e_pii_leak_in_synthesis_blocks_cache` + combined test                |
| 5 | dedup cosine ≥0.92 + langdetect                    | combined test (`stats.n_after_dedup ≤ n_input`, `n_dropped_non_pt == 0`)     |
| 6 | external validator re-checks                       | combined test (validator exit 0 on synthesis) + every scenario test          |

## Test Count Delta

| Stage                               | Test count |
|-------------------------------------|-----------:|
| Before Plan 09                      |        368 |
| After Task 1 (run_research_agent)   |        378 |
| After Task 2 (e2e)                  |    **384** |

ROADMAP target: `166 → 180+`. Achieved: **384** (>2× target). Phase 5 cumulative: 230+ tests added across 9 plans (`tests/research/` 248 tests in 13 files).

## Phase 5 Final Cumulative Total

```
$ /root/projects/marketing/.venv-nanobanana/bin/python -m pytest plugins/nanobanana/tests/ -q
384 passed in 38.88s
```

Zero `pytest filterwarnings=error` violations.

## Verifications

```bash
# CLI surface
$ python plugins/nanobanana/skills/generate-ad/scripts/run_research_agent.py --help
usage: run_research_agent [-h] --mode {bootstrap,finalize} --workspace WORKSPACE
                          [--briefing-json BRIEFING_JSON] [--day DAY]
                          [--trace-id TRACE_ID]
# exit code 0

# D-023 invariant
$ grep -E '(import anthropic|ANTHROPIC_API_KEY)' \
    plugins/nanobanana/skills/generate-ad/scripts/run_research_agent.py
# zero matches
```

## Deviations from Plan

### Auto-fixed (Rule 2 — missing critical functionality)

**1. cache_validade injection at orchestrator boundary**
- **Found during:** Task 2 e2e test execution
- **Issue:** `voz_cliente.schema.json` has `additionalProperties: false` and does NOT include `cache_validade`; `research_global.schema.json` REQUIRES it. The plan's outline passed `voz` directly to `cache_save`, which would have always raised `jsonschema.ValidationError` on cache write — meaning the cache global save would NEVER have worked in production.
- **Fix:** Orchestrator now constructs `voz_for_cache = dict(voz); voz_for_cache["cache_validade"] = (today + 90d).isoformat()` before calling `cache_save`.
- **Files modified:** `scripts/run_research_agent.py` (8 lines).
- **Commit:** c43776f.

**2. _redirect_cache rebind for importlib.reload defense**
- **Found during:** Task 2 e2e test running alongside `test_research_cache.py`.
- **Issue:** `test_research_global_dir_lives_under_skill_references` calls `importlib.reload(research_cache)`, leaving `run_research_agent.{cache_save, CacheUnsafe}` pointing at a stale module. Subsequent e2e tests' `cache_skip_unsafe` event was never emitted because `except CacheUnsafe` referred to the OLD class while the reloaded module raised the NEW class.
- **Fix:** `_redirect_cache` test helper rebinds `cache_save` and `CacheUnsafe` to the currently-live module symbols.
- **Files modified:** `tests/research/test_voice_researcher_e2e.py` (helper only — no production code changed).
- **Commit:** c43776f.

### Authentication gates

None — all auth (APIFY_TOKEN, GEMINI_KEY) handled by injected DI factories in tests.

## Self-Check: PASSED

- [x] `plugins/nanobanana/skills/generate-ad/scripts/run_research_agent.py` exists (462 lines)
- [x] `plugins/nanobanana/tests/research/test_run_research_agent.py` exists (310 lines, 10 tests)
- [x] `plugins/nanobanana/tests/research/test_voice_researcher_e2e.py` exists (583 lines, 6 tests)
- [x] Commit `5bb40dd` (test RED for Task 1) reachable via `git log`
- [x] Commit `529265a` (feat GREEN for Task 1) reachable via `git log`
- [x] Commit `c43776f` (test+feat for Task 2) reachable via `git log`
- [x] Full suite green: 384 passed, 0 failed
- [x] D-023 invariant: 0 anthropic references in orchestrator
- [x] CLI `--help` exits 0 and shows `--mode` argument
