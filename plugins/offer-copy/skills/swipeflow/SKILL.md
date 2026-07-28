---
name: swipeflow
description: >
  SwipeFlow library research — search and hydrate creative pieces (VSL, ads,
  hooks, transcripts), extract patterns, and produce a swipe brief. Use when
  the user mentions SwipeFlow, swipe, peça/peças, álbum, criativos da
  biblioteca, research de VSL/hooks/CTA from the library, /swipeflow, or asks
  for hooks/mecanismos/criativos of an offer niche (e.g. dor articular, nutra)
  even without naming SwipeFlow.
---

# SwipeFlow — swipe + brief

MCP **read-only** library of creatives (peças), albums, assets, and transcripts.
Goal each run: a sourced **swipe brief**, not a dump of raw tool JSON.

**Failure pattern:** free-text niche phrases and loose `list_pieces` queries
return empty sets or off-niche junk → agents hydrate the wrong vertical or
declare the library empty.
**Verified by:** dor-articular research (2026-07-21): `search("artrose")`
returned on-niche VSLs with structure metadata; 6× `fetch` transcripts; brief
with hooks/mechanisms/sources delivered. See
[`references/search-recovery.md`](references/search-recovery.md).

Call tools as `swipeflow__<name>` via the MCP dispatch path (`search_tool` →
`use_tool` when that is the session contract). Tool params and ID formats live
in [`references/tools.md`](references/tools.md) — load it before the first call
if you are unsure which tool or id shape to use.

## Pipeline (every branch)

### 1. Scope the swipe

Lock: **intent** (hooks / full VSL / offer angles / author style), **niche**,
**format** (vsl, anuncios, …), **author** if named, **how many** pieces to deep-dive
(default 3; use **5–6** when intent is hooks + mechanisms + creatives).

**Done when:** those five are explicit (stated or clearly defaulted in one line).

### 2. Catalog — discover, do not hydrate

Pick the smallest discover tool:

| Intent | Tool |
|--------|------|
| Free-text / deep research | `search` |
| Filtered list (author, niche, tags, types) | `list_pieces` |
| Collections | `list_albums` → then `get_album` |
| Known post UUID | skip to hydrate with `get_piece` |
| Known `post:` / `album:` id from search | skip to hydrate with `fetch` |

Prefer tight limits (5–15). Use `cursor` / `next_cursor` only when the first page
is thin.

**Query heuristic (fragile):** prefer the **disease/product keyword** the library
indexes (`artrose`, brand name) over long intent phrases (`dor articular VSL
joelho`). If the first page is empty or off-niche, **stop and recover** — load
[`references/search-recovery.md`](references/search-recovery.md) and re-query
before hydrating anything.

**Validate niche before shortlist:** require matching `niches` / `primary_niche`
/ tags. A hit that only matched a substring in an unrelated title is garbage.

**Done when:** you hold a **catalog** of candidates — each with id, title, niche/tags,
type — and you have **not** pulled full transcripts yet.

### 3. Shortlist

Pick the N pieces that match the scoped intent (default 3). Prefer hits with
rich metadata or `transcription_available` when the list exposes it.

For mechanism research: shortlist by **mechanism diversity** (e.g. proteína
tóxica vs fungo vs Amazônia vs MTC/Qi vs ritual japonês), not only by views.
One line why each id was chosen.

**Done when:** shortlist ids are fixed and you can name why each was chosen in ≤1 line.

### 4. Hydrate

For each shortlisted piece, one full pull:

- Bare UUID → `get_piece` (`includeTranscript: true`, `includeAssets: true` when media matters)
- Search-style id (`post:<uuid>`, `album:<uuid>`) → `fetch`

Transcripts can be huge (hundreds of KB). **Summarize in place** — do not paste
full transcripts into the user reply or re-send them across steps. Extract:
hook (first ~15s / opening beats), avatar, mechanism / big idea, proof, CTA,
offer stack, language.

