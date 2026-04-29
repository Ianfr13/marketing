# Constraints (synthesized from SPECs)

> Sources: DESIGN.md, ORCHESTRATION.md, copy-agent.spec.md, design-agent.spec.md,
> research-agent.spec.md, lib/README.md, plus the four implementation plans.

---

## CON-tech-stack — Python 3.11 + named runtime dependencies

- source: 2026-04-25-generate-ad-foundation.md (Tech Stack); 2026-04-26-pipeline-deterministic.md
- type: nfr
- content:
  - Python 3.11 (no 3.12+ features)
  - `jsonschema>=4.18` (Draft 2020-12)
  - `PyYAML`
  - `httpx>=0.27`
  - `aiofiles>=23`
  - `pytest`, `pytest-asyncio` (asyncio_mode=auto)
  - Pillow (AR check), `easyocr` (OCR PT-BR)
  - `google-genai` (Gemini)
  - Existing `scripts/generate.py` (Nano Banana Pro / Wavespeed wrapper) — do NOT modify, only wrap via `ImageProvider`
  - venv pinned to `/root/projects/marketing/.venv-nanobanana/bin/python` for tests
  - `pytest filterwarnings = ["error"]` — warnings are failures

## CON-budget — external API budgets per campaign

- source: ORCHESTRATION.md §3, §16.1
- type: nfr
- content:
  - Apify: target $14, hard cap $25 (Reclame Aqui completo)
  - Gemini Flash: target $0.30, hard cap $1.00
  - Wavespeed (~2128 imgs × $0.005): target $11, hard cap $25
  - Total external: target $25, hard cap $50
  - Alert at 80% of target, block at 120% absent `--allow-overrun=<provider>:<usd>`
  - Anthropic costs are NOT tracked here (D-023)

## CON-sla-research — Phase 1 latency + quality

- source: ORCHESTRATION.md §3
- type: nfr
- content:
  - Latency total: target 45 min standard / hard cap 60 min
  - Quotes finais: target ≥145 / cap ≥100
  - Personas identificadas: target ≥2 / cap ≥1

## CON-sla-copy — Phase 3a latency + tokens

- source: ORCHESTRATION.md §3
- type: nfr
- content:
  - Latency per cell: target 30s / cap 180s
  - Token input per invocation: target 20k / cap 32k
  - Token output: target 4k / cap 8k
  - Cost per cell (Opus 4.7): target $0.50 / cap $1.00
  - Total 132 cells: target $66 / cap $130
  - Discrepancy self vs external: target <5% / cap <15% (above triggers spec revision)

## CON-sla-design — Phase 3b latency + tokens

- source: ORCHESTRATION.md §3
- type: nfr
- content:
  - Latency per cell: target 20s / cap 120s
  - Token input: target 12k / cap 20k
  - Token output: target 3k / cap 6k
  - Cost per cell: target $0.30 / cap $0.60
  - Total ~130 cells (P0.6): target $15 (with cache) / cap $40
  - Contrast: AAA preferable, AA mandatory

## CON-pt-br-only — output language is PT-BR

- source: research-agent.spec.md §3.3; copy-agent.spec.md §3.6 (C12); DESIGN.md validate.py
- type: nfr
- content:
  - All copy `text_lock` strings must pass PT-BR charset validation (C12)
  - `pt-br-exceptions.txt` whitelists allowed loanwords (e.g., "feedback", "checklist")
  - Research drops non-PT quotes via `langdetect`
  - PT-PT (European Portuguese) quotes flagged but kept
  - Post-image OCR validates rendered text is PT-BR

## CON-quote-volume-balance — sentiment buckets ≥60% target

- source: research-agent.spec.md §3.6
- type: schema (research output)
- content:
  - Target: 50 dor + 30 desejo + 30 objeção + 20 prova + 15 mito = ~145 quotes
  - Each bucket must achieve ≥60% of target or pipeline blocks
  - Bucket vazio = pipeline halt (copy-writer cannot cover all cells)

## CON-quote-length — 40 chars minimum, 500 chars truncation

- source: research-agent.spec.md §3.4
- type: schema (research)
- content:
  - Bruta < 40 chars: dropped (lixo: "Top!", "+1", "Adoro")
  - Bruta > 2000 chars: truncated to first 500 + "[…]" (long reviews pollute embedding)

## CON-dedup-cosine — cosine ≥0.92 dedup threshold (research)

- source: research-agent.spec.md §3.5
- type: schema (research)
- content:
  - `classify_quotes.py` dedups via cosine ≥0.92 (Gemini embedding-004)
  - Re-run with 0.88 if obvious duplicates escape
  - copy-writer anti-redundancy uses cosine ≤0.85 within batch

## CON-lgpd — no PII in cache global

