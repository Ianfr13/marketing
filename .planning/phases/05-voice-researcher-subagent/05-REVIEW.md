---
phase: 05-voice-researcher-subagent
reviewed: 2026-04-29T21:30:37Z
depth: standard
files_reviewed: 21
files_reviewed_list:
  - plugins/nanobanana/skills/generate-ad/lib/api_secrets.py
  - plugins/nanobanana/skills/generate-ad/lib/pii_filter.py
  - plugins/nanobanana/skills/generate-ad/lib/research_cache.py
  - plugins/nanobanana/skills/generate-ad/lib/research_sources.py
  - plugins/nanobanana/skills/generate-ad/scripts/classify_quotes.py
  - plugins/nanobanana/skills/generate-ad/scripts/research_voice.py
  - plugins/nanobanana/skills/generate-ad/scripts/run_research_agent.py
  - plugins/nanobanana/skills/generate-ad/scripts/validate_research_external.py
  - plugins/nanobanana/skills/generate-ad/agents/voice-researcher.md
  - plugins/nanobanana/skills/generate-ad/references/schemas/voz_cliente.schema.json
  - plugins/nanobanana/skills/generate-ad/references/schemas/briefing_suggestions.schema.json
  - plugins/nanobanana/skills/generate-ad/references/schemas/research_global.schema.json
  - plugins/nanobanana/tests/research/conftest.py
  - plugins/nanobanana/tests/research/test_pii_filter.py
  - plugins/nanobanana/tests/research/test_research_cache.py
  - plugins/nanobanana/tests/research/test_classify_quotes.py
  - plugins/nanobanana/tests/research/test_research_voice.py
  - plugins/nanobanana/tests/research/test_validate_research_external.py
  - plugins/nanobanana/tests/research/test_run_research_agent.py
  - plugins/nanobanana/tests/research/test_research_schemas.py
  - plugins/nanobanana/tests/research/test_secrets.py
findings:
  blocker: 2
  warning: 9
  info: 4
  total: 15
status: issues_found
---

# Phase 5 — Voice-Researcher Subagent — Code Review

**Reviewed:** 2026-04-29T21:30:37Z
**Depth:** standard
**Files Reviewed:** 21
**Status:** issues_found

## Summary

Phase 5 lands a coherent and largely well-engineered subagent + orchestration
chain. The LGPD gates (pii_filter, hash_username channel-salting, cache_safe
literal-True checks), the schema strictness (`additionalProperties:false` everywhere,
`const: true` on `cache_safe` in research_global), the symlink trust-root reuse,
and the deterministic Q-ID assignment via SHA-256 are all implemented correctly.
D-023 invariant holds: zero `anthropic` / `ANTHROPIC_API_KEY` / `client.messages.create`
appearances in any Python source.

However, **two BLOCKER issues** materially weaken the LGPD posture and the
budget-cap guarantee, and several WARNING issues affect determinism, error
propagation in the threadpool, and secret hygiene in tests. None require
re-architecting the phase — all are localized fixes.

Recommended order of remediation:
1. BL-01 (PII regex hardening — phone false-negative + RG false-positive)
2. BL-02 (Apify cost capture trusts mock-supplied `cost_usd`)
3. WR-01 (ThreadPoolExecutor swallows non-Apify exceptions silently)
4. WR-02..WR-05 (determinism + idempotency leaks in classify/cache)
5. The remaining WARNING/INFO items can be batched.

---

## BLOCKER

### BL-01 — Phone PII regex misses common BR mobile, and RG regex matches dates

**File:** `plugins/nanobanana/skills/generate-ad/lib/pii_filter.py:30-35`

**Issue (split into two interlocking defects):**

(a) **Phone false-negative.** The compiled pattern is
`r"\b\(?\d{2}\)?\s?9?\d{4}-?\d{4}\b"`. The leading `9?` is *optional*, which
means the regex requires only **10 digits** (DDD + 8). A modern Brazilian
mobile is 11 digits (DDD + 9 + 8). When written as `21987654321`
(no separators, no parens), `re.search` matches `2198765432` (10 chars),
*succeeding* — that one is fine. But when written as `21 987654321`
(common WhatsApp/SMS format with one space and no hyphen), the regex
needs `\(?\d{2}\)?\s?9?\d{4}-?\d{4}` to align with `21 987654321`:
- `\d{2}` → `21`
- `\s?` → ` `
- `9?` → `9`
- `\d{4}` → `8765`
- `-?` → (empty)
- `\d{4}` → `4321`

