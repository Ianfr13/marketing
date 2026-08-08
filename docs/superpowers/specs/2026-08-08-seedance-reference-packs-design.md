# Seedance Reference Sheets with GPT Image 2 — Design

## Goal

Make the Seedance/Higgsfield pipeline reference-first: generate every image reference with GPT Image 2 at high quality and 2K, keep canonical sheets in the chain, add detail references only when needed, and allow up to eight paid image jobs in flight without making eight outputs for one asset.

## Scope

This phase covers the image-reference layer, prompt assembly, language contract, and deterministic browser runbook/driver support. Seedance 2.5 remains the video model. Audio/accent quality and video upscaling are follow-up work.

## Decisions

- **GPT Image 2 for all image-generation steps**: masters/sheets, explicit detail references, and derived image edits.
- Image params: `quality: high`, `resolution: 2K`, one output per job, paid mode with Unlimited explicitly off.
- **Concurrency is eight jobs**, not quantity eight. The scheduler may have at most eight image-generation jobs in flight. Each job produces one separate image and one UI asset.
- **Sheets remain part of the pipeline**. Every visual asset that needs multiple views gets a canonical sheet first; detail images are added only when a board or asset definition requires them. A sheet is one generated image containing clearly marked views of the same single asset, not eight candidate outputs.
- The supplied source reference is the visual authority. GPT Image 2 may add coverage/viewpoints but may not redesign identity, geometry, colors, materials, markings, or visible text.
- Board prompts attach the canonical sheet plus only the detail references declared for that board. They use compact role/range language and do not repeat full visual descriptions already present in the references.
- `meta.language` controls newly generated visible text and spoken content. For `pt-BR`, labels, signs, captions, and dialogue are Brazilian Portuguese; exact text already present in a reference is preserved. Control prompts stay English because the Seedance skill requires English prompts.

## Reference schema

Keep the existing source field and add a first-class reference definition to each visual asset:

```yaml
assets:
  - id: prod_main
    type: product
    desc: "only used when no source reference exists"
    reference: refs/product.jpg
    references:
      sheet:
        views:
          - "front identity view"
          - "left three-quarter view"
          - "right three-quarter view"
          - "rear and closure view"
      details:
        - id: label-detail
          prompt: "tight label/material detail; preserve the same product"
```

`references.sheet` is required by the builder for visual assets; when `views` is omitted, deterministic type-specific sheet views are used. `references.details` is optional and produces one separate GPT Image 2 job per detail. Board-level `reference_details` selects which detail IDs are attached; no unneeded detail job is generated.

The existing `reference` path remains the source upload for the sheet job. With no source path, `desc` is the text seed for the sheet. Explicit `prompt` overrides remain supported but are validated as the caller's responsibility.

## Reference sheet prompts

The builder emits compact, natural English prompts. A source-backed sheet says the attached source is the sole visual authority and that all panels depict the same one asset. The sheet prompt contains the requested view list and only the invariants needed to prevent reinterpretation. It does not repeat a potentially conflicting full description.

Type defaults:

- character: front, left/right three-quarter, left/right profile, face detail, full-body/wardrobe, action-critical detail;
- product/prop: front identity, left/right three-quarter, left/right side, rear, top/closure, material/label detail;
- location: canonical wide, reverse, left/right landmark views, entry/exit geometry, action area, lighting landmark;
- map/other: only explicit user views, otherwise a single canonical view without invented detail.

Detail prompts edit or inspect the canonical sheet/source for one axis only and preserve everything else. They never become a replacement for the sheet.

## Board prompt behavior

For every attached reference the prompt declares role, preservation, and exclusion in one short sentence. Example: `Images 1–2 define the same product's geometry and label; preserve their visible appearance exactly and use them only as product references.`

With a reference attached, the builder omits the asset's full `desc` from board prompts. It retains only action-critical state (for example, which hand holds the object) and uses the image as authority. With no reference, textual `desc` is retained. Derived start-frame prompts obey the no-redescribe rule from `director-checklists.md`.

