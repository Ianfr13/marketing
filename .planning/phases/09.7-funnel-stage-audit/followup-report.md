# Phase 9.7 Follow-up Report

**Date:** 2026-05-08
**Phase:** 9.7 — Funnel-stage catalog audit + 30-PNG smoke
**Status:** Complete (5/5 plans landed; visual smoke deferred to 9.8 under Stop-condition path)
**Cost:** $0.00 actual vs $1.50 cap

## Per-plan delivery

| Plan | Title | Status | Tests | Commits |
| ---  | ---   | ---    | ---   | ---     |
| 9.7-01 | Audit script + heuristic | DELIVERED | 14/14 | 23bc663, 6df158d, b5f1df7, d765c86 |
| 9.7-02 | Migration script + 376 formats | DELIVERED | 11/11 | e499a7f, 0337ea5, 37f2955, 287bcfa |
| 9.7-03 | Filter API + router stage_filter | DELIVERED | 11/11 (44/44 scoped) | 51b03e5, d75d170, d5a4b92 |
| 9.7-04 | Router smoke + catalog gap inventory | DELIVERED (pivoted) | router 24/24 | b639e10, 9afb041 |
| 9.7-05 | Final smoke report | DELIVERED | docs only | 1ab9828 |

## Tests delta

- 36 NEW tests created (audit 14 + migration 11 + filter+router 11)
- 0 regressions across 70+ scoped tests (audit + migration + filter +
  format_loader + format_router + format_router_integration +
  audit_formats + bank_schemas)
- 3 pre-existing failures unchanged (test_copy_writer_e2e,
  test_image_provider_refs, test_color_lock_required) — verified
  unrelated to Phase 9.7 changes

## Cost

$0.00 spent of $1.50 cap. Saved by triggering explicit Stop condition
on catalog sparseness rather than running a partial 30-PNG smoke.

## Architectural fix verdict

**24/24 hook × stage cells resolve consistently. 0 architectural
bugs.** Every router-source resolution returns a format whose
`funnel_stage_primary` matches the requested filter exactly.

The Phase 9.6 catalog inflation problem (8/10 BOFU formats picked
when MOFU requested) is now structurally impossible.

## Phase 9.6 spot-check (anti-inflation regression)

All 8 known-misclassified formats from Phase 9.6 flip correctly to
BOFU primary with confidence ≥ 0.75:
F128 (1.000), F378 (0.917), F374 (0.750), F370 (0.750),
F409 (1.000), F399 (0.750), F426 (1.000), F127 (0.917).

## Catalog gap (Phase 9.8 input)

| Stage | smoke-eligible (brief + HERO_SCENE) | recommendation |
| ---   | ---                                  | ---            |
| TOFU  | 7  | auto-curate ≥3 briefs (F523, G02, F247, F299, F371) |
| MOFU  | 2  | auto-curate ≥8 briefs + migrate 3 templates for HERO_SCENE |
| BOFU  | 11 | already sufficient |

## Files created (key surface)

- `plugins/nanobanana/scripts/audit_funnel_stages.py`
- `plugins/nanobanana/scripts/migrate_funnel_stage_primary.py`
- `plugins/nanobanana/scripts/smoke_funnel_router.py`
- `plugins/nanobanana/skills/generate-ad/references/formats-funnel-audit.csv`
- `plugins/nanobanana/skills/generate-ad/lib/format_loader.py`
  (added `filter_by_funnel_stage`)
- `plugins/nanobanana/skills/generate-ad/lib/format_router.py`
  (added `stage_filter` kwarg + `_format_primary_stage`)
- `plugins/nanobanana/tests/test_audit_funnel_stages.py`
- `plugins/nanobanana/tests/test_migrate_funnel_stage_primary.py`
- `plugins/nanobanana/tests/test_funnel_stage_filter.py`
- `.planning/phases/09.7-funnel-stage-audit/{router-smoke-report,
  catalog-inventory, final-smoke-report, 09.7-VERIFICATION,
  09.7-{01..05}-{PLAN,SUMMARY}}.md`

## Files modified

- 376 format `.md` files (one new line each — `funnel_stage_primary:` key)
- `.planning/ROADMAP.md` (Phase 9.7 row → Complete 5/5)

## Visual grid status

Deferred to Phase 9.8. Producing a partial grid with only the BOFU
subset (or partially curated TOFU/MOFU) would have wasted ~$0.45 of
spend on a non-comparable artifact and misrepresented the deliverable.

## Phase 9.8 scope handoff

1. Auto-curate ≥8 MOFU designer briefs from top-confidence candidates
   in `catalog-inventory.md`
2. Migrate F125, F151, F156 templates to add `{HERO_SCENE}` placeholder
3. Auto-curate ≥3 TOFU briefs
4. Run 30-PNG visual smoke with router stage_filter ON; cost cap $1.50
5. Visual grid 6×5 + verbal aesthetic verdict per stage
