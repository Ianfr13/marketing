import sys
from decimal import Decimal
from pathlib import Path
import shutil

import pytest
import yaml


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FIX = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(SKILLS))

from lib.image_provider import MockImageProvider
from lib.tasks_md import parse_tasks_md, TaskStatus
from lib.workspace import bootstrap


def _seed_workspace(tmp_path: Path) -> Path:
    """Set up workspace with: bootstrap → fixtures → build_prompts → build_tasks."""
    ws = bootstrap(tmp_path, "creatina-douravita")
    for f in ("context.minimal.yaml", "copy_bank.minimal.yaml", "design_bank.minimal.yaml"):
        shutil.copy(FIX / f, ws / f.replace(".minimal", ""))
    # Phase 8.7-02: prompt_builder needs briefing.json to substitute PRODUCT_NAME etc.
    shutil.copy(FIX / "briefing.minimal.json", ws / "briefing.json")
    ctx_text = (ws / "context.yaml").read_text()
    ctx_text = ctx_text.replace("copy_bank.minimal.yaml", "copy_bank.yaml")
    ctx_text = ctx_text.replace("design_bank.minimal.yaml", "design_bank.yaml")
    (ws / "context.yaml").write_text(ctx_text)
    # Run build_prompts and build_tasks via subprocess so they actually populate ws
    import subprocess
    bp = SKILLS / "scripts" / "build_prompts.py"
    bt = SKILLS / "scripts" / "build_tasks.py"
    for cli in (bp, bt):
        r = subprocess.run([sys.executable, str(cli),
                            "--context", str(ws / "context.yaml"),
                            "--workspace", str(ws)],
                           capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
    return ws


def test_run_tasks_executes_pending_generate_tasks_with_mock_provider(tmp_path: Path):
    from scripts.run_tasks import run_tasks  # in-process import for injection
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1},
        "alerta_humano_em_pct": 80,
    }
    provider = MockImageProvider(cost_per_call=Decimal("0.0100"))

    summary = run_tasks(workspace=ws, provider=provider, config=config, provider_name="mock")
    assert summary["generated"] == 2  # F121-v1 and F122-v1
    assert summary["failed"] == 0
    # PNGs on disk
    assert (ws / "output" / "F121-v1.png").exists()
    assert (ws / "output" / "F122-v1.png").exists()
    # tasks.md updated to [x]
    tasks = parse_tasks_md((ws / "tasks.md").read_text())
    gen_tasks = [t for t in tasks if t.kind == "generate"]
    assert all(t.status == TaskStatus.DONE for t in gen_tasks)


def test_run_tasks_is_resumable(tmp_path: Path):
    """Running twice: second invocation finds zero pending generate tasks."""
    from scripts.run_tasks import run_tasks
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    provider = MockImageProvider()
    run_tasks(workspace=ws, provider=provider, config=config, provider_name="mock")
    second = MockImageProvider()
    summary = run_tasks(workspace=ws, provider=second, config=config, provider_name="mock")
    assert summary["generated"] == 0
    assert second.call_count == 0


def test_run_tasks_retries_on_provider_failure(tmp_path: Path):
    from scripts.run_tasks import run_tasks
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
        "circuit_breaker": {"failures": 100, "window_sec": 60, "open_for_sec": 300},
    }

    class FlakyProvider:
        def __init__(self):
            self.calls = 0
        def generate(self, *, prompt, aspect_ratio, output, reference_images=None):
            self.calls += 1
            from lib.image_provider import MockImageProvider, GenerationResult
            if self.calls == 1:
                raise RuntimeError("transient")
            # Succeed on retry
            mp = MockImageProvider()
            return mp.generate(prompt=prompt, aspect_ratio=aspect_ratio, output=output)

    provider = FlakyProvider()
    summary = run_tasks(workspace=ws, provider=provider, config=config,
                        provider_name="mock", max_retries=2)
    assert summary["generated"] == 2
    assert summary["failed"] == 0
    assert provider.calls >= 3  # 1 fail + retry on F121, 1 success on F122 (or both retried)


