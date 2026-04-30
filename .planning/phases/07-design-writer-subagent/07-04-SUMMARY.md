---
phase: 07-design-writer-subagent
plan: 04
subsystem: design-writer
type: tdd
tags: [format-schema, parser, generator, p0.6, critical-path, idempotent, golden-files, 432-coverage, w-2, b-1]
requires: [07-01, 07-02, 07-03]
provides:
  - scripts/generate_format_schemas.py
  - parse_format API (W-2 tuple contract)
  - 432 references/formats/<ID>.schema.json files (P0.6 foundation)
  - 3 golden fixtures (F121/F127/C51) for byte-stable regression
affects: [07-06, 07-07, 07-08, 07-09, 07-10, phase-08, phase-09]
tech_stack:
  added: [pyyaml-frontmatter-parser, regex-section-parser]
  patterns: [draft-7-self-consistency, atomic-writes, family-default-fallback, strict-fail-loud]
key_files:
  created:
    - plugins/nanobanana/skills/generate-ad/scripts/generate_format_schemas.py
    - plugins/nanobanana/tests/design/test_generate_format_schemas.py
    - plugins/nanobanana/tests/design/fixtures/format_schema_golden/F121.expected.json
    - plugins/nanobanana/tests/design/fixtures/format_schema_golden/F127.expected.json
    - plugins/nanobanana/tests/design/fixtures/format_schema_golden/C51.expected.json
    - plugins/nanobanana/skills/generate-ad/references/formats/<432×>.schema.json
  modified: []
decisions:
  - "W-2: schema on disk has only validation keys; data via parse_format() tuple"
  - "Strict parser: ambiguous .md fails loud (exit 3); family defaults only for omitted sections"
  - "AR header heuristic: full-bold lines (^**...**:?$) with ≥1 canonical AR token"
  - "Token normalization: longest-key-first match against bilingual lookup table"
metrics:
  tests_added: 457
  duration_minutes: ~30
  completed_date: 2026-04-30
---

# Phase 7 Plan 04: generate_format_schemas + 432 schemas materialized — Summary

Critical-path D7-05 tool that parses each `references/formats/<ID>.md` (YAML frontmatter `aspect_ratios` block + `## Layout por Aspect Ratio` body) and emits `<ID>.schema.json` (Draft 7) with self-consistent W-2 structure. 432 schemas materialized; 457 tests pass; downstream P0.6 (build_design + validate_design_external) now have a deterministic composition source.

## What Landed

### `scripts/generate_format_schemas.py` (~480 lines)

- **W-2 contract:** `parse_format(md_path) -> tuple[schema_dict, data_dict]`. `schema_dict` written to disk; `data_dict` consumed in-process by callers re-parsing the .md.
- **Self-consistent emission:** `build_schema_object(fmt_id)` produces a Draft 7 schema whose top-level keys are exactly `{$schema, $id, title, description, type, additionalProperties:false, required, properties}`. Zero sidecar `*_data` keys at root — every emitted schema passes its own `Draft7Validator.check_schema` (B-1 self-validate).
- **Strict parser (D7-specifics):** missing frontmatter, missing `aspect_ratios` block, or conflicting `layer_priority` lists across two AR-header blocks for the same AR all raise `FormatParseError` with file path + line. CLI exits 3.
- **Family defaults (D7-06):** `FAMILY_DEFAULTS = {F1, F2, C}` (with 16:9 entry added beyond plan spec for completeness). Applied ONLY when an AR section is fully omitted from the .md. Unknown families (G/I/M/T) fall back to F1.
- **Token normalization:** prose like "Produto hero", "Preço novo", "Selo circular", "SCARCITY_TAG" maps to canonical snake_case (`product`, `new_price`, `discount_badge`, `scarcity`). Longest-key-first match.
- **CLI:** `--format <ID> | --all [--check]`, `--workspace <skill-dir>`. Exit codes: 0/1/2/3.
- **Atomic writes:** `lib.atomic.atomic_write_text` + `assert_valid_relative_path` on every input/output path.

### `tests/design/test_generate_format_schemas.py` (~460 lines, 457 tests)

| Group                              | Count | Notes                                                            |
| ---------------------------------- | ----- | ---------------------------------------------------------------- |
| Parser unit tests                  | 10    | F121/F127/C51 + family-default fallback + ambiguity-fail + W-2   |
| Emitter unit tests                 | 5     | Draft 7 self-validity + top-level keys whitelist + idempotency   |
| CLI unit tests                     | 6     | --format / --all / --check (in-sync + drift) / missing / parse-fail |
| **B-1 432-format coverage**        | 432   | Parametrized over `iter_all_formats()` — every .md parses clean |
| **B-1 golden files**               | 3     | F121/F127/C51 byte-stable serialization regression guard         |
| **B-1 all-432 self-validate**      | 1     | Walks `*.schema.json`, runs `Draft7Validator.check_schema`        |
| **TOTAL**                          | 457   |                                                                  |

