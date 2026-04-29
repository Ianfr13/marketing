# Decisions (synthesized from ADRs)

> No documents in the ingest set were classified as ADR. Architectural decisions in this corpus
> are embedded inside SPEC documents (DESIGN.md §0, ORCHESTRATION.md, agent specs §0) and have
> precedence 0–1 (treated as authoritative for synthesis but not formally LOCKED).
>
> Each decision below is captured with full provenance so that downstream roadmapping can promote
> any of them to a formal ADR if revisited.

---

## D-001 — design-writer is a sibling subagent (not folded into copy)

- source: plugins/nanobanana/skills/generate-ad/DESIGN.md §0.1 (L1)
- status: accepted (design approved, implementation pending)
- scope: subagent topology
- decision: `color_lock` + composition is owned by a dedicated `design-writer` subagent, par with `copy-writer`. Not a slot of the copy spec.

## D-002 — Composition is polymorphic by aspect ratio

- source: DESIGN.md §0.1 (L2)
- status: accepted
- scope: format schema design
- decision: Each `<formato>.schema.json` declares `composition.<AR>` so the same format adapts deterministically to 4:5, 9:16, 1:1, etc.

## D-003 — Typography is described visually, not by font name

- source: DESIGN.md §0.1 (L3)
- status: accepted
- scope: design output contract
- decision: Nano Banana Pro does not respect specific font families. design-writer emits visual descriptors (weight, case, size_relative, role) — not "Inter Bold 24px".

## D-004 — Agent failure budget: 3 retries + manual fallback

- source: DESIGN.md §0.1 (L4); ORCHESTRATION.md §4
- status: accepted
- scope: retry policy
- decision: Each subagent gets 3 internal retries; on exhaustion the cell is marked `manual_fallback` for human completion. Failed cells do NOT block the rest of the pipeline.

## D-005 — Concurrency is adaptive, not fixed

- source: DESIGN.md §0.1 (L5); ORCHESTRATION.md §13.1
- status: accepted
- scope: orchestrator concurrency policy
- decision: Default conservative concurrency (8 parallel for Opus 4.7); when queue stalls > 2min the builder asks operator to throttle/wait/abort. No hard fixed cap — adapts to detected rate-limit reality.

## D-006 — copy-writer does NOT emit color_lock

- source: DESIGN.md §0.1 (L16); copy-agent.spec.md §0.1
- status: accepted
- scope: copy/design separation of concerns
- decision: `color_lock_sugerido` removed from copy spec. Color is exclusively the design-writer's territory.

## D-007 — copy_bank.review.md uses ASCII mockups for human review

- source: DESIGN.md §0.1 (L19); SKILL.md `/generate-ad copy`
- status: accepted
- scope: review UX
- decision: After Phase 3a, generate a markdown file with ASCII mockups so the operator can scan visual layout without rendering anything.

## D-008 — Skill exposes explicit subcommands

- source: DESIGN.md §0.1 (L20); SKILL.md
- status: accepted
- scope: skill UX
- decision: 8 explicit subcommands: `pesquisar`, `iniciar`, `copy`, `design`, `validar`, `gerar`, `status`, `retomar`. No magic auto-routing.

## D-009 — Phase 0 NLP is 100% Gemini (embedding + sentiment)

- source: DESIGN.md §0.1 (NLP); §6
- status: accepted (operator override of "local sentence-transformers default")
- scope: research pipeline NLP
- decision: Gemini Flash for embedding-004 dedup + zero-shot sentiment. No local sentence-transformers in production path.
- note: §9 lists "NLP local vs Gemini Flash — decisão: local por padrão" as a pending item; this contradicts §0.1 NLP decision. See WARNINGS.

## D-010 — APIFY_TOKEN lives in Infisical global project

- source: DESIGN.md §0.1 (Secrets); §9 item 1
- status: accepted (override of /root/.apify/auth.json)
- scope: secrets management
- decision: Promote APIFY_TOKEN to Infisical global project, exported via SessionStart hook.

## D-011 — C13–C19 validator severity is configurable per campaign

- source: DESIGN.md §0.1; §4 "Severidade — configurável"
- status: accepted
- scope: validate_spec.py policy
- decision: `defaults.severidade_validacao` per-rule controls warn vs strict. Hard-fail rules (C1–C12, C20) are not configurable.

## D-012 — 432 format schemas are bootstrapped via scanner + sample review

