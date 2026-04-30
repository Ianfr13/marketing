---
phase: 07-design-writer-subagent
plan: 06b
type: tdd
wave: 3
depends_on: [01, 02, 03, 04, 05, 06a]
files_modified:
  - plugins/nanobanana/skills/generate-ad/scripts/build_design.py
  - plugins/nanobanana/tests/design/test_build_design_consolidation.py
autonomous: true
requirements:
  - REQ-design-agent
tags: [orchestrator, finalize, consolidation, retry, fallback, pipeline-state, p0.6, cost-cap, defesa-em-profundidade]

must_haves:
  truths:
    - "Finalize mode (this plan): globs <ws>/design_bank/cell_*.yaml → validates each via design_candidate.schema.json (Plan 03) → applies composition determinística per placement via parse_format(md_path).data.composition[ar] (D7-08, W-2 contract) → emits one entry in design_bank.yaml per (formato × hook × copy_id × placement) → invokes validate_design_external.py via subprocess → handles retry signal"
    - "B-4 D7-29 cost cap: at start of build_design.main() finalize handler, instantiate `external_guard = SyncExternalGuard(workspace=ws, config={'circuit_breaker':{'failures':5,'window_sec':60,'open_for_sec':300}})` to honor D7-29 defesa-em-profundidade pattern. Phase 7 has no real external calls but the guard is initialized so any future addition (embedding fallback, external palette API) inherits the cap. Test asserts the SyncExternalGuard instance exists when finalize runs."
    - "Per-cell retry counter: <ws>/design_bank/.partial/retry_count_<cell_id>.txt; bumps on validator-failure-after-emit; 3 retries → cell marked fallback_pendente: true (D7-29 fallback after 3 failures, mirror D6-30)"
    - "pipeline_state mutation in single transaction: phase_3b_design.{status, started_at, completed_at, cells_processed, cells_pending, cells_failed, cells_fallback} via lib.pipeline_state.PipelineState(ws).transaction() (D7-30)"
    - "Exit codes: 0 ok, 1 runtime, 2 missing config, 3 validator failed AFTER 3 retries (cells_fallback nonempty), 4 retry signal (Skill re-dispatches Task with cells_failed list)"
    - "Cells_failed.json contract: validate_design_external.py writes <ws>/design_bank/.partial/cells_failed.json (sorted unique cell_ids); finalize bumps retry only for those cells; missing/corrupt JSON falls back to bumping ALL cell_*.yaml (logged loud)"
  artifacts:
    - path: "plugins/nanobanana/skills/generate-ad/scripts/build_design.py"
      provides: "Finalize handler — replaces NotImplementedError stub from 06a; consolidates + validates + composition merge + retry/fallback + pipeline_state.transaction() + cells_failed.json + external validator subprocess invocation"
      exports: ["consolidate_bank", "_run_finalize", "_default_validator", "_init_external_guard"]
      min_lines: 200
    - path: "plugins/nanobanana/tests/design/test_build_design_consolidation.py"
      provides: "Finalize-side coverage: consolidation, composition merge per placement, validator stub, retry counter, fallback at 3, pipeline_state mutation, cells_failed.json contract, B-4 external_guard initialization"
      min_lines: 200
  key_links:
    - from: "build_design.py finalize"
      to: "scripts/validate_design_external.py"
      via: "subprocess call"
      pattern: "subprocess\\.call|subprocess\\.run"
    - from: "build_design.py finalize"
      to: "scripts/generate_format_schemas.parse_format"
      via: "W-2 — re-parse format .md per formato to obtain composition data for merge"
      pattern: "parse_format"
    - from: "build_design.py finalize"
      to: "lib/pipeline_state.PipelineState"
      via: "transaction() context mutates phase_3b_design fields"
      pattern: "PipelineState.*transaction"
    - from: "build_design.py finalize"
      to: "lib/external_guard.SyncExternalGuard"
      via: "B-4 D7-29 cost cap defesa-em-profundidade — initialize even though Phase 7 has no external calls"
      pattern: "SyncExternalGuard"
---