def test_run_tasks_marks_failed_after_max_retries_exceeded(tmp_path: Path):
    from scripts.run_tasks import run_tasks
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
        "circuit_breaker": {"failures": 100, "window_sec": 60, "open_for_sec": 300},
    }

    class AlwaysFailsProvider:
        def generate(self, *, prompt, aspect_ratio, output, reference_images=None):
            raise RuntimeError("permanent")

    summary = run_tasks(workspace=ws, provider=AlwaysFailsProvider(), config=config,
                        provider_name="mock", max_retries=2)
    assert summary["generated"] == 0
    assert summary["failed"] == 2
    from lib.tasks_md import parse_tasks_md, TaskStatus
    tasks = parse_tasks_md((ws / "tasks.md").read_text())
    failed = [t for t in tasks if t.kind == "generate" and t.status == TaskStatus.FAILED]
    assert len(failed) == 2
    assert all("permanent" in (t.error or "") for t in failed)


def test_run_tasks_stops_on_circuit_breaker_open(tmp_path: Path):
    from scripts.run_tasks import run_tasks
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
        "circuit_breaker": {"failures": 1, "window_sec": 60, "open_for_sec": 300},
    }

    class AlwaysFailsProvider:
        def generate(self, *, prompt, aspect_ratio, output, reference_images=None):
            raise RuntimeError("boom")

    # First invocation: 1 failure → breaker opens → second task aborted
    summary = run_tasks(workspace=ws, provider=AlwaysFailsProvider(), config=config,
                        provider_name="mock", max_retries=0)
    # Expect: 1 failed (first task), 1 skipped-due-to-breaker (second task remains pending)
    assert summary["generated"] == 0
    assert summary["failed"] == 1
    assert summary.get("breaker_aborted", 0) == 1
    # Second task in tasks.md must still be [ ] pending (not [!]) so resumable
    from lib.tasks_md import parse_tasks_md, TaskStatus
    tasks = parse_tasks_md((ws / "tasks.md").read_text())
    gen_tasks = [t for t in tasks if t.kind == "generate"]
    pending_count = sum(1 for t in gen_tasks if t.status == TaskStatus.PENDING)
    assert pending_count == 1


def test_run_tasks_executes_validate_after_generate(tmp_path: Path, monkeypatch):
    from scripts.run_tasks import run_tasks
    from lib.image_provider import MockImageProvider
    # Avoid loading easyocr (heavy first-call cost)
    import scripts.validate_image as vi
    monkeypatch.setattr(vi, "_ocr_text", lambda p: "")
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    summary = run_tasks(workspace=ws, provider=MockImageProvider(), config=config,
                        provider_name="mock", validate=True)
    assert summary["generated"] == 2
    # Mock provider writes a 1x1 PNG, so AR check FAILS for both
    assert summary["validated_failed"] == 2
    from lib.tasks_md import parse_tasks_md, TaskStatus
    tasks = parse_tasks_md((ws / "tasks.md").read_text())
    val_tasks = [t for t in tasks if t.kind == "validate"]
    assert all(t.status == TaskStatus.FAILED for t in val_tasks)
    # 08.2-01: canonical prefix "AR EXPLICIT:" replaced legacy "dimensions mismatch:"
    assert all("AR EXPLICIT:" in (t.error or "") for t in val_tasks)


def test_run_tasks_atomic_write_leaves_no_tmp_files(tmp_path: Path):
    from scripts.run_tasks import run_tasks
    from lib.image_provider import MockImageProvider
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    run_tasks(workspace=ws, provider=MockImageProvider(), config=config,
              provider_name="mock")
    siblings = sorted(p.name for p in ws.iterdir() if p.name.startswith(".tasks.md"))
    assert siblings == [], f"orphan tmp files: {siblings}"


