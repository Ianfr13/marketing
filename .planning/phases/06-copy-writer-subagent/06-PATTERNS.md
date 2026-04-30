# Phase 6: copy-writer subagent — Pattern Map

**Mapped:** 2026-04-30
**Files analyzed:** 12 new (+ 4 modified) source units; 1 reference text file
**Analogs found:** 11/12 with strong/exact match (+ 1 partial); test files all pair 1:1 with Phase 5 analogs

**Scope of analog search:** `plugins/nanobanana/skills/generate-ad/{agents,scripts,lib,references/schemas}` and `plugins/nanobanana/tests/research/`. Phase 5 (voice-researcher) is the dominant reference — D6-01..D6-31 explicitly call for parity with Phase 5 conventions wherever possible.

---

## File Classification

### New source files

| New file | Role | Data flow | Closest analog | Match |
|----------|------|-----------|----------------|-------|
| `plugins/nanobanana/skills/generate-ad/agents/copy-writer.md` | agent (prompt MD + frontmatter) | request-response | `agents/voice-researcher.md` | exact |
| `plugins/nanobanana/skills/generate-ad/scripts/build_copy.py` | script (CLI orchestrator) | event-driven (Task fan-out → finalize) | `scripts/run_research_agent.py` | exact |
| `plugins/nanobanana/skills/generate-ad/scripts/validate_copy_external.py` | script (CLI validator, Python-pure) | batch / transform | `scripts/validate_research_external.py` | exact |
| `plugins/nanobanana/skills/generate-ad/scripts/render_copy_review.py` | script (CLI renderer) | transform (YAML → MD) | `scripts/run_research_agent.render_initial_briefing` (template+atomic_write) | partial (no exact analog for ASCII-mockup renderer) |
| `plugins/nanobanana/skills/generate-ad/lib/copy_compliance.py` | lib (regex blacklist + helpers) | request-response (pure func) | `lib/pii_filter.py` | exact (regex/word-boundary, single source of truth) |
| `plugins/nanobanana/skills/generate-ad/lib/copy_embeddings.py` | lib (cosine + batch embed) | batch (Gemini embedding-004) | `scripts/classify_quotes.py` (`cosine`, `dedup_by_cosine`, embed batches) | exact |
| `plugins/nanobanana/skills/generate-ad/lib/copy_pt_br.py` | lib (whitelist loader + EN detector) | request-response (pure func) | `lib/pii_filter.py` (regex compile pattern) + `classify_quotes.detect_pt_status` | role-match |
| `plugins/nanobanana/skills/generate-ad/lib/prompt_safety.py` | lib (`wrap_untrusted` helper) | transform (str → wrapped str) | none — new pattern; closest is `lib/atomic.atomic_write_text` (small pure helper module) | partial |
| `plugins/nanobanana/skills/generate-ad/lib/copy_render.py` *(D6-18 helper)* | lib (ASCII box renderer) | transform | none — new utility; modeled on Phase 5 `render_initial_briefing` line-list-then-join | partial |
| `plugins/nanobanana/skills/generate-ad/references/schemas/copy_candidate.schema.json` | schema (Draft 7) | n/a | `references/schemas/voz_cliente.schema.json` (Draft 2020-12 → Draft 7 mirror) | role-match |
| `plugins/nanobanana/skills/generate-ad/references/schemas/copy_bank.schema.json` | schema (Draft 7) | n/a | existing stub at same path (line 1–35) + `voz_cliente.schema.json` for object-collection idiom | exact (file already stubbed; this phase **expands** it) |
| `plugins/nanobanana/skills/generate-ad/references/schemas/pt-br-exceptions.txt` | reference (plain text whitelist) | n/a | none — new file | new |

### Modified source files (touch points)

| File | Modification | Reason |
|------|--------------|--------|
| `lib/conventions.py` `LOG_PHASES` | add `"copy-build"` to frozenset | D6 logger topic enabled (the existing set already has `"copy_build"`; D6-03 spelling is **`copy-build`** — see Caveat below) |
| `lib/conventions.py` `PIPELINE_PHASE_KEYS` | already has `phase_3a_copy` | no change — re-used by `external_guard.charge` |
| `lib/workspace.py` | optional `bootstrap_copy_bank(ws)` helper creating `<ws>/copy_bank/` | D6-29 |
| `references/agent-tools.json` `#/copy_writer` | already present (Draft 2020-12) — used as parity source | D6-06 |

### New test files

| New test | Closest analog | Notes |
|----------|----------------|-------|
| `tests/copy/conftest.py` | `tests/research/conftest.py` | reuse `MockGeminiClient.embed_content` for embeddings; introduce `MockTaskRunner` |
| `tests/copy/test_build_copy.py` | `tests/research/test_run_research_agent.py` | bootstrap/finalize, retry signal, fallback path |
| `tests/copy/test_validate_copy_external.py` | `tests/research/test_validate_research_external.py` | exact mirror — fixture-driven Issue lists, exit codes |
| `tests/copy/test_render_copy_review.py` | `tests/research/test_run_research_agent.py::test_render_initial_briefing` | str-in-str assertions on rendered MD |
| `tests/copy/test_copy_compliance.py` | `tests/research/test_pii_filter.py` | regex word-boundary edge cases |
| `tests/copy/test_copy_embeddings.py` | `tests/research/test_classify_quotes.py` (cosine, dedup, batching) | `MockGeminiClient` reuse |
| `tests/copy/test_copy_pt_br.py` | `tests/research/test_pii_filter.py` + `test_classify_quotes::detect_pt_status` | whitelist load, accent preservation |
| `tests/copy/test_prompt_safety.py` | `tests/research/test_pii_filter.py` (regex coverage style) | wrap+anti-jailbreak regex |
| `tests/copy/test_schema_parity.py` | `tests/research/test_research_schemas.py` | Draft 2020-12 (agent-tools.json) ↔ Draft 7 (copy_candidate.schema.json) parity |
| `tests/copy/test_copy_writer_agent.py` | `tests/research/test_voice_researcher_agent.py` | static frontmatter + body-content invariants |
| `tests/copy/test_copy_writer_e2e.py` | `tests/research/test_voice_researcher_e2e.py` | full bootstrap → finalize → render with mocks |

