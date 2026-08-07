---
name: seedance-shotlist-director
description: >-
  Turn a script, treatment, or product brief into a deterministic Seedance 2.5
  production pipeline for Higgsfield: author a project.yaml, run scripts/shotlist.py
  to build byte-stable prompts (boards ≤25s + Nano Banana Pro asset prompts +
  runbook), then let Codex execute everything in the browser on higgsfield.ai.
  Use whenever the user mentions Seedance, Higgsfield, Cinema Studio, video
  prompts, shotlist, cinematic ad, asset bible, character consistency, or
  revising an existing shotlist — even if they only say "make the prompts for
  this ad". Prompts are always English; conversation may be any language.
---

# Seedance 2.5 — Higgsfield shotlist director

Everything renders on **Higgsfield only** (no WaveSpeed, no APIs — Higgsfield has no official public API). The pipeline keeps the LLM out of prompt assembly so two runs of the same project produce identical prompts:

1. **You author `project.yaml`** — the only creative step (script → assets + boards).
2. **`scripts/shotlist.py`** builds everything deterministically: board prompts, asset prompts, `shotlist.html`, `runbook.json`/`runbook.md`.
3. **Codex executes the runbook in the browser** (desktop-app controller; `browser_use` is enabled) — pastes each prompt verbatim on higgsfield.ai, downloads outputs, updates `state.json`.

Never hand-write a Seedance prompt in chat; change `project.yaml` and rebuild. Read `references/pipeline-spec.md` for the full schema, `references/seedance-25-prompting.md` and `references/nano-banana-pro-assets.md` for the sourced research behind every rule, and `references/director-checklists.md` when authoring boards or diagnosing a bad take (reference role map, camera binding, count locking, symptom → first repair). For feature-scale production patterns (how Higgsfield's own studio shipped a 95-minute film), read `references/hell-grind-film-patterns.md`.

## Higgsfield surfaces (what the runbook targets)

- **Assets** — Nano Banana Pro at `/ai/image?model=nano-banana-pro`. After each master, "Save to Elements" so characters/locations/props are reusable across generations.
- **Board videos** — Seedance 2.5 generator at `/ai/video?model=seedance_2_5`, 4–30s (platform): **25s per board is the house cap**.
- **Cinema Studio** — optional per-board variant (`surface: cinema-studio`). CS 2.0 caps at 12s per generation; CS 3.x cap is UNVERIFIED, and CS 3.0/3.5 refuse external uploads (assets are born in-studio / via Elements and Soul). The validator blocks >12s on this surface unless explicitly overridden.
- Label every capability claim `official`, `platform`, or `community`; if Higgsfield reports a model as unavailable, deliver the runbook anyway and mark rendering `PLATFORM_UNAVAILABLE` — never claim a render happened.

## Asset chain: masters → per-board derived

Consistency has no seed to lean on — it comes from the file hierarchy:

- **Masters** (one per character/product/location/prop): generated once with Nano Banana Pro, frozen as files, saved to Elements. Character sheet = 3 views (front/45°/90°) in ONE image, one face only. Product sheet = multi-view, logo/geometry locked.
- **Derived assets** (per board: start frames, wardrobe/state variants) are ALWAYS Nano Banana Pro *edits* that attach the master files ("Figure 1, Figure 2…"), never fresh text-to-image of the same identity. One axis changes per edit; an explicit "keep the face/logo/geometry completely unchanged" line rides along; trait descriptors are copied verbatim from the master's `desc` (trait locking). 4–6 reference images is the identity sweet spot; >6 warns, >14 is impossible.
- Real faces are "the person in Figure N", never a name.

## Authoring project.yaml (your actual job)

The schema lives in `references/pipeline-spec.md`. What matters creatively:

- **Assets**: write `desc` as identity anchors (age range, face, hair, build, wardrobe) — these exact words get reused verbatim in every prompt that shows the asset. `reference:` points at a user-supplied file or stays null (master will be generated).
- **Boards**: one generation each, `duration:` ≤ 25. `beats:` must tile `0..duration` with no gap; each beat has ONE dominant camera move and ends with a visible end state. Declare exact counts in scene/locks ("one woman, one mug") — duplicates are the top failure mode.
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
scripts/run_higgsfield.sh out/                             # codex (child process) drives higgsfield.ai
```

The runbook orders steps masters → derived → board videos, with `depends_on` and per-step `accept` checks ("one face only", "logo unchanged"). Codex pastes prompts verbatim, downloads to `out/assets/` and `out/renders/`, and records each step in `state.json` next to the runbook (`pending|done|failed` + note). Rebuild preserves status/takes/notes for step IDs whose prompt/params/attachments are unchanged; use `--reset-state` to wipe. A failed accept check is marked `failed` and moved past — never silently retried with an improvised prompt.

## Revision loop

Change the smallest unit, then rebuild — the runbook only re-runs steps whose inputs changed or that are `pending`/`failed`:

- global look problem → edit `style_prefix` in project.yaml;
- one board wrong → edit that board's beats/locks;
- identity drift → fix the master (or its `desc`), which invalidates its derived assets;
- geography confusion → add a `map_` asset and reference it from the board.

Deliver `out/shotlist.html` (dark director-room page: brief, manifest, per-board cards with copy buttons and checkboxes) as the human-facing document whenever prompts change.
