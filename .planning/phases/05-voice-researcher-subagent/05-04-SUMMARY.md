---
phase: 05-voice-researcher-subagent
plan: 04
subsystem: research-cache
tags: [cache, research, lgpd, security, tdd]
requires:
  - 05-02 (research_global.schema.json)
  - lib/atomic.atomic_write_text
  - lib/conventions.assert_valid_slug
  - lib/errors.FoundationError
provides:
  - lib.research_cache.is_valid
  - lib.research_cache.load
  - lib.research_cache.save
  - lib.research_cache.CacheUnsafe
  - lib.research_cache.CacheVencido
  - lib.research_cache.CacheCorrupted
  - lib.research_cache.CacheTrustViolation
  - lib.research_cache.RESEARCH_GLOBAL_DIR
  - lib.research_cache.SCHEMA_PATH
  - lib.research_cache.PIPELINE_VERSION_CURRENT
affects:
  - Plan 05-05 (research_voice.py persists via save())
  - Plan 05-08 (run_research_agent.py reads via load() pre-Apify)
tech-stack:
  added: [jsonschema.Draft202012Validator]
  patterns: [atomic-write, trust-root containment, silent-cache-miss]
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/lib/research_cache.py
    - plugins/nanobanana/tests/research/test_research_cache.py
  modified: []
decisions:
  - D5-13 enforced as FOUR gates (slug → cache_safe → schema → atomic write)
  - D5-14 silent vencimento — is_valid() returns False with no log
  - D-041 trust-root pattern reused from format_loader
metrics:
  duration_min: 5
  completed: 2026-04-29
  tests_added: 19
  cumulative_passing: 311
---

# Phase 5 Plan 4: research_cache Summary

Cache global manager mediating `references/research_global/<slug>.yaml` reads and writes; sole writer enforcing D5-13's four hard gates and D5-14's silent vencimento, with D-041 trust-root containment to block symlink escapes.

## Four Gates on save()

| # | Gate | Mechanism | Failure mode |
|---|------|-----------|--------------|
| 1 | slug | `assert_valid_slug(slug)` (CAMPAIGN_SLUG_RE) | `ConventionViolation` |
| 2 | cache_safe | `data["cache_safe"] is True` (literal, not truthy) | `CacheUnsafe` |
| 3 | schema | `Draft202012Validator(schema).validate(data)` BEFORE disk | `jsonschema.ValidationError` |
| 4 | atomic write | `atomic_write_text(path, yaml.safe_dump(...))` | tmp+rename+fsync |

Order is fail-fast: cheap checks first; disk is touched only if all three precede gates pass. Schema validation runs against the in-memory dict, so a failed save leaves zero artifact on disk (verified: `test_save_rejects_invalid_schema_no_partial_file`).

`cache_safe is True` (not just truthy) means `1`, `"true"`, `[1]` are all rejected — coercion-proof against careless callers (verified: `test_save_rejects_cache_safe_truthy_non_bool`).

## Silent Vencimento (D5-14)

`is_valid(slug)` returns `False` whenever:
- file missing
- YAML unparseable
- root not a mapping
- `cache_validade` missing or unparseable
- `cache_validade < date.today()`
- `pipeline_version != PIPELINE_VERSION_CURRENT`

No log, no warn — operator never learns the cache expired. The voice-researcher agent simply re-runs research, identical to a cache miss. `load()` after expiry raises `CacheVencido` so callers can branch on the same exception for both cases.

## Trust-Root Containment (D-041 reused)

`load()` calls `_resolve_under_trust(path)` which:
1. `path.resolve()` — follows symlinks
2. `rp.relative_to(RESEARCH_GLOBAL_DIR.resolve())` — confirms containment
3. raises `CacheTrustViolation` (FoundationError subclass) on escape

Pattern is identical to Phase 4 `format_loader._resolve_under_trust`. Test creates an evil file in `tmp_path/evil/`, symlinks it inside `cache_dir`, asserts `load()` raises (verified: `test_load_rejects_symlink_escape`).

## Exception Hierarchy

```
FoundationError
├── CacheUnsafe          — save() refused (cache_safe gate)
├── CacheVencido         — load() miss/expired/version-mismatch
├── CacheCorrupted       — YAML unparseable or non-mapping root
└── CacheTrustViolation  — symlink escape detected
```

All four subclass `FoundationError`, so callers can `except FoundationError` for blanket cache failures (treat all as "cache miss, run fresh").

## Atomic-Write Integration

`save()` writes via `lib.atomic.atomic_write_text` exclusively (test `test_save_uses_atomic_write` patches the function and asserts single-call with the canonical path + YAML-dumped payload). Combined with gate 3 (schema-before-disk), partial-write states are impossible: a SIGKILL during write leaves either the prior content or the full new content, and a schema-failed call never opens a tmp file at all.

## Test Count Delta

| Plan | Tests | Cumulative |
|------|-------|------------|
| 05-04 (this plan) | +19 | 311 |

Tests cover:
- public-export sanity (2)
- is_valid: missing/hit/vencido/version-mismatch/corrupted (5)
- save: cache_safe×3 / schema / slug / atomic_write (6)
- load: valid/missing/expired/symlink-escape/corrupted (5)
- production-path placement (1)

Two sibling files (`test_research_voice.py`, `test_classify_quotes.py`) fail collection — those are RED-phase commits from sibling Wave-2 plans 05-05 / 05-06, pre-existing and out of scope for 05-04.

## Deviations from Plan

None — implementation matches the plan's reference Python sketch with three minor improvements:
1. Added `CacheCorrupted` and `CacheTrustViolation` as named subclasses (plan listed only `CacheUnsafe` + `CacheVencido` in `exports`; corrupted/trust-violation paths needed their own types for testability).
2. `is_valid()` swallows all `FoundationError` subclasses (D5-14 silent contract); `load()` re-raises them so callers can differentiate.
3. `_load_schema()` re-reads the schema on every save (no module-level cache) — keeps `SCHEMA_PATH` monkeypatchable in tests; cost is one ~5KB JSON parse per save, negligible vs Apify+Gemini latency.

## Self-Check: PASSED

- `plugins/nanobanana/skills/generate-ad/lib/research_cache.py` — FOUND (222 lines)
- `plugins/nanobanana/tests/research/test_research_cache.py` — FOUND (316 lines, 19 tests)
- Commit `a9b0095` (RED) — FOUND in `git log`
- Commit `bfb394a` (GREEN) — FOUND in `git log`
- `pytest tests/research/test_research_cache.py` — 19/19 pass
- `pytest tests/research/` — 100/100 pass (excluding pre-existing sibling RED files)
- `python -c "from lib.research_cache import is_valid, load, save, CacheUnsafe, CacheVencido, RESEARCH_GLOBAL_DIR"` — succeeds