- source: research-agent.spec.md §3.1
- type: nfr (compliance)
- content:
  - Reviews ML/Amazon/Reclame Aqui keep public nickname (already public)
  - Reddit/YouTube/TikTok save only hash of username
  - Reclame Aqui: keep public complaint number; strip CPF/RG/email/phone via regex BEFORE storage
  - `cache_safe == true` is required to write to `references/research_global/`

## CON-attribution — uso_permitido per source

- source: research-agent.spec.md §3.2
- type: schema (research)
- content:
  - verbatim: ML review, Amazon review, Google Maps review, Reddit anonymous
  - parafraseado: Reclame Aqui complaint, YouTube/TikTok/Instagram comment, Reddit identified
  - Paraphrase: ≥40% word change, executed by research-agent (not delegated)

## CON-format-schemas — polymorphic by aspect ratio + 12 family bases

- source: DESIGN.md §0.1 L2, §8
- type: schema (format)
- content:
  - Each `<formato>.schema.json` declares `composition.<AR>` for accepted ARs
  - 12 base schemas (price-base, feature-base, carousel-base, meme-cartoon-base, meme-photo-base, testimonial-base, generic-base, text-heavy-base, …) hand-authored
  - 432 format schemas auto-generated by `scan_formats.py` then sample-reviewed
  - `<ID>.schema.json` uses `"allOf": [{"$ref": "../bases/<base>.schema.json"}, {…overrides}]`
  - Each schema declares `text_lock` AND `text_lock_overrides_schema` (D-018)
  - Aspect ratios canonical per placement (D-015) — orchestrator resolves before invoking design

## CON-compliance-blacklist — unified hardcoded + product-declared

- source: ORCHESTRATION.md §10; copy-agent.spec.md §3.1
- type: api-contract (compliance)
- content:
  - HARDCODED_BLACKLIST_BR = ["cura", "previne", "trata", "100% garantido", "sem efeito colateral", "milagre", "milagroso", "mágico", "infalível", "comprovadamente cura", "elimina permanentemente", "para sempre"]
  - MINIMUM_SUPPLEMENT_BLACKLIST adds: "elimina", "permanente", "garantida"
  - Effective list = HARDCODED ∪ MINIMUM_SUPPLEMENT (when categoria=suplemento) ∪ produto.compliance.claims_proibidos
  - Single function `get_claims_proibidos_efetivos()` in `references/compliance/blacklist.py`
  - Both copy-writer self-validation AND `validate_copy_external.py` import the same function (B3 unification)
  - ANVISA detalhado NÃO incluído (D-047 operator override)

## CON-wcag-contrast — AA mandatory, AAA preferred

- source: design-agent.spec.md §3.2; ORCHESTRATION.md §3
- type: nfr (a11y)
- content:
  - WCAG AA: text vs background ≥ 4.5:1 (body), ≥ 3:1 (large text)
  - WCAG AAA preferred: ≥ 7:1 (body), ≥ 4.5:1 (large)
  - `validate_design_external.py` recalculates ratio (does not trust agent self-report)
  - `cielab_distance` ≥15 from forbidden palette colors

## CON-hook-placement-table — compatibility per ORCHESTRATION.md §8

- source: ORCHESTRATION.md §8
- type: api-contract (orchestration)
- content:
  - 11 hooks × 6 placements compatibility matrix
  - ✓ compatible / ⚠ degraded / (implicit) incompatible
  - copy-writer receives placement, self-validates, emits `placement_compatibility: compatible|warning`
  - `incompatible` cells emit ZERO candidates + `celula_problematica` with reason
  - External validator can accept warning + flag, or reject

## CON-aspect-ratio-table — canonical per placement

- source: ORCHESTRATION.md §9
- type: api-contract (orchestration)
- content:
  - ig_feed → 4:5 (default), 1:1 accepted
  - ig_stories → 9:16
  - ig_reels → 9:16
  - ig_square → 1:1
  - fb_feed → 4:5 (default), 1:1, 16:9
  - fb_marketplace → 1:1 (default), 4:5
  - tiktok → 9:16
  - yt_shorts → 9:16
  - Resolver: `resolve_aspect_ratio(placement, format_schema)` returns intersection-first AR

## CON-tool-use-schema — agent-tools.json is the contract

- source: DESIGN.md §0.2 B8; ORCHESTRATION.md §6; agent specs §0.1
- type: api-contract
- content:
  - JSON Schema for `emit_research_results`, `emit_copy_candidates`, `emit_design_candidate`
  - Anthropic API enforces schema (when called via API; D-023 pivot routes through Task tool but the schema continues to validate via `validate_*_external.py`)
  - `additionalProperties: true` bugs in lines 252, 257, 371 fixed via `oneOf` referencing schema-base (P0.1)
  - `anyOf` rastreabilidade misplacement fixed by moving to root of subschema (P0.2)
  - `cost_usd` fields use `^\d+\.\d{4}$` Decimal-string pattern (D-033)

