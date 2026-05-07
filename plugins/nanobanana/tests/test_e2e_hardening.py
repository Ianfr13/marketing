import shutil
import subprocess
import sys
from pathlib import Path

import yaml


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FIX = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(SKILLS))


def _setup_workspace(tmp_path: Path) -> Path:
    from lib.workspace import bootstrap
    ws = bootstrap(tmp_path, "creatina-douravita")
    for f in ("context.minimal.yaml", "copy_bank.minimal.yaml", "design_bank.minimal.yaml"):
        shutil.copy(FIX / f, ws / f.replace(".minimal", ""))
    # Phase 8.7-02: prompt_builder needs briefing.json to substitute PRODUCT_NAME etc.
    shutil.copy(FIX / "briefing.minimal.json", ws / "briefing.json")
    ctx_text = (ws / "context.yaml").read_text()
    ctx_text = ctx_text.replace("copy_bank.minimal.yaml", "copy_bank.yaml")
    ctx_text = ctx_text.replace("design_bank.minimal.yaml", "design_bank.yaml")
    (ws / "context.yaml").write_text(ctx_text)
    return ws


def test_hardening_e2e_pipeline_resilient(tmp_path: Path):
    from lib.image_provider import MockImageProvider
    from lib.tasks_md import parse_tasks_md, TaskStatus
    from scripts.run_tasks import run_tasks

    ws = _setup_workspace(tmp_path)

    bp = SKILLS / "scripts" / "build_prompts.py"
    r = subprocess.run([sys.executable, str(bp), "--context", str(ws / "context.yaml"),
                        "--workspace", str(ws)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr

    bt = SKILLS / "scripts" / "build_tasks.py"
    r = subprocess.run([sys.executable, str(bt), "--context", str(ws / "context.yaml"),
                        "--workspace", str(ws)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr

    tmp_residue = list(ws.glob("**/.*.tmp.*"))
    assert tmp_residue == [], f"orphan tmp files: {tmp_residue}"

    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    provider = MockImageProvider()
    summary = run_tasks(workspace=ws, provider=provider, config=config,
                        provider_name="mock", validate=False)
    assert summary["generated"] == 2
    assert provider.call_count == 2

    provider2 = MockImageProvider()
    summary2 = run_tasks(workspace=ws, provider=provider2, config=config,
                         provider_name="mock", validate=False)
    assert summary2["generated"] == 0
    assert provider2.call_count == 0

    body = (ws / "tasks.md").read_text()
    body = body.replace("- [x] generate:", "- [ ] generate:")
    (ws / "tasks.md").write_text(body)
    provider3 = MockImageProvider()
    summary3 = run_tasks(workspace=ws, provider=provider3, config=config,
                         provider_name="mock", validate=False)
    assert provider3.call_count == 0
    assert summary3["generated_skipped_already_exists"] == 2


def test_hardening_e2e_rejects_path_traversal(tmp_path: Path):
    """A context.yaml with a traversal in criativo id must be rejected with no escape."""
    ws = _setup_workspace(tmp_path)
    ctx = yaml.safe_load((ws / "context.yaml").read_text())
    ctx["criativos"][0]["id"] = "../../escape"
    (ws / "context.yaml").write_text(yaml.safe_dump(ctx))

    bp = SKILLS / "scripts" / "build_prompts.py"
    r = subprocess.run([sys.executable, str(bp), "--context", str(ws / "context.yaml"),
                        "--workspace", str(ws)], capture_output=True, text=True)
    assert r.returncode == 2
    output = r.stderr + r.stdout
    assert "Traceback" not in output
    assert not (tmp_path.parent / "escape.txt").exists()
    assert not (tmp_path.parent.parent / "escape.txt").exists()


def test_hardening_e2e_rejects_duplicate_criativo_ids(tmp_path: Path):
    ws = _setup_workspace(tmp_path)
    ctx = yaml.safe_load((ws / "context.yaml").read_text())
    ctx["criativos"].append(dict(ctx["criativos"][0]))
    (ws / "context.yaml").write_text(yaml.safe_dump(ctx))

    bt = SKILLS / "scripts" / "build_tasks.py"
    r = subprocess.run([sys.executable, str(bt), "--context", str(ws / "context.yaml"),
                        "--workspace", str(ws)], capture_output=True, text=True)
    assert r.returncode == 2
    output = (r.stderr + r.stdout).lower()
    assert "duplicate" in output or "non-unique" in output
