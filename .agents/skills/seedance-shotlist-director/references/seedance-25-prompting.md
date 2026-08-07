# Seedance 2.5 — Prompting Reference (researched 2026-08-07)

Labels: `official` = ByteDance/Dreamina/BytePlus docs · `platform` = Higgsfield/WaveSpeed/fal/Replicate pages · `community` = blogs/Reddit/third-party.

## TL;DR

- ByteDance DOES publish official Seedance 2.5 prompt docs: **BytePlus ModelArk "Dreamina Seedance 2.5 prompt guide"** (docs.byteplus.com/en/docs/ModelArk/2607689) + **tutorial** (…/2607688), and the **Dreamina Seedance 2.5 Prompt Guide** Lark doc (bytedance.larkoffice.com/docx/A88jd0B47oAd8zxWp5ycZFMfnxh). `official`
- 2.5 vs 1.x/2.0: up to **30 s in one request** (Dreamina Long Video mode 30–180 s), up to **50 multimodal references** (≤30 images, ≤10 videos totaling ≤30 s, ≤10 audios totaling ≤30 s), native synchronized audio, 10+ languages, **timestamp-based editing**, forward/backward **extension**, first/last-frame keyframes (`content.role = first_frame/last_frame`), storyboard + 3D clay-model (whitebox) references. `official`
- Prompt = **production brief, not caption**: one-sentence summary (Subject + Location + Event + Genre/Style + Camera) → reference-role ledger → timed beats (`0-5s:` …) or `Shot N` → consistency block. `official`
- **No negative_prompt parameter anywhere.** Official guide: "Use positive descriptions whenever possible. Negative constraints are supported for subtitles and audio control (`no subtitles`, `no BGM`)." Write exclusions as prose. `official`+`community`
- **Seed**: returned in fal output but NOT an input on fal/WaveSpeed 2.5 endpoints; only Replicate's `bytedance/seedance-2.0` documents a `seed` input. No Replicate 2.5 model exists (404). Determinism must come from references + verbatim prompt blocks, not seeds. `platform`
- Official resolution for 2.5 is **480p/720p** (BytePlus pricing/res tables; 1080p row shows "—" for 2.5). WaveSpeed sells 1080p/4k tiers and Higgsfield advertises "4K" — treat >720p as platform-side tiers/upscale, don't promise native 4K. `official`/`platform`

## Prompt structure template (deterministic skeleton)

Formula (`official`, 2.5 guide): **Subject + Action/Event + Scene/Environment (opt) + Visual Style (opt) + Camera Movement/Cut (opt) + Audio (opt)**. Only subject+event are mandatory; add a field only when it changes a decision. Keep duration/AR/resolution in API params, NOT in prose. `official`

```text
[One-sentence summary] Subject + location + event + genre/style + camera.

[Materials — one job per file, exclusions explicit]
@Image1 defines NAME's face, hair, and jacket.        (identity)
@Image2 defines the shop interior and lighting.       (scene)
@Video1 defines only the hand-off timing and camera path — do not inherit
its actor, clothing, background, subtitles, or music. (motion)
@Audio1 defines room tone only — no voices, no music. (audio)

[Timeline — one primary state change + visible end state per stage]
0-7s:  <beat — action, camera, light, sound>. End state: <frozen fact>.
7-19s: Continue same character, wardrobe, layout. <beat>. End state: ...
19-30s: <payoff beat, hero frame, hold>.

[Audio] ambience / SFX with timestamps / short named dialogue. No music,
no narration, no subtitles.

[Maintain consistency] Keep <identity, counts, wardrobe, prop ownership,
spatial direction> unchanged. Do not introduce <extra people, text, logos>.
```

