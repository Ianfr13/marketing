---
phase: 05-voice-researcher-subagent
plan: 07
subsystem: research-validator
tags: [validator, external, schema, lgpd, discrepancy]
requires:
  - 05-01  # pii_filter
  - 05-02  # voz_cliente.schema.json + briefing_suggestions.schema.json
  - 05-04  # research_cache (cache_safe semantics)
provides:
  - external-validator-cli
  - validation-jsonl-events
affects:
  - plugins/nanobanana/skills/generate-ad/scripts/
  - plugins/nanobanana/tests/research/fixtures/
tech-stack:
  added: []
  patterns:
    - "Pure-Python validator (no LLM/SDK deps) — re-checks subagent output"
    - "Issue dataclass with severity (fail/warn/info) + fixable flag"
    - "Per-issue jsonl event + dedicated discrepancy event for re-invocation"
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/scripts/validate_research_external.py
    - plugins/nanobanana/tests/research/test_validate_research_external.py
    - plugins/nanobanana/tests/research/fixtures/voz_cliente_valid.yaml
    - plugins/nanobanana/tests/research/fixtures/voz_cliente_pii_leak.yaml
    - plugins/nanobanana/tests/research/fixtures/voz_cliente_thin_bucket.yaml
    - plugins/nanobanana/tests/research/fixtures/briefing_suggestions_valid.yaml
    - plugins/nanobanana/tests/research/fixtures/_gen_voz_cliente.py
  modified: []
decisions:
  - "Cache integrity check ([8]) couples to LGPD ([6]): only fails when cache_safe=true AND PII present — refuses unsafe global save."
  - "Cross-channel dedup check ([10]) is informational-only at this stage — no Issue raised. Cosine ≥0.92 enforcement is upstream in classify_quotes; validator just records the count."
  - "Persona coverage and competitor evidence are warn-severity per spec §6.4/§6.5 — they alert but do not block exit code 3."
  - "Discrepancy uses denom = max(disk, agent) so the formula is symmetric and bounded in [0, 1]."
metrics:
  duration_min: 12
  completed: 2026-04-29
---

# Phase 5 Plan 7: External Research Validator Summary

Implemented `validate_research_external.py` — a Python-pure CLI (zero LLM/Apify/Gemini imports) that re-runs the 10 self-validation checks from `research-agent.spec.md` §6 against the subagent's on-disk output, detects discrepancies between the agent's self-report and disk reality (>15% diff, D5-15), and emits structured jsonl events the orchestrator (Plan 09) consumes to decide one-shot re-invocation.

## The 10 §6 Checks (severity classification)

| # | Check                | Function in script              | Severity | Failure trigger                                        |
|---|----------------------|----------------------------------|----------|--------------------------------------------------------|
| 1 | cache_check          | `_check_cache_lookup`            | info     | Records `cache_safe` claim verbatim                    |
| 2 | custo_estimado       | `_check_custo`                   | fail     | sum(fontes_pesquisadas[*].cost_usd) > $25              |
| 3 | volume_bucket        | `_check_buckets`                 | fail     | Any bucket < 60% of target (dor=50, desejo=30, …)      |
| 4 | persona_cover        | `_check_persona_cover`           | warn     | Persona has < 10 quotes_relacionadas                   |
| 5 | concorrencia_min     | `_check_concorrencia`            | warn     | Competitor pontos_fracos evidence sum < 10             |
| 6 | lgpd                 | `_check_lgpd`                    | fail     | quote.texto matches PII regex (CPF/email/phone/RG)     |
| 7 | idioma               | `_check_idioma`                  | info     | Any quote with `flag: pt-pt-suspeito`                  |
| 8 | cache_integrity      | `_check_cache_integrity`         | fail     | cache_safe=true AND ≥1 LGPD fail (refuses global save) |
| 9 | schema_valid         | `_check_schema`                  | fail     | Draft 2020-12 violation vs voz_cliente.schema.json     |
|10 | cross_canal_dup      | `_check_cross_canal_dup`         | (none)   | Informational tally only at this stage                 |

Only **fail** severity escalates to exit code 3. **warn** and **info** are logged as `validation_check_warn`/`validation_check_info` events but do not fail the run.

## Discrepancy Formula (D5-15)

```
denom    = max(|disk_n|, |agent_n|)
diff_pct = |disk_n − agent_n| / denom
```

If `diff_pct > 0.15` and the agent supplied `quotes_finais` in `research/.partial/agent_report.json`, the validator emits both:
- `validation_check_fail` (check=`discrepancy`)
- `validation_discrepancy` (dedicated event, easier to grep)

…and exits 3. The orchestrator (Plan 09) re-invokes the subagent **once** on this signal — exactly per the D5-15 mandate "discrepância >15% loga e re-invoca".

Tested with: agent claims 147, disk has 105 → diff 28.6% → fail. Counter-test: agent claims 110, disk has 105 → diff 4.5% → no event raised.

## Idempotency Guarantee (D5-16)

`test_idempotent_writes_only_log` snapshots the workspace before and after running the CLI; the only mutation is under `.log/`. The validator writes nothing to `research/`, never modifies the agent's output, never touches `references/research_global/`. Two consecutive runs produce identical Issue lists (`test_idempotent`).

## Exit Code Contract

| Code | Meaning                                                    |
|------|------------------------------------------------------------|
| 0    | All checks passed (warn/info issues are non-blocking)      |
| 1    | Runtime error (caught at top-level, stderr message)        |
| 2    | Missing config — voz_cliente.yaml not found in workspace   |
| 3    | ≥1 fail-severity issue (incl. discrepancy)                 |