If `structure.*` fields are empty (common), derive them from the transcript —
empty structure is not “no insight”. When structure is already filled from
catalog metadata, still skim the transcript open for the real hook wording.

If transcript is missing, say so and use title, tags, assets, and description only.

**Done when:** every shortlisted piece has either a compact extraction or an
explicit “no transcript / thin metadata” note.

### 5. Brief (the deliverable)

Produce a **swipe brief**:

1. **Scope** — niche, format, intent, N
2. **Patterns** — recurring hooks, mechanisms, CTAs, proof styles across the shortlist
3. **Hooks by type** (when intent includes hooks) — fake news, vilão oculto,
   “tentou de tudo”, contraste cultural, resultado em X dias, etc.
4. **Mechanisms map** (when intent includes mecanismos) — name → how it sells → offer form
5. **Per piece** — title, author, 3–6 bullets of structure, one “stealable” angle
6. **Sources** — id + `https://app.swipeflow.com/post/<uuid>` (or album URL) for every piece used

**Done when:** every shortlisted piece appears under Sources, and Patterns cite
at least two pieces when N ≥ 2.

## Branches

### Album dive

`list_albums` → `get_album` → shortlist pieces inside → hydrate → brief.
Treat the album name/niche as the default scope. Useful when piece search is
thin; albums often group by offer brand (Artro100, Bonoflex, …).

### Author / pattern scan

`analyze_user_pieces` when the user wants aggregate patterns (formats, avatars,
hooks, CTAs, recurring words). Requires analysis scope; **other users’ accounts
may be admin-only** — if the tool rejects, fall back to `list_pieces` by author
+ hydrate a shortlist and synthesize patterns yourself.

### Assets only

`list_assets` or `get_piece` with assets — return kind + URL table (video,
thumbnail, content, attachment). No brief required unless asked.

### Auth / “what account is this?”

`whoami` once. Report account label, plan, and active scopes. Do not invent write
capabilities — current MCP is read-only (`pieces:read`, `albums:read`,
`assets:read`, `analysis:read`, `profile:read`).

## Speed rules

- **Catalog before hydrate** — never `get_piece`/`fetch` the whole result set.
- **One hydrate per shortlisted id** — reuse extraction; do not re-fetch.
- **Parallelize** independent hydrates when the runtime allows.
- **IDs:** `search`/`fetch` use `post:<uuid>` / `album:<uuid>`; `get_piece` /
  `list_*` use bare UUIDs. Strip or add the prefix when crossing tools — see
  [`references/tools.md`](references/tools.md).
- **Empty structure ≠ empty piece** — read the transcript.
- **No web scrape of app.swipeflow.com** when MCP can answer — stay on MCP.
- **Empty or off-niche first page → search-recovery**, not hydrate.

## Gotchas

- `list_pieces` **query** is not niche-safe: short Portuguese words (`joelho`,
  `articular`) can surface VSLs from other verticals. Always check
  `primary_niche` / `niches` before shortlisting.
- `niches` filter needs the **library’s exact string** (e.g. `Dor nas articulações / Artrite`),
  not a paraphrase (`Saúde` alone often returns nothing useful).
- Long natural-language queries (`dor articular VSL joelho`) and English medical
  phrases often return **empty** even when the library is full — fall back to
  disease keywords (`artrose`, `artrite`).
- `fetch` payloads can exceed hundreds of KB; never dump them into chat.
- MCP is read-only — no upload, edit, or hide of pieces.

## What didn't work

- `search("dor articular VSL joelho")` → empty (phrase too specific / not indexed).
- `search("joint pain arthritis knee")` → empty (EN not matching this catalog).
- `list_pieces` with `niches: ["Saúde"]` + types vsl → empty or useless.
- `list_pieces` with `query: "articular"` / `"joelho"` + types vsl → **wrong
  verticals** (renda extra, prosperidade, etc.) that match noise in tags/title.
- Hydrating the first page without niche validation → wasted tokens on off-niche VSLs.
