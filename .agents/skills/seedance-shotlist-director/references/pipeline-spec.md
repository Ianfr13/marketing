# Spec — deterministic shotlist pipeline (seedance-shotlist-director)

## Goal
One CLI, `scripts/shotlist.py`, inside `/root/marketing/.agents/skills/seedance-shotlist-director/`.
Same input file → byte-identical prompts every run. No LLM in the loop for prompt assembly.
EVERYTHING renders on Higgsfield (user decision: no WaveSpeed, no APIs — Higgsfield has no
official API). Execution model:
1. `shotlist.py` (deterministic, no network): validates the project file and builds ALL text —
   board prompts, Nano Banana Pro asset prompts (masters + per-board derived), shotlist.html,
   and a machine-readable **runbook** for the browser operator.
2. **Codex is the operator**: local codex-cli 0.146.1 with `browser_use` /
   `browser_use_external` / `browser_use_full_cdp_access` all stable+enabled. A thin
   `scripts/run_higgsfield.sh` dispatches `codex exec` with the runbook; Codex drives
   higgsfield.ai in the browser (desktop app controller), executes each step, downloads
   outputs to `out/assets/` and `out/renders/`, and updates `out/state.json`.

### Runbook (out/runbook.json + out/runbook.md)
Ordered steps with dependencies; Codex never invents content — it pastes verbatim:
- step: {id, kind: master|derived|board_video, surface: "nano-banana-pro"|"cinema-studio",
  attachments: [file paths in exact order], prompt: verbatim text, params:
  {aspect_ratio, resolution} | {duration<=25s, model: seedance-2.5, camera_preset?},
  save_as, depends_on: [step ids], accept: [visual checks — e.g. "one face only",
  "logo unchanged", "wardrobe matches master"]}
- Order: masters first → per-board derived (edits FROM master files) → board videos in
  Cinema Studio (each ≤25s). A step only runs when its depends_on files exist.
- `out/state.json`: step → {status: pending|done|failed, output_file, note}; Codex updates it
  after each step so the run is resumable and auditable. Failed accept-check → mark failed
  with note, move on, never silently retry with a modified prompt.
- runbook.md = same plan rendered as step-by-step operator instructions (login assumed,
  exact UI path per research findings, upload order, where to paste, what to download).

## Constraints (from user)
- Max **25 seconds per board** (one generation per board).
- Every board's assets are DERIVED from the master assets (identity chain): board start-frame
  and any state/wardrobe variant is a nano-banana-pro EDIT taking master images as references,
  never a fresh text-to-image of the same character/product.
- Deterministic: stable ordering, no timestamps in outputs, prompts assembled from templates.

## Input: project.yaml
```yaml
meta:
  title: str
  aspect_ratio: "16:9"          # passed to nano banana + shown in prefix
  platform: higgsfield
style_prefix: str | null        # null → built-in default (from SKILL.md)
assets:                          # MASTERS only
  - id: char_hero                # ^(char|prod|loc|prop|audio|motion|map)_
    type: character|product|location|prop|audio|motion|map
    desc: str                    # identity anchors, used in template
    reference: path-or-url|null  # user-supplied identity source
    prompt: str|null             # explicit override; else template from type+desc
boards:
  - id: "1A"                     # unique, ^\d+[A-Z]$
    duration: 25                 # int 1..25  (FAIL if >25)
    mode: T2V|I2V|R2V|EXTEND|REGION_EDIT|TIMESTAMP_EDIT|CAMERA_EDIT|GREEN_SCREEN
    uses: [asset ids]            # every id must exist (master or derived in THIS board)
    derived:                     # per-board assets generated FROM masters
      - id: frame_1A_start       # ^(frame|state|ward|edit)_
        from: [master ids]       # >=1; all must be masters with a reference or generated file
        prompt: str              # nano-banana edit instruction (what changes; identity preserved)
    characters: str|null
    scene: str
    locks: [str]                 # continuity locks
    beats:                       # must tile 0..duration with no gap/overlap
      - t: "00-08"               # seconds range
        shot: str                # shot size / lens / ONE camera motion
        action: str
    audio: str|null
    override: str|null           # local style override
```

## Commands
- `shotlist.py validate project.yaml` → findings FAIL/WARN/INFO, exit 1 on FAIL.
  Rules: schema; unique/patterned IDs; uses-refs exist; duration<=25; beats tile the duration;
  anti-slop words (beautiful/stunning/cinematic/dynamic/epic...) WARN in beats;
  >1 camera-motion keyword in one beat's `shot` → WARN (multi-motion overload);
  derived.from pointing at non-master or missing asset → FAIL;
  every character/product used by a board must be reachable from a master with a reference → WARN NEEDS_REFERENCE.