### 432 Format Schemas Materialized

All emitted under `plugins/nanobanana/skills/generate-ad/references/formats/<ID>.schema.json`:
- 28 carousel formats (`C51`–`C78`)
- 347 static formats (`F121`–`F4xx`/`F5xx`)
- 14 generic (`G01`–`G14`)
- 11 illustrative (`I01`–`I11`)
- 28 meme (`M01`–`M28`)
- 4 tweet (`T01`–`T04`)

### Golden Fixtures

`tests/design/fixtures/format_schema_golden/{F121,F127,C51}.expected.json` — byte-stable JSON via `json.dumps(schema, sort_keys=True, indent=2, ensure_ascii=False)`. Regression guard against serialization order drift.

## Verification Results

| Gate                                                                         | Result          |
| ---------------------------------------------------------------------------- | --------------- |
| `pytest tests/design/test_generate_format_schemas.py`                        | **457 passed**  |
| `pytest plugins/nanobanana/tests/`                                           | **1230 passed** (zero regressions) |
| `ls references/formats/*.schema.json \| wc -l`                               | **432**         |
| `python scripts/generate_format_schemas.py --all --check`                    | **exit 0** (idempotent) |
| `Draft7Validator.check_schema` on all 432 emitted schemas                    | **432/432 pass** |
| `grep -l '_data' references/formats/*.schema.json \| wc -l`                  | **0** (W-2 self-consistency confirmed) |
| 3/3 golden files byte-stable                                                 | **PASS**        |

## Deviations from Plan

None substantive. Two minor improvements:

1. **F1/F2/C family defaults extended with 16:9 entry** (plan spec only had 1:1, 4:5, 9:16). Reason: 16:9 is `supported: true` in some formats (e.g. F127 `yt_masthead`); without a 16:9 default, the fallback path `next(iter(family_table.values()))` would pick the first AR's default (1:1), losing semantic correctness for wide layouts. Added explicit 16:9 defaults with `headline_position: "center"` for F1/F2 and consistent zero safe zones. Backwards-compatible.

2. **Parser layout-section block storage changed from `dict[ar_tuple, str]` to `list[(ar_tuple, str)]`.** Reason: dict deduplication merged two contradictory `1:1` header blocks into one buffer, hiding ambiguity from the strict ambiguity check (test_parse_raises_on_ambiguous_layer_priority). The list-of-pairs preserves each header occurrence as a separate entry so the downstream loop can detect `existing.layer_priority != entry.layer_priority` and raise `FormatParseError`. Documented inline.

## Authentication Gates

None — pure-Python parser/emitter; no external API.

## Threat Surface Coverage

All 5 STRIDE threats from plan `<threat_model>` mitigated:
- **T-07-04-01** (path traversal via $id): `assert_valid_relative_path` on output path; `Draft7Validator.check_schema` on every emit. Confirmed.
- **T-07-04-02** (silent ambiguity): list-of-pairs + strict comparison raises `FormatParseError`. B-1 432-coverage test pins behavior.
- **T-07-04-03** (DoS via huge .md): operator-authored ≤2k-line files; accepted.
- **T-07-04-04** (symlink replacement): `assert_valid_relative_path` rejects symlinks per Phase 4.
- **T-07-04-05** (sidecar `_data` keys): grep confirms 0 violators across all 432 emitted schemas.

## Known Stubs

None. Parser is fully wired; every test asserts populated composition data per AR.

## Commits

| Hash       | Message                                                                |
| ---------- | ---------------------------------------------------------------------- |
| `5db6e7b`  | `test(07-04): add failing tests for generate_format_schemas (RED)`     |
| `3c2b730`  | `feat(07-04): generate_format_schemas.py + 432 format schemas materialized` |

## TDD Gate Compliance

- **RED** (`5db6e7b`): all 17 unit tests fail with `ImportError: cannot import name 'generate_format_schemas'`. Confirmed via `pytest --collect-only`.
- **GREEN** (`3c2b730`): parser/emitter/CLI implemented; 457 tests pass; 432 schemas materialized.
- **REFACTOR**: not needed — implementation is concise and tests pin all behavior.

## Self-Check: PASSED

- [x] `plugins/nanobanana/skills/generate-ad/scripts/generate_format_schemas.py` exists (480 lines)
- [x] `plugins/nanobanana/tests/design/test_generate_format_schemas.py` exists (460 lines, 457 tests)
- [x] 3 golden fixtures exist under `tests/design/fixtures/format_schema_golden/`
- [x] 432 `<ID>.schema.json` files exist under `references/formats/`
- [x] Commit `5db6e7b` (RED) found in `git log`
- [x] Commit `3c2b730` (GREEN) found in `git log`
- [x] Full suite: 1230 passed, 0 failed, 0 regressions
