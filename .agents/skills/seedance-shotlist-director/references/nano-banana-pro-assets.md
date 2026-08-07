# Nano Banana Pro — Production Asset Hierarchy (masters → derived) for AI Video

Sourced reference for a deterministic asset-generation script. Labels: `official` = Google docs, `platform` = WaveSpeed/fal model pages, `community` = guides/threads. Researched 2026-08-07.

## TL;DR

- **Nano Banana Pro = `gemini-3-pro-image`** (Gemini API). Marketed as "Gemini 3 Pro Image"; AI Studio preview id `gemini-3-pro-image-preview`. [official: https://ai.google.dev/gemini-api/docs/image-generation]
- Model family (official): Nano Banana Pro (`gemini-3-pro-image`, premium), Nano Banana 2 (`gemini-3.1-flash-image`, current workhorse), Nano Banana 2 Lite (`gemini-3.1-flash-lite-image`), legacy Nano Banana (`gemini-2.5-flash-image`).
- **Up to 14 reference images total** on Gemini 3 image models. Pro's budget within those 14: **up to 6 object images (high fidelity) + up to 5 character-consistency images + up to 3 style refs**. [official]
- Output: **1K / 2K / 4K** (`image_size`, uppercase K required on Gemini API; lowercase `1k/2k/4k` on WaveSpeed), ~10 aspect ratios incl. 21:9…9:16. [official + platform]
- **No seed / temperature / determinism control** is exposed for this model on Gemini API, WaveSpeed, or fal schemas → determinism comes from the asset hierarchy: generate a master once, then derive every scene asset FROM the master via the edit endpoint with verbatim-reused descriptor tokens.
- **WaveSpeed**: `google/nano-banana-pro/text-to-image` and `google/nano-banana-pro/edit` (edit takes 1–14 `images`). $0.14/image at 1k/2k, $0.24 at 4k. Cheap fallback `google/nano-banana/edit` $0.038 (1–10 images). [platform]
- Master assets → generate with Pro at 2K (character sheet, product sheet, location plate). Derived per-scene assets → edit endpoint with the master as image 1; cheap iterations can run on regular Nano Banana, final frames on Pro.

## 1. Prompt structure (official guidance)

From Google's prompting guide [official: https://ai.google.dev/gemini-api/docs/image-generation]:

- **Describe the scene, don't list keywords** — narrative sentences; be hyper-specific ("ornate elven plate armor, etched with silver leaf patterns" not "fantasy armor").
- **State intent/purpose** ("Create a logo for a high-end, minimalist skincare brand").
- **Step-by-step for complex scenes** ("First, create a background… Then, in the foreground… Finally, place…").
- **Semantic negative prompts**: describe the positive state ("an empty, deserted street") instead of "no cars".
- **Camera language**: `wide-angle shot`, `macro shot`, `low-angle perspective`, lens type, lighting setup.
- **Iterate conversationally**: "Keep everything the same, but change the character's expression to be more serious."
- Editing template (official): `Using the provided image of [subject], please [add/remove/modify] [element]. Ensure the change is [how it should integrate].`
- Inpainting template (official): `Using the provided image, change only the [specific element] to [new element]. Keep everything else in the image exactly the same, preserving the original style, lighting, and composition.`
- Multi-image composition (official example, dress + model): "Create a professional e-commerce fashion photo. Take the blue floral dress from the first image and let the woman from the second image wear it… lighting and shadows adjusted to match the outdoor environment."
- Detail preservation (official): `Using the provided images, place [element from image 2] onto [element from image 1]. Ensure that the features of [element from image 1] remain completely unchanged.`

Reference-image budget per model [official, same page, section "Use up to 14 reference images"]:

| | 3.1 Flash Lite | 3.1 Flash (NB2) | **3 Pro (NB Pro)** |
|---|---|---|---|
| Object images (high fidelity) | up to 14 | up to 10 | **up to 6** |
| Character-consistency images | N/A | up to 4 | **up to 5** |
| Style reference images | N/A | N/A | **up to 3** |

So "14 images / 5 people" is confirmed: 14 = total mix; 5 = character slots on Pro (6+5+3=14).

## 2. Master assets — copy-ready templates

Generate ONCE per production, at 2K, neutral conditions, then freeze the file. Community standard for refs the model will consume later: sharp, ~1024px+, even frontal lighting, no glasses/bangs/hands over the face [community: prompting.systems].

**A. Master character sheet** (single identity, multi-view; front + 45° + 90° in ONE image is the recommended anchor [community: prompting.systems]):

```
Character reference sheet of [NAME_TOKEN]: [age]-year-old [gender], [exact eye
descriptor], [exact identifying mark], [exact hair descriptor], neutral
expression, wearing [BASE_OUTFIT descriptor]. Composition: three views in one
row — direct frontal view, 45-degree three-quarter view, full 90-degree side
profile. Identical face, identical lighting in all views. Flat, even studio
lighting, 85mm portrait photography, photorealistic, plain light-grey
background, no text labels.
```
(aspect_ratio 16:9 or 3:2, resolution 2k. The pattern mirrors community turnaround templates [community: https://nanoprompts.org/lab/2025/game-character-sheet-design] and WaveSpeed's own example: "Same female character, 3-angle turnaround (front, side, 3/4), consistent face and lighting, animation design sheet" [platform: wavespeed t2i page].)

**B. Master product sheet** (from one real photo → multi-view; use EDIT with the photo as image 1):

```
Using the provided product photo, create a product reference sheet showing the
exact same [product] from four angles: front, 3/4 left, side, back. Keep the
logo text, label layout, proportions, materials and colors completely
unchanged in every view. High-resolution studio packshot, three-point softbox
lighting, plain white background, no props, no added text.
```
Official product T2I template (for fully synthetic products): `A high-resolution, studio-lit product photograph of a [product description] on a [background surface]. The lighting is a [lighting setup] to [purpose]. The camera angle is [angle] to showcase [feature]. Ultra-realistic, with sharp focus on [key detail].` [official]

**C. Master location plate** (empty stage the characters/products get composited into):

```
A photorealistic wide-angle establishing shot of [location description], empty,
no people. [Time of day and light description, e.g. late-afternoon golden light
through the window]. Shot from [camera position] with a [lens]. Consistent,
clearly readable layout: [list 3-5 fixed landmarks of the space]. 16:9.
```
(Fixed landmarks give later edits stable geometry to re-anchor on; official "photorealistic scenes" template = `A photorealistic [type of shot] of a [subject] in a [setting]. [Light]. Shot from a [camera angle] with a [lens type].`)

## 3. Derived assets FROM masters (identity-preserving edits)

Always call the **edit** endpoint with the master(s) in `images`, and reuse the character's descriptor tokens **verbatim** — "trait locking": never paraphrase ("emerald eyes" must not become "green eyes") [community: https://prompting.systems/blog/nano-banana-pro-character-consistency-guide].

**Same character, new outfit/state** (input: character sheet):
```
This is [NAME_TOKEN], [verbatim: eye descriptor], [verbatim: identifying mark],
[verbatim: hair descriptor]. Keep the face, bone structure, skin tone and age
100% identical to the reference sheet. Change only the outfit to [NEW_OUTFIT]
and the state to [e.g. sweaty, rain-soaked hair, bandaged left hand]. Full-body
shot, neutral studio background, even lighting.
```

**Character into a scene** (input: image 1 = character sheet, image 2 = location plate):
```
Place [NAME_TOKEN] from image 1 into the location from image 2. Keep the
character's face and features completely unchanged. [Action/pose], [position in
frame]. Match the perspective, light direction and color temperature of the
location. Cinematic [lens/angle]. 16:9.
```
(Pattern verified on WaveSpeed's own edit example: "Place the sofa from Figure 2 into Figure 1, and blend the light and shadows… matching perspective, light direction, and color temperature automatically." [platform])

**Product in new angle/context** (input: product sheet):
```
Using the provided product reference sheet, show the exact same [product]
[in context: e.g. held in a woman's hand at a kitchen counter / low-angle hero
shot on wet slate]. The logo, label text, proportions, materials and colors
must remain completely unchanged. [Lighting]. Sharp focus on the label.
```

**Logo/brand application** (official example): "Take the first image of the woman… Add the logo from the second image onto her black t-shirt. Ensure the woman's face and features remain completely unchanged. The logo should look like it's naturally printed on the fabric, following the folds of the shirt."

**Style change without identity loss** [community: prompting.systems]: (1) lock facial markers via verbatim tokens, (2) put the new style medium at the END of the prompt, (3) keep outfit and pose identical to the reference for the first style-transfer generation.

**Multi-character scenes**: with 3+ characters, map them explicitly left-to-right ("Character A on the left, B in the center, C on the right") [community].

## 4. API parameters — WaveSpeed (primary) and fal (fallback)

WaveSpeed [platform: https://wavespeed.ai/models/google/nano-banana-pro/edit and .../text-to-image]; endpoint `POST https://api.wavespeed.ai/api/v3/<model-id>`, Bearer `WAVESPEED_API_KEY`, async: poll `GET /api/v3/predictions/{id}/result` until `status: completed`, outputs in `.outputs[]`.

| Model ID (WaveSpeed) | Task | Params | Image inputs | Price/image |
|---|---|---|---|---|
| `google/nano-banana-pro/text-to-image` | T2I master | `prompt`*, `aspect_ratio` (auto/1:1/3:2/2:3/3:4/4:3/4:5/5:4/9:16/16:9/21:9), `resolution` (`1k`/`2k`/`4k`, form default 2k), `output_format` (png/jpeg) | — | $0.14 (1k/2k), $0.24 (4k) |
| `google/nano-banana-pro/edit` | Derived/edit | same + `images`* | **1–14 URLs** | $0.14 (1k/2k), $0.24 (4k) |
| `google/nano-banana/edit` | Cheap edit (legacy NB) | `prompt`, `images`, `aspect_ratio`, `output_format`, `enable_base64_output`, `enable_sync_mode` | 1–10 URLs | $0.038 |
| `google/nano-banana-2/edit`, `google/nano-banana-2-lite/text-to-image` | NB2 family also listed on WaveSpeed | (see model pages) | — | — |

WaveSpeed notes: `resolution` values are lowercase (`"1k"`); no `seed` in the schema; prices from the model pages' cost tables ("Documentation prices are for reference and may be outdated"). Example body: `{"prompt": "...", "images": ["https://..."], "aspect_ratio": "1:1", "resolution": "1k", "output_format": "png"}`.

fal.ai fallback [platform: https://fal.ai/models/fal-ai/nano-banana-pro/api and .../nano-banana-pro/edit/api]:

- `fal-ai/nano-banana-pro` (T2I) and `fal-ai/nano-banana-pro/edit` (edit; alias `fal-ai/gemini-3-pro-image-preview/edit` also exists).
- Params: `prompt`*, `num_images` (default 1), `aspect_ratio` enum `auto, 21:9, 16:9, 3:2, 4:3, 5:4, 1:1, 4:5, 3:4, 2:3, 9:16` (T2I default `1:1`, edit default `auto`), `output_format` `jpeg|png|webp` (default png), `resolution` `1K|2K|4K` uppercase (default `1K`), `safety_tolerance` `1`–`6` (default `4`), `system_instruction` (string), `limit_generations` (default true). Edit adds `image_urls` `list<string>`* (max count not stated in schema; per-image pixel cap ≈89.5MP). Pricing not shown on the scraped API page → UNKNOWN.

Gemini API direct [official]: current docs use the Interactions API — `client.interactions.create(model="gemini-3-pro-image", input=[{type:"text"...},{type:"image", data:<base64>, mime_type}...], response_format={"type":"image","aspect_ratio":"16:9","image_size":"2K"})`. `image_size` ∈ 512px("0.5K", 3.1 Flash only)/1K/2K/4K, **uppercase K required — `1k` is rejected**. Default output size matches the input image, else 1:1. Output-token cost per image: 1120 tokens (1K/2K), 2000 tokens (4K). No seed/temperature documented for image generation.

## 5. Consistency DO / DON'T

DO
- One master per entity; derive everything from it via edit — never regenerate a master from text twice. Load the master as **image 1** and refer to it by position ("from image 1").
- Reuse descriptor tokens verbatim in every derived prompt (trait locking) and keep a canonical token string per entity in the script's manifest. [community]
- Use 1–6 reference images per identity; community testing puts the sweet spot at **4–6**; 7–14 refs of the same face degrade fidelity (model averages conflicting details). [community: prompting.systems]
- Refs: ≥1024px, even frontal lighting, unobstructed face (no glasses/bangs/hands); harsh side shadow gets learned as a permanent skin trait. [community]
- Say explicitly what must NOT change: "Keep the face/logo/proportions completely unchanged" (official phrasing) — and change only one axis per derivation (outfit OR pose OR scene).
- For real people who resemble/are public figures: call them "the subject", "an unknown private individual", and instruct "use ONLY the visual data from image 1 for facial feature construction" — Pro's celebrity recognition otherwise overrides the pixels with its internal knowledge of that person. [community: https://support.google.com/gemini/thread/395344000]
- Cost ladder: draft/iterate derived assets on `google/nano-banana/edit` ($0.038), final assets on Pro ($0.14–0.24); a known two-step trick is: compose with regular NB, then run Pro as a polish/upscale pass. [community + platform pricing]

DON'T
- Don't paraphrase trait descriptors between prompts (identity drift). [community]
- Don't stack style change + outfit change + scene change in one edit; chain single-axis edits instead. [community]
- Don't feed blurry/low-res (<512px) or occluded refs. [community]
- Don't name celebrities/known faces in prompts when you need pixel-accurate identity. [community]
- Don't expect seeds: no determinism knob exists on any surveyed API surface; re-running the same prompt gives a different image. Persist every accepted output and derive from files, not from prompts.
- Don't send `"1K"` to WaveSpeed (wants lowercase `1k`) or `"1k"` to Gemini/fal (want uppercase `1K`).

## 6. Pro vs regular Nano Banana (when to use which)

- **Pro (`gemini-3-pro-image` / `google/nano-banana-pro/*`)**: masters (character/product sheets, location plates), anything with rendered text/logos, 2K–4K finals, multi-reference composition (up to 14 refs, 5 identities, 3 style refs), studio-grade lighting control. ~3.7–6× the price of legacy NB on WaveSpeed. [official + platform]
- **Regular NB (`gemini-2.5-flash-image` / `google/nano-banana/edit`, $0.038)**: high-volume derived variants, draft iterations, simple single-ref edits (max 10 refs, no style-ref slots, 1K-class output). Official docs now call 2.5-flash "legacy" and point to Nano Banana 2 (`gemini-3.1-flash-image`) as the balanced workhorse (up to 10 object refs / 4 identities, 4K-capable) — on WaveSpeed the NB2 family is also listed (`google/nano-banana-2/edit`). [official + platform]
- Practical pipeline: Pro at 2K for the master tier → NB/NB2 edit for bulk per-scene derivations → Pro edit at 2K/4K only for hero frames fed to the video model.

## Sources

- official — Gemini API image generation docs (models, 14-ref table, templates, best practices, image_size/aspect_ratio, Interactions API): https://ai.google.dev/gemini-api/docs/image-generation
- official — DeepMind Nano Banana Pro page ("Built on Gemini 3… studio-quality precision and control"; preview id `gemini-3-pro-image-preview` in AI Studio links): https://deepmind.google/models/gemini-image/pro/
- platform — WaveSpeed model pages: https://wavespeed.ai/models/google/nano-banana-pro/text-to-image · https://wavespeed.ai/models/google/nano-banana-pro/edit · https://wavespeed.ai/models/google/nano-banana/edit (API docs mirrors: https://wavespeed.ai/docs/docs-api/google/google-nano-banana-pro-edit)
- platform — fal.ai: https://fal.ai/models/fal-ai/nano-banana-pro/api · https://fal.ai/models/fal-ai/nano-banana-pro/edit/api
- community — prompting.systems character-consistency guide (trait locking, 4–6 ref sweet spot, ref standards, style-drift): https://prompting.systems/blog/nano-banana-pro-character-consistency-guide
- community — Google support thread on celebrity-recognition breaking reference fidelity + workarounds: https://support.google.com/gemini/thread/395344000
- community — turnaround-sheet templates: https://nanoprompts.org/lab/2025/game-character-sheet-design · r/Bard threads on reference consistency (reddit.com/r/Bard/comments/1pb4nvc, 1ngcms4)
