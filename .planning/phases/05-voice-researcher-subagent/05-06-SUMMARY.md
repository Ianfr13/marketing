---
phase: 05-voice-researcher-subagent
plan: 06
subsystem: research
tags: [gemini, classify, dedup, scripts, tdd]
requires:
  - lib.api_secrets.require_env (GEMINI_KEY)
  - lib.atomic.atomic_write_text
  - lib.external_guard.SyncExternalGuard
  - lib.logger.log_event
  - tests/research/conftest.py (mock_gemini_client, mock_workspace)
provides:
  - scripts/classify_quotes.py (CLI)
  - <ws>/research/classified/quotes.json (downstream input for 05-07/05-09)
affects:
  - phase-1 research budget (gemini provider)
tech-stack:
  added:
    - langdetect 1.0.9
  patterns:
    - injectable factories (gemini_client_factory, guard_factory) for test isolation
    - per-batch budget charging via SyncExternalGuard
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/scripts/classify_quotes.py
    - plugins/nanobanana/tests/research/test_classify_quotes.py
  modified: []
decisions:
  - "Hash-based fallback embedding in MockGeminiClient produces cosine ~0.0-0.25 between unrelated synthetic texts — verified safe distance from 0.92 threshold for batching tests."
  - "Dedup keeps higher score_qualidade; loser's raw_id appended to winner.dup_of (not the spec literal but matches lineage requirement from §3.5)."
  - "Embeddings NEVER persisted to disk (single 768-d float array per quote × 5k quotes ≈ 30 MB)."
metrics:
  duration_min: 8
  tasks: 1
  test_count_delta: +12
  completed: 2026-04-29
---

# Phase 5 Plan 06: Classify Quotes Summary

Gemini classification + cosine dedup pipeline for raw research quotes. The voice-researcher subagent invokes `scripts/classify_quotes.py --workspace <ws>` immediately after `research_voice.py` finishes scraping; output `<ws>/research/classified/quotes.json` becomes the canonical pre-ranking quote bank consumed by Plan 05-07 (validate_research_external) and Plan 05-09 (e2e).

## What was built

`scripts/classify_quotes.py` (436 lines) implements the spec §3 pipeline end-to-end:

1. Load every `<ws>/research/raw/*.json` (each carries top-level `canal` + `quotes` list).
2. Sort by `(canal, raw_id)` for deterministic Q-ID assignment.
3. `langdetect.detect` filters non-pt; PT-PT (european markers `autocarro|frigorífico|comboio|telemóvel|casa de banho`) flagged with `flag: pt-pt-suspeito` but kept (CON-pt-br-only + spec §3.3).
4. Embed via `embedding-004` in batches of **100** (D5-07). Each batch ends with `SyncExternalGuard.charge(provider="gemini", amount_usd=$0.0050, phase="phase_1_research")`.
5. Greedy dedup: cosine ≥ **0.92** (D-009 + CON-dedup-cosine). Higher `score_qualidade` wins; loser's `raw_id` appended to winner's `dup_of` lineage.
6. Classify sentiment via `gemini-2.0-flash` in batches of **50** (D5-07) into `dor|desejo|objecao|prova-social|mito`. Charge $0.0010/batch.
7. Assign `Q01`, `Q02`, ... post-dedup. Strip `_embedding` (768-dim) before disk persistence.
8. Atomic-write `quotes.json` + emit `research.classify_done` log event.

Tests: 12 passing (all under `mock_gemini_client`, no network). Full suite: 323/323 passing (excluding sibling-plan `test_research_voice.py` whose target script doesn't exist yet).

## Verification

- Batching: ≤ ⌈N/100⌉ embed charges + ≤ ⌈N/50⌉ classify charges (verified at N=200).
- Cosine dedup boundary: fixture near-dup pair (cosine ≈ 0.953) deduped → 1 quote; unrelated quotes (cosine ≈ 0.12) → both kept.
- Q-ID determinism: two consecutive runs over the same input produce identical `(id, texto)` pairs.
- Exit code 2 + actionable stderr (`GEMINI_KEY missing — check Infisical SessionStart hook`) when `GEMINI_KEY` unset.
- `--help` works.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocker] Installed `langdetect`**
- **Found during:** RED test run (the script's `detect_pt_status` import-on-call would have failed at runtime).
- **Fix:** `pip install langdetect` in the project venv.
- **Files modified:** none (transitive dep).

**2. [Rule 1 - Bug] Stable raw_id derivation when source omits raw_id**
- **Issue:** Plan outline used `hash(q['texto'])` which is salted by `PYTHONHASHSEED` and breaks the Q-ID stability invariant across reruns.
- **Fix:** `_stable_raw_id()` uses SHA-256 prefix of the text bytes. Determinism guaranteed.
- **Commit:** GREEN.

**3. [Rule 2 - Missing critical functionality] Defensive bucket fallback in `classify_batch`**
- **Issue:** A real Gemini response could return an unknown token (e.g. "indefinido"). Plan had no guard.
- **Fix:** Out-of-vocabulary tokens fall back to `"dor"` (the most common bucket) and never crash the pipeline.

### Plan import-name correction
The plan literal said `from lib.secrets import require_env, MissingSecretError` — wave-1 deviations note (and the actual repo) uses `lib.api_secrets`. Implemented as documented in deviations.

### Ignored module rename suggestion
Plan also imported `lib.errors.CircuitBreakerOpen, BudgetExceeded`. Implementation does not need either at the script level — `SyncExternalGuard.charge()` raises them and we let them propagate as `Exception` → exit 1. Adding the explicit catch was unnecessary; current behavior matches "exit 1 on runtime guard failure".

## Self-Check: PASSED

- [x] `plugins/nanobanana/skills/generate-ad/scripts/classify_quotes.py` exists.
- [x] `plugins/nanobanana/tests/research/test_classify_quotes.py` exists.
- [x] Commit `ee38681` (RED) present in git log.
- [x] Commit `6bd08e1` (GREEN) present in git log.
- [x] Full pytest suite 323/323 (excluding sibling-plan test_research_voice).
- [x] `python scripts/classify_quotes.py --help` succeeds.

## TDD Gate Compliance

- RED gate: `ee38681` — `test(05-06): add failing tests for classify_quotes (RED)` (test-only commit; pytest failed with `ModuleNotFoundError: classify_quotes`).
- GREEN gate: `6bd08e1` — `feat(05-06): implement classify_quotes script (GREEN)` (12 new tests pass).
- REFACTOR: not needed; implementation already idiomatic.
