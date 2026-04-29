# Requirements (synthesized)

> No documents in the ingest set were classified as PRD. Functional requirements below are
> derived from SPEC documents (DESIGN.md, ORCHESTRATION.md, agent specs, SKILL.md) and the
> implementation plans. Each requirement is given a stable ID and traced to its source.

---

## REQ-skill-subcommands — `/generate-ad` exposes 8 explicit subcommands

- source: SKILL.md (frontmatter + body); DESIGN.md §11
- description: The skill exposes `pesquisar`, `iniciar`, `copy`, `design`, `validar`, `gerar`, `status`, `retomar` as explicit subcommands. Each validates pre-conditions from `pipeline_state.json` / `context.md.campanha.status` before running.
- acceptance:
  - `/generate-ad pesquisar "<nicho>"` invokes voice-researcher subagent and produces 7 research files
  - `/generate-ad iniciar "<slug>"` produces a `context.md` validated by `validate_spec.py` (C1–C12, C20)
  - `/generate-ad copy "<slug>"` produces `copy_bank.yaml` + `copy_bank.review.md`, gated on `voz_cliente.yaml` valid
  - `/generate-ad design "<slug>"` produces `design_bank.yaml` + `design_bank.review.md`, gated on copy_bank approved
  - `/generate-ad validar "<slug>"` runs `validate_spec.py` extended (C1–C22)
  - `/generate-ad gerar "<slug>"` runs `build_prompts.py → build_tasks.py → run_tasks.py → validate.py`
  - `/generate-ad status "<slug>"` renders `pipeline_state.json` as a table
  - `/generate-ad retomar "<slug>"` resumes from the last-completed phase/cell
  - When called out-of-order, the skill reports what's missing and offers to run the missing prerequisite

## REQ-research-agent — voice-researcher orchestrates Apify+Gemini and synthesizes 7 outputs

- source: research-agent.spec.md §1, §2, §3; ORCHESTRATION.md §2 (Phase 1)
- description: Subagent invoked once per campaign. Reads cache global, runs Apify scrape, runs Gemini classification, synthesizes voice/objections/competitors/vocabulary/metaphors/report/briefing-suggestions.
- acceptance:
  - Cache hit (<90 days) reuses without re-scraping
  - voz_cliente.yaml has ≥100 quotes with each sentiment bucket ≥60% target
  - LGPD: no PII in cache_safe outputs (CPF/email/phone regex strip)
  - Tool emit `emit_research_results` (or equivalent file emission per D-023)
  - `validate_research_external.py` passes
  - cache_safe=true required to write to global cache

## REQ-copy-agent — copy-writer fills copy_bank per cell with rastreabilidade obrigatória

- source: copy-agent.spec.md §1, §3, §5; ORCHESTRATION.md §2 (Phase 3a)
- description: Subagent invoked once per matrix cell `(persona × hook × framework × formato_familia × placement)`. Emits N copy candidates per cell, each with mandatory `rastreabilidade` (vocabulario_in tokens used + quotes_inspiradoras IDs).
- acceptance:
  - Each candidate's `text_lock` strings contain zero entries from `claims_proibidos_efetivos` (D-017 unified blacklist)
  - Each `headline` ≤ format-specific maxLength AND ≤ 40 chars hard cap (C11)
  - All `text_lock` strings pass PT-BR charset validation (C12) with `pt-br-exceptions.txt`
  - Every candidate has at least one of `vocabulario_in` or `quotes_inspiradoras` populated (C15)
  - Anti-redundancy: cosine ≤ 0.85 within batch and against `copy_bank_global.yaml` history
  - Hook×Placement compatibility flagged per ORCHESTRATION.md §8 table
  - Self-validation MUST honestly report; mentir = discrepância e re-roda
  - `validate_copy_external.py` passes (B7 enforcement)
  - For `categoria == suplemento`, MINIMUM_SUPPLEMENT_BLACKLIST included automatically

## REQ-design-agent — design-writer emits color_lock + typography + visual_anchors per (formato × hook × copy_id)

- source: design-agent.spec.md §1, §3, §5; ORCHESTRATION.md §2 (Phase 3b); DESIGN.md §0.4 P0.6
- description: Subagent invoked once per `(formato × hook × copy_id)` — NOT per placement. Composition.<AR> comes deterministically from format schema. Subagent emits ONLY color_lock, typography (visual descriptors), visual_anchors, rastreabilidade.
- acceptance:
  - All hex colors valid `^#[0-9A-Fa-f]{6}$`
  - All colors ∈ `produto.paleta.primaria ∪ secundaria` ∪ derived (≤30% luminance shift)
  - Zero colors ∈ `produto.paleta.proibidas` or CIELAB <15 from forbidden
  - Contrast ≥ WCAG AA (4.5:1 for body, 3:1 for large text); WCAG AAA preferred
  - For `categoria == suplemento` AND `funnel_stage == bofu`: at least one "action" color (red/orange saturated, L < 60) in `cta_bg`
  - `validate_design_external.py` recalculates contrast and passes
  - Typography emitted as visual descriptors (weight, case, size_relative, role) — never font-name strings
  - One emit per cell (not multiple candidates like copy-writer)

