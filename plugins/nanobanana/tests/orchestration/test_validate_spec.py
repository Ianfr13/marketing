"""Tests for scripts/validate_spec.py — Phase 08.1-02.

External validator for context.md (Draft 2020-12 schema + C1–C22 rule layer
+ severity overlay per defaults.severidade_validacao + --verify-evidence
opt-in for C20 per D-014).

Invocation pattern mirrors tests/test_build_tasks.py: subprocess.run via the
project venv python, against the script under skills/generate-ad/scripts/.

Test taxonomy:
  - exit-code matrix (0/1/2/3)
  - schema rejection (Draft 2020-12, additionalProperties:false)
  - hard-fail rules (C1..C12 + C20) ignore severidade
  - tunable rules (C13..C19, C21..C22) honor defaults.severidade_validacao
  - C20 opt-in via --verify-evidence (D-014)
  - --json machine-readable output
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[4]
PLUGIN_DIR = REPO_ROOT / "plugins" / "nanobanana"
SKILL_DIR = PLUGIN_DIR / "skills" / "generate-ad"
SCRIPT = SKILL_DIR / "scripts" / "validate_spec.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures"

# Repo-root venv (validated against /root/projects/marketing/.venv-nanobanana).
VENV_PY = REPO_ROOT / ".venv-nanobanana" / "bin" / "python"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _run(*args: str) -> subprocess.CompletedProcess:
    """Invoke validate_spec.py with capture; cwd = plugin dir."""
    cmd = [str(VENV_PY), str(SCRIPT), *args]
    return subprocess.run(cmd, cwd=str(PLUGIN_DIR), capture_output=True, text=True)


def _write_context(
    tmp_path: Path,
    *,
    campanha_slug: str = "omega-3",
    pipeline_version: str = "2.0",
    copy_bank_ref: str = "copy_bank.yaml",
    design_bank_ref: str = "design_bank.yaml",
    criativos: str = "[]",
    sections: dict[str, str] | None = None,
    severidade: str = "warn",
) -> Path:
    """Build a context.md under tmp_path with overridable sections."""
    default_sections = {
        "Funil": "bofu",
        "Persona": "ana-55",
        "Oferta": "trial",
        "Big Idea": "Energia que volta aos 55 com ômega-3",
        "Mecanismo Único": (
            "- **nome:** EPA+DHA 1:1 triglicerídea\n"
            "- **evidencia:** ensaio clínico (https://example.com/study)"
        ),
    }
    if sections:
        default_sections.update(sections)

    body_parts = [f"## {h}\n\n{c}\n" for h, c in default_sections.items()]
    body = "\n".join(body_parts)
    body += f"\n## Defaults\n\n- **severidade_validacao:** {severidade}\n"

    fm = (
        "---\n"
        f"campanha_slug: {campanha_slug}\n"
        f'pipeline_version: "{pipeline_version}"\n'
        f"copy_bank_ref: {copy_bank_ref}\n"
        f"design_bank_ref: {design_bank_ref}\n"
        f"criativos: {criativos}\n"
        "---\n\n"
    )

    path = tmp_path / "context.md"
    path.write_text(fm + body, encoding="utf-8")
    return path


# ---------------------------------------------------------------------------
# Sanity / exit-code matrix
# ---------------------------------------------------------------------------


def test_valid_context_exits_0() -> None:
    r = _run(str(FIXTURES / "context_valid.md"))
    assert r.returncode == 0, f"stdout={r.stdout!r} stderr={r.stderr!r}"


def test_missing_file_exits_2(tmp_path: Path) -> None:
    r = _run(str(tmp_path / "does_not_exist.md"))
    assert r.returncode == 2, f"expected EXIT_MISSING; got {r.returncode}\n{r.stderr}"


def test_schema_violation_exits_3(tmp_path: Path) -> None:
    # invalid campanha_slug — uppercase fails schema regex ^[a-z0-9][a-z0-9-]*$
    ctx = _write_context(tmp_path, campanha_slug="OMEGA3")
    r = _run(str(ctx))
    assert r.returncode == 3, f"expected EXIT_FAIL; got {r.returncode}\n{r.stdout}\n{r.stderr}"


def test_schema_additional_properties_exits_3(tmp_path: Path) -> None:
    # frontmatter with disallowed extra key
    ctx = tmp_path / "context.md"
    ctx.write_text(
        "---\n"
        "campanha_slug: omega-3\n"
        'pipeline_version: "2.0"\n'
        "copy_bank_ref: copy_bank.yaml\n"
        "design_bank_ref: design_bank.yaml\n"
        "criativos: []\n"
        "extra_unknown_field: oops\n"
        "---\n\n"
        "## Funil\n\nbofu\n\n## Persona\n\np\n\n## Oferta\n\no\n"
        "## Big Idea\n\nbi\n\n## Mecanismo Único\n\n- m: u\n",
        encoding="utf-8",
    )
    r = _run(str(ctx))
    assert r.returncode == 3, f"got {r.returncode}\n{r.stdout}\n{r.stderr}"


# ---------------------------------------------------------------------------
# Hard-fail rules (C1–C12 + C20) ignore severidade
# ---------------------------------------------------------------------------


def test_c11_hard_fail_with_severidade_off() -> None:
    """C11 (Big Idea section missing) is hard-fail — even severidade=off can't silence."""
    r = _run(str(FIXTURES / "context_invalid_c11_headline.md"))
    assert r.returncode == 3, f"expected EXIT_FAIL; got {r.returncode}\n{r.stdout}\n{r.stderr}"
    # rule id must surface
    assert "C11" in (r.stdout + r.stderr), f"expected C11 marker in output:\n{r.stdout}"