This works. But the format `5511987654321` (E.164 with country code, common
in WhatsApp pastes) presents 13 digits in a row; `\b` at start anchors, the
DDD slot eats `55`, and the regex misclassifies the country code as the area
code, then needs 11 more digits but only has `11987654321` (11 digits) so it
*does* match (the trailing digits go unmatched after `\b` requires a non-word
boundary that is met by end-of-string). **Inconsistent — depending on which
8 digits of the trailing 11 the engine picks, it sometimes matches, sometimes
doesn't.** More serious: a landline `21 3322-4455` (10 digits, no leading 9)
**must** match per the spec ("phone, with or without area-code parens") — and
it does, but only because `9?` is optional. However, the format `(11) 91234-5678`
matches; `(11)91234-5678` (no space) also matches; but **`5511912345678`** (the
literal whatsapp e.164 form a real user pastes) is *not* reliably detected
because the regex backtracks unpredictably with 13 trailing digits.

The user-visible LGPD risk: a quote saying "me chama no whatsapp +5511987654321"
can leak through `scrub_quotes` depending on ordering of other characters.

(b) **RG matches innocent dates.** The compiled pattern is
`r"\b\d{1,2}\.\d{3}\.\d{3}-?[\dXx]\b"`. The `\b` boundary plus `\d{1,2}`
allows it to match `12.345.678-9` (legit RG) but also matches strings like
`5.000.000-1` ("5 milhões e 1") or product codes like `1.234.567-8` that are
common in marketplace listings. More critically, **a Brazilian CPF
`123.456.789-00` will *also* match the RG regex** (they overlap, and Python
`re.search` will find whichever pattern hits first). That last point is benign
(both fire `contains_pii=True`), but the false-positives mean cleaner quotes
get dropped. Acceptable, but worth documenting.

The bigger problem is **(a)**: a missed phone number is a real LGPD violation.

**Fix (apply both):**

```python
PII_PATTERNS: dict[str, re.Pattern[str]] = {
    "cpf": re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b"),
    "email": re.compile(r"[\w._-]+@[\w.-]+\.\w{2,}"),
    # Phone: explicit alternation to cover (a) E.164 with +55, (b) DDD+9+8,
    # (c) DDD+8 landline, with or without parens/space/hyphen.
    "phone": re.compile(
        r"(?:\+?55\s?)?"           # optional country code
        r"\(?\d{2}\)?[\s-]?"       # DDD with optional parens/space/hyphen
        r"9?\d{4}[\s-]?\d{4}"      # 9-prefix optional, then 8 digits with optional separator
        r"(?!\d)"                  # negative lookahead — refuse trailing digits
    ),
    # RG: require dotted form; reject if preceding char is a digit (avoid CPF overlap)
    "rg": re.compile(r"(?<!\d)\d{1,2}\.\d{3}\.\d{3}-?[\dXx]\b"),
}
```

Add coverage: `tests/research/test_pii_filter.py` should cover
`+5511987654321`, `(11) 91234-5678`, `11912345678`, and the CPF/RG overlap case.

**Severity: BLOCKER** — direct LGPD compliance violation; the project's own
spec §3.1 says "nenhuma quote com telefone sai para disco."

---

### BL-02 — Apify cost is read from the actor response without bounds — mock or actor can lie

**File:** `plugins/nanobanana/skills/generate-ad/scripts/research_voice.py:239-246`

**Issue:** The cost-determination logic is:

```python
cost_raw = run.get("cost_usd")
if cost_raw is None:
    units = run.get("usage", {}).get("ACTOR_COMPUTE_UNITS", 0)
    cost_raw = Decimal(str(units)) * Decimal("0.10")
cost = cost_raw if isinstance(cost_raw, Decimal) else Decimal(str(cost_raw))

guard.charge(provider="apify", amount_usd=cost, ...)
```

Two correctness problems:

1. **Trust without bound.** Whatever the actor (or, in tests, the mock) returns
   in `run["cost_usd"]` is forwarded to the budget guard verbatim. There is **no
   sanity ceiling** (e.g. `min(cost, single_call_max_usd)`), no positivity check
   (a negative `cost_usd` would *credit* the budget), and no zero-floor. The
   real Apify SDK can in principle return `null`, `0`, or — under a billing
   bug — a wildly inflated number; either silently passes through.

2. **`Decimal(str(float))` precision drift.** When the actor returns a float
   `0.30`, `Decimal(str(0.30))` is `Decimal('0.30')` (good). But `cost_raw` from
   `run.get("usage", {}).get("ACTOR_COMPUTE_UNITS", 0)` is an `int` or `float`;
   multiplying by `Decimal("0.10")` is fine *only* when units is int. The mock
   uses `float(cost) * 10` — for `cost=Decimal("0.30")` this is `3.0` (float),
   then `Decimal(str(3.0)) * Decimal("0.10")` gives `Decimal('0.300')`,
   which is correct here, but the moment the SDK returns a float like `0.30000000000000004`
   (typical IEEE drift on multiply-add), the recorded cost will be off by a
   trailing digit — invisible in this batch, but accumulates over many runs.

Combined with the fact that **`cost_usd` is what determines whether
SyncExternalGuard.charge raises BudgetExceeded**, an inflated/negative
upstream value bypasses the $25 cap.

**Fix:**

```python
cost_raw = run.get("cost_usd")
if cost_raw is None:
    units = run.get("usage", {}).get("ACTOR_COMPUTE_UNITS", 0)
    if not isinstance(units, (int, float)) or units < 0:
        units = 0
    cost_raw = Decimal(str(units)) * Decimal("0.10")
elif not isinstance(cost_raw, Decimal):
    cost_raw = Decimal(str(cost_raw))

# Sanity floor + per-call ceiling (defense in depth before guard.charge).
SINGLE_CALL_MAX = Decimal("10.00")  # no single Apify call should exceed $10
if cost_raw < 0:
    raise ValueError(f"actor {actor_id} returned negative cost {cost_raw}")
if cost_raw > SINGLE_CALL_MAX:
    raise ValueError(
        f"actor {actor_id} reported cost {cost_raw} > single-call ceiling "
        f"{SINGLE_CALL_MAX}; refuse to charge"
    )
cost = cost_raw
```

Better, derive cost from the LOCKED rate table in `lib.research_sources` rather
than from the actor reply at all (the table exists exactly so cost is
deterministic and unspoofable).

**Severity: BLOCKER** — the $25/$50 budget hard cap (CON-budget) is the most
load-bearing safety constraint in the entire skill. Trusting `run["cost_usd"]`
unconditionally defeats it.

---

## WARNING

### WR-01 — ThreadPoolExecutor swallows non-Budget/non-Breaker exceptions

**File:** `plugins/nanobanana/skills/generate-ad/scripts/research_voice.py:382-407`

**Issue:** The `with ThreadPoolExecutor(...) as ex:` block calls `fut.result()`
in a loop. Any exception raised inside `run_apify_scrape` propagates out of
`fut.result()`. `CircuitBreakerOpen` and `BudgetExceeded` get specific handlers,
but **any other exception** (e.g. `ValueError("unknown channel")` raised at line
215, `KeyError` from a malformed Apify response, `OSError` from atomic_write,
network timeout from the SDK) falls into the bare `except Exception` at
line 405-407 marked `pragma: no cover — defensive fallthrough`.

That handler:
- Does not call `log_event` (so the failure leaves no jsonl audit trail)
- Returns `EXIT_RUNTIME` (1) — but the executor's `__exit__` will *also*
  call `shutdown(wait=True)`, meaning if 8 channels are running and channel #2
  raises, channels #3-#8 keep running to completion and may charge the budget
  even though the orchestrator already decided to fail. Their results are
  written to disk but their failures are not propagated.

**Fix:** Cancel pending futures on first exception, and log:

```python
except CircuitBreakerOpen as e:
    ...
except BudgetExceeded as e:
    ...
except Exception as e:
    log_event(workspace, phase="research", event="scrape_runtime_error",
              trace_id=trace_id, error=type(e).__name__, message=str(e))
    print(f"runtime: {type(e).__name__}: {e}", file=sys.stderr)
    # Cancel siblings — best-effort
    for f in futs:
        f.cancel()
    return EXIT_RUNTIME
```

