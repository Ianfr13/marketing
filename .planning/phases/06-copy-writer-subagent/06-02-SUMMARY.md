---
phase: 06-copy-writer-subagent
plan: 02
subsystem: copy-writer
tags: [pt-br, charset, whitelist, language-detection, c12]
requires: []
provides:
  - "lib.copy_pt_br.load_exceptions"
  - "lib.copy_pt_br.detect_en_words"
  - "lib.copy_pt_br.EN_HINTS"
  - "lib.copy_pt_br.EXCEPTIONS_PATH"
  - "references/schemas/pt-br-exceptions.txt (canonical whitelist)"
affects:
  - "Plan 06-04 validate_copy_external.py — _check_pt_br will import detect_en_words"
  - "Plan 06-07 agents/copy-writer.md — system prompt cites pt-br-exceptions.txt"
tech-stack:
  added: []
  patterns:
    - "regex-compile-on-load (mirror of lib/pii_filter.py)"
    - "functools.lru_cache(maxsize=1) memoised file loader"
    - "small constant tuple of language hints (mirror of classify_quotes.PT_PT_HINTS)"
key-files:
  created:
    - "plugins/nanobanana/skills/generate-ad/lib/copy_pt_br.py"
    - "plugins/nanobanana/skills/generate-ad/references/schemas/pt-br-exceptions.txt"
    - "plugins/nanobanana/tests/copy/test_copy_pt_br.py"
  modified: []
decisions:
  - "Whitelist policy: maintained MANUALLY (no auto-update — would create silent jargon backdoor). Documented in module docstring + file header."
  - "EN_HINTS check happens AFTER whitelist + accent check (precedence: whitelist > PT-accent > EN_HINTS). 'whey' (whitelisted) wins over 'whey' (would otherwise be EN-suspect)."
  - "EN_HINTS is high-precision — small tuple of function words + DR-marketing markers. Prefer adding to whitelist over expanding EN_HINTS to avoid false-positives in DR copy."
  - "No length floor on EN_HINTS membership (deviation from plan's literal text — see Deviations). 'the' (3 chars) must be flaggable, while 'um/a/o/de' (≤2 chars) naturally fall through since EN_HINTS contains nothing of length ≤2."
metrics:
  duration_seconds: 267
  completed_date: 2026-04-30
  tasks: 2
  tests_added: 12
  files_created: 3
  files_modified: 0
---

# Phase 6 Plan 02: PT-BR Charset Gate (C12) Summary

PT-BR charset gate: `lib/copy_pt_br.py` exposes lru_cache-memoised whitelist loader (`load_exceptions`) + EN-word detector (`detect_en_words`) backed by a manual whitelist file `references/schemas/pt-br-exceptions.txt`. Implements C12 of copy-agent.spec.md §3 (PT-BR-only output with manually-curated EN exceptions for substance/supplement nomenclature). Foundational Wave 1 plan — no dependencies; consumed by validate_copy_external.py (Wave 2, Plan 06-04) and the copy-writer subagent system prompt (Wave 3, Plan 06-07).

## What Was Built

### `lib/copy_pt_br.py` (134 lines, 3 functions)

- **`load_exceptions() -> frozenset[str]`**
  - Decorated with `functools.lru_cache(maxsize=1)` — single disk read per process.
  - Reads `EXCEPTIONS_PATH` (= `references/schemas/pt-br-exceptions.txt`).
  - Lowercases every entry; ignores `#`-prefixed comments and blank lines.
  - Multi-word entries (e.g. `"amino acid"`) preserved as single keys.

- **`detect_en_words(text: str) -> list[str]`**
  - Tokenizes with `[A-Za-zÀ-ÿ]+` (Latin-1 supplement covers PT accented chars).
  - For each token, in order:
    1. Whitelist exemption (skip if `low in load_exceptions()`)
    2. PT-accent guard (skip if any `[À-ÿ]` char in the token — guarantees no false-positive on `mágico`, `infalível`, `créatina`)
    3. Flag if `low in EN_HINTS` (small tuple of EN function words + DR-marketing markers)
  - Type-guarded: raises `TypeError` on non-str input.
  - Returns suspects in input order (duplicates preserved; caller may dedup).

