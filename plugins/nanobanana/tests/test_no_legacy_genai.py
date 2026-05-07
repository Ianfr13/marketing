"""Phase 8.6 §SC#1 audit invariant — lock against `google.generativeai` regression.

The legacy `google.generativeai` SDK is deprecated. Phase 8.4/8.5/8.6 migrated
all production scripts under `plugins/nanobanana/skills/generate-ad/` to the
new `google.genai` SDK. This test is the permanent regression lock: any
future PR that reintroduces `import google.generativeai` (or
`from google import generativeai`) in EXECUTABLE code (NOT docstrings or
comments) will fail this test.

Test 1.1 uses AST traversal so docstrings + comments mentioning the legacy
SDK by name are naturally ignored — only `ast.Import` and `ast.ImportFrom`
nodes are inspected.
"""
from __future__ import annotations

import ast
import os
from pathlib import Path

import pytest

SKILL_DIR = (
    Path(__file__).resolve().parents[1] / "skills" / "generate-ad"
)
SCAN_ROOTS = [SKILL_DIR / "scripts", SKILL_DIR / "lib"]


def _python_files() -> list[Path]:
    files: list[Path] = []
    for root in SCAN_ROOTS:
        if not root.is_dir():
            continue
        for p in root.rglob("*.py"):
            # Skip __pycache__ etc.
            if "__pycache__" in p.parts:
                continue
            files.append(p)
    return sorted(files)


def _legacy_imports(path: Path) -> list[tuple[int, str]]:
    """Return list of (lineno, offending-form) for legacy SDK imports.

    Detects:
      * `import google.generativeai`
      * `import google.generativeai as foo`
      * `from google import generativeai`
      * `from google.generativeai import x`
    Docstrings + comments are ignored (AST never represents them as imports).
    """
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except SyntaxError:
        return []
    hits: list[tuple[int, str]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "google.generativeai" or alias.name.startswith(
                    "google.generativeai."
                ):
                    hits.append((node.lineno, f"import {alias.name}"))
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if mod == "google" and any(
                a.name == "generativeai" for a in node.names
            ):
                hits.append((node.lineno, "from google import generativeai"))
            elif mod == "google.generativeai" or mod.startswith(
                "google.generativeai."
            ):
                hits.append((node.lineno, f"from {mod} import ..."))
    return hits


def test_no_legacy_google_generativeai_imports() -> None:
    """Phase 8.6 regression lock — zero `google.generativeai` imports in
    executable code under `skills/generate-ad/scripts/` and `skills/generate-ad/lib/`."""
    offenders: list[str] = []
    for fp in _python_files():
        for lineno, form in _legacy_imports(fp):
            offenders.append(f"{fp}:{lineno}: {form}")
    assert not offenders, (
        "Legacy `google.generativeai` imports found in production code "
        "(Phase 8.6 §SC#1 audit invariant violated):\n  "
        + "\n  ".join(offenders)
    )


# ---------------------------------------------------------------------------
# Phase 8.6 §SC#5 — live smoke test for the classify fallback chain
# ---------------------------------------------------------------------------


@pytest.mark.smoke
@pytest.mark.skipif(
    not (os.environ.get("GEMINI_API_KEY") or os.environ.get("GEMINI_KEY")),
    reason="live Gemini smoke — requires GEMINI_API_KEY or GEMINI_KEY",
)
def test_classify_fallback_chain_live() -> None:
    """Confirm at least 1 of the 3 classify fallback models responds on the
    live Gemini API. Allows gemini-2.5-flash to be 503 — that's the whole
    point of the chain. Skipped in CI without a key."""
    import sys

    SCRIPTS_DIR = SKILL_DIR / "scripts"
    if str(SCRIPTS_DIR) not in sys.path:
        sys.path.insert(0, str(SCRIPTS_DIR))

    from google import genai  # type: ignore[import-not-found]

    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GEMINI_KEY")
    client = genai.Client(api_key=api_key)
    from classify_quotes import CLASSIFY_FALLBACK_CHAIN

    failures: list[tuple[str, str]] = []
    for m in CLASSIFY_FALLBACK_CHAIN:
        try:
            resp = client.models.generate_content(
                model=m, contents="Responda só: ping"
            )
            assert resp.text is not None, f"{m}: empty response"
        except Exception as e:  # noqa: BLE001 — propagated through failure list
            failures.append((m, f"{type(e).__name__}: {e}"))
    assert len(failures) < len(CLASSIFY_FALLBACK_CHAIN), (
        f"all chain models failed: {failures}"
    )