def test_c1_through_c12_hard_fail_regardless_of_severidade(tmp_path: Path) -> None:
    """Drop the Persona section (C09) — must fail even with severidade=off."""
    ctx = _write_context(
        tmp_path,
        sections={"Persona": ""},  # truthy section header but we'll drop it via custom write
        severidade="off",
    )
    # Rebuild without Persona at all
    text = ctx.read_text(encoding="utf-8")
    text = text.replace("## Persona\n\n\n\n", "")
    text = text.replace("## Persona\n\n\n", "")
    ctx.write_text(text, encoding="utf-8")
    # Sanity: no '## Persona' heading remains
    assert "## Persona" not in ctx.read_text(encoding="utf-8"), "fixture setup failed"
    r = _run(str(ctx))
    assert r.returncode == 3, f"expected EXIT_FAIL; got {r.returncode}\n{r.stdout}\n{r.stderr}"
    assert "C09" in (r.stdout + r.stderr)


# ---------------------------------------------------------------------------
# C20 opt-in — D-014
# ---------------------------------------------------------------------------


def test_c20_skipped_without_verify_evidence_flag() -> None:
    """C20 (no evidence URL) is silent unless --verify-evidence is passed."""
    r = _run(str(FIXTURES / "context_invalid_c20_evidence.md"))
    assert r.returncode == 0, (
        f"without --verify-evidence, C20 must be skipped; got {r.returncode}\n"
        f"{r.stdout}\n{r.stderr}"
    )


def test_c20_runs_with_verify_evidence_flag() -> None:
    r = _run(str(FIXTURES / "context_invalid_c20_evidence.md"), "--verify-evidence")
    assert r.returncode == 3, f"expected EXIT_FAIL; got {r.returncode}\n{r.stdout}\n{r.stderr}"
    assert "C20" in (r.stdout + r.stderr), f"expected C20 marker:\n{r.stdout}"


# ---------------------------------------------------------------------------
# Severity overlay — C13..C19, C21..C22 honor defaults.severidade_validacao
# ---------------------------------------------------------------------------


def test_c21_warn_severity_does_not_fail(tmp_path: Path) -> None:
    """C21 (copy_bank_ref == design_bank_ref) is severity-tunable.
    Default 'warn' => exit 0 with a warning surfaced."""
    ctx = _write_context(
        tmp_path,
        copy_bank_ref="bank.yaml",
        design_bank_ref="bank.yaml",  # same file => C21
        severidade="warn",
    )
    r = _run(str(ctx))
    assert r.returncode == 0, f"warn must not fail; got {r.returncode}\n{r.stdout}\n{r.stderr}"
    assert "C21" in (r.stdout + r.stderr), f"warning should surface C21:\n{r.stdout}"