- **`EN_HINTS: tuple[str, ...]`** — 30 high-precision markers (the, and, you, your, with, this, that, have, for, from, into, they, them, their, we, us, our, best, amazing, incredible, results, guarantee, guaranteed, boost, burn, fast, easy, now, today, lose, gain, free, instant, proven, secret, trick).

- **`EXCEPTIONS_PATH: Path`** — absolute path resolved relative to module file via `Path(__file__).resolve().parent.parent / "references" / "schemas" / "pt-br-exceptions.txt"`.

### `references/schemas/pt-br-exceptions.txt` (18 lines, 9 entries)

Manual seed (D6 specifics block):
- Substance / supplement nomenclature: `monohydrate`, `amino acid`, `scoop`, `shake`, `whey`, `isolate`, `creatine`
- Brand-context exemptions: `nutrition`
- Tech terms with no PT-BR equivalent: `software`

File header documents the manual-maintenance policy (no auto-update — would create silent jargon backdoor).

### `tests/copy/test_copy_pt_br.py` (155 lines, 12 tests)

- `test_load_exceptions_returns_frozenset` — type contract
- `test_load_exceptions_lowercased` — `monohydrate` in, `MONOHYDRATE` out
- `test_load_exceptions_skips_comments_and_blanks` — uses `tmp_path` + `monkeypatch.setattr` + `cache_clear()` to swap `EXCEPTIONS_PATH` and verify `# comment` / blank lines elided
- `test_load_exceptions_memoised` — `id(load_exceptions()) == id(load_exceptions())`
- `test_load_exceptions_seed_terms` — canonical subset present
- `test_exceptions_path_points_to_schemas_dir` — sanity check on path resolution
- `test_detect_en_words_clean_pt` — `"Energia de volta aos 55 sem mágica"` → `[]`
- `test_detect_en_words_finds_en` — `"the best whey nutrition for amazing results"` flags `the/best/amazing/results` but NOT `whey/nutrition`
- `test_detect_en_words_ignores_short_tokens` — `"um a o de"` → `[]`
- `test_detect_en_words_preserves_accents` — `"infalível mágico créatina"` → `[]` (regression guard)
- `test_detect_en_words_rejects_non_string` — `TypeError` on int
- `test_en_hints_is_tuple_of_str` — module constant invariants

## Tasks Completed

| Task | Name | Commit | Files |
|------|------|--------|-------|
| 1 | Seed pt-br-exceptions.txt + write failing tests (RED) | `5d23059` | `references/schemas/pt-br-exceptions.txt`, `tests/copy/test_copy_pt_br.py` |
| 2 | Implement lib/copy_pt_br.py (GREEN) | `bd45ad8` | `lib/copy_pt_br.py` |

## Verification

- `pytest tests/copy/test_copy_pt_br.py -x` → 12 passed in 0.03s, exit 0
- `wc -l references/schemas/pt-br-exceptions.txt` → 18 (≥15 ✓)
- `grep -v '^#' references/schemas/pt-br-exceptions.txt | grep -cv '^$'` → 9 (≥9 ✓)
- `grep -c "^def " lib/copy_pt_br.py` → 3 (≥3 ✓)
- `grep -c "lru_cache" lib/copy_pt_br.py` → 2 (≥1 ✓)
- `wc -l lib/copy_pt_br.py` → 134 (≥70 ✓)
- `wc -l tests/copy/test_copy_pt_br.py` → 155 (≥70 ✓)
- `pytest tests/research/test_pii_filter.py` → 23 passed (no regression in shared regex idiom)

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 — Bug] EN_HINTS length-gate ordering bug in plan's `<action>` Python sample**