- `shotlist.py build project.yaml -o out/` → deterministic outputs:
  - `out/prompts/<board>.txt` — full standalone PASTE BLOCK (style prefix + override + format
    line + scene context + reference ledger + characters + scene + locks + timed beats +
    audio + canonical identity block). Mode, duration, aspect ratio, model are UI parameters
    and live ONLY in the runbook — never in the paste block (CINEDANCE rule; see
    references/director-checklists.md).
  - `out/shotlist.html` — self-contained dark director-room page: brief, style prefix,
    manifest, per-board card with copy button + localStorage checkbox. Deterministic bytes.
  - `out/manifest.json` — assets + statuses + which boards use them (sorted keys).
- Asset prompts (part of `build`, no separate network command):
  - masters with `reference: null` → Nano Banana Pro **text-to-image** prompt (template by type:
    character sheet 3 views front/45°/90° in one image; product multi-view sheet; location plate);
  - masters WITH a reference and ALL `derived` → Nano Banana Pro **edit** prompt whose
    attachments are the master files (`from` list, exact order → "Figure 1", "Figure 2"...).
  - Nano Banana Pro constraints baked into templates + validate rules (from
    references/nano-banana-pro-assets.md): max 14 reference images, 4–6 is the identity sweet
    spot (WARN above 6, FAIL above 14); no seed exists → determinism = freeze master files and
    ALWAYS derive from them; each derived prompt changes ONE axis and carries an explicit
    "keep the face/logo/geometry completely unchanged" lock line; trait descriptors copied
    verbatim from the master's `desc` (trait locking); real faces referred to as
    "the person in Figure N", never by name.
  - API key: env WAVESPEED_API_KEY, else `agent-vault vault credential get WAVESPEED_MCP_KEY`.
  - Saves images to `out/assets/<id>.png`; state in `out/assets.json`
    (id → {status, prediction_id, url, file, sha256}); skip already-generated unless --force.
  - Structured JSON logs to stderr on every API call/error: {"svc":"shotlist","event":...,"err":...}.
    No secrets in logs. --dry-run prints payloads, calls nothing.

## Tests (pytest, same dir: scripts/test_shotlist.py)
- golden: fixture project.yaml → build twice → identical bytes; prompt contains prefix, beats, locks.
- validate: catches duration 30 (FAIL), beat gap (FAIL), unknown asset in uses (FAIL),
  slop word (WARN), multi-motion (WARN).
- runbook: topological order masters → derived → board_video; every board_video step has
  duration<=25 and depends on its board's derived frames; derived step attachments = its
  `from` master files in order; prompts in runbook byte-equal to out/prompts/*.
- stdlib+pyyaml only. No network anywhere in shotlist.py. No new deps.

## Final prompt template (from references/seedance-25-prompting.md — read it before coding)
Board prompt structure (official BytePlus formula + ledger pattern), assembled in this order:
1. One-sentence summary (subject + event).
2. Reference ledger — one line per attachment: `@Image1 defines <asset role>; do not inherit <what to ignore>.`
3. Style/camera block (global style prefix, ONE dominant camera move per beat).
4. Timed beats: `0-8s: ...` each ending with a VISIBLE end state; beats tile 0..duration.
5. Consistency block (verbatim identity descriptors + exact counts: "one woman, one mug").
6. Audio line (attached track or diegetic; always end with "no subtitles, no BGM" unless track given).
Validate: total words 150–300 for a 20–30s board (WARN outside); no negative prompts other than
subtitles/BGM; exact-count declarations for people/products present.

## Higgsfield surfaces (runbook `surface` values)
- `nano-banana-pro` → `/ai/image?model=nano-banana-pro` — all asset steps; after each MASTER,
  runbook adds action "Save to Elements" (characters/locations/props) for cross-generation reuse.
- `seedance-2.5` → `/ai/video?model=seedance_2_5` (4–30s) — DEFAULT for board videos (25s ok).
- `cinema-studio` → optional variant per board (`board.surface: cinema-studio`); CS 2.0 caps at
  12s/generation and CS 3.x cap is UNVERIFIED → validate FAILs duration>12 on this surface unless
  `--allow-unverified`; CS 3.0/3.5 refuse external uploads (assets born in-studio) — runbook
  notes this and routes asset attachment via Elements/Soul where possible.

## Non-goals
- No Seedance API calls, no Higgsfield automation, no framework, no async, no retries beyond
  simple poll timeout, no image diffing.