def test_run_tasks_skips_generate_when_output_already_exists(tmp_path: Path):
    """If the output PNG already exists, run_tasks must not re-call the provider."""
    from scripts.run_tasks import run_tasks
    from lib.image_provider import MockImageProvider, _write_minimal_png
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    out_dir = ws / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    _write_minimal_png(out_dir / "F121-v1.png")
    _write_minimal_png(out_dir / "F122-v1.png")

    provider = MockImageProvider()
    summary = run_tasks(workspace=ws, provider=provider, config=config,
                        provider_name="mock")
    assert provider.call_count == 0
    from lib.tasks_md import parse_tasks_md, TaskStatus
    tasks = parse_tasks_md((ws / "tasks.md").read_text())
    gen_done = [t for t in tasks if t.kind == "generate" and t.status == TaskStatus.DONE]
    assert len(gen_done) == 2
    assert summary.get("generated_skipped_already_exists", 0) == 2


def test_run_tasks_breaker_mid_retry_leaves_task_pending(tmp_path: Path):
    """Breaker opens DURING a retry loop — that task stays PENDING for resume."""
    from scripts.run_tasks import run_tasks
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
        "circuit_breaker": {"failures": 2, "window_sec": 60, "open_for_sec": 300},
    }

    class FailsAlwaysProvider:
        def generate(self, *, prompt, aspect_ratio, output, reference_images=None):
            raise RuntimeError("transient fail")

    summary = run_tasks(workspace=ws, provider=FailsAlwaysProvider(), config=config,
                        provider_name="mock", max_retries=3)
    from lib.tasks_md import parse_tasks_md, TaskStatus
    tasks = parse_tasks_md((ws / "tasks.md").read_text())
    gen_tasks = [t for t in tasks if t.kind == "generate"]
    pending = [t for t in gen_tasks if t.status == TaskStatus.PENDING]
    failed = [t for t in gen_tasks if t.status == TaskStatus.FAILED]
    assert len(pending) == 2, f"expected 2 PENDING, got pending={pending} failed={failed}"


def test_run_tasks_missing_config_returns_exit_2(tmp_path: Path):
    import subprocess
    SKILLS_LOCAL = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
    cli = SKILLS_LOCAL / "scripts" / "run_tasks.py"
    res = subprocess.run(
        [sys.executable, str(cli),
         "--workspace", str(tmp_path),
         "--config", str(tmp_path / "missing.json")],
        capture_output=True, text=True,
    )
    assert res.returncode == 2
    output = res.stderr + res.stdout
    assert "not found" in output.lower() or "no such" in output.lower()
    assert "Traceback" not in output


def test_run_tasks_malformed_config_returns_exit_2(tmp_path: Path):
    import subprocess
    (tmp_path / "config.json").write_text("{not valid json")
    SKILLS_LOCAL = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
    cli = SKILLS_LOCAL / "scripts" / "run_tasks.py"
    res = subprocess.run(
        [sys.executable, str(cli),
         "--workspace", str(tmp_path),
         "--config", str(tmp_path / "config.json")],
        capture_output=True, text=True,
    )
    assert res.returncode == 2
    assert "Traceback" not in (res.stderr + res.stdout)


def test_run_tasks_summary_includes_all_counters(tmp_path: Path):
    """Summary must surface all 7 counters."""
    from scripts.run_tasks import run_tasks
    from lib.image_provider import MockImageProvider
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    summary = run_tasks(workspace=ws, provider=MockImageProvider(), config=config,
                        provider_name="mock", validate=False)
    assert "generated" in summary
    assert "failed" in summary
    assert "skipped" in summary
    assert "breaker_aborted" in summary
    assert "validated" in summary
    assert "validated_failed" in summary
    assert "generated_skipped_already_exists" in summary