And consider `ex.shutdown(wait=False, cancel_futures=True)` (Python ≥3.9)
in the failure path.

---

### WR-02 — Cosine dedup is order-dependent (greedy first-match)

**File:** `plugins/nanobanana/skills/generate-ad/scripts/classify_quotes.py:140-179`

**Issue:** `dedup_by_cosine` does a single greedy pass: for each quote, it
clusters with the *first* kept quote whose cosine ≥ threshold, ignoring any
later kept quote that might be more similar. Combined with the input sort
key `(canal, raw_id)` this is *deterministic* for a fixed input set — good —
but it **violates transitivity**: A may cluster with B (cosine 0.93), C may
cluster with B (cosine 0.93), but A↔C might be 0.85 (below threshold). All
three end up in B's cluster, which is intended; however, if input order were
`[A, C, B]`, A and C would both spawn separate clusters and B would join
whichever it scanned first. Since the upstream sort fixes the order, this is
*currently* deterministic, but the determinism is incidental — any change to
the sort key (e.g. someone "improves" it to sort by score_qualidade desc to
"keep the best") silently re-clusters and re-numbers Q-IDs across reruns.

**Fix:** Document the dependency explicitly at the top of `dedup_by_cosine`,
and freeze the sort key in a named constant. Better: use a true equivalence
class (union-find) so the result is sort-order-independent.

```python
DEDUP_SORT_KEY = lambda q: (q["canal"], q["raw_id"])  # do not change without bumping pipeline_version
```

---

### WR-03 — `_real_gemini` classify path silently coerces invalid output to "dor"

**File:** `plugins/nanobanana/skills/generate-ad/scripts/classify_quotes.py:208-213, 273-281`

**Issue:** Both `classify_batch` (line 211) and `_real_gemini.classify`
(line 281) fall back to `"dor"` whenever the model returns something outside
the 5-bucket whitelist. This is presented as "neutral fallback — never crash
on stray output", but in practice it **silently inflates the `dor` bucket** —
hiding both prompt-injection attempts (the spec §0.3 padding) and genuine
classifier confusion. Worse, `_check_buckets` in `validate_research_external.py`
treats `dor` ≥ 60% of target as PASS, so a flood of mis-classified-as-dor
quotes can mask a thin desejo/objeção bucket.

**Fix:** Promote the fallback to an explicit "uncategorized" bucket that is
NOT counted toward any of the 5 targets and IS surfaced in the validator
stats:

```python
if bucket not in VALID_BUCKETS:
    bucket = "uncategorized"  # reported in stats, not counted toward floors
out.append(bucket)
```

Then reject `"uncategorized"` from `_check_buckets` and surface a warn-level
issue per uncategorized count.

---

### WR-04 — `validate_research_external.py` catches all exceptions in `_check_custo`, hiding malformed cost

**File:** `plugins/nanobanana/skills/generate-ad/scripts/validate_research_external.py:207-223`

**Issue:**

```python
total = Decimal("0")
for f in voz.get("fontes_pesquisadas", []) or []:
    try:
        total += Decimal(str(f.get("cost_usd", 0)))
    except Exception:  # noqa: BLE001 — anything non-numeric counts as zero
        continue
```

A non-numeric `cost_usd` (e.g. an attacker-supplied YAML string `"100"` —
which actually *would* parse to Decimal 100, fine — but `"$$"` or a list)
gets swallowed and contributes 0. If the agent (or attacker via the cache)
inserts `cost_usd: "lots"` into one of N fontes, validator concludes
"under cap" while the real budget already ran. Coupled with WR-05 below
(no integer/numeric type assertion in the schema) this is an exploitable
silent-failure path.

The schema *does* declare `cost_usd: {"type": "number"}`, but `_check_custo`
runs **before** schema validation in the issue list (lines 369-384); the
schema error gets reported but `_check_custo` had already returned an
incorrect `under-cap` verdict.

**Fix:** Either (a) reorder so `_check_schema` runs first and short-circuits,
or (b) re-raise the malformed-cost case as an explicit `Issue(severity="fail")`:

```python
try:
    total += Decimal(str(f.get("cost_usd", 0)))
except (InvalidOperation, TypeError, ValueError):
    return [Issue(check="custo_estimado", severity="fail",
                  message=f"non-numeric cost_usd in fonte {f.get('canal')}")]
```

---

### WR-05 — `_load_schema` and `_load_cache_index` re-read on every save / bootstrap

**File:** `plugins/nanobanana/skills/generate-ad/lib/research_cache.py:111-117`
and `plugins/nanobanana/skills/generate-ad/scripts/run_research_agent.py:97-108`

**Issue:** `_load_schema()` calls `SCHEMA_PATH.read_text()` on every `save()`.
The justification ("small file, lets tests monkeypatch") is reasonable, but
the same file is *also* needed by `validate_research_external.py:362` and by
the test suite — and the in-script comment is stale because Phase 4's
`format_loader` solved the same monkeypatch-vs-cache tension with
`@lru_cache(maxsize=None)` keyed on the resolved path. Result: every save() does
disk IO + JSON parse for ~5KB; under the test suite this fires hundreds of times.

`_load_cache_index` (run_research_agent.py:97) silently swallows
`Exception: noqa: BLE001 — corrupted cache entry: skip` for **every** YAML in
research_global. A corrupted cache entry should at minimum emit an
`event="cache_index_skip_corrupted"` jsonl event — otherwise the operator never
learns one of their cached campaigns has rotted.

**Fix:** Add `@functools.lru_cache(maxsize=1)` keyed on `(SCHEMA_PATH, mtime)`
to `_load_schema`, and emit a `log_event(... event="cache_index_skip", file=str(f))`
in `_load_cache_index`'s except block.

---

### WR-06 — Atomic write race: classify_quotes can overwrite raw research_voice output

**File:** `plugins/nanobanana/skills/generate-ad/scripts/classify_quotes.py:419-420`
and `plugins/nanobanana/skills/generate-ad/scripts/research_voice.py:248`

**Issue:** Both scripts write under `<workspace>/research/` with `atomic_write_text`,
but neither acquires the workspace flock that Phase 4 added (commit f366b6d
"workspace flock prevents concurrent run_tasks double-charge"). The spec assumes
sequential invocation under the agent, but nothing *enforces* that assumption.
If the agent (or a future re-driver) launches `research_voice` and
`classify_quotes` in parallel — or two `classify_quotes` instances — the second
write to `classified/quotes.json` clobbers the first without warning.

This is the same defect category Phase 4 fixed; the new Phase 5 scripts didn't
inherit the protection.

**Fix:** Add the same `with workspace_flock(workspace):` wrapper around the
write block in both scripts.

---

### WR-07 — `_run_bootstrap` derives `workspace_root` and `day` from path layout assumptions

**File:** `plugins/nanobanana/skills/generate-ad/scripts/run_research_agent.py:307-315`

**Issue:**

```python
ws_arg: Path = args.workspace
if args.day is not None:
    day = args.day
    workspace_root = ws_arg.parent.parent
else:
    # Try to infer from path; fall back to today.
    day = ws_arg.parent.name
    workspace_root = ws_arg.parent.parent
```

Both branches set `workspace_root = ws_arg.parent.parent`. That's correct only
when `--workspace` is passed as `<root>/<day>/<slug>/`. If the operator passes
a relative path like `./creatina-test`, `parent.parent` is `.` (or worse, `/`
if the cwd is `/foo/bar`), and `ws_bootstrap` happily creates the workspace at
the wrong location. The "infer day from path" comment also lies: it doesn't
fall back to today, it just uses `ws_arg.parent.name` regardless of whether
that string parses as a date.

**Fix:** Validate the inferred shape:

```python
if args.day is None:
    inferred_day = ws_arg.parent.name
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", inferred_day):
        print(f"--day omitted and {ws_arg.parent.name!r} is not YYYY-MM-DD; "
              f"pass --day explicitly", file=sys.stderr)
        return EXIT_MISSING
    day = inferred_day
```

---

### WR-08 — `cache_save` slug-derivation from `research_run_id` is fragile

**File:** `plugins/nanobanana/skills/generate-ad/scripts/run_research_agent.py:386-393`

**Issue:**

```python
if rrid.startswith("VR-") and rrid.count("-") >= 4:
    parts = rrid.split("-", 4)
    if len(parts) == 5:
        slug = parts[4]
```

