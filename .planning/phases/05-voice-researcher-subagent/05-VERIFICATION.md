---
phase: 5
phase_name: voice-researcher-subagent
status: passed
verified_at: 2026-05-07
verifier: orchestrator (Phase 5.1 retroactive closure)
test_suite: plugins/nanobanana/tests/research
tests_passed: 225
tests_total: 225
full_suite_passed: 1401
full_suite_total: 1401
roadmap_criteria_total: 6
roadmap_criteria_verified: 6
review_iterations: 1
review_findings_total: 15
review_findings_closed: 2
review_findings_remaining: 13
review_findings_remaining_severity: warning_and_info
human_verification_needed: false
closure_phase: 05.1-voice-researcher-closure
---

# Phase 5: voice-researcher subagent — Verification

**Goal recap:** Operator roda `/generate-ad pesquisar "<nicho>"` e recebe 7 arquivos de research (voz_cliente.yaml com ≥100 quotes balanceadas em sentimentos, objecoes-mapeadas, concorrencia, vocabulario, metaforas, research-report, briefing-suggestions) — sem PII em cache global, com APIFY_TOKEN gerenciado pelo Infisical.

## Success Criteria Coverage

| # | Criterion | Status | Evidence | Closure |
|---|-----------|--------|----------|---------|
| 1 | `/generate-ad pesquisar "creatina 50+"` invoca o subagente `agents/voice-researcher.md` via Task tool e popula `workspace/<dia>/<slug>/research/` com os 7 arquivos esperados | PASS | `agents/voice-researcher.md` (subagent system prompt, commit `c06828d`); `scripts/run_research_agent.py` orchestrator entry point (commit `529265a`); `tests/research/test_voice_researcher_e2e.py::test_e2e_six_roadmap_criteria` lines 539–542 assert 7 files exist; `tests/research/test_voice_researcher_e2e.py::test_e2e_bootstrap_to_finalize_happy_path` exercises full chain | Phase 5 (LANDED 2026-04-29) |
| 2 | APIFY_TOKEN, GEMINI_KEY, WAVESPEED_KEY estão em Infisical (global project para tokens pessoais), exportadas via SessionStart hook; scripts falham loud se ausentes; nenhum `.env` real commitado | PASS | `lib/api_secrets.py` (Infisical-backed loader); `tests/research/test_secrets.py::test_require_env_returns_value_when_present` + missing-key tests; `tests/research/test_research_voice.py::test_missing_apify_token_exit_2` (line 132); `tests/research/test_classify_quotes.py::test_missing_gemini_key_exit_2` (line 321); `.env.example` checked in, real `.env` gitignored | Phase 5; BL-01 (PII regex hardening) closed via Phase 5.1 plan 05.1-01 (commits `1957724`, `76cc28a`) |
| 3 | `voz_cliente.yaml` tem ≥100 quotes com cada bucket (dor/desejo/objecao/prova/mito) ≥60% do target; bucket vazio = pipeline halt explícito (CON-quote-volume-balance) | PASS | `references/schemas/voz_cliente.schema.json` (minLength contracts); `scripts/validate_research_external.py::_check_buckets`; `tests/research/test_voice_researcher_e2e.py::test_e2e_six_roadmap_criteria` lines 544–558 assert ≥100 quotes + per-bucket 60% floor; `tests/research/test_voice_researcher_e2e.py::test_e2e_thin_bucket_blocks_cache` (line 351); `tests/research/test_validate_research_external.py::test_thin_bucket_detected` (line 118) | Phase 5 (LANDED 2026-04-29) |
| 4 | Cache hit (<90 dias) em `references/research_global/<nicho-slug>.yaml` reutiliza sem re-scrape; quotes Reddit/YouTube/TikTok armazenadas só com hash do username; CPF/RG/email/phone strip-aplicado em quotes Reclame Aqui antes de gravar (CON-lgpd) | PASS | `lib/research_cache.py` (90-day TTL + cache_safe gate + symlink trust-root); `lib/pii_filter.py` PII_PATTERNS (CPF/RG/email/phone) + `scrub_quotes`; `tests/research/test_research_cache.py::test_is_valid_false_when_vencido_silent` (line 169) + `test_save_rejects_cache_safe_false` (line 203) + `test_load_rejects_symlink_escape` (line 281); `tests/research/test_research_voice.py::test_hash_username_for_anonymous_channels` (line 233) + `test_pii_strip_applied_to_each_channel` (line 186); `tests/research/test_voice_researcher_e2e.py::test_e2e_six_roadmap_criteria` lines 560–568 (hashed Reddit author check) | Phase 5; BL-01 phone E.164 / DDD+9+8 / RG digit-preceded false-positive hardened via Phase 5.1 plan 05.1-01; new regression classes `TestBL01PhoneRegex` + `TestBL01RgRegex` in `tests/research/test_pii_filter.py` lines 200–260 |
| 5 | Dedup cosine ≥0.92 via Gemini embedding-004 (D-009 confirmado); langdetect dropa quotes não-PT; PT-PT flagged mas mantido (CON-pt-br-only) | PASS | `scripts/classify_quotes.py` (Gemini embed+classify+dedup ≥0.92 + langdetect); `tests/research/test_classify_quotes.py::test_dedup_above_092` (line 195) + `test_no_dedup_below_092` (line 223) + `test_drops_non_pt` (line 245) + `test_flags_pt_pt_keeps_quote` (line 267); `tests/research/test_voice_researcher_e2e.py::test_e2e_six_roadmap_criteria` line 571 asserts dedup ran and non-pt count == 0 | Phase 5 (LANDED 2026-04-29) |
| 6 | `validate_research_external.py` re-roda checks que o subagente auto-validou; discrepância >15% loga e re-invoca | PASS | `scripts/validate_research_external.py` (10 self-validation checks, Python-pure); `tests/research/test_validate_research_external.py::test_discrepancy_detected` (line 231) + `test_no_discrepancy_under_15pct` (line 252) + `test_writes_log_event_pass` (line 210) + `test_validator_is_pure_python` (line 358); `tests/research/test_run_research_agent.py::test_finalize_validator_fail_first_attempt_writes_retry_briefing` (line 188) + `test_finalize_validator_fail_second_attempt_exits_3` (line 213); BL-02 server-side cost derivation (commit `c98fe8f`) closes the validator-blind-to-actor-lies vector substantially via Phase 5.1 plan 05.1-02 | Phase 5; BL-02 closed via Phase 5.1 plan 05.1-02 (`RATE_USD_PER_UNIT` frozen mapping; actor `cost_usd` demoted to advisory drift signal) |

