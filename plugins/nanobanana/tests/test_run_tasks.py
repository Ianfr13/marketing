import sys
from decimal import Decimal
from pathlib import Path
import shutil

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
