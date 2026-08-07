# Hell Grind (Higgsfield, 2026) — feature-film production patterns

Sources: `platform` = higgsfield.ai pages read directly; `community` = press/wiki/social. The interactive project (Tools/Elements/Canvas/folders) is login-gated — PLATFORM_UNAVAILABLE — but the full **Project Brief** text renders publicly on the share URL and was read in full.
- platform BRIEF: https://higgsfield.ai/generate?projectId=3caa2f3a-52b5-4293-9237-0c8f76c7158a&brief=1&from=%2F%40higgsfield.studio%2Fprojects%2Fhell-grind
- platform project page (video only): https://higgsfield.ai/@higgsfield.studio/projects/hell-grind
- community: https://en.wikipedia.org/wiki/Hell_Grind · https://variety.com/2026/film/features/i-saw-hell-grind-ai-generated-film-cannes-shocking-realistic-1236770720/ · https://x.com/higgsfield/status/2084702370764820572 · full film https://www.youtube.com/watch?v=t33k2tn4GpA

## Numbers
- `platform` 95-min feature, 15 people, budget under $500K, **14 days of generation** (after asset prep, before post). Screened Cannes 2026 Marché du Film. Every frame generated.
- `community` (Wikipedia) 80% of the $500K went to AI compute; core loop = generating/re-generating **15-second clips**; prompts averaged **~3,000 words**; CEO: "a feeling of a slot machine".
- `platform` Project UI folder counters (concatenated, exact split UNKNOWN): "All assets115451", "Assets8986", "Regenerations14593", "Flashbacks3190", "Scene 15-164880", "Scene 193413" — i.e. a dedicated **Regenerations** folder on the order of 10^4 items and per-scene folders with 100–5,000 assets each.
- `platform` Iteration cap: **10–15 retakes rule** — if a shot doesn't land in 10–15 iterations, the problem is not wording; simplify the shot (split in two, remove an action, change the angle).

## Models / surfaces
- `platform` Video + speech (lip-synced dialogue): **Seedance 2.0**. Faces + locations: **Soul Cinema**. Image edits: **Nano Banana Pro** and **Seedream 4.5**. In-frame text, props, reverse angles: **GPT Image 2**. `community` Wikipedia adds Soul Cast.
- `platform` Team = director group + prompt engineers, **each owning a block of scenes**.

## Brief / film structure
- `platform` Film organized as **scene blocks in film order** (painted prologue → cold open in Hell → orphanage flashbacks → base + Tibet heist → Japan finale). **Each block = its own shotlist file**; every shot has number, timing, full prompt. **Descriptors and Style Prefix live as constants** — one edit updates every shot.
- `platform` Generated in batches, scene by scene. Iterations are surgical: **one line changes, everything else stays word for word**; log everything (prompt version, what changed, verdict) — without the log you cannot repeat a good shot.
- `platform` Edit ran **in parallel** with generation; the editor ordered missing coverage ("need a cutaway to the hands") because a reshoot costs minutes. Trim first/last 0.5s of every clip (edges drift); cut more aggressively than feels right.

