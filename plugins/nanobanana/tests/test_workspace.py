# tests/test_workspace.py
import os
from pathlib import Path

import pytest


def test_context_hash_is_stable(tmp_path: Path):
    from lib.workspace import context_hash
    ctx = tmp_path / "context.md"
    ctx.write_text(
        "---\ncampanha:\n  nome: x\n  hash: ignored\n---\n\nbody\n"
    )
    h1 = context_hash(ctx)
    # mutate hash field — should not affect computation
    ctx.write_text(
        "---\ncampanha:\n  nome: x\n  hash: stillignored\n---\n\nbody changes\n"
    )
    # body doesn't matter — hash is over frontmatter only
    h2 = context_hash(ctx)
    assert h1 == h2


def test_bootstrap_creates_directory_tree(tmp_path: Path):
    from lib.workspace import bootstrap
    ws = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    expected = ["pipeline_state.json", ".log", "research", "copy_bank", "design_bank", "prompts", "output"]
    for name in expected:
        assert (ws / name).exists(), f"missing {name}"


def test_bootstrap_idempotent(tmp_path: Path):
    from lib.workspace import bootstrap
    ws1 = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    ws2 = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    assert ws1 == ws2


def test_bootstrap_rejects_invalid_slug(tmp_path: Path):
    from lib.workspace import bootstrap
    from lib.errors import ConventionViolation
    with pytest.raises(ConventionViolation):
        bootstrap(tmp_path, "BadSlug", day="2026-04-25")


def test_bootstrap_state_has_valid_checksum(tmp_path: Path):
    from lib.workspace import bootstrap
    from lib.pipeline_state import PipelineState
    ws = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    state = PipelineState.read(ws)  # read validates checksum
    assert state.data["campanha_slug"] == "creatina-douravita"
    assert state.data["context_hash"] is None
    assert all(state.data["phases"][p]["status"] == "pending" for p in state.data["phases"])


def test_bootstrap_rejects_corrupted_existing_state(tmp_path):
    from lib.workspace import bootstrap
    from lib.errors import PipelineStateCorrupted
    ws = bootstrap(tmp_path, "creatina-douravita")
    # Corrupt the checksum
    state_path = ws / "pipeline_state.json"
    raw = state_path.read_text()
    corrupted = raw.replace('"_checksum_sha256":', '"_checksum_sha256_X":', 1)
    state_path.write_text(corrupted)

    with pytest.raises(PipelineStateCorrupted):
        bootstrap(tmp_path, "creatina-douravita")


def test_bootstrap_emits_event_via_logger(tmp_path):
    from lib.workspace import bootstrap
    from lib.logger import tail
    ws = bootstrap(tmp_path, "creatina-douravita")
    rows = tail(ws, phase="foundation")
    bootstrap_events = [r for r in rows if r.get("event") == "workspace.bootstrap"]
    assert len(bootstrap_events) == 1
    e = bootstrap_events[0]
    assert e["campanha_slug"] == "creatina-douravita"
    assert "seq" in e          # logger always sets seq
    assert "phase" in e and e["phase"] == "foundation"


def test_bootstrap_warns_on_same_slug_different_day(tmp_path):
    from lib.workspace import bootstrap
    from lib.logger import tail
    ws_a = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    # Different day, same slug
    ws_b = bootstrap(tmp_path, "creatina-douravita", day="2026-04-26")
    assert ws_a != ws_b
    rows = tail(ws_b, phase="foundation")
    dup_events = [r for r in rows if r.get("event") == "workspace.bootstrap.duplicate_slug"]
    assert len(dup_events) == 1
    assert dup_events[0]["existing_day"] == "2026-04-25"


def test_bootstrap_strict_mode_raises_on_duplicate_slug(tmp_path):
    from lib.workspace import bootstrap
    from lib.errors import ConventionViolation
    bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    with pytest.raises(ConventionViolation):
        bootstrap(tmp_path, "creatina-douravita", day="2026-04-26", strict=True)


def test_cli_bootstrap(tmp_path: Path):
    import subprocess, sys
    cli = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "lib" / "workspace.py"
    res = subprocess.run([
        sys.executable, str(cli), "bootstrap",
        "--workspace-root", str(tmp_path),
        "--slug", "creatina-douravita",
        "--day", "2026-04-25",
    ], capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    assert (tmp_path / "2026-04-25" / "creatina-douravita" / "pipeline_state.json").exists()