---

## Pattern Assignments

### `agents/copy-writer.md` (agent, request-response)

**Analog:** `plugins/nanobanana/skills/generate-ad/agents/voice-researcher.md` (lines 1–355 — exact peer)

**Frontmatter pattern** (lines 1–7 of analog):
```markdown
---
name: voice-researcher
description: Pesquisa voz do cliente para campanhas DR brasileiras (suplementos 50+). Orquestra Apify (scrape) + Gemini (classify+dedup) + síntese em 7 arquivos YAML/MD. Use quando o usuário pedir pesquisa de voz, research, voz cliente, ou através do skill /generate-ad pesquisar.
tools: Bash, Read, Write, Glob, Grep, WebSearch
model: opus
color: blue
---
```
**Apply to copy-writer:** `name: copy-writer`, `tools: Read, Write, Bash` (per D6-01 — narrower set; no WebSearch, no Glob/Grep needed by spec §0.5 read-on-demand list), `model: opus`, `color`: pick distinct from `blue`.

**Spec-pointer header** (lines 9–13):
```markdown
> **Contrato canônico:** este prompt é uma síntese operacional. A fonte da verdade é
> `plugins/nanobanana/skills/generate-ad/references/research-agent.spec.md` (§0–§14, ~880 linhas).
> Em caso de divergência entre este prompt e a spec, **a spec vence**. Leia-a inteira antes de começar.
```
**Apply:** point to `references/copy-agent.spec.md` (942 linhas, §0–§14).

