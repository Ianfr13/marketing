# EMOTION DIRECTION — Seedance 2.5 (Higgsfield)

Prompt-ready emotion library for AI video. Covers cinematic/commercial characters AND direct
talking-head presenters (sales webinar / VSL, dialogue in Brazilian Portuguese, prompts in
English). Snippets are copy-paste English for the acting/performance layer of a board prompt.

## Core rules (why the library looks like this)

1. **Observable, not adjectival.** Named emotions ("sad", "confident") leave the performance to
   the model's interpretation — the #1 cause of flat or mugging faces. Write what the camera
   sees and the mic hears: eyes, brows, mouth, jaw, nostrils, breath, gaze, hands, weight.
   (Official Dreamina/Seedance guidance; confirmed across Veo/Kling community practice.)
2. **2–4 cues per beat.** Do not stack every facial detail — 5+ cues renders as grimace soup.
   Pick the strongest cue per region: one eye cue + one face cue + one breath/voice cue + one
   posture/hand cue is the full budget.
3. **States, not transitions.** Write the state at each beat. A visible shift is TWO states
   joined by a trigger event (see EMOTION TRANSITIONS) — never "gradually becomes happier".
4. **Emotion needs a trigger and a cost.** Free emotion (tears/rage from second one) reads
   fake. Restraint first, then the crack, caused by something on screen or in the line.
5. **Eye life always.** Dead eyes are the #1 AI tell. Every snippet carries a gaze/blink cue;
   never let the gaze lock frozen. Controlled stillness is written as chosen, not absent.
6. **The tighter the shot, the smaller the acting.** Close-up = eyes and thought only.
7. **Plain camera language beats anatomy in this pipeline.** FACS informs the vocabulary
   (inner-brow raise, lip-corner pull, lid tighten, nose wrinkle) but write it in plain
   English; keep muscle names (zygomaticus, orbicularis) out of production prompts.
8. **Voice identity is locked; delivery style is per line.** The character's Voice prompt
   (timbre/age/accent) is pasted verbatim in the audio field. The delivery descriptor
   ("says softly, warm and measured") varies per beat and lives in the dialogue formula.

## Camera-readable vocabulary (build-your-own cues)

| Region | Usable moves |
|---|---|
| Brow | inner brows rise/pinch · brows knit and lower · one brow lifts · brow releases/smooths · eyebrow flash |
| Eyes | widen (whites visible) · narrow · crinkle at corners · glisten/well · blink-burst · slow blink · blinks stop · gaze drops/lifts/darts/slides sideways/locks/follows · glance off-lens and return |
| Mouth/jaw | lip corners lift/pull down · one corner rises (asymmetric) · lips press to a line · lips part · lip bitten · jaw sets/clenches/slackens/trembles · chin lifts/dips |
| Nose | nostrils flare · nose wrinkles, upper lip rises |
| Breath | sharp inhale · long exhale · breath held then released · fast shallow high in chest · slow and low · catches once · audible/ragged |
| Head | tilt · small nod(s) · slow shake · pulls back · dips close · lifts |
| Hands | open palms · fists close · fingers still/fidget/drum · hand to chest · grips edge/clothing · one clean beat gesture then still · reach that stops |
| Weight | leans in/back · settles · steps forward · rocks back · shifts foot to foot · freezes mid-motion |

---

## THE LIBRARY

Format per entry: four direction fields, then one copy-paste line for the acting paragraph.
Use 2–4 of the cues, not all. Default intensity is "clear" (see INTENSITY SCALE).

### Joy family

- **joy** — eyes: crinkled corners, bright catchlights · face: lip corners lift, cheeks rise, brow smooth · breath/voice: light and easy, bright upward lilt · posture/hands: shoulders open, weight forward, hands loose
  `eyes crinkling at the corners, cheeks lifting into an easy smile, shoulders open, breath light, voice bright with an upward lilt`
- **delight** — eyes: widen briefly then crinkle, eyebrow flash · face: smile breaks fast, lips part · breath/voice: quick inhale, small laugh on the exhale · posture/hands: hands rise toward the chest, weight bounces forward
  `a quick eyebrow flash, the smile breaking fast, a small laugh escaping on the exhale, hands rising toward the chest`