<objective>
Implement the finalize half of the design-writer orchestrator. Reads cell_*.yaml emitted by the (mocked or real) design-writer agent; validates each against Plan 03's schema; merges composition deterministically per placement (D7-08, W-2 contract); writes design_bank.yaml; invokes validate_design_external.py; handles retry/fallback per cell; mutates pipeline_state.phase_3b_design in a single transaction.

B-3 split rationale: 06a covered bootstrap + AR resolution + briefing rendering + Camada-1 wrap (12 sub-assertions). 06b covers consolidation + composition merge per placement + retry counter + pipeline_state.transaction() + fallback + cells_failed.json + external validator subprocess + B-4 cost cap (10+ sub-assertions). Together they replace the original Plan 06 which exceeded task density (22 sub-assertions, 4 files, 350+ lines).

B-4 D7-29 cost cap (defesa em profundidade): D7-29 says "Phase 7 não tem chamada externa real, mas pattern garante que se for adicionado embedding fallback ou similar, breaker dispara." This plan initializes `SyncExternalGuard` at finalize start so any future external call inherits the cap. Test asserts initialization.

Output: 1 finalize implementation (~200 lines added to build_design.py) + 1 test file (~200 lines). Adds ~10 tests. Wave 3 — depends on 06a + Plans 01-05.
</objective>

<execution_context>
@$HOME/.claude/get-shit-done/workflows/execute-plan.md
@$HOME/.claude/get-shit-done/templates/summary.md
</execution_context>

<context>
@.planning/phases/07-design-writer-subagent/07-CONTEXT.md
@plugins/nanobanana/skills/generate-ad/scripts/build_copy.py
@plugins/nanobanana/skills/generate-ad/scripts/build_design.py
@plugins/nanobanana/skills/generate-ad/lib/pipeline_state.py
@plugins/nanobanana/skills/generate-ad/lib/external_guard.py
@plugins/nanobanana/skills/generate-ad/lib/atomic.py
@plugins/nanobanana/skills/generate-ad/lib/logger.py
@plugins/nanobanana/skills/generate-ad/lib/errors.py
@plugins/nanobanana/skills/generate-ad/references/schemas/design_candidate.schema.json
@plugins/nanobanana/tests/copy/test_build_copy.py
@plugins/nanobanana/tests/copy/conftest.py

<interfaces>
<!-- B-4 D7-29: SyncExternalGuard signature (read from lib/external_guard.py) -->

```python
class SyncExternalGuard:
    def __init__(self, workspace: Path, config: dict) -> None:
        # config = {"circuit_breaker": {"failures": 5, "window_sec": 60, "open_for_sec": 300}}
        # Phase 7 uses default circuit_breaker; cap protetor pattern (D7-29).
```

<!-- build_copy.py reference (Phase 6 — closest analog) -->

EXIT_OK = 0 / EXIT_RUNTIME = 1 / EXIT_MISSING = 2 / EXIT_FAIL = 3 / EXIT_RETRY = 4
MAX_RETRIES_PER_CELL = 3
_cell_id(cell) format: f"{formato}_{hook}_{copy_id}"  (Phase 7 cell key — P0.6 — NOT include placement)
_bump_retry / _read_retry pattern at <ws>/design_bank/.partial/retry_count_<cell_id>.txt

<!-- conftest.py MockTaskRunner pattern -->

```python
class MockTaskRunner:
    def __init__(self):
        self.calls = []
        self.responses = {}  # briefing_path -> yaml_dict
    def __call__(self, briefing_path: Path) -> dict:
        self.calls.append(briefing_path)
        return self.responses.get(briefing_path.name, {})
```
</interfaces>
</context>

<tasks>

