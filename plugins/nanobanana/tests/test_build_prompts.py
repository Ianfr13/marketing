import subprocess
import sys
from pathlib import Path
import pytest


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FIX = Path(__file__).resolve().parent / "fixtures"
CLI = SKILLS / "scripts" / "build_prompts.py"


def test_build_prompts_writes_one_txt_per_criativo(tmp_path: Path):
    # Arrange: copy fixtures into tmp_path so paths in context.yaml resolve relative to it
    import shutil
    for f in ("context.minimal.yaml", "copy_bank.minimal.yaml", "design_bank.minimal.yaml"):
        shutil.copy(FIX / f, tmp_path / f.replace(".minimal", ""))
    # Phase 8.7-02: prompt_builder needs briefing.json for {PRODUCT_NAME} substitution.
    shutil.copy(FIX / "briefing.minimal.json", tmp_path / "briefing.json")
    # Rewrite refs in context.yaml to drop the .minimal suffix (already done by rename above)
    ctx = (tmp_path / "context.yaml").read_text()
    ctx = ctx.replace("copy_bank.minimal.yaml", "copy_bank.yaml")
    ctx = ctx.replace("design_bank.minimal.yaml", "design_bank.yaml")
    (tmp_path / "context.yaml").write_text(ctx)

    res = subprocess.run(
        [sys.executable, str(CLI),
         "--context", str(tmp_path / "context.yaml"),
         "--workspace", str(tmp_path)],
        capture_output=True, text=True,
    )
    assert res.returncode == 0, res.stderr
    prompts_dir = tmp_path / "prompts"
    assert (prompts_dir / "F121-v1.txt").exists()
    assert (prompts_dir / "F122-v1.txt").exists()
    body = (prompts_dir / "F121-v1.txt").read_text()
    assert "creatina" in body.lower() or "absorvida" in body  # text_lock content survived
    assert "#1A1A2E" in body  # design palette survived


def test_build_prompts_fails_when_copy_id_missing(tmp_path: Path):
    """An unresolved copy_id is a fatal config error."""
    import shutil, yaml
    shutil.copy(FIX / "copy_bank.minimal.yaml", tmp_path / "copy_bank.yaml")
    shutil.copy(FIX / "design_bank.minimal.yaml", tmp_path / "design_bank.yaml")
    ctx = yaml.safe_load((FIX / "context.minimal.yaml").read_text())
    ctx["copy_bank_ref"] = "copy_bank.yaml"
    ctx["design_bank_ref"] = "design_bank.yaml"
    ctx["criativos"][0]["copy_id"] = "COPY_NONEXISTENT"
    (tmp_path / "context.yaml").write_text(yaml.safe_dump(ctx))

    res = subprocess.run(
        [sys.executable, str(CLI),
         "--context", str(tmp_path / "context.yaml"),
         "--workspace", str(tmp_path)],
        capture_output=True, text=True,
    )
    assert res.returncode != 0
    assert "COPY_NONEXISTENT" in (res.stderr + res.stdout)


def test_build_prompts_rejects_criativo_id_with_path_traversal(tmp_path: Path):
    """A criativo id containing .. must be rejected — never write outside workspace."""
    import shutil, yaml
    shutil.copy(FIX / "copy_bank.minimal.yaml", tmp_path / "copy_bank.yaml")
    shutil.copy(FIX / "design_bank.minimal.yaml", tmp_path / "design_bank.yaml")
    ctx = yaml.safe_load((FIX / "context.minimal.yaml").read_text())
    ctx["copy_bank_ref"] = "copy_bank.yaml"
    ctx["design_bank_ref"] = "design_bank.yaml"
    ctx["criativos"][0]["id"] = "../../escape"
    (tmp_path / "context.yaml").write_text(yaml.safe_dump(ctx))

    res = subprocess.run(
        [sys.executable, str(CLI),
         "--context", str(tmp_path / "context.yaml"),
         "--workspace", str(tmp_path)],
        capture_output=True, text=True,
    )
    assert res.returncode == 2, res.stderr
    output = res.stderr + res.stdout
    assert "criativo" in output.lower()
    assert not (tmp_path.parent / "escape.txt").exists()
    assert not (tmp_path.parent.parent / "escape.txt").exists()