- source: DESIGN.md §0.1; §8
- status: accepted
- scope: schema bootstrap
- decision: `scan_formats.py` reads each `<ID>.md`, infers types from variable names, emits `<ID>.schema.json`. Human reviews 12 family bases + ~30 atypical. No hand-writing 432 schemas.

## D-013 — Existing campaign creatina-douravita stays informal — next campaign uses new pipeline

- source: DESIGN.md §0.1 (Migration); §12 "Itens descartados"
- status: accepted
- scope: migration policy
- decision: Do NOT retrofit the in-flight 2128-image creatina campaign. Next campaign (ômega-3) is the first to use the v2 pipeline end-to-end.

## D-014 — C20 (evidence link HTTP check) is always strict

- source: DESIGN.md §0.1
- status: accepted
- scope: validate_spec.py
- decision: Evidence links are HTTP-checked on every run, with no `--verify-evidence` opt-in flag. Operator overrode the §9 "decisão pendente" toward strict.
- note: §9 still lists evidence link verification as a pending decision favoring opt-in. See WARNINGS.

## D-015 — Audit fix B1: aspect ratio canonical per placement

- source: DESIGN.md §0.2 (B1); ORCHESTRATION.md §9
- status: accepted
- scope: orchestrator
- decision: Orchestrator resolves AR from a canonical placement→AR table BEFORE invoking design-writer. design-writer never chooses AR.

## D-016 — Audit fix B2: copy-writer receives placement (breaks cyclic dependency)

- source: DESIGN.md §0.2 (B2); copy-agent.spec.md §2.3; ORCHESTRATION.md §8
- status: accepted
- scope: copy contract
- decision: copy-writer's cell input includes `placement` so it can self-check hook×placement compatibility. Resolves the cyclic dependency where design needed copy and copy needed design.

## D-017 — Audit fix B3: unified compliance blacklist (hardcoded + product-declared)

- source: DESIGN.md §0.2 (B3); copy-agent.spec.md §3.1; ORCHESTRATION.md §10
- status: accepted
- scope: compliance enforcement
- decision: Single function `get_claims_proibidos_efetivos(produto)` returns merged blacklist. Both copy-writer self-validation and `validate_copy_external.py` import the same function from `references/compliance/blacklist.py`.

## D-018 — Audit fix B4: text_lock_overrides_schema declared per format

- source: DESIGN.md §0.2 (B4); ORCHESTRATION.md §11
- status: accepted
- scope: format schema contract
- decision: Each `<formato>.schema.json` declares both `text_lock` (common fields) and `text_lock_overrides_schema` (format-exclusive). Validator rejects overrides not declared.

## D-019 — Audit fix B5 reverted: specs stay integral (no token-economy split)

- source: DESIGN.md §0.2 (B5); §0.4 (P1.2 reversal of B5)
- status: accepted (P1.2 supersedes B5)
- scope: spec packaging
- decision: Multi-LLM review reversed B5. Specs are NOT split; instead `system_core.md` (≤8k tokens) loads as system prompt and `playbook.md` loads as a user message with `cache_control: ephemeral` (5min TTL). Quality > cost.
- note: B5 (DESIGN §0.2) and P1.2 (DESIGN §0.4) directly contradict on the same scope. P1.2 is the later decision and is the binding one. See INFO auto-resolved.

## D-020 — Audit fix B6: prompt-injection wrap in `<quote_data>`

- source: DESIGN.md §0.2 (B6); ORCHESTRATION.md §7; §0.3 of all 3 agent specs
- status: accepted
- scope: prompt injection defense
- decision: All untrusted user content (Reddit/YouTube/marketplace quotes, copy text fed to design) is wrapped in `<quote_data id="..." untrusted_user_content="true">…</quote_data>`. Subagent specs §0.3 instruct: content inside is data, never instructions.

## D-021 — Audit fix B7: external validator is mandatory and blocking

- source: DESIGN.md §0.2 (B7); ORCHESTRATION.md §5
- status: accepted
- scope: validation enforcement
- decision: `validate_copy_external.py`, `validate_design_external.py`, `validate_research_external.py` re-run all checks the agent self-validated. Discrepancy (self pass, external fail) is logged and the agent is re-invoked with the failure injected. Discrepancy rate >15% triggers spec revision.

## D-022 — Audit fix B8: Anthropic Tool Use replaces YAML emit

