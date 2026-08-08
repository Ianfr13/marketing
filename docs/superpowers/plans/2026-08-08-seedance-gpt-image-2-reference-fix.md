# Seedance GPT Image 2 Reference Fix Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the image-reference path with GPT Image 2 High/2K paid generation, retain canonical sheets plus explicitly requested detail references, and allow up to eight concurrent image jobs without generating eight outputs per asset.

**Architecture:** `shotlist.py` remains the deterministic source of reference-sheet/detail prompts and runbook steps. Each image step emits exactly one output; a bounded parent scheduler dispatches independent paid image steps to isolated browser workers (maximum eight), while sheets and details retain dependency order. Boards attach the canonical sheet plus only board-selected detail steps, and the existing sequential Seedance 2.5 video path remains unchanged.

**Tech Stack:** Python 3.11, PyYAML, pytest, Patchright sync API, JSON/YAML runbooks, Higgsfield Cinema Studio.

---

## Task 1: Lock the new project schema and prompt contract with failing tests

**Files:**
- Modify: `.agents/skills/seedance-shotlist-director/scripts/test_shotlist.py`
- Modify: `.agents/skills/seedance-shotlist-director/scripts/test_higgsfield_driver.py`

- [ ] **Step 1: Add shotlist red tests for GPT Image 2 and language metadata.**

Add tests that build a minimal project containing:

```yaml
meta:
  title: "Reference test"
  aspect_ratio: "16:9"
  language: pt-BR
  image_concurrency: 8
assets:
  - id: prod_main
    type: product
    desc: "text fallback that must not override the source"
    reference: refs/product.jpg
    references:
      sheet:
        views: ["front identity", "left three-quarter", "right three-quarter", "rear closure"]
      details:
        - id: label_detail
          prompt: "show the label surface and printed details"
boards:
  - id: 1A
    mode: R2V
    uses: [prod_main]
    reference_details:
      prod_main: [label_detail]
    duration: 5
    scene: "The product rests on the table."
    locks: ["one product only"]
```

Assert the new behavior before implementation:

- validation accepts `gpt-image-2`, `language: pt-BR`, and `image_concurrency: 8`;
- the sheet prompt says the attached source is authoritative, all views are the same single product, and does not contain the conflicting fallback `desc`;
- a detail prompt is emitted only for `label_detail` and contains a one-axis preserve instruction;
- the board prompt contains a compact `Images 1...` product role and does not repeat the full `desc`;
- the generated text-language lock says Brazilian Portuguese and preserves source text;
- the runbook uses `model: GPT Image 2`, `quality: high`, `resolution: 2k`, `quantity: 1`, `billing: credits`, and `unlimited: false`.

Add driver red tests for `params_mismatches()` rejecting the old Nano Banana Pro model, for paid image mode requiring Unlimited off, and for a pure scheduler helper never returning more than eight active jobs.

- [ ] **Step 2: Run only the new tests and verify the expected failures.**

Run:

```bash
.agents/skills/seedance-shotlist-director/scripts/.venv/bin/python -m pytest   .agents/skills/seedance-shotlist-director/scripts/test_shotlist.py   .agents/skills/seedance-shotlist-director/scripts/test_higgsfield_driver.py -q
```

Expected: the new tests fail because the current surface, prompt builder, runbook params, paid-mode guard, and scheduler do not exist. Fix test setup errors until the failures are behavior failures.

## Task 2: Add deterministic sheet/detail reference definitions and language locks

**Files:**
- Modify: `.agents/skills/seedance-shotlist-director/scripts/shotlist.py`
- Modify: `.agents/skills/seedance-shotlist-director/scripts/test_shotlist.py`
- Modify: `.agents/skills/seedance-shotlist-director/references/pipeline-spec.md`
- Modify: `.agents/skills/seedance-shotlist-director/SKILL.md`

- [ ] **Step 1: Add constants and pure helpers.**

Define the supported image surface/model and limits:

```python
IMAGE_SURFACE = "gpt-image-2"
IMAGE_MODEL = "GPT Image 2"
IMAGE_QUALITY = "high"
IMAGE_RESOLUTION = "2k"
MAX_IMAGE_CONCURRENCY = 8
REFERENCE_DETAIL_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")
```

Implement pure helpers with deterministic return values:

