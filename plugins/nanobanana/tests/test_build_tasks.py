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
    # Phase 8.7-02: prompt_builder needs briefing.json to substitute PRODUCT_NAME etc.
    shutil.copy(FIX / "briefing.minimal.json", tmp_path / "briefing.json")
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


def test_build_tasks_rejects_duplicate_criativo_ids(tmp_path: Path):
    ws = _setup(tmp_path)
    import yaml
    ctx = yaml.safe_load((ws / "context.yaml").read_text())
    ctx["criativos"].append(dict(ctx["criativos"][0]))
    (ws / "context.yaml").write_text(yaml.safe_dump(ctx))
    r = _run(ws)
    assert r.returncode == 2, r.stderr
    output = r.stderr + r.stdout
    # Caught by schema (uniqueItems) or runtime (duplicate id) — both acceptable.
    assert "duplicate" in output.lower() or "non-unique" in output.lower()


def test_build_tasks_warns_on_completed_task_removal(tmp_path: Path):
    """Removing a criativo with [x]/[!] tasks must surface a warning."""
    ws = _setup(tmp_path)
    _run(ws)
    body = (ws / "tasks.md").read_text().replace(
        "- [ ] build-prompt:F121-v1", "- [x] build-prompt:F121-v1"
    )
    (ws / "tasks.md").write_text(body)
    import yaml
    ctx = yaml.safe_load((ws / "context.yaml").read_text())
    ctx["criativos"] = [c for c in ctx["criativos"] if c["id"] != "F121-v1"]
    (ws / "context.yaml").write_text(yaml.safe_dump(ctx))
    r = _run(ws)
    output = r.stderr + r.stdout
    # Implementation choice: warn (exit 0) rather than refuse — operator
    # makes the call. Either way the warning MUST surface F121-v1.
    assert r.returncode == 0, r.stderr
    assert "WARNING" in output or "warning" in output.lower()
    assert "F121-v1" in output


def test_build_tasks_drops_pending_only_criativo_silently(tmp_path: Path):
    """Removing a criativo that has ONLY [ ] PENDING tasks is fine — no warning needed."""
    ws = _setup(tmp_path)
    _run(ws)
    import yaml
    ctx = yaml.safe_load((ws / "context.yaml").read_text())
    ctx["criativos"] = [c for c in ctx["criativos"] if c["id"] != "F121-v1"]
    (ws / "context.yaml").write_text(yaml.safe_dump(ctx))
    r = _run(ws)
    assert r.returncode == 0, r.stderr
    body = (ws / "tasks.md").read_text()
    assert "F121-v1" not in body
    assert "F122-v1" in body


def test_build_tasks_missing_context_returns_exit_2(tmp_path: Path):
    r = subprocess.run(
        [sys.executable, str(CLI),
         "--context", str(tmp_path / "missing.yaml"),
         "--workspace", str(tmp_path)],
        capture_output=True, text=True,
    )
    assert r.returncode == 2
    output = r.stderr + r.stdout
    assert "not found" in output.lower() or "no such" in output.lower()
    assert "Traceback" not in output


def test_build_tasks_malformed_yaml_returns_exit_2(tmp_path: Path):
    (tmp_path / "context.yaml").write_text("not: valid:\n  : yaml [broken")
    r = subprocess.run(
        [sys.executable, str(CLI),
         "--context", str(tmp_path / "context.yaml"),
         "--workspace", str(tmp_path)],
        capture_output=True, text=True,
    )
    assert r.returncode == 2
    assert "Traceback" not in (r.stderr + r.stdout)


def test_build_tasks_malformed_tasks_md_returns_exit_2(tmp_path: Path):
    ws = _setup(tmp_path)
    (ws / "tasks.md").write_text("not a valid line\n")
    r = _run(ws)
    assert r.returncode == 2
    output = r.stderr + r.stdout
    assert "malformed" in output.lower()
    assert (ws / "tasks.md").read_text() == "not a valid line\n"


def test_build_tasks_null_criativos_treated_as_empty(tmp_path: Path):
    """`criativos: ~` should be treated as empty list, not crash with TypeError."""
    (tmp_path / "context.yaml").write_text(
        "campanha_slug: x\n"
        "pipeline_version: '2.0'\n"
        "copy_bank_ref: a.yaml\n"
        "design_bank_ref: b.yaml\n"
        "criativos: ~\n"
    )
    r = subprocess.run(
        [sys.executable, str(CLI),
         "--context", str(tmp_path / "context.yaml"),
         "--workspace", str(tmp_path)],
        capture_output=True, text=True,
    )
    assert r.returncode == 0, r.stderr
    body = (tmp_path / "tasks.md").read_text()
    assert body.strip() == ""
