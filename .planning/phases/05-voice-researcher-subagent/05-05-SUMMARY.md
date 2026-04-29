---
phase: 05-voice-researcher-subagent
plan: 05
subsystem: research
tags: [apify, orchestrator, parallel, lgpd, breaker]

dependency_graph:
  requires:
    - lib.api_secrets (require_env, hash_username, MissingSecretError)
    - lib.pii_filter (scrub_quotes)
    - lib.research_sources (ACTORS, profundidade_volumes)
    - lib.external_guard (SyncExternalGuard)
    - lib.atomic (atomic_write_text)
    - lib.logger (log_event, tail)
    - lib.errors (BudgetExceeded, CircuitBreakerOpen)
  provides:
    - scripts/research_voice.py (CLI subprocess for voice-researcher subagent)
    - run_apify_scrape (per-channel scrape function, exported for tests)
    - main (CLI entry point with apify_client_factory + guard_factory DI)
  affects:
    - <workspace>/research/raw/<canal>.json (one JSON per scraped channel)
    - <workspace>/.log/research.jsonl (scrape_started/completed/pii_stripped/cache_hit_local/breaker_open)
    - <workspace>/pipeline_state.json (phases.phase_1_research.cost_usd)

tech-stack:
  added:
    - PyYAML (config parsing)
    - concurrent.futures.ThreadPoolExecutor (D5-04 parallel orchestration)
  patterns:
    - dependency-injection factories (apify_client_factory, guard_factory) for testability
    - rate_limit_sync BEFORE actor.call (gates runaway spend on open breaker)
    - per-channel atomic JSON write under <ws>/research/raw/

key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/scripts/research_voice.py
    - plugins/nanobanana/tests/research/test_research_voice.py
  modified: []

decisions:
  - "Token check runs BEFORE apify-client SDK import so missing APIFY_TOKEN always wins with the actionable Infisical message — secrets management is the more common deployment failure mode than missing pip dependency."
  - "rate_limit_sync('apify') is acquired inside run_apify_scrape (per-channel) instead of once around the executor: this preserves per-channel breaker semantics if a future change makes the breaker fail-soft per-channel, and keeps the test that pre-opens the breaker authoritative even with a single channel in the config."
  - "Quote ID assignment is deferred to classify_quotes.py (Plan 05-06) — research_voice writes quotes with id=None and a raw_id (Apify's native item ID) so downstream classification can mint stable Q01/Q02/... IDs once dedup runs."

metrics:
  duration: ~30 min
  completed: 2026-04-29
  tasks: 1
  test_count_delta: +14 (research suite 81 -> 107 incl. unrelated 12 tests from earlier 05-06 plan; project suite +14)
  lines_added: 897 (script 413 + tests 484)
---

# Phase 5 Plan 05: Apify Voice Orchestrator Summary

`scripts/research_voice.py` is the cost-heavy subprocess that the
`voice-researcher` subagente invokes via Bash to scrape raw quotes from up to
8 Apify-backed channels in parallel, applies LGPD PII strip and channel-aware
username hashing, and persists per-canal raw outputs under
`<workspace>/research/raw/`. All Apify cost flows through `SyncExternalGuard`
so the existing circuit breaker can stop runaway spend.

## Orchestrator Design

```
                +----------------------------+
                | research-config.yaml       |
                | (channels[], profundidade, |
                |  guard config)             |
                +-------------+--------------+
                              |
                       (yaml.safe_load)
                              |
                              v
+-----------------------------+-----------------------------+
| main(argv, *, apify_client_factory, guard_factory)        |
|  1. parse + validate config (exit 2 on bad shape)         |
|  2. require_env("APIFY_TOKEN") OR DI factory (exit 2)     |
|  3. SyncExternalGuard(workspace, guard_cfg)               |
|  4. partition channels: existing JSON -> cache_hit_local  |
|     missing -> pending list                               |
|  5. ThreadPoolExecutor(max_workers=min(10, |pending|))    |
|     -> run_apify_scrape per channel in parallel           |
|  6. exit 0 / 3 (CircuitBreakerOpen|BudgetExceeded) / 1    |
+-----------------------------+-----------------------------+
                              |
                              v
            +-----------------+----------------+
            | run_apify_scrape (per-canal)     |
            |  1. log scrape_started           |
            |  2. with guard.rate_limit_sync   |
            |     ("apify"):                   |
            |     - actor.call(run_input=...)  |
            |     - dataset.list_items()       |
            |  3. _normalize_quote per item    |
            |     (length filter, author hash) |
            |  4. scrub_quotes (LGPD - D5-11)  |
            |  5. log pii_stripped             |
            |  6. guard.charge (apify)         |
            |  7. atomic_write_text per canal  |
            |  8. log scrape_completed         |
            +----------------------------------+
```

Key design choices:

- **DI for testability.** `main()` accepts `apify_client_factory` and
  `guard_factory` keyword arguments. Tests pass `lambda: mock_apify_client`;
  production calls fall through to `ApifyClient(token=require_env(...))`.
- **Breaker check BEFORE the (paid) actor call.** `SyncExternalGuard.charge`
  alone does not gate on breaker state — `rate_limit_sync` does. The
  per-canal scrape uses `with guard.rate_limit_sync("apify"):` so an
  already-open breaker raises `CircuitBreakerOpen` before any Apify
  compute units are billed.
- **PII strip BEFORE atomic_write_text.** `scrub_quotes` runs on the
  normalised list and returns `(kept, removed)`. Only `kept` is written; the
  removed counter goes into the per-canal JSON (`n_quotes_removidas_lgpd`)
  and the `pii_stripped` log event.
- **Length filter inline (spec §3.4).** `_normalize_quote` returns `None` for
  quotes < 40 chars (drops "Top!", "Adoro", "+1") and truncates > 2000-char
  reviews to the first 500 chars + "[...]" before they ever reach
  `scrub_quotes` or the embedding pipeline.

## Channel-Author Matrix (D5-12)

| Channel        | autor_origem format             | Source field tried (in order)                  |
| -------------- | ------------------------------- | ---------------------------------------------- |
| reddit         | `reddit/<8-char hash>`          | author -> nickname -> username -> channel_id   |
| youtube        | `youtube/<8-char hash>`         | author -> nickname -> username -> channel_id   |
| tiktok         | `tiktok/<8-char hash>`          | author -> nickname -> username -> channel_id   |
| instagram      | `instagram/<8-char hash>`       | author -> nickname -> username -> channel_id   |
| mercado_livre  | `mercado_livre/<raw nickname>`  | author -> nickname -> username                 |
| amazon         | `amazon/<raw nickname>`         | author -> nickname -> username                 |
| reclame_aqui   | `reclame_aqui/<raw nickname>`   | author (e.g. "Carlos M.")                      |
| google_maps    | `google_maps/<raw nickname>`    | author -> nickname -> username                 |

`hash_username(canal, raw)` = `sha256(canal + ":" + raw)[:8]` (channel-salted
to defeat cross-channel correlation, per D5-12). Marketplaces and
complaint-board reviews keep the literal public nickname because that data
is already public information from the source platform.

## Breaker Integration Verification

Test `test_circuit_breaker_blocks_after_threshold` proves end-to-end
integration:

1. Pre-opens the persisted breaker by calling
   `SyncExternalGuard.report_failure("apify")` 5 times (the configured
   threshold — see `circuit_breaker.failures: 5` in GUARD_CONFIG).
2. Invokes `research_voice.main(...)` with the breaker now open on disk.
3. Asserts `rc == EXIT_BUDGET (3)`.
4. Asserts a `breaker_open` event is present in
   `<ws>/.log/research.jsonl` with the trace_id, provider, and
   `retries_until` fields.

Because `rate_limit_sync` is acquired per-channel (inside `run_apify_scrape`),
the very first channel's attempt raises `CircuitBreakerOpen`; the executor
propagates it through `fut.result()` and `main()` converts it to exit 3 + log
event. No actor.call ever executes, so `MockApifyClient.charged_total_usd`
stays at zero.

## Exit-Code Matrix

| Code | Trigger                                               | Where                           |
| ---- | ----------------------------------------------------- | ------------------------------- |
| 0    | All pending channels written successfully (or all in cache) | normal path                |
| 1    | Unexpected runtime exception (defensive fallthrough)  | `except Exception as e`         |
| 2    | Missing/invalid config YAML                           | `_validate_config` ValueError   |
| 2    | `APIFY_TOKEN` env unset/empty                         | `require_env` -> `MissingSecretError` |
| 2    | `apify-client` package not installed (production)     | `ImportError` after token check |
| 3    | `SyncExternalGuard.charge` raises `BudgetExceeded`    | per-canal in run_apify_scrape   |
| 3    | `rate_limit_sync` raises `CircuitBreakerOpen`         | per-canal in run_apify_scrape   |

Code 3 priority over code 1 is preserved (D-045 baseline) because both
breaker-open and budget-exceeded are caught explicitly before the generic
`except Exception` fallback.

## Log Events Emitted

Topic: `research` (matches `LOG_PHASES` in `lib/conventions.py`).

| Event              | When                                              | Payload (besides ts/seq/trace_id) |
| ------------------ | ------------------------------------------------- | --------------------------------- |
| scrape_started     | Start of `run_apify_scrape` per channel           | canal                             |
| pii_stripped       | After `scrub_quotes` returns                      | canal, removed, kept              |
| scrape_completed   | End of `run_apify_scrape` per channel             | canal, n_kept, n_brutos, removed  |
| cache_hit_local    | Channel skipped because raw/<canal>.json exists   | canal                             |
| breaker_open       | `CircuitBreakerOpen` caught in `main`             | provider, retries_until           |
| budget_exceeded    | `BudgetExceeded` caught in `main`                 | provider, used, cap               |