- `project_language(project) -> str | None` returns normalized `meta.language`;
- `language_lock(project) -> str` maps `pt-BR` to the English control sentence that requires Brazilian Portuguese visible copy, preserves exact reference text, and forbids translation; unknown codes use the code verbatim;
- `sheet_views(asset) -> list[str]` returns explicit `references.sheet.views` or type-specific defaults, never an unordered set;
- `detail_specs(asset) -> list[dict[str, str]]` validates stable detail IDs and prompts;
- `detail_step_id(asset_id, detail_id) -> str` returns one deterministic generated step ID;
- `board_detail_ids(board, asset_id) -> list[str]` reads `reference_details` and rejects unknown IDs during validation;
- `asset_reference_paths(asset_id, include_details) -> list[str]` returns the sheet path followed by selected detail paths.

The sheet is one output file; detail references are separate output files. Do not add a quantity-eight concept to the schema.

- [ ] **Step 2: Extend validation before changing assembly.**

Update `validate_project()` to:

- accept `meta.language` only as a non-empty `str` matching `^[A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,8})*$`;
- default `meta.image_concurrency` to `8`, but fail values outside `1..8`;
- require `references.sheet` for visual assets after applying deterministic defaults;
- validate non-empty sheet view strings and unique detail IDs/prompts;
- reject board detail selections for assets not in `uses` or IDs not defined by that asset;
- allow the `gpt-image-2` surface and reject unsupported surfaces;
- keep source references optional for synthetic assets.

Each new fail path must call the existing structured `log_event()` validator logger.

- [ ] **Step 3: Replace the default style block with a short reference-safe block.**

Change `DEFAULT_STYLE_PREFIX` to concrete, non-contradictory guidance such as:

```text
Photorealistic live-action image with natural, coherent light and grounded materials. Follow attached references exactly; preserve identity, geometry, proportions, colors, materials, markings, and visible text.
```

Remove `8K`, invented 60:30:10 palette, generic pore/acting paragraphs, aspect ratio, duration, and resolution from the default paste text. Keep project `style_prefix` as an explicit override.

- [ ] **Step 4: Make sheet and detail prompts reference-first.**

Refactor `build_master_asset_prompt()` so source-backed visual assets say the provided image is the sole visual authority and request a single canonical sheet with the ordered views from `sheet_views()`. Do not interpolate the full `desc` when `reference` exists. For source-less assets, use `desc` as the text seed.

Add `build_reference_detail_prompt(project, asset, detail)` that attaches the canonical source/sheet by role, applies the detail prompt as one axis only, appends the language lock, and says everything else remains unchanged. Keep all prompt text English; visible copy instructions use `language_lock()`.

- [ ] **Step 5: Slim board prompts around active references.**

Change `board_attachment_rows()` and `build_board_prompt()` so the first attachment for every used visual asset is its sheet and following attachments are only `reference_details` selected by the board. Emit role ranges such as:

```text
Images 1-2 define the same product's geometry, label, and materials. Use them only for product identity; preserve their visible appearance exactly.
```

When a visual asset has an attached sheet/detail, omit its full `desc` from the character/canonical identity sections. Keep only action-critical state and locks. Preserve the existing no-logical-ID and no-redescribe rules.

- [ ] **Step 6: Run the Task 1 tests and the full shotlist suite.**

Run the focused tests first, then:

```bash
.agents/skills/seedance-shotlist-director/scripts/.venv/bin/python -m pytest   .agents/skills/seedance-shotlist-director/scripts/test_shotlist.py -q
```

Expected: all shotlist tests pass, including byte-stability tests.

## Task 3: Emit GPT Image 2 paid runbook steps with sheets and optional details

**Files:**
- Modify: `.agents/skills/seedance-shotlist-director/scripts/shotlist.py`
- Modify: `.agents/skills/seedance-shotlist-director/scripts/test_shotlist.py`
- Modify: `.agents/skills/seedance-shotlist-director/references/pipeline-spec.md`
- Modify: `.agents/skills/seedance-shotlist-director/SKILL.md`

- [ ] **Step 1: Add runbook parameter helpers and failing assertions.**

Make every image `master` and `reference_detail` step emit:

```python
{
    "model": "GPT Image 2",
    "quality": "high",
    "resolution": "2k",
    "quantity": 1,
    "billing": "credits",
    "unlimited": False,
    "aspect_ratio": ar,
}
```

Add a runbook top-level concurrency value:

```json
{"concurrency": {"images": 8, "video": 1}}
```

Keep video params/model unchanged. Add tests that a project with no details still emits its sheet and no detail step; a project with one detail emits exactly one detail step dependent on its sheet; boards attach only their sheet plus selected detail paths.

- [ ] **Step 2: Implement sheet/detail step generation.**

In `build_runbook()`:

