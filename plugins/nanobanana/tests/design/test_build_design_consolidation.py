"""Tests for scripts/build_design.py — Plan 07-06b finalize path.

Coverage:
- Consolidation: cell_*.yaml → design_bank.yaml; one entry per (formato × hook
  × copy_id × placement) with composition merged from parse_format(md).data
  (D7-08, W-2 contract).
- Stable DESIGN_id assignment (deterministic from cell + placement).
- Schema-invalid cell dropped with cell_schema_invalid log event.
- Validator subprocess invocation + retry/fallback per cell.
- cells_failed.json contract (M-3 routing carried from Phase 6): missing /
  corrupt JSON falls back loudly to bumping ALL cells.
- pipeline_state.phase_3b_design mutated inside a single transaction (D7-30)
  using the on-disk schema field names (status, n_done, n_failed, n_pending,
  started, ended). Note: the plan body's example used field names that are
  not in the schema (cells_processed, etc.); finalize must conform to the
  pipeline_state.schema.json contract — Rule 1 deviation, mirrors Phase 6
  build_copy.py.
- Logger phase always 'design_build' (underscore — never 'design-build', D7-33).
- B-4 D7-29: SyncExternalGuard initialized at finalize start (defesa em
  profundidade). Phase 7 has no real external calls, but the guard is
  instantiated so any future addition (embedding fallback, palette API)
  inherits the breaker.
- Exit codes: 0 ok, 2 missing, 3 fallback after 3 retries, 4 retry signal.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest
import yaml

# sys.path bootstrap — same idiom as test_build_design_bootstrap.py.
_SKILL_DIR = (
    Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
)
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


def _make_workspace(tmp_path: Path) -> Path:
    """Bootstrap a workspace via lib.workspace.bootstrap (real pipeline_state)."""
    from lib.workspace import bootstrap

    return bootstrap(tmp_path, "test-design-finalize")


def _valid_design_block() -> dict:
    """Schema-valid design block (mirrors design_candidate.schema.json)."""
    return {
        "color_lock": {
            "fundo": "#FFFFFF",
            "texto_principal": "#111111",
            "cta_bg": "#E63946",
            "cta_text": "#FFFFFF",
        },
        "typography": {
            "headline": {
                "role": "primaria",
                "weight": "bold",
                "case": "uppercase",
                "size_relative": 0.12,
            },
            "cta_button": {
                "role": "primaria",
                "weight": "bold",
                "case": "uppercase",
                "size_relative": 0.06,
            },
        },
        "visual_anchors": ["halo suave atrás do produto"],
        "contrast_check": {
            "headline_vs_fundo": 19.5,
            "cta_text_vs_cta_bg": 5.4,
            "todos_passam": True,
            "nivel": "AAA",
        },
        "rastreabilidade": {
            "paleta_origem": "produto.paleta.primaria",
            "tom_aplicado": "energico",
            "hook_origem": "curiosity-gap",
            "racional": (
                "paleta dominada pelo branco do produto, CTA vermelho "
                "saturado em obediencia ao requisito suplemento+bofu, "
                "headline preto preto AAA contra fundo branco — "
                "leitura confortável para 55+."
            ),
        },
        "self_validation": {
            "paleta_dentro_do_permitido": True,
            "paleta_evita_proibidas": True,
            "contraste_minimo_AA": True,
            "schema_formato_respeitado": True,
            "safe_zones_aplicadas": True,
            "composition_AR_correto": True,
            "anti_redundancia_intra_campanha": True,
        },
        "flags": {},
        "confianca": "high",
        "visual_concept": {
            "hero_id": "default-hero",
            "scene_description": (
                "Premium Douravita centered with soft editorial light, "
                "subtle drop shadow at 45 degrees, off-white surface."
            ),
            "supporting_elements_used": [],
            "avoided": [],
        },
    }


def _write_cell(
    ws: Path,
    *,
    formato: str = "F121",
    hook: str = "curiosity-gap",
    copy_id: str = "COPY_001",
    funnel_stage: str = "bofu",
    placements: list[str] | None = None,
    design_overrides: dict | None = None,
) -> Path:
    """Write a single cell_<id>.yaml under <ws>/design_bank/.

    Returns the path to the written file. The YAML mirrors the
    design_candidate.schema.json shape (Plan 03 / Plan 07-07) so Draft7
    validation passes.
    """
    if placements is None:
        placements = ["ig_feed", "fb_marketplace"]
    design = _valid_design_block()
    if design_overrides:
        design.update(design_overrides)

    cid = f"{formato}_{hook}_{copy_id}"
    payload = {
        "cell_processada": {
            "formato": formato,
            "hook": hook,
            "copy_id": copy_id,
            "funnel_stage": funnel_stage,
            "placements_alvo": placements,
        },
        "design": design,
        "diagnostico": {
            "tempo_gerar_segundos": 12,
            "tentativas_internas": 1,
            "contraste_minimo": "AAA",
        },
    }
    bank_dir = ws / "design_bank"
    bank_dir.mkdir(parents=True, exist_ok=True)
    p = bank_dir / f"cell_{cid}.yaml"
    p.write_text(
        yaml.safe_dump(payload, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    return p


def _seed_one_valid_cell(tmp_path: Path) -> Path:
    """Workspace with one valid F121 cell targeting two placements (4:5 + 1:1)."""
    ws = _make_workspace(tmp_path)
    _write_cell(
        ws,
        formato="F121",
        hook="curiosity-gap",
        copy_id="COPY_001",
        placements=["ig_feed", "fb_marketplace"],
    )
    return ws


# ---------------------------------------------------------------------------
# Consolidation: composition merge per placement (W-2)
# ---------------------------------------------------------------------------


def test_finalize_consolidates_cells(tmp_path: Path) -> None:
    """One cell with placements_alvo=[ig_feed, fb_marketplace] (4:5 + 1:1) →
    two entries in consolidated design_bank.yaml.
    """
    from scripts.build_design import EXIT_OK, main

    ws = _seed_one_valid_cell(tmp_path)
    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == EXIT_OK
    bank_path = ws / "design_bank.yaml"
    assert bank_path.exists()
    bank = yaml.safe_load(bank_path.read_text(encoding="utf-8"))
    entries = bank.get("entries") or []
    assert len(entries) == 2, f"expected 2 entries (one per placement), got {len(entries)}"
    placements = sorted(e["cell"]["placement"] for e in entries)
    assert placements == ["fb_marketplace", "ig_feed"]


def test_finalize_composition_merged_per_placement(tmp_path: Path) -> None:
    """Each entry carries composition data resolved per its AR (W-2 contract)."""
    from scripts.build_design import EXIT_OK, main

    ws = _seed_one_valid_cell(tmp_path)
    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == EXIT_OK
    bank = yaml.safe_load(
        (ws / "design_bank.yaml").read_text(encoding="utf-8")
    )
    for entry in bank["entries"]:
        comp = entry.get("composition")
        assert isinstance(comp, dict) and comp, (
            f"entry {entry['id']} missing composition"
        )
        # composition must carry at minimum layer_priority + safe_*_px.
        assert "layer_priority" in comp
        assert "safe_top_px" in comp
        assert "safe_bottom_px" in comp


def test_finalize_assigns_stable_design_ids(tmp_path: Path) -> None:
    """Re-running finalize on the same cell input produces identical IDs."""
    from scripts.build_design import EXIT_OK, main

    ws = _seed_one_valid_cell(tmp_path)
    rc1 = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc1 == EXIT_OK
    bank_a = yaml.safe_load(
        (ws / "design_bank.yaml").read_text(encoding="utf-8")
    )
    ids_a = sorted(e["id"] for e in bank_a["entries"])

    rc2 = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc2 == EXIT_OK
    bank_b = yaml.safe_load(
        (ws / "design_bank.yaml").read_text(encoding="utf-8")
    )
    ids_b = sorted(e["id"] for e in bank_b["entries"])
    assert ids_a == ids_b
    # Encodes (formato, hook, copy_id, placement).
    assert all(i.startswith("DESIGN_F121_") for i in ids_a)


def test_finalize_schema_invalid_cell_dropped(tmp_path: Path) -> None:
    """Cell missing a required color_lock field is dropped + logged."""
    from scripts.build_design import EXIT_OK, main

    ws = _make_workspace(tmp_path)
    # Valid neighbour to confirm finalize keeps going.
    _write_cell(
        ws,
        formato="F121",
        hook="curiosity-gap",
        copy_id="COPY_001",
        placements=["ig_feed"],
    )
    # Malformed cell — color_lock missing required cta_text.
    bad = _valid_design_block()
    del bad["color_lock"]["cta_text"]
    _write_cell(
        ws,
        formato="F127",
        hook="social-proof",
        copy_id="COPY_002",
        placements=["ig_feed"],
        design_overrides={"color_lock": bad["color_lock"]},
    )

    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == EXIT_OK
    bank = yaml.safe_load(
        (ws / "design_bank.yaml").read_text(encoding="utf-8")
    )
    ids = [e["id"] for e in bank["entries"]]
    # Only the valid F121 cell survives.
    assert any("F121" in i for i in ids)
    assert not any("F127" in i for i in ids), (
        "malformed F127 cell should have been dropped"
    )

    events = _read_design_build_events(ws)
    assert any(e.get("event") == "cell_schema_invalid" for e in events), (
        "cell_schema_invalid event missing from design-build log"
    )


# ---------------------------------------------------------------------------
# Validator subprocess + retry + fallback (M-3 mirror)
# ---------------------------------------------------------------------------


def test_finalize_invokes_validator(tmp_path: Path) -> None:
    """validator_runner is invoked exactly once with the workspace path."""
    from scripts.build_design import EXIT_OK, main

    ws = _seed_one_valid_cell(tmp_path)
    captured_calls: list[Path] = []

    def runner(workspace: Path) -> int:
        captured_calls.append(workspace)
        return 0

    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    assert rc == EXIT_OK
    assert len(captured_calls) == 1
    assert captured_calls[0] == ws


def test_finalize_validator_fail_bumps_retry(tmp_path: Path) -> None:
    """Validator EXIT_FAIL with cells_failed.json=[X] → only X's retry bumps."""
    from scripts.build_design import EXIT_RETRY, main

    ws = _make_workspace(tmp_path)
    _write_cell(
        ws,
        formato="F121",
        hook="curiosity-gap",
        copy_id="COPY_001",
        placements=["ig_feed"],
    )
    _write_cell(
        ws,
        formato="F127",
        hook="social-proof",
        copy_id="COPY_002",
        placements=["ig_feed"],
    )

    target = "F121_curiosity-gap_COPY_001"
    untouched = "F127_social-proof_COPY_002"

    def runner(workspace: Path) -> int:
        partial = workspace / "design_bank" / ".partial"
        partial.mkdir(parents=True, exist_ok=True)
        (partial / "cells_failed.json").write_text(
            json.dumps([target]), encoding="utf-8"
        )
        return 3  # EXIT_FAIL

    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    # Single retry → not yet at MAX → EXIT_RETRY (4).
    assert rc == EXIT_RETRY

    target_rc = (
        ws / "design_bank" / ".partial" / f"retry_count_{target}.txt"
    )
    untouched_rc = (
        ws / "design_bank" / ".partial" / f"retry_count_{untouched}.txt"
    )
    assert target_rc.read_text().strip() == "1"
    assert not untouched_rc.exists(), (
        "non-failed cell must have its retry counter untouched (M-3)"
    )