The `research_run_id` pattern is `^VR-\d{4}-\d{2}-\d{2}-[a-z0-9-]+$` (per
schema). For `"VR-2026-04-29-creatina-test"`, `split("-", 4)` yields
`["VR", "2026", "04", "29", "creatina-test"]` — works. But the
`rrid.count("-") >= 4` guard accepts `"VR-2026-04-29-"` (trailing dash), which
gives `parts[4] == ""` — `assert_valid_slug("")` then raises ConventionViolation
*inside* `cache_save`, and the bare `except Exception` at line 421 turns that
into a silent `cache_skip_error` event. The operator sees no slug-resolution
failure.

**Fix:** Validate the slug shape inline before calling `cache_save`, and emit
an explicit event when the regex fails:

```python
if not slug or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug):
    log_event(ws, phase="research", event="cache_skip_invalid_slug",
              trace_id=trace_id, attempted_slug=slug)
    return EXIT_OK
```

---

### WR-09 — `.env.example` placeholders use realistic prefixes

**File:** `plugins/nanobanana/skills/generate-ad/.env.example:5-7`

**Issue:** The placeholder values `apify_api_xxxxx...` and `AIzaSy_xxxxx...`
use the exact prefixes of real production tokens. Static-analysis tools
(GitHub secret scanning, gitleaks, trufflehog) routinely flag any string
matching `apify_api_[A-Za-z0-9_]{20,}` or `AIza[0-9A-Za-z\-_]{30,}` —
and the placeholders here are *just under* those length thresholds, which
means the file is one careless typo away from triggering an org-wide secret
alert. The risk is operational nuisance, not a real secret leak, but it's
trivially preventable.

**Fix:** Replace with clearly fake markers:

```
APIFY_TOKEN=<set-via-infisical>
GEMINI_KEY=<set-via-infisical>
WAVESPEED_KEY=<set-via-infisical>
```

---

## INFO

### IN-01 — `dedup_by_cosine` is O(N²); flagged for awareness only

**File:** `plugins/nanobanana/skills/generate-ad/scripts/classify_quotes.py:155-159`

The pairwise loop is fine at the standard volume (~5000 brutas, ~145
consolidated), but `cosine` itself is a Python loop over 768 floats — that's
~110k float ops per pair. At 5000×5000 that's 27 billion ops in pure Python.
`numpy.dot` plus a precomputed norm vector would drop this 50-100×. Out of
v1 scope (performance), but worth noting for a follow-up if `deep` profile
volumes ship.

### IN-02 — `_default_trace_id` uses `int(time.time())` — second-resolution collision risk

**File:** `plugins/nanobanana/skills/generate-ad/scripts/research_voice.py:295-298`

Two invocations in the same wall-clock second (test runners, retry storms)
produce the same trace_id. Use `time.time_ns()` or `int(time.time() * 1000)`
for ms resolution.

### IN-03 — `MIN_QUOTE_CHARS = 40` is duplicated in pii_filter and research_voice contexts

**File:** `plugins/nanobanana/skills/generate-ad/scripts/research_voice.py:87-88`

The schema also enforces `texto.minLength: 40` in voz_cliente.schema.json line 96.
Three sources of truth for the same value (40); one of them ought to be the
import target. Move to `lib.research_sources` as `MIN_QUOTE_CHARS` constant
and import everywhere.

### IN-04 — Test `test_pii_strip_applied_to_each_channel` has dead code

**File:** `plugins/nanobanana/tests/research/test_research_voice.py:194-218`

The test imports `MockApifyClient as _MAC`, then constructs a baroque
`patch.object(_MAC.actor.__wrapped__ if hasattr(...) else type(...), "call", ...)`
expression that resolves to a `_MockActor` class but never actually applies
because `_patched_call` is bound to `mock_apify_client.actor("trudax/...")`'s
returned instance, not the class. The test happens to pass because the
mutation to `mock_apify_client._datasets[ds_id].append(...)` works regardless
of whether the patch fires. The test is misleading: it claims to inject a
PII-bearing item via patching, but actually mutates dataset state directly.
Either fix the patch or delete it and add a comment explaining the dataset
mutation pattern.

---

_Reviewed: 2026-04-29T21:30:37Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
