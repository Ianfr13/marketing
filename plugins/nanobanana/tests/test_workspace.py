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