def test_finalize_after_3_retries_marks_fallback(tmp_path: Path) -> None:
    """Cell at retry 2 + EXIT_FAIL → 3 → fallback_pendente, build_design EXIT_FAIL."""
    from scripts.build_design import EXIT_FAIL, main

    ws = _make_workspace(tmp_path)
    _write_cell(
        ws,
        formato="F121",
        hook="curiosity-gap",
        copy_id="COPY_001",
        placements=["ig_feed"],
    )

    cid = "F121_curiosity-gap_COPY_001"
    partial = ws / "design_bank" / ".partial"
    partial.mkdir(parents=True, exist_ok=True)
    # Pre-seed retry count to 2 — next bump hits the 3-retry cap.
    (partial / f"retry_count_{cid}.txt").write_text("2", encoding="utf-8")

    def runner(workspace: Path) -> int:
        (partial / "cells_failed.json").write_text(
            json.dumps([cid]), encoding="utf-8"
        )
        return 3  # EXIT_FAIL

    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    assert rc == EXIT_FAIL


def test_finalize_cells_failed_json_missing_falls_back_to_all(
    tmp_path: Path,
) -> None:
    """EXIT_FAIL with no cells_failed.json → bump retry for ALL cells + log
    'cells_failed_json_missing'.
    """
    from scripts.build_design import main

    ws = _make_workspace(tmp_path)
    _write_cell(
        ws, formato="F121", hook="curiosity-gap", copy_id="COPY_001",
        placements=["ig_feed"],
    )
    _write_cell(
        ws, formato="F127", hook="social-proof", copy_id="COPY_002",
        placements=["ig_feed"],
    )

    def runner(workspace: Path) -> int:
        # Make sure no cells_failed.json exists.
        partial = workspace / "design_bank" / ".partial"
        partial.mkdir(parents=True, exist_ok=True)
        cf = partial / "cells_failed.json"
        if cf.exists():
            cf.unlink()
        return 3  # EXIT_FAIL

    main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )

    rc1 = ws / "design_bank" / ".partial" / "retry_count_F121_curiosity-gap_COPY_001.txt"
    rc2 = ws / "design_bank" / ".partial" / "retry_count_F127_social-proof_COPY_002.txt"
    assert rc1.exists() and rc1.read_text().strip() == "1"
    assert rc2.exists() and rc2.read_text().strip() == "1"

    # cells_failed_json_missing event present in log.
    events = _read_design_build_events(ws)
    assert any(e.get("event") == "cells_failed_json_missing" for e in events)