- **amusement** — eyes: narrow with light · face: one lip corner higher, asymmetric smile · breath/voice: exhale through the nose, an almost-laugh · posture/hands: head tips back slightly, shoulders bounce once
  `eyes narrowing with light, one corner of the mouth pulling higher, a near-laugh pushed through the nose, head tipping back a touch`
- **pride** — eyes: steady gaze, slow blinks · face: chin lifts, small closed-lip smile · breath/voice: low and slow, unhurried · posture/hands: shoulders squared, chest open, hands still
  `chin lifting, a small closed-lip smile, gaze steady with slow blinks, shoulders squared and hands finally still`
- **relief** — eyes: close briefly then soften · face: faint smile arriving late · breath/voice: one long audible exhale · posture/hands: shoulders drop, hand flattens on chest or table
  `a long exhale, shoulders dropping, eyes closing briefly then softening, a faint smile arriving a beat late`
- **contentment** — eyes: soft gaze, slow blinks · face: at rest, faint lip curve · breath/voice: slow, deep, even · posture/hands: settled back, hands at rest
  `gaze soft with slow blinks, face at rest with the faintest curve at the lips, breathing slow and even, body settled`
- **awe / wonder** — eyes: wide, brows raised and held · face: lips part, jaw slack · breath/voice: held, then released audibly · posture/hands: body stills, head tilts up, a gesture forgotten mid-air
  `eyes widening, brows held high, lips parting, breath caught and then released, a hand forgotten mid-gesture`

### Sadness family

- **sadness** — eyes: glisten, gaze drops · face: inner brows rise and pinch, lip corners pull down slightly · breath/voice: shallow, quieter · posture/hands: shoulders curl in, hands slow
  `inner brows pinching upward, eyes glistening, gaze dropping, shoulders curling in, voice going quiet`
- **grief** — eyes: red-rimmed, tears welling but not falling · face: jaw trembles once, then held · breath/voice: long ragged inhale · posture/hands: body folds, hand grips clothing or a chair edge, long stillness
  `tears welling but not falling, the jaw trembling once before being held, a ragged inhale, one hand gripping the chair edge`
- **disappointment** — eyes: gaze drops away, slow blink · face: the smile dies halfway · breath/voice: exhale through the nose · posture/hands: shoulders sink an inch, hands stop what they were doing
  `the smile dying halfway, gaze sliding down and away, a slow exhale through the nose, hands stopping mid-task`
- **loneliness** — eyes: unfocused, middle distance · face: slack · breath/voice: slow, shallow · posture/hands: arms close around self, small in the frame
  `gaze drifting unfocused to the middle distance, face slack, arms drawing in around the body, small in the frame`
- **nostalgia / melancholy** — eyes: soft, unfocused, lowered · face: faint smile under lowered eyes · breath/voice: slow, one audible sigh · posture/hands: head tilts, fingers absently touch an object
  `a faint smile under lowered eyes, gaze softening out of focus, a slow sigh, fingers absently tracing the edge of the photograph`

### Fear family

- **fear** — eyes: wide, whites visible, blink-burst · face: brows raised and drawn together, lips stretched · breath/voice: fast, high in the chest · posture/hands: body pulls back, hands rise
  `eyes widening until the whites show, brows pulled up and together, breath fast and high, body drawing back, hands rising`
- **dread** — eyes: fixed on the thing, cannot look away · face: drains, jaw tight · breath/voice: slow, then held · posture/hands: rigid, hands grip
  `gaze locked on the door, unable to look away, jaw tightening, breath slowing and then held, knuckles whitening on the rail`
- **anxiety / nervousness** — eyes: darting, blink-bursts · face: lip bitten, jaw works · breath/voice: quick and shallow · posture/hands: fingers fidget or tap, weight shifts foot to foot, hand to neck or hair
  `gaze darting, a quick blink-burst, breath shallow, fingers tapping the tabletop, weight shifting from foot to foot`
- **panic** — eyes: sweep the room · face: mouth open · breath/voice: audible, ragged, words rushed · posture/hands: fast unfinished movements, hands shake, something gets knocked
  `eyes sweeping the room, breath audible and ragged, movements fast and unfinished, a shaking hand knocking the cup aside`
- **vulnerability** — eyes: lifted then dropped, gaze held then broken · face: chin dips · breath/voice: smaller, catches once · posture/hands: shoulders in, palms open
  `gaze lifting to meet the camera then breaking away, chin dipping, breath catching once, palms turning open`