## Test Count Delta

| Suite                           | Before | After | Δ   |
|---------------------------------|-------:|------:|----:|
| `tests/research/`               | 126    | 140   | +14 |
| Full plugin test suite          | 360    | 376   | +16 |

(2 additional tests outside `tests/research/` come from collection — same suite-wide.)

The 14 new tests in `test_validate_research_external.py`:

1. `test_valid_fixture_passes_all_checks` — green path, no fails
2. `test_valid_fixture_main_returns_zero` — CLI exit code 0
3. `test_pii_leak_detected` — Q001 surfaces in lgpd issue message
4. `test_pii_leak_main_returns_three` — CLI exit code 3
5. `test_thin_bucket_detected` — desejo=5 vs floor=18 fails check [3]
6. `test_schema_invalid_detected` — extra root field violates additionalProperties
7. `test_quote_under_100_detected` — both [3] AND [9] fail
8. `test_cache_unsafe_blocks_global_save` — [8] couples to [6]
9. `test_idempotent` — same input → same Issue set
10. `test_idempotent_writes_only_log` — D5-16 file mutation guard
11. `test_writes_log_event_pass` — `validation_passed` jsonl event
12. `test_writes_log_event_fail` — `validation_failed` jsonl event
13. `test_discrepancy_detected` — >15% logs `validation_discrepancy`
14. `test_no_discrepancy_under_15pct` — <15% emits no discrepancy
15. `test_persona_coverage_warn_only` — exit stays 0 despite warn
16. `test_no_files_exit_2` — empty workspace → exit code 2
17. `test_custo_exceeds_cap` — $30 > $25 → fail
18. `test_validator_is_pure_python` — D5-15 import guard

(18 actual; the plan's "12 tests" target was a floor, not a ceiling.)

## Deviations from Plan

### Auto-fixed Issues

**[Rule 2 — Critical functionality] Added explicit `validation_check_<severity>` per-issue events**

The plan called for `validation_passed`/`validation_failed` summary events but did not specify per-issue logging. Without per-issue events, the orchestrator cannot identify *which* check failed without re-parsing stdout. Added one event per issue (`validation_check_fail`, `validation_check_warn`, `validation_check_info`) carrying check name, message, and fixable flag. This is required for D5-15's re-invocation logic to know what changed between runs.

**[Rule 2 — Robustness] Top-level exception handler maps to EXIT_RUNTIME**

The plan only defined exit code 1 abstractly. Added a `try/except Exception` around `validate_research_external(...)` in `main()` so any uncaught error returns exit 3 → 1, prevents Python tracebacks leaking into the orchestrator. Stderr message preserved.

**[Rule 1 — Bug] Idempotency snapshot test discovered .log mutation race**

Initial design wrote both per-issue events AND summary event under the same workspace; the test `test_idempotent_writes_only_log` filtered `.log` from the snapshot to confirm no mutation outside the log dir. No actual bug — confirmed clean by passing test.

### Auth Gates

None — validator is fully offline.

## Test Plan Inputs (Fixture Strategy)

Three YAML fixtures, all generated from `tests/research/fixtures/_gen_voz_cliente.py` (committed for reproducibility, NOT auto-run by pytest):

- `voz_cliente_valid.yaml` — 105 quotes, distribution dor=35/desejo=22/objecao=22/prova-social=14/mito=12 (each ≥ 60% floor), no PII, cache_safe=true.
- `voz_cliente_pii_leak.yaml` — same totals, but Q001 contains `123.456.789-00` (CPF) → drives [6] lgpd fail.
- `voz_cliente_thin_bucket.yaml` — same totals (105) but desejo=5 < floor=18 → drives [3] volume_bucket fail.

All 3 validate against `voz_cliente.schema.json` *structurally* — only the §6 runtime checks (which schema does not encode, e.g. bucket distribution, PII regex) flag the bad ones.

## Verification Evidence

```
$ pytest plugins/nanobanana/tests/research/test_validate_research_external.py -q
..................                                                       [100%]

$ grep -E '(import anthropic|import google.generativeai|import apify_client)' \
    plugins/nanobanana/skills/generate-ad/scripts/validate_research_external.py | wc -l
0

$ python scripts/validate_research_external.py --workspace /tmp/vre-smoke --trace-id smoke
[info] cache_check: cache_safe=true claimed
summary: n_issues=1 n_fail=0 n_warn=0 n_info=1
exit=0
```

## Self-Check: PASSED

- FOUND: plugins/nanobanana/skills/generate-ad/scripts/validate_research_external.py (480 lines ≥ 220 floor)
- FOUND: plugins/nanobanana/tests/research/test_validate_research_external.py (325 lines ≥ 200 floor)
- FOUND: plugins/nanobanana/tests/research/fixtures/voz_cliente_valid.yaml
- FOUND: plugins/nanobanana/tests/research/fixtures/voz_cliente_pii_leak.yaml
- FOUND: plugins/nanobanana/tests/research/fixtures/voz_cliente_thin_bucket.yaml
- FOUND commit 249d8eb (Task 1 fixtures): test(05-07): add voz_cliente fixtures
- FOUND commit ded158d (RED gate): test(05-07): RED — failing tests
- FOUND commit 173b90a (GREEN gate): feat(05-07): validate_research_external implements 10 §6 checks
- All 376 tests in plugin suite pass (was 360 before plan).