def test_finalize_cells_failed_json_corrupt_falls_back_to_all(
    tmp_path: Path,
) -> None:
    """EXIT_FAIL with corrupt cells_failed.json → log corrupt + bump all."""
    from scripts.build_design import main

    ws = _make_workspace(tmp_path)
    _write_cell(
        ws, formato="F121", hook="curiosity-gap", copy_id="COPY_001",
        placements=["ig_feed"],
    )
    _write_cell(
        ws, formato="F127", hook="social-proof", copy_id="COPY_002",
        placements=["ig_feed"],
    )

    def runner(workspace: Path) -> int:
        partial = workspace / "design_bank" / ".partial"
        partial.mkdir(parents=True, exist_ok=True)
        (partial / "cells_failed.json").write_text(
            "{ this is not json", encoding="utf-8"
        )
        return 3  # EXIT_FAIL

    main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )

    rc1 = ws / "design_bank" / ".partial" / "retry_count_F121_curiosity-gap_COPY_001.txt"
    rc2 = ws / "design_bank" / ".partial" / "retry_count_F127_social-proof_COPY_002.txt"
    assert rc1.exists() and rc1.read_text().strip() == "1"
    assert rc2.exists() and rc2.read_text().strip() == "1"

    events = _read_design_build_events(ws)
    assert any(e.get("event") == "cells_failed_json_corrupt" for e in events)