Official micro-rules (`official`, ModelArk 2607689):
- Segment with **timestamps or "Shot N"** — either is accepted; per segment describe visuals, camera, action, dialogue, SFX.
- Bind references in the PROMPT, never by writing names inside the image ("avoid writing 'John' on the protagonist's image" — causes confusion/duplication). Map one by one: "Images 1-2 are Character 1 and correspond to Audio 1; Images 3-4 are Character 2…".
- Partial use: "Refer to the action of casting the spell in Video 1 and the wrap-around camera movement in Video 2"; "Refer to Image 1 for lighting and filters."
- When the asset is accurate, say "Strictly refer to the actions and camera movements in Video 1" and do NOT re-describe them.
- Edits: state A→B + timestamp + preservation: "Change the man's action from drinking coffee to mopping the floor from 4-6 seconds in Video 1, and leave the rest of the content unchanged."
- Edit/extend tasks address the source as `@video1` directly ("Extend @video1 backward: …", "replace the character in @video1 with @image1") — do NOT say "reference @video1" or it's misread as an R2V task. `official`
- Trigger keywords are load-bearing: edit = "Edit video / add / insert / remove / delete / modify / replace / change to"; extend = "extend forward / extend backward / continue / continue from". `official`
- Length sweet spot: ~150–300 focused words for a 30 s scene; structure beats word count. Time codes convey order/pacing, NOT frame-accurate cuts. 3–4 beats per 30 s; don't stack chase+costume change+explosion in one prompt. `community` (elser.ai, seedance2.so — both derived from official guide)

## Camera / motion vocabulary the model follows

One dominant move per shot; conflicting grammars ("drone shot, handheld close-up, fast orbit") are a named failure. Specify start shot size → height/angle → one move → end shot size → pace. `community`+`official` examples.

| Intent | Use | Avoid |
|---|---|---|
| Approach | `slow dolly in at eye level` | `zoom in cinematically` |
| Lateral follow | `parallel tracking shot, left to right` | `dynamic camera` |
| Reveal space | `crane up from medium to high wide` | `epic reveal` |
| Shift attention | `rack focus from parcel to her eyes` | `focus on everything` |
| Immediacy | `restrained handheld medium close-up` | `shaky cam` |

Working verbs (confirmed in official examples + platform showcases): dolly in/out, truck left/right, pan, tilt, crane up/down, arc/orbit (partial), tracking shot, locked-off (static), handheld ("slight handheld feel"), rack focus, push in, pull back, FPV drone, low-angle / eye-level / high wide, speed ramp, slow motion ("120fps slow motion"), whip pan, match cut. Physics/lighting keywords that help: "realistic physics", "motion blur", "anamorphic lens", "natural depth of field: foreground blurred, subject sharp", lighting-as-event with a source ("warm tungsten from the stall reaches the right side of her face; left stays cool. No unexplained color changes"). `official` example (panda prompt) closes with a camera+DOF+audio block after the timed beats — replicate that shape.

## Consistency techniques (character & product)

1. **Reference images are the primary anchor** — text alone drifts. High-res, well-lit, frontal for faces; product = multi-view sheet at same scale, neutral background. Images up to 4K accepted. `official`+`community`
2. **One identity per reference**: single face per character sheet; 1–8 image subjects stable, 9–12 degrades; >5 subjects → use single-view images, split viewpoints into separate files (never one collage of views). `official`
3. **Explicit role mapping + exclusions** every prompt: "@Image1 defines X" / "use @Video1 for motion and camera only, do not inherit its actor/clothing/background/subtitles/music". Never "make a video based on all references". `official`
4. **Verbatim identity block** (3–5 visible anchors) repeated identically across every prompt: "woman in her 30s; square face; short black bob with silver streak; rust-red courier jacket; brass tube on back". Changing "rust-red"→"burnt orange" between shots invites drift ("prompt mirroring"). `community`
5. **Reuse the same reference set across every shot of a sequence** — this, not seeds, is what keeps a multi-shot sequence consistent. `platform` (morphic)+`official`
6. **First/last-frame (I2V) anchoring** when exact endpoints matter: `content.role = first_frame/last_frame` (BytePlus API); keyframe images are followed "relatively strictly"; storyboards are only loose plot guides (≤15 line-art panels, no text on panels). `official`
7. **State changes across a cut, never as a text morph**: wardrobe/wet/dry each gets its own reference; edit-in-place ("only change the sunglasses to eyeglasses, keep everything else exactly the same") instead of re-rolling. `official`+`platform`
8. Drift causes: conflicting/too many refs, renamed attributes, names written inside images, >20 s edit sources, vague style adjectives fighting a style reference. `official`+`community`