def test_run_tasks_rejects_criativo_id_with_path_traversal_in_tasks_md(tmp_path: Path):
    """Even if tasks.md is hand-edited to inject a bad id, runtime guards catch it."""
    from scripts.run_tasks import run_tasks
    from lib.image_provider import MockImageProvider
    ws = _seed_workspace(tmp_path)
    # Hand-craft tasks.md with a malicious id (bypasses schema since tasks.md
    # is not schema-validated)
    (ws / "tasks.md").write_text(
        "- [ ] generate:../../escape\n"
        "- [ ] validate:../../escape\n"
    )
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    summary = run_tasks(workspace=ws, provider=MockImageProvider(), config=config,
                        provider_name="mock", validate=True)
    # Generate task should be FAILED with traversal error; provider never called.
    from lib.tasks_md import parse_tasks_md, TaskStatus
    tasks = parse_tasks_md((ws / "tasks.md").read_text())
    bad = [t for t in tasks if t.criativo_id == "../../escape"]
    assert len(bad) == 2
    assert all(t.status == TaskStatus.FAILED for t in bad)
    assert all("invalid" in (t.error or "").lower() or "outside" in (t.error or "").lower()
                for t in bad)
    assert not (tmp_path.parent / "escape.png").exists()
    assert not (tmp_path.parent.parent / "escape.png").exists()


def test_run_tasks_refuses_to_skip_truncated_png(tmp_path: Path):
    """A truncated/empty PNG must not be treated as a successful prior generation."""
    from scripts.run_tasks import run_tasks
    from lib.image_provider import MockImageProvider
    ws = _seed_workspace(tmp_path)
    out_dir = ws / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    # Truncated: only 10 bytes, even though magic bytes are present.
    (out_dir / "F121-v1.png").write_bytes(b"\x89PNG\r\n\x1a\n\x00\x00")
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    provider = MockImageProvider()
    summary = run_tasks(workspace=ws, provider=provider, config=config,
                        provider_name="mock")
    # Provider must NOT have been called — but task must be FAILED, not skipped.
    assert provider.call_count == 1, "provider called for non-truncated F122 only"
    from lib.tasks_md import parse_tasks_md, TaskStatus
    tasks = parse_tasks_md((ws / "tasks.md").read_text())
    f121 = next(t for t in tasks if t.criativo_id == "F121-v1" and t.kind == "generate")
    assert f121.status == TaskStatus.FAILED
    assert "complete PNG" in (f121.error or "")
    # No double-skip credit.
    assert summary["generated_skipped_already_exists"] == 0
    assert summary["failed"] == 1


def test_run_tasks_refuses_to_skip_zero_byte_png(tmp_path: Path):
    from scripts.run_tasks import run_tasks
    from lib.image_provider import MockImageProvider
    ws = _seed_workspace(tmp_path)
    out_dir = ws / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "F121-v1.png").write_bytes(b"")  # zero-byte
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    provider = MockImageProvider()
    summary = run_tasks(workspace=ws, provider=provider, config=config,
                        provider_name="mock")
    from lib.tasks_md import parse_tasks_md, TaskStatus
    tasks = parse_tasks_md((ws / "tasks.md").read_text())
    f121 = next(t for t in tasks if t.criativo_id == "F121-v1" and t.kind == "generate")
    assert f121.status == TaskStatus.FAILED
    assert summary["failed"] == 1


def test_run_tasks_refuses_concurrent_invocation_on_same_workspace(tmp_path: Path):
    """A second run_tasks on a busy workspace must fail fast — never double-charge."""
    from scripts.run_tasks import run_tasks
    from lib.locks import workspace_lock, WorkspaceBusyError
    from lib.image_provider import MockImageProvider
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    # Hold the lock externally to simulate a concurrent run.
    with workspace_lock(ws):
        with pytest.raises(WorkspaceBusyError):
            run_tasks(workspace=ws, provider=MockImageProvider(), config=config,
                      provider_name="mock")


def test_run_tasks_cli_returns_exit_3_on_breaker_aborted(tmp_path: Path):
    """Subprocess test: exit code 3 when breaker_aborted > 0 (precedence over 1)."""
    import subprocess as sp
    import json as _json
    SKILLS_LOCAL = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
    cli = SKILLS_LOCAL / "scripts" / "run_tasks.py"
    ws = _seed_workspace(tmp_path)
    cfg_path = tmp_path / "config.json"
    cfg_path.write_text(_json.dumps({
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
        "circuit_breaker": {"failures": 1, "window_sec": 60, "open_for_sec": 300},
    }))
    # Pre-trip the breaker by writing a persisted-open state on disk so the
    # very first generate task hits CircuitBreakerOpen at rate_limit_sync.
    import time
    from datetime import datetime, timezone
    (ws / ".lock").mkdir(parents=True, exist_ok=True)
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (ws / ".lock" / "breaker_state.json").write_text(_json.dumps({
        "mock": {"failures": [], "opened_at": time.time(), "opened_at_iso": now_iso},
    }))
    res = sp.run(
        [sys.executable, str(cli),
         "--workspace", str(ws), "--config", str(cfg_path),
         "--provider", "mock"],
        capture_output=True, text=True,
    )
    assert res.returncode == 3, f"expected 3, got {res.returncode}; out={res.stdout!r} err={res.stderr!r}"
    assert "breaker_aborted=" in (res.stdout + res.stderr)


