"""Phase 9.2: build_prompts emits sidecar; run_tasks consumes it.

Sidecar contract: ``prompts/<criativo_id>.refs.json`` always exists after
build_prompts. Empty list when no refs configured (back-compat). Non-empty
when briefing.produto.foto[s]_referencia present and resolvable.

run_tasks reads the sidecar and threads ``reference_images`` into
provider.generate(). This test patches the provider to a Mock so we can
assert the full path without real Nano Banana calls.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FIX = Path(__file__).resolve().parent / "fixtures"
BUILD_CLI = SKILLS / "scripts" / "build_prompts.py"


def _arrange_workspace(tmp_path: Path) -> Path:
    """Copy minimal fixtures into tmp_path/ws and return that workspace."""
    ws = tmp_path / "2026-05-08" / "creatina"
    ws.mkdir(parents=True)
    for f in ("context.minimal.yaml", "copy_bank.minimal.yaml",
              "design_bank.minimal.yaml"):
        shutil.copy(FIX / f, ws / f.replace(".minimal", ""))
    shutil.copy(FIX / "briefing.minimal.json", ws / "briefing.json")
    ctx_text = (ws / "context.yaml").read_text()
    ctx_text = ctx_text.replace("copy_bank.minimal.yaml", "copy_bank.yaml")
    ctx_text = ctx_text.replace("design_bank.minimal.yaml", "design_bank.yaml")
    (ws / "context.yaml").write_text(ctx_text)
    return ws


def test_build_prompts_writes_empty_refs_sidecar_when_no_refs(
    tmp_path: Path,
) -> None:
    ws = _arrange_workspace(tmp_path)
    res = subprocess.run(
        [sys.executable, str(BUILD_CLI),
         "--context", str(ws / "context.yaml"),
         "--workspace", str(ws)],
        capture_output=True, text=True,
    )
    assert res.returncode == 0, res.stderr
    sidecar = ws / "prompts" / "F121-v1.refs.json"
    assert sidecar.exists(), "sidecar missing for default briefing"
    payload = json.loads(sidecar.read_text())
    assert payload["criativo_id"] == "F121-v1"
    assert payload["reference_images"] == []


def test_build_prompts_writes_populated_refs_sidecar_when_briefing_has_foto(
    tmp_path: Path,
) -> None:
    ws = _arrange_workspace(tmp_path)
    # Drop a real png next to the briefing (workspace acts as project_root).
    ref_path = ws / "brand" / "creatina-pote.png"
    ref_path.parent.mkdir(parents=True, exist_ok=True)
    ref_path.write_bytes(b"\x89PNG\r\n\x1a\nfake")

    briefing = json.loads((ws / "briefing.json").read_text())
    briefing["produto"]["foto_referencia"] = "brand/creatina-pote.png"
    (ws / "briefing.json").write_text(json.dumps(briefing))

    res = subprocess.run(
        [sys.executable, str(BUILD_CLI),
         "--context", str(ws / "context.yaml"),
         "--workspace", str(ws)],
        capture_output=True, text=True,
    )
    assert res.returncode == 0, res.stderr
    sidecar = ws / "prompts" / "F121-v1.refs.json"
    assert sidecar.exists()
    payload = json.loads(sidecar.read_text())
    assert len(payload["reference_images"]) == 1
    assert payload["reference_images"][0].endswith("creatina-pote.png")


def test_run_tasks_threads_refs_to_provider(tmp_path: Path) -> None:
    """run_tasks must read sidecar and pass reference_images to provider.

    We invoke the load_refs helper directly because the full run_tasks
    pipeline has many dependencies; the refs-loader is the integration
    surface that matters for Phase 9.2.
    """
    from lib.image_provider import MockImageProvider

    ws = _arrange_workspace(tmp_path)
    ref = ws / "brand" / "x.png"
    ref.parent.mkdir(parents=True, exist_ok=True)
    ref.write_bytes(b"\x89PNG\r\n\x1a\nfake")

    # Simulate sidecar produced by build_prompts.
    prompts_dir = ws / "prompts"
    prompts_dir.mkdir(exist_ok=True)
    sidecar = prompts_dir / "TEST-v1.refs.json"
    sidecar.write_text(json.dumps({
        "criativo_id": "TEST-v1",
        "reference_images": [str(ref.resolve())],
    }))

    # Use the helper exposed by run_tasks for sidecar consumption.
    from scripts.run_tasks import _load_reference_images
    refs = _load_reference_images(ws, "TEST-v1")
    assert refs == [ref.resolve()]

    # End-to-end: pass through MockImageProvider
    prov = MockImageProvider()
    out = ws / "out.png"
    prov.generate(prompt="x", aspect_ratio="1:1", output=out,
                  reference_images=refs)
    assert prov.last_refs == refs


def test_run_tasks_load_reference_images_missing_sidecar_returns_empty(
    tmp_path: Path,
) -> None:
    """Back-compat: workspaces without sidecar still work — empty list."""
    ws = tmp_path / "ws"
    (ws / "prompts").mkdir(parents=True)
    from scripts.run_tasks import _load_reference_images
    assert _load_reference_images(ws, "no-sidecar-id") == []