All events for one run share the same `trace_id` (passed via `--trace-id`
or auto-generated as `<workspace_name>-<unix_ts>`).

## Test Count Delta

- New tests in `tests/research/test_research_voice.py`: **14**
  (12 from the plan + 2 added for explicit YAML-failure exit paths
  `test_bad_yaml_returns_exit_2` and `test_missing_config_file_returns_exit_2`,
  both Rule 2 — exhaustive coverage of the exit-code 2 contract).
- Research suite: 81 -> 107 passing (delta includes earlier 05-06 plan tests
  not authored here).
- Full project suite: 318 passing.

## Deviations from Plan

### Rule 2 — Auto-add missing protective behaviour

**1. `rate_limit_sync` consultation before `actor.call`**

- **Found during:** Implementing GREEN phase (test 8 failed).
- **Issue:** The plan's outline only chains `actor.call -> guard.charge` per
  channel. `SyncExternalGuard.charge` does NOT itself check the persisted
  breaker state — only `rate_limit_sync` does. Without that consultation a
  pre-opened breaker still allows expensive Apify calls to fire (it would
  only block on the 6th charge attempt, defeating the spec's "stop runaway
  spend" intent).
- **Fix:** Wrap `actor.call` + `dataset.list_items` in
  `with guard.rate_limit_sync("apify"):`. The breaker check is now the first
  thing that happens for any non-cached channel.
- **Files modified:** `scripts/research_voice.py` (run_apify_scrape).
- **Commit:** `8321f7f`.

**2. APIFY_TOKEN check ordered BEFORE apify-client SDK import**

- **Found during:** Implementing GREEN phase (test 2 failed in environments
  without `apify-client` pip-installed — common for CI/dev).
- **Issue:** A plain
  `client = ApifyClient(token=require_env("APIFY_TOKEN"))` line evaluates the
  import first, so a missing SDK install masks the missing-token message.
- **Fix:** Read the env var first, then import. Both still return exit 2 but
  the operator-actionable Infisical message wins regardless of SDK presence.
- **Files modified:** `scripts/research_voice.py` (main, step 2).
- **Commit:** `8321f7f`.

### Plan-text deviations

- **Plan template referenced `lib.secrets` and `generate_trace_id`.** Wave 1
  notes already corrected this — `lib.api_secrets` is the actual module and
  `lib.trace_id.TraceID` requires the full 7-dimension key (campaign_slug +
  6 dims + ts) which is not naturally available at scrape time. Used a
  simple kebab default `<workspace_name>-<unix_ts>` plus operator-supplied
  `--trace-id` override.
- **Output format.** Plan text wavers between `.json` and `.jsonl` — settled
  on a single per-canal `.json` file (mapping with `canal`, `actor`,
  `n_brutos`, `n_aceitos`, `n_quotes_removidas_lgpd`, `cost_usd`,
  `trace_id`, `quotes`) per the `must_haves.truths` line "Output goes to
  `<workspace>/research/raw/<canal>.json`".

## Auth Gates

None. `APIFY_TOKEN` is auto-exported by the SessionStart hook (D5-17, see
`~/.claude/CLAUDE.md`); tests inject it via `monkeypatch.setenv`.

## Known Stubs

None.

## Threat Flags

None — research_voice.py touches only the per-workspace research/raw/
directory (already inside the trust root) and reads from a config file
inside the same workspace. No new network endpoints, no new auth paths,
no schema changes at trust boundaries.

## Self-Check: PASSED

- `plugins/nanobanana/skills/generate-ad/scripts/research_voice.py` — FOUND (413 lines, ≥ min 200)
- `plugins/nanobanana/tests/research/test_research_voice.py` — FOUND (484 lines, ≥ min 180)
- Commit `845416f` (test: failing tests) — FOUND in `git log --oneline --grep=05-05`
- Commit `8321f7f` (feat: orchestrator) — FOUND in `git log --oneline --grep=05-05`
- `pytest tests/research/test_research_voice.py` — 14/14 passing
- `pytest tests/research/ --ignore=tests/research/test_research_cache.py` — 107/107 passing
- `pytest tests/ --ignore=tests/research/test_research_cache.py` — 318/318 passing
- `python research_voice.py --help` — exit 0 with argparse usage

## TDD Gate Compliance

- RED gate commit (test only): `845416f test(05-05): add failing tests for research_voice Apify orchestrator`
- GREEN gate commit (implementation): `8321f7f feat(05-05): implement research_voice Apify orchestrator`
- REFACTOR gate: not needed (implementation passed all 14 tests on second iteration after the two Rule-2 fixes; no further cleanup required).