def test_run_tasks_breaker_preserves_provider_error_message(tmp_path: Path, capsys):
    """When breaker fires after a real provider error, the original error is logged."""
    from scripts.run_tasks import run_tasks
    ws = _seed_workspace(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
        "circuit_breaker": {"failures": 1, "window_sec": 60, "open_for_sec": 300},
    }

    class FailsAlwaysProvider:
        def generate(self, *, prompt, aspect_ratio, output, reference_images=None):
            raise RuntimeError("API down: borked widgets")

    run_tasks(workspace=ws, provider=FailsAlwaysProvider(), config=config,
              provider_name="mock", max_retries=3)
    err = capsys.readouterr().err
    # The original error message must surface in stderr even though task stays PENDING.
    assert "borked widgets" in err


def test_run_tasks_rejects_symlinked_context_yaml_outside_workspace(tmp_path: Path):
    """A symlinked context.yaml pointing outside the workspace must be refused.

    Else: `ctx_root` would shift to the symlink target and let bank refs
    resolve to attacker-chosen files outside the workspace.
    """
    from scripts.run_tasks import run_tasks
    from lib.image_provider import MockImageProvider
    ws = _seed_workspace(tmp_path)
    # Move the real context.yaml outside, replace with symlink pointing there.
    real_ctx = tmp_path / "elsewhere" / "context.yaml"
    real_ctx.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(ws / "context.yaml"), str(real_ctx))
    (ws / "context.yaml").symlink_to(real_ctx)

    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    with pytest.raises(ValueError, match="context.yaml"):
        run_tasks(workspace=ws, provider=MockImageProvider(), config=config,
                  provider_name="mock")


def test_run_tasks_generate_only_works_when_banks_missing(tmp_path: Path):
    """Generate-only resume must NOT require copy/design banks (lazy load)."""
    from scripts.run_tasks import run_tasks
    from lib.image_provider import MockImageProvider
    ws = _seed_workspace(tmp_path)
    # Delete banks AFTER prompts are built — simulate cleanup before resume.
    (ws / "copy_bank.yaml").unlink()
    (ws / "design_bank.yaml").unlink()

    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    summary = run_tasks(workspace=ws, provider=MockImageProvider(), config=config,
                        provider_name="mock", validate=False)
    assert summary["generated"] == 2


def test_run_tasks_refuses_symlinked_output_png(tmp_path: Path):
    """A symlink F121.png → F122.png must not credit F121 as complete."""
    from scripts.run_tasks import run_tasks
    from lib.image_provider import MockImageProvider, _write_minimal_png
    ws = _seed_workspace(tmp_path)
    out_dir = ws / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    _write_minimal_png(out_dir / "F122-v1.png")
    (out_dir / "F121-v1.png").symlink_to(out_dir / "F122-v1.png")

    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    provider = MockImageProvider()
    summary = run_tasks(workspace=ws, provider=provider, config=config,
                        provider_name="mock")
    # F121 (symlink) must be FAILED — not credited as DONE.
    from lib.tasks_md import parse_tasks_md, TaskStatus
    tasks = parse_tasks_md((ws / "tasks.md").read_text())
    f121 = next(t for t in tasks if t.criativo_id == "F121-v1" and t.kind == "generate")
    assert f121.status == TaskStatus.FAILED, f"symlink should not be credited; got {f121.status}"
    assert summary["failed"] >= 1
