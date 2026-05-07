import shutil
import subprocess
import sys
from pathlib import Path


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FIX = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(SKILLS))


def test_e2e_pipeline_creates_validated_pngs(tmp_path: Path):
    from lib.workspace import bootstrap
    from lib.image_provider import MockImageProvider
    from lib.tasks_md import parse_tasks_md, TaskStatus
    from scripts.run_tasks import run_tasks

    ws = bootstrap(tmp_path, "creatina-douravita")
    for f in ("context.minimal.yaml", "copy_bank.minimal.yaml", "design_bank.minimal.yaml"):
        shutil.copy(FIX / f, ws / f.replace(".minimal", ""))
    # Phase 8.7-02: prompt_builder needs briefing.json to substitute PRODUCT_NAME etc.
    shutil.copy(FIX / "briefing.minimal.json", ws / "briefing.json")
    ctx_text = (ws / "context.yaml").read_text()
    ctx_text = ctx_text.replace("copy_bank.minimal.yaml", "copy_bank.yaml")
    ctx_text = ctx_text.replace("design_bank.minimal.yaml", "design_bank.yaml")
    (ws / "context.yaml").write_text(ctx_text)

    # 1. build_prompts
    bp = SKILLS / "scripts" / "build_prompts.py"
    r = subprocess.run([sys.executable, str(bp), "--context", str(ws / "context.yaml"),
                        "--workspace", str(ws)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert (ws / "prompts" / "F121-v1.txt").exists()
    assert (ws / "prompts" / "F122-v1.txt").exists()

    # 2. build_tasks
    bt = SKILLS / "scripts" / "build_tasks.py"
    r = subprocess.run([sys.executable, str(bt), "--context", str(ws / "context.yaml"),
                        "--workspace", str(ws)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert (ws / "tasks.md").exists()

    # 3. run_tasks (mock provider, validate=False — mock writes 1x1 PNG which fails AR check)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    summary = run_tasks(workspace=ws, provider=MockImageProvider(), config=config,
                        provider_name="mock", validate=False)
    assert summary["generated"] == 2
    # Both PNGs exist
    assert (ws / "output" / "F121-v1.png").exists()
    assert (ws / "output" / "F122-v1.png").exists()
    # Both generate tasks marked DONE
    tasks = parse_tasks_md((ws / "tasks.md").read_text())
    gen_done = [t for t in tasks if t.kind == "generate" and t.status == TaskStatus.DONE]
    assert len(gen_done) == 2