The default style prefix is reduced to concrete photorealistic/live-action guidance. It no longer claims `8K`, repeats generic skin/camera/physics adjectives, or puts duration/aspect/resolution in the paste block. UI controls own those settings.

## Runbook/state data flow

1. `shotlist.py` validates `meta.language`, sheet definitions, detail IDs, board detail selections, and the eight-job concurrency limit.
2. It emits one `master_<asset>` sheet step per visual asset and one detail step per selected/declared detail. Every image step has GPT Image 2, high, 2K, quantity one, paid billing.
3. The driver runs image steps through a bounded worker scheduler (`max_in_flight=8`). Each worker owns an isolated browser page/context and imports the authenticated cookie/profile state; no worker shares mutable state or writes `state.json` directly. If isolation is unavailable, it falls back to one worker and logs the reason.
4. The parent scheduler atomically records each step's single `asset_name_in_ui` and `output_file` after the worker confirms the job. No list-of-eight output state is created.
5. Board attachment resolution maps sheet/detail output paths to their recorded UI names in declared order and verifies the full chip order before each video job.
6. Video jobs remain on the existing sequential path and model/settings. The concurrency setting applies only to paid GPT Image 2 image jobs.

## Language contract

`meta.language` is an IETF-like code (`pt-BR`, `en-US`, etc.). The builder maps it to a human-readable content-language lock. The lock is included in image prompts whenever generated visible copy could exist and in dialogue boards. For `pt-BR`, it explicitly says: preserve Portuguese text from references; write any new visible copy and speech in Brazilian Portuguese; do not translate to European Portuguese or another language.

## Validation and compatibility

- Add `gpt-image-2` as the supported image surface/model and keep old state/runbooks readable for inspection only.
- Reject sheet/detail IDs that collide or are not deterministic; reject detail selections that do not exist.
- Reject quantity values other than one for image steps; reject concurrency outside 1–8.
- Keep byte-stable ordering and existing single-file source references.
- Add tests for source authority, sheet presence, optional details, no redundant descriptions, language locks, GPT Image 2 params, paid-mode checks, scheduler cap, state updates, attachment expansion/order, and deterministic rebuilds.

## Out of scope

- Changing Seedance 2.5 video model or video resolution.
- Generating eight outputs per asset or automatic candidate ranking.
- Audio post-production, voice cloning, or final accent repair.
- Automatic visual quality scoring beyond deterministic technical checks.

## Adversarial gates added before implementation

- Paid image generation uses one final, policy-aware click guard. It accepts a paid credit price only for an explicit `billing: credits` step, refuses unreadable/free/unknown states, and always stops before clicking in probe mode. Image mode is not assumed to expose an Unlimited switch; video mode keeps its field-verified switch guard.
- UI controls are selected and read back after every model/bar rehydration. References are attached only after the final model/quality/resolution/quantity state is stable, then attachment identity/order and params are verified again immediately before Generate. Picker labels such as `Image 1` are not proof of identity without a UUID/source mapping.
- Project creation is a strict prerequisite. Image workers start only after a valid project URL is persisted. Concurrency above one is enabled only after a field-verified canary proves isolated authentication contexts, job/card/download correlation, and crash-safe idempotency; otherwise the driver falls back to one worker and logs the reason.
- Selected detail references are the union of board requests; unselected details are not paid/generated unless an explicit prewarm flag is set. Exact paths, not basenames, identify sheet/detail outputs. State persists params readback, attachment mapping, dispatch ID, and confirmed/indeterminate status.
- Source-authority and no-redundant-description rules apply to every visual asset type, derived/edit prompt, and explicit prompt override. Character sheets default to three views; extra angles are separate details. Remote references are local-only by default or pass SSRF/MIME/redirect validation.
- Dialogue language and rate validation follow `meta.language`; Brazilian Portuguese is emitted only for `pt-BR`, while unsupported spoken-language configurations fail until explicit delivery/rate data exists.