### Anger family

- **anger** — eyes: narrow, stare fixed · face: brows knit and lower, jaw clenches, nostrils flare · breath/voice: forced through the nose, edges harden · posture/hands: fists close, weight forward
  `brows knitting low, jaw clenched, breath forced through flared nostrils, fists closing, weight pressing forward`
- **cold fury** — eyes: unblinking level stare · face: goes completely still · breath/voice: even; voice lower and slower · posture/hands: few, precise movements — a pen set down too carefully
  `the face going still, a level unblinking stare, voice dropping lower and slower, the pen set down too carefully`
- **frustration** — eyes: close briefly · face: jaw tight · breath/voice: one sharp exhale · posture/hands: hand drags down the face or pinches the bridge of the nose, a gesture started and abandoned
  `a sharp exhale, eyes closing briefly, fingers pinching the bridge of the nose, a gesture started and abandoned`
- **irritation** — eyes: brief lid-flutter or roll · face: tongue presses into the cheek · breath/voice: clipped exhale through the nose · posture/hands: fingers drum once, small head shake
  `a brief flutter of the eyelids, tongue pressing into the cheek, a clipped exhale, fingers drumming once`
- **contempt** — eyes: slow appraising look down · face: one lip corner rises, near-smirk · breath/voice: single unhurried exhale · posture/hands: head turns slightly away while the eyes stay
  `one lip corner rising into a near-smirk, a slow appraising look down, the head turning slightly away while the eyes stay`
- **disgust** — eyes: narrow · face: nose wrinkles, upper lip rises · breath/voice: short exhale, as if expelling a smell · posture/hands: head pulls back and away, a hand rises as a barrier
  `the nose wrinkling, upper lip rising, head pulling back and away, a short exhale as if expelling a smell`

### Surprise family

- **surprise** — eyes: wide, brows shoot up · face: jaw drops open · breath/voice: sharp audible inhale · posture/hands: freezes mid-motion, then a hand to the chest
  `brows shooting up, jaw dropping open, a sharp audible inhale, the body freezing mid-motion`
- **shock** — eyes: wide, unblinking · face: blank · breath/voice: stopped · posture/hands: the object slips from the hand; a slow step back or sit-down
  `eyes wide and unblinking, the face gone blank, breath stopped, the glass slipping from her hand`
- **disbelief** — eyes: squint, then re-check (look away and back) · face: head tilts, small shake · breath/voice: a half-laugh exhale · posture/hands: a "wait" hand rises
  `a squint and a small head shake, glancing away and back to re-check, a half-laugh escaping, one hand rising as if to say wait`
- **realization ("the penny drops")** — eyes: snap to a fixed point mid-thought, blinks stop, then one slow blink · face: lips part · breath/voice: held, then released · posture/hands: head lifts slowly, posture straightens
  `mid-sentence the gaze snaps to a fixed point, blinks stopping, lips parting, then a slow blink as the head lifts and the spine straightens`

### Tension / thriller

- **suspicion** — eyes: narrow, slide sideways without the head moving · face: chin lowers, lips press · breath/voice: quiet · posture/hands: hands stop moving, a slow deliberate turn
  `eyes narrowing and sliding sideways without the head turning, chin lowering, hands going still, then a slow deliberate turn`
- **alertness** — eyes: scanning in small flicks, blinks rare · face: head up, jaw level · breath/voice: silent, controlled · posture/hands: weight on the balls of the feet, hands free
  `head up, eyes scanning in small flicks with rare blinks, breath silent, weight shifting onto the balls of the feet`
- **determination** — eyes: lock on the goal, brows level and low · face: jaw sets · breath/voice: one deep inhale, exhale through the nose · posture/hands: shoulders square, a step forward, hands tighten a strap
  `jaw setting, gaze locking forward under level brows, one deep breath out through the nose, shoulders squaring as she steps forward`
- **desperation** — eyes: wide and wet, searching faces · face: mouth working between words · breath/voice: ragged between rushed words, cracks once · posture/hands: hands reach and grab, weight lunges forward
  `eyes wide and wet, searching his face, words rushing out between ragged breaths, hands grabbing his sleeve`
