"""Cross-script regression for ``--trace-id`` default resolution — Phase 8.3-02.

Closes WIRING_GAP-7 across all 7 orchestrator-entry scripts. Each test class
verifies three behaviours (where applicable):

  1. **default-from-trace_id_root** — bootstrap a workspace with a known
     ``trace_id_root``, invoke the script's ``main()`` without ``--trace-id``,
     and assert that emitted log events carry ``<root>-<phase>``.
  2. **explicit-override** — invoke the script with ``--trace-id <custom>``
     and assert events use the explicit value (and NOT the derived default).
  3. **legacy-fallback-event** — render the workspace's ``pipeline_state.json``
     unreadable, invoke ``main()``, and assert at least one
     ``trace_id_default_fallback`` audit event was emitted.

Plan 08.3-02 GREEN lands the wiring across:
    build_copy.py, build_design.py, build_prompts.py, run_tasks.py,
    validate_image.py, validate_banks.py, iniciar.py.

The reference for the wiring shape is Plan 08.3-01 RED/GREEN's
``run_research_agent.py`` (see ``tests/research/test_run_research_agent.py:
TestPhase51TraceIdDefault``).
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

# ---------------------------------------------------------------------------
# Path bootstrap — match every other orchestration test in this directory.
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[4]
PLUGIN_DIR = REPO_ROOT / "plugins" / "nanobanana"
SKILL_DIR = PLUGIN_DIR / "skills" / "generate-ad"
SCRIPTS_DIR = SKILL_DIR / "scripts"

if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def read_jsonl_events(ws: Path) -> list[dict]:
    """Merge all ``<ws>/.log/*.jsonl*`` fragments into a flat list of dicts.

    Reads both consolidated logs and process fragments. Skips partial
    fragments that fail to JSON-decode.
    """
    events: list[dict] = []
    log_dir = ws / ".log"
    if not log_dir.exists():
        return events
    for path in sorted(log_dir.rglob("*.jsonl*")):
        if not path.is_file():
            continue
        # Skip merge tmp/lock files.
        if path.name.endswith(".merge.tmp") or path.name.endswith(".merge.lock"):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for line in content.splitlines():
            if not line.strip():
                continue
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return events


def _bootstrap_ws(tmp_path: Path, slug: str = "trace-test") -> Path:
    """Bootstrap a workspace and return its path. ``trace_id_root`` is set
    by lib.workspace.bootstrap to ``f"{slug}-{now_iso}"``.
    """
    from lib.workspace import bootstrap

    return bootstrap(tmp_path, slug, day="2026-05-07")


def _trace_root(ws: Path) -> str:
    from lib.pipeline_state import PipelineState

    root = PipelineState.read(ws).data.get("trace_id_root")
    assert isinstance(root, str) and root, "bootstrap must populate trace_id_root"
    return root


def _corrupt_pipeline_state(ws: Path) -> None:
    """Render pipeline_state.json unreadable so resolve_default falls back."""
    state_path = ws / "pipeline_state.json"
    state_path.write_text("{ this is not valid json", encoding="utf-8")


# ---------------------------------------------------------------------------
# build_copy.py
# ---------------------------------------------------------------------------


class TestBuildCopyTraceIdDefault:
    """``--trace-id`` defaults to ``<trace_id_root>-copy``; legacy literal
    fallback is ``copy-orchestrator`` (per `_LEGACY_FALLBACK['copy']`).

    We exercise the bootstrap-no-voz early-exit path (no
    ``research/voz_cliente.yaml`` on disk → script emits
    ``bootstrap_skipped_no_voz`` with the resolved ``trace_id`` and exits 0).
    The trace_id resolution happens BEFORE that early-exit so we can assert
    on it.
    """

    def test_default_trace_id_derives_from_trace_id_root(self, tmp_path: Path):
        from scripts import build_copy as bc

        ws = _bootstrap_ws(tmp_path)
        root = _trace_root(ws)
        rc = bc.main(["--mode", "bootstrap", "--workspace", str(ws)])
        assert rc == bc.EXIT_OK

        events = [e for e in read_jsonl_events(ws) if e.get("phase") == "copy_build"]
        expected = f"{root}-copy"
        assert any(e.get("trace_id") == expected for e in events), (
            f"expected trace_id={expected!r} in copy_build events; "
            f"got {sorted({e.get('trace_id') for e in events})}"
        )

    def test_explicit_trace_id_overrides_default(self, tmp_path: Path):
        from scripts import build_copy as bc

        ws = _bootstrap_ws(tmp_path)
        rc = bc.main([
            "--mode", "bootstrap", "--workspace", str(ws),
            "--trace-id", "custom-trace",
        ])
        assert rc == bc.EXIT_OK

        events = [e for e in read_jsonl_events(ws) if e.get("phase") == "copy_build"]
        assert any(e.get("trace_id") == "custom-trace" for e in events)
        # Derived form must NOT appear when explicit override is in effect.
        root = _trace_root(ws)
        derived = f"{root}-copy"
        assert not any(e.get("trace_id") == derived for e in events)

    def test_corrupt_pipeline_state_emits_fallback_event(self, tmp_path: Path):
        from scripts import build_copy as bc

        ws = _bootstrap_ws(tmp_path)
        _corrupt_pipeline_state(ws)
        rc = bc.main(["--mode", "bootstrap", "--workspace", str(ws)])
        assert rc == bc.EXIT_OK

        events = read_jsonl_events(ws)
        fallback = [e for e in events
                    if e.get("event") == "trace_id_default_fallback"
                    and e.get("trace_id") == "copy-orchestrator"]
        assert fallback, (
            f"expected trace_id_default_fallback event with legacy literal; "
            f"got events={[e.get('event') for e in events]}"
        )


# ---------------------------------------------------------------------------
# build_design.py
# ---------------------------------------------------------------------------


class TestBuildDesignTraceIdDefault:
    """``--trace-id`` defaults to ``<trace_id_root>-design``; legacy literal
    is ``design-orchestrator``."""

    def _seed_design_briefing(self, ws: Path) -> None:
        """Provide the minimum design briefing inputs build_design bootstrap
        expects (it reads design_briefing.yaml + copy_bank.yaml; missing →
        early FileNotFoundError → EXIT_MISSING).
        """
        # Empty cells/copy_bank — bootstrap will short-circuit cleanly after
        # trace_id resolution but BEFORE diving into per-cell rendering.
        copy_bank = ws / "copy_bank.yaml"
        copy_bank.write_text(
            "version: 1\nentries: []\n", encoding="utf-8"
        )
        design_dir = ws / "design_bank"
        design_dir.mkdir(exist_ok=True)
        # Emit a near-empty briefing — the script reads cells from copy_bank
        # entries; with [] entries the bootstrap loop iterates zero times.
        (design_dir / "design_briefing.yaml").write_text(
            "version: 1\ncells: []\n", encoding="utf-8"
        )

    def test_default_trace_id_derives_from_trace_id_root(self, tmp_path: Path):
        from scripts import build_design as bd

        ws = _bootstrap_ws(tmp_path)
        self._seed_design_briefing(ws)
        root = _trace_root(ws)

        # build_design bootstrap may EXIT_MISSING if its precondition seeding
        # is incomplete — what we care about is that the trace_id resolution
        # ran BEFORE the early exit and emitted at least one design_build
        # event with the derived trace_id, OR the resolution-time logging
        # path fired. We allow EXIT_OK or EXIT_MISSING.
        bd.main(["--mode", "bootstrap", "--workspace", str(ws)])

        events = [e for e in read_jsonl_events(ws)
                  if e.get("phase") == "design_build"]
        expected = f"{root}-design"
        # Either the bootstrap_complete or any other design_build event must
        # carry the derived trace_id.
        assert any(e.get("trace_id") == expected for e in events), (
            f"expected trace_id={expected!r} in design_build events; "
            f"got {sorted({e.get('trace_id') for e in events})}"
        )

    def test_explicit_trace_id_overrides_default(self, tmp_path: Path):
        from scripts import build_design as bd

        ws = _bootstrap_ws(tmp_path)
        self._seed_design_briefing(ws)
        bd.main([
            "--mode", "bootstrap", "--workspace", str(ws),
            "--trace-id", "custom-trace",
        ])
        events = [e for e in read_jsonl_events(ws)
                  if e.get("phase") == "design_build"]
        assert any(e.get("trace_id") == "custom-trace" for e in events)
        root = _trace_root(ws)
        derived = f"{root}-design"
        assert not any(e.get("trace_id") == derived for e in events)

    def test_corrupt_pipeline_state_emits_fallback_event(self, tmp_path: Path):
        from scripts import build_design as bd

        ws = _bootstrap_ws(tmp_path)
        self._seed_design_briefing(ws)
        _corrupt_pipeline_state(ws)
        bd.main(["--mode", "bootstrap", "--workspace", str(ws)])

        events = read_jsonl_events(ws)
        fallback = [e for e in events
                    if e.get("event") == "trace_id_default_fallback"
                    and e.get("trace_id") == "design-orchestrator"]
        assert fallback, (
            f"expected trace_id_default_fallback w/ design-orchestrator; "
            f"got events={[e.get('event') for e in events]}"
        )


# ---------------------------------------------------------------------------
# build_prompts.py — pure deterministic, NO log_event emission.
# ---------------------------------------------------------------------------


class TestBuildPromptsTraceIdDefault:
    """build_prompts is logger-free by design. We only assert that:
      - the new ``--trace-id`` flag is accepted by argparse,
      - the resolved default value lands in ``args.trace_id`` after
        ``parse_args`` (we monkey-patch resolve_default to capture).
    """

    def _seed_minimal_inputs(self, ws: Path) -> Path:
        """Seed a minimal context.yaml + banks so build_prompts gets PAST
        argparse + parses inputs. We exit-code-2 on any malformed input,
        which is fine — we only need argparse + post-parse resolution to
        run."""
        ctx = ws / "context.yaml"
        ctx.write_text(
            "campanha_slug: trace-test\n"
            "pipeline_version: '1.0'\n"
            "copy_bank_ref: copy_bank.yaml\n"
            "design_bank_ref: design_bank.yaml\n"
            "criativos: []\n",
            encoding="utf-8",
        )
        (ws / "copy_bank.yaml").write_text(
            "version: 1\nentries: []\n", encoding="utf-8"
        )
        (ws / "design_bank.yaml").write_text(
            "version: 1\nentries: []\n", encoding="utf-8"
        )
        return ctx

    def test_default_trace_id_derives_from_trace_id_root(
        self, tmp_path: Path, monkeypatch
    ):
        from scripts import build_prompts as bp

        ws = _bootstrap_ws(tmp_path)
        ctx_path = self._seed_minimal_inputs(ws)
        root = _trace_root(ws)

        # Capture what trace_id ends up resolving to. We patch resolve_default
        # at the module level — if the GREEN wiring hasn't imported it,
        # this attribute won't exist (test fails loudly, which is correct
        # RED behaviour).
        captured: dict[str, str] = {}
        original = getattr(bp, "resolve_default", None)
        if original is None:
            pytest.fail(
                "build_prompts.resolve_default is not importable yet "
                "(GREEN wiring missing)"
            )

        def _spy(workspace, phase):
            v = original(workspace, phase)
            captured["value"] = v
            captured["phase"] = phase
            return v

        monkeypatch.setattr(bp, "resolve_default", _spy)

        # Invoke main() — argv via sys.argv since main() takes no params.
        monkeypatch.setattr(sys, "argv", [
            "build_prompts.py",
            "--context", str(ctx_path),
            "--workspace", str(ws),
        ])
        bp.main()  # may return 0 or 2; we don't care

        assert captured.get("phase") == "build", (
            f"resolve_default(phase=...) was {captured.get('phase')!r}, "
            f"expected 'build'"
        )
        assert captured.get("value") == f"{root}-build", (
            f"resolved trace_id={captured.get('value')!r}, "
            f"expected {root}-build"
        )

    def test_explicit_trace_id_overrides_default(
        self, tmp_path: Path, monkeypatch
    ):
        from scripts import build_prompts as bp

        ws = _bootstrap_ws(tmp_path)
        ctx_path = self._seed_minimal_inputs(ws)

        # If resolve_default is called when --trace-id is explicit, that's
        # the wiring bug. We assert it is NOT called.
        called = {"flag": False}
        original = getattr(bp, "resolve_default", None)
        if original is None:
            pytest.fail(
                "build_prompts.resolve_default is not importable yet "
                "(GREEN wiring missing)"
            )

        def _spy(workspace, phase):
            called["flag"] = True
            return original(workspace, phase)

        monkeypatch.setattr(bp, "resolve_default", _spy)
        monkeypatch.setattr(sys, "argv", [
            "build_prompts.py",
            "--context", str(ctx_path),
            "--workspace", str(ws),
            "--trace-id", "custom-trace",
        ])
        bp.main()

        assert called["flag"] is False, (
            "resolve_default must NOT be called when --trace-id is explicit"
        )


# ---------------------------------------------------------------------------
# run_tasks.py
# ---------------------------------------------------------------------------


class TestRunTasksTraceIdDefault:
    """``--trace-id`` defaults to ``<trace_id_root>-generate``; legacy literal
    is ``gerar-orchestrator``. The trace_id is forwarded to
    ``_maybe_finalize_generate``. We test main() directly — no actual
    generation happens because tasks.md is empty."""

    def _seed_run_tasks_inputs(self, ws: Path) -> Path:
        """Seed minimum inputs so run_tasks main() reaches the resolution
        post-parse and then either succeeds (empty tasks) or exits cleanly.
        """
        ctx = ws / "context.yaml"
        ctx.write_text(
            "campanha_slug: trace-test\n"
            "pipeline_version: '1.0'\n"
            "copy_bank_ref: copy_bank.yaml\n"
            "design_bank_ref: design_bank.yaml\n"
            "criativos: []\n",
            encoding="utf-8",
        )
        (ws / "copy_bank.yaml").write_text(
            "version: 1\nentries: []\n", encoding="utf-8"
        )
        (ws / "design_bank.yaml").write_text(
            "version: 1\nentries: []\n", encoding="utf-8"
        )
        # tasks.md (empty) — parse_tasks_md needs this file to exist.
        (ws / "tasks.md").write_text(
            "# Tasks\n\n(empty)\n", encoding="utf-8"
        )
        config = ws / "external_guard_config.json"
        config.write_text(json.dumps({
            "target_total_usd": "5.00",
            "providers": {
                "mock": {
                    "rate_usd_per_unit": "0.01",
                    "rate_limit_qps": 10,
                    "circuit_breaker_threshold": 5,
                    "circuit_breaker_reset_seconds": 30,
                }
            }
        }), encoding="utf-8")
        return config

    def test_default_trace_id_derives_from_trace_id_root(
        self, tmp_path: Path, monkeypatch
    ):
        from scripts import run_tasks as rt

        ws = _bootstrap_ws(tmp_path)
        config = self._seed_run_tasks_inputs(ws)
        root = _trace_root(ws)

        # Spy on resolve_default — the run_tasks main may exit before emitting
        # any log_event when tasks.md is empty/malformed, so we verify the
        # resolution path itself rather than downstream events.
        captured: dict[str, str] = {}
        original = getattr(rt, "resolve_default", None)
        if original is None:
            pytest.fail(
                "run_tasks.resolve_default is not importable yet (GREEN missing)"
            )

        def _spy(workspace, phase):
            v = original(workspace, phase)
            captured["value"] = v
            captured["phase"] = phase
            return v

        monkeypatch.setattr(rt, "resolve_default", _spy)
        monkeypatch.setattr(sys, "argv", [
            "run_tasks.py",
            "--workspace", str(ws),
            "--config", str(config),
            "--provider", "mock",
        ])
        rt.main()

        assert captured.get("phase") == "generate"
        assert captured.get("value") == f"{root}-generate"

    def test_explicit_trace_id_overrides_default(
        self, tmp_path: Path, monkeypatch
    ):
        from scripts import run_tasks as rt

        ws = _bootstrap_ws(tmp_path)
        config = self._seed_run_tasks_inputs(ws)

        # When --trace-id is explicit, resolve_default must NOT be called.
        called = {"flag": False}
        original = getattr(rt, "resolve_default", None)
        if original is None:
            pytest.fail(
                "run_tasks.resolve_default is not importable yet (GREEN missing)"
            )

        def _spy(workspace, phase):
            called["flag"] = True
            return original(workspace, phase)

        monkeypatch.setattr(rt, "resolve_default", _spy)
        monkeypatch.setattr(sys, "argv", [
            "run_tasks.py",
            "--workspace", str(ws),
            "--config", str(config),
            "--provider", "mock",
            "--trace-id", "custom-trace",
        ])
        rt.main()

        assert called["flag"] is False, (
            "resolve_default must NOT be called when --trace-id is explicit"
        )

    def test_corrupt_pipeline_state_emits_fallback_event(
        self, tmp_path: Path, monkeypatch
    ):
        from scripts import run_tasks as rt

        ws = _bootstrap_ws(tmp_path)
        config = self._seed_run_tasks_inputs(ws)
        _corrupt_pipeline_state(ws)

        monkeypatch.setattr(sys, "argv", [
            "run_tasks.py",
            "--workspace", str(ws),
            "--config", str(config),
            "--provider", "mock",
        ])
        rt.main()

        events = read_jsonl_events(ws)
        fallback = [e for e in events
                    if e.get("event") == "trace_id_default_fallback"
                    and e.get("trace_id") == "gerar-orchestrator"]
        assert fallback, (
            f"expected trace_id_default_fallback w/ gerar-orchestrator; "
            f"got events={[e.get('event') for e in events]}"
        )


# ---------------------------------------------------------------------------
# validate_image.py — single-image CLI; resolution gated on --workspace.
# ---------------------------------------------------------------------------


class TestValidateImageTraceIdDefault:
    """validate_image.py gains optional ``--workspace`` and ``--trace-id``.
    When ``--workspace`` is passed and ``--trace-id`` is not, resolve to
    ``<trace_id_root>-validate``. When ``--workspace`` is None, skip
    resolution entirely (preserves single-image CLI mode)."""

    def _make_dummy_png(self, ws: Path) -> Path:
        """Make a 1x1 PNG so validate_image doesn't crash on missing image."""
        try:
            from PIL import Image
        except ImportError:
            pytest.skip("PIL/Pillow not available")
        out = ws / "dummy.png"
        Image.new("RGB", (1, 1), color=(255, 255, 255)).save(out)
        return out

    def test_default_trace_id_derives_when_workspace_passed(
        self, tmp_path: Path, monkeypatch
    ):
        from scripts import validate_image as vi

        ws = _bootstrap_ws(tmp_path)
        root = _trace_root(ws)
        png = self._make_dummy_png(ws)

        # Capture resolved trace_id by spying on resolve_default.
        captured: dict[str, str] = {}
        original = getattr(vi, "resolve_default", None)
        if original is None:
            pytest.fail(
                "validate_image.resolve_default not importable yet "
                "(GREEN wiring missing)"
            )

        def _spy(workspace, phase):
            v = original(workspace, phase)
            captured["value"] = v
            captured["phase"] = phase
            return v

        monkeypatch.setattr(vi, "resolve_default", _spy)
        monkeypatch.setattr(sys, "argv", [
            "validate_image.py",
            "--image", str(png),
            "--expected-pixels", "1x1",
            "--workspace", str(ws),
        ])
        vi.main()

        assert captured.get("phase") == "validate"
        assert captured.get("value") == f"{root}-validate"

    def test_no_workspace_skips_resolution(
        self, tmp_path: Path, monkeypatch
    ):
        """When --workspace is omitted, resolve_default must NOT be called."""
        from scripts import validate_image as vi

        ws = _bootstrap_ws(tmp_path)
        png = self._make_dummy_png(ws)

        called = {"flag": False}
        original = getattr(vi, "resolve_default", None)
        if original is None:
            pytest.fail(
                "validate_image.resolve_default not importable yet "
                "(GREEN wiring missing)"
            )

        def _spy(workspace, phase):
            called["flag"] = True
            return original(workspace, phase)

        monkeypatch.setattr(vi, "resolve_default", _spy)
        monkeypatch.setattr(sys, "argv", [
            "validate_image.py",
            "--image", str(png),
            "--expected-pixels", "1x1",
        ])
        vi.main()

        assert called["flag"] is False, (
            "resolve_default must NOT fire when --workspace is not passed"
        )


# ---------------------------------------------------------------------------
# validate_banks.py
# ---------------------------------------------------------------------------


class TestValidateBanksTraceIdDefault:
    """validate_banks.py: ``DEFAULT_TRACE_ID`` literal replaced with
    ``resolve_default(ws, 'validar')``. Existing argparse already had
    ``default=None`` (Phase 8.2-02). Legacy literal: ``validar-orchestrator``.
    """

    def test_default_trace_id_derives_from_trace_id_root(self, tmp_path: Path):
        from scripts import validate_banks as vb

        ws = _bootstrap_ws(tmp_path)
        root = _trace_root(ws)
        # No context.md / banks → schema layer fails → exit 3 (FAIL).
        # We only care about phase_4_validate's emission carrying the
        # derived trace_id.
        rc = vb.run_validate_banks(ws)
        assert rc in (vb.EXIT_FAIL, vb.EXIT_OK)

        # phase_4_validate transition emits via foundation log_event when
        # mutation fails — but the SUB-validators are invoked with the
        # derived trace_id as a prefix. We assert the ws's phase_4_validate
        # status mutation carried the derived trace_id by checking the
        # _mutate_phase_4_validate path: it emits to phase=foundation only
        # on FAILURE. The reliable assertion is on the resolve_default
        # interception.
        events = read_jsonl_events(ws)
        all_traces = {e.get("trace_id") for e in events}
        expected = f"{root}-validar"
        # The fallback-event path emits exactly when fallback hits — when
        # the bootstrapped state IS readable, no fallback event. Instead,
        # verify the underlying validar layer carries the derived prefix.
        # Sub-validator invocations use `f"{trace}-copy"` and `f"{trace}-design"`
        # as their trace ids, so we should see one of those:
        assert any(
            isinstance(t, str) and t.startswith(f"{expected}-")
            for t in all_traces
            if t is not None
        ) or expected in all_traces, (
            f"expected derived trace prefix {expected!r} in events; "
            f"got {sorted(t for t in all_traces if t)}"
        )

    def test_explicit_trace_id_overrides_default(self, tmp_path: Path):
        from scripts import validate_banks as vb

        ws = _bootstrap_ws(tmp_path)
        rc = vb.run_validate_banks(ws, trace_id="custom-trace")
        assert rc in (vb.EXIT_FAIL, vb.EXIT_OK)

        events = read_jsonl_events(ws)
        all_traces = {e.get("trace_id") for e in events}
        # Sub-validators invoked with custom-trace-copy / custom-trace-design.
        root = _trace_root(ws)
        derived = f"{root}-validar"
        assert any(
            isinstance(t, str) and t.startswith("custom-trace")
            for t in all_traces if t is not None
        )
        assert not any(
            isinstance(t, str) and (t == derived or t.startswith(f"{derived}-"))
            for t in all_traces if t is not None
        ), (
            f"derived default leaked: {sorted(t for t in all_traces if t)}"
        )

    def test_corrupt_pipeline_state_emits_fallback_event(self, tmp_path: Path):
        from scripts import validate_banks as vb

        ws = _bootstrap_ws(tmp_path)
        _corrupt_pipeline_state(ws)
        rc = vb.run_validate_banks(ws)
        # rc may be EXIT_RUNTIME because PipelineState.transaction will
        # also fail to read the state — that's fine for this assertion.
        assert rc in (vb.EXIT_FAIL, vb.EXIT_OK, vb.EXIT_RUNTIME)

        events = read_jsonl_events(ws)
        fallback = [e for e in events
                    if e.get("event") == "trace_id_default_fallback"
                    and e.get("trace_id") == "validar-orchestrator"]
        assert fallback, (
            f"expected trace_id_default_fallback w/ validar-orchestrator; "
            f"got events={[e.get('event') for e in events]}"
        )


# ---------------------------------------------------------------------------
# iniciar.py
# ---------------------------------------------------------------------------


class TestIniciarTraceIdDefault:
    """``--trace-id`` defaults to ``<trace_id_root>-iniciar``. Legacy literal
    is ``iniciar-orchestrator``. iniciar requires phase_1_research=completed
    so we bootstrap + flip phase_1 first.
    """

    def _bootstrap_research_completed_ws(self, tmp_path: Path) -> Path:
        from lib.pipeline_state import PipelineState
        from lib.workspace import bootstrap

        ws = bootstrap(tmp_path, "trace-test", day="2026-05-07")
        with PipelineState.transaction(ws, holder_label="test-bootstrap") as txn:
            phases = txn.data.setdefault("phases", {})
            p = phases.setdefault("phase_1_research", {"status": "pending"})
            p["status"] = "completed"
            p.setdefault("started", "2026-05-07T00:00:00Z")
            p["ended"] = "2026-05-07T00:00:00Z"
        return ws

    def _common_iniciar_argv(self, ws: Path) -> list[str]:
        return [
            "--workspace", str(ws),
            "--slug", "trace-test",
            "--funnel", "bofu",
            "--persona", "ana-55",
            "--oferta", "trial",
            "--placements", "ig-feed-square",
            "--hooks", "dor",
            "--frameworks", "AIDA",
            "--formatos", "F121",
            "--big-idea", "Energia que volta com pesquisa direta",
            "--severidade", "warn",
        ]

    def test_default_trace_id_derives_from_trace_id_root(self, tmp_path: Path):
        from scripts import iniciar as ini

        ws = self._bootstrap_research_completed_ws(tmp_path)
        root = _trace_root(ws)

        ini.main(self._common_iniciar_argv(ws))

        events = [e for e in read_jsonl_events(ws)
                  if e.get("phase") == "foundation"]
        expected = f"{root}-iniciar"
        assert any(e.get("trace_id") == expected for e in events), (
            f"expected trace_id={expected!r} in foundation events; "
            f"got {sorted({e.get('trace_id') for e in events})}"
        )

    def test_explicit_trace_id_overrides_default(self, tmp_path: Path):
        from scripts import iniciar as ini

        ws = self._bootstrap_research_completed_ws(tmp_path)
        ini.main(self._common_iniciar_argv(ws) + ["--trace-id", "custom-trace"])

        events = [e for e in read_jsonl_events(ws)
                  if e.get("phase") == "foundation"]
        assert any(e.get("trace_id") == "custom-trace" for e in events)
        root = _trace_root(ws)
        derived = f"{root}-iniciar"
        assert not any(e.get("trace_id") == derived for e in events)

    def test_corrupt_pipeline_state_emits_fallback_event(self, tmp_path: Path):
        from scripts import iniciar as ini

        ws = self._bootstrap_research_completed_ws(tmp_path)
        # Corrupt AFTER setup — iniciar's preflight reads phase_1_research,
        # which will now fail; main returns EXIT_MISSING. The trace_id
        # resolution still happens at parse time though, BEFORE preflight.
        _corrupt_pipeline_state(ws)
        ini.main(self._common_iniciar_argv(ws))

        events = read_jsonl_events(ws)
        fallback = [e for e in events
                    if e.get("event") == "trace_id_default_fallback"
                    and e.get("trace_id") == "iniciar-orchestrator"]
        assert fallback, (
            f"expected trace_id_default_fallback w/ iniciar-orchestrator; "
            f"got events={[e.get('event') for e in events]}"
        )