<task type="auto" tdd="true">
  <name>Task 1: Write failing tests for finalize (consolidation, composition merge, retry/fallback, pipeline_state, cells_failed.json, B-4 external_guard)</name>
  <files>plugins/nanobanana/tests/design/test_build_design_consolidation.py</files>
  <read_first>
    plugins/nanobanana/tests/design/test_build_design_bootstrap.py (06a — fixture conventions)
    plugins/nanobanana/tests/copy/test_build_copy.py (Phase 6 finalize test pattern, M-3 retry routing)
    plugins/nanobanana/tests/copy/conftest.py (MockTaskRunner)
    plugins/nanobanana/skills/generate-ad/scripts/build_design.py (06a — bootstrap + skeleton)
    plugins/nanobanana/skills/generate-ad/lib/external_guard.py (SyncExternalGuard signature; D7-29 — B-4)
    .planning/phases/07-design-writer-subagent/07-CONTEXT.md (D7-08, D7-29, D7-30)
  </read_first>
  <behavior>
    Consolidation:
    - test_finalize_consolidates_cells: drop 1 cell_*.yaml with placements_alvo=[ig_feed, fb_marketplace] (resolves to 4:5 + 1:1) → design_bank.yaml has 2 entries (one per placement) with composition merged
    - test_finalize_composition_merged_per_placement: each entry in design_bank.entries has 'composition' object with layer_priority, product_position, headline_position, safe_*_px copied from parse_format(md).data.composition[entry.cell.aspect_ratio] (W-2)
    - test_finalize_assigns_stable_design_ids: re-running finalize on same input produces identical DESIGN_<...> ids (sorted by formato_hook_copy_placement)
    - test_finalize_schema_invalid_cell_dropped: cell_*.yaml with malformed candidate (missing color_lock.cta_text) → cell skipped, logged with event 'cell_schema_invalid'

    Validator + retry + fallback:
    - test_finalize_invokes_validator: stub validator_runner; verify called with workspace path; finalize returns 0 on validator exit 0
    - test_finalize_validator_fail_bumps_retry: validator returns EXIT_FAIL with cells_failed.json=['F121_curiosity-gap_COPY_001'] → that cell's retry_count bumps; other cells untouched (M-3 routing carried forward from Phase 6)
    - test_finalize_after_3_retries_marks_fallback: cell bumped to 3 retries → design_bank.fallbacks_pendentes contains entry; build_design returns EXIT_FAIL (3)
    - test_finalize_cells_failed_json_missing_falls_back_to_all: validator EXIT_FAIL but cells_failed.json missing → log 'cells_failed_json_missing' + bump retry for ALL cell_*.yaml (loud fallback)
    - test_finalize_cells_failed_json_corrupt_falls_back_to_all: malformed JSON → log 'cells_failed_json_corrupt' + same loud fallback

    Pipeline state + log events:
    - test_finalize_pipeline_state_mutation: after finalize, pipeline_state.phases.phase_3b_design.{status, cells_processed, cells_pending, cells_failed, cells_fallback, completed_at} populated via PipelineState read
    - test_finalize_log_event_phase_underscore: log_event called with phase='design_build' (NEVER 'design-build')

    B-4 external_guard (D7-29 defesa em profundidade):
    - test_external_guard_initialized_in_finalize (B-4): finalize handler instantiates SyncExternalGuard at start; assert via monkeypatched constructor that it was called with workspace=ws and config containing 'circuit_breaker' with 'failures': 5
    - test_external_guard_no_op_when_no_external_calls (B-4): finalize completes without invoking external_guard.charge or rate_limit (Phase 7 has no real external calls); guard exists but is unused — pattern preserved

    Exit codes:
    - test_main_exit_codes: missing workspace → 2; clean run → 0; validator fail-no-fallback → 4; validator fail-with-fallback → 3
  </behavior>
  <action>Create `plugins/nanobanana/tests/design/test_build_design_consolidation.py` mirroring `test_build_copy.py` finalize pattern. Use tmp_path workspace + cell_*.yaml fixtures. Use stub `validator_runner = lambda ws: 0|3` to drive paths.

For B-4 tests, monkeypatch `lib.external_guard.SyncExternalGuard.__init__` to capture call args:

```python
def test_external_guard_initialized_in_finalize(tmp_path, monkeypatch):
    captured = {}
    real_init = SyncExternalGuard.__init__
    def spy_init(self, *args, **kwargs):
        captured['args'] = args
        captured['kwargs'] = kwargs
        real_init(self, *args, **kwargs)
    monkeypatch.setattr("lib.external_guard.SyncExternalGuard.__init__", spy_init)
    # ...run finalize...
    assert 'workspace' in captured['kwargs'] or len(captured['args']) >= 1, "B-4 D7-29: SyncExternalGuard not initialized at finalize start"
    config = captured['kwargs'].get('config') or (captured['args'][1] if len(captured['args'])>=2 else None)
    assert config and 'circuit_breaker' in config
    assert config['circuit_breaker']['failures'] == 5
```