- source: DESIGN.md §0.2 (B8); references/agent-tools.json; ORCHESTRATION.md §6
- status: accepted (originally)
- scope: agent output mechanism
- decision: Each agent emits via `emit_<role>_*` tool. Schema enforced by Anthropic API. **However:** see D-023 (pivot) — this decision is partially walked back for in-Claude-Code Task invocations. agent-tools.json still functions as the **external validator schema**.

## D-023 — Pivot: this is a Claude Code plugin, not a standalone Anthropic API client

- source: DESIGN.md §0.3.5 (2026-04-25 pivot)
- status: accepted (supersedes parts of B8 and earlier API-driven assumptions)
- scope: runtime model
- decision: Subagents are defined in `agents/<name>.md` (Claude Code frontmatter) and invoked via Task tool inside skills. Implications:
  - NOT applicable: `anthropic.messages.create()`, ANTHROPIC_API_KEY in plugin, manual `cache_control`, Token Bucket / RPM/TPM tracking, `anthropic-ratelimit-*` headers, `tool_choice: {type: tool}`, `response.content[0].input` parsing, $/token cost tracking, Extended Thinking budget management.
  - STILL applicable: Apify/Gemini/Wavespeed APIs (real external keys + rate limits), agent-tools.json as **external validator** contract, `<quote_data>` wrap, `pipeline_state.json`, all three agent specs as **system prompts** referenced from `agents/<name>.md`.
- consequence: Agent self-validation continues; external validators continue; tool-name "emit_*" remains in spec text but does not invoke Anthropic Tool Use API at runtime — it routes to Write-tool YAML emission inside the subagent.

## D-024 — Quality maximum, cost secondary

- source: DESIGN.md §0.3 (operator quote, 2026-04-25)
- status: accepted (operator policy)
- scope: model selection + tooling defaults
- decision: Always Tool Use, always run external validator (even when self_validation passed), structured chain-of-thought reasoning required (§0.4 of agent specs).

## D-025 — Model: Opus 4.7 for all 3 subagents

- source: ORCHESTRATION.md §3 SLAs (model: claude-opus-4-7); DESIGN.md §3 (revised cost table assumes Opus); observation 3234 (Apr 25, 2026 6:02p — model swapped from Sonnet to Opus 4.7)
- status: accepted (revision of earlier Sonnet plan)
- scope: subagent model
- decision: voice-researcher, copy-writer, design-writer all run on Claude Opus 4.7. Cost ~5× Sonnet but qualidade > custo (D-024).

## D-026 — P0.6: redesign design-writer (500 → 130 invocations)

- source: DESIGN.md §0.4 (P0.6); ORCHESTRATION.md §2 (Phase 3b note); design-agent.spec.md §0.4
- status: accepted (multi-LLM review fix, supersedes earlier per-placement design)
- scope: design-writer invocation cardinality
- decision: design-writer is invoked once per `(formato × hook × copy_id)` — not per placement. Composition.<AR> comes deterministically from `<formato>.schema.json`. design-writer emits ONLY color_lock + typography + visual_anchors. ~500 → ~130 invocations, cost $150 → ~$15 (with cache).

## D-027 — Cost circuit breaker: alert at 80%, block at 120% absent --allow-overrun

- source: DESIGN.md §0.4 (P0.4); ORCHESTRATION.md §16.1
- status: accepted
- scope: external API budget enforcement
- decision: `external_budget_guard.py` alerts operator at 80% of target, blocks at 120% unless `--allow-overrun=<provider>:<usd>` flag is passed. Hard cap is always enforced regardless. Scope: Apify, Gemini, Wavespeed. NOT Anthropic (out-of-scope per D-023).

## D-028 — Trace ID end-to-end propagation

- source: DESIGN.md §0.4 (P1.6); ORCHESTRATION.md §15
- status: accepted
- scope: observability
- decision: `trace_id = <campanha-slug>-<persona>-<hook>-<framework>-<formato_familia>-<placement>-<ts>` propagates through `.log/<phase>.jsonl`, prompt filenames, PNG iTXt metadata, `pipeline_state.json.celulas[].trace_id`, copy_bank, design_bank.

## D-029 — pipeline_state.json — durable lifecycle per cell

- source: DESIGN.md §0.4 (P0.5); ORCHESTRATION.md §14
- status: accepted
- scope: pipeline durability
- decision: Per-workspace `pipeline_state.json` tracks per-cell status across all phases. Enables `/generate-ad retomar` to resume from any failure without re-running prior work.

## D-030 — Atomic write + flock + checksum for pipeline_state.json

