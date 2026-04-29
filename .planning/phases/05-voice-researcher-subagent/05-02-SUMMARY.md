---
phase: 05-voice-researcher-subagent
plan: 02
subsystem: research
tags: [apify, schema, research, sources, locked, draft-2020-12]
requires: []
provides:
  - lib.research_sources.ACTORS (frozen Apify actor IDs, 8 channels)
  - lib.research_sources.profundidade_volumes (verbatim spec §4.7 tables)
  - lib.research_sources.cost_estimate (Decimal-based USD estimator)
  - schemas/voz_cliente.schema.json (Draft 2020-12)
  - schemas/briefing_suggestions.schema.json (Draft 2020-12)
  - schemas/research_global.schema.json (cache_safe const true, D5-13)
affects:
  - validate_research_external.py (consumes schemas)
  - research_voice.py (consumes ACTORS + profundidade_volumes + cost_estimate)
  - research_cache.py (consumes research_global.schema.json)
tech_stack:
  added: [jsonschema-format-checker]
  patterns: [MappingProxyType-frozen-dict, Decimal-cost-arithmetic, draft-2020-12-strictness]
key_files:
  created:
    - plugins/nanobanana/skills/generate-ad/lib/research_sources.py (190 lines)
    - plugins/nanobanana/skills/generate-ad/references/schemas/voz_cliente.schema.json (180 lines)
    - plugins/nanobanana/skills/generate-ad/references/schemas/briefing_suggestions.schema.json (111 lines)
    - plugins/nanobanana/skills/generate-ad/references/schemas/research_global.schema.json (202 lines)
    - plugins/nanobanana/tests/research/test_research_sources.py (251 lines, 27 tests)
    - plugins/nanobanana/tests/research/test_research_schemas.py (360 lines, 23 tests)
  modified: []
decisions:
  - D5-05 enforced in code (frozen via MappingProxyType, not config)
  - cost_estimate uses Decimal end-to-end (zero float)
  - additionalProperties:false at every object level (D-043 round 2)
  - research_global.cache_safe is const true (schema-level, not just save-time)
metrics:
  duration_minutes: 35
  tasks_completed: 2
  files_created: 6
  tests_added: 50
  completed_date: 2026-04-29
---

# Phase 5 Plan 02: Apify Sources + Research Schemas — Summary

Lock down the two reference artifacts that all downstream Phase 5 plans consume: (1) the Apify actor-ID/cost/volume table per D5-05 (LOCKED in code, drift-resistant), and (2) the on-disk JSON schemas for the 3 yaml outputs voice-researcher writes.

## What was built

### Task 1 — `lib/research_sources.py`

`ACTORS` is a `MappingProxyType` over an 8-channel dict. All actor IDs match
research-agent.spec.md §5.1 verbatim:

| channel        | actor_id                              |
|----------------|---------------------------------------|
| reddit         | trudax/reddit-scraper                 |
| reclame_aqui   | viralanalyzer/reclameaqui-scraper     |
| youtube        | streamers/youtube-scraper             |
| tiktok         | clockworks/tiktok-scraper             |
| instagram      | apify/instagram-scraper               |
| mercado_livre  | epctex/mercadolibre-scraper           |
| amazon         | junglee/amazon-reviews-scraper        |
| google_maps    | compass/google-maps-reviews-scraper   |

Mutating `ACTORS` raises `TypeError` (proxy is read-only).

`profundidade_volumes(level)` returns the verbatim §4.7 tables for `quick`,
`standard`, `deep`. Unknown levels raise `ValueError`. Each per-channel volume
dict has a stable shape (`{"subreddits": N, "posts_per": M}`, etc.) so
`_leaf_units` can compute total billable units deterministically.

`cost_estimate(profundidade, channels)` returns a `Decimal` USD value. Per-
channel rates are calibrated against spec §4.6:

| profundidade | channels                                                          | estimate  | spec target |
|--------------|-------------------------------------------------------------------|-----------|-------------|
| quick        | reddit + youtube + ml + amazon + reclame_aqui                     | $3.11     | ≈ $3        |
| standard     | reddit + youtube + tiktok + instagram + ml + amazon + reclame_aqui| $15.30    | $14-15      |
| deep         | all 8 channels                                                    | $51.50    | ≈ $45 (>$25 to trip §3.10) |

Standard lands inside the `$12-18` band that maps to CON-budget target ($14 ± $2).
Deep exceeds $25, which is the threshold that drives spec §3.10 reduce-or-confirm.

`Profundidade = Literal["quick", "standard", "deep"]` is exported for
downstream typing. Module is import-side-effect-free: no env reads, no
network, no disk.

### Task 2 — three Draft 2020-12 schemas

All three schemas:
- declare `$schema: https://json-schema.org/draft/2020-12/schema`
- set `additionalProperties: false` at every object node (D-043 round 2)
- live in `plugins/nanobanana/skills/generate-ad/references/schemas/`

**`voz_cliente.schema.json`** mirrors research-agent.spec.md §5.1:
- `quotes_brutas` minItems 100 (CON-quote-volume-balance hard floor)
- each quote has 11 required fields including `id` (`^Q\d+$`),
  `texto` (40-2000 chars per §3.4), `sentimento` (5-bucket enum),
  `uso_permitido`, `score_qualidade` (0-1)
