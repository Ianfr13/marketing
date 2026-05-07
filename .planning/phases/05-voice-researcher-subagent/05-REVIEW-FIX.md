---
phase: 05-voice-researcher-subagent
fixed_at: 2026-05-07
review_path: .planning/phases/05-voice-researcher-subagent/05-REVIEW.md
closure_phase: 05.1-voice-researcher-closure
iteration: 1
findings_total: 15
findings_blocker: 2
findings_warning: 9
findings_info: 4
findings_in_scope: 11
fixed: 2
skipped: 13
status: partial_fix
---

# Phase 5 — Code Review Fix Report (Closure via Phase 5.1)

**Fixed at:** 2026-05-07
**Source review:** `.planning/phases/05-voice-researcher-subagent/05-REVIEW.md`
**Closure phase:** `05.1-voice-researcher-closure`
**Iteration:** 1 (single-pass; Phase 5.1 is gap closure, not iterative review)

## Summary

Phase 5 landed without a verification gate — the BLOCKERs and WARNINGs surfaced
in `05-REVIEW.md` were never closed in-phase. Phase 5.1 is the explicit closure
phase whose stated scope (per `05.1-CONTEXT.md` and ROADMAP) is the two
BLOCKERs plus orthogonal wiring (`phase_1_research.status` transition and
`--trace-id` default). Plans `05.1-01` and `05.1-02` close BL-01 (PII regex
hardening for E.164 + DDD+9+8 phone formats and the RG digit-preceded
false-positive) and BL-02 (server-side Apify cost derivation from a locked
rate table, demoting the actor reply to advisory drift signal). Plan `05.1-03`
wires the orchestration gaps that Phase 8 preflight needs. The 9 WARNINGs
from `05-REVIEW.md` are explicitly deferred with per-finding rationale below
— none are silently dropped — and the 4 INFO carry-overs are listed for
follow-up tracking.

## Fixed Issues

### BL-01: Phone PII regex misses common BR mobile, and RG regex matches dates

**Files modified:**
- `plugins/nanobanana/skills/generate-ad/lib/pii_filter.py` (lines 30–50)
- `plugins/nanobanana/tests/research/test_pii_filter.py` (14 new regression tests)

**Commits:**
- `1957724` — `fix(05): BL-01 harden PII regex (phone E.164/55 prefix; RG anchor)` (the actual GREEN landed during Phase 5 itself, before the closure plan was written)
- `76cc28a` — `test(05.1-01): add BL-01 closure regression tests for PII filter`
- `02f51d9` — `docs(05.1-01): complete BL-01 PII filter closure plan`

**Closure plan:** `05.1-01`

**Applied fix:** The reviewer's suggested regex was applied to `PII_PATTERNS`
with explicit alternation. Phone now covers (a) E.164 with optional `+55` /
`55` country code, (b) DDD+9+8 modern mobile, (c) DDD+8 landline — with or
without parens, spaces, or hyphen — and is bounded by `(?<!\d)` /
`(?!\d)` so it cannot mid-match a longer digit run. RG now uses a
`(?<!\d)` lookbehind to reject digit-preceded false positives (the dates and
product-code shapes the reviewer flagged); the CPF/RG canonical overlap
(`123.456.789-00` matching both) is documented as acceptable per BL-01
note (a) since both fire `contains_pii=True`. Inline `BL-01` markers at
lines 33 and 47 of `pii_filter.py` provide greppable closure traceability.

**Tests:** 14 new BL-01 regression tests grouped in greppable
`TestBL01PhoneRegex` (10 cases: 7 must-match + 3 must-not-match) and
`TestBL01RgRegex` (4 cases). Coverage includes the WhatsApp E.164 paste
(`+5511987654321`), the spaced single-space DDD+9+8 form (`21 987654321`),
and the digit-preceded RG guard (`5512.345.678-9`). Suite went from
**1373 → 1387** (`tests/research/test_pii_filter.py`: 23 → 37 tests).

### BL-02: Apify cost derivation now server-side; actor reply demoted to advisory

**Files modified:**
- `plugins/nanobanana/skills/generate-ad/lib/research_sources.py` (`_RATE_USD_PER_UNIT` promoted to public `RATE_USD_PER_UNIT`, frozen `MappingProxyType`, exported in `__all__`, private alias retained)
- `plugins/nanobanana/skills/generate-ad/scripts/research_voice.py` (cost path replaced; `cost_drift_detected` audit event added; `BudgetSanityError` repurposed as server-side tripwire)
- `plugins/nanobanana/tests/research/test_research_sources.py` (4 `TestRatePublicExport` tests)
- `plugins/nanobanana/tests/research/test_research_voice.py` (4 `TestBL02ServerSideCost` tests + 5 pre-existing BL-02 sanity tests migrated to assert server-derived semantics)