## REQ-context-schema — context.md frontmatter validated by `validate_spec.py` (C1–C22)

- source: DESIGN.md §4; ORCHESTRATION.md §2
- description: Single source of truth per campaign. YAML frontmatter validated against `context.schema.json` (Draft 2020-12). 22 cross-validation rules (C1–C22) with severity configurable per campaign for C13–C19.
- acceptance:
  - Hard-fail rules (C1–C12, C20) cannot be downgraded
  - C13–C19 + C21, C22 honor `defaults.severidade_validacao` map
  - `campanha.hash` (sha256) detects drift between context.md and tasks.md
  - All `criativos[].copy_id` resolve to approved copy_bank entries (C15)
  - Evidence links (C20) HTTP-checked strict every run
  - `additionalProperties: false` enforced at every nested level (D-043 round-2)

## REQ-deterministic-build_prompts — zero-LLM mechanical prompt generation

- source: DESIGN.md §7; pipeline-deterministic plan; pipeline-hardening plan
- description: `build_prompts.py` reads `context.md` + `copy_bank.yaml` + `design_bank.yaml` + `<formato>.md` + `<formato>.schema.json` and emits 1 .txt per criativo by mechanical substitution. Same input = byte-identical output.
- acceptance:
  - No Anthropic API call; pure Python
  - Validates text_lock/color_lock/composition against schema before substitution
  - Exits non-zero without partial writes if any validation fails
  - Path traversal guards on copy_id/design_id/criativo_id (D-040)
  - Output paths confined to `<workspace>/prompts/`
  - Atomic write per .txt (lib/atomic.py — D-036)
  - Schema-validated context (D-043)

## REQ-deterministic-build_tasks — granular tasks.md state machine

- source: DESIGN.md §7; pipeline-deterministic plan Task 5+
- description: `build_tasks.py` emits `tasks.md` with 1 task per (build-prompt, generate, validate) per criativo. Idempotent — preserves `[x]`/`[!]` state on re-run.
- acceptance:
  - 2128 criativos → 6384 tasks
  - Atomic write of tasks.md (D-036)
  - Re-run preserves prior task state (no clobber of `[x]`)
  - Schema validation rejects malformed contexts (D-043)
  - Duplicate criativo IDs rejected with explicit error (pipeline-hardening Task 8)

## REQ-deterministic-run_tasks — resumable executor with circuit breaker

- source: DESIGN.md §7; lib/README.md §"Deterministic pipeline"; pipeline-hardening
- description: `run_tasks.py` reads tasks.md, calls ImageProvider (Nano Banana Pro), saves PNG, marks `[x]` or `[!] reason`. Resumable — state lives in tasks.md.
- acceptance:
  - Workspace-level flock prevents concurrent runs (D-039)
  - Idempotency guard verifies PNG magic + IEND on "already done" tasks (D-038)
  - SyncExternalGuard charges per task with persisted breaker state (D-034)
  - Halts on `CircuitBreakerOpen`; resumes when breaker resets
  - Atomic per-task tasks.md update (D-036)
  - Original provider error preserved when breaker trips (D-044)
  - Exit code 3 priority over 1 (D-045)
  - `--max-retries N` (default 3) with error injected into next prompt
  - `--validate` runs validate_image.py inline per task

## REQ-image-validation — OCR + AR + color + PT-BR pós-imagem

- source: DESIGN.md §7 "validate.py"
- description: `validate.py` (a.k.a. `validate_image.py`) runs OCR/AR/color histogram/PT-BR check on each PNG. Failures inject error message into next prompt for retry.
- acceptance:
  - Text: easyocr extracts → char-by-char compare with `text_lock` → "SPELLING ERROR: rendered '$got', expected '$expected'" injection on mismatch
  - Aspect ratio: PIL `width/height == ar ±0.01` → "AR EXPLICIT" injection on mismatch
  - Color: 3 dominant histograms within ±tol of color_lock → "COLOR DRIFT" injection on mismatch
  - File size: `getsize() > 100KB` (corruption guard)
  - PT-BR: OCR tokens checked against PT-BR dict + `pt-br-exceptions.txt` whitelist
  - Model never inspects the image — purely mechanical rules

## REQ-foundation-pipeline_state — durable per-cell lifecycle

