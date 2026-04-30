---
phase: 06-copy-writer-subagent
plan: 03
subsystem: prompt-injection-defense
tags: [prompt-injection, ascii-rendering, defense-layer-1, stdlib-only, tdd]

# Dependency graph
requires:
  - phase: foundation
    provides: lib/atomic.py shape (small single-purpose utility module pattern)
provides:
  - lib/prompt_safety.wrap_untrusted — Camada 1 of 4-layer prompt-injection defense (D6-13)
  - lib/copy_render.render_box — 42-col unicode ASCII box renderer (D6-18, spec §11.1)
  - BOX_WIDTH/INNER_WIDTH/INNER_PAD layout constants exported for downstream callers
affects:
  - 06-build-copy (Wave 3) — build_copy.py wraps every quote text with wrap_untrusted before embedding into per-cell briefing
  - 06-render-copy-review (Wave 2) — render_copy_review.py iterates copy_bank entries and calls render_box per candidate
  - 06-validate-copy-external (Wave 2) — Camada 4 anti-jailbreak regex pairs with Camada 1 wrap

# Tech tracking
tech-stack:
  added: []  # stdlib only (re, textwrap, typing.Sequence)
  patterns:
    - "Module-level compiled regex (re-compile-on-load) — mirror of lib/pii_filter.py idiom"
    - "Pure transform helpers: small lib modules with no I/O, easy TDD"
    - "Unicode BMP box-drawing chars (┌─┐│└─┘) where len() == display width"

key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/lib/prompt_safety.py
    - plugins/nanobanana/skills/generate-ad/lib/copy_render.py
    - plugins/nanobanana/tests/copy/test_prompt_safety.py
    - plugins/nanobanana/tests/copy/test_copy_render.py
  modified: []

key-decisions:
  - "wrap_untrusted defensively HTML-entity-encodes embedded </quote_data> (T-06-03-01 mitigation) so a quote literally containing the wrapper close cannot break out and inject downstream tokens"
  - "attr_id is validated via re.fullmatch(r'Q\\d+') at module load — prevents caller from injecting attribute strings (T-06-03-02 mitigation)"
  - "render_box width fixed at 42 cols (D6-18) so two boxes fit side-by-side in 80-col terminal; spec §11.1 example is 44 chars, plan locks 42 — plan wins"
  - "textwrap.wrap with width=INNER_WIDTH-INNER_PAD-1 leaves a 1-col breathing space against the right border for long-word edge cases"
  - "Layer separation enforced: lib/prompt_safety.py contains ONLY the wrap helper (Camada 1); the anti-jailbreak regex (Camada 4) lives in the external validator, NOT here"

patterns-established:
  - "Small lib helper module shape: stdlib-only, single public function, module docstring documents D-references inline (D6-13/D6-17 cited in prompt_safety; D6-18 in copy_render)"
  - "Test sys.path bootstrap idiom for tests/copy/ — _SKILL_DIR computed from __file__ parents, inserted into sys.path so 'from lib.X import ...' works without packaging"

requirements-completed:
  - REQ-orchestration-prompt-injection
  - REQ-copy-agent

# Metrics
duration: ~4min
completed: 2026-04-30
---

# Phase 6 Plan 03: Prompt-Safety Wrap + ASCII Box Renderer Summary

**Two pure stdlib lib helpers — `wrap_untrusted` (Camada 1 of the 4-layer prompt-injection defense, D6-13) and `render_box` (42-col unicode mockup for copy review, D6-18) — both TDD-built with 16 tests, foundation for Wave 2/3 orchestrator scripts.**

## Performance

- **Duration:** ~4 min
- **Started:** 2026-04-30T14:55:26Z
- **Completed:** 2026-04-30T14:58:50Z
- **Tasks:** 2/2
- **Files modified:** 4 (4 created, 0 modified)

## Accomplishments

