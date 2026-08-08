# Patchright automation spike — Higgsfield (2026-08-07)

Why this exists: the Codex in-app browser (`browser_use`) executed the first real production
run correctly but too slowly — every click is a round trip through an LLM. This spike proved
that **patchright** (stealth-patched Playwright) can drive higgsfield.ai directly from Python,
fast and deterministic. The executor built on these findings lives in
`scripts/higgsfield_driver.py`.

Spike code and screenshots: `/root/marketing/tmp/higgsfield-spike/` (scratch — not versioned).
Scope of the spike: surface `/ai/video`. **Cinema Studio was NOT exercised by the spike** —
its UI truths come from the Codex run (`references/teste-forca-movimento-aprendizados.md`)
and its selectors must be re-confirmed under patchright in the driver.

Labels: `field-verified` = observed live in the spike; overrides research on conflict.

## Setup that works (field-verified)

- `patchright` in a venv (`tmp/higgsfield-spike/.venv`), sync API, bundled Chromium.
- **Headful under Xvfb**, never `headless=True` — the whole point is looking like a real browser.
- **Persistent profile**: `launch_persistent_context(user_data_dir="profile/")` keeps the
  Clerk session and device fingerprint stable across runs.
- Context: viewport 1440×900, `locale="pt-BR"`, `timezone_id="America/Sao_Paulo"`,
  `--disable-blink-features=AutomationControlled`.
- One persistent tab, small actions — same rule as the Codex run (field-verified there).

## Anti-detection results (field-verified)

- JS markers clean: `navigator.webdriver` false, no `__pwInitScripts` / `__playwright` /
  `__playwright_builtins__` leaks.
- bot.incolumitas.com behavioral test: no automation verdict triggered (see
  `shots/incolumitas-verdict.png`).
- higgsfield.ai home and `/ai/video?model=seedance_2_5`: HTTP 200, **no DataDome /
  Cloudflare challenge markers** in DOM (`datadome`, `captcha-delivery`, `cf-chl`,
  `turnstile` all absent).

## Login: cookie import (field-verified) — `import_login.py`

- Source: Cookie-Editor JSON export from the operator's real browser → `cookies.json`.
- **Exclude fingerprint-tied cookies** (`datadome`, `__cf_bm`, `_cfuvid`) — our browser must
  receive its own; importing them binds the session to the wrong fingerprint.
- Import via `ctx.add_cookies()` on the persistent context; map `sameSite`
  (`lax→Lax`, `strict→Strict`, `no_restriction→None`); set `expires` only for non-session cookies.
- Clerk refreshes auth in background (~10s after load). Auth liveness check: `__session`
  cookie present, no visible Log in/Sign in button.
- **Never log cookie values — names only.** Session cookies are secrets.
- If the session is dead: STOP and ask the human for a fresh `cookies.json` — never attempt
  credential login.

## Generation flow on /ai/video (field-verified) — `generate_test.py`, `generate_test2.py`

1. Model selector: `button:has-text("Model")` opens the panel; pick by visible text
   (e.g. `text=Seedance 2.0 Mini`). Verify the button text shows the intended model
   **immediately before each Generate** — the UI rehydrates settings.
2. **Unlimited toggle**: find via `[role="switch"]` / `[aria-checked]` whose container text
   contains "nlimited"; read/click by index; confirm `aria-checked="true"` after toggling.
3. **Cost guard**: read the Generate button and its visible numeric leaves; a non-zero
   current credit price ABORTs — never spend credits silently. On Cinema Studio,
   Unlimited may show a struck-through old price plus a current `0`; accept that exact
   free markup only. Missing/unreadable price markup also ABORTs.
4. Prompt box: first **visible** `[role="textbox"], textarea`. On `/ai/video` it is the left
   panel editor; `press_sequentially(text, delay=5)` for contenteditable, `fill()` for textarea.
5. Click Generate, then watch: `page.on("response")` for POSTs (log URL + status only),
   body text flags (`captcha|verify|403|error|failed|queued|generating|insufficient`),
   screenshots after 15s / 40s.

## UI discovery techniques (field-verified) — `discover_settings.py`, `discover2.py`

- Settings buttons are labeled by current value: `button:has-text("5s")`,
  `button:has-text("720p")`, `button:has-text("Seedance 2.5")` — click to open, read the
  popover items from `[role="menu"]/[role="listbox"]/[role="dialog"]/*popover*/` visible nodes.
- Switches inventory: `[role="switch"], [aria-checked]` + nearest container `innerText`
  as the label.
- Prefer attribute/text checks over screenshots (heavy); screenshot on failure and at
  milestones only.
- `page.keyboard.press("Escape")` closes panels reliably.

## Logging convention (keep in the official executor)

- One JSON line per event to stdout: `{"svc": "...", "event": "...", ...}`, `err` on errors,
  opaque IDs only — no cookies, tokens, or prompt-content beyond what the runbook already has.

## Cinema Studio selectors (field-verified 2026-08-07, `discover_cs*.py`)

Discovery technique that works inside CS: tag the generator-bar container via JS (walk up
from the visible `[role="textbox"]` until an ancestor contains "GENERATE", set
`data-dsc="bar"`), then probe **scoped** to it. Global `button:has-text(...)` is dangerous
here — the discount banner matches "New"/"Unlimited" and navigates to `/pricing`, and the
top nav has its own "Image"/"Video" links.

