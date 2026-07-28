# SwipeFlow MCP — tool reference

Server: `swipeflow`. Qualified names: `swipeflow__<tool>`.

All tools are **read-only**. Scopes seen in a healthy session: `profile:read`,
`pieces:read`, `albums:read`, `assets:read`, `analysis:read`.

## ID shapes (single source of truth)

| Source | Id form | Next tool |
|--------|---------|-----------|
| `search` result `id` | `post:<uuid>` or `album:<uuid>` | `fetch` with that full `id` |
| `list_pieces` / `get_album` piece `id` | bare `<uuid>` | `get_piece` with `postId` |
| `list_albums` album `id` | bare `<uuid>` | `get_album` with `albumId` |
| App URL | `https://app.swipeflow.com/post/<uuid>` | strip to bare uuid → `get_piece` |

Convert: `post:UUID` ↔ `UUID` by adding/removing the `post:` prefix. Same for `album:`.

## Tools

### whoami

No params. Returns connected account, plan, scopes, tool list. Use as auth smoke test.

### search

| Param | Required | Notes |
|-------|----------|-------|
| `query` | yes | Free text: niche, offer, hook language, author name |
| `limit` | no | 1–100, default 10 |

Returns catalog hits: `id` (`post:`/`album:`), `title`, `url`, light `metadata`
(type, author, niches, tags, avatar/mechanism/hook if filled).

Best for exploratory swipes and deep-research style prompts.

### fetch

| Param | Required | Notes |
|-------|----------|-------|
| `id` | yes | Exact `search` id, e.g. `post:<uuid>` |

Returns a flat text block (title, author, structure labels, full transcription).
Good for one-shot hydrate after search. Payload can be very large.

### list_pieces

| Param | Required | Notes |
|-------|----------|-------|
| `query` | no | Text filter |
| `author` / `authorId` | no | Name, username, email, or id |
| `niches` | no | string[] |
| `types` | no | string[] e.g. `vsl`, `anuncios` |
| `tags` | no | string[] |
| `includePrivate` | no | default false |
| `includeHidden` | no | default false |
| `limit` | no | 1–100, default 25 |
| `cursor` | no | pagination; response may include `next_cursor` |

Returns structured pieces (metadata, tags, niches, assets summary,
`transcription_available`, often-empty `structure`). Prefer over `search` when
filters are known.

### get_piece

| Param | Required | Notes |
|-------|----------|-------|
| `postId` | yes | bare UUID |
| `includeTranscript` | no | default true |
| `includeAssets` | no | default true |

Canonical hydrate for known UUIDs. Prefer when you need assets + structured
fields, not only the flat `fetch` text.

### list_albums

| Param | Required | Notes |
|-------|----------|-------|
| `query` | no | |
| `owner` / `ownerId` | no | |
| `includePrivate` | no | default false — set true for own private collections |
| `limit` / `cursor` | no | |

### get_album

| Param | Required | Notes |
|-------|----------|-------|
| `albumId` | yes | bare UUID |
| `limit` | no | pieces to include, default 100 |

### list_assets

| Param | Required | Notes |
|-------|----------|-------|
| `postId` | no | scope to one piece |
| `author` / `authorId` | no | |
| `query` | no | |
| `limit` | no | default 25 |

Asset `kind` values seen in the wild: `content`, `thumbnail`, `video`,
`attachment` (often Facebook Ads Library or offer links embedded in URL fragments).

### analyze_user_pieces

| Param | Required | Notes |
|-------|----------|-------|
| `author` / `authorId` | no* | name, username, email, or id |
| `niche` | no | e.g. `emagrecimento` |
| `query` | no | |
| `limit` | no | 1–200, default 100 |

Aggregates formats, avatars, mechanisms, hooks, CTAs, editing, recurring words.
**Permission:** analyzing *other* users may require admin/equipe — on rejection,
synthesize patterns manually from a hydrated shortlist.

## Field map (piece)

Useful fields for briefs:

- Identity: `id`, `title`, `author.username` / `full_name`
- Taxonomy: `type[]`, `tags[]`, `niches[]`, `primary_niche`, `language`
- Structure (often empty strings): `avatar`, `mechanism`, `big_idea`, `hook`,
  `cta`, `editing_style`
- Body: `original_transcription` / fetch `text`, `transcription_available`
- Media: `assets[]` with `kind` + `url`
- Social proof lite: `metrics.views`, `traffic_source`

## Practical defaults

| Job | Call |
|-----|------|
| Explore a niche | `search` query=niche, limit 10 |
| Filter VSLs by tag | `list_pieces` types=`["vsl"]` tags=`[...]` |
| Deep dive 3 winners | 3× `get_piece` or `fetch` in parallel |
| Private collection | `list_albums` includePrivate=true → `get_album` |
| Just video URLs | `list_assets` or `get_piece` includeAssets=true |