## Assets & consistency (the core system)
- `platform` **Asset = text + image pair.** Text = "descriptor" (full description, pasted into every prompt **word for word, never shortened** — "the model has no memory"). Image = reference anchor.
- `platform` **Character sheet = 3 images**: face close-up, full body front, full body back — and the front full body is **headless**, so the model can only take the face from the close-up (fixed a whole class of broken wide shots).
- `platform` **Keep the sheet boring**: neutral grey background, flat light, real skin/pores, no film grain or cine lenses baked in — the cinema look lives in locations and video prompts. Best-understood portrait: large 3/4 view.
- `platform` Faces from Soul Cinema: pick the most **believable**, not most beautiful; always verify a **catch-light** in the pupils ("no video model can act with a dead face").
- `platform` Wardrobe/damage variants are **point changes**: edit on the sheet in Nano Banana Pro/Seedream, then mask-composite only the changed part back onto the original by hand. Rule: **an image never runs through a model twice in full** (two passes → plastic, symmetrical, dead texture).
- `platform` **Every state is a separate asset**: `@roco`, `@roco_wet`, `@roco_blood`; locations day/night/rain = 3 assets; the key prop had 3 versions (full close-up / small bloodied / "hidden" with only blue light between fingers). "Splitting states is cheaper than fighting the model."
- `platform` **Stress test before lock**: 10 generations in different poses/light; recognizable 10/10, alone AND next to other assets in the real scenes' light. Failure = your description, rewrite the words.
- `platform` **Voice is locked in pre-production** as an unchanging prompt pasted into the audio field every time (`Voice: deep, gravelly bass-baritone; slow, calculated pacing; London street accent; menacing calm...`). Seedance holds 3–4 voices per character within one tonality.
- `platform` **Behavior profile**: one paragraph per hero (movement, hands, nervous habits, eyes, how they break under pressure) written before any shooting; adapted per scene, core never changes.
- `platform` Locations: sheet shot in **3/4, not frontal**; leave an **anchor object** (column, lamp) and tie staging to it; one light logic (never two suns). Reverse angles: (a) generate the room corner in GPT Image 2 / Nano Banana matching focus, or (b) generate a **video of the empty location with a slow camera walkthrough** in Seedance, screenshot the needed angle, upscale in Seedream/Nano Banana Pro — a full location sheet from one image.
- `platform` When feeding references: **name the role of each** (`@roco for character reference`, `@loc_cave_front for location reference`) and give location refs a ban on inheritance ("do not use as a starting frame, do not inherit composition, angle or color — take only the space and the texture"). One tag dictionary across documents, prompts, UI.
- `platform` Crowds = one "crowd" character asset with height/clothing range + 1–2 lead extras as own assets; state the count on mediums ("20+").

## Per-shot prompt anatomy (the "rigid skeleton", 15 blocks, 3,000–4,000 words)
`platform` — every prompt, same order:
1. **SCENE CONTEXT** — headed "EXACT N CHARACTERS — NO DUPLICATES"; what happens, who's in shot, take length.
2. **ACTIVE REFERENCES** — tags with roles named.
3. **LOCATION MAP / GEO SPATIAL LAYOUT** — floor plan in words, written **once per scene, pasted unchanged into every shot**: landmarks, frame-LEFT/frame-RIGHT (sides exist only from the camera), distances in meters, and the 180° axis the camera never crosses.
4. **FIRST FRAME AND SPATIAL BLOCKING** — who stands where in frame one.
5. **FORMAT MODE** — one take vs hard cuts, duration, real time.
6. **OPTICS** — lens angle, camera height/distance, focus plan.
7. **CAMERA** — what it does and what it never does ("no push, no zoom, no whip").
8. **ACTION TIMING** — beat by beat in seconds, ≤3 sentences per beat (overloaded beat, not length, is the enemy).
9. **PHYSICS** — weight, contact, inertia of everything that moves.
10. **LIGHTING** — one source logic, direction.
11. **AUDIO** — voice descriptors + exact quoted lines; SFX only, no music.
12. **CHARACTER ACTING** — state, want, what is hidden, body rhythm, what changes.
13. **STYLE** — Style Prefix pasted word for word.
14. **QUALITY** — detail/stability requirements.
15. **POSITIVE CONSTRAINTS** — every count/ban phrased as what IS in frame ("exactly ONE mannequin, NEVER render a second one").

Key wording rules (`platform`): present tense, short sentences; camera written inside the action; positive-form actions only ("falls on his stomach", never "does NOT fall"); never write age (trips the content filter); keep a ban-dictionary of punished words ("dark"→"low key", "jolting"→"rapid motion"); character in frame from frame one, never looks at camera unless asked.

Acting rules (`platform`): write **behavior, not feelings** — goal + obstacle + changing tactics (jokes→fails→pushes→fails→begs), each change a visible event; physics-not-adjectives for emotion (muscle work, jaw, exhale) + one INNER (unspoken) intention line per stretch; phased blinking; micro-event every 1–2s against frozen faces; reactions start mid-line; emotion tails carry across cuts; keep hands busy.