# ---------------------------------------------------------------------------
# pipeline_state mutation + log phase invariant
# ---------------------------------------------------------------------------


def _read_design_build_events(ws: Path) -> list[dict]:
    """Read all jsonl events emitted for the ``design_build`` phase.

    ``lib.logger`` writes a consolidated file named ``design-build.jsonl`` only
    after merge, and writes live fragments as flat siblings named
    ``design-build.jsonl.<proc>``. Older tests expected a fragment directory, so
    keep that shape as a defensive fallback while matching the real logger.
    """
    log_dir = ws / ".log"
    log_path = log_dir / "design-build.jsonl"
    events: list[dict] = []
    if log_path.is_dir():
        for frag in log_path.iterdir():
            try:
                for line in frag.read_text(encoding="utf-8").splitlines():
                    if line.strip():
                        events.append(json.loads(line))
            except (OSError, json.JSONDecodeError):
                continue
    elif log_path.exists():
        for line in log_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                events.append(json.loads(line))
    if log_dir.exists():
        for frag in sorted(log_dir.glob("design-build.jsonl.*")):
            if frag.name.endswith(".merge.tmp") or not frag.is_file():
                continue
            try:
                for line in frag.read_text(encoding="utf-8").splitlines():
                    if line.strip():
                        events.append(json.loads(line))
            except (OSError, json.JSONDecodeError):
                continue
    return events