- **exhaustion** — eyes: lids heavy, slow blinks that almost stick · face: slack · breath/voice: deep, slow, flat · posture/hands: shoulders drop, head hangs a beat before answering, hand braces on a surface
  `heavy lids, slow blinks that almost stick shut, shoulders dropped, a beat of hanging head before the answer comes, flat and slow`

### Connection

- **love / tenderness** — eyes: gaze holds long and soft, slow blinks · face: fully relaxed, small smile · breath/voice: drops to a hush · posture/hands: head tilts, a slow careful touch, thumb strokes once
  `gaze holding long and soft, blinks slowing, head tilting, a hand moving slowly to her cheek, thumb stroking once`
- **empathy** — eyes: stay on the other, brows pinch slightly · face: small nods while listening · breath/voice: quiet, matches the other's rhythm · posture/hands: leans in, mirrors posture, a hand hovers then rests on a shoulder
  `eyes staying on him, brows pinching slightly, small nods while he speaks, leaning in, a hand hovering then resting on his shoulder`
- **longing** — eyes: follow across the distance · face: lips part as if to speak, then close · breath/voice: one slow exhale · posture/hands: a step forward that stops, a hand half-raises and lowers
  `gaze following her across the platform, lips parting then closing, a step forward that stops, the hand half-raised and lowered`
- **gratitude** — eyes: soften and gleam · face: smile arriving on a slow exhale, small bow of the head · breath/voice: slow, warm · posture/hands: hand over the heart, a handshake held a beat longer
  `eyes softening and gleaming, a hand coming to the chest, a small bow of the head, the handshake held a beat longer`
- **admiration** — eyes: track the other, wide and bright · face: brows lift, unconscious smile · breath/voice: quickens slightly · posture/hands: leans forward, own hands forgotten
  `eyes tracking him wide and bright, brows lifting, an unconscious smile, leaning forward with her own hands forgotten`
- **conspiratorial intimacy** — eyes: a glance around first, then held contact with a small smile · face: head dips close · breath/voice: drops to a warm hush · posture/hands: lean in, one hand shields the mouth or beckons
  `a quick glance around, then leaning in, head dipping close, voice dropping to a warm hush, one hand shielding the mouth`

### Persuasion set (talking-head presenter, into the lens — keep every move small)

- **curiosity (hook)** — eyes: brighten into the lens, one brow lifts · face: slight head tilt · breath/voice: pace quickens a touch, pitch lifts at phrase ends · posture/hands: small lean toward camera, hands open a "listen to this" gesture
  `one brow lifting, eyes brightening into the lens, a slight head tilt and lean toward camera, hands opening as the pace quickens`
- **concern (problem)** — eyes: steady on the lens, blinks slow · face: smile off, brows draw together slightly · breath/voice: lower and slower · posture/hands: slow nods, hands still or loosely clasped
  `the smile falling away, brows drawing together slightly, slow nods, voice dropping lower and slower, hands going still`
- **hope (mechanism / possibility)** — eyes: widen slightly with light · face: brow releases, chin lifts · breath/voice: breath opens, pace and pitch lift · posture/hands: palms turn open and up
  `the brow releasing, chin lifting, breath opening, voice lifting in pace and pitch, palms turning open toward the camera`
- **conviction (proof / claims)** — eyes: steady into the lens, blinks rare but alive · face: jaw set soft, small emphatic nod on the key word · breath/voice: measured, sentences landing with downward endings · posture/hands: one clean beat gesture per point, then still
  `gaze steady into the lens with rare unhurried blinks, a small nod landing on the key word, voice measured with downward endings, one clean gesture then stillness`
- **urgency (scarcity / deadline)** — eyes: fixed, blinking less · face: lean-in tightens the framing · breath/voice: pace tightens, pauses shorter, slightly pressed · posture/hands: one hand marks time, a single tap
  `leaning in toward the lens, blinks thinning out, the pace tightening with shorter pauses, one hand tapping a single beat`
- **warmth (CTA / close)** — eyes: smile reaches the eyes, crinkled corners · face: slow nod · breath/voice: softens and slows, reassuring · posture/hands: shoulders relaxed, open palms toward the lens, then hands settle
  `the smile reaching the eyes, a slow nod, shoulders easing, voice softening and slowing, open palms offered to the lens before the hands settle`

---

## INTENSITY SCALE — same emotion at three levels

Most cinema lives at **subtle**; overacting is the #1 AI failure. Rules:

- **subtle** — ONE region moves (eyes or breath), body nearly still; qualifiers: "faint",
  "restrained", "held", "almost". Default for close-ups and any strong character.
- **clear** — 2–3 regions, the library defaults above. Default for medium shots and presenters.
- **peak** — whole body + voice breaks. Must be EARNED: write the trigger and a restraint beat
  first. Never open a shot at peak. One peak per scene at most.
- Shot size caps intensity: extreme close-up → subtle only; close-up → subtle/clear;
  medium and wider → clear/peak.

Worked example — anger:
- subtle: `his jaw tightens once; the blink slows; his fingers go still on the table`
- clear: `brows knitting low, jaw clenched, breath pushed through the nose, knuckles whitening around the glass`
- peak: `he slams the glass down, voice tearing upward, chest heaving, a finger jabbing the air` *(only after a trigger and a visible beat of restraint)*

## EMOTION TRANSITIONS — writing a visible on-screen shift

A transition is two library states joined by a trigger (Dreamina official template):
**trigger event → immediate observable reaction → 1–2 features change → new state expressed
through restrained or explicit behavior.** 2–4 cues total; never narrate the morph itself.

- **concern → hope (webinar beat turn):** `She holds the lens, brows drawn, voice low. On the line {mas existe uma saída}, her brow releases and her chin lifts; her palms turn open toward the camera and the pace lifts with them.`
- **suspicion → relief (narrative):** `He reads the letter with narrowed eyes, lips pressed, hands still. When he reaches the signature, a long exhale escapes, his shoulders drop, and a faint smile arrives a beat late.`
- **contentment → shock (commercial turn):** `She sips her coffee, gaze soft, settled back. The phone buzzes; she glances down — the cup pauses mid-air, her eyes stop blinking, and the smile drains from her face.`

## COPY-BEAT MAP — webinar / VSL (talking-head)

One emotional register per beat; shift only on a written trigger line. The presenter is never
angry at the viewer — indignation aims at the villain mechanism; the viewer always gets empathy.

| Script beat | Library entry | Register note |
|---|---|---|
| Hook / promise | curiosity | brow lift + lean-in; quickest pace of the video |
| Problem naming | concern | smile OFF; slowest nods; do not rush |
| Agitation | concern → controlled frustration | sharp exhale allowed at the villain, never at the lens |
| Story low point | vulnerability (subtle) | one breath catch max; close-up, eyes only |
| Mechanism reveal | realization → hope | the penny-drops beat, then palms open |
| Proof / demo | conviction | rare blinks, downward endings, one gesture per claim |
| Offer stack | warmth + conviction alternating | warm on benefits, convicted on promises |
| Scarcity / deadline | urgency | lean-in, tightened pauses — 15–30s max, then release |
| Guarantee / close / CTA | warmth | slow nod, open palms, softest voice of the video |

## COPY-BEAT MAP — commercial / narrative spot

| Story beat | Library entries | Note |
|---|---|---|
| Setup (life as-is) | contentment · nostalgia · loneliness | establish the baseline at subtle |
| Tension (problem intrudes) | anxiety · frustration · dread (subtle→clear) | let breath carry it before the face does |
| Turn (product / discovery) | realization → relief or delight | the transition template IS this beat |
| Resolution (life after) | joy · warmth · gratitude · pride | end one level SOFTER than the turn — resist peak |

## VOICE / DELIVERY (audio layer, Seedance 2.5)

Formula (official): `Dialogue language + regional variety/accent + delivery style + speaker + {line}`.
For this pipeline: `Dialogue language: Brazilian Portuguese. The presenter says in a warm, measured tone: {…}`

- Delivery descriptors that reliably shift output: **softly · in a hushed near-whisper · natural, conversational · warm and measured · calm and professional · low and reassuring · firm and deliberate · pressed and urgent · bright and energetic · trembling, close to breaking**.
- Confirmed in official worked examples: "says softly", "natural, conversational". The rest are community-tested (Seedance 1.5/2.0 voice control, Veo tone-driven dialogue: verbs like "stammers nervously" steer delivery).
- Pair every voice descriptor with a breath/body cue in the visual layer ("voice low and slow" + "hands still") — audio-only direction under-delivers; sound and physics must agree.
- The character's Voice prompt (timbre/age/accent identity) is LOCKED and pasted verbatim per the acting layer; the delivery style above is the only per-beat variable.

