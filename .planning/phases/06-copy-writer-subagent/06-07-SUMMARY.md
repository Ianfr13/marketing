---
phase: 06-copy-writer-subagent
plan: 07
subsystem: copy-writer / review-renderer
tags: [renderer, ascii-mockup, review, cross-batch-conflicts, tdd]
requires:
  - lib/copy_render.py (Plan 06-03 — render_box helper, 42-col ASCII box, LANDED)
  - lib/copy_embeddings.py (Plan 06-02 — cosine + THRESHOLD_GLOBAL, LANDED)
  - lib/atomic.py (atomic_write_text, foundation)
  - lib/logger.py (log_event, phase="copy_build")
  - references/schemas/copy_bank.schema.json (Plan 06-05 — input shape, LANDED)
provides:
  - scripts/render_copy_review.py (CLI: <ws>/copy_bank.yaml -> <ws>/copy_bank.review.md)
  - scripts.render_copy_review.render_review (pure: bank dict -> markdown str)
  - scripts.render_copy_review.main (CLI entry, exit codes 0/1/2)
  - tests/copy/test_render_copy_review.py (15 tests, RED→GREEN cycle)
affects:
  - none — new files only; no existing module modified
tech-stack:
  added: []
  patterns:
    - line-list-then-join template idiom (run_research_agent.render_initial_briefing)
    - lazy cross-batch conflict detection (skip entries without _embedding)
    - argparse + EXIT_OK/RUNTIME/MISSING constants (matches Phase 5 scripts)
    - atomic write at the boundary (no partial review.md on crash)
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/scripts/render_copy_review.py
    - plugins/nanobanana/tests/copy/test_render_copy_review.py
  modified: []
decisions:
  - D6-18 implemented: render_box drives every per-candidate block; renderer composes header + boxes + sections with line-list-then-join.
  - D6-19 implemented: Conflitos cross-batch is lazy — entries without _embedding are skipped; section header omitted entirely when no pair exceeds THRESHOLD_GLOBAL (0.85). Pairs sorted by similarity descending.
  - D6-20 honored: action line `[✓ aprovar] [✗ descartar] [✎ editar]` rendered by render_box (Plan 06-03), not duplicated here.
  - Caveat #1 (06-PATTERNS): log_event called with `phase="copy_build"` (underscore). The on-disk fragment becomes `copy-build.jsonl` automatically via _phase_filename.
  - Caveat: log_event wrapped in try/except — best-effort only. If a malformed workspace breaks log_event, the renderer still writes the review.md and returns EXIT_OK.
  - "COPY_<id>" prefix-stripping in _entry_block: render_box prefixes 'COPY_' itself, so the entry's id 'COPY_001' is stripped to '001' before passing as copy_id (avoids 'COPY_COPY_001').
  - Exit code 3 unused (no validation in renderer). Spec §11.1 box rendering is delegated; this script orchestrates.
metrics:
  duration_minutes: ~15
  tasks_completed: 2/2
  tests_added: 15
  full_suite_passing: 113 (98 in scope + 15 added)
  completed: 2026-04-30
---

# Phase 6 Plan 7: render_copy_review.py Summary

ASCII mockup renderer for Copy Bank review — reads `copy_bank.yaml`, emits `copy_bank.review.md` with one 42-col unicode box per candidate (D6-18 / spec §11.1), a lazy `## Conflitos cross-batch` section (D6-19) sorted by cosine descending, and a `## Células Problemáticas` section listing motivos and orquestrador suggestions.

## What Was Built

**`scripts/render_copy_review.py` (~270 lines).**