Run pytest. Tests fail with NotImplementedError (06a stub) until Task 2 lands.</action>
  <verify>
    <automated>cd /root/projects/marketing && python -m pytest plugins/nanobanana/tests/design/test_build_design_consolidation.py -x 2>&1 | grep -E "(NotImplementedError|FAILED|collected)" | head -3</automated>
  </verify>
  <done>≥10 tests collected. All currently fail (06a finalize stub raises NotImplementedError, OR fail with attribute errors on missing consolidate_bank).</done>
</task>

<task type="auto" tdd="true">
  <name>Task 2: Implement finalize in scripts/build_design.py (replace 06a stub) + B-4 external_guard initialization</name>
  <files>plugins/nanobanana/skills/generate-ad/scripts/build_design.py</files>
  <read_first>
    plugins/nanobanana/skills/generate-ad/scripts/build_design.py (06a — bootstrap path + skeleton stub for finalize; replace stub here)
    plugins/nanobanana/skills/generate-ad/scripts/build_copy.py (Phase 6 — orchestrator template, finalize path)
    plugins/nanobanana/skills/generate-ad/lib/pipeline_state.py (transaction API)
    plugins/nanobanana/skills/generate-ad/lib/external_guard.py (SyncExternalGuard signature — B-4)
    plugins/nanobanana/skills/generate-ad/scripts/generate_format_schemas.py (parse_format, W-2 contract)
    plugins/nanobanana/skills/generate-ad/references/schemas/design_candidate.schema.json (validator input)
    plugins/nanobanana/tests/design/test_build_design_consolidation.py (failing tests = contract)
  </read_first>
  <behavior>All ≥10 tests from Task 1 pass; bootstrap tests from 06a still pass (no regression).</behavior>
  <action>Edit `plugins/nanobanana/skills/generate-ad/scripts/build_design.py`. Add new imports + replace the `_run_finalize` stub with a real implementation. Insert helper functions consolidate_bank + _bump_retry + _read_retry + _default_validator + _init_external_guard + _run_finalize.

Add these imports at top (alongside existing 06a imports):

```python
import datetime as _dt
import subprocess
from jsonschema import Draft7Validator
from lib.pipeline_state import PipelineState
from lib.external_guard import SyncExternalGuard
```

Add helper to build the cost cap config (B-4):

```python
def _init_external_guard(ws: Path) -> SyncExternalGuard:
    """B-4 D7-29: defesa-em-profundidade cost cap. Phase 7 has no real external
    calls but the SyncExternalGuard is initialized so any future addition
    (embedding fallback, external palette lookup) inherits the breaker.

    Cap is enforced via lib/external_guard's circuit_breaker config; per-call
    cost accounting is via SyncExternalGuard.charge(amount_usd=...) which is
    NOT called in Phase 7 (no external calls). Future plans can wire it in
    without modifying this file.
    """
    config = {
        "circuit_breaker": {
            "failures": 5,
            "window_sec": 60,
            "open_for_sec": 300,
        },
    }
    return SyncExternalGuard(workspace=ws, config=config)
```

Add retry helpers + format reader (already partial in 06a; consolidate here):

```python
def _bump_retry(ws: Path, cell_id: str) -> int:
    rc_dir = ws / "design_bank" / ".partial"
    rc_dir.mkdir(parents=True, exist_ok=True)
    rc_path = rc_dir / f"retry_count_{cell_id}.txt"
    n = int(rc_path.read_text()) if rc_path.exists() else 0
    n += 1
    atomic_write_text(rc_path, str(n))
    return n


def _read_retry(ws: Path, cell_id: str) -> int:
    rc_path = ws / "design_bank" / ".partial" / f"retry_count_{cell_id}.txt"
    if not rc_path.exists():
        return 0
    try:
        return int(rc_path.read_text())
    except Exception:
        return 0
```

Add consolidate_bank that uses parse_format (W-2):