def test_finalize_pipeline_state_mutation(tmp_path: Path) -> None:
    """phase_3b_design.{status, n_done, n_pending, n_failed, started, ended}
    populated via PipelineState transaction (D7-30).

    Field names follow pipeline_state.schema.json (additionalProperties: false
    on the phase block) — NOT the prose-level field names from the plan body
    (cells_processed, cells_pending, cells_failed, cells_fallback,
    started_at, completed_at). Plan field names would fail schema validation;
    the schema contract is canonical (Rule 1 deviation, mirrors Phase 6
    build_copy.py:_mutate_pipeline_state).
    """
    from lib.pipeline_state import PipelineState
    from scripts.build_design import EXIT_OK, main

    ws = _seed_one_valid_cell(tmp_path)
    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == EXIT_OK

    state = PipelineState.read(ws)
    phase = state.data["phases"]["phase_3b_design"]
    assert phase["status"] == "completed"
    # Two entries (one per placement) consolidated.
    assert phase["n_done"] == 2
    assert phase["n_failed"] == 0
    assert phase["n_pending"] == 0
    assert "started" in phase
    assert "ended" in phase


def test_finalize_log_event_phase_underscore(tmp_path: Path) -> None:
    """All emitted events use phase='design_build' (NEVER 'design-build', D7-33)."""
    from scripts.build_design import EXIT_OK, main

    ws = _seed_one_valid_cell(tmp_path)
    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == EXIT_OK
    events = _read_design_build_events(ws)
    # At least one finalize-side event must have been written.
    finalize_events = [e for e in events if e.get("phase") == "design_build"]
    assert finalize_events, "no design_build events emitted by finalize"
    # No event uses the kebab-case form (the logger validates this, but we
    # double-check defensively here).
    assert not any(e.get("phase") == "design-build" for e in events)


# ---------------------------------------------------------------------------
# B-4 D7-29 SyncExternalGuard initialization
# ---------------------------------------------------------------------------


