# SwipeFlow — search recovery & niche discovery

Load this when `search` / `list_pieces` returns **empty**, **off-niche garbage**,
or when the user asks for hooks/mechanisms in a **health/nutra** niche (dor
articular, diabetes, memória, etc.).

## Failure pattern

**Natural-language niche phrases and loose `list_pieces` text filters fail** —
they either return zero hits or rank unrelated VSLs. Agents then hydrate junk
or report “library empty” incorrectly.

## Verified recovery (dor articular, 2026-07-21)

| Attempt | Tool | Result |
|---------|------|--------|
| `search` query=`dor articular VSL joelho` | empty | dead-end |
| `search` query=`joint pain arthritis knee` | empty | dead-end |
| `list_pieces` niches=`["Saúde"]` types=vsl | empty | dead-end — wrong niche string |
| `list_pieces` query=`articular` or `joelho` types=vsl | **unrelated** VSLs (copy trading, feng shui, emagrecimento) | dead-end — fuzzy text match is not niche-safe |
| `search` query=`artrose` | **on-niche hits** with avatar/mechanism/hook filled | golden path |
| `list_pieces` query=`artrose` | same on-niche catalog | golden path |
| `list_albums` query=`dor` | albums Artro100, Bonoflex, Nooro joelho | alternate path |

**Passing check:** `search("artrose")` returned ≥10 pieces with niche
`Dor nas articulações / Artrite`; 6× `fetch` returned full PT-BR transcripts;
swipe brief delivered with hooks, mechanisms, sources.

## Exact niche strings (do not invent)

Use the library’s exact label when filtering. Known working values from harvest:

| User says | Try these (in order) |
|-----------|----------------------|
| dor articular, artrite, artrose, joelho | `search` `artrose` → `artrite` → title words from hits; niche string **`Dor nas articulações / Artrite`** |
| coluna / ciática | search `lombar` / `coluna`; niche **`Dores nas costas / Ciática`** |
| diabetes | search `diabetes` / `glicose` (structure often has vilão bacteriano) |
| emagrecimento | search `emagrecimento` / product name |

When `list_pieces` supports `niches`, pass the **exact** primary_niche string
from a known good hit — not a free paraphrase like “Saúde”.

## Recovery procedure

1. **Do not hydrate** empty or off-niche first pages.
2. Run **2–3 short `search` queries** in parallel using:
   - the **clinical/colloquial disease word** (artrose, artrose, neuropatia)
   - a **product/brand** if the user named one (Artro100, Destravador)
   - an **English offer name** only if BR terms failed and the niche is US
3. If still thin: `list_albums` with a short keyword (`dor`, brand, `nutra`).
4. **Validate niche** on each hit before shortlisting: `niches` / `primary_niche`
   / tags must match intent. Drop “Saúde” alone if the title is another vertical.
5. Prefer hits that already expose `hook` + `mechanism` + `avatar` in metadata —
   faster brief without full transcript for the catalog pass.

## Shortlist for “hooks + mecanismos + criativos”

When intent is mechanism research (not one offer), shortlist by **mechanism
diversity**, not only by views:

| Mechanism family (nutra/dor) | Example titles seen |
|------------------------------|---------------------|
| Proteína tóxica / proteína da dor (TNF-α) | Destravador, Artro100, Ritual Curandeira |
| Vilão oculto (fungo/parasita) | Arte Nutra (Aspergillus) |
| Segredo indígena / Amazônia | Segredo da Amazônia (óleo) |
| Ritual japonês / 32 ervas | Ritual Curandeira, Destravador |
| Desequilíbrio energético / MTC | SOS Joelhos (Qi) |
| Inflamação crônica “rápida” | Max Alívio |

Default N = 5–6 when user asks for hooks **and** mechanisms **and** creatives;
default N = 3 for a single offer angle.

## Brief shape that worked (nutra VSL)

1. Scope line  
2. Patterns table (avatar / vilão / mechanism / proof / CTA / offer type)  
3. Hooks grouped by **type** (fake news, vilão, tentou de tudo, contraste cultural, X dias)  
4. Mechanisms map (name → how it sells → offer form)  
5. Per piece: avatar, mechanism, 3–6 structure bullets, one stealable angle  
6. Sources with `https://app.swipeflow.com/post/<uuid>`  

Do **not** paste full `fetch` transcripts into the user reply.

## Album IDs seen (may grow; re-list if missing)

- Artro100 (dor articulações BR nutra): album `19d9ea14-f0da-40e5-9cdc-d3d2a0932dc7`
- Bonoflex (dor/saúde BR nutra): album `3d74b3b3-1ae2-424c-b7d3-77ae9285b4eb`
- Nooro Patella Knee Brace (EUA): album `a90ffa72-d9e4-457b-94e8-1c1cc7d64586`