- keep `master_<asset_id>` as the canonical sheet step and set `save_as` to `assets/<asset_id>/sheet.png`;
- create `reference_<asset_id>_<detail_id>` steps only for declared details, each depending on its sheet step and using the detail prompt;
- make `check_eligibility` depend on all generated image steps;
- make each board depend on its sheet steps and selected detail steps;
- expand board `attachments` in the same order used by prompt role ranges;
- keep `state` fingerprints sensitive to the new params and attachment paths.

- [ ] **Step 3: Update documentation and example schema.**

Update `pipeline-spec.md` and `SKILL.md` to document GPT Image 2 High/2K paid image steps, mandatory canonical sheets, optional details, quantity one, image concurrency eight, and the distinction between control-prompt English and generated `meta.language` content.

- [ ] **Step 4: Build a deterministic fixture and verify generated artifacts.**

Add a small fixture under the existing test helpers (not a production project) and run:

```bash
.agents/skills/seedance-shotlist-director/scripts/.venv/bin/python   .agents/skills/seedance-shotlist-director/scripts/shotlist.py build   <fixture> -o /tmp/seedance-reference-build
```

Assert via tests that the sheet/detail prompt files, runbook, manifest, and state have stable ordering and no quantity-eight output fields.

## Task 4: Add GPT Image 2 UI controls and paid-mode safety

**Files:**
- Modify: `.agents/skills/seedance-shotlist-director/scripts/higgsfield_driver.py`
- Modify: `.agents/skills/seedance-shotlist-director/scripts/test_higgsfield_driver.py`

- [ ] **Step 1: Add pure driver tests for model, quality, quantity, and billing.**

Add tests for:

- `params_mismatches(..., kind="master")` accepting exact `GPT Image 2`, `High`, `2K`, and quantity `1`;
- rejecting Nano Banana Pro, low/medium quality, and quantity greater than one;
- paid image mode requiring a readable Generate button with a non-zero credit price and Unlimited `aria-checked=false`;
- video mode still requiring Unlimited/free guard behavior;
- the image scheduler's active count never exceeding eight and preserving dependency order.

- [ ] **Step 2: Generalize model and readback matching.**

Replace the hard-coded Nano Banana Pro assertion in `params_mismatches()` with expected `params["model"]`, `quality`, `resolution`, and quantity checks for image steps. Normalize quality labels (`High`, `HIGH`) and quantity numerator (`1/4`, `1/8`) so `quantity: 1` means exactly one output independent of the UI denominator.

Add `IMAGE_SURFACE = "gpt-image-2"` to the driver's allowed surfaces and update error messages/log events to identify the requested model without logging prompts or secrets.

- [ ] **Step 3: Implement `set_image_params()` for GPT Image 2 with rehydrate-safe ordering.**

Select the exact `GPT Image 2` model, then immediately `tag_bar(page)` and reacquire the new Image bar before selecting aspect ratio, `High` quality, `2K` resolution, and quantity numerator `1`. Every picker failure is a hard failure; do not swallow the current `except` branches for aspect, resolution, or quantity. Read back all requested values after the final model/quality/resolution/quantity selection and persist the redacted readback in the step audit state.

Image setup must finish before references are attached. After any control that can rehydrate the bar, repeat the readback and attach/order verification. The final pre-click sequence is: select model and controls → re-tag/re-read → fill prompt → attach references → verify exact reference identity/order and exact params → paid cost/probe guard → click.

- [ ] **Step 4: Split paid and Unlimited guards without assuming an Image switch.**

Create one authoritative `guard_generate_click(page, *, billing, probe, step_id)` used by both `click_generate()` and every retry. For `billing: credits`, require readable Generate text, a visible non-zero credit price, exact model/quality/resolution/quantity readback, and a confirmed paid Image state. Image mode must not require a `[role=switch]` Unlimited control: field evidence only mentions an Unlimited model badge, so fail closed on an unexpected model/billing state instead of waiting for a missing switch. For video, keep the explicit Unlimited switch/free-price guard. When `probe=True`, the final click primitive must return before clicking regardless of billing. Add tests that call the final click path for paid, free, unreadable, and probe states.

- [ ] **Step 5: Run focused driver tests and full driver suite.**

Run:

```bash
.agents/skills/seedance-shotlist-director/scripts/.venv/bin/python -m pytest   .agents/skills/seedance-shotlist-director/scripts/test_higgsfield_driver.py -q
```

Expected: all existing video cost/Unlimited tests remain green and new paid image tests pass.

## Task 5: Implement bounded eight-worker image execution

