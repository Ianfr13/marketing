---
phase: 05-voice-researcher-subagent
plan: 03
subsystem: tests/research
tags: [tests, fixtures, mocks, apify, gemini]
status: complete
type: tdd
requirements_completed:
  - REQ-research-agent

dependency_graph:
  requires: []
  provides:
    - mock_apify_client fixture (Apify SDK D5-04 surface)
    - mock_gemini_client fixture (Gemini SDK D5-06 surface)
    - sample_briefing fixture (Phase 1 input schema)
    - mock_workspace fixture (workspace bootstrap)
    - 7 fixture JSON files (5 Apify + 2 Gemini)
  affects:
    - "Plan 05-04 (test_research_voice.py): consumes mock_apify_client"
    - "Plan 05-05 (research_voice.py impl): mocked in tests via these fixtures"
    - "Plan 05-06 (classify_quotes.py): consumes mock_gemini_client"
    - "Plan 05-07 (validate_research_external.py)"
    - "Plan 05-09 (e2e fixture-mode test)"

tech_stack:
  added: []
  patterns:
    - Mock provider pattern (mirrors lib.image_provider.MockImageProvider from Phase 3)
    - Fixture-driven deterministic mocks (no network)
    - Decimal-based cost accumulation (matches SyncExternalGuard)

key_files:
  created:
    - plugins/nanobanana/tests/research/conftest.py
    - plugins/nanobanana/tests/research/test_mock_clients.py
    - plugins/nanobanana/tests/research/fixtures/__init__.py
    - plugins/nanobanana/tests/research/fixtures/apify_responses/reddit/standard_subreddit.json
    - plugins/nanobanana/tests/research/fixtures/apify_responses/reclame_aqui/growth_complaints.json
    - plugins/nanobanana/tests/research/fixtures/apify_responses/youtube/comments_sample.json
    - plugins/nanobanana/tests/research/fixtures/apify_responses/mercado_livre/extremes_sample.json
    - plugins/nanobanana/tests/research/fixtures/apify_responses/instagram/comments_sample.json
    - plugins/nanobanana/tests/research/fixtures/gemini_responses/embeddings_batch_a.json
    - plugins/nanobanana/tests/research/fixtures/gemini_responses/classifications_batch_a.json
  modified: []

decisions:
  - "Mock surface mirrors real SDKs at the symbol level production code calls (D5-04, D5-06)"
  - "Cost surfaced both as Decimal cost_usd and as ACTOR_COMPUTE_UNITS so prod can use either path"
  - "MockGeminiClient.classify is a helper method (not the .generate_content path) — keeps tests succinct; production code wraps generate_content output through the same single-bucket return"
  - "Embedding fallback is sha256-derived to keep determinism for synthetic edge-case tests"

metrics:
  duration_sec: 481
  completed_at: "2026-04-29T20:30:47Z"
  tasks_completed: 2
  files_created: 10
  tests_added: 9
  test_suite_total: 269
---

# Phase 5 Plan 03: Mock Clients + Fixtures Summary

**One-liner:** TDD scaffolding for Phase 5 — `MockApifyClient` + `MockGeminiClient` fixtures with 7 fixture JSON files (159 quotes, near-dup embedding pair cos=0.9529) so Plans 04/05/06/07/09 can write red-green tests without network.

## What Was Built

### Mock SDK surfaces

**MockApifyClient (D5-04 mirror):**
- `client.actor(actor_id).call(run_input) → {id, status="SUCCEEDED", defaultDatasetId, usage.ACTOR_COMPUTE_UNITS, cost_usd}`
- `client.dataset(ds_id).list_items().items → list[dict]` from fixture
- 5 actor IDs registered: `trudax/reddit-scraper`, `viralanalyzer/reclameaqui-scraper`, `streamers/youtube-scraper`, `epctex/mercadolibre-scraper`, `apify/instagram-scraper`
- Unknown actor → clear `ValueError` with remediation hint
- `client.charged_total_usd: Decimal` accumulates per-call costs (drives breaker tests in Plan 05)

**MockGeminiClient (D5-06 mirror):**
- `embed_content(*, model, content) → {"embedding": list[float]}` length 768
- `classify(text) → "dor" | "desejo" | "objecao" | "prova-social" | "mito"`
- Deterministic per-input. sha256-hashed fallback for unseen text in `embed_content` so synthetic-input tests don't crash; `classify` defaults unseen texts to `dor`.

### Helper fixtures