- **Entry**: top-nav "Cinema Studio" → `/generate`. Project URL shape:
  `/generate/@<user>/<project-slug>`. Enter a project by clicking its **name**, never a
  "New"/"Create" button near the banner.
- **Mode switch**: small vertical Image/Video panel next to the bar, **outside** it; locate
  by text exact `Image`/`Video` filtered by Y-proximity to the bar. The bar rehydrates in
  the last-used mode — always verify which mode is active after load.
- **Video-mode bar, left→right** (indices from `BAR_DUMP_JS`):
  `i0` prompt textbox (placeholder "Describe your scene - use @ to add characters & locations" — in
  CS the **first** visible textbox is the prompt, not the second as on /ai/video);
  `i1` **asset selector** (icon, no text/aria — click by index);
  `i2`/`i3` **model** ("Cinema Studio 3.5" button + chevron) → popup lists CS 3.5/3.0/2.5,
  Seedance 2.5 (NEW, 720p, 4s–30s), Seedance 2.5 Edit, Seedance 2.0 Mini (UNLIMITED) etc.,
  each tagged UNLIMITED or nothing (credit-priced);
  `i4` **aspect** (button text = current value, `Auto` default) → Auto/1:1/3:4/9:16/4:3/16:9/21:9;
  `i5` **resolution** (`1080p`) → 480p/720p/1080p/4k;
  `i6` **duration** (`8s`) → popup shows current value (slider/stepper, set 4–30s);
  `i7`/`i8` quantity stepper `aria-label="Decrement"`/`"Increment"` (display `1/4`);
  `i9` **audio toggle** (button text `On`/`Off`);
  `i10` **GENERATE** — a non-zero current price means credit mode; Unlimited's struck
  old price plus current `0` is the only numeric markup accepted by the cost guard.
- **No explicit T2V/I2V/R2V control exists in the CS bar** — mode is implicit in the model
  (Seedance 2.5 vs 2.5 Edit) and attachments. The driver maps runbook `params.mode` to
  model-choice + attachments, not to a UI toggle.
- **Asset selector panel** (`i1`): sections Uploads / Elements / **Image Generations** /
  Video Generations / Liked, then **Projects** (this project's assets). **Check eligibility
  lives here**: per-element "Check eligibility" buttons under My Elements, alongside the
  Image Generations section (matches the field note "Image Generations > Check eligibility").
- **Image-mode bar**: prompt textbox ("Describe what you want to create..."), 2 icon buttons,
  model preset button (e.g. "Cinematic Cameras") → full image-model list incl. **Nano Banana
  Pro (UNLIMITED)**, aspect (`16:9`) → 1:1/3:4/2:3/9:16/3:2/4:3/16:9/21:9, resolution (`2K`)
  → 1K/2K/4K, variations `1x1` (latin x!), quantity stepper Decrement/Increment (`1/4`),
  camera preset card, GENERATE; apply the same current-price cost guard.
- A promo popup ("Win credits…") overlays the bar on load — dismiss via its close button
  before probing.

## Still open after CS discovery

- **Prompts must not carry logical asset IDs.** The old builder emitted `@char_paulo` /
  `@loc_studio` in prompt text — names that exist nowhere in the CS UI, which is exactly how
  the Codex operator ended up fuzzy-matching the wrong `@` reference. Builder fix (phase 2):
  prompts reference attachments only as "Figure 1 / Figure 2…" in runbook `attachments`
  order, and the executor attaches by the recorded `asset_name_in_ui` from the Projects
  section — never by typing `@` + a guessed name.
- **Check eligibility — exact location**: asset panel → **Image Generations** tab → hover a
  card → "Check eligibility" overlay button on the card (also present on Elements cards).
- **Asset library page** (`/asset/all`, top-nav "Assets"): sidebar has a **folder per
  project** with counts; folder view lists the project's images AND videos (play-icon
  cards) — a good candidate for the render-download flow.
- **New project dialog**: single text input (placeholder "My project") + "Create" button
  (+ "Upgrade" upsell). Opened from "Create new project" on the CS landing project list.
- **`@` mention**: typing `@` in the prompt on the CS landing produced NO dropdown — the
  mention flow may only trigger inside a project context or with more characters. The
  driver should not rely on `@` at all (attach via the panel instead).
- **Attach mechanics — partially mapped**: panel → Image Generations tab shows every
  generated image; clicking the bare `<img>` times out (hover overlay intercepts) — the
  driver must click the **card wrapper** (or hover first, then click). What the chip looks
  like after a successful attach is still unverified (passes kept missing the real card).
- **Download flow**: still unverified — folder cards on `/asset/all` show no action
  buttons without hover; likely hover-actions or a lightbox. One supervised pass will
  close this and the attach-chip question together.
- **Project creation**: dialog mapped; actual create+rename not yet exercised end-to-end.
- Long-run stability: session expiry mid-run, DataDome challenges appearing after N jobs.
- Plan state note: Seedance 2.5 showed tagged NEW but **not** UNLIMITED in this account's
  model list (only 2.0 Mini/Enhanced 2.0 Fast were UNLIMITED) — confirm the Unlimited
  entitlement before relying on the cost guard passing for 2.5.
