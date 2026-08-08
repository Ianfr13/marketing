# Spec — deterministic shotlist pipeline (seedance-shotlist-director)

## Goal
One CLI, `scripts/shotlist.py`, inside the skill root.
Same input file → byte-identical prompts every run. No LLM in the loop for prompt assembly.
EVERYTHING renders on Higgsfield (no WaveSpeed, no APIs — Higgsfield has no official API).
Execution model:
1. `shotlist.py` (deterministic, no network): validates the project file and builds ALL text —
   board prompts, Nano Banana Pro asset prompts (masters + opt-in derived), shotlist.html,
   and a machine-readable **runbook** for the browser operator.
2. **Patchright is the operator**: `scripts/run_higgsfield.sh` launches the deterministic
   `scripts/higgsfield_driver.py` in one persistent Chromium profile. It drives the Cinema
   Studio **Image** and **Video** tabs, downloads outputs to `out/assets/` and `out/renders/`,
   and updates `out/state.json`.

**Field-verified truths** (first production run, 2026-08-07) live in
`references/teste-forca-movimento-aprendizados.md` and **override** research when in conflict
(e.g. Cinema Studio **does** run Seedance 2.5 at 25s). Precedence:
`field-verified` > `official` > `platform` > `community`.

### Runbook (out/runbook.json + out/runbook.md)
Ordered steps with dependencies; Patchright never invents content — it pastes verbatim:
- step kinds: `project` | `master` | `derived` | `check_eligibility` | `board_video`
- step: {id, kind, surface, attachments, prompt, params, save_as, depends_on, accept, post_actions?}
- **Order:** `project_create` → masters (Image tab) → derived (opt-in) → `check_eligibility` (once)
  → board videos. A step only runs when its depends_on files/steps are done.
- **params.duration** for board_video is the **computed or explicit per-board duration** —
  configure that value in the Higgsfield UI at dispatch time (never a global project duration).
- Asset params: `{aspect_ratio, resolution: 2k, quantity: "1/4"}`.
- Board params: `{duration<=25s, model, mode?, pace?}`; the Patchright CS gate requires
  `T2V` with 0 attachments, `I2V` with exactly 1, or `R2V` with at least 1.
- `out/state.json`: top-level `project_name` / `project_url` / `project_slug`; per step
  `{status: pending|done|failed, output_file, note, takes, retryable, asset_name_in_ui?}`;
  Patchright updates after each step. A failure after a confirmed job is not retryable because
  its output may already exist. Failed accept-check → mark failed with note, move on (NSFW:
  **one** retry with benign-content lock, then failed — never silently retry with a modified prompt).
- runbook.md = same plan as operator instructions (login assumed, UI path, concurrency modes,
  operator notes: single persistent tab; editor = driver-tagged `[data-dsc="prompt"]`; verify
  model text + `aria-checked` before Generate; screenshots only on failure).

## Constraints
- Max **25 seconds per board** (one generation per board).
- **`reuse: master` is the default.** Derived assets are opt-in for **material** visual change
  only (new pose/wardrobe/prop/framing the video motion cannot solve). Prompts never cite an
  attachment the board does not have.
- When derived *is* used: always Nano Banana Pro EDIT from masters, never fresh t2i of identity.
- Deterministic: stable ordering, no timestamps in outputs, same yaml → same duration/prompts.

## Input: project.yaml
```yaml
meta:
  title: str
  aspect_ratio: "16:9"
  platform: higgsfield
  speech_rate_wps:            # optional override of pace bands (words/sec)
    slow: [1.8, 2.4]
    normal: [2.4, 3.0]
    fast: [3.0, 3.6]
  seedance_prompt_profile: ptbr-talking-head-v6 | null  # strict: null or this exact id
style_prefix: str | null
assets:                          # MASTERS only
  - id: char_hero                # ^(char|prod|loc|prop|audio|motion|map|video)_
    type: character|product|location|prop|audio|motion|map|video
    desc: str
    reference: path-or-url|null
    prompt: str|null
    voice: str|null              # locked voice prompt for dialogue boards
boards:
  - id: "1A"                     # unique, ^\d+[A-Z]$
    duration: 25 | null          # OPTIONAL when dialogue present (auto-compute)
    pace: slow|normal|fast       # default normal; speech-rate band + delivery descriptor
    reuse: master|derived        # default master (derived only when material change)
    talking_head: bool           # default true when dialogue present
    mode: T2V|I2V|R2V|EXTEND|REGION_EDIT|TIMESTAMP_EDIT|CAMERA_EDIT|GREEN_SCREEN
    surface: cinema-studio|seedance-2.5   # V6 talking-head requires seedance-2.5
    prompt_topic_zh: str|null    # required for V6 (e.g. 谈论55岁以后保持力量的重要性)
    prompt_location_zh: str|null # required for V6 (e.g. 演播室)
    uses: [asset ids]            # only assets actually attached — no phantom Image N
    derived: []                  # OPT-IN; empty/absent = reuse masters
      - id: frame_1A_start       # ^(frame|state|ward|edit)_
        from: [master ids]
        prompt: str
    characters: str|null
    scene: str
    locks: [str]
    dialogue:                    # when present → BR-PT speech formula in prompt
      - character: char_hero
        line: str                # words counted for duration / band validation
        action: str|null
        reaction: str|null
    action: str|null             # continuous take when beats omitted (auto-duration)
    beats:                       # optional on auto-duration; required otherwise
      - t: "00-08" | null        # omit t → proportional distribution over duration
        shot: str
        action: str
    audio: str|null
    override: str|null
```

### Dynamic duration (ITEM 16 — speech drives duration)
- Dialogue + no `duration` →
  `duration = clamp(round(words / mid_rate(pace)) + 1, 4, 25)`
  Deterministic. Unclamped > 25 → **FAIL split this board**.
