# Phase 9.5 — Acceptance Smoke Run-Book

**Status:** awaiting operator (brand asset precondition not met as of 2026-05-08).

This runbook documents the live acceptance smoke that exercises the full
9.1-9.4 stack against the Nano Banana Pro provider. Plan 09.5-01 already
shipped the offline composition smoke (passing 12 tests in
`tests/test_phase_9_acceptance_offline.py`). The live re-run below is the
human-gated next step.

## Precondition (operator action required)

1. Place the real product photograph at:

   ```
   brand/omega-3/pote-frente.png
   ```

   - 1024×1024 minimum, square aspect ratio
   - Plain or transparent background preferred
   - File size < 4 MB
   - Format PNG (JPG also accepted)

2. Confirm `GEMINI_API_KEY` is exported (Nano Banana Pro auth):
   ```bash
   echo "$GEMINI_API_KEY" | wc -c    # > 30
   ```

## Update briefing.json

Edit `workspace/2026-05-08/omega-3-v2/briefing.json` (or copy from Phase 9
baseline `workspace/2026-05-07/omega-3/briefing.json` and bump the date).
Add the reference field under `produto`:

```json
{
  "produto": {
    "nome": "Ômega-3 Douravita",
    "categoria": "suplemento",
    "marca": "Douravita",
    "foto_referencia": "brand/omega-3/pote-frente.png",
    "...": "..."
  }
}
```

## Execute the smoke

```bash
# From project root
source .venv-nanobanana/bin/activate

cd plugins/nanobanana/skills/generate-ad

# 1. Iniciar (may reuse research from Phase 9 if --reuse-research is honored)
python scripts/iniciar.py \
  --slug omega-3-v2 \
  --hooks pas,before-after,social-proof,us-vs-them,curiosity-gap \
  --formatos-familia __router__ \
  --placements ig_feed,ig_stories,ig_reels,fb_feed

# 2. Build copy + design banks (depend on 9.1 router + 9.4 visual_concept)
python scripts/build_copy.py --workspace workspace/2026-05-08/omega-3-v2
python scripts/build_design.py --workspace workspace/2026-05-08/omega-3-v2

# 3. Build prompts (writes refs.json sidecars per Phase 9.2)
python scripts/build_prompts.py \
  --context workspace/2026-05-08/omega-3-v2/context.yaml \
  --workspace workspace/2026-05-08/omega-3-v2

# 4. Run tasks against Nano Banana Pro (live — costs money)
python scripts/run_tasks.py \
  --workspace workspace/2026-05-08/omega-3-v2 \
  --provider nano-banana-pro \
  --max-cost-usd 5.00
```

The hard cost ceiling is enforced by `lib/external_guard.py`. Any breach
trips the circuit breaker and aborts before the 21st generation.

## Acceptance auto-checks

After the run completes, inspect:

```bash
# Distribution of resolved formats — must show ≥4 distinct
grep -h "format_router_resolved" \
  workspace/2026-05-08/omega-3-v2/.log/foundation.jsonl \
  | jq -r '.resolved_format' | sort -u | wc -l   # expect ≥4

# Pipeline_state per cell — all must be image_validated
jq -r '.celulas[].status' \
  workspace/2026-05-08/omega-3-v2/pipeline_state.json | sort -u
# expected: image_validated only

# OCR-grep label legibility (requires tesseract)
for f in workspace/2026-05-08/omega-3-v2/output/*.png; do
  tesseract "$f" - 2>/dev/null | grep -iE "(omega|douravita)" \
    && echo "OK: $f" || echo "MISS: $f"
done
# expect ≥18/20 OK
```

## Acceptance human review

Place 4-up grids of 5 hooks side-by-side, baseline (Phase 9
`workspace/2026-05-07/omega-3/output/`) vs new run. Operator confirms:

- PAS image dramatizes a problem (not a price-drop card)
- before-after image shows split visual
- social-proof image shows testimonial / customer
- us-vs-them image shows comparison framing
- curiosity-gap image shows question/teaser hook
- Product label is legible "ÔMEGA-3 DOURAVITA"
- Premium palette reads on testimonial / before-after / social-proof
- Urgency palette reads on PAS / curiosity-gap

If the visual diff confirms 9.1-9.4 worked, write
`workspace/2026-05-08/omega-3-v2/campaign-report.md` and update
`.planning/ROADMAP.md` row 9.5 to `Complete`.

## Failure escalation

| Symptom | Likely cause | Action |
|---|---|---|
| All 20 PNGs still F121 | router sentinel `__router__` not threaded into iniciar CLI | check `scripts/iniciar.py` for `--formatos-familia` argument plumbing |
| Reference image not respected | `generate.py` doesn't parse `--reference-image` flag | Phase 9.2 deferred this; check Wavespeed/Nano Banana SDK image_input contract |
| Palette wrong on testimonial | copy_entry["hook"] not set or set to wrong value | inspect `workspace/.../copy_bank.yaml` cell hook field |
| HERO_SCENE empty / raw | design_bank cell missing `visual_concept.scene_description` | Phase 9.4 plan 09.4-04 deferred — agent prompt rewrite needed; for smoke, hand-curate visual_concept on 5 cells |
| Cost overrun | external_guard misconfig | `--max-cost-usd 5.00` mandatory; check guard logs |

## Notes

- Phase 9.4 plans 02/03/04 are deferred — auto-gen briefs, 432-template
  migration, design-writer agent rewrite. The smoke may surface their
  necessity (e.g. HERO_SCENE empty issue above). At minimum, hand-curate
  5 design_bank cells with `visual_concept.scene_description` to unblock
  this smoke.
- Total live cost cap: $5. Phase 9 baseline was $3.92 for 20 PNGs.
