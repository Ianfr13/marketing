---
name: seedance-shotlist-director
description: >-
  Turn a script, treatment, or product brief into a deterministic Seedance 2.5
  production pipeline for Higgsfield: author a project.yaml, run scripts/shotlist.py
  to build byte-stable prompts (boards ≤25s + Nano Banana Pro asset prompts +
  runbook), then let the patchright driver execute the runbook on higgsfield.ai.
  Use whenever the user mentions Seedance, Higgsfield, Cinema Studio, video
  prompts, shotlist, cinematic ad, asset bible, character consistency, or
  revising an existing shotlist — even if they only say "make the prompts for
  this ad". Default board prompts are English; optional profile
  ptbr-talking-head-v6 emits a field-verified Chinese wrapper with approved
  Portuguese dialogue (oracle artifact has no terminal LF). Conversation may be any language.
---

# Seedance 2.5 — Higgsfield shotlist director

Everything renders on **Higgsfield only** (no WaveSpeed, no APIs — Higgsfield has no official public API). The pipeline keeps the LLM out of prompt assembly so two runs of the same project produce identical prompts:

1. **You author `project.yaml`** — the only creative step (script → assets + boards).
2. **`scripts/shotlist.py`** builds everything deterministically: board prompts, asset prompts, `shotlist.html`, `runbook.json`/`runbook.md`.
3. **Patchright executes the runbook** via `scripts/higgsfield_driver.py` (Cinema Studio + Nano Banana Pro Image tab) — pastes each prompt verbatim, attaches by `asset_name_in_ui`, downloads outputs, updates `state.json`. Field-verified CS selectors and login/cookie rules: `references/patchright-automation-spike.md`. Use `--probe` for zero-credit dry runs (never clicks Generate).