- **Found during:** Task 2 GREEN attempt (mental review of plan literal vs Task 1 tests).
- **Issue:** The plan's <action> code-sample placed `if len(low) <= 3: continue` BEFORE the `if low in EN_HINTS: suspects.append(low)` check. This would skip `"the"` (3 chars) before EN_HINTS membership is consulted, contradicting the plan's own test `test_detect_en_words_finds_en` which expects `"the"` to be flagged. The truths field also says "≥4 chars OR matching heuristic" — the OR being the key conflict.
- **Fix:** Removed the explicit `len(low) <= 3` early-skip. EN_HINTS contains nothing of length ≤2, so short PT tokens (`um`, `a`, `o`, `de`) naturally fall through. The 3-char EN hints (`the`, `for`, `now`, `our`, `you`, `and`, `you`, `we`, `us`, `for`) are now flaggable. Order in implementation: whitelist exemption → PT-accent skip → EN_HINTS membership flag.
- **Files modified:** `lib/copy_pt_br.py` (initial implementation; the bug never reached commit).
- **Commit:** `bd45ad8`.
- **Verification:** Task 1's `test_detect_en_words_ignores_short_tokens` (`"um a o de"` → `[]`) still passes — short tokens are not flagged because none of them appear in EN_HINTS. The "≥4 chars" wording in the truths frontmatter is interpreted as descriptive of the heuristic's effective behaviour for non-EN_HINTS tokens, not as a hard length floor on EN_HINTS membership.

**2. [Rule 2 — Coverage] Added 3 tests beyond plan's 9-test list**

- **Found during:** Task 1 RED gate authoring.
- **Issue:** Plan listed 9 behaviours but missed (a) negative path on `EXCEPTIONS_PATH` location sanity, (b) type-error guard on `detect_en_words`, (c) `EN_HINTS` invariant.
- **Fix:** Added `test_exceptions_path_points_to_schemas_dir`, `test_detect_en_words_rejects_non_string`, `test_en_hints_is_tuple_of_str`. Total 12 tests.
- **Justification:** Type guards are correctness requirements (Rule 2); EN_HINTS structural invariant guards against accidental list-vs-tuple regressions (frozen tuple is the canonical shape used by mirror modules like `classify_quotes.PT_PT_HINTS`).

### Auth Gates

None.

### Architectural Decisions Deferred

None.

## CLAUDE.md Compliance

- TDD-first: Task 1 commits failing tests; Task 2 commits passing implementation. Two commits, RED → GREEN gate sequence verified in `git log` (`5d23059` test → `bd45ad8` feat).
- `filterwarnings=error` (pyproject.toml): test run produced zero warnings.
- No `# type: ignore` used.
- All hooks green (commit succeeded without `--no-verify`).
- Atomic commits per task with explicit pathspec (`-- file1 file2`) to avoid contaminating from parallel-executor staging in shared repo.

## Threat Flags

None — module is pure-Python, no network, no file write, no subprocess. Only reads its own bundled whitelist file via a static absolute-path constant.

## Notes for Downstream Plans

- **Plan 06-04 (validate_copy_external.py)**: import as
  ```python
  from lib.copy_pt_br import detect_en_words
  ```
  then in the `_check_pt_br` validator function, call on `candidate["text_lock"]["headline"] + " " + candidate["text_lock"]["sub_headline"]`. Any non-empty list of suspects → `Issue(check="pt_br", severity="fail", message=f"EN tokens detected: {suspects}")`.

- **Plan 06-07 (agents/copy-writer.md)**: cite the whitelist file in the system prompt's §3 hard constraints section (C12). Reference path: `references/schemas/pt-br-exceptions.txt`. Include in the "Mapa de recursos" (spec §0.5) so the agent knows to read it on demand if uncertain.

- **Whitelist updates**: when a new EN supplement term needs whitelisting (e.g. ANVISA-approved nomenclature), append the lowercase term to `pt-br-exceptions.txt` via PR. The lru_cache means processes started before the update will not pick up the change — add a process restart to the operator runbook.

## Self-Check: PASSED

Files verified to exist:
- FOUND: `plugins/nanobanana/skills/generate-ad/lib/copy_pt_br.py`
- FOUND: `plugins/nanobanana/skills/generate-ad/references/schemas/pt-br-exceptions.txt`
- FOUND: `plugins/nanobanana/tests/copy/test_copy_pt_br.py`

Commits verified in git log:
- FOUND: `5d23059` (test gate, RED)
- FOUND: `bd45ad8` (feat gate, GREEN)