def test_c21_hard_severity_fails(tmp_path: Path) -> None:
    """Same C21 violation, but severidade=hard => exit 3."""
    ctx = _write_context(
        tmp_path,
        copy_bank_ref="bank.yaml",
        design_bank_ref="bank.yaml",
        severidade="hard",
    )
    r = _run(str(ctx))
    assert r.returncode == 3, f"hard severity must fail; got {r.returncode}\n{r.stdout}\n{r.stderr}"
    assert "C21" in (r.stdout + r.stderr)


def test_c21_off_severity_skips(tmp_path: Path) -> None:
    """severidade=off => rule skipped entirely; exit 0 and no C21 marker."""
    ctx = _write_context(
        tmp_path,
        copy_bank_ref="bank.yaml",
        design_bank_ref="bank.yaml",
        severidade="off",
    )
    r = _run(str(ctx))
    assert r.returncode == 0, f"off must not fail; got {r.returncode}\n{r.stdout}\n{r.stderr}"
    assert "C21" not in (r.stdout + r.stderr), (
        f"severidade=off should silence C21 entirely; got:\n{r.stdout}\n{r.stderr}"
    )


# ---------------------------------------------------------------------------
# --json output
# ---------------------------------------------------------------------------


def test_json_output_emits_machine_readable_issues(tmp_path: Path) -> None:
    ctx = _write_context(
        tmp_path,
        copy_bank_ref="bank.yaml",
        design_bank_ref="bank.yaml",
        severidade="hard",
    )
    r = _run(str(ctx), "--json")
    assert r.returncode == 3, f"got {r.returncode}\n{r.stdout}\n{r.stderr}"
    payload = json.loads(r.stdout)
    assert "issues" in payload
    assert "exit_code" in payload
    assert payload["exit_code"] == 3
    assert isinstance(payload["issues"], list)
    rule_ids = {i["rule_id"] for i in payload["issues"]}
    assert "C21" in rule_ids
    # every issue carries severity
    for issue in payload["issues"]:
        assert issue["severity"] in {"hard", "warn"}
        assert "message" in issue


def test_json_output_for_valid_context() -> None:
    r = _run(str(FIXTURES / "context_valid.md"), "--json")
    assert r.returncode == 0, f"got {r.returncode}\n{r.stdout}\n{r.stderr}"
    payload = json.loads(r.stdout)
    assert payload["exit_code"] == 0
    # any surviving issues must be 'warn' (warnings don't fail)
    for issue in payload["issues"]:
        assert issue["severity"] == "warn", f"unexpected hard issue: {issue}"


# ---------------------------------------------------------------------------
# --severity-override CLI knob (test convenience, per plan interface)
# ---------------------------------------------------------------------------


def test_severity_override_flag_wins_over_frontmatter(tmp_path: Path) -> None:
    """--severity-override hard upgrades a body-defaults=off context to fail."""
    ctx = _write_context(
        tmp_path,
        copy_bank_ref="bank.yaml",
        design_bank_ref="bank.yaml",
        severidade="off",  # would silence C21
    )
    # Without override: passes
    r = _run(str(ctx))
    assert r.returncode == 0
    # With override hard: fails
    r = _run(str(ctx), "--severity-override", "hard")
    assert r.returncode == 3, f"override hard should fail; got {r.returncode}\n{r.stdout}"
    assert "C21" in (r.stdout + r.stderr)


# ---------------------------------------------------------------------------
# Constants surface check (validate_spec.py exposes EXIT_* expected by callers)
# ---------------------------------------------------------------------------


def test_script_declares_required_exit_constants() -> None:
    text = SCRIPT.read_text(encoding="utf-8")
    for tok in ("EXIT_OK", "EXIT_RUNTIME", "EXIT_MISSING", "EXIT_FAIL"):
        assert tok in text, f"missing constant {tok} in validate_spec.py"
    # rule import surface
    assert "from lib.iniciar import" in text, "must import RULES from lib.iniciar"
    assert "Draft202012Validator" in text, "must use Draft202012Validator"