- source: DESIGN.md §0.4 P0.5; ORCHESTRATION.md §14; foundation plan; foundation-remediation
- description: `pipeline_state.json` per workspace, written exclusively through `PipelineState.transaction()`. Cell statuses cover full lifecycle from `drafted` to `image_validated`.
- acceptance:
  - Atomic write (tmp + fsync + rename + dir-fsync) — D-030
  - flock-based mutual exclusion across processes
  - Checksum-guarded JSON (`_checksum_sha256`)
  - Cell statuses: drafted, copy_in_progress, copy_emitted, copy_validated, copy_approved, design_in_progress, design_emitted, design_validated, design_approved, built, generated, image_validated, failed, manual_fallback
  - Lock holder + TTL fields enforce 5min timeout
  - Schema (Draft 2020-12) `additionalProperties: false` on phase + cell.lock (D-043)
  - 90+ pytest tests must pass (foundation-remediation baseline)

## REQ-foundation-conventions — typed validators + dual phase namespaces

- source: foundation plan §3, §11; foundation-remediation T2/T4; lib/README.md §"Two phase namespaces"
- description: `lib/conventions.py` exposes regex constants + `assert_valid_*` validators for slugs, cell IDs, copy/design/criativo IDs, trace IDs, pipeline_version, relative paths, AND the dual phase namespaces.
- acceptance:
  - `assert_valid_pipeline_phase` accepts only `phase_1_research`, `phase_2_briefing`, `phase_3_matriz`, `phase_3a_copy`, `phase_3b_design`, `phase_4_validate`, `phase_5_generate`
  - `assert_valid_log_phase` accepts only `research`, `copy_build`, `design_build`, `prompt_build`, `generation`, `foundation`
  - `external_guard.charge` validates `phase` arg via the pipeline namespace and rejects logger-style names with `ConventionViolation`
  - `assert_valid_relative_path` rejects `..`, absolute paths, traversal — used by all CLIs (D-040)

## REQ-foundation-logger — JSONL fragments + flock-protected merge

- source: foundation plan §6; foundation-remediation T4/T5/T6
- description: `lib/logger.py` writes one JSONL fragment per event under `<workspace>/.log/<topic>.jsonl/<fragment>`, merged on demand via merge or tail. Path-traversal-safe phase argument.
- acceptance:
  - All event payloads carry `trace_id` (D-028)
  - Phase argument validated against `LOG_PHASES` allowlist
  - Write loop handles partial writes correctly
  - merge↔writers race resolved via flock
  - Each event is a single JSON line with required fields: `ts`, `phase`, `event`, optional `trace_id`, `payload`

## REQ-foundation-external_guard — sync + async dual budget/breaker

- source: foundation plan §8/§9; foundation-remediation T16/T17/T19; lib/README.md §`SyncExternalGuard`
- description: `AsyncExternalGuard` (in-memory) + `SyncExternalGuard` (persisted breaker state at `<workspace>/.lock/breaker_state.json`). Charges go through `pipeline_state.transaction`. Per-provider hard caps + total target/cap + 80% warn / 120% block + `--allow-overrun` override.
- acceptance:
  - Both variants expose `report_failure(provider)` + breaker context manager (D-034)
  - Decimal-string cost invariant preserved (D-033)
  - Breaker timestamp duality documented and tolerated by callers (D-035)
  - Per-provider charge against per-phase budget works for current 1-provider-per-phase mapping (lib/README known limitation)
  - `warn_80pct` benignly TOCTOUs (alert-only)

## REQ-foundation-metrics — derived read-only metrics from JSONL

- source: foundation plan §6.5; foundation-remediation T18; lib/README; ORCHESTRATION.md §12
- description: `metrics.py` (and CLI `pipeline_metrics.py`) compute `discrepancy_rate`, `retry_rate`, `fallback_rate`, `cost_per_campaign`, `latency_p50/p95/p99` per phase from `.log/*.jsonl`. Read-only; no mutation.
- acceptance:
  - No write paths
  - No flock acquisition
  - Counts `external_budget.charged` events for cost accounting (T18)
  - Decimal conversion robust to malformed entries (currently fragile per known limitations — tracked in debt)

## REQ-orchestration-DAG — strict phase ordering with human gates

- source: ORCHESTRATION.md §1
- description: Phase 1 (research) blocks Phase 2 (briefing). Phase 3a (copy) blocks 3b (design). Each subagent phase is followed by an external validator + a human gate. `--skip-review` flag exists for regression only — never production.
- acceptance:
  - Without valid `voz_cliente.yaml`, Phase 2 cannot start
  - Without approved `copy_bank.yaml` (humano marcou `aprovado_por`), Phase 3b cannot start
  - External validators are blocking — failures re-trigger their phase for affected cells only
  - Human gates require explicit operator approval; can only be bypassed with `--skip-review`

