import subprocess
import sys
import shutil
from pathlib import Path


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FIX = Path(__file__).resolve().parent / "fixtures"
CLI = SKILLS / "scripts" / "build_tasks.py"


def _setup(tmp_path: Path) -> Path:
    for f in ("context.minimal.yaml", "copy_bank.minimal.yaml", "design_bank.minimal.yaml"):
        shutil.copy(FIX / f, tmp_path / f.replace(".minimal", ""))
    ctx = (tmp_path / "context.yaml").read_text()
    ctx = ctx.replace("copy_bank.minimal.yaml", "copy_bank.yaml")
    ctx = ctx.replace("design_bank.minimal.yaml", "design_bank.yaml")
    (tmp_path / "context.yaml").write_text(ctx)
    return tmp_path


def _run(workspace: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CLI),
         "--context", str(workspace / "context.yaml"),
         "--workspace", str(workspace)],
        capture_output=True, text=True,
    )


def test_build_tasks_writes_three_tasks_per_criativo(tmp_path: Path):
    ws = _setup(tmp_path)
    r = _run(ws)
    assert r.returncode == 0, r.stderr
    body = (ws / "tasks.md").read_text()
    # 2 criativos × 3 kinds = 6 lines
    lines = [l for l in body.splitlines() if l.startswith("- [")]
    assert len(lines) == 6
    assert "- [ ] build-prompt:F121-v1" in body
    assert "- [ ] generate:F121-v1" in body
    assert "- [ ] validate:F121-v1" in body
    assert "- [ ] build-prompt:F122-v1" in body


def test_build_tasks_is_idempotent_preserves_done_state(tmp_path: Path):
    ws = _setup(tmp_path)
    _run(ws)
    # Mark one task as done
    body = (ws / "tasks.md").read_text()
    body = body.replace("- [ ] build-prompt:F121-v1", "- [x] build-prompt:F121-v1")
    (ws / "tasks.md").write_text(body)
    # Re-run
    r = _run(ws)
    assert r.returncode == 0, r.stderr
    body2 = (ws / "tasks.md").read_text()
    assert "- [x] build-prompt:F121-v1" in body2  # state preserved


def test_build_tasks_appends_new_criativos_without_disturbing_existing(tmp_path: Path):
    ws = _setup(tmp_path)
    _run(ws)
    # Add a third criativo to context
    import yaml
    ctx = yaml.safe_load((ws / "context.yaml").read_text())
    ctx["criativos"].append({
        "id": "F123-v1", "formato": "C57", "aspect_ratio": "4:5",
        "copy_id": "COPY_001", "design_id": "DESIGN_001",
    })
    (ws / "context.yaml").write_text(yaml.safe_dump(ctx))
    # Mark one existing task done
    body = (ws / "tasks.md").read_text().replace(
        "- [ ] build-prompt:F121-v1", "- [x] build-prompt:F121-v1"
    )
    (ws / "tasks.md").write_text(body)
    r = _run(ws)
    assert r.returncode == 0, r.stderr
    body2 = (ws / "tasks.md").read_text()
    assert "- [x] build-prompt:F121-v1" in body2
    assert "- [ ] build-prompt:F123-v1" in body2  # new tasks added


def test_build_tasks_atomic_write_leaves_no_tmp_files(tmp_path: Path):
    ws = _setup(tmp_path)
    r = _run(ws)
    assert r.returncode == 0, r.stderr
    siblings = sorted(p.name for p in ws.iterdir() if p.name.startswith(".tasks.md"))
    assert siblings == [], f"orphan tmp files: {siblings}"