## CON-pipeline_state-schema — Draft 2020-12, additionalProperties:false

- source: foundation plan §4.5; foundation-remediation T1; lib/README.md
- type: schema (pipeline_state)
- content:
  - Draft 2020-12 strict mode
  - `additionalProperties: false` on `$defs/phase` and `$defs/cell.lock` (T1 closes float-backdoor)
  - `cost_usd`: string matching `^\d+\.\d{4}$`
  - Phase status enum: pending | in_progress | completed | failed
  - Cell status enum: drafted | copy_in_progress | copy_emitted | copy_validated | copy_approved | design_in_progress | design_emitted | design_validated | design_approved | built | generated | image_validated | failed | manual_fallback
  - `_warning` field reserved for human-readable banner
  - `_checksum_sha256` mandatory

## CON-context-schema — context.yaml validated against context.schema.json

- source: pipeline-hardening plan Task 2
- type: schema (context)
- content:
  - Draft 2020-12, `additionalProperties: false` at every level (D-043)
  - Required blocks: campanha, produto, briefing, criativos
  - Each criativo: id (regex), copy_id (regex `^COPY_\d+$`), design_id (regex `^DESIGN_\d+$`), formato (regex)
  - Path-traversal prevented at schema level: copy_id/design_id/criativo_id are pattern-bounded slugs (D-040)
  - Hash field `campanha.hash` sha256

## CON-task-batch-size — Claude Code Task harness ~10 parallel

- source: ORCHESTRATION.md §13.1
- type: protocol
- content:
  - Skills can dispatch up to ~10 Task invocations per response (Claude Code internal limit)
  - Larger batches go in waves
  - Recommended: skill `superpowers:dispatching-parallel-agents` for orchestration

## CON-external-rate-limits — Apify/Gemini/Wavespeed semaphores

- source: ORCHESTRATION.md §13.2
- type: protocol
- content:
  - research_apify: 10 concurrent (Apify free tier ~25 RPM)
  - research_gemini: 20 concurrent (Gemini 2.0 Flash 2000 RPM)
  - wavespeed_generation: 8 concurrent (already proven in legacy generate_batch.py)
  - 429 backoff: initial 1000ms → max 30000ms, jitter, 5 retries
  - Strategy: semaphore-based (in `scripts/orchestration/external_rate_limiter.py`)

## CON-circuit-breaker — 5 failures in 60s → 5min pause

- source: ORCHESTRATION.md §13.3
- type: protocol
- content:
  - Triggers per-provider (Apify, Gemini, Wavespeed)
  - 5 consecutive failures within 60s → pause provider for 5min
  - Notifies subagent; subagent decides wait/abort that cell
  - Pipeline continues for other cells
  - SyncExternalGuard persists state across processes (D-034)

## CON-atomic-write-pattern — tmp + fsync + rename + dir-fsync

- source: pipeline-hardening Task 1; D-036
- type: protocol
- content:
  - Write to `<dir>/.<name>.tmp.<host>.<pid>.<nonce>` (collision-safe)
  - `os.fsync(fd)` before close
  - `os.rename(tmp, target)` (atomic on same fs)
  - `os.fsync(parent_dir)` so rename survives power loss
  - Concurrent writers safe — last writer wins, no partial state

## CON-flock-mutual-exclusion — pipeline_state + run_tasks workspace lock

- source: foundation plan §4; D-039
- type: protocol
- content:
  - `pipeline_state.json` writes guarded by per-state flock
  - `run_tasks.py` acquires workspace-level flock — only one executor charges providers per workspace at a time
  - Lock TTL 5 min on cell-level locks (orchestration §4 race conditions)
  - Lock holder identifies via `holder_label` argument

## CON-tdd-baseline — test counts per phase

- source: foundation plan; foundation-remediation; pipeline-deterministic; pipeline-hardening
- type: nfr
- content:
  - Foundation: 90 tests (baseline)
  - Foundation Remediation: 90 → ~117 (no regressions)
  - Deterministic Pipeline: 117 → 160 (no regressions)
  - Hardening: 160 → 166+ (no regressions)
  - All phases: every plan task = TDD red→green→commit
  - Filterwarnings=error active throughout

## CON-conventional-commits — commit prefix discipline

- source: all 4 plans (Conventions sections)
- type: protocol
- content:
  - feat: new module
  - fix: bug fix
  - test: test-only changes
  - docs: docs-only
  - refactor: structure without behavior change
  - chore: tooling
  - BREAKING: only when public API changes incompatibly (D-031 was such a case)
  - One issue per commit unless plan explicitly groups
