# Director checklists — Seedance 2.5

Techniques adapted (own wording) from sjinn-ai/seedance2.5-skills (no license published — patterns
re-expressed, not copied) and cross-checked against the sourced research in
`seedance-25-prompting.md`. These feed the yaml-authoring step and the validator; the builder
script encodes the mechanical parts.

## Reference role map (per attachment)

Every attachment line in a prompt carries three parts:
1. **Role** — what this asset defines (`@Image 1 defines the hero's face and wardrobe`).
2. **Preserve** — what must survive untouched (identity, product geometry, count, composition).
3. **Exclude** — what must NOT be inherited (background of the reference photo, its lighting,
   its aspect ratio, line-art style of a storyboard sketch).

Ambiguity between two references is the top cause of blended identities: when two assets could
answer the same question ("what does she wear?"), say explicitly which one wins.

For edits: declare ONE video as the sole master, the exact scope of the change, and everything
that stays as-is. For extensions: the accepted footage overrides the plan — restate the boundary
frame (pose, gaze, prop ownership, camera phase, unfinished motion, events that must not replay).

## Camera binding rule

Never emit a bare camera term. Every camera instruction binds:
subject it tracks → starting position → direction and speed → the visible change in frame →
endpoint. For technique names, state the controlling dimension instead of trusting the word:
dolly zoom = which subject keeps its size and which way the background appears to move;
whip-pan = the beat that triggers it, pan direction, and what covers the frame at the cut;
handheld = who is followed and how much shake; one-take = the ordered list of subjects/spaces
the camera passes through. One dominant move per beat — stacked moves render as mush.

## I2V no-redescribe rule

When a board attaches a derived start frame, the prompt must NOT redescribe what the frame
already shows (faces, wardrobe, set dressing). It adds only: subject motion + visible endpoint,
environment motion, camera start/move/end, light change, sound, and the locks (identity,
geometry, count, composition). Redescribing reference-defined identity in prose is the main
trigger of identity drift.

## Count locking