Never hand-write a Seedance prompt in chat; change `project.yaml` and rebuild. Read `references/pipeline-spec.md` for the full schema, `references/seedance-25-prompting.md` and `references/nano-banana-pro-assets.md` for the sourced research behind every rule, and `references/director-checklists.md` when authoring boards or diagnosing a bad take (reference role map, camera binding, count locking, symptom → first repair). For feature-scale production patterns (how Higgsfield's own studio shipped a 95-minute film), read `references/hell-grind-film-patterns.md`. **Field-verified UI truths from our first real run (they override research when in conflict — e.g. Cinema Studio DOES run Seedance 2.5 at 25s) live in `references/teste-forca-movimento-aprendizados.md`; read it before operating the browser.**

## Higgsfield surfaces (what the runbook targets)

- **Assets** — generated **inside the Cinema Studio project Image tab** (Nano Banana Pro, 2K, quantity **1/4**), then reused via the **project asset selector**. "Save to Elements" is **not** the default flow (Elements is only for uploading a local file). Field-verified in `references/teste-forca-movimento-aprendizados.md`.
- **Board videos** — Seedance 2.5 at `/ai/video?model=seedance_2_5` **or** Cinema Studio Video mode: 4–30s (platform), **25s house cap**.
- **Cinema Studio** — `surface: cinema-studio`. **Field-verified: CS runs Seedance 2.5 at 25s / 720p / 16:9** (the old CS 2.0 12s FAIL is removed). Enter via the top menu (not a bare `/generate` URL). Create/name the project first; run **Check eligibility** once before the first board video.
- Label every capability claim `official`, `platform`, `community`, or **`field-verified`** (field-verified wins on conflict); if Higgsfield reports a model as unavailable, deliver the runbook anyway and mark rendering `PLATFORM_UNAVAILABLE` — never claim a render happened.

## Asset chain: masters → optional derived

Consistency has no seed to lean on — it comes from the file hierarchy:

- **Masters** (one per character/product/location/prop): generated once in the project Image tab, frozen as files, reused by the project asset selector. Character sheet = 3 views (front/45°/90°) in ONE image, one face only. Product sheet = multi-view, logo/geometry locked.
- **`reuse: master` is the board default.** Only create a **derived** asset when there is a **material** visual change (pose standing, new wardrobe, new prop, framing the video motion cannot solve). Two masters (character + location) often hold an entire webinar.
- When derived *is* needed: Nano Banana Pro *edits* that attach master files ("Figure 1, Figure 2…"), never fresh text-to-image of the same identity. One axis per edit; explicit identity lock; trait descriptors copied verbatim from master `desc`. 4–6 refs sweet spot; >6 warns, >14 impossible.
- **Prompts never mention an attachment the board does not have** (no `@Image3` / `frame_*` / phantom `NEEDS_REFERENCE` when only two masters are attached).
- Board prompts refer to real faces as "the person in Image N"; derived image prompts use "Figure N". Never use a person’s name.

## Authoring project.yaml (your actual job)

The schema lives in `references/pipeline-spec.md`. What matters creatively:

- **Assets**: write `desc` as identity anchors (age range, face, hair, build, wardrobe) — these exact words get reused verbatim in every prompt that shows the asset. `reference:` points at a user-supplied file or stays null (master will be generated).
- **Boards — duration is OPTIONAL when there is dialogue (ITEM 16: speech drives duration)**:
  - Dialogue board **without** `duration` → builder computes
    `duration = clamp(round(words_in_{braces} / mid_rate_of_pace) + 1s breathing, 4, 25)`
    (deterministic: same yaml → same duration). Too long for 25s → **FAIL "split this board"** (never speed past the pace band).
  - Explicit `duration` still accepted → speech-rate band validated (FAIL outside, WARN within 10% margin).
  - Boards **without** dialogue still **require** explicit `duration` ≤ 25.
  - `pace: slow|normal|fast` (default `normal`); bands pt-BR 1.8–2.4 / 2.4–3.0 / 3.0–3.6 wps; overridable via `meta.speech_rate_wps`.
  - `beats:` optional on auto-duration boards: single `action` → continuous take; beats without `t` → distributed proportionally (deterministic). Beats **with** timestamps require explicit `duration`.
  - Each beat has ONE dominant camera move and ends with a visible end state. Declare exact counts ("one woman, one mug").
- **Dialogue / talking-head (default legacy path)**: builder emits official formula
  `Dialogue language: Brazilian Portuguese.` +
  `<speaker> says in natural, conversational Brazilian Portuguese: {…}` +
  accent guardrail `neutral Brazilian Portuguese accent — NOT European Portuguese, no foreign accent`.
  Talking-head boards also get speech-only (no chat/captions/subtitles/slides/on-screen text) and `speaks continuously; no dead air`. Pace maps to delivery descriptors (calm measured / natural conversational / brisk energetic).
- **`meta.seedance_prompt_profile: ptbr-talking-head-v6` (field-verified, 2026-08-08)**: optional; **strict** — only `null`/absent or this exact value. For **talking_head + dialogue** boards it requires `surface: seedance-2.5`, character=Image1 + location=Image2 (exactly two image rows), exactly one dialogue entry with **required** `dialogue.nfc_sha256` (64 hex; NFC UTF-8 SHA-256 post-human-approval invariant), no leading/trailing whitespace/braces, and `prompt_topic_zh` + `prompt_location_zh`. Emits the **minimal Chinese V6 wrapper** for **direct Seedance** — **not** Cinema. **Authoritative prompt artifact = exact oracle bytes with NO terminal LF** (runbook/HTML/file share the same canonical payload; SHA256 `66961a6959558fbbe78a10d340e07932f113b48d8993e5b5193142aeefaec430` for the locked 1B dialogue). Domain 17-word lint is pre-approval help only (incomplete). Driver: paid fail-closed, prompt equality at click boundary, pre-click `submission_unknown`. See `references/teste-forca-movimento-aprendizados.md` item 18.
- **Locks**: continuity locks per board (wardrobe state, prop placement, hands, screen direction, match-cut pose).
- Word budget: the built prompt should land at 150–300 words for a 20–30s board — the validator warns outside that. No negative prompts exist on Seedance 2.5 except "no subtitles, no BGM" (the builder appends it).
- State transitions (dry → wet) happen across a cut with a derived asset, never as an in-prompt morph.
- **Acting**: performance is behavior under pressure (objective + obstacle + tactic), never named emotions. Characters carry a master acting profile + a locked `voice` prompt (pasted verbatim when they speak); each board rewrites the profile into the moment. See the acting layer in `references/director-checklists.md` and the full system in `references/ACTING SKILL.md`.
- **Image-model routing**: characters can ride Higgsfield Soul 2.0 (Soul ID = the identity parameter), locations/21:9 plates Soul Cinema, edits/props Nano Banana Pro first — routing table in `references/LIRA SKILL.md`.

## Build and execute

```bash
python3 scripts/shotlist.py validate project.yaml          # FAIL/WARN findings, exit 1 on FAIL
python3 scripts/shotlist.py build project.yaml -o out/     # prompts + html + runbook, deterministic
python3 scripts/shotlist.py build project.yaml -o out/ --reset-state  # wipe prior takes/status
# patchright driver (install: pip install -r scripts/requirements.txt && patchright install chromium)
scripts/run_higgsfield.sh out/                             # xvfb-run + higgsfield_driver when no DISPLAY
scripts/run_higgsfield.sh out/ --probe                     # zero credits — stops before Generate
```

The runbook orders steps **project-first → masters → derived (opt-in) → check-eligibility (once) → board videos**, with `depends_on` and per-step `accept` checks. Operator rules baked into `runbook.md` / the driver:

- Single persistent tab; CS bar tagged via JS (prompt textbox + GENERATE ancestor); verify model text + Unlimited `aria-checked` immediately before each Generate; screenshots only on failure.
- **Unlimited = 1 job at a time**; cost guard aborts if GENERATE shows a digit or is unreadable.
- **NSFW false positive**: one retry with benign-content lock + full param/chip re-apply, then mark `failed`.
- **Duration is set per board** in the Higgsfield UI from `params.duration` (computed or explicit) — never a global project value.
- `state.json` carries `project_url` / `project_slug` plus per-asset `asset_name_in_ui`. Poll timeout leaves the step `generating` for human reconcile (crash-resume gate).

The driver pastes prompts verbatim, attaches via Projects/`asset_name_in_ui` (or Uploads for local refs), downloads to `out/assets/` and `out/renders/`, and records each step (`pending|done|failed` + note). Rebuild preserves status/takes/notes for step IDs whose prompt/params/attachments are unchanged; use `--reset-state` to wipe. Accept checks (visual) stay human; the driver only judges technical success.

## Revision loop

Change the smallest unit, then rebuild — the runbook only re-runs steps whose inputs changed or that are `pending`/`failed`:

- global look problem → edit `style_prefix` in project.yaml;
- one board wrong → edit that board's beats/locks;
- identity drift → fix the master (or its `desc`), which invalidates its derived assets;
- geography confusion → add a `map_` asset and reference it from the board.

Deliver `out/shotlist.html` (dark director-room page: brief, manifest, per-board cards with copy buttons and checkboxes) as the human-facing document whenever prompts change.
