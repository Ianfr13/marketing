# Context (synthesized from DOCs)

> Sources classified as DOC: SKILL.md (precedence 2), lib/README.md (precedence 3).
> This file collects narrative/operational context that did not fit cleanly into decisions,
> requirements, or constraints.

---

## Origin / motivating problem

- source: DESIGN.md §1
- topic: why this refactor exists

Direct quote: "campanha Creatina DouraVita (2128 imagens) — modelo gerou 54 reference prompts em
vez de 1 prompt por imagem, 7× rejeição, headlines com claims proibidos, faltando arquivos V*,
TEXT LOCK divergente entre M34/M36/M38." The v1 skill produced prompts by hand via LLM, which at
2000+ scale meant: each prompt = a chance to invent/forget/diverge, human review impossible at
scale, state non-persistent between sessions, validation eyeballed.

The refactor's central directive: **"Tirar a criatividade do caminho crítico."** Spec is the only
thing humans review; prompts are mechanical substitution; tasks are granular per file; image
validation is rule-based (OCR/histogram/AR) — never visual.

## Workflow E2E (operator-facing)

- source: SKILL.md "Workflow típico (E2E)"
- topic: end-to-end command sequence

```
1. /generate-ad pesquisar "creatina 50+"           [voice-researcher subagent]
   → workspace/2026-04-25/creatina-douravita/research/

2. /generate-ad iniciar "creatina-douravita"       [conversa humano]
   → workspace/<dia>/<slug>/context.md validado

3. /generate-ad copy "creatina-douravita"          [132× copy-writer subagent]
   → copy_bank.yaml + copy_bank.review.md
   → [humano aprova]

4. /generate-ad design "creatina-douravita"        [130× design-writer subagent]
   → design_bank.yaml + design_bank.review.md
   → [humano aprova]

5. /generate-ad validar "creatina-douravita"       [validate_spec.py extended]

6. /generate-ad gerar "creatina-douravita"         [scripts mecânicos + Wavespeed]
   → workspace/<dia>/<slug>/output/*.png (2128 imagens)
```

Pre-conditions chain:
`voz_cliente.yaml → context.md → copy_bank.yaml → design_bank.yaml → tasks.md → output/*.png`

Out-of-order calls report what's missing and offer to run the previous step.

## Workspace layout

- source: SKILL.md "Configuração de workspace"; DESIGN.md §3 "Workspace"
- topic: per-campaign filesystem layout

```
workspace/
└── YYYY-MM-DD/
    └── <campanha-slug>/
        ├── context.md                    # spec único (frontmatter YAML)
        ├── pipeline_state.json           # lifecycle por célula
        ├── tasks.md                      # gerado, executado
        ├── .lock/breaker_state.json      # sync breaker persistence
        ├── .log/<phase>.jsonl            # auditoria estruturada
        ├── research/
        │   ├── voz_cliente.yaml
        │   ├── objecoes-mapeadas.yaml
        │   ├── concorrencia.yaml
        │   ├── vocabulario.yaml
        │   ├── metaforas.txt
        │   ├── research-report.md
        │   └── briefing-suggestions.yaml
        ├── copy_bank/
        │   └── cell_<id>.yaml            # 1 por célula (pre-merge)
        ├── copy_bank.yaml                # consolidado
        ├── copy_bank.review.md           # mockup ASCII para humano
        ├── design_bank/
        │   └── cell_<id>.yaml
        ├── design_bank.yaml
        ├── design_bank.review.md
        ├── prompts/                      # gerados por build_prompts.py
        │   └── <criativo_id>.txt
        └── output/                       # gerados por run_tasks.py
            └── <criativo_id>.png
```

## Plugin layout (final architectural target)

- source: DESIGN.md §3 "Layout do plugin (final)"
- topic: skill directory tree