def test_external_guard_initialized_in_finalize(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """B-4 D7-29: finalize instantiates SyncExternalGuard at start with the
    expected config (defesa em profundidade)."""
    import lib.external_guard as eg
    from scripts.build_design import EXIT_OK, main

    captured: dict = {}
    real_init = eg.SyncExternalGuard.__init__

    def spy_init(self, *args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = dict(kwargs)
        real_init(self, *args, **kwargs)

    monkeypatch.setattr(eg.SyncExternalGuard, "__init__", spy_init)

    ws = _seed_one_valid_cell(tmp_path)
    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == EXIT_OK
    assert captured, (
        "SyncExternalGuard never initialized — B-4 D7-29 defesa em profundidade missing"
    )
    config = captured["kwargs"].get("config")
    if config is None and len(captured["args"]) >= 2:
        config = captured["args"][1]
    assert config is not None and "circuit_breaker" in config
    cb = config["circuit_breaker"]
    assert cb["failures"] == 5
    assert cb["window_sec"] == 60
    assert cb["open_for_sec"] == 300


def test_external_guard_no_op_when_no_external_calls(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """B-4: Phase 7 has zero external calls — finalize completes WITHOUT
    invoking guard.charge or guard.rate_limit_sync. Pattern is preserved
    (initialized, unused) so future plans inherit the cap."""
    import lib.external_guard as eg
    from scripts.build_design import EXIT_OK, main

    charge_calls: list[dict] = []
    rate_calls: list[str] = []

    real_charge = eg.SyncExternalGuard.charge
    real_rate = eg.SyncExternalGuard.rate_limit_sync

    def spy_charge(self, **kwargs):
        charge_calls.append(kwargs)
        return real_charge(self, **kwargs)

    def spy_rate(self, provider):
        rate_calls.append(provider)
        return real_rate(self, provider)

    monkeypatch.setattr(eg.SyncExternalGuard, "charge", spy_charge)
    monkeypatch.setattr(eg.SyncExternalGuard, "rate_limit_sync", spy_rate)

    ws = _seed_one_valid_cell(tmp_path)
    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == EXIT_OK
    assert charge_calls == [], (
        "Phase 7 has no real external calls — guard.charge must NOT fire"
    )
    assert rate_calls == [], (
        "Phase 7 has no real external calls — guard.rate_limit_sync must NOT fire"
    )


# ---------------------------------------------------------------------------
# CLI exit codes
# ---------------------------------------------------------------------------


def test_main_exit_2_when_workspace_missing(tmp_path: Path) -> None:
    """Finalize with non-existent workspace → EXIT_MISSING (2)."""
    from scripts.build_design import EXIT_MISSING, main

    missing = tmp_path / "does-not-exist"
    rc = main(
        ["--mode", "finalize", "--workspace", str(missing)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == EXIT_MISSING


def test_main_exit_codes_clean_run(tmp_path: Path) -> None:
    """Clean validator pass → EXIT_OK (0)."""
    from scripts.build_design import EXIT_OK, main

    ws = _seed_one_valid_cell(tmp_path)
    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == EXIT_OK


def test_main_exit_4_validator_fail_no_fallback(tmp_path: Path) -> None:
    """Validator EXIT_FAIL but no cell at MAX → EXIT_RETRY (4)."""
    from scripts.build_design import EXIT_RETRY, main

    ws = _make_workspace(tmp_path)
    _write_cell(
        ws, formato="F121", hook="curiosity-gap", copy_id="COPY_001",
        placements=["ig_feed"],
    )
    cid = "F121_curiosity-gap_COPY_001"

    def runner(workspace: Path) -> int:
        partial = workspace / "design_bank" / ".partial"
        partial.mkdir(parents=True, exist_ok=True)
        (partial / "cells_failed.json").write_text(
            json.dumps([cid]), encoding="utf-8"
        )
        return 3

    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    assert rc == EXIT_RETRY


def test_main_exit_3_validator_fail_with_fallback(tmp_path: Path) -> None:
    """Validator EXIT_FAIL with at least one cell at MAX → EXIT_FAIL (3)."""
    from scripts.build_design import EXIT_FAIL, main

    ws = _make_workspace(tmp_path)
    _write_cell(
        ws, formato="F121", hook="curiosity-gap", copy_id="COPY_001",
        placements=["ig_feed"],
    )
    cid = "F121_curiosity-gap_COPY_001"
    partial = ws / "design_bank" / ".partial"
    partial.mkdir(parents=True, exist_ok=True)
    (partial / f"retry_count_{cid}.txt").write_text("2", encoding="utf-8")

    def runner(workspace: Path) -> int:
        (partial / "cells_failed.json").write_text(
            json.dumps([cid]), encoding="utf-8"
        )
        return 3

    rc = main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    assert rc == EXIT_FAIL