- `render_review(bank: dict) -> str` — pure builder. No I/O. Composes the markdown body using the line-list-then-join idiom established by `run_research_agent.render_initial_briefing`. Header section first (title + ISO date + copy_run_id + pipeline_version + counts). Then `## Candidatos` with one ASCII block per entry. Then `## Conflitos cross-batch` (only if any pair exceeds THRESHOLD_GLOBAL). Then `## Células Problemáticas` (only if non-empty).
- `_entry_block(entry: dict) -> str` — adapter from `copy_bank.yaml` entry shape into the kwargs of `lib.copy_render.render_box`. Strips the `COPY_` prefix from `entry["id"]` so render_box doesn't double-prefix. Falls back to `cell.formato_familia` when `formato_compativel[]` is empty.
- `_detect_conflicts(entries) -> list[(id_a, id_b, sim, label_a, label_b)]` — O(n²) pairwise cosine over `entry["_embedding"]`, skipping entries without an embedding. Returns pairs strictly above `THRESHOLD_GLOBAL` (0.85), sorted by sim descending.
- `_format_cell_label(cell) -> str` — `"P1 × curiosity-gap × PAS"` from cell dict, with `?` fallback per missing field.
- `main(argv) -> int` — argparse: `--workspace` (required Path), `--trace-id` (default `"copy-review"`), `--out` (optional). Reads `<ws>/copy_bank.yaml`, calls `render_review`, atomic-writes to `<ws>/copy_bank.review.md` (or `--out`). Best-effort `log_event(phase="copy_build", event="copy_review_rendered")` after write. Exit codes: 0 ok, 1 runtime, 2 missing workspace or missing bank.

**`tests/copy/test_render_copy_review.py` (15 tests, ~340 lines).**

- Helpers `_make_entry()` + `_make_bank()` build minimal but schema-faithful inputs with optional `_embedding` and `aprovado` toggles.
- 4 header / structure tests: title prefix, copy_run_id presence, ISO date, totals; 3 entries → 3 box tops; label substring `COPY_001 · F121 · P1 × curiosity-gap × PAS`; score/vocab/quotes substring.
- 4 conflicts tests: header + pair line on near-duplicate embeddings; descending-sort over 3 pairs; absence when distinct; absence when no embeddings (lazy guard).
- 1 unapproved-rendering test (review IS the approval step — both `aprovado=true` and `aprovado=false` render).
- 1 células problemáticas test (section + motivo + cell_id all present).
- 5 main() / CLI tests: atomic spy via monkeypatch (one call, correct path, body contains box top), end-to-end exit 0 with file write, exit 2 missing workspace, exit 2 missing bank, `--out` override does not write to default path.

## How It Works

The renderer is the human-review artifact for the copy-writer pipeline (Phase 6 Wave 2). After Wave 3's `build_copy.py` consolidates per-cell `cell_*.yaml` into `copy_bank.yaml`, this script transforms that consolidated bank into a markdown file Ian can scan to approve / discard / edit candidates.

Cross-batch conflict detection is intentionally lazy (D6-19): the spec acknowledges that `_embedding` is stored alongside each entry by the copy-writer agent during generation, but cells that fall back via the manual_fallback path may not have embeddings. The renderer skips those silently rather than failing, keeping the review readable even on partial data. The conflicts section header is itself omitted when the pair list is empty — avoids visual noise on early/partial runs.

The atomic-write boundary (`atomic_write_text(out_path, body)`) is the only I/O write in the script. A malformed YAML, render exception, or write failure returns EXIT_RUNTIME (1) and prints a stderr message; the on-disk review.md is never partial.

The `phase="copy_build"` log topic emits `copy_review_rendered` events with `out_path` and `n_candidates` payload. The log call is wrapped in a try/except so a misconfigured workspace (`.log/` permission issue, etc.) does NOT prevent the review.md from being written — the renderer's contract is "produce the review or fail loud", not "produce a logged review."

## Tests Added

| Suite | Tests | Notes |
|-------|-------|-------|
| `tests/copy/test_render_copy_review.py` | 15 | RED→GREEN; covers header / boxes / conflicts (4 paths) / células problemáticas / atomic write spy / 4 CLI exit-code paths |
| **Total** | **15** | All pass |