- Explicit `duration` + dialogue → band-validate word count vs `duration × rate_band`
  (FAIL outside hard band ±0% after 10% margin window; WARN inside margin outside hard band).
- No dialogue → `duration` **required**.
- Beats with explicit `t` → `duration` **required**.
- Beats without `t` → distributed proportionally across effective duration.
- No beats + `action` → one continuous take over full duration.

### Speech formula (items 14–15)
Default (no special profile) — every dialogue board emits:
1. `Dialogue language: Brazilian Portuguese.`
2. Accent guardrail: `neutral Brazilian Portuguese accent — NOT European Portuguese, no foreign accent`
3. Delivery from pace: calm measured / natural conversational / brisk energetic
4. `<speaker> says in natural, conversational Brazilian Portuguese: {line}`
5. Talking-head: speech-only block + `speaks continuously; no dead air`

### Profile `ptbr-talking-head-v6` (item 18 — field-verified, direct Seedance)
When `meta.seedance_prompt_profile: ptbr-talking-head-v6` and the board is talking-head +
dialogue:
- **Required:** `surface: seedance-2.5`; exactly one character + one location in `uses`;
  exactly one `dialogue` entry whose `character` is that character; non-empty
  `prompt_topic_zh` + `prompt_location_zh`; dialogue line NFC, no leading/trailing
  whitespace, no literal `{`/`}` braces.
- **Prompt:** minimal Chinese V6 wrapper. **Authoritative artifact = exact external
  oracle bytes with NO terminal LF.** File, runbook step `prompt`, and HTML all use the
  same canonical payload (no extra LF). character must be Image1, location Image2.
- **Validate:** `dialogue.nfc_sha256` **required** (64 hex; must match NFC UTF-8 SHA-256 of
  the line — post-human-approval invariant). Domain 17-word lint is pre-approval help only
  (incomplete). FAIL `PTBR_DIACRITICS` on missing/malformed/mismatched hash or bare forms.
- **Driver:** `/ai/video?model=seedance_2_5` only when step `prompt_profile` is exact V6;
  Image Generations UUID order; enhancer `input[name=enhancePrompt]`; exact aria-label
  readback; paid credits fail-closed (pre-click `submission_unknown` arm).
- Other boards/profiles stay on the legacy Cinema path.

## Commands
- `shotlist.py validate project.yaml` → findings FAIL/WARN/INFO, exit 1 on FAIL.
  Rules: schema; unique/patterned IDs; uses-refs exist; duration<=25 (or auto); beats tile when
  timestamps present; speech split / speech rate; PTBR_DIACRITICS (V6 profile); anti-slop WARN;
  multi-motion WARN; derived.from non-master → FAIL; missing character/product reference →
  WARN NEEDS_REFERENCE. **No** cinema-studio >12s FAIL (field-verified 25s).
- `shotlist.py build project.yaml -o out/` → deterministic outputs:
  - `out/prompts/<board>.txt` — full paste block (legacy: style + scene + ledger + speech +
    beats + consistency; V6 talking-head: Chinese wrapper only). Mode/duration/model are UI
    params in the runbook only.
  - `out/shotlist.html`, `out/manifest.json`, `out/runbook.json`, `out/runbook.md`, `out/state.json`
  - Asset prompts under `out/prompts/assets/`

## Tests (pytest: scripts/test_shotlist.py)
- golden: fixture project.yaml → build twice → identical bytes.
- validate: duration 30 FAIL; beat gap FAIL; unknown asset FAIL; CS 25s OK; speech split FAIL;
  no-dialogue without duration FAIL; auto-duration determinism; speech formula present.
- runbook: project → masters → derived? → eligibility → board_video; Image tab not Elements;
  computed per-board duration in params.
- stdlib+pyyaml only. No network in shotlist.py.

## Higgsfield surfaces (runbook `surface` values)
- `nano-banana-pro` → project **Image** tab (Nano Banana Pro, 2K, quantity 1/4); reuse via
  project asset selector. Elements only when uploading a local file.
- `cinema-studio` → top-menu Cinema Studio (default board surface); **field-verified Seedance
  2.5 at 25s/720p/16:9**.
  Project-first + Check eligibility once before first video.

## Non-goals
- No Seedance API calls, no framework, no async, no retries beyond the NSFW one-shot policy,
  no image diffing.

## Monitor page (live progress) — out/monitor.html

`build` also emits `out/monitor.html`, a self-contained dark page (inline CSS/JS, no deps)
that polls `state.json` every 3s (fetch + no-store) and renders:
- **Header totals**: N boards total · done · generating · failed · pending; overall elapsed
  time and ETA (average of finished board durations × remaining).
- **Now generating**: current step id (board or asset), its prompt name, attachments count,
  duration param, elapsed time since `started_at` (live ticking).
- **Timeline table** (one row per step, ordered like the runbook): id · kind · status badge
  (pending/generating/done/failed) · takes · generation time (finished_at − started_at) ·
  note (NSFW retry, accept-check failure, etc.). Failed rows highlighted; done rows show
  output file name.
- Works via `shotlist.py serve out/` — thin stdlib `http.server` wrapper with no-cache
  headers (fetch on file:// is blocked by browsers, so serving is required for live mode).
State contract additions (operator MUST record): per step `started_at` / `finished_at`
(ISO-8601 UTC) when it starts/ends a generation, `takes` increment per attempt. Runbook.md
gains one line in the operator loop: update state.json BEFORE clicking Generate (started_at)
and on terminal status (finished_at + status + note). monitor.html embeds nothing dynamic at
build time — it is deterministic bytes; all live data comes from state.json.