**Result:** 6/6 ROADMAP success criteria verified.

## Test Evidence

**Research suite (`tests/research/`):**
```
.venv-nanobanana/bin/python -m pytest plugins/nanobanana/tests/research -q --tb=short
........................................................................ [ 32%]
........................................................................ [ 64%]
........................................................................ [ 96%]
.........                                                                [100%]
225 passed in 20.54s
```

**Full nanobanana suite (`tests/`):**
```
.venv-nanobanana/bin/python -m pytest plugins/nanobanana/tests -q
........................................................................ [ 30%]
........................................................................ [ 35%]
........................................................................ [ 41%]
........................................................................ [ 46%]
........................................................................ [ 51%]
........................................................................ [ 56%]
........................................................................ [ 61%]
........................................................................ [ 66%]
........................................................................ [ 71%]
........................................................................ [ 77%]
........................................................................ [ 82%]
........................................................................ [ 87%]
........................................................................ [ 92%]
........................................................................ [ 97%]
.................................                                        [100%]
1401 passed in 56.26s
```

## Code Review Coverage

Phase 5 landed 2026-04-29 without an in-phase verification gate; review (`05-REVIEW.md`, 15 findings) was authored post-landing. Phase 5.1 closure (2026-05-07) was the explicit gap-closure phase whose stated scope was the two BLOCKERs plus orthogonal orchestration wiring; the 9 WARNINGs and 4 INFO carry-overs are deferred with per-finding rationale. Cumulative closure narrative lives in `05-REVIEW-FIX.md` (BL-01 and BL-02 closed; remaining items deferred per disposition).

| Severity | Closed | Remaining |
|----------|--------|-----------|
| BLOCKER  | 2 (BL-01, BL-02) | 0 |
| WARNING  | 0 (in-scope deferral) | 9 (WR-01..WR-09 — itemized in `05-REVIEW-FIX.md` with deferral rationale) |
| INFO     | 0 | 4 (IN-01..IN-04 — advisory) |

Cumulative report path: `.planning/phases/05-voice-researcher-subagent/05-REVIEW-FIX.md`. Final review state: `05-REVIEW.md` (15 findings; 13 deferred with documented rationale, none silently dropped).