In-scope copy suite (excluding pre-existing out-of-scope failures in `test_validate_copy_external.py` and `test_copy_writer_agent.py` — those belong to other waves) goes from 98 → 113 tests passing.

## Deviations from Plan

None for in-scope work. The plan was executed exactly as written:

- 15 tests added (plan said "≥10").
- All 12 named test scenarios from `<behavior>` covered (1 was renamed: `test_render_review_skips_unapproved` → `test_render_review_skips_unapproved_is_false` for clarity, behavior identical), plus 3 extras (no-embeddings lazy guard, missing-bank exit 2, --out override).
- `phase="copy_build"` (underscore) used per Caveat #1, not `copy-build`.
- Explicit pathspec on every `git commit` per the Caveat in the prompt.

### Out-of-scope discoveries (not fixed)

`tests/copy/test_validate_copy_external.py` and `tests/copy/test_copy_writer_agent.py` fail to import / collect because their target modules (Wave 2/3 of this phase) are not yet built. These pre-date Plan 06-07 and are tracked by the wave plan, not deferred items.

### Authentication Gates

None. Plan was fully autonomous.

## Commits

| Commit | Type | Subject |
|--------|------|---------|
| `e84b96a` | test | RED — 15 failing tests for render_copy_review (ImportError on scripts.render_copy_review) |
| `5c013b0` | feat | GREEN — render_copy_review.py: header + ASCII boxes + cross-batch conflicts + células problemáticas + atomic write |

2 commits, strict RED→GREEN. No refactor commit — the implementation as written is small and clear; no cleanup necessary.

## TDD Gate Compliance

Plan-level type was `tdd`. Both tasks followed RED→GREEN:

- Task 1 (RED): `e84b96a` — `pytest tests/copy/test_render_copy_review.py` fails with `ImportError: cannot import name 'render_copy_review' from 'scripts'`. 15 tests defined.
- Task 2 (GREEN): `5c013b0` — same pytest invocation: `15 passed in 0.08s`.

Gate sequence verified in `git log --oneline | grep 06-07`: `test(06-07)` precedes `feat(06-07)`.

## Verification

- `cd /root/projects/marketing/plugins/nanobanana && /root/projects/marketing/.venv-nanobanana/bin/python -m pytest tests/copy/test_render_copy_review.py -x -v` → **15 passed**.
- Smoke test: synthesized minimal `copy_bank.yaml`, ran the script, confirmed `copy_bank.review.md` contains `┌────...────┐` (top border, 40-col interior + 2 borders = 42 cols), the `COPY_001 · F121` label, `score 0.91 · vocab [...] · quotes [...]`, and the `[✓ aprovar] [✗ descartar] [✎ editar]` action line.
- `grep -c "render_box(" plugins/nanobanana/skills/generate-ad/scripts/render_copy_review.py` → 1 hit (in `_entry_block`).
- `grep -c "atomic_write_text" plugins/nanobanana/skills/generate-ad/scripts/render_copy_review.py` → 2 hits (import + call).
- `grep -c "Conflitos cross-batch" plugins/nanobanana/skills/generate-ad/scripts/render_copy_review.py` → 1 hit.
- `grep -c "cosine_similar_pairs\|cosine(" plugins/nanobanana/skills/generate-ad/scripts/render_copy_review.py` → 2 hits (THRESHOLD_GLOBAL import + cosine call inside `_detect_conflicts`).
- In-scope copy suite: `pytest tests/copy/ --ignore=tests/copy/test_validate_copy_external.py --ignore=tests/copy/test_copy_writer_agent.py` → **98 passed** before, **113 passed** after (no regression).

## Self-Check: PASSED

Created files exist:

- `/root/projects/marketing/plugins/nanobanana/skills/generate-ad/scripts/render_copy_review.py` — FOUND
- `/root/projects/marketing/plugins/nanobanana/tests/copy/test_render_copy_review.py` — FOUND

Commits exist in `git log`:

- `e84b96a` — FOUND (test RED)
- `5c013b0` — FOUND (feat GREEN)