## Anti-patterns (write NONE of these)

1. Naming the emotion with no cues: "she looks sad", "he is confident".
2. Cue stacking (5+ facial details) → grimace soup, uncanny face.
3. Narrating the morph: "gradually becomes happier" with no trigger event.
4. Peak emotion on a close-up; big mimicry in tight framing.
5. Emotion with no trigger and no cost (tears/rage from frame one).
6. The salesman rictus: constant smile through problem/agitation beats.
7. Metronome hands: a gesture on every word; gestures illustrating words ("big" → arms spread).
8. Dead eyes: frozen stare, no blinks, no gaze shifts (also its overcorrection: constant darting).
9. Emotional reset between boards — states have inertia; carry the trail into the next beat.
10. Voice adjective with no observable pair, or a per-scene rewritten voice identity.
11. "Excited, high energy!!" → manic presenter; write delight/urgency cues at clear, not peak.
12. Brows as the only instrument — arched-brow "surprise face" on every beat.

## Before → after (5 worked repairs)

1. ✗ `The presenter looks confident talking about the results.`
   ✓ `Gaze steady into the lens with rare unhurried blinks, a small nod landing on "provado", voice measured with downward endings, one clean gesture then stillness.`
2. ✗ `She is sad reading the message.`
   ✓ `Her inner brows pinch upward as she reads, eyes glistening, gaze dropping to the phone; her shoulders curl in and her voice goes quiet.`
3. ✗ `He speaks excitedly about the offer.`
   ✓ `A quick eyebrow flash, the smile breaking fast, pace lifting, hands rising toward the chest — then settling as the price lands.`
4. ✗ `The woman waits nervously.`
   ✓ `Her gaze darts to the door and back, a quick blink-burst, breath shallow, fingers tapping the tabletop, weight shifting foot to foot.`
5. ✗ `He gets angry at the news.`
   ✓ `He goes still as he listens. Then his jaw clenches, brows knitting low, breath forced through his nose, fist closing around the remote.`

## Sources

- **Official — Dreamina/Seedance 2.5 prompt spec, "Emotional direction" + "Audio & text syntax"** (local capture: scratchpad `seedance-2-5-prompts.md`): observable-not-adjectival, 2–4 cues, transition template, dialogue delivery formula.
- **Official — BytePlus ModelArk, Dreamina Seedance 2.0 prompt guide**: https://docs.byteplus.com/en/docs/ModelArk/2222480 — "use specific physical details to express emotions, replacing abstract words"; emotion→behavior table (sadness/joy/nervousness/relief).
- **Official (Veo) — Google Cloud, Ultimate prompting guide for Veo 3.1**: https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1 — dialogue and audio direction.
- **Community — Viddo, Micro-Expression Prompts for AI Video**: https://viddo.ai/tutorial/ai-video-micro-expression-prompts — FACS AU reference, five-layer prompt architecture, basic/advanced/professional intensity examples.
- **Community — Replicate, How to prompt Veo 3**: https://replicate.com/blog/using-and-prompting-veo-3 — audio/dialogue prompting patterns.
- **Community — r/GeminiAI Veo 3 prompt guide**: https://www.reddit.com/r/GeminiAI/comments/1kukfz0/ — tone-of-voice verbs ("stammered nervously") steer delivery.
- **Community — Kling emotion control (Sirio Berati, Kling 3)**: https://www.instagram.com/reel/DU6EqvzkZET/ — muscle-movement descriptions over emotion words; Kling/Sora comparison: https://www.linkedin.com/posts/rossmsymons_how-much-emotion-can-ai-express-i-did-a-activity-7426868423567073281-GUhK
- **Community — Seedance 1.5 Pro voice control**: https://www.facebook.com/groups/nightcafeaiart/posts/3015458831997951/ — voice descriptors (deep, calm, professional, dramatic, energetic, conversational).
- **Community — Rob Palmer, What Is a VSL**: https://robpalmer.com/blog/what-is-a-vsl — 7-stage VSL structure behind the copy-beat map.
- **Local synthesis — `references/ACTING SKILL.md`**: behavior under pressure, eye life, states-not-transitions, atlas of bad acting, locked voice identity. **`references/director-checklists.md`**: acting layer rules. Library entries and beat maps are original synthesis over these sources.