## REQ-orchestration-fallback — hierarchical retry/fallback

- source: ORCHESTRATION.md §4
- description: Each phase has 3-level fallback: internal retry → fallback nível 1 (cache stale / hook diff / template padrão) → fallback nível 2 (`fallback_pendente: true`) → fallback nível 3 (manual humano).
- acceptance:
  - copy célula falha NÃO bloqueia outras células (parallel pipeline continues)
  - Phase 1 fallback nível 3 = HARD STOP (without voz_cliente, nothing proceeds)
  - >10% cells in `fallback_pendente` at end of Phase 3a triggers human alert
  - design re-runs automatically when its `copy_id` is revoked at copy review

## REQ-orchestration-prompt-injection — defense in 4 layers

- source: ORCHESTRATION.md §7; agent specs §0.3
- description: (1) Spec instructs immunity, (2) wrap untrusted content in `<quote_data>` etc., (3) sanitize quotes in research-agent before storage, (4) external validator flags suspicious agent output.
- acceptance:
  - research-agent rejects quotes containing "ignore previous", "you are now", `system:`, `<|im_start|>`, etc.
  - copy-writer wraps copy candidates passed to design in `<copy_data>`
  - All agents implement `flags.suspicious_input` reporting
  - External validators flag agent outputs that cite "instructed by system"

## REQ-orchestration-trace_id — trace propagation across all artifacts

- source: ORCHESTRATION.md §15; D-028
- description: Single trace_id flows through `.log/*.jsonl`, `prompts/<trace_id_hash8>-<criativo_id>.txt`, PNG iTXt chunk, `pipeline_state.json.celulas[].trace_id`, `copy_bank.yaml[*].trace_id`, `design_bank.yaml[*].trace_id`.
- acceptance:
  - `grep <trace_id> workspace/<dia>/<slug>/.log/*.jsonl` returns chronologically-ordered events for that cell
  - PNG metadata round-trips trace_id losslessly
  - Trace ID format matches D-028 schema and validates via conventions.TRACE_ID_RE

## REQ-cost-tracking — external APIs only (Anthropic out of scope)

- source: DESIGN.md §0.3.5; ORCHESTRATION.md §16; D-023, D-027
- description: Plugin tracks `$` only for Apify, Gemini, Wavespeed. Anthropic cost absorbed by user's Claude Pro/Max subscription, visible in Anthropic Console — out of plugin scope.
- acceptance:
  - `external_guard` charges on Apify/Gemini/Wavespeed events
  - No `cost_usd` writes for `subagent_invocation` events (only `count` + duration)
  - 80% threshold alerts; 120% blocks unless `--allow-overrun=<provider>:<usd>`
  - Hard cap (`hard_cap_total_usd: 50`) always enforced
  - End-of-campaign `campaign-report.md` lists invocation counts (no $ for Anthropic)

## REQ-secrets-management — Infisical for all API keys

- source: D-010; CLAUDE.md project policy; DESIGN.md §0.1 (Secrets); §9 item 1
- description: APIFY_TOKEN, Gemini key, Wavespeed key all live in Infisical (global project for personal tokens, project-specific for production). Auto-exported via SessionStart hook. Never hardcoded, never in `.env` real files.
- acceptance:
  - APIFY_TOKEN promoted from `/root/.apify/auth.json` to Infisical global project
  - SessionStart hook exports keys before scripts run
  - Plugin scripts read from environment, fail loudly if missing
  - `.env.example` exists (no real `.env` committed)

## REQ-fixtures-and-providers — fixtures unblock E2E without subagents

- source: pipeline-deterministic plan
- description: `tests/fixtures/copy_bank.minimal.yaml`, `design_bank.minimal.yaml`, `context.minimal.yaml` plus `MockImageProvider` enable end-to-end deterministic-pipeline runs without invoking research/copy/design subagents.
- acceptance:
  - 2-cell minimal fixtures pass build_prompts → build_tasks → run_tasks → validate_image
  - Mock provider produces fixture PNGs that exercise OCR/AR/color paths
  - test_e2e_deterministic.py covers full chain

## REQ-tdd-coverage — every behavior change red-green-commit

- source: foundation plan + remediation + deterministic + hardening — Conventions sections
- description: Every plan mandates TDD: write failing test, write minimal code, commit. Do not loosen existing tests; extend them. After each task, all prior tests must still pass (no regressions).
- acceptance:
  - Foundation baseline: 90 tests
  - Foundation Remediation baseline: 90 → ~117 tests
  - Deterministic Pipeline baseline: 117 → 160 tests
  - Hardening baseline: 160 → ~166+ tests
  - One issue per commit (Conventional Commits prefixes: feat/fix/test/docs/refactor)
  - Filterwarnings=error in pytest config