```
plugins/nanobanana/skills/generate-ad/
├── SKILL.md
├── DESIGN.md
├── ORCHESTRATION.md
├── references/
│   ├── research-agent.spec.md
│   ├── copy-agent.spec.md
│   ├── design-agent.spec.md
│   ├── agent-tools.json
│   ├── research_global/<nicho-slug>.yaml
│   ├── copy_bank_global.yaml
│   ├── design_bank_global.yaml
│   ├── compliance/blacklist.py
│   ├── schemas/{context,pipeline_state,bases/...}.schema.json
│   ├── schemas/pt-br-exceptions.txt
│   ├── formats/<ID>.{md,schema.json}     # ×432
│   └── copy_estatico.agent.final.md
├── agents/
│   ├── voice-researcher.md
│   ├── copy-writer.md
│   └── design-writer.md
├── lib/                                  # Foundation
│   ├── conventions.py, errors.py, trace_id.py
│   ├── pipeline_state.py, workspace.py, logger.py
│   ├── external_guard.py, metrics.py, atomic.py
│   ├── format_loader.py, prompt_builder.py
│   ├── tasks_md.py, image_provider.py
│   └── README.md
└── scripts/
    ├── search.py, get.py, generate.py            # legacy, kept
    ├── scan_formats.py
    ├── run_research_agent.py
    ├── research_voice.py, classify_quotes.py
    ├── build_copy.py, build_design.py
    ├── validate_spec.py
    ├── build_prompts.py, build_tasks.py, run_tasks.py
    ├── validate_image.py
    ├── pipeline_metrics.py
    └── orchestration/{external_rate_limiter,external_budget_guard}.py
```

## Implementation order proposed

- source: DESIGN.md §12 "Ordem de implementação proposta"
- topic: phasing

1. Schemas JSON — context global + 12 base + scan_formats.py for 432
2. validate_spec.py with C1–C12 (hard) + C20 strict
3. build_prompts.py (mechanical)
4. build_tasks.py + run_tasks.py
5. validate_image.py (OCR + color + AR + PT-BR)
6. SKILL.md rewritten with subcommands
7. copy-writer subagent (consumes references/copy-agent.spec.md as system prompt)
8. build_copy.py orchestrator
9. design-writer subagent
10. build_design.py orchestrator
11. research_voice.py + classify_quotes.py mechanical scripts
12. voice-researcher subagent
13. run_research_agent.py + references/research_global/ structure
14. APIFY_TOKEN to Infisical + SessionStart hook update
15. C13–C22 validators with configurable severity

Items 1–6 unlock deterministic pipeline for a future campaign WITHOUT automated copy/design.
Items 7–10 unlock scale with agents. Items 11–13 close Phase 0 + infrastructure.

## Implementation status (as of 2026-04-29)

- source: lib/README.md, recent git log (commits c74d0c1, f678e51, f366b6d, d322a5d, 2d451bf)
- topic: completed vs remaining

Completed (per recent commits):
- Foundation libs + schema + tests (160+ tests passing baseline)
- Foundation Remediation (10 critical + 9 important fixes from multi-LLM review)
- Deterministic pipeline scripts (build_prompts, build_tasks, run_tasks, validate_image)
- Pipeline hardening rounds 1 + 2 (atomic writes, schema validation, path traversal,
  workspace flock, idempotency PNG verification, breaker state preservation)

Remaining (per implementation order §12):
- Items 1 (schemas global + 12 base + scan_formats.py for 432)
- Item 2 (validate_spec.py with full C1–C22)
- Item 6 (SKILL.md rewritten — partial; current SKILL.md is a placeholder pointing to subcommands)
- Items 7–13 (3 subagents + orchestrators + research mechanical scripts)
- Item 14 (APIFY_TOKEN promotion)
- Item 15 (C13–C22 with severity)

## Foundation lib API surface

- source: lib/README.md
- topic: developer-facing API

Python usage:
```python
from lib.workspace import bootstrap
from lib.pipeline_state import PipelineState
from decimal import Decimal

ws = bootstrap("workspace", "creatina-douravita")
with PipelineState.transaction(ws, holder_label="my_script") as txn:
    txn.set("celulas.cell_x.status", "copy_emitted")
    txn.add_decimal("phases.phase_3a_copy.cost_usd", Decimal("0.0500"))
```

Bash usage (subagents):
```bash
python lib/pipeline_state.py update --workspace ... --path ... --value ... --holder-label ...
python lib/external_guard.py charge --workspace ... --provider ... --amount-usd ... --phase ...
python lib/external_guard.py report-failure --workspace ... --provider ...
python lib/logger.py emit --workspace ... --phase ... --event ... --trace-id ... --payload '{...}'
```

## Foundation known limitations + debt list

- source: lib/README.md "Limitações conhecidas" + "Debt list"
- topic: tech debt

- Per-provider hard cap enforced against per-phase cost. Works correctly only when each provider
  charges to a unique phase (apify→phase_1_research, gemini→phase_1_research,
  wavespeed→phase_5_generate). Future work: track cost per (phase, provider).