```python
def consolidate_bank(ws: Path, *, design_run_id: str, research_data: str,
                      pipeline_version: str = "1.0",
                      schema: dict | None = None) -> dict:
    """Consolidate cell_*.yaml → design_bank dict (one entry per placement).

    For each cell, applies composition determinística per placement via
    resolve_aspect_ratio + parse_format(md_path).data.composition[ar] (D7-08, W-2).
    """
    if schema is None:
        schema = json.loads((SKILL_DIR / "references" / "schemas" / "design_candidate.schema.json")
                            .read_text(encoding="utf-8"))
    validator = Draft7Validator(schema)
    format_data_cache: dict[str, dict] = {}

    cell_dir = ws / "design_bank"
    entries: list[dict] = []
    celulas_problematicas: list[dict] = []
    fallbacks_pendentes: list[dict] = []

    cell_paths = sorted(cell_dir.glob("cell_*.yaml")) if cell_dir.exists() else []

    for cell_path in cell_paths:
        try:
            data = yaml.safe_load(cell_path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as e:
            log_event(ws, phase="design_build", event="cell_yaml_parse_error",
                      trace_id="finalize", path=str(cell_path), error=str(e))
            continue
        cell_meta = data.get("cell_processada") or {}
        design = data.get("design") or {}

        errors = list(validator.iter_errors(data))
        if errors:
            log_event(ws, phase="design_build", event="cell_schema_invalid",
                      trace_id="finalize", path=str(cell_path),
                      error_count=len(errors),
                      first_error=errors[0].message[:200])
            continue

        cid = f"{cell_meta.get('formato','?')}_{cell_meta.get('hook','?')}_{cell_meta.get('copy_id','?')}"
        retries = _read_retry(ws, cid)
        if retries >= MAX_RETRIES_PER_CELL:
            fallbacks_pendentes.append({"cell_id": cid, "tentativas": retries})
            continue

        formato = cell_meta.get("formato", "?")
        if formato not in format_data_cache:
            try:
                format_data_cache[formato] = _read_format_data(SKILL_DIR, formato)
            except FileNotFoundError as e:
                log_event(ws, phase="design_build", event="format_schema_missing",
                          trace_id="finalize", formato=formato, error=str(e))
                celulas_problematicas.append({
                    "cell_id": cid, "motivo": f"format schema missing: {formato}",
                    "sugestao_orquestrador": "rode generate_format_schemas.py --all",
                })
                continue
        fd = format_data_cache[formato]
        comp_data = fd.get("composition") or {}

        placements = cell_meta.get("placements_alvo") or []
        for placement in sorted(placements):
            try:
                ar = resolve_aspect_ratio(placement, fd)
            except OrchestrationError as e:
                log_event(ws, phase="design_build", event="placement_ar_unresolved",
                          trace_id="finalize", cell_id=cid, placement=placement, error=str(e))
                continue
            comp_for_ar = comp_data.get(ar) or {}
            entry_id = f"DESIGN_{formato}_{cell_meta.get('hook','')}_{cell_meta.get('copy_id','')}_{placement}"
            entry: dict = {
                "id": entry_id,
                "cell": {
                    "formato": formato,
                    "hook": cell_meta.get("hook", "?"),
                    "copy_id": cell_meta.get("copy_id", "?"),
                    "funnel_stage": cell_meta.get("funnel_stage", "?"),
                    "placement": placement,
                    "aspect_ratio": ar,
                },
                "color_lock": dict(design.get("color_lock") or {}),
                "typography": dict(design.get("typography") or {}),
                "visual_anchors": list(design.get("visual_anchors") or []),
                "contrast_check": dict(design.get("contrast_check") or {}),
                "rastreabilidade": dict(design.get("rastreabilidade") or {}),
                "self_validation": dict(design.get("self_validation") or {}),
                "flags": dict(design.get("flags") or {}),
                "confianca": design.get("confianca", "medium"),
                "composition": dict(comp_for_ar),  # D7-08 — merged deterministic via W-2
                "aprovado": False,
                "manual_fallback": bool(data.get("manual_fallback", False)),
            }
            entries.append(entry)

    return {
        "design_run_id": design_run_id,
        "research_data": research_data,
        "pipeline_version": pipeline_version,
        "entries": sorted(entries, key=lambda e: e["id"]),
        "celulas_problematicas": celulas_problematicas,
        "fallbacks_pendentes": fallbacks_pendentes,
    }


def _default_validator(ws: Path) -> int:
    return subprocess.call([
        sys.executable, str(SCRIPT_DIR / "validate_design_external.py"),
        "--workspace", str(ws),
    ])
```