**Commits:**
- `6b07ca7` — `test(05.1-02): add failing test for RATE_USD_PER_UNIT public export`
- `fbef56b` — `feat(05.1-02): expose RATE_USD_PER_UNIT as public frozen mapping`
- `a7675cb` — `test(05.1-02): add BL-02 server-side cost regression tests (RED)`
- `c98fe8f` — `feat(05.1-02): derive Apify cost server-side, demote actor reply to advisory`
- `ebdf944` — `docs(05.1-02): complete BL-02 server-side cost derivation plan`

**Closure plan:** `05.1-02`

**Applied fix:** The reviewer's preferred remediation ("derive cost from the
LOCKED rate table in `lib.research_sources` rather than from the actor reply
at all") was implemented. `guard.charge(amount_usd=cost)` now receives
`(Decimal(len(items)) * RATE_USD_PER_UNIT[canal]).quantize('0.0001')`, derived
server-side from a frozen `MappingProxyType` mapping co-located with `ACTORS`
in `lib.research_sources`. The actor-supplied `run["cost_usd"]` is never
billed; it survives only as an advisory drift signal, emitting a
`cost_drift_detected` audit event when reported and server-derived costs
diverge by more than 20% (informational; the recorded charge is always the
server value). The `BudgetSanityError` class is retained but repurposed as a
defense-in-depth tripwire on the SERVER value when it exceeds
`SINGLE_CALL_MAX_USD = $10` (catches future rate-table or volume-table
mistakes; no longer fires on actor lies, because actor lies cannot reach
the guard). Drift parsing is best-effort and silently swallows
`InvalidOperation`/`TypeError`/`ValueError` so a malformed actor reply
cannot be turned into a DoS vector.

**Tests:** 4 new server-side regression tests prove mock-supplied
`cost_usd` (inflated, negative, NaN-equivalent, drifted) cannot influence
the budget guard. 5 pre-existing BL-02 sanity-ceiling tests migrated from
"actor reply refused" semantics to "actor reply ignored, server value
recorded" semantics (rationale documented in `c98fe8f` commit body and
`05.1-02-SUMMARY.md`). Suite went from **1387 → 1395** (+8 net new
assertions).

## Skipped Issues

The 9 WARNINGs from `05-REVIEW.md` are explicitly deferred — Phase 5.1
scope is BLOCKERs + orchestration wiring per `05.1-CONTEXT.md`, not WARNING
cleanup. Each defers with a rationale and suggested follow-up channel.

### WR-01: ThreadPoolExecutor swallows non-Budget/non-Breaker exceptions

**Status:** Skipped (deferred to Phase 5.x or Phase 9 hardening).

**Rationale:** Defensive-fallthrough exception handling is advisory; no
observed crashes in 1373-baseline → 1401-post-closure test suite, and the
two BLOCKER-class exceptions (`BudgetExceeded`, `CircuitBreakerOpen`) are
already specifically caught and propagated. Fixing this requires adding
`f.cancel()` on sibling futures plus a `log_event(... event="scrape_runtime_error")`
call — straightforward, but out of Phase 5.1's stated scope (BL fixes +
status/trace wiring). Filed for a follow-up hardening pass; does not block
Phase 8 orchestration preflight.

### WR-02: Cosine dedup is order-dependent (greedy first-match)

**Status:** Skipped (defer to Phase 9 end-to-end hardening or a dedicated
classify refactor).

**Rationale:** Determinism is currently incidental — held by the
`(canal, raw_id)` sort key — but no defect manifests under that fixed
sort. The reviewer's preferred fix is union-find for true equivalence
classes, which is a non-trivial algorithmic change touching Q-ID
assignment. The minimum mitigation (a named `DEDUP_SORT_KEY` constant
plus a docstring warning) is a 5-minute change but still constitutes a
WARNING cleanup outside Phase 5.1 scope. Documented for Phase 9 as a
"freeze the sort key + name the constant" task.

### WR-03: `_real_gemini` classify path silently coerces invalid output to "dor"

**Status:** Skipped (defer; couples to validator changes in Phase 7).