def test_build_prompts_rejects_bank_ref_outside_context_dir(tmp_path: Path):
    """A bank_ref with .. must not load files outside the context's parent dir."""
    import shutil, yaml
    outside = tmp_path.parent / "secret.yaml"
    outside.write_text("entries: []\n# secret content\n")
    try:
        shutil.copy(FIX / "design_bank.minimal.yaml", tmp_path / "design_bank.yaml")
        ctx = yaml.safe_load((FIX / "context.minimal.yaml").read_text())
        ctx["copy_bank_ref"] = "../secret.yaml"
        ctx["design_bank_ref"] = "design_bank.yaml"
        (tmp_path / "context.yaml").write_text(yaml.safe_dump(ctx))

        res = subprocess.run(
            [sys.executable, str(CLI),
             "--context", str(tmp_path / "context.yaml"),
             "--workspace", str(tmp_path)],
            capture_output=True, text=True,
        )
        assert res.returncode == 2
        output = res.stderr + res.stdout
        assert "outside" in output.lower() or "traversal" in output.lower() or "ref" in output.lower()
    finally:
        outside.unlink()


def test_build_prompts_missing_context_file_returns_exit_2(tmp_path: Path):
    res = subprocess.run(
        [sys.executable, str(CLI),
         "--context", str(tmp_path / "nonexistent.yaml"),
         "--workspace", str(tmp_path)],
        capture_output=True, text=True,
    )
    assert res.returncode == 2
    output = res.stderr + res.stdout
    assert "not found" in output.lower() or "no such file" in output.lower()
    assert "Traceback" not in output


def test_build_prompts_malformed_context_yaml_returns_exit_2(tmp_path: Path):
    (tmp_path / "context.yaml").write_text("this: is\n  : invalid yaml: [broken")
    res = subprocess.run(
        [sys.executable, str(CLI),
         "--context", str(tmp_path / "context.yaml"),
         "--workspace", str(tmp_path)],
        capture_output=True, text=True,
    )
    assert res.returncode == 2
    output = res.stderr + res.stdout
    assert "yaml" in output.lower() or "parse" in output.lower()
    assert "Traceback" not in output


def test_build_prompts_missing_copy_bank_returns_exit_2(tmp_path: Path):
    """copy_bank_ref points to a missing file."""
    import shutil, yaml
    shutil.copy(FIX / "design_bank.minimal.yaml", tmp_path / "design_bank.yaml")
    ctx = yaml.safe_load((FIX / "context.minimal.yaml").read_text())
    ctx["copy_bank_ref"] = "missing_bank.yaml"
    ctx["design_bank_ref"] = "design_bank.yaml"
    (tmp_path / "context.yaml").write_text(yaml.safe_dump(ctx))
    res = subprocess.run(
        [sys.executable, str(CLI),
         "--context", str(tmp_path / "context.yaml"),
         "--workspace", str(tmp_path)],
        capture_output=True, text=True,
    )
    assert res.returncode == 2
    output = res.stderr + res.stdout
    assert "missing_bank.yaml" in output or "not found" in output.lower()
    assert "Traceback" not in output


def test_build_prompts_writes_prompts_atomically(tmp_path: Path):
    """No .tmp files left in prompts/ after a successful build_prompts run."""
    import shutil
    for f in ("context.minimal.yaml", "copy_bank.minimal.yaml", "design_bank.minimal.yaml"):
        shutil.copy(FIX / f, tmp_path / f.replace(".minimal", ""))
    # Phase 8.7-02: prompt_builder needs briefing.json for {PRODUCT_NAME} substitution.
    shutil.copy(FIX / "briefing.minimal.json", tmp_path / "briefing.json")
    ctx = (tmp_path / "context.yaml").read_text()
    ctx = ctx.replace("copy_bank.minimal.yaml", "copy_bank.yaml")
    ctx = ctx.replace("design_bank.minimal.yaml", "design_bank.yaml")
    (tmp_path / "context.yaml").write_text(ctx)
    res = subprocess.run(
        [sys.executable, str(CLI),
         "--context", str(tmp_path / "context.yaml"),
         "--workspace", str(tmp_path)],
        capture_output=True, text=True,
    )
    assert res.returncode == 0, res.stderr
    tmp_residue = sorted(p.name for p in (tmp_path / "prompts").iterdir()
                          if p.name.startswith(".") and ".tmp." in p.name)
    assert tmp_residue == [], f"orphan tmp files: {tmp_residue}"