Multi-view sheets get read as multiple people/objects unless the prompt says every view depicts
the same single subject. Declare exact counts in every board ("one woman, one mug, no other
people") and give each named character its own token, position, and dialogue ownership.

## Symptom → first repair (change ONE variable per retry)

| Symptom | Likely cause | First repair |
|---|---|---|
| Face/product drifts | Prose redescribes reference-defined identity | Delete duplicated static description; keep locks only |
| Two people swap/merge faces | Characters not individually bound | Separate token + position + dialogue owner per character; forbid swapping |
| Extra people/objects appear | Multi-view read as multiple subjects | "All views depict the same single X"; lock output count |
| Prop teleports or changes owner | Ownership/end-state missing per beat | State who holds it, where it sits, its state at each beat end |
| Motion ignored, static shot | Atmosphere words but no trigger→change→consequence | Rewrite beat as initial state → action → visible consequence |
| Camera instruction ignored | Multiple moves or unbound term | One move, fully bound (subject/start/direction/endpoint) |
| Random subtitles or music | Missing audio line | End with explicit audio intent + "no subtitles, no BGM" |
| Beat bleeds into next story | Beat overloaded | Remove the later event; give it its own beat or board |
| Extension replays or drifts | Boundary state not restated | Re-anchor on boundary frame; after repeated drift, re-anchor on masters or cut to a new shot |

Retry discipline: keep > post-fix > surgical edit > re-roll > rewrite — in that order of
preference. Log each take (prompt hash, change made, verdict) so the same variable is never
changed twice blind.

## Adopted from CINEDANCE V4 (references/CINEDANCE HIGGSFIELD SKILL.md — read it for the full system)

- **UI settings stay out of the paste block.** Duration, aspect ratio, T2V/R2V mode, fps,
  shutter, resolution, model name are runbook UI parameters, not prompt text. Prompt-level
  settings that DO belong: single take vs controlled multi-shot, real-time vs slow motion,
  audio/subtitle/dialogue rules.
- **Optics = visible outcome, not metadata.** Use diagonal FOV in degrees with its visual
  consequence (47° natural perspective · 84° classic wide · 107° wide rectilinear · 29° short
  tele portrait · 18° classic telephoto · 8° super-tele compression), camera distance in
  meters, and the visible optical result. Never mm, f-stop, ISO, or lens brands as primary
  control; never "extreme wide-angle lens" as an instruction. In multi-shot, lens character is
  locked per shot and only changes on a cut.
- **Character line formula** (board prompts, reference attached):
  `@tag: role/body type + current state + critical visible anchors + action-critical prop.
  100% matches the reference.` The reference owns face/body/costume — prose that re-describes
  it causes drift. Age in text only when GENERATING a master from scratch, never in board
  prompts (age markers fight the reference).
- **Format mode is explicit.** Default `Single continuous take. Real-time motion.` Multi-shot
  only when the action can't stage in one camera position — and then every cut is authored:
  per-shot duration, camera, first-frame subjects, blocking, action, cut type. The model never
  invents a cut, a montage, or a cut to an inactive character.
- **Structured lock vocabulary** for `locks:`: first-frame occupancy (who/what is visible at
  frame one and where), spatial blocking (positions + distances in meters), gaze line + body
  orientation, landmark proximity (subject holds left third next to the hydrant), lighting
  direction, prop/wound/dirt state.
- **Context isolation.** Banned phrases anywhere in a prompt: "same as before", "previous
  shot", "continues from", "as above". Each prompt carries everything it needs; stale @tags
  (characters not visible in THIS shot) are removed.

## Acting layer (from references/ACTING SKILL.md — read it when boards have performances)

- Acting is behavior under pressure: the character WANTS something, something INTERFERES, they
  ACT. Never write the emotion ("she looks sad") — write objective + obstacle + tactic and let
  emotion emerge. The face thinks before the words; eye life is mandatory in every performance.
- Each character gets a **master acting profile** in project.yaml (constant core: identity,
  signature tics, eye life, emotional through-line). Per board it is REWRITTEN into the moment
  (posture, action, beat, state), never pasted verbatim — same engine, different outlet.
- **Voice is locked**: one 1–2 sentence Voice prompt per character (timbre, pace, how it shifts
  under pressure), pasted VERBATIM into the audio field whenever that character speaks. Never
  adapted per scene. No line → no voice prompt.
- Acting paragraphs only for characters present in the shot, in flowing prose, opening with the
  character's @tag. States, not transitions: write the state at each beat, not the morph.

## Image-model routing on Higgsfield (from references/LIRA SKILL.md — read it before asset runs)

- **Characters**: Higgsfield Soul 2.0 — identity is carried by **Soul ID** (platform parameter),
  prose only reinforces ("the same real person in all three panels"). Never rely on prose alone.
  No 21:9 on Soul — widescreen character frames go to Soul Cinema with the Soul ID.
- **Locations / cinemascope plates / keyframes**: Soul Cinema (21:9 available). Camera anchor in
  plain words ("camera high above the room looking diagonally down at 45 degrees"), not jargon.
- **Edits and props**: Nano Banana Pro FIRST, always. Surgical-edit template: `CHANGE` block =
  minimal and specific; `PRESERVE EXACTLY` block = exhaustive. Every removal names its fill.
  CAPS blocks exist ONLY in edit prompts, never in generation prompts.
- Anti-fail: natural prose (no keyword stacks, no "4k masterpiece"); ≤1500–2000 chars; positive >
  negative; aspect/resolution set in the UI and absent from prompt text; technical lighting
  ("single overhead key, soft 2:1 ratio, smooth falloff") over vague mood; concrete materials
  (material + finish); avoid illustration triggers on photoreal sheets ("character reference
  sheet", "painterly") — say "studio photographs" and describe panels in prose; no brands or
  real people's names.