**Rationale:** Promoting the fallback to an `"uncategorized"` bucket is the
correct fix, but it cascades into `_check_buckets` in
`validate_research_external.py` (which currently treats `dor ≥ 60% of
target` as PASS) and the validator stats surface — both of which should be
updated together, and both of which interact with the Phase 7 global
validator. Deferred so the bucket-set evolution lands in one coherent
diff with validator support.

### WR-04: `validate_research_external.py` catches all exceptions in `_check_custo`

**Status:** Skipped (deferred; partially mitigated by BL-02 closure).

**Rationale:** The exploit vector the reviewer described — actor or
attacker writes `cost_usd: "lots"` into `fontes_pesquisadas`, swallowed by
the bare `except Exception` in `_check_custo`, validator returns
"under cap" while the real budget already ran — is now substantially
defanged because BL-02 closure (`c98fe8f`) makes the recorded charge
server-derived, not actor-derived. The validator still has the
"silent zero on parse failure" defect, but it can no longer mask a real
budget overrun (the budget is locked by `RATE_USD_PER_UNIT × n_items`
upstream of the validator). Promoting the parse failure to an explicit
`Issue(severity="fail")` is still the right fix, deferred to Phase 7
validator hardening or a follow-up plan that touches
`validate_research_external.py` for other reasons.

### WR-05: `_load_schema` and `_load_cache_index` re-read on every call

**Status:** Skipped (performance + observability; defer).

**Rationale:** The `lru_cache` keyed on `(SCHEMA_PATH, mtime)` is a clean
optimization but the test suite already runs in 54s on a cold cache; this
is not a critical-path bottleneck. The `_load_cache_index` silent-skip on
corrupted entries is the more substantive concern (operator never learns
their cached campaign rotted), and a one-line `log_event(... event=
"cache_index_skip")` would close it — but it's an observability
improvement, not a correctness fix. Both deferred to a future cleanup
batch or to Phase 9 hardening.

### WR-06: Atomic write race — classify_quotes can overwrite raw research_voice output

**Status:** Skipped (deferred; no observed parallel invocations in
production paths).

**Rationale:** Phase 5's scripts do not inherit the workspace flock added
in Phase 4 (commit `f366b6d`). The reviewer correctly identifies that the
sequential-invocation assumption is implicit. However, the orchestrator
established in Phase 8 (commit `5a35722` `feat(08-01): add orchestration
core`) serializes phase invocations through `pipeline_state.transaction`,
so the realistic exposure is "operator hand-runs both scripts in
parallel" — operationally avoidable. The flock fix is mechanical (one
`with workspace_flock(workspace):` wrapper around each write block) and
deferred to a Phase 5.x or Phase 9 cleanup; not blocking phase
verification.

### WR-07: `_run_bootstrap` derives `workspace_root` and `day` from path layout assumptions

**Status:** Skipped (deferred; operationally avoidable with `--day`).

**Rationale:** The implicit `<root>/<day>/<slug>/` shape is a real silent
failure when relative paths are passed without `--day`. The reviewer's
fix is a `re.fullmatch(r"\d{4}-\d{2}-\d{2}", inferred_day)` validation
plus an `EXIT_MISSING` early return — straightforward to apply. Deferred
because Phase 5.1 scope is BL fixes plus status/trace wiring; the
orchestrator (Phase 8) always passes `--day` explicitly, so the broken
path is only reachable via direct CLI use. Filed for follow-up.

### WR-08: `cache_save` slug-derivation from `research_run_id` is fragile

**Status:** Skipped (substantially mitigated by Plan 05.1-03).

**Rationale:** Plan `05.1-03`'s status-transition wiring uncovered the same
silent-failure path the reviewer described (`cache_skip_invalid_slug`
when the trailing-dash `research_run_id` produces an empty `parts[4]`).
The closure plan moved `_mutate_phase_1_research_status(status="completed")`
to the **top** of `_on_validator_pass` precisely so `cache_skip_invalid_slug`
returns leave canonical state coherent (decision documented in
`05.1-03-SUMMARY.md`). The slug-shape regex validation the reviewer
suggested is not yet in place, but the consequence (status stuck at
`pending` for a successful run with a malformed slug) is closed. Adding
the explicit regex check + `cache_skip_invalid_slug` audit event remains a
follow-up.

### WR-09: `.env.example` placeholders use realistic prefixes

**Status:** Skipped (operational nuisance, not a leak vector).