- `warn_80pct` re-reads state outside the transaction. TOCTOU is benign (alert-only).
- `_Transaction._patches` is a dead field; spec §4.4.5 mentions registered patch ops but
  implementation mutates the dict directly.
- `reconcile()` does not emit the `reconciliation_rollback` / `orphan_artifact_*` events that
  spec §4.4.9 lists.
- `metrics.py` Decimal conversion has no try/except; a malformed log entry crashes metrics.
- `assert_valid_relative_path` rejects trailing-slash paths (`"a/"`); spec §11 doesn't explicitly
  forbid this.
- `except Exception` in YAML reconcile swallows the underlying cause.
- Some CLI/API paths leak `ValueError`/`KeyError`/`jsonschema.ValidationError` instead of typed
  Foundation errors.
- `external_guard` log_event hardcodes `phase="foundation"`; could be the call_phase for richer
  filtering.
- `merge`/`tail` load all events into memory; consider streaming merge-sort if event volume
  grows past ~100k.

## Cost model — recalculation history

- source: DESIGN.md §0.3.5, §0.4
- topic: cost projection evolution

| Item | Original (initial design) | After multi-LLM review | After D-023 pivot |
|------|---------------------------|------------------------|-------------------|
| Apify (Phase 0) | $14 | $14 | $14 |
| Gemini (Phase 0) | $0.30 | $0.30 | $0.30 |
| Wavespeed (2128 imgs) | $11 | $11 | $11 |
| Copy Opus (132 calls) | $66 | ~$25 (with cache_control 85% hit) | absorbed by Pro/Max sub |
| Design Opus | $150 (500 calls) | ~$15 (130 calls + cache, P0.6) | absorbed by Pro/Max sub |
| **Total external APIs** | **$241** | **~$65** | **~$25** |

Per image delivered: was $0.11 → projected $0.03 → effectively whatever Apify+Gemini+Wavespeed
costs (~$0.012/img). **D-050 caveat:** the "with cache" projection assumes 85% cache_control hit
rate which depends on `playbook.md` files not yet authored. Treat as best-case until
playbook.md exists.

## Frameworks integrated

- source: DESIGN.md §5
- topic: copywriting + research framework grounding

| Framework | Source | Where in schema |
|-----------|--------|----------------|
| Awareness levels | Eugene Schwartz, Breakthrough Advertising | briefing.estagio_consciencia |
| Sophistication levels (1-5) | Eugene Schwartz | estrategia.sofisticacao_mercado |
| RMBC (Research, Mechanism, Brief, Copy) | Stefan Georgi | voz_cliente, estrategia.mecanismo_unico |
| 10 Hook Frameworks | MHI / Kamal Razzak (12k ads, hook rate ≥40% = 3.2× ROAS) | criativos[].hook.tipo (11 values) |
| 3-3-3 | Pilothouse | matriz_teste |
| PDA (Persona × Desire × Awareness) | Pilothouse | personas + matriz_teste |
| Hook rate primary KPI | Dara Denney | metricas.primarias |

Hook taxonomy (11 values): pattern-interrupt, curiosity-gap, contrarian, social-proof,
founder-authority, before-after-shock, problem-agitation, trending-newsjack, us-vs-them,
secret-reveal, identification (Schwartz S5).

## Apify source catalog + weights

- source: DESIGN.md §6
- topic: Phase 0 source priorities

Behavioral: Reddit, YouTube comments, TikTok, Instagram (~$0.05–0.10/1k).
Marketplaces (review with rating): Mercado Livre BR, Amazon BR/US, Magazine Luiza (Firecrawl),
Shopee BR (Firecrawl).
Verified objections: Reclame Aqui ($50/1k complaints — expensive but critical).
Local: Google Maps Reviews.

Quality weights: amazon/ML_verified 1.0, reclame_aqui 0.9, google_maps 0.8, youtube_high_eng 0.7,
reddit_high_score 0.7, amazon_unverified 0.6, instagram 0.5, tiktok 0.4.

## Senior PE audit (2026-04-25) — fix tracking

- source: DESIGN.md §0.2; §13
- topic: B1–B8 applied + M1–M10 + L1–L10 deferred

8 critical fixes (B1–B8) applied: aspect ratio canonical (B1), placement-to-copy input (B2),
unified compliance blacklist (B3), text_lock_overrides_schema per format (B4), specs integral
(B5 — later reverted in favor of P1.2), prompt-injection wrap (B6), external validator
mandatory (B7), Anthropic Tool Use schema enforcement (B8).

