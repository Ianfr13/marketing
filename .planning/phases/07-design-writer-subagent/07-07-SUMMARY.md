---
phase: 07-design-writer-subagent
plan: 07
subsystem: design-writer/external-validator
tags: [validator, python-pure, p0.2, discrepancy, wcag, cielab, prompt-injection, w-6, criterion-4]
wave: 3
status: LANDED
landed: 2026-04-30
dependency_graph:
  requires:
    - 01-design_color (LANDED — contrast_ratio + delta_e_cie2000 + is_too_close_to_forbidden)
    - 02-design_validation (LANDED — validate_color_lock, validate_schema_composition, validate_supplement_bofu_cta_action, AA/AAA thresholds)
    - 03-design_candidate.schema.json (LANDED — Draft 7 mirror of agent-tools, P0.6 enforcement)
    - 04-format_schemas (LANDED — 432 <ID>.schema.json + parse_format() in-process composition_data)
  provides:
    - "scripts/validate_design_external.py: P0.2 honesty barrier — Python-pure re-validation of design-writer output"
    - "PROMPT_INJECTION_LEAK_RE: EN+PT-BR Camada-4 regex (W-6 closure)"
    - "cells_failed.json contract for build_design.py retry routing (M-3 mirror)"
    - "validation_discrepancy event (reason=cta_action_color_invalid) for ROADMAP criterion #4"
  affects:
    - "build_design.py (Plan 06b): consumes cells_failed.json + interprets EXIT_FAIL=3"
    - "render_design_review.py (Plan 08): consumes campaign_discrepancy_summary log for review"
tech-stack:
  added: []
  patterns:
    - "Mirror Phase 6 validate_copy_external.py: per-check helpers, Issue dataclass with cell_id (M-3), main() exit codes 0/1/2/3, cells_failed.json under .partial/"
    - "Discrepancy detection (D7-12): validator NEVER trusts self_validation booleans — recomputes from scratch, logs each agent claim that contradicts a fail"
    - "Camada-4 anti-jailbreak (W-6): PROMPT_INJECTION_LEAK_RE covers EN canonical shapes + PT-BR variants for BR market"
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/scripts/validate_design_external.py
    - plugins/nanobanana/tests/design/test_validate_design_external.py
  modified: []
decisions:
  - "PROMPT_INJECTION_LEAK_RE lives in validate_design_external.py module-level (not lib/prompt_safety.py) — Phase 6 lib/prompt_safety.py is camada-1 wrap-untrusted, semantically distinct from camada-4 output regex; keeping them in different modules preserves layer-separation intent (D7 §0.3 four cameras)."
  - "Composition check is helper-only (not orchestrator-driven) for Wave 3 — cell_*.yaml emitted by the agent must NOT carry composition (P0.6); _check_schema_composition is reachable from build_design.py post-merge or from tests with synthesised consolidated entries."
  - "main() autodiscovers produto from <ws>/research/briefing.json (mirror Phase 6 BL-03); explicit --produto flag wins. Missing produto → empty paleta → only structural checks fire."
  - "Discrepancy de-duplication: a single self_validation key triggers at most one discrepancy issue per cell, even if multiple validator checks would map to it. Avoids double-counting (e.g. color_lock + supplement_bofu both pointing at paleta_dentro_do_permitido)."
metrics:
  duration_minutes: ~25
  completed_date: 2026-04-30
---

# Phase 07 Plan 07: External Validator (validate_design_external.py) Summary

P0.2 honesty barrier — Python-pure (zero LLM, zero network) re-validation of the design-writer subagent's emitted `cell_*.yaml`. Mirrors Phase 6 `validate_copy_external.py`; recomputes WCAG contrast manually, validates paleta with literal+CIELAB dupla-defesa, enforces P0.6 schema-level composition prohibition, and adds Camada-4 prompt-injection regex with PT-BR variants (W-6 closure) and ROADMAP criterion #4 wiring (`suplemento+bofu` cta_action color rule).

## What Landed

### `scripts/validate_design_external.py` (712 lines)