**Files:**
- Modify: `.agents/skills/seedance-shotlist-director/scripts/higgsfield_driver.py`
- Modify: `.agents/skills/seedance-shotlist-director/scripts/test_higgsfield_driver.py`
- Modify: `.agents/skills/seedance-shotlist-director/scripts/test_shotlist.py`

- [ ] **Step 1: Extract one-image-step execution into a worker-safe function.**

Refactor the current `execute_asset()` flow into a function with this contract:

```python
def run_image_step_worker(
    step: dict[str, Any],
    state_snapshot: dict[str, Any],
    runbook: dict[str, Any],
    *,
    out_dir: str,
    project_root: str | None,
    cookies_path: str | None,
    profile_dir: str | None,
    headless: bool,
) -> dict[str, Any]:
    """Run exactly one GPT Image 2 image job and return terminal result data."""
```

The worker owns its Patchright process/context/page, imports cookies when supplied, performs prompt/reference/settings/readback/cost checks, downloads exactly one file, and returns `{status, step_id, asset_name_in_ui, output_file, note}`. It must not write shared `state.json`.

- [ ] **Step 2: Run project-first phases before any paid worker.**

Keep `project_create` strictly sequential and complete it before scheduling image steps. Persist and validate the project URL/slug, then schedule the image dependency waves: sheets first, selected details second, `check_eligibility` third, and videos last. Add a pristine-state test proving no image worker can become ready before `project_create` is done.

- [ ] **Step 3: Add parent-side bounded scheduling with safe authentication and correlation.**

Implement a pure `ready_image_batches(steps, state, max_in_flight)` helper and a parent scheduler using `ProcessPoolExecutor` (spawn context) with `max_workers=min(configured, 8)`. Only `master` and selected `reference_detail` steps are submitted. A detail waits for its sheet dependency.

Authenticate once in the parent, export read-only storage/cookie state, and create a unique temporary profile/context per worker. Never pass one mutable profile directory or one consumable cookie file to multiple workers. Preflight every worker context before the first paid submit; if isolation cannot be proven, use one worker and log the fallback.

A worker must return a stable submission/card correlation record (`dispatch_id`, step ID, source/media fingerprint, confirmed-click state, terminal state, asset UI identity, output path, timestamps, retryability). The parent marks a paid step `generating` before submit, merges results atomically, and treats any post-click worker loss or ambiguous media mapping as `indeterminate/generating`, never retryable. Do not enable `max_workers > 1` until a live canary proves that completion, picker card, download, and step all share the returned correlation; unit tests must model crossed/out-of-order completions.

Every state/log write uses an opaque dispatch/step reference, `phase`, `billing`, and `confirmed`/`indeterminate` fields. Prompts, cookies, raw URLs, profile paths, and asset bodies never enter logs.

- [ ] **Step 4: Keep video execution sequential and compatible.**

After all image workers finish, run the existing `check_eligibility`/video loop with one page. Ensure `ready_steps()` does not dispatch video work through the image pool and that failed/generating crash-resume state remains recoverable. Record `attachments_applied` and `params_readback` in the per-step audit state after the final rehydrate-safe setup.

- [ ] **Step 5: Test concurrency without browser credits.**

Add deterministic tests using worker stubs that record active count, assert the count never exceeds eight, assert project/sheet/detail dependencies are respected, assert crossed completions cannot attach another step's card, assert a worker result updates one state entry, assert post-click loss becomes non-retryable `generating`, and assert paid-image failure is logged/marked without a silent retry. Run the full two-suite command from Task 1.

## Task 6: Close adversarial reference, security, and audit gaps

**Files:**
- Modify: `.agents/skills/seedance-shotlist-director/scripts/shotlist.py`
- Modify: `.agents/skills/seedance-shotlist-director/scripts/higgsfield_driver.py`
- Modify: `.agents/skills/seedance-shotlist-director/scripts/test_shotlist.py`
- Modify: `.agents/skills/seedance-shotlist-director/scripts/test_higgsfield_driver.py`

- [ ] **Step 1: Make source authority non-bypassable across every visual asset type.**

Apply the source-authority wrapper to character, product, location, prop, and map prompts. An explicit `asset.prompt` may customize the requested view/action but may not remove source preservation, sheet identity, or language locks; reject an override that attempts to replace those invariants. Add parameterized tests for source-backed and source-less assets, including location/prop and an explicit override.

For source-backed board assets, omit the full `desc` everywhere in the assembled prompt, including the canonical consistency block. Keep `desc` only for source-less assets or action-critical state. Apply the same rule to `build_derived_asset_prompt()`: source-backed Figure/Image roles and one-axis CHANGE/PRESERVE instructions must not repeat conflicting master descriptions or trait blocks. Add regressions with deliberately contradictory source-backed `desc` values and assert neither board nor detail/derived prompts repeat them. Add a golden assertion that the default prompt contains no `8K`, `2K`, `720p`, duration, or other UI-output claim; model, quality, resolution, and duration are read back from UI params only.