**Rationale:** The reviewer's own assessment: "the risk is operational
nuisance, not a real secret leak, but it's trivially preventable." The
fix is a single-file string replacement in
`plugins/nanobanana/skills/generate-ad/.env.example`. Deferred because
Phase 5.1 commits do not touch `.env.example` and bundling the change here
would muddy the closure git log. Filed as a one-line cleanup for the
next phase that touches secret-handling docs or for a docs-only batch.

## Carry-Forward INFO

The 4 INFO findings are documented follow-ups, out of scope for closure:

### IN-01: `dedup_by_cosine` is O(N²)

`numpy.dot` plus a precomputed norm vector would drop the cost 50–100×.
Out of v1 scope; revisit if `deep` profile volumes ship.

### IN-02: `_default_trace_id` uses second-resolution `int(time.time())`

Two invocations in the same wall-clock second collide. Use
`time.time_ns()` or `int(time.time() * 1000)`. Note: Plan `05.1-03` did
not retouch this — `_resolve_trace_id_default` derives from
`pipeline_state.trace_id_root` (which is set once per pipeline run) and
falls back to the legacy `"research-orchestrator"` literal, so the
collision risk is bounded to direct CLI uses without an existing
`pipeline_state.json`. Still worth fixing for the rare cold-start path.

### IN-03: `MIN_QUOTE_CHARS = 40` duplicated across three sources of truth

`scripts/research_voice.py:87-88`, `lib/pii_filter.py` (implicitly), and
`references/schemas/voz_cliente.schema.json#/properties/texto/minLength`.
Move to `lib.research_sources` as a constant and import everywhere.

### IN-04: `test_pii_strip_applied_to_each_channel` has dead patch code

The `patch.object(_MAC.actor.__wrapped__ if ...)` expression resolves to a
class, not the bound method, so the patch never fires; the test passes
because the dataset mutation works regardless. Either fix the patch or
delete it with a comment.

## Wiring Closures (Phase 5.1 scope, not from 05-REVIEW.md)

These are not 05-REVIEW.md findings — they are orchestration gaps closed
by `05.1-03` and listed here so the cumulative closure picture is complete.

- **Phase status transition (`phase_1_research.status`).** `run_research_agent.py
  --mode finalize` now writes `phase_1_research.status = "completed"` at the
  top of `_on_validator_pass` (covers all validator-pass return paths,
  including `cache_skip_invalid_slug` and `cache_skip_no_slug`) and writes
  `"failed"` only in the retry-exhausted branch of `_on_validator_fail`.
  Mutation is wrapped in `PipelineState.transaction(holder_label=...)` with
  a `pipeline_state_mutation_failed` audit event on write errors. Plan
  reference: `05.1-03`. Commit: `6e12109` (`feat(05.1-03): wire
  phase_1_research status transition in finalize`).
- **`--trace-id` default from `pipeline_state.trace_id_root`.**
  `_resolve_trace_id_default(ws)` reads the persisted `trace_id_root` and
  returns `<trace_id_root>-research`; falls back to the legacy literal
  `"research-orchestrator"` on any read failure with a
  `trace_id_default_fallback` audit event. Plan reference: `05.1-03`.
  Commit: `0818932` (`feat(05.1-03): derive --trace-id default from
  pipeline_state.trace_id_root`).

## Test Status (post-Phase-5.1)

| Scope | Pre-Phase-5.1 | Post-Phase-5.1 | Δ |
|-------|---------------|----------------|---|
| `tests/research/test_pii_filter.py` | 23 | 37 | +14 (BL-01 closure) |
| `tests/research/test_research_sources.py` | (baseline) | +4 | +4 (`TestRatePublicExport`) |
| `tests/research/test_research_voice.py` | (baseline) | +4 migrated +5 | +4 net (`TestBL02ServerSideCost`); 5 BL-02 sanity tests migrated, not net-new |
| `tests/research/test_run_research_agent.py` | (baseline) | +6 | +6 (`TestPhase51StatusTransition` + `TestPhase51TraceIdDefault`) |
| Full nanobanana suite | 1373 | 1401 | +28 |

Wall time: ~54s (cold cache, full suite). No pre-existing test regressed.

---

_Fixed: 2026-05-07_
_Fixer: Claude (gsd-execute-phase, Phase 5.1 closure)_
_Iteration: 1 (single-pass; Phase 5.1 is gap closure, not iterative review)_