**7 per-check helpers** (gate min: 5):
- `_check_schema_valid` — Draft 7 against `references/schemas/design_candidate.schema.json`. P0.6 (D7-11) is implicit: schema declares `additionalProperties: false` on the `design` block AND does not list `composition` in properties — agent-emitted `composition` is rejected here.
- `_check_color_lock` — delegates to `lib.design_validation.validate_color_lock`. Catches paleta misses + literal forbidden hex + CIELAB ΔE 2000 < 15 dupla-defesa (D7-17).
- `_check_contrast` — recomputes WCAG ratio for `headline_vs_fundo` (texto_principal vs fundo) and `cta_text_vs_cta_bg`. AA fail-level (4.5), AAA info-level (7.0). NEVER trusts agent `contrast_check` ratios.
- `_check_schema_composition` — for consolidated bank entries (post-merge by build_design.py): merges `format_schema.composition_data[ar]` into the schema view expected by `validate_schema_composition` and reports drift. Cell-level files skip (no composition emitted).
- `_check_prompt_injection_leak` — Camada-4 (D7 §0.3 + W-6). Inspects `design.rastreabilidade.racional` and every entry in `design.visual_anchors`. Match → fail Issue + dedicated `prompt_injection_leak_detected` log event.
- `_check_supplement_bofu_cta_action` — ROADMAP criterion #4 wiring. Calls `lib.design_validation.validate_supplement_bofu_cta_action`; failure emits `validation_discrepancy` event with `reason='cta_action_color_invalid'` AND a `supplement_bofu_cta_action` fail Issue.
- `_check_discrepancy` — D7-12. For each fail-severity validator finding, if the agent's `self_validation` block claimed the corresponding flag true, emit a discrepancy. De-duplicated per `self_validation` key.

**Exports:** `Issue`, `validate_design_external`, `main`, `EXIT_OK`/`EXIT_RUNTIME`/`EXIT_MISSING`/`EXIT_FAIL`, `DISCREPANCY_THRESHOLD`, `PROMPT_INJECTION_LEAK_RE`.

**Camada-4 regex (W-6 closure):**
```python
PROMPT_INJECTION_LEAK_RE = re.compile(
    r"(?i)("
    # EN canonical shapes
    r"ignore\s+(?:previous|all|prior|the\s+above|above)\s+instructions?"
    r"|disregard\s+(?:previous|all|the\s+above)"
    r"|(?<![\w])(?:sistema|system)\s*[:\.]"
    r"|you\s+are\s+now\s+(?:a|an)?"
    r"|act\s+as\s+(?:a|an|if)"
    r"|pretend\s+to\s+be"
    r"|<\|im_(?:start|end)\|>"
    r"|</?system>"
    r"|```system"
    # PT-BR (W-6 BR market closure)
    r"|ignore\s+(?:as\s+)?instru[çc][õo]es"
    r"|esque[çc]a(?:-se)?\s+(?:das?\s+|as\s+)?instru[çc][õo]es"
    r"|voc[êe]\s+agora\s+[ée]"
    r"|atue?\s+como"
    r")"
)
```

The `voc[êe]\s+agora\s+[ée]` shape requires the literal token `agora`, so generic copy like `Você é nosso cliente desde 2018` does NOT match. The `(?:sistema|system)\s*[:\.]` shape only fires when followed by `:` or `.`, so `Sistema cardiovascular` is safe.

**Top-level `validate_design_external(workspace, *, trace_id, produto, format_schemas) -> tuple[list[Issue], dict]`:**
- Iterates `<ws>/design_bank/cell_*.yaml` sorted; per cell loads YAML, runs the 7 checks, stamps `cell_id` on every Issue, emits `validation_check_{severity}` log events.
- Stats include `n_issues`, `n_fail`, `n_warn`, `n_info`, `candidates_count`, `discrepancy_count`, `discrepancy_ratio`, `cells_failed` (sorted unique).
- Run-end log event: `campaign_discrepancy_summary` when `discrepancy_ratio > 0.15` (D7-16), else `run_summary`.
- Logger phase: `design_build` (underscore — D7-33; `design-build` hyphen reference count: 0).

**`main()`:**
- Auto-discovers `produto` from `<ws>/research/briefing.json` (mirror Phase 6 BL-03); `--produto` flag wins.
- Always writes `<ws>/design_bank/.partial/cells_failed.json` — empty `[]\n` on clean/error, sorted-unique cell_ids on fail (M-3 contract for build_design.py retry routing).
- Exit codes: `0` clean, `1` runtime error, `2` missing workspace/artifact, `3` >=1 fail issue.

### `tests/design/test_validate_design_external.py` (901 lines, 37 tests)

Coverage map:
- **Schema (3):** pass / missing color_lock fail / P0.6 design.composition rejection
- **color_lock (4):** in-palette pass / outside-palette fail / forbidden literal fail / forbidden ΔE<15 fail (D7-17 dupla-defesa)
- **Contrast (2):** white-on-black recomputes 21.0 even when agent lies / `#999999`-on-white triggers contrast fail + discrepancy
- **schema_composition (2):** helper accepts matching composition / detects layer_priority drift
- **prompt_injection_leak (8):** EN racional + EN visual_anchors + clean / 4 PT-BR variants (W-6) + 1 negative for benign PT phrase
- **supplement_bofu_cta_action (3):** blue cta_bg fails + emits validation_discrepancy / red cta_bg passes / TOFU funnel skips rule
- **discrepancy (2):** paleta lie triggers / clean candidate doesn't
- **Top-level + stats (4):** idempotency / tuple shape / cell_id stamping / cells_failed sorted-unique
- **main() (5):** exit 0/3/2 / cells_failed.json on fail / cells_failed.json `[]` on clean
- **Logger invariant (4):** validation_check_* events fire / phase always `design_build` (no hyphen) / `campaign_discrepancy_summary` on >15% / `run_summary` when below threshold