## Parameters per platform

| | WaveSpeed `platform` | fal.ai `platform` | Replicate `platform` | BytePlus ModelArk `official` | Higgsfield `platform` |
|---|---|---|---|---|---|
| Model ID | `bytedance/seedance-2.5/` + `text-to-video`, `text-to-video-turbo`, `image-to-video`, `image-to-video-turbo`, `image-to-video-spicy`, `video-edit`, `video-edit-turbo`, `video-extend` | `bytedance/seedance-2.5/` + `text-to-video`, `image-to-video`, `reference-to-video` | 2.5: **none (404)**. 2.0: `bytedance/seedance-2.0` | `dreamina-seedance-2-5-260628` | UI `model=seedance_2_5` (no public API ID) |
| Endpoint | `POST api.wavespeed.ai/api/v3/bytedance/seedance-2.5/text-to-video` → poll `predictions/{id}/result` | queue API / `fal_client.subscribe` | `models/bytedance/seedance-2.0/predictions` | ModelArk video-generation task API | higgsfield.ai/ai/video |
| duration | int 4–30, default 5 | string `"auto"`,`"4"`…`"30"`, default `auto` | int (e.g. 7) | up to 30 s; edit locks to input ±0.3 s; extend/keyframe user-defined | 30 s one-take advertised |
| resolution | `480p` `720p`(def) `1080p` `4k` | `480p` `720p`(def) only | `720p` etc. (2.0) | 480p/720p for 2.5 (1080p "—") | "4K + Audio" advertised (unverified native) |
| aspect_ratio | `16:9`(def) `9:16` `4:3` `3:4` `1:1` `21:9` | `auto`(def) `21:9` `16:9` `4:3` `1:1` `3:4` `9:16` | `16:9` etc. | edit/extend/I2V lock AR to input; R2V free | UNKNOWN |
| references | `reference_images` ≤30 · `reference_videos` ≤10 (Σ≤30 s) · `reference_audios` ≤10 (Σ≤30 s) | `image_urls` ≤30 · `video_urls` ≤10 (each 1.8–30.2 s, Σ≤30.2 s, 300–6000 px, AR 0.4–2.5, 24–60 fps) · `audio_urls` ≤10 (MP3/WAV, ≤15 MB; audio requires ≥1 image/video). Σ files ≤50. Prompt refs as `@Image1` `@Video1` `@Audio1` | 2.0: `reference_images/videos/audios` arrays | ≤50 total; images ≤30 MB each, ≤64 MB body; video MP4/MOV ≤200 MB | up to 50 (30 img + 10 vid + 10 aud), slots referenced as `@Image N`/`@Video N` in UI |
| audio | `generate_audio` default true | `generate_audio` (cost identical either way) | `generate_audio` | native A/V joint gen; `output_format: mov` recommended for edit/extend | native, same-pass audio |
| seed | not documented | **output only** (`seed` in response; no input) | **input `seed`** (2.0 only) | UNKNOWN | "no seed lottery" marketing; no control exposed |
| negative prompt | none | none | none | none — in-prose "no subtitles"/"no BGM" only | none |

Pricing anchor (WaveSpeed): $0.90/5 s @480p, $1.80 @720p, $4.50 @1080p, $9.00 @4k, prorated per second; with reference_videos billed on input+output seconds. fal: ~$0.4730/s @720p, ~$0.2205/s @480p (×0.6 with video inputs).

### Higgsfield specifics
Landing higgsfield.ai/seedance-2.5 ("Seedance 2.5 AI Video Generator — 4K + Audio"): 30-second single takes with same-pass audio ("ROLL FOR 30 SECONDS STRAIGHT"), "Drive the film with 50 references" (faces, products, wardrobe, locations, style frames), region edit ("Fix the frame, not the film" — swap label / clean background / change wardrobe, rest untouched). Generator at `/ai/video?model=seedance_2_5`. No published Higgsfield prompt guide or param schema found; exact UI durations/resolutions UNKNOWN. The `@Image 1 / @Video 1` mention convention matches fal's documented syntax and BytePlus's `@video1/@image1` examples, so it is safe as the universal cross-platform syntax. `platform`