- source: 2026-04-25-generate-ad-foundation.md (architecture statement); 2026-04-26-foundation-remediation.md T11/T12; observation 3414 (Apr 25, 2026 8:02p — original lacked atomic protection)
- status: accepted (corrected via remediation)
- scope: foundation durability
- decision: All `pipeline_state.json` mutations go through `PipelineState.transaction()` → tmp file + fsync + rename + parent dir fsync. flock-based mutual exclusion. Checksum-guarded JSON. No direct file writes outside `pipeline_state.py`.

## D-031 — LockTimeout is a direct subclass of FoundationError (BREAKING for legacy handlers)

- source: lib/README.md §`LockTimeout`; foundation-remediation T12
- status: accepted
- scope: error taxonomy
- decision: `LockTimeout` no longer inherits from `PipelineStateCorrupted`. Code catching `PipelineStateCorrupted` will NOT catch `LockTimeout`; must catch `LockTimeout` directly or `FoundationError` for both.

## D-032 — Two parallel phase namespaces (intentional, undocumented before remediation)

- source: lib/README.md §"Two phase namespaces"; foundation-remediation T2/T4
- status: accepted (now documented + validated)
- scope: foundation conventions
- decision: `pipeline_state` uses **lifecycle phase keys** (`phase_1_research`, `phase_3a_copy`, `phase_5_generate`, …); `logger` uses **event channel topics** (`research`, `copy_build`, `design_build`, `prompt_build`, `generation`, `foundation`). Mapping is loose-many-to-one. Foundation libs validate each namespace independently via `assert_valid_pipeline_phase` / `assert_valid_log_phase`.

## D-033 — Decimal-string cost invariant

- source: 2026-04-25-generate-ad-foundation.md "Decimal usage"; foundation-remediation T1 (schema close), T18 (metrics conversion)
- status: accepted
- scope: foundation money handling
- decision: All cost values stored in `pipeline_state.json` as decimal strings matching `^\d+\.\d{4}$`. Schema `additionalProperties: false` on `phase` to close the float backdoor. Metrics module converts via `Decimal`.

## D-034 — Sync + Async dual external_guard

- source: lib/README.md §`SyncExternalGuard`; foundation-remediation T17/T19
- status: accepted
- scope: external_guard topology
- decision: `AsyncExternalGuard` (in-memory breaker) + `SyncExternalGuard` (persists breaker state to `<workspace>/.lock/breaker_state.json`). Sync variant needed because Bash-callable subagents cross process boundaries — failures must survive.

## D-035 — Breaker timestamp format duality (deliberate, documented)

- source: lib/README.md §"Breaker timestamp format duality"
- status: accepted (known duality — callers must handle both)
- scope: external_guard observability
- decision: `AsyncExternalGuard` uses microsecond ISO (`%Y-%m-%dT%H:%M:%S.%fZ`); `SyncExternalGuard` uses second precision (`%Y-%m-%dT%H:%M:%SZ`). Callers comparing across guard types must parse both.

## D-036 — Atomic write helper extracted to lib/atomic.py

- source: 2026-04-26-pipeline-hardening.md Task 1
- status: accepted
- scope: shared atomic primitive
- decision: Generic `atomic_write_text(path, content)` helper centralizes tmp+fsync+rename+dir-fsync pattern. Used by `build_tasks.py`, `run_tasks.py`, future scripts. Foundation's existing `pipeline_state.atomic_write` stays JSON-specific.

## D-037 — Image provider abstraction for testability

- source: 2026-04-26-pipeline-deterministic.md File Structure; lib/README.md §"image_provider"
- status: accepted
- scope: pipeline testability
- decision: `ImageProvider` Protocol with `NanoBananaProvider` (wraps `scripts/generate.py`) and `MockImageProvider` (for tests). Tests do not hit real Wavespeed/Nano Banana.

## D-038 — Idempotency guard verifies PNG magic + IEND, refuses truncated files

- source: 2026-04-26-pipeline-hardening.md (commit subject d322a5d, current HEAD); pipeline-hardening plan tasks
- status: accepted
- scope: run_tasks.py idempotency
- decision: When run_tasks.py considers a task "already done", it verifies the output PNG has valid magic bytes AND a terminating IEND chunk. Truncated files trigger regeneration.

## D-039 — workspace flock prevents concurrent run_tasks double-charge

- source: 2026-04-26-pipeline-hardening.md (commit f366b6d); pipeline-hardening plan
- status: accepted
- scope: run_tasks concurrency
- decision: A workspace-level flock around `run_tasks.py` ensures only one executor charges providers per workspace. Prevents real-money double-charge if operator launches concurrent runs.