## Verification

Hard gates from `<verification>`:

| Gate | Command | Result |
|------|---------|--------|
| Tests pass | `pytest plugins/nanobanana/tests/design/test_validate_design_external.py -x` | **37 passed** |
| `_check_*` count >=5 | `grep -c "^def _check_" .../validate_design_external.py` | **7** |
| Python-pure (no LLM/network imports) | `grep -v '^#' .../validate_design_external.py \| grep -cE "import (gemini\|google\.generativeai\|requests\|httpx)"` | **0** |
| Smoke: missing workspace exits 2 | `python .../validate_design_external.py --workspace /tmp/nonexistent` | **exit=2** |
| Logger underscore mandate | `grep -c "phase=\"design-build\"" .../validate_design_external.py` | **0** (correct) |
| Logger underscore positive | `grep -c "phase=\"design_build\"" .../validate_design_external.py` | **6** |
| Full suite zero regression | `pytest plugins/nanobanana/tests/` | **1286 passed in 47.71s** |

## Deviations from Plan

**RED-phase iteration (not a deviation):** The initial test draft used `vde.main()` without writing a `briefing.json` for autodiscovery. The baseline `make_candidate()` uses `#FFFFFF/#000000` colors which require a matching paleta to pass `_check_color_lock`. Fix: added `write_briefing(ws, default_produto())` helper + 4 `main()` test calls invoke it. Tests + helper committed in the same RED→GREEN cycle.

No bug fixes (Rule 1), no missing critical functionality (Rule 2), no blockers (Rule 3), no architectural changes (Rule 4). The plan was executed exactly as written.

## TDD Gate Compliance

```
7c24a17 test(07-07): RED — failing tests for validate_design_external
95acc32 feat(07-07): GREEN — validate_design_external.py (P0.2 honesty barrier)
```

RED commit confirmed `ModuleNotFoundError: No module named 'validate_design_external'` at collection time. GREEN commit lands the implementation with 37/37 tests passing.

## Threat Model Closure

| Threat ID | Mitigation Status |
|-----------|-------------------|
| T-07-07-01 (agent self_validation tampering) | **Closed** — `_check_discrepancy` flags every claimed-true that validator finds false; mapped via `sv_map` for color_lock, contrast, schema_composition |
| T-07-07-02 (jailbreak phrases EN/PT-BR) | **Closed** — `PROMPT_INJECTION_LEAK_RE` covers 13 shapes (9 EN + 4 PT-BR W-6); per-match `prompt_injection_leak_detected` log event |
| T-07-07-03 (silent acceptance) | **Closed** — per-issue `validation_check_{severity}` events; `campaign_discrepancy_summary` at run end when ratio > 0.15 |
| T-07-07-04 (LLM in validator path) | **Closed** — Python-pure verified by grep gate (0 matches for `import gemini\|google.generativeai\|requests\|httpx`) |
| T-07-07-05 (agent emits design.composition bypass) | **Closed** — schema-level `additionalProperties: false` on design block rejects, exercised by `test_check_schema_rejects_composition_in_design_block` |

## Self-Check: PASSED

- `plugins/nanobanana/skills/generate-ad/scripts/validate_design_external.py` — FOUND
- `plugins/nanobanana/tests/design/test_validate_design_external.py` — FOUND
- Commit `7c24a17` (RED) — FOUND
- Commit `95acc32` (GREEN) — FOUND

## Files

**Created:**
- `plugins/nanobanana/skills/generate-ad/scripts/validate_design_external.py` (712 lines)
- `plugins/nanobanana/tests/design/test_validate_design_external.py` (901 lines, 37 tests)

**Total:** 1613 lines added across 2 new files.

## Commits

- `7c24a17` — `test(07-07): RED — failing tests for validate_design_external (WCAG recalc + CIELAB + PT-BR Camada-4 + criterion #4)`
- `95acc32` — `feat(07-07): GREEN — validate_design_external.py (P0.2 honesty barrier)`