REPLACE the 06a `_run_finalize` stub with the full implementation:

```python
def _run_finalize(args, *, validator_runner: Callable[[Path], int] | None = None) -> int:
    ws: Path = args.workspace
    if not ws.exists():
        return EXIT_MISSING

    # B-4 D7-29: cost cap defesa em profundidade — initialize even though Phase 7
    # has no external calls. Future fallbacks (embedding, palette API) inherit cap.
    external_guard = _init_external_guard(ws)  # noqa: F841 — held intentionally
    log_event(ws, phase="design_build", event="external_guard_initialized",
              trace_id=args.trace_id, cap_pattern="d7-29-defesa-em-profundidade")

    today = _dt.date.today().isoformat()
    design_run_id = f"DW-{today}-{ws.name}"

    bank = consolidate_bank(ws, design_run_id=design_run_id, research_data=today)
    bank_path = ws / "design_bank.yaml"
    atomic_write_text(bank_path, yaml.safe_dump(bank, allow_unicode=True, sort_keys=False))

    runner = validator_runner or _default_validator
    rc = runner(ws)

    cells_failed: list[str] = []
    cells_fallback: list[str] = []
    if rc == EXIT_FAIL:
        failed_path = ws / "design_bank" / ".partial" / "cells_failed.json"
        if failed_path.exists():
            try:
                failed_cell_ids = json.loads(failed_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                log_event(ws, phase="design_build", event="cells_failed_json_corrupt",
                          trace_id=args.trace_id, path=str(failed_path))
                failed_cell_ids = [
                    cp.stem.replace("cell_", "")
                    for cp in (ws / "design_bank").glob("cell_*.yaml")
                ]
        else:
            log_event(ws, phase="design_build", event="cells_failed_json_missing",
                      trace_id=args.trace_id, path=str(failed_path))
            failed_cell_ids = [
                cp.stem.replace("cell_", "")
                for cp in (ws / "design_bank").glob("cell_*.yaml")
            ]

        for cid in failed_cell_ids:
            n = _bump_retry(ws, cid)
            if n >= MAX_RETRIES_PER_CELL:
                cells_fallback.append(cid)
                log_event(ws, phase="design_build", event="cell_fallback_pendente",
                          trace_id=args.trace_id, cell_id=cid, tentativas=n)
            else:
                cells_failed.append(cid)
                log_event(ws, phase="design_build", event="cell_failed",
                          trace_id=args.trace_id, cell_id=cid, tentativas=n)

    try:
        ps = PipelineState(ws)
        with ps.transaction(holder_label="build_design.finalize") as txn:
            state = txn.state
            phases = state.setdefault("phases", {})
            phase = phases.setdefault("phase_3b_design", {})
            phase["status"] = "complete" if rc == EXIT_OK else "failed"
            phase["cells_processed"] = len(bank["entries"])
            phase["cells_pending"] = len(bank["fallbacks_pendentes"])
            phase["cells_failed"] = len(cells_failed) + len(cells_fallback)
            phase["cells_fallback"] = len(cells_fallback)
            phase.setdefault("started_at", today + "T00:00:00Z")
            phase["completed_at"] = today + "T00:00:00Z"
    except Exception as e:
        log_event(ws, phase="design_build", event="pipeline_state_mutation_failed",
                  trace_id=args.trace_id, error=str(e))

    if rc == EXIT_FAIL:
        return EXIT_FAIL if cells_fallback else EXIT_RETRY
    if rc != EXIT_OK:
        return EXIT_RUNTIME
    return EXIT_OK
```