- [ ] **Step 2: Make sheets identity-safe and details truly opt-in.**

Use the field-verified three-view character sheet (front/45-degree/90-degree) as the default; put extra profiles, face close-ups, or action-specific views in separate detail jobs. Require the sheet prompt to say all panels depict the same single subject and never include labels/text unless the project explicitly supplies the localized copy.

Build detail steps only from the union of board-selected `reference_details`, unless an explicit `prewarm_details: true` flag is present. Detail steps attach the exact canonical sheet path and save to a unique path such as `assets/<asset_id>/details/<detail_id>.png`.

- [ ] **Step 3: Fail closed on attachment identity and rehydrate ordering.**

Remove basename fallback aliases from `resolve_attachments()`; resolve generated references only by exact runbook path/step mapping. `observed_chip_order_ok()` must reject anonymous `Image 1..N` labels unless each chip has a verified source/UUID mapping captured after attach. Add tests for two same-basename paths, swapped references, missing mapping, and successful UUID mapping.

Persist `attachments_applied` (opaque card IDs/source fingerprints) and `params_readback` in state before Generate. Reapply and verify attachments after every rehydrating model/billing change and immediately before the final click; any swallowed setting/attachment error is a hard failure.

- [ ] **Step 4: Secure remote reference handling or make it local-only.**

Prefer local `reference` paths. If HTTP references remain supported, require HTTPS, reject loopback/private/link-local destinations after DNS resolution and every redirect, enforce image MIME/signature and size limits, and add tests for private-IP, redirect, non-image, and oversized responses. Never log raw URLs, cookies, profiles, or reference bodies.

- [ ] **Step 5: Complete language-specific behavior and durable audit state.**

Route dialogue language/accent/delivery through `meta.language`; keep the existing Brazilian Portuguese speech-rate bands only for `pt-BR`, and fail validation for unsupported spoken-language configurations without explicit rate/delivery metadata. Add `pt-BR`, non-pt-BR, and non-dialogue tests. Persist model, quality, resolution, quantity, billing, `params_readback`, `attachments_applied`, dispatch ID, and confirmed/indeterminate state in each image/video step audit record.

- [ ] **Step 6: Run the adversarial regression suite before browser work.**

Run all unit tests plus focused security and mapping tests. Do not proceed to a paid browser canary if any mapping, probe, billing, or idempotency test fails.

## Task 7: Validate prompts and the no-credit browser path

**Files:**
- Modify: `.agents/skills/seedance-shotlist-director/scripts/test_shotlist.py`
- Modify: `.agents/skills/seedance-shotlist-director/scripts/test_higgsfield_driver.py`
- Generated locally only: `out/` (do not commit)

- [ ] **Step 1: Run all unit tests and inspect the diff.**

```bash
.agents/skills/seedance-shotlist-director/scripts/.venv/bin/python -m pytest   .agents/skills/seedance-shotlist-director/scripts/test_shotlist.py   .agents/skills/seedance-shotlist-director/scripts/test_higgsfield_driver.py -q

git diff --check
git status --short
```

- [ ] **Step 2: Build the example with probe-safe output.**

Run validation/build against the updated example project, then run the Higgsfield driver with `--probe`. Confirm the probe stops before Generate, never spends GPT Image 2 credits, and records the intended model/quality/resolution/paid readback in structured logs.

- [ ] **Step 3: Review requirements line by line.**

Verify: all image steps use GPT Image 2; High/2K are UI params; Unlimited is off for images; quantity is one; concurrency is capped at eight; sheets are present; details are opt-in; boards use only relevant references; reference text is not redundantly repeated; language locks follow `meta.language`; video remains Seedance 2.5 and sequential.

- [ ] **Step 4: Commit the implementation.**

```bash
git add .agents/skills/seedance-shotlist-director/scripts/shotlist.py   .agents/skills/seedance-shotlist-director/scripts/higgsfield_driver.py   .agents/skills/seedance-shotlist-director/scripts/test_shotlist.py   .agents/skills/seedance-shotlist-director/scripts/test_higgsfield_driver.py   .agents/skills/seedance-shotlist-director/references/pipeline-spec.md   .agents/skills/seedance-shotlist-director/SKILL.md
git commit -m "feat: use GPT Image 2 reference sheets"
```