Scene mechanics (`platform`): **first second of every scene = a wide** with no lines/action that "photographs" positions (optionally one short word like "hm"; or carry the tail of the previous clip's line over it so the seam glues); after every cut re-state who stands where; give static dialogue a **corner, not a room**; complex action is **already mid-motion at frame one** ("ALREADY mid-swing, the door ALREADY cracking") — the approach is a separate shot.

Dialogue (`platform`): audio block only, never in action; fixed order **voice+emotion → quoted line → physical action → facial reaction**; hard block "everyone speaks ONLY the line in quotes; whoever has no line stays completely silent"; write the mix (voices close, ambience dips under speech); transcribe rare names; open each generation with the line that closed the previous one.

Style Prefix (`platform`, verbatim skeleton pasted at the end of every prompt): `8K IMAX. Photorealistic — no 3D render... floating immersive camera; natural motivated light; contre-jour backlight, camera on shadow side, haze; Color 60:30:10; physical cine lens, 180° shutter; pore-level skin, vellus hair, catch-lights; gravity/inertia respected; rule of thirds; continuity: identical across every cut, no identity drift; 24fps, no jitter; Audio: environmental SFX only. No music. No subtitles.` Closing tags: `Photoreal. NON-IP. [aspect ratio]. [duration]s. SFX only. NO CGI. Cinematic.`

Post (`platform`): cleanup pass after picture lock (extra fingers, boiling textures, fake signage) before color; broken shots regenerated from the saved final prompt with one line changed; color starts by unifying neighboring shots (look was baked into location assets, colorist refines); voices kept from Seedance generations (cleaned, timbre-evened), studio re-record only when unusable; sound design on continuous shared ambiences that glue drifting shots.

Their 5-rule compression (`platform`, Conclusion): 1) assets first, nothing generated until every asset is locked and stress-tested; 2) describe everything, every time; 3) change one thing at a time, log everything; 4) give the model less freedom (corner, anchor, map, one action per shot); 5) if a shot won't come together, simplify the shot, not the words. "It scales down to a team of one."

Attachments on the platform (`platform`, login-gated files): full production brief, CINEDANCE skill (writer/auditor/workbench), Lira image-prompt skill, unified acting system, team guide, 11-stage production pipeline, illustrated handbook with slop gallery, and **shotlists by block**.

## What our pipeline should copy
Deltas for our deterministic builder (project.yaml → prompts → runbook; masters → per-board derived assets → boards ≤25s):
1. **Descriptor-as-constant**: store each asset's full text descriptor once in project.yaml and inject it verbatim into every prompt that references it — never paraphrased, never shortened per shot. Same for the Style Prefix. One edit → regenerate all prompts.
2. **State = separate asset ID**: model wardrobe/damage/weather as first-class derived assets (`@hero`, `@hero_wet`), each with own descriptor + image, generated as masked point-edits on the master (never a second full model pass over the same image).
3. **Headless-front character sheet**: master sheet = 3/4 face close-up + headless full-body front + full-body back, neutral grey, flat light, no cine look baked in.
4. **GEO SPATIAL LAYOUT block per location/scene**: a camera-relative floor plan (frame-LEFT/RIGHT, meters, anchor object, 180° axis) written once in project.yaml and pasted unchanged into every board of that scene. Add role-naming + inheritance ban lines for location refs automatically.
5. **Adopt the 15-block skeleton** as the prompt template, including "EXACT N CHARACTERS — NO DUPLICATES" header and a POSITIVE CONSTRAINTS block generated from the asset list (counts and bans in positive form).
6. **Board opener rule**: emit a ~1s position-fixing wide as beat 0 of every board; carry the previous board's closing dialogue tail into it (runbook should thread last-line → next-board audio automatically).
7. **Asset gate in the runbook**: a stress-test step (10 gens, varied pose/light, together with co-starring assets) that must pass before any board generation; plus a 10–15-retake circuit breaker that routes to "simplify the shot" (split board / drop an action / change angle) instead of more wording.
8. **Iteration log**: runbook records prompt version, one-line diff, verdict per take — retakes must be single-line diffs of the stored prompt.
9. **Lint dictionary**: positive-form actions only, no age words, banned-word substitutions, dialogue only in audio block, "SFX only. No music." mandatory, trim-0.5s-edges note in the edit step.
10. **Voice + behavior profiles** as project.yaml constants pasted verbatim whenever the character speaks/appears (register/tempo/accent/manner; movement/hands/habits/pressure response).