10 medium-severity (M1–M10) deferred — most pertinent before subagent creation:
- M1 score_aderencia formula explícita
- M6 confianca low/medium/high SLA
- M8 hierarquia de constraints (P0/P1/P2/P3) when conflict
- M9 Reasoning estruturado <thinking> block
- M10 LGPD parafraseado curto-texto edge case

10 low-severity (L1–L10) tech debt — accepted as ongoing improvement during operations.

## Multi-LLM review verdict (2026-04-25)

- source: DESIGN.md §0.4
- topic: 4-reviewer audit

4 models reviewed (Opus 4.7, Gemini, Kimi, Codex). Verdict: GO COM RESSALVAS. 28 issues found,
13 P0+P1 prioritized + applied. Highlights:
- P0.1/P0.2 schema bugs (additionalProperties + anyOf misplacement) → fixed
- P0.3 pseudocode mismatch (yaml.safe_load vs Tool Use) → unified to response.content[0].input
  (later walked back by D-023 pivot to Task tool)
- P0.4 concurrency hard cap (8 parallel for Opus 4.7) + Token Bucket + circuit breaker
- P0.5 pipeline_state.json — added (D-029)
- P0.6 design-writer redesign 500→130 calls (D-026)
- P0.7 ANVISA detalhado — operator-overruled (D-047)
- P1.2 cache_control spec_split — reverses B5 (D-019)
- P1.3 eval suite (12 gold + 20 adversarial + 10 compliance traps in references/evals/)
- P1.6 trace_id end-to-end (D-028)

## D-023 pivot impact (2026-04-25)

- source: DESIGN.md §0.3.5
- topic: clarification of plugin runtime

Operator clarified mid-design: this is a Claude Code plugin, not a standalone Anthropic API
client. Rolled back: anthropic.messages.create, ANTHROPIC_API_KEY in plugin scope, manual
cache_control, Token Bucket, $/token tracking, response.content[0].input parsing as runtime
mechanism.

Kept: agent-tools.json schema (now serves as **external validator contract**), `<quote_data>`
wrap, pipeline_state.json, all 3 specs as system prompts referenced from agents/<name>.md,
external validator scripts.

Cost recalculated post-pivot: external APIs ~$25/campaign; Anthropic absorbed by Pro/Max sub.

## Open decisions still pending (DESIGN.md §9)

- source: DESIGN.md §9
- topic: items not yet resolved at last design checkpoint

1. ~~APIFY_TOKEN Infisical promotion~~ (resolved: D-010)
2. Compliance for quote use — paraphrase social, verbatim verifiable reviews (informal policy)
3. Apify plan tier choice (free vs Personal $49/mo) if ≥3 campaigns/month
4. NLP local vs Gemini Flash — §9 says "local default" but §0.1 says "100% Gemini" → see WARNINGS
5. ~~OCR engine: easyocr vs tesseract~~ (resolved: easyocr per §9)
6. ~~Migration of creatina-douravita~~ (resolved: D-048 descartada)
7. C13–C19 severity confirm (largely resolved by D-011)
8. Field manifests for 432 formats (D-012 covers)
9. C20 evidence link verification opt-in vs strict — §9 says "opt-in via --verify-evidence",
   §0.1 says "Sempre verifica (estrito)" → see WARNINGS

## Future extensions (DESIGN.md §10)

- source: DESIGN.md §10
- topic: mentioned but explicitly NOT decided/scoped

- Facebook Ads Library competitive scrape (Scrape Creators API)
- Quote embeddings for semantic search ("me dá quotes que falam de força sem mencionar academia")
- Big idea ranking automation (gen 5 candidates + validator ranks)
- references/campanhas-passadas/ historical reuse

## Recovery patterns (operator playbook)

- source: SKILL.md "Recovery de erros comuns"
- topic: error → action mapping

| Error | Action |
|-------|--------|
| Subagent reports `celula_problematica` | Show to human, offer accept or retry with different hook |
| External validator disagrees with self_validation | Targeted retry with error injected (up to 3) |
| Wavespeed 429 | Backoff exponencial, retry |
| OCR detects EN text | Regenerate with explicit "PT-BR ONLY" injection |
| Matriz coverage <80% | Alert human, offer to run missing cells |