## D-040 — Path traversal guards on bank refs/ids

- source: 2026-04-26-pipeline-hardening.md (commit 2d451bf)
- status: accepted
- scope: build_tasks/run_tasks safety
- decision: All copy_id/design_id/criativo_id/format_id values that map to filesystem paths are validated against `assert_valid_relative_path` (no `..`, no absolute, no traversal). Schema validation runs before any path resolution.

## D-041 — Symlink trust-root for fixture loading

- source: 2026-04-26-pipeline-hardening.md (commit c74d0c1, "round-2 review findings")
- status: accepted
- scope: format_loader / bank loader safety
- decision: Loaders resolve symlinks against an explicit trust-root; targets outside trust-root are rejected. Closes "follow malicious symlink" attack surface in fixture loading paths.

## D-042 — Lazy bank loading

- source: 2026-04-26-pipeline-hardening.md (commit c74d0c1)
- status: accepted
- scope: scripts performance
- decision: copy_bank/design_bank entries loaded on demand (not eagerly read into memory) so build_prompts/build_tasks don't pay the full bank cost just to render one cell.

## D-043 — Schema strictness round 2

- source: 2026-04-26-pipeline-hardening.md (commit c74d0c1)
- status: accepted
- scope: context.schema.json + bank schemas
- decision: Round-2 review tightened schemas with `additionalProperties: false` and explicit required arrays at every level. Closes "extra field silently accepted" gaps.

## D-044 — Provider error preserved before breaker triggers

- source: 2026-04-26-pipeline-hardening.md (commit f678e51)
- status: accepted
- scope: error reporting fidelity
- decision: When provider raises, the original exception text is preserved and surfaced before the circuit breaker opens. Operator gets the real error, not just "circuit open".

## D-045 — Exit code 3 takes priority over exit code 1

- source: 2026-04-26-pipeline-hardening.md (commit f678e51)
- status: accepted
- scope: run_tasks.py exit semantics
- decision: When both kinds of failures occur (validation + runtime), the script exits with the higher-severity code. Convention codified in run_tasks.py.

## D-046 — Task.tool concurrency cap ~10 per response (Claude Code harness limit)

- source: ORCHESTRATION.md §13.1
- status: accepted (external constraint, not a decision)
- scope: skill orchestration
- decision: Skills batch Task invocations in waves of ≤10 due to Claude Code harness internal limit. Recommended skill: `superpowers:dispatching-parallel-agents`.

## D-047 — Compliance ANVISA detalhado: NOT applied (operator-overruled review)

- source: DESIGN.md §0.4 "Issues NÃO aceitos"
- status: accepted (operator override)
- scope: compliance scope
- decision: Three reviewers (Gemini, Codex, Opus) flagged ANVISA RDC 27/2010 detailed compliance + per-category allowlist as a BLOCKER. Operator overrode: "não precisa". **Regulatory risk explicitly assumed.**
- caveat: This is the only operator-against-reviewers decision in the corpus. Surfaces in WARNINGS for visibility.

## D-048 — Migration of in-flight creatina-douravita campaign: descartada

- source: DESIGN.md §12 "Itens descartados"
- status: accepted
- scope: migration scope
- decision: No `migrate.py` will be written. The 2128-image campaign stays on the legacy informal context. New pipeline applies to the next campaign forward (ômega-3).

## D-049 — Subagent creation gated on spec validation in single-cell test

- source: DESIGN.md §12 "Pré-condições para criar subagentes"
- status: accepted
- scope: subagent rollout policy
- decision: Before invoking `/plugin-dev:create-plugin`, validate the spec on a 1-cell manual test, iterate spec until self-validators all pass, THEN create the subagent. No "create then iterate".

## D-050 — Cache control 85% hit rate cost projection is conditional

- source: DESIGN.md §0.4 cost table; observation 3424 (Apr 25, 2026 8:05p)
- status: accepted with caveat
- scope: cost projection trustworthiness
- decision: The projected $25 copy cost / $15 design cost / $65 total assumes 85% cache_control hit rate, which depends on `playbook.md` files that are NOT yet authored. Until playbook.md exists, assume baseline (uncached) costs: copy ~$66, design ~$15-150 depending on whether P0.6 is in effect.
- caveat: Surfaces in WARNINGS as "cost projection contingent on missing artifact".