- `vocabulario.in` minItems 10 (mirrors agent-tools.json)
- `research_run_id` pattern `^VR-\d{4}-\d{2}-\d{2}-[a-z0-9-]+$`
  (matches agent-tools.json#/voice_researcher)

**`briefing_suggestions.schema.json`** mirrors §5.3:
- `personas_sugeridas` minItems 1
- each persona has `id` (`^P\d+$`) and `quotes_relacionadas` minItems 5
  (each item matching `^Q\d+$`)
- `sofisticacao_sugerida` Schwartz nivel 1-5

**`research_global.schema.json`** is the cache schema (D5-13):
- adds `cache_validade` (`format: date`) and `campanhas_anteriores` array
- **`cache_safe` is `const: true`** — schema rejects any other value. Means
  research_cache.save() can rely on schema validation rather than a runtime
  check, and makes drift impossible.

## Test counts

| Test file                            | Tests | Status |
|--------------------------------------|-------|--------|
| test_research_sources.py             | 27    | PASS   |
| test_research_schemas.py             | 23    | PASS   |
| **Total new tests**                  | **50**| PASS   |

```
$ /root/projects/marketing/.venv-nanobanana/bin/python -m pytest \
    plugins/nanobanana/tests/research/test_research_sources.py \
    plugins/nanobanana/tests/research/test_research_schemas.py
50 passed in 0.75s
```

## Calibration of `cost_estimate` against CON-budget

CON-budget target is $14 (Apify part) for the standard profile. Calibration
walked through three rate adjustments before settling on the rates above; the
dominant cost driver is `reclame_aqui` at $0.05/complaint (spec §4.1: "ouro
caro"). At standard 4 concorrentes × 50 complaints = $10, leaving the other
six channels to add ~$5.30 — comfortably inside the $12-18 acceptance band.

Quick lands at $3.11 vs the spec's "≈ $3" reference; deep at $51.50 vs "≈ $45"
reference. Both within the spec's ballpark and on the correct side of the $25
reduce-or-confirm threshold.

## Verification gates

```
$ /root/projects/marketing/.venv-nanobanana/bin/python -c "import json; [json.load(open(f'plugins/nanobanana/skills/generate-ad/references/schemas/{n}.schema.json')) for n in ('voz_cliente','briefing_suggestions','research_global')]"
OK

$ cd plugins/nanobanana/skills/generate-ad && python -c "from lib.research_sources import ACTORS; assert len(ACTORS)==8"
OK
```

Both pass.

## Deviations from Plan

None — plan executed exactly as written. The plan said "≥6 tests" for Task 1
and "≥7 tests" for Task 2; we delivered 27 and 23 respectively (more
parametrized cases — specifically one parametrized test per actor ID for
explicit drift detection per channel).

## Pre-existing issues (out of scope)

Plan 05-01 left `tests/research/test_secrets.py`, `test_pii_filter.py`,
`test_mock_clients.py`, and `tests/research/conftest.py` (untracked) on the
working tree. `test_secrets.py` imports `lib.secrets` which does not exist
yet, so collecting the full `tests/research/` directory fails. This is RED
phase from Plan 05-01 / will be GREENed by a later plan; **scope-bounded
out** of this plan per Rule 3 of the executor playbook (only auto-fix
issues directly caused by current task's changes).

Plan 02's two test files run cleanly when invoked directly:

```
$ pytest plugins/nanobanana/tests/research/test_research_sources.py \
         plugins/nanobanana/tests/research/test_research_schemas.py
50 passed
```

## TDD Gate Compliance

```
* test(05-02): add failing tests for lib.research_sources         (RED)
* feat(05-02): implement lib.research_sources                     (GREEN)
* test(05-02): add failing tests for ... schemas                  (RED)
* feat(05-02): add ... JSON schemas                               (GREEN)
```

Both task cycles followed RED → GREEN strictly. No refactor commits needed
(implementations were minimal-clean on first GREEN).

## Commits

| Hash      | Type | Description                                        |
|-----------|------|----------------------------------------------------|
| cf2a231   | test | add failing tests for lib.research_sources        |
| 4ab4638   | feat | implement lib.research_sources                    |
| 3cd3e3f   | test | add failing tests for 3 research schemas          |
| d32d0f3   | feat | add 3 research schemas (voz_cliente, briefing, global) |

## Self-Check: PASSED

Files verified to exist on disk:
- FOUND: plugins/nanobanana/skills/generate-ad/lib/research_sources.py
- FOUND: plugins/nanobanana/skills/generate-ad/references/schemas/voz_cliente.schema.json
- FOUND: plugins/nanobanana/skills/generate-ad/references/schemas/briefing_suggestions.schema.json
- FOUND: plugins/nanobanana/skills/generate-ad/references/schemas/research_global.schema.json
- FOUND: plugins/nanobanana/tests/research/test_research_sources.py
- FOUND: plugins/nanobanana/tests/research/test_research_schemas.py

Commits verified in git log:
- FOUND: cf2a231 (test RED Task 1)
- FOUND: 4ab4638 (feat GREEN Task 1)
- FOUND: 3cd3e3f (test RED Task 2)
- FOUND: d32d0f3 (feat GREEN Task 2)