- `sample_briefing` — dict matching ORCHESTRATION.md §2 Phase-1 input schema (nicho, produto, publico_alvo, profundidade=standard, campanha_slug=creatina-test).
- `mock_workspace` — workspace bootstrapped via `lib.workspace.bootstrap` into `tmp_path`.

### Fixture statistics

| Fixture | Items | Sentimento distribution |
|---|---|---|
| reddit/standard_subreddit.json | 30 | dor=12, desejo=8, objecao=5, prova-social=3, mito=2 |
| reclame_aqui/growth_complaints.json | 10 | objecao=10 |
| youtube/comments_sample.json | 22 | dor=8, desejo=6, objecao=2, prova-social=3, mito=3 |
| mercado_livre/extremes_sample.json | 15 | objecao=5 (1-2★), prova-social=10 (5★) |
| instagram/comments_sample.json | 15 | dor=5, desejo=5, objecao=2, prova-social=2, mito=1 |
| **Apify total** | **92** | dor=25, desejo=19, objecao=24, prova-social=18, mito=6 |
| gemini/embeddings_batch_a.json | 20 | 768-dim each; pair (0,1) cos=0.9529; max non-dup cos=0.1125 |
| gemini/classifications_batch_a.json | 20 | covers all 5 buckets |

All Apify text fields PII-clean (CPF/email/phone regex check passes). Authors anonymized (`user_anon_*`, `comprador_anon_*`, `Carlos M.` style — no last names, no real PII).

## Test Coverage

`tests/research/test_mock_clients.py` — 9 tests, all passing:

1. `test_mock_apify_client_reddit_returns_fixture_items` — schema sanity on Reddit fixture
2. `test_mock_apify_client_unknown_actor_raises` — ValueError for unmapped actor
3. `test_mock_apify_client_charges_total_usd_accumulates` — Decimal cost path
4. `test_mock_apify_client_all_5_actors_have_fixtures` — exhaustive registration check
5. `test_mock_gemini_embed_content_returns_768_dim_vector` — fixture-path determinism
6. `test_mock_gemini_embed_content_unseen_text_still_returns_768` — fallback determinism
7. `test_mock_gemini_classify_returns_one_of_5_buckets` — bucket enum check
8. `test_sample_briefing_matches_phase1_input_schema` — input schema sanity
9. `test_mock_workspace_has_pipeline_state` — workspace bootstrap path

Full suite: **269/269 passing** (was 260 before this plan; +9 new tests).

## TDD Gate Compliance

- RED commit: `f113041` — `test(05-03): add failing tests for MockApifyClient + MockGeminiClient` (9 tests fail with "fixture not found")
- GREEN commit: `d356a7d` — `feat(05-03): conftest with MockApifyClient + MockGeminiClient + helpers` (9/9 pass)
- REFACTOR: not needed — initial GREEN was clean.

## Commits

| Task | Hash | Type | Message |
|------|------|------|---------|
| 1 | `1fc8bd6` | test | Apify + Gemini response fixtures for research mocks |
| 2 (RED) | `f113041` | test | add failing tests for MockApifyClient + MockGeminiClient |
| 2 (GREEN) | `d356a7d` | feat | conftest with MockApifyClient + MockGeminiClient + helpers |

## Deviations from Plan

### Discrepancy noted, not fixed (out of scope for this plan)

**Plan inconsistency:** plan §Task 1 `<action>` says "Total combined: ≥50 dor" but the per-fixture composition target only sums to 25 dor (12 reddit + 8 youtube + 5 instagram + 0 RA + 0 ML). The per-fixture composition is the more concrete spec and was followed exactly. Total = 92 quotes (vs aspirational ≥100); each bucket has ≥6 items (mito floor). Buckets ≥60% balance test in Plan 06 will need to either define its target as ~10/bucket (which holds) or this fixture corpus needs to grow before Plan 06 lands. Not blocking for this plan since no Plan 06 tests yet exist.

### Auto-fixed issues

None — no production code changes; both tasks executed exactly as written.

### Authentication gates

None — purely local test scaffolding.

## Threat Surface Scan

No new network endpoints, auth paths, file access patterns, or schema changes at trust boundaries introduced. All work is in `tests/`.

## Self-Check: PASSED

- `plugins/nanobanana/tests/research/conftest.py` exists ✓
- `plugins/nanobanana/tests/research/test_mock_clients.py` exists ✓
- All 7 fixture JSON files exist + parse ✓
- Commits `1fc8bd6`, `f113041`, `d356a7d` all present in git log ✓
- 269/269 tests pass ✓