- **Camada 1 prompt-injection wrap landed** — `wrap_untrusted("<text>", attr_id="Q12")` returns canonical sentinel and defensively HTML-entity-encodes any embedded `</quote_data>` (wrapper-escape attack mitigation). Validates `attr_id` against `r"Q\d+"` and type-checks `text`.
- **42-col ASCII box renderer landed** — `render_box(headline=..., sub_headline=..., cta_button=..., copy_id=..., formato=..., label=..., score=..., vocab=..., quotes=...)` produces the multi-line block from spec §11.1 with `┌─┐│└─┘` borders, textwrap on long headlines, label/score lines, and the action line `[✓ aprovar] [✗ descartar] [✎ editar]`.
- **16 tests pass** (8 per module): canonical wrap shape, defensive escape, content preservation (D6-17 confine-don't-censure), `attr_id` regex variants, type guard, box width invariant under wrapping, corner chars, side borders, label/score/vocab/quotes substrings, action line, long-headline wrap behaviour.

## Task Commits

Each task was committed atomically (RED → GREEN, no REFACTOR needed):

1. **Task 1 RED: failing tests for `wrap_untrusted`** — `eeac947` (test)
2. **Task 1 GREEN: `lib/prompt_safety.py` implementation** — `e935e5f` (feat)
3. **Task 2 RED: failing tests for `render_box`** — `55bb49e` (test)
4. **Task 2 GREEN: `lib/copy_render.py` implementation** — `404b646` (feat)

_Plan metadata commit follows this SUMMARY._

## Files Created/Modified

- `plugins/nanobanana/skills/generate-ad/lib/prompt_safety.py` (63 lines) — `wrap_untrusted(text, *, attr_id) -> str`. Camada 1 sentinel wrap with HTML-entity-encoding of embedded closing tags. Module-level `_ATTR_ID_RE = re.compile(r"Q\d+")`.
- `plugins/nanobanana/skills/generate-ad/lib/copy_render.py` (115 lines) — `render_box(*, headline, sub_headline, cta_button, copy_id, formato, label, score, vocab, quotes) -> str`. Public constants `BOX_WIDTH=42`, `INNER_WIDTH=40`, `INNER_PAD=3`. Internal `_pad_line` helper.
- `plugins/nanobanana/tests/copy/test_prompt_safety.py` (85 lines) — 8 tests covering canonical wrap, defensive escape, content preservation, attr_id validation (empty, no-digits, letters-in-number, valid Q999), type guard.
- `plugins/nanobanana/tests/copy/test_copy_render.py` (124 lines) — 8 tests covering width invariant, top/bottom corners, side borders, label/score/vocab/quotes substrings, action line, long-headline wrap.

## Verification

```bash
$ /root/projects/marketing/.venv-nanobanana/bin/python -m pytest \
    tests/copy/test_prompt_safety.py tests/copy/test_copy_render.py -x -v
============================== 16 passed in 0.03s ==============================

$ grep -c "BOX_WIDTH" plugins/nanobanana/skills/generate-ad/lib/copy_render.py
2

$ grep -c "untrusted_user_content" plugins/nanobanana/skills/generate-ad/lib/prompt_safety.py
1
```

Sample render (`render_box(headline='HELLO', sub_headline='world', cta_button='click', copy_id='001', ...)`):

```
┌────────────────────────────────────────┐
│   HELLO                                │
│                                        │
│   world                                │
│                                        │
│               [ click ]                │
└────────────────────────────────────────┘
   ↑ COPY_001 · F121 · P1
   ↑ score 0.90 · vocab [x] · quotes [Q1]

   [✓ aprovar]  [✗ descartar]  [✎ editar]
```

## Deviations from Plan

None — plan executed exactly as written. The reference implementation in the plan body matched what was delivered with only minor in-file documentation expansion (extra docstring detail tying each module to its D-reference, no behavioural change).

## TDD Gate Compliance

Both tasks followed RED → GREEN sequence:

| Task | RED commit | RED outcome | GREEN commit | GREEN outcome |
|------|-----------|-------------|--------------|---------------|
| 1 — prompt_safety | `eeac947` | 1 collection error (`ModuleNotFoundError: No module named 'lib.prompt_safety'`) | `e935e5f` | 8 passed |
| 2 — copy_render | `55bb49e` | 1 collection error (`ModuleNotFoundError: No module named 'lib.copy_render'`) | `404b646` | 8 passed |

REFACTOR phase intentionally skipped — code is clean on first GREEN; no duplication or smell to remove.

## Threat Model Compliance

| Threat ID | Disposition | Status |
|-----------|-------------|--------|
| T-06-03-01 (Tampering — wrap escape) | mitigate | Implemented: `text.replace("</quote_data>", "&lt;/quote_data&gt;")` neutralises wrapper-escape attempts. Test `test_wrap_escapes_closing_tag` exercises the attack vector. |
| T-06-03-02 (Spoofing — attr_id) | mitigate | Implemented: `_ATTR_ID_RE.fullmatch(attr_id)` rejects empty, missing-digit, and letters-in-number values. Three negative tests cover the variants. |
| T-06-03-03 (Information disclosure — content unredacted) | accept | Implemented: `test_wrap_preserves_other_content` confirms `<script>...</script>` flows through verbatim — D6-17 confine-don't-censure. Risk acknowledged; propagation contained by Camada 2-4. |

## Out-of-Scope Pre-existing Failures

The following test files in `tests/copy/` are RED-only from sibling plans (06-01, 06-02, 06-04, 06-06...) and are NOT regressions caused by this plan:

- `tests/copy/test_copy_pt_br.py` — needs `lib/copy_pt_br` (plan 06-02 GREEN pending)
- `tests/copy/test_copy_embeddings.py` — needs `lib/copy_embeddings` (plan 06-04 GREEN pending)

Confirmed via `git log` that these test files predate this plan's commits. Per scope boundary: not fixed here.

## Self-Check: PASSED

- `lib/prompt_safety.py` exists (63 lines)
- `lib/copy_render.py` exists (115 lines)
- `tests/copy/test_prompt_safety.py` exists (85 lines, 8 tests)
- `tests/copy/test_copy_render.py` exists (124 lines, 8 tests)
- All 4 commits present in `git log`: `eeac947`, `e935e5f`, `55bb49e`, `404b646`
- Plan suite: 16/16 pass with `filterwarnings=error`