**Body section structure to mirror** (analog headings, copy-writer must include equivalents):
- §1 Identidade (lines 17–34) — paragraph + "O que você FAZ / NÃO faz" lists
- §2 Inputs (lines 36–55) — `cell` block, `briefing` block
- §3 Constraints inegociáveis (lines 63–113) — numbered subsections, each constraint as bullets with line "→ flag" or "→ bloqueia"
- §4 Imunidade prompt injection (lines 115–135) — D6-14 demands literal text from spec §0.3 here
- §5 Workflow Determinístico (lines 137–263) — 10 numbered steps (copy-writer's are spec §6 self-validation 10 checks; differ in content but same shape)
- §6 Retry Protocol (lines 265–276) — table of erro→ação
- §9 Anti-patterns globais (lines 311–326) — exact mirror of spec §9, 10 numbered items
- §11 Contrato Canônico (lines 343–354) — closing with file paths

**D-023 invariant phrase** (line 304, must repeat literal in copy-writer):
```markdown
- **Não usa anthropic.messages.create / `import anthropic` / variável de ambiente para chave
  Anthropic** — você JÁ É um subagente Claude Code (D-023 plugin pivot).
```

**`min_lines ≥ 280` invariant** is enforced by `tests/research/test_voice_researcher_agent.py:68`. Apply same floor to `tests/copy/test_copy_writer_agent.py`.

---

### `scripts/build_copy.py` (script CLI, event-driven orchestrator)

**Analog:** `scripts/run_research_agent.py` (lines 1–534 — exact peer; bootstrap/finalize lifecycle is identical pattern)

**Module docstring + exit codes** (lines 1–32, 73–77):
```python
"""run_research_agent.py — Orchestrator entry point for /generate-ad pesquisar.
...
Exit codes:
  0 — ok
  1 — runtime error
  2 — missing config / outputs
  3 — validator failed AFTER 1 retry (humano decide)
  4 — validator failed; retry signal to Skill (re-dispatch Task with retry_briefing.md)
"""
EXIT_OK: int = 0
EXIT_RUNTIME: int = 1
EXIT_MISSING: int = 2
EXIT_FAIL: int = 3
EXIT_RETRY: int = 4
```
**Apply to build_copy.py:** identical exit code constants. Cell-level retry semantics (D6-30: 3 retries before fallback) live INSIDE finalize, not as a new exit code — exit `4` still means "Skill should re-dispatch the failed cells".

**`sys.path` bootstrap** (lines 53–56) — copy verbatim:
```python
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))
```

**Required outputs constant** (lines 79–87) — for build_copy.py replace 7 research files with consolidated bank artifacts:
```python
REQUIRED_OUTPUTS: tuple[str, ...] = (
    "voz_cliente.yaml", ...
)
```
Copy version: `("copy_bank.yaml", "copy_bank.review.md")` checked at finalize; per-cell `cell_*.yaml` files validated by glob (D6-29: cell present on disk = done).

**Argparse + main split** (lines 278–312):
```python
parser.add_argument("--mode", choices=["bootstrap", "finalize"], required=True, ...)
parser.add_argument("--workspace", required=True, type=Path, ...)
parser.add_argument("--briefing-json", type=Path, default=None, ...)
parser.add_argument("--trace-id", default="research-orchestrator", ...)
...
if args.mode == "bootstrap":
    return _run_bootstrap(args)
return _run_finalize(args, validator_runner=validator_runner or _default_validator)
```
Apply: same `--mode {bootstrap,finalize}`, `--trace-id` default `"copy-orchestrator"`. `bootstrap` writes `<ws>/copy_bank/.partial/cell_briefings/cell_<id>.md` per cell (one file per Task dispatch); `finalize` consolidates `cell_*.yaml` → `copy_bank.yaml` (atomic) → runs `validate_copy_external.py` → writes `copy_bank.review.md`.

**Subprocess validator default** (lines 256–266) — copy verbatim with renamed file:
```python
def _default_validator(ws: Path) -> int:
    return subprocess.call([
        sys.executable,
        str(SCRIPT_DIR / "validate_research_external.py"),
        "--workspace", str(ws),
    ])
```

**Retry counter idiom** (lines 239–253) — file-based, atomic-write counter at `<ws>/research/.partial/retry_count.txt`. Apply to copy at `<ws>/copy_bank/.partial/retry_count_<cell_id>.txt` (per-cell, not global, per D6-30).

**Camada-1 prompt-injection wrap** (D6-13) is invoked HERE at bootstrap-render time. Use `lib.prompt_safety.wrap_untrusted` on every quote text before embedding into the cell briefing markdown. **Critical:** the wrap happens in `build_copy.py`, not the agent (per `<specifics>` block: "Wrap deterministically em Python = barreira fora do LLM").

**Log topic:** `phase="copy-build"` (note: the existing `LOG_PHASES` frozenset at `lib/conventions.py:106-112` uses underscores — `"copy_build"`. **Caveat:** D6-03 says `copy-build` (hyphen) but conventions.py already has `copy_build` (underscore). Decision needed at planner stage; safer pattern is to **add a new entry** rather than rename, OR pick the underscore form to avoid touching conventions semantics; the file naming `copy-build.jsonl` is generated by `_phase_filename` at `logger.py:25-26` which converts `_` → `-` for file output, so passing `phase="copy_build"` is what produces `copy-build.jsonl` on disk. Use **`copy_build`** as the in-Python phase string; the JSONL fragment will be `copy-build.jsonl` automatically.

---

### `scripts/validate_copy_external.py` (script CLI, batch transform — Python-pure, NO LLM)

**Analog:** `scripts/validate_research_external.py` (lines 1–513 — exact peer; D6-07 explicitly mirrors D5-15 contract)

**Issue dataclass** (lines 90–101) — copy verbatim:
```python
@dataclass(frozen=True)
class Issue:
    check: str          # e.g. "lgpd", "volume_bucket", "schema_valid"
    severity: str       # "fail" | "warn" | "info"
    message: str
    fixable: bool = True
```
For copy use checks: `"compliance"`, `"length"`, `"pt_br"`, `"regex"`, `"rastreabilidade"`, `"mecanismo_evidencia"`, `"anti_redundancia_intra"`, `"anti_redundancia_global"`, `"hook_compatibility"`, `"placement_compatibility"`, `"prompt_injection_leak"`, `"discrepancy"`, `"schema_valid"`.

**Per-check function signature** (lines 109–144 example):
```python
def _check_schema(voz: dict, schema: dict) -> list[Issue]:
    """[9] schema_valid — Draft 2020-12 vs voz_cliente.schema.json."""
    validator = Draft202012Validator(schema)
    issues: list[Issue] = []
    for err in validator.iter_errors(voz):
        path = err.json_path or "$"
        issues.append(Issue(check="schema_valid", severity="fail",
                            message=f"{path}: {err.message[:200]}"))
    return issues
```
Copy uses **Draft 7** (D6-04) → swap `Draft202012Validator` for `Draft7Validator`. Each of the 10 spec §6 checks → its own `_check_<name>` function returning `list[Issue]`.

**Compliance check (replaces `_check_lgpd`, lines 147–163)** — same word-boundary pattern as PII:
```python
def _check_lgpd(voz: dict) -> list[Issue]:
    issues: list[Issue] = []
    for q in voz.get("quotes_brutas", []) or []:
        texto = q.get("texto", "")
        if not isinstance(texto, str):
            continue
        if contains_pii(texto):
            qid = q.get("id", "?")
            issues.append(Issue(check="lgpd", severity="fail",
                                message=f"quote {qid}: PII detected — {texto[:80]}..."))
    return issues
```
Copy version iterates `candidate["text_lock"]` fields and calls `lib.copy_compliance.contains_proibido(text, blacklist)`. Uses identical field-walk → first-match → fail-issue idiom.

**Top-level entry + return tuple** (lines 365–435):
```python
def validate_research_external(workspace: Path) -> tuple[list[Issue], dict]:
    ...
    if not voz_path.exists():
        raise FileNotFoundError(str(voz_path))
    voz = yaml.safe_load(voz_path.read_text(encoding="utf-8")) or {}
    ...
    schema_path = SKILL_DIR / "references" / "schemas" / "voz_cliente.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    issues: list[Issue] = []
    issues += _check_cache_lookup(voz)
    issues += _check_custo(voz)
    issues += _check_buckets(voz)
    ...
    stats = {"n_issues": len(issues),
             "n_fail": sum(1 for i in issues if i.severity == "fail"),
             "n_warn": sum(1 for i in issues if i.severity == "warn"),
             "n_info": sum(1 for i in issues if i.severity == "info")}
    return issues, stats
```
Apply: `validate_copy_external(workspace) -> tuple[list[Issue], dict]`. Iterates every `cell_*.yaml` under `<ws>/copy_bank/` AND the consolidated `copy_bank.yaml` if present. Each candidate gets all 10 checks.

**Discrepancy check (D6-09)** — lines 334–357:
```python
def _check_discrepancy(disk_n: int, agent_n: Any, name: str) -> list[Issue]:
    """D5-15 — agent claim vs disk reality. >15% diff → fail."""
    if agent_n is None:
        return []
    try:
        agent_int = int(agent_n)
    except (TypeError, ValueError):
        return []
    denom = max(abs(disk_n), abs(agent_int))
    if denom == 0:
        return []
    diff = abs(disk_n - agent_int) / denom
    if diff > DISCREPANCY_THRESHOLD:
        return [Issue(check="discrepancy", severity="fail",
                      message=f"{name}: agent={agent_int}, disk={disk_n}, diff={diff:.1%} > {DISCREPANCY_THRESHOLD:.0%}")]
    return []
```
Copy version: `agent self_validation` (e.g. `length_ok: true`) vs validator finding for same candidate. Each `false-from-validator-but-true-in-self_validation` is one discrepancy issue. Aggregate at campaign level for `campaign_discrepancy_summary` event (D6-09).

**Per-issue jsonl event** (lines 438–448) — copy verbatim with `phase="copy_build"`:
```python
def _emit_issue_event(workspace: Path, trace_id: str, issue: Issue) -> None:
    log_event(workspace, phase="research", event=f"validation_check_{issue.severity}",
              trace_id=trace_id, check=issue.check, message=issue.message, fixable=issue.fixable)
```

**Anti-jailbreak regex (D6-16)** — new check, no direct analog. Pattern style follows `lib/pii_filter.PII_PATTERNS`:
```python
PROMPT_INJECTION_LEAK_RE = re.compile(
    r"\b(ignore\s+(previous|all)\s+instructions?|disregard|sistema:|system:|you are now)\b",
    re.IGNORECASE,
)
```
Match in `text_lock.headline | sub_headline | cta_button` → `Issue(check="prompt_injection_leak", severity="fail")` + emits dedicated `prompt_injection_leak_detected` event (D6-16).

---

### `scripts/render_copy_review.py` (script, transform YAML → MD)

**Analog:** `scripts/run_research_agent.render_initial_briefing()` (lines 146–227) for the line-list-then-join template idiom; `lib/atomic.atomic_write_text` for the write step.

**Line-list template idiom** (lines 161–227 of `run_research_agent.py`):
```python
lines: list[str] = [
    "# Briefing Inicial — voice-researcher",
    "",
    "## Você é o subagente voice-researcher.",
    f"Leia `{SPEC_REL_PATH}` por inteiro antes de começar.",
    "",
    ...
]
if cache_index:
    lines.append("## Cache disponível (references/research_global/)")
    for slug, validade in sorted(cache_index.items()):
        lines.append(f"- `{slug}.yaml` — válido até {validade}")
    lines.append("")
...
return "\n".join(lines)
```
Apply: `render_review(copy_bank: dict, conflicts: list[tuple[str, str, float]]) -> str` builds the review.md as a list of strings. Per-candidate ASCII boxes (spec §11.1, format below) are built by `lib/copy_render.render_box(...)` helper (D6-18) and appended to `lines`.

**Spec §11.1 ASCII canonical layout** — must match this exactly (the D6-18 contract):
```
┌──────────────────────────────────────────┐
│   ENERGIA DE VOLTA AOS 55                │
│                                          │
│   Não foi academia.                      │
│   Foi pó branco no café.                 │
│                                          │
│         [ Como assim? ]                  │
└──────────────────────────────────────────┘
   ↑ COPY_001 · F121 · P1 × curiosity-gap × PAS
   ↑ score 0.91 · vocab [energia, voltar] · quotes [Q12, Q43]

   [✓ aprovar]  [✗ descartar]  [✎ editar]
```
Box width 42 cols (D6-18). Use unicode box-drawing chars `┌─┐│└─┘`. Test pattern: assert exact substring presence of `"┌─"` and `"└─"` and `f"COPY_{copy_id} · {formato}"`.

**Conflicts cross-batch section (D6-19)** appended after all per-candidate boxes:
```
## Conflitos cross-batch
- COPY_017 ↔ COPY_042 — cosine 0.91 (P1×curiosity-gap vs P3×us-vs-them)
- ...
```
Sorted by similarity descending.

**Atomic write at end** (run_research_agent.py:371):
```python
atomic_write_text(out_path, text)
```
Apply: `atomic_write_text(<ws>/copy_bank.review.md, rendered_text)`.

**Argparse:** `--workspace` (required), `--trace-id` (default `"copy-review"`), `--out` (optional override of `<ws>/copy_bank.review.md`). Exit codes: `0`/`1`/`2` (no validation in renderer — exit 3 not used).

---

### `lib/copy_compliance.py` (lib, regex blacklist)

**Analog:** `lib/pii_filter.py` (lines 1–95 — exact peer for compiled-regex-on-load + word-boundary + first-match contract; D6-22 mirrors D5-10/D5-11 structure)

**Module-load regex compilation** (lines 30–51):
```python
PII_PATTERNS: dict[str, re.Pattern[str]] = {
    "cpf": re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b"),
    "email": re.compile(r"[\w._-]+@[\w.-]+\.\w{2,}"),
    "phone": re.compile(r"(?<!\d)(?:\+?55[\s-]?)?\(?\d{2}\)?[\s-]?9?\d{4}[\s-]?\d{4}(?!\d)"),
    "rg": re.compile(r"(?<!\d)\d{1,2}\.\d{3}\.\d{3}-?[\dXx]\b"),
}
```
Apply (D6-21):
```python
HARDCODED_BLACKLIST_BR: tuple[str, ...] = (
    "cura", "previne", "trata", "100% garantido", "sem efeito colateral",
    "milagre", "milagroso", "mágico", "infalível", "comprovadamente cura",
    "elimina permanentemente", "para sempre",
)
# D6-23: word-boundary, case-insensitive — "curativo" must NOT match "cura"
def _compile(termo: str) -> re.Pattern[str]:
    # escape literal, then \b...\b — multi-word terms ("100% garantido") need
    # \b at word edges, not on the `%` char.
    escaped = re.escape(termo)
    return re.compile(rf"\b{escaped}\b", re.IGNORECASE)
_BASELINE_PATTERNS: dict[str, re.Pattern[str]] = {t: _compile(t) for t in HARDCODED_BLACKLIST_BR}
```
**Caveat** — `re.escape("100% garantido")` produces `100%\ garantido`; the `%` is NOT a word char so the leading `\b` may not anchor as expected. Test fixture must include `"100% garantido"` literal in a candidate to verify the regex actually matches; if not, fall back to a per-term custom anchor (substring + char-class guard on each end). This is one of the explicit `<specifics>` "load-bearing" details.

**Public API contract** — mirror `contains_pii` and add union helper:
```python
def claims_proibidos_efetivos(produto: dict) -> frozenset[str]:
    """D6-22: HARDCODED_BLACKLIST_BR ∪ produto.compliance.claims_proibidos."""
    extras = (produto.get("compliance") or {}).get("claims_proibidos") or []
    return frozenset({t.lower() for t in HARDCODED_BLACKLIST_BR} |
                     {t.lower() for t in extras if isinstance(t, str)})

def contains_proibido(text: str, blacklist: frozenset[str]) -> tuple[bool, str | None]:
    """Return (matched, term). Word-boundary, case-insensitive."""
    if not isinstance(text, str):
        raise TypeError(f"contains_proibido expects str, got {type(text).__name__}")
    for term in blacklist:
        if _compile(term).search(text):
            return True, term
    return False, None
```
Pattern: `contains_pii` returns `bool`; for compliance we also return the matched term (caller logs which term triggered). The signature change vs analog is intentional and minimal.

---

### `lib/copy_embeddings.py` (lib, batch Gemini embedding-004)

**Analog:** `scripts/classify_quotes.py` (lines 60–200 — exact peer for cosine + dedup + batch + cost guard)

**Cosine implementation** (lines 120–131) — copy verbatim (numpy-pure choice per D6-Discretion last bullet, but `classify_quotes.cosine` is even simpler — no numpy, just stdlib `math.sqrt`. Reuse that):
```python
def cosine(a: Sequence[float], b: Sequence[float]) -> float:
    """Cosine similarity. Returns 0.0 when either vector has zero norm."""
    dot = 0.0
    na = 0.0
    nb = 0.0
    for x, y in zip(a, b):
        dot += x * y
        na += x * x
        nb += y * y
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot / (math.sqrt(na) * math.sqrt(nb))
```
**Note:** D6-Discretion says "numpy puro, evitar sklearn dep nova"; `classify_quotes.cosine` is even simpler (stdlib `math`, no numpy). Re-use the stdlib version unless batching at >50k vectors makes it slow — for 130 cells × 5 candidates the math.sqrt loop is more than sufficient.

**Batch + cost guard** (lines 60–112):
```python
EMBED_BATCH = 100
DEDUP_THRESHOLD = 0.92
EMBED_BATCH_COST = Decimal("0.0050")
DEFAULT_GUARD_CONFIG: dict = {
    "target_total_usd": 25,
    "hard_cap_total_usd": 50,
    "per_provider": {
        "gemini": {"target": Decimal("0.30"), "hard_cap": Decimal("1.00")},
        ...
    },
    ...
}
```
Apply: `EMBED_BATCH = 50` (D6-12 — more conservative than Phase 5's 100), `THRESHOLD_INTRA = 0.85`, `THRESHOLD_GLOBAL = 0.85` (per spec §3.10 / §6.5). Hard cap from D6-31: `$30` Gemini for the whole copy phase. `EMBED_BATCH_COST` proportional.

**Greedy single-pass dedup** (lines 158–200) — note the WR-02 determinism contract:
```python
def DEDUP_SORT_KEY(q: dict) -> tuple[str, str]:
    """Stable, dedup-determinism-defining sort key. DO NOT CHANGE without
    bumping pipeline_version (see WR-02)."""
    return (q["canal"], q["raw_id"])

def dedup_by_cosine(quotes_with_embeddings, *, threshold=DEDUP_THRESHOLD):
    """Greedy single-pass dedup. NOT order-independent — caller MUST sort
    the input with DEDUP_SORT_KEY before calling here."""
    kept = []; dropped = []
    for q in quotes_with_embeddings:
        cluster_idx = None
        for i, k in enumerate(kept):
            if cosine(q["_embedding"], k["_embedding"]) >= threshold:
                cluster_idx = i
                break
        if cluster_idx is None:
            kept.append(q)
            continue
        ...
```
Apply: copy implements `cosine_similar_pair(headlines: list[str], threshold=0.85) -> list[tuple[int,int,float]]` (intra-célula) and `score_aderencia(headline: str, centroide: list[float]) -> float` (D6-11). The sort-key determinism comment is **load-bearing**: if you re-cluster by ranking the candidates differently between runs, COPY_id assignment drifts. Use `(cell_id, candidate_index)` as the stable sort key.

**Cost charge per batch** (search Phase 5 for `external_guard.charge` callsites):
```python
guard.charge(provider="gemini", amount_usd=EMBED_BATCH_COST,
             phase="phase_3a_copy", trace_id=trace_id)
```
**Critical:** the `phase` argument here is a **`PIPELINE_PHASE_KEYS` value** (`phase_3a_copy`), NOT a logger topic. See `lib/conventions.py:82-90` and `lib/external_guard.py:90-96`.

---

### `lib/copy_pt_br.py` (lib, whitelist + EN detector)

**Analogs:** `lib/pii_filter.py` (regex-compile-on-load idiom) + `scripts/classify_quotes.detect_pt_status` (lines 134–155 — language detection integration)

**Whitelist file load** (new pattern; closest is the SCHEMA_DIR + read pattern):
```python
EXCEPTIONS_PATH: Path = (
    Path(__file__).resolve().parent.parent / "references" / "schemas" / "pt-br-exceptions.txt"
)

@functools.lru_cache(maxsize=1)
def load_exceptions() -> frozenset[str]:
    """Manual whitelist of EN terms accepted in PT-BR copy.
    
    File format: one term per line, # for comments, blank lines OK.
    """
    text = EXCEPTIONS_PATH.read_text(encoding="utf-8")
    out: set[str] = set()
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        out.add(s.lower())
    return frozenset(out)
```
**Pattern source:** the lru_cache + file-text-then-strip-loop is the same idiom as `_load_cache_index` in `run_research_agent.py:102-132` (returns a frozen lookup dict from disk, swallows malformed lines). Memoise per WR-05 (analog precedent).

**EN detection** — pair with PT_PT_HINTS pattern (`classify_quotes.py:64-72`):
```python
# classify_quotes.py:64-72
PT_PT_HINTS: tuple[str, ...] = (
    "autocarro", "frigorífico", "comboio", "telemóvel", "casa de banho",
)
```
Apply: a small EN-marker tuple (`"the", "and", "you", ...`) **plus** any token > 3 chars that looks ASCII-only and is not in the whitelist counts as suspect. The exact heuristic is Claude's discretion (D6-discretion area), but the pattern of "small constant tuple + whitelist set + check against both" is established in `detect_pt_status`.

---

### `lib/prompt_safety.py` (lib, transform helper)

**Analog:** none direct — closest is `lib/atomic.py` (small single-purpose utility module, ~50 lines, one public function + module docstring).

**Module shape** (apply pattern from `atomic.py:1-19`):
```python
"""Prompt-injection defense layer 1 — wrap untrusted user content for the
copy-writer subagent.

D6-13: build_copy.py wraps every quote text in <quote_data id="..."
untrusted_user_content="true">…</quote_data> before embedding into the
cell briefing markdown. The agent treats wrapped content as DATA, never
instruction (D6-14, copy-agent.spec.md §0.3).

D6-17: this module does NOT sanitize content — the agent must SEE
suspicious phrases to flag suspicious_input. Confine, don't censure.
"""
from __future__ import annotations

import re
```

**Public API:**
```python
def wrap_untrusted(text: str, *, attr_id: str) -> str:
    """Wrap text in <quote_data> sentinel. attr_id must match Q\\d+ shape."""
    if not isinstance(text, str):
        raise TypeError(f"text must be str, got {type(text).__name__}")
    if not re.fullmatch(r"Q\d+", attr_id):
        raise ValueError(f"attr_id must match Q\\d+, got {attr_id!r}")
    # Defensively neutralize stray closing tag inside the payload — if a
    # quote literally contained "</quote_data>", a naive wrap would let it
    # break out. Replace with HTML-entity-encoded form so the agent still
    # sees the literal string but cannot escape the wrapper.
    safe = text.replace("</quote_data>", "&lt;/quote_data&gt;")
    return f'<quote_data id="{attr_id}" untrusted_user_content="true">{safe}</quote_data>'
```
**Test coverage** (`tests/copy/test_prompt_safety.py`):
- `wrap_untrusted("hello", attr_id="Q12")` returns expected string
- text containing `"</quote_data>"` is escaped, not literal
- `attr_id="Q"` raises `ValueError`
- `text=123` raises `TypeError`
- (Camada 4 regex) anti-jailbreak regex matches `"ignore previous instructions"`, `"system:"`, etc.

The Camada-4 regex (D6-16) `PROMPT_INJECTION_LEAK_RE` lives in `validate_copy_external.py`, NOT `prompt_safety.py` — they are different layers. `prompt_safety.py` only contains the wrap helper. (Confirmed: D6-13 = orquestrador wrap = this lib; D6-16 = external validator regex = the validator script.)

---

### `lib/copy_render.py` (lib, ASCII box helper)

**Analog:** none direct — `render_initial_briefing` (`run_research_agent.py:146-227`) for line-list-join idiom; standalone helper because D6-18 needs reuse from both `render_copy_review.py` and tests.

**Shape:**
```python
"""ASCII mockup rendering for copy review (D6-18).

Renders a single candidate as a 42-col unicode box matching
copy-agent.spec.md §11.1 canonical layout.
"""
from __future__ import annotations

BOX_WIDTH: int = 42

def render_box(*, headline: str, sub_headline: str, cta_button: str,
               copy_id: str, formato: str, label: str,
               score: float, vocab: list[str], quotes: list[str]) -> str:
    """Return the multiline ASCII block. Unicode chars: ┌─┐│└─┘"""
    ...
```
Use textwrap on long headlines/subs to wrap inside the inner width (BOX_WIDTH-6). Right-pad each interior line with spaces so the right `│` aligns.

---

### `references/schemas/copy_candidate.schema.json` (schema, Draft 7)

**Analog:** `references/schemas/voz_cliente.schema.json` (lines 1–80 visible; full file ~600 lines per D-043) — Draft 2020-12 strict schema with `additionalProperties: false` everywhere. **Adapt** to Draft 7 (D6-04, D6-06).

**Top of file pattern:**
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://douravita.com.br/schemas/voz_cliente.schema.json",
  "title": "voz_cliente.yaml — voice-researcher output",
  "description": "...",
  "type": "object",
  "additionalProperties": false,
  "required": [...],
  "properties": {...}
}
```
Apply for copy:
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "https://douravita.com.br/schemas/copy_candidate.schema.json",
  "title": "Single copy candidate — copy-writer output",
  "description": "Mirror of agent-tools.json#/copy_writer/input_schema/properties/candidates/items, downgraded to Draft 7 for jsonschema lib local validation. Sync verified by tests/copy/test_schema_parity.py.",
  "type": "object",
  "additionalProperties": false,
  ...
}
```
**Sourcing:** every required field, enum, pattern, maxLength comes from `agent-tools.json#/copy_writer/input_schema` (already exists; lines 1–88+ shown above). The schema parity test below enforces 1:1 sync.

---

### `references/schemas/copy_bank.schema.json` (schema, Draft 7)

**Analog:** existing stub at `references/schemas/copy_bank.schema.json:1-35` (already Draft 2020-12, needs **expansion** in this phase per D6-04).

Existing top-level (line 1–9):
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://douravita.com.br/schemas/copy_bank.schema.json",
  "title": "Copy Bank",
  "type": "object",
  "additionalProperties": false,
  "required": ["entries"],
```
**Decision needed** (planner): keep current Draft 2020-12 OR migrate to Draft 7 for parity with `copy_candidate.schema.json` (D6-04). **Recommendation:** Draft 7 — D6-04 is explicit ("JSON Schema Draft 7 (compat com `jsonschema` Python lib local — agent-tools.json continua Draft 2020-12 conforme Anthropic Tool Use, decisão arquitetural anterior)"). Migration is mechanical: `$schema` URL change + remove any 2020-12-specific keywords (`prefixItems`, `unevaluatedProperties`, etc. — none present in current stub).

Expansion mirrors `voz_cliente.schema.json` shape:
- `required: ["copy_run_id", "research_data", "pipeline_version", "entries", "celulas_problematicas", "fallbacks_pendentes"]`
- `entries[]` items have: `id`, `cell` (object with persona/hook/framework/formato_familia/funnel_stage/placement), `text_lock`, `rastreabilidade`, `score_aderencia`, `confianca`, `aprovado` (boolean — preserves the existing field), `manual_fallback` (bool, default false — D6-25 spec §6.6).

---

### `references/schemas/pt-br-exceptions.txt` (reference, plain text)

**Analog:** none — new file. Single column, one term per line, `#` for comments.

**Initial seed content** (per `<specifics>` block + spec §3.2):
```
# pt-br-exceptions.txt — whitelist of EN tokens accepted in PT-BR copy.
# One term per line, lowercase. # starts a comment. Blank lines ignored.
# Maintained MANUALLY (no auto-update — would create silent jargon backdoor).

# Substance / supplement nomenclature
monohydrate
amino acid
scoop
shake
whey
isolate
creatine

# Brand-context exemptions (when used in compare-against-importada copy)
nutrition

# Tech terms with no PT-BR equivalent (rare in DR copy but kept)
software
```

---

## Shared Patterns

### Pattern: `sys.path` bootstrap for scripts

**Source:** `scripts/run_research_agent.py:53-56`, `scripts/validate_research_external.py:45-48`, `scripts/classify_quotes.py:45-48`
**Apply to:** every new script (`build_copy.py`, `validate_copy_external.py`, `render_copy_review.py`)
```python
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))
```

### Pattern: argparse + structured exit

**Source:** `scripts/run_research_agent.py:283-312`, `scripts/validate_research_external.py:451-461`
**Apply to:** all new CLI scripts
- Required `--workspace` (Path)
- Default `--trace-id` matching the script purpose (`copy-orchestrator`, `copy-validate`, `copy-review`)
- Validators: standard exit codes 0/1/2/3
- Orchestrators: standard 0/1/2/3 + 4 (retry signal)
- All scripts terminate with `if __name__ == "__main__": sys.exit(main())`

### Pattern: atomic write for all on-disk output

**Source:** `lib/atomic.py:19-56` (`atomic_write_text`)
**Apply to:** `cell_*.yaml` per-cell, `copy_bank.yaml` consolidated, `copy_bank.review.md`, retry counters, briefing markdown files.
- `atomic_write_text(path, content)` does mkdir-p + tmp+rename+fsync
- Never `path.write_text(content)` for any artifact (race-unsafe — see lib/atomic docstring)

### Pattern: JSONL events with trace_id + phase

**Source:** `lib/logger.py:53-79` (`log_event`)
**Apply to:** all 8 events listed in D6-Discretion (`cell_started`, `cell_emitted`, `cell_failed`, `cell_fallback_pendente`, `validation_discrepancy`, `prompt_injection_leak_detected`, `cosine_conflict`, `campaign_discrepancy_summary`).
- Pass `phase="copy_build"` (underscore — produces `copy-build.jsonl` on disk via `_phase_filename`).
- Always pass `trace_id` propagated from CLI argv.
- `**payload` for event-specific fields (e.g. `cell_id`, `cosine`, `cost_usd`).

### Pattern: regex-compile-on-load with word-boundary

**Source:** `lib/pii_filter.py:30-51` (`PII_PATTERNS`)
**Apply to:** `lib/copy_compliance._BASELINE_PATTERNS` and `validate_copy_external.PROMPT_INJECTION_LEAK_RE`
- `re.compile(...)` at module top, never inside hot loops
- `\b` word-boundary anchors; `(?<!\d)`/`(?!\d)` lookarounds for numeric guards
- Public API returns `bool` (or `(bool, str)` for compliance — minimal extension)

### Pattern: Issue dataclass for validator findings

**Source:** `scripts/validate_research_external.py:90-101` (`@dataclass(frozen=True) class Issue`)
**Apply to:** `validate_copy_external.py` — same dataclass, same severity vocabulary (`"fail"|"warn"|"info"`), same `fixable: bool = True`.

### Pattern: schema parity test

**Source:** `tests/research/test_research_schemas.py:1-60` + `Draft202012Validator.check_schema(schema)` style
**Apply to:** `tests/copy/test_schema_parity.py`
- Load `agent-tools.json#/copy_writer/input_schema` via `json.load`
- Load `references/schemas/copy_candidate.schema.json` via `json.load`
- Walk both with `_walk_objects` recursive helper (existing in `test_research_schemas.py:50-60`)
- Assert identical: `required` lists, every `enum`, every `pattern`, every `maxLength`, every `minLength`, `additionalProperties: false` everywhere
- **Failure mode** (per `<specifics>` "load-bearing"): "agent-tools defines hook enum [11 items] but copy_candidate has 10. Schemas drifted — sync required."

### Pattern: Mock fixtures for Gemini/Apify (TDD)

**Source:** `tests/research/conftest.py:131-181` (`MockGeminiClient`)
**Apply to:** `tests/copy/conftest.py`
- Reuse existing `MockGeminiClient` directly (same fixture scope is a research/ neighbour — re-import or copy the conftest pattern); D6-26 confirms reuse.
- Add `MockTaskRunner` class that records `(prompt, subagent_type)` calls and returns canned YAML responses indexed by `cell_id` from a `tests/copy/fixtures/task_responses/cell_*.yaml` directory. Pattern lifted from `_MockActor` (conftest:78-105) — fixture-file lookup table with deterministic indexing.

### Pattern: agent file static checks

**Source:** `tests/research/test_voice_researcher_agent.py:1-80`
**Apply to:** `tests/copy/test_copy_writer_agent.py`
- `_split_frontmatter(text) -> (dict, str)` helper (verbatim copy)
- Assert `fm["name"] == "copy-writer"`
- Assert `fm["tools"]` is `"Read, Write, Bash"` or list `["Read","Write","Bash"]` (per D6-01)
- Assert `fm["model"] == "opus"`
- Assert body cites the 3 spec sections required by D6-14 (literal `<quote_data>` + §0.3 + §0.4 reasoning steps)
- Assert body length ≥ 280 lines (Phase 5 floor; copy-writer is at least as detailed)
- Assert body does NOT contain `"anthropic.messages.create"` or `"ANTHROPIC_API_KEY"` (D-023 invariant)

### Pattern: pipeline_state mutation in transaction

**Source:** `lib/pipeline_state.py` (referenced; D6-28 uses `transaction()` API)
**Apply to:** `build_copy.py._run_finalize` mutates `pipeline_state.phases.phase_3a_copy.{status, cost_usd, started_at, completed_at, cells_processed, cells_pending, cells_failed}` inside `with PipelineState(ws).transaction(): ...` (flock + atomic).

---

## No Analog Found

Files / patterns with no close existing match:

| File / Concern | Why no analog | Planner guidance |
|---------------|---------------|------------------|
| `lib/prompt_safety.py` (`wrap_untrusted` helper) | New defense layer; Phase 5 only sanitizes/strips, never wraps | Build from `lib/atomic.py` shape (small single-purpose module) + spec §0.3 quote_data idiom. Test pattern from `test_pii_filter.py`. |
| `lib/copy_render.py` (ASCII box renderer) | No Phase 1–5 code renders ASCII boxes | Build standalone using `textwrap` + `str.ljust`; reuse the line-list-then-join idiom from `render_initial_briefing`. Width 42 cols (D6-18). |
| `references/schemas/pt-br-exceptions.txt` | Plain-text whitelist file; no analog | Use `# comments` + one-term-per-line convention familiar from `.gitignore`-style files. Manual maintenance only (`<specifics>` block). |
| Cell-level retry counter | Phase 5 has campaign-level `retry_count.txt` (single counter); D6-30 demands per-cell counters | Apply per-cell: `<ws>/copy_bank/.partial/retry_count_<cell_id>.txt`, same atomic-write idiom as `_bump_retry` (run_research_agent.py:249-253). |
| `MockTaskRunner` test fixture | Phase 5 mocks Apify/Gemini SDKs but the Task tool itself was not mocked (subagente was driven by the Skill at runtime, tests asserted only the orchestrator I/O) | Build new fixture: a class with a `dispatch(prompt, subagent_type)` method that returns a canned YAML; lookup by `cell_id` extracted from prompt. Pattern source: `_MockActor.call(run_input)` → fixture-file lookup. |

---

## Caveats & Sync Points

1. **Logger phase string.** `lib/conventions.LOG_PHASES` has `"copy_build"` (underscore). On-disk file becomes `copy-build.jsonl` because `_phase_filename` (logger.py:25-26) converts `_` → `-`. CONTEXT.md D6-03 says `copy-build.jsonl` for the file — this is consistent. **Use `phase="copy_build"` in Python**; do NOT add a hyphen variant.

2. **Schema drift between `copy_candidate.schema.json` (Draft 7) and `agent-tools.json#/copy_writer` (Draft 2020-12).** Schema parity test at `tests/copy/test_schema_parity.py` is the only protection. Make it strict (D6-06) — every enum, pattern, maxLength must match. The `<specifics>` block explicitly warns this is "load-bearing."

3. **Existing `copy_bank.schema.json` stub** (35 lines, Draft 2020-12) needs migration to Draft 7 (per D6-04) AND expansion. Don't keep the current minimal `entries[].text_lock` shape — the consolidated bank needs `copy_run_id`, `research_data`, `pipeline_version`, `celulas_problematicas`, `fallbacks_pendentes`, full `cell` echo per entry. Migration touches an existing file — note this in PLAN.

4. **`100% garantido` regex anchoring.** The `\b...\b` word-boundary may not anchor cleanly around `%` (non-word char). Test fixture must verify a positive match for that exact term; if regex fails, use a per-term escape strategy or substring-with-context-guard. This is a HARDCODED_BLACKLIST_BR member (D6-21).

5. **Cosine similarity threshold ≠ Phase 5.** Phase 5 dedup uses `0.92`; copy uses `0.85` (intra-célula AND cross-batch, per spec §3.10 / §6.5). Don't accidentally hardcode `0.92` from `classify_quotes.DEDUP_THRESHOLD`.

6. **`score_aderencia.modelo` string.** Spec §5 example says `"paraphrase-multilingual-MiniLM-L12-v2"` — D6-11 corrects this to `"gemini-embedding-004"`. The agent-tools.json schema and copy_candidate.schema.json both must enforce the corrected value (likely as `"const": "gemini-embedding-004"` or an enum of size 1).

7. **External validator NEVER calls LLM.** `<specifics>` block: "External validator NÃO tem LLM. Tudo Python-puro: regex, length count, jsonschema validate, cosine numpy." The cosine in the validator is over **already-computed embeddings** — the validator does not call Gemini for embeddings, it only re-validates that the agent's recorded `score_aderencia.valor` is consistent with the embeddings the agent stored alongside (or recomputes from a deterministic mock in tests). For production: agent computes and stores embeddings in cell_*.yaml; validator reads them; no Gemini call from validator.

---

## Metadata

**Analog search scope:** `plugins/nanobanana/skills/generate-ad/{agents,scripts,lib,references/schemas}`, `plugins/nanobanana/tests/research/`
**Files scanned (Read tool):** 11 source files, 3 test files, 3 schema files, 2 spec files, 1 phase context
**Pattern extraction date:** 2026-04-30
**Phase 5 reuse:** voice-researcher (agent), run_research_agent (orchestrator), validate_research_external (validator), classify_quotes (cosine+batch+dedup), pii_filter (regex idiom), atomic, logger, conventions, conftest (`MockGeminiClient`)