## Phase 5.1 Wiring Closures

These are orchestration gaps closed under Phase 5.1 (not 05-REVIEW.md findings) and listed for cumulative closure traceability:

- **`phase_1_research.status` transition wired in `scripts/run_research_agent.py` finalize.** `_mutate_phase_1_research_status(status="completed")` now runs at the top of `_on_validator_pass` (covers all validator-pass return paths, including `cache_skip_invalid_slug` and `cache_skip_no_slug`). Closes WIRING_GAP-1 partial. Plan: `05.1-03`. Commit: `6e12109`. Test: `tests/research/test_run_research_agent.py::TestPhase51StatusTransition::test_finalize_marks_phase_1_research_completed_on_validator_pass` (line 492).
- **`--trace-id` defaults to `<trace_id_root>-research`.** `_resolve_trace_id_default(ws)` reads `pipeline_state.trace_id_root`, returns `<trace_id_root>-research`, falls back to legacy literal `research-orchestrator` with `trace_id_default_fallback` audit event on read failure. Closes WIRING_GAP-7 partial (research path only; full cross-script propagation is Phase 8.3 scope). Plan: `05.1-03`. Commit: `0818932`.

## Deferred Items (advisory)

### WARNINGs deferred (full rationale in `05-REVIEW-FIX.md`)

- **WR-01** ThreadPoolExecutor swallows non-Budget/non-Breaker exceptions — defensive-fallthrough advisory; no observed crashes; deferred to Phase 5.x or Phase 9 hardening.
- **WR-02** Cosine dedup is order-dependent — held by `(canal, raw_id)` sort key; named `DEDUP_SORT_KEY` constant deferred to Phase 9.
- **WR-03** `_real_gemini` classify path silently coerces invalid output to `"dor"` — couples to validator changes in Phase 7; deferred for coherent diff.
- **WR-04** `validate_research_external.py` `_check_custo` catches all exceptions — substantially defanged by BL-02 closure; explicit `Issue(severity="fail")` deferred to Phase 7 validator hardening.
- **WR-05** `_load_schema` and `_load_cache_index` re-read on every call — performance/observability advisory; not on critical path.
- **WR-06** Atomic write race in `classify_quotes` overwrite — Phase 8 orchestrator serializes via `pipeline_state.transaction`; flock wrapper deferred.
- **WR-07** `_run_bootstrap` derives `workspace_root` and `day` from path layout — orchestrator always passes `--day`; broken path only via direct CLI use; deferred.
- **WR-08** `cache_save` slug-derivation fragile — consequence (status stuck `pending`) closed by Plan 05.1-03; explicit regex check + audit event deferred.
- **WR-09** `.env.example` placeholders use realistic prefixes — operational nuisance per reviewer's own assessment; deferred to next docs-touching phase.

### INFO carry-overs (4)

- **IN-01** `dedup_by_cosine` is O(N²) — `numpy.dot` + precomputed norm vector would drop 50–100×; revisit if `deep` profile volumes ship.
- **IN-02** `_default_trace_id` uses second-resolution `int(time.time())` — collision risk bounded to direct CLI cold-start (Plan 05.1-03 derives from `pipeline_state.trace_id_root` for orchestrated runs).
- **IN-03** `MIN_QUOTE_CHARS = 40` duplicated across three sources of truth — consolidate into `lib.research_sources` constant.
- **IN-04** `test_pii_strip_applied_to_each_channel` has dead `patch.object` code — patch resolves to class, not bound method; either fix or delete with comment.

### Cross-phase trace_id propagation

Phase 5.1's wiring covers only the research path. Cross-script trace_id propagation (research → copy → design → build → generate → validate) is owned by Phase 8.3.

## Determination

**Status: passed.** Phase 5 LANDED (verified 2026-05-07 via Phase 5.1 closure).

- 6/6 ROADMAP success criteria verified by code + tests
- 225/225 research-suite tests pass · 1401/1401 full suite pass
- 0 BLOCKER remaining (BL-01 + BL-02 closed via Phase 5.1)
- 9 WARNING deferred with documented rationale; 4 INFO advisory items
- Phase 5.1 wiring closures cleared the way for Phase 8.x downstream work

**Next:** Update STATE.md (mark Phase 5.1 complete), proceed to Phase 8.1 (`iniciar` subcommand + context.md schema + matriz wiring).

---

_Verified: 2026-05-07 (autonomous mode, Phase 5.1 closure)_
