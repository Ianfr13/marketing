# Deferred Items — Phase 9.1

## Pre-existing test failure (out of scope)

- `tests/design/test_schema_parity.py::test_color_lock_required_4_optional_6` — fails on
  baseline (confirmed via `git stash` test). Schema/test drift unrelated to format_router.
  Belongs in a future audit cycle.

## Pre-existing dirty file

- `plugins/nanobanana/tests/design/test_validate_design_external.py` — modified before
  Phase 9.1 work began. Untouched by this phase; left for whoever started it.