## Failure modes → prompt-level mitigations

| Failure | Mitigation |
|---|---|
| Actions out of order | Fewer beats, explicit time ranges, one state change per stage, explicit end state ("End state: tablet beside empty wrapping sheet") |
| Identity drift / face change | Frontal hi-res ref, verbatim identity block, same ref set every shot, ≤8 identity images, don't rename attributes |
| Duplicate people/props (extra luggage, twin faces) | State exact counts ("exactly one card", "one face only"); erase duplicate portraits from ref sheets; never label names inside images |
| Camera ignores direction | One principal move; delete style words implying another grammar ("cinematic", "dynamic") |
| Morphing hands / floating props / broken physics | Describe mechanics: contact, weight, direction ("plants left hand on counter, lifts tube with both hands, sets it down without sliding"); "realistic physics" |
| Visually busy / mushy | Cut references and adjectives; every ref must change a decision; style via style-reference, not adjective pile |
| Random subtitles / BGM / narration | "No subtitles", "No BGM", "No narration" — the officially supported negatives |
| Dialogue/lip-sync fails | Short lines, named speaker + timestamp ("Courier, quietly at 26s: '…' No other speech"); record final VO externally |
| One wrong object | Timestamped surgical edit + "keep everything else exactly the same" — never regenerate the shot |
| Edit rewrites whole clip | Declare source video sole master of timeline/camera/motion; narrow role for the target ref; list everything preserved |
| Unstable long video | Base gen ≤30 s; chain Extend (+≤30 s per round, mov format); source ≤20 s for edits |

## Higgsfield Cinema Studio

Cinema Studio = Higgsfield's structured filmmaking environment at higgsfield.ai/generate (marketing page: higgsfield.ai/cinematic-video-generator). Four coexisting versions, selected inside the tool; official help-center doc: higgsfield.ai/creator-hub/help-center/tools-and-workflows/how-do-i-use-cinema-studio. All claims below `platform` unless noted.

| Version | Workflow | Key facts |
|---|---|---|
| 2.0 | **Hero Frame First**: build still → animate | Camera rig: sensor profile (**VHS / Film / Digital Cinema**), lens character (e.g. **Cooke**), focal length **12–135 mm** (12–24 wide, 50 natural, 135 portrait compression), **aperture** (wide=shallow DOF, narrow=deep). Director Mode: stack **up to 3 camera movements per shot** (e.g. `Pan Right + Tilt Up + Zoom In`); Start & End frame upload ("tweens" generated); **multi-shot up to 6 shots, 1–12 s per shot, max total 12 s, 1080p**; speed ramp `Slow mo / Linear / Speed Up` |
| 2.5 | Character-first | Up to **3 Soul Cast characters** in the keyframe (from saved Elements or generated); location via prompt; then optics/motion as 2.0; post **Colorgrade** suite: Color Temperature, Contrast, Saturation, Sharpness, Film Grain, Highlights, Exposure; "Save to Elements" to reuse actors |
| 3.0 | Reasoning engine (base model Seedance 2.0 — `community`, YouTube tutorials) | Up to **9 reference images created INSIDE the studio** (characters/locations/details — **no external uploads, by design**); genres: `General, Action, Horror, Comedy, Noir, Drama, Epic`; speed-ramp presets: `Linear, Auto, Flash In, Flash Out, Slow-mo, Bullet Time, Impact, Ramp Up`; **native audio** (SFX+speech+music same pass); content-protection blocks real faces / protected IP |
| 3.5 | Video-first + AI Director | Per-shot **Camera / Lens / Focal length / Aperture**; global project settings: **Genre, Style, Lighting, Color Palette, Camera MoveSet Style**; **Elements system** (Characters, Locations, Props — project-scoped, pullable from other projects); **Claude Chat AI Director** (fills prompt box + shot breakdown with camera params; never triggers generation); team collaboration; **NO native audio** (use 3.0); no external uploads |