Run pytest for both 06a bootstrap suite and 06b consolidation suite — both must be green.</action>
  <verify>
    <automated>cd /root/projects/marketing && python -m pytest plugins/nanobanana/tests/design/test_build_design_bootstrap.py plugins/nanobanana/tests/design/test_build_design_consolidation.py -x -v 2>&1 | tail -25</automated>
  </verify>
  <done>All ≥10 consolidation tests pass; bootstrap tests still green (≥12 from 06a). `grep -c "SyncExternalGuard" plugins/nanobanana/skills/generate-ad/scripts/build_design.py` ≥ 2 hits (B-4). `grep -c "consolidate_bank" plugins/nanobanana/skills/generate-ad/scripts/build_design.py` ≥ 2. `grep "external_guard_initialized" plugins/nanobanana/skills/generate-ad/scripts/build_design.py` ≥ 1. `grep "cells_failed_json_missing\|cells_failed_json_corrupt" plugins/nanobanana/skills/generate-ad/scripts/build_design.py` ≥ 2 hits.</done>
</task>

</tasks>

<threat_model>
## Trust Boundaries

| Boundary | Description |
|----------|-------------|
| cell_*.yaml (agent output) → design_bank.yaml consolidation | LLM output crosses into pipeline state mutation |
| references/formats/<ID>.md (operator-controlled) → composition merged | Schema content read into entries |
| validator output (cells_failed.json) → retry counter | Trust must be bounded; corrupt JSON falls back to bumping all |

## STRIDE Threat Register

| Threat ID | Category | Component | Disposition | Mitigation Plan |
|-----------|----------|-----------|-------------|-----------------|
| T-07-06b-01 | Tampering | cell_*.yaml DESIGN_id collisions across formato/hook/copy/placement | mitigate | DESIGN_id deterministic from (formato, hook, copy_id, placement); sorted unique for stability |
| T-07-06b-02 | Tampering | concurrent finalize corrupts pipeline_state.json | mitigate | All state mutation via PipelineState.transaction() (flock + atomic_write) |
| T-07-06b-03 | Repudiation | retry counter loss on crash | mitigate | atomic_write_text for retry_count_<cell>.txt; per-cell separate files |
| T-07-06b-04 | DoS | runaway retries exhaust budget | mitigate | MAX_RETRIES_PER_CELL=3 hard cap (D7-29); cell marked fallback_pendente after — humano edits YAML direct |
| T-07-06b-05 | DoS | future external call (embedding fallback) without cost guard | mitigate | B-4 D7-29 — SyncExternalGuard initialized in finalize start; pattern preserved so additions inherit cap |
| T-07-06b-06 | Tampering | cells_failed.json corrupted → wrong cells marked | mitigate | corrupt/missing JSON → log loud event + fall back to bumping ALL cells (visible failure mode) |
</threat_model>

<verification>
- `pytest plugins/nanobanana/tests/design/test_build_design_consolidation.py -x` exits 0
- `pytest plugins/nanobanana/tests/design/test_build_design_bootstrap.py -x` still exits 0 (no regression)
- `grep "SyncExternalGuard" plugins/nanobanana/skills/generate-ad/scripts/build_design.py` ≥ 2 (B-4)
- `grep "phase=\"design_build\"" plugins/nanobanana/skills/generate-ad/scripts/build_design.py` ≥ 5 hits
- `grep "phase=\"design-build\"" plugins/nanobanana/skills/generate-ad/scripts/build_design.py` returns 0 (D7-33)
- Smoke: missing workspace → exit 2; valid workspace + no cells → consolidates empty bank, validator clean → exit 0
- No regression in full suite
</verification>

<success_criteria>
- Finalize consolidates cell_*.yaml → design_bank.yaml atomically with one entry per (formato × hook × copy_id × placement) and composition merged from parse_format(md).data.composition[ar] (W-2)
- Validator failure triggers per-cell retry counter; 3 retries → fallback_pendente
- pipeline_state.phases.phase_3b_design mutated in single transaction
- 5 distinct exit codes (0/1/2/3/4) honored
- B-4 D7-29: SyncExternalGuard initialized at finalize start (defesa em profundidade pattern)
- Logger phase always 'design_build' (underscore)
- cells_failed.json missing/corrupt is loud (not silent) — fallback to bumping all cells
</success_criteria>

<output>
After completion, create `.planning/phases/07-design-writer-subagent/07-06b-SUMMARY.md` per template. Document:
- Number of consolidation tests added
- B-4 confirmation: SyncExternalGuard initialization wire-up + log event fired
- Cells_failed.json contract verified end-to-end
</output>
</content>
</invoke>