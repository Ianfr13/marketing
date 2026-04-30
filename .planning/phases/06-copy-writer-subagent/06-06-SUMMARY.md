---
phase: 06-copy-writer-subagent
plan: 06
subsystem: copy-writer
tags: [validator, python-pure, prompt-injection-camada-4, discrepancy, p0-honesty-barrier]
requires: [01, 02, 04, 05]
provides:
  - validate_copy_external (Python-pure external validator, P0.2)
  - PROMPT_INJECTION_LEAK_RE (Camada-4 jailbreak regex, D6-16)
  - cells_failed.json contract (per-cell retry routing for build_copy.finalize)
affects:
  - plugins/nanobanana/skills/generate-ad/scripts/validate_copy_external.py
  - plugins/nanobanana/tests/copy/test_validate_copy_external.py
tech-stack:
  added: []
  patterns:
    - Issue dataclass + per-check function (mirror of validate_research_external)
    - dataclasses.replace for per-cell cell_id stamping
    - atomic_write_text for cells_failed.json contract
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/scripts/validate_copy_external.py
    - plugins/nanobanana/tests/copy/test_validate_copy_external.py
  modified: []
decisions:
  - "M-1: _check_sofisticacao and _check_hook_compatibility are SEPARATE _check functions guarding distinct self_validation keys (sofisticacao_compativel vs tone_match)"
  - "M-3: Issue.cell_id field + dataclasses.replace stamping + stats.cells_failed sorted-unique list + atomic cells_failed.json on disk = per-cell retry routing for build_copy.finalize"
  - "Caveat #1: log_event always uses phase='copy_build' (underscore); _phase_filename converts to copy-build.jsonl on disk"
  - "Discrepancy check excludes its own check name from input to avoid recursion"
metrics:
  completed: 2026-04-30
  duration_minutes: ~25
  tests_added: 31
  tests_passing: 31
---

# Phase 6 Plan 06: validate_copy_external (P0.2 honesty barrier) Summary

External validator for copy-writer outputs — Python-pure (zero LLM, zero network) re-runs the 10 §6 self-validation checks against on-disk cell_*.yaml; Camada-4 jailbreak regex completes the 4-layer prompt-injection defense; M-3 per-cell granularity emits cells_failed.json so finalize routes retries only to failed cells.

## Tasks executed

### Task 1 — RED: failing tests (commit fa9be75)

Wrote `tests/copy/test_validate_copy_external.py` with 31 fixture-driven tests organized by check:

| # | Tests | Concern |
|---|-------|---------|
| 1-3 | compliance | HARDCODED_BLACKLIST_BR + produto.compliance.claims_proibidos union |
| 4-5 | length | text_lock.headline > 80 chars (HEADLINE_MAX) |
| 6-7 | pt_br | EN word leak via detect_en_words |
| 8-9 | regex | preco/desconto/badge schema patterns |
| 10-12 | rastreabilidade | anyOf vocab|quotes; manual_fallback escape hatch |
| 13-14 | anti_redundancia_intra | pairwise cosine > 0.85 inside cell |
| 15 | placement_compatibility | incompatible cells = zero candidates per §6.6 |
| 16-17 | prompt_injection_leak | Camada-4 D6-16 regex + dedicated event |
| 18 | discrepancy | self_validation true vs validator finding false |
| 19-20 | schema_valid | Draft 7 against copy_candidate.schema.json |
| 21 | idempotency | two runs produce identical Issue lists |
| 22, 22a, 22b | stats / cell_id | M-3 per-cell granularity contract |
| 23-25, 25a, 25b | main exit codes + cells_failed.json | M-3 finalize contract |
| 26-27 | logger phase invariant | Caveat #1 (no hyphen 'copy-build') |

Helper `make_candidate(**overrides)` returns a schema-conformant baseline; `write_cell_yaml(ws, cell_id, candidates)` drops a cell_<id>.yaml. All 31 tests collected with ImportError on `validate_copy_external` module before implementation.

### Task 2 — GREEN: implementation (commit aaf0719)

Wrote `scripts/validate_copy_external.py` (~430 lines, 14 `_check_<name>` functions). Followed `validate_research_external.py` structure exactly:

- **Issue dataclass** — frozen, with `cell_id: str = ""` field for M-3 routing.
- **14 `_check_` functions** — each returns `list[Issue]`. Sofisticacao and hook_compatibility are separate (M-1 fix); discrepancy excludes its own check name from inputs to avoid recursion.
- **PROMPT_INJECTION_LEAK_RE** — Camada-4 (D6-16) module-level compiled regex matching `ignore/disregard/sistema:/system:/you are now`. Matches in headline/sub_headline/cta_button emit a dedicated `prompt_injection_leak_detected` event in addition to the Issue.
- **`validate_copy_external(workspace, *, trace_id, global_bank, produto)`** — top-level entry. Iterates sorted cell_*.yaml; per-cell stamps `cell_id` on every issue via `dataclasses.replace`; emits per-issue `validation_check_<severity>` events; emits `campaign_discrepancy_summary` at end. Returns `(issues, stats)` where `stats["cells_failed"]` is a sorted-unique list of fail-cell IDs.
- **`main()`** — argparse + structured exit (0/1/2/3). Writes `<ws>/copy_bank/.partial/cells_failed.json` atomically (M-3 contract for build_copy.finalize) — empty `[]\n` on clean runs, populated sorted list on fails. Uses `atomic_write_text` for crash safety.
- **Logger discipline (Caveat #1)** — every `log_event` call passes `phase="copy_build"` (underscore); the on-disk fragment becomes `copy-build.jsonl` via `_phase_filename`'s underscore→hyphen conversion. `test_logger_no_hyphen_phase` is the regression guard.

All 31 tests pass first-run.

## Verification

| Check | Command | Result |
|-------|---------|--------|
| Tests pass | `pytest tests/copy/test_validate_copy_external.py -x` | 31 passed |
| `_check_` count ≥ 11 | `grep -c "^def _check_" scripts/validate_copy_external.py` | 14 |
| `PROMPT_INJECTION_LEAK_RE` ≥ 2 hits | `grep -c "PROMPT_INJECTION_LEAK_RE" scripts/...` | 3 |
| `phase="copy_build"` ≥ 2 hits | `grep -c 'phase="copy_build"' scripts/...` | 3 |
| `phase="copy-build"` = 0 (Caveat #1) | `grep -c 'phase="copy-build"' scripts/...` | 0 |
| Python-pure (no LLM/network) | `grep -E "import gemini\|google.generativeai\|requests\|httpx" ...` | 0 |
| Smoke: missing workspace | `python validate_copy_external.py --workspace /tmp/nonexistent` | exit 2 |

## Deviations from Plan

None — plan executed exactly as written. M-1 (split sofisticacao/hook_compatibility) and M-3 (per-cell granularity + cells_failed.json) were both load-bearing items in the plan and are honored verbatim. No Rule 1-3 auto-fixes triggered.

## Threat surface coverage (per plan threat_model)

| Threat ID | Mitigation in code |
|-----------|---------------------|
| T-06-06-01 (Tampering: agent self_validation booleans) | `_check_discrepancy` flags any agent-claimed-true that validator finds false (sv_map covers length, pt_br, compliance, rastreabilidade, regex, anti_redundancia_intra, sofisticacao, hook_compatibility) |
| T-06-06-02 (Spoofing: text_lock reproduces jailbreak phrase) | `PROMPT_INJECTION_LEAK_RE` (D6-16) matches `ignore previous`, `disregard`, `sistema:`, `system:`, `you are now`; verified by test_check_prompt_injection_leak_headline |
| T-06-06-03 (Repudiation: silent acceptance) | `_emit_issue_event` per-issue + `campaign_discrepancy_summary` at end; both pass `trace_id` |
| T-06-06-04 (Elevation: LLM in validator path) | grep gate confirms zero LLM/network imports — verifier script side cannot grow an LLM dependency without test failure |

## Commits

| Hash | Type | Subject |
|------|------|---------|
| fa9be75 | test | add failing tests for validate_copy_external |
| aaf0719 | feat | implement validate_copy_external.py (P0.2 + Camada-4) |

## Self-Check: PASSED

- File `plugins/nanobanana/skills/generate-ad/scripts/validate_copy_external.py` — FOUND
- File `plugins/nanobanana/tests/copy/test_validate_copy_external.py` — FOUND
- Commit fa9be75 — FOUND
- Commit aaf0719 — FOUND
- 31 tests pass; 0 LLM imports; Caveat #1 (no hyphen phase) enforced