- Models inside Cinema Studio: Higgsfield states CS 3.5 "supports all image and video models available on Higgsfield, including cinematic models surfaced as a curated selection within the model selector" (`platform`, higgsfield.ai/generate FAQ). Direct confirmation that **Seedance 2.5 is selectable inside Cinema Studio: UNVERIFIED** — Seedance 2.5 today is exposed at `/ai/video?model=seedance_2_5` (30 s, 50 refs). The CLI catalog (July 2026) lists Cinema Studio as its own job types (`cinematic_studio_3_0`, `cinematic_studio_video_3_5`, image `cinematic_studio_2_5`) and Seedance only as `seedance_2_0`/`seedance_2_0_mini`/`seedance1_5`.
- **25 s per board**: supported in the plain Seedance 2.5 generator (4–30 s). Cinema Studio 2.0 multi-shot caps at **12 s total**; per-generation duration caps for CS 3.0/3.5 are **UNKNOWN** — verify in-app before promising 25 s boards inside Cinema Studio.
- Reference slots named `@Image N / @Video N` are a plain-video-generator convention (matches fal's `@Image1` API syntax); Cinema Studio instead uses **Elements** and in-studio-generated references. `platform`
- Prompting for Higgsfield video (official blog "Become The Director of AI-Cinema…"): structure = **Composition (framing, angle, background) → Main Character (description, clothing, action) → Camera Movement (action sequence, focus) → Overall Mood** (cinematic/documentary/hyperrealistic); pick preset `General` + turn OFF Prompt Enhancer for advanced/deterministic prompts; multi-shot = up to 3 consistent shots, **10 s sweet spot**, put a face only in shot 1 (faces drift in later shots); keyframe should resemble the preset's keyframe; test 480p, deliver 1080p. `platform`
- Credits: depends on plan — if a Cinema Studio model is in the plan's "Unlimited" list, web generations don't deduct credits (help center; per-generation credit prices UNKNOWN/not published). Seedance 2.5 sold as "Unlimited … presale" banner. `platform`

## Higgsfield as the only platform

1. **Image models on Higgsfield** (`platform`): Nano Banana family at higgsfield.ai/nano-banana-intro — **Nano Banana Pro** ("native 2K resolution, flawless typography, scene-perfect lighting"; UI `/ai/image?model=nano-banana-pro`), **Nano Banana 2** ("4K images with pro-level reasoning", physics-accurate lighting, text rendering), **Nano Banana 2 Lite**. CLI naming trap: job_set_type `nano_banana_2` = "Nano Banana Pro", `nano_banana_flash` = "Nano Banana 2", plus `nano_banana_2_lite`, `nano_banana`. Reference-image limits for NB inside Higgsfield: UNKNOWN (not published on the pages scraped). Other image models for character/product sheets: `text2image_soul_v2` (Higgsfield Soul V2), `soul_cast`, `soul_location`, `soul_cinematic`, `flux_2`, `gpt_image_2`, `seedream_v4_5`/`v5_lite`, `recraft_v4_1`, etc. (23 image models in CLI catalog).
2. **Automation** (`platform`): Higgsfield is NOT UI-only. Official **CLI** github.com/higgsfield-ai/cli (npm `@higgsfield/cli`): `higgsfield auth login` → `higgsfield generate create <job_set_type> --prompt "..." --wait`; `higgsfield model list` (live catalog) and MODELS.md for per-model params/enums; `higgsfield upload` (image/video/audio), `higgsfield soul-id` (train/manage Soul characters), `higgsfield account` (credits), `higgsfield preset list`. Official **MCP** at higgsfield.ai/mcp (Higgsfield recommends CLI for Claude Code). **Higgsfield Cloud API** portal exists at cloud.higgsfield.ai (login-gated; public endpoint docs UNVERIFIED — third-party writeups like apidog.com describe a `/v1/generations` shape but are `community`, do not trust for exact params). **Seedance 2.5 was NOT in the CLI model catalog as of the July 2026 README** (`seedance_2_0` is the newest) — run `higgsfield model list` live before scripting; if absent, the script emits copy-ready prompts for the web UI.
3. **Asset reuse across generations** (`platform`): yes — this is the backbone. (a) **Elements** ("My elements" in Cinema Studio home; "Save to Elements"; in 3.5 a full Characters/Locations/Props system, shareable in team projects and pullable across projects). (b) **Soul ID**: train a character once (10–20 high-quality photos — `community` Reddit; official blog higgsfield.ai/blog/sould-id-best-character-consistency) and "reuse across every project and every model on Higgsfield indefinitely". (c) In the plain Seedance 2.5 generator, any generated image can be attached among the up-to-50 references. Caveat: Cinema Studio **3.0/3.5 refuse external uploads** — master assets for those must be generated in-studio (Soul/NB images made elsewhere in Higgsfield count as in-platform via Elements; exact import path verify in-app).

## Sources

- `official` BytePlus ModelArk — Dreamina Seedance 2.5 prompt guide: https://docs.byteplus.com/en/docs/ModelArk/2607689 · 2.5 tutorial: …/2607688 · 2.0 prompt guide: …/2222480 · 2.0 tutorial: …/2291680 · Seedance 1.5-pro prompt guide: …/2168087 · Seedance 1.0-pro prompt guide: …/1631633 · Create video task (res/AR tables): …/1520757 · Pricing (model ID): https://docs.byteplus.com/docs/ModelArk/1099320
- `official` ByteDance/Dreamina Lark — Seedance 2.5 Prompt Guide: https://bytedance.larkoffice.com/docx/A88jd0B47oAd8zxWp5ycZFMfnxh · User Guide: https://bytedance.larkoffice.com/wiki/NjnWwvf4BiFYFLk2RzrcEgaunGf (JS-walled; distilled by seedance2.so)
- `platform` WaveSpeed — https://wavespeed.ai/seedance-2-5-api · https://wavespeed.ai/models/bytedance/seedance-2.5/text-to-video (+ turbo/i2v/video-edit/video-extend siblings) · API docs: https://wavespeed.ai/docs/docs-api/bytedance/bytedance-seedance-2.5-text-to-video
- `platform` fal.ai — https://fal.ai/models/bytedance/seedance-2.5/reference-to-video (+ text-to-video, image-to-video; schemas: fal.ai/api/openapi/queue/openapi.json?endpoint_id=…) · https://fal.ai/learn/tools/what-is-seedance-2-5
- `platform` Replicate — https://replicate.com/bytedance/seedance-2.0 (2.5 absent as of 2026-08-07)
- `platform` Higgsfield — https://higgsfield.ai/seedance-2.5 · generator: https://higgsfield.ai/ai/video?model=seedance_2_5 · Cinema Studio: https://higgsfield.ai/generate · product page: https://higgsfield.ai/cinematic-video-generator · help center: https://higgsfield.ai/creator-hub/help-center/tools-and-workflows/how-do-i-use-cinema-studio · blogs: https://higgsfield.ai/blog/cinema-studio-guide · https://higgsfield.ai/blog/cinema-studio-2-5-ai-video-generator · https://higgsfield.ai/blog/Become-The-Director-of-AI-Cinema-with-best-Video-Model · https://higgsfield.ai/blog/sould-id-best-character-consistency · Nano Banana: https://higgsfield.ai/nano-banana-intro · MCP: https://higgsfield.ai/mcp · CLI: https://github.com/higgsfield-ai/cli (MODELS.md = param schemas) · Cloud API portal: https://cloud.higgsfield.ai
- `platform` Morphic guide — https://morphic.com/resources/how-to/seedance-2-5-guide (also moderation/flagging: …/seedance-2-prompts-flagged-how-to-fix)
- `community` seedance2.so (distills official Lark guides) — /blog/seedance-2-prompts-guide · /blog/how-to-use-seedance-2-5 · /reference-to-video · elser.ai — https://www.elser.ai/news/seedance-2-5-prompt-guide · evolink.ai/seedance-2-5-prompts (official showcase prompts) · Reddit r/generativeAI "7 mistakes" (no negative prompts) · Dreamina SEO page on "negative prompts" (in-prose only): https://dreamina.capcut.com/seedance/seedance-2-5-negative-prompts
