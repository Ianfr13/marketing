# Phase 9.8 — Deferred Items (out of scope)

## Pre-existing test failures (not introduced by Phase 9.8)

Verified by `git stash` baseline check on commit `3eaf258`:

1. **`plugins/nanobanana/tests/copy/test_copy_writer_e2e.py::test_e2e_six_roadmap_criteria`**
   - Pre-existing failure on main before Phase 9.8 work
   - Out of scope for brief gap closure / smoke

2. **`plugins/nanobanana/tests/design/test_schema_parity.py::test_color_lock_required_4_optional_6`**
   - Pre-existing failure on main before Phase 9.8 work
   - Schema parity check unrelated to brief catalog or HERO_SCENE migration

3. **`plugins/nanobanana/tests/test_image_provider_refs.py::test_nano_banana_provider_threads_refs_into_command`**
   - Pre-existing failure on main before Phase 9.8 work
   - Reference-image CLI flag threading bug — would require a fix to
     scripts/generate.py, but actual smoke run succeeded in production
     so the bug surfaces only in mocked tests

## Future improvements

- **Post-rendering OCR + Hunspell pt_BR spell-check** to catch the
  ~16 typos surfaced in 9.8-final-smoke-report.md (Phase 10 candidate).
- **Re-tag + curate the 56 low-confidence formats** from Phase 9.7
  audit CSV — would lift catalog eligibility further.
- **Wire build_design.py Claude SDK pass** to auto-emit visual_concept
  + bespoke template variable defaults per cell, removing the manual
  workaround needed in Plan 9.8-02.
