"""External validator for ``context.md`` (Plan 08.1-02).

Pure-Python — NO LLM calls, NO mutation of pipeline_state.json. The caller
(``scripts/iniciar.py`` from Plan 08.1-03) drives state transitions; this
script only reads context.md from disk and emits Issue findings.

Three layers of validation, applied in order:

1. **Frontmatter schema** — Draft 2020-12 against
   ``references/schemas/context.schema.json`` (additionalProperties:false at
   every level). Schema violations are always hard-fail.

2. **C1–C22 rule layer** — re-uses the helpers exposed by ``lib.iniciar.RULES``.
   - C01..C12 + C20 are HARD-FAIL unconditionally (cannot be silenced by
     ``defaults.severidade_validacao``).
   - C13..C19, C21..C22 honor ``defaults.severidade_validacao`` from the
     ``## Defaults`` body section: ``hard`` (fail), ``warn`` (surface but
     don't fail), or ``off`` (skip the rule entirely).
   - C20 (evidence-link verification) is OPT-IN per D-014: only runs when
     ``--verify-evidence`` is passed. Default off in dev / on in prod.

3. **Severity override (test-only)** — ``--severity-override hard|warn|off``
   wins over body defaults. Production callers should not pass this flag.

Exit codes mirror the project-wide validator convention:
    0  EXIT_OK       — no hard issues
    1  EXIT_RUNTIME  — unhandled exception / YAML parse failure
    2  EXIT_MISSING  — context.md path does not exist
    3  EXIT_FAIL     — ≥1 hard-severity issue (schema or rule)

CLI shape:
    python scripts/validate_spec.py <path/to/context.md> \\
        [--matriz <path/to/matriz_teste.yaml>] \\
        [--verify-evidence] \\
        [--json] \\
        [--severity-override hard|warn|off]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

# Make ``lib.<module>`` importable when invoked as a script.
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.iniciar import RULES, Issue  # noqa: E402

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

EXIT_OK = 0
EXIT_RUNTIME = 1
EXIT_MISSING = 2
EXIT_FAIL = 3

#: Rules that are hard-fail unconditionally — severidade cannot silence them.
HARD_FAIL_RULES: frozenset[str] = frozenset(
    {f"C{n:02d}" for n in range(1, 13)} | {"C20"}
)

#: Rules whose severity is taken from ``defaults.severidade_validacao``.
SEVERITY_TUNABLE: frozenset[str] = frozenset(
    {f"C{n:02d}" for n in range(13, 20)} | {"C21", "C22"}
)

#: Allowed severidade tokens (mirrors lib.iniciar.ALLOWED_SEVERITIES).
ALLOWED_SEVERITIES: frozenset[str] = frozenset({"hard", "warn", "off"})

#: Default severidade if body declares none.
DEFAULT_SEVERIDADE = "warn"

#: Path to the bundled schema (Draft 2020-12).
SCHEMA_PATH = SKILL_DIR / "references" / "schemas" / "context.schema.json"


# ---------------------------------------------------------------------------
# Frontmatter / body parsing
# ---------------------------------------------------------------------------


_FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?\n)---\s*\n", re.DOTALL)
_HEADING_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
_SEVERIDADE_RE = re.compile(
    r"severidade[_-]?validacao\s*[:\*]+\s*(hard|warn|off)\b",
    re.IGNORECASE,
)


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Split context.md into (frontmatter_dict, body_text).

    The frontmatter block is everything between the first pair of ``---``
    fences at the very top of the file. Anything after the closing fence is
    body. Returns ({}, full_text) if no fenced frontmatter is present.
    """
    match = _FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    yaml_block = match.group(1)
    body = text[match.end() :]
    parsed = yaml.safe_load(yaml_block) or {}
    if not isinstance(parsed, dict):
        # Frontmatter must be a mapping; treat anything else as schema-violating
        # by returning an obviously-wrong shape so the schema layer reports it.
        return {"__non_mapping_frontmatter__": parsed}, body
    return parsed, body


def parse_body_sections(body: str) -> dict[str, str]:
    """Map level-2 headings (``## Foo``) to their text content.

    Keys are the heading text exactly as written (e.g. ``"Mecanismo Único"``,
    ``"Big Idea"``). Values are the markdown text up to (but not including)
    the next level-2 heading. Used by validate_spec.py to read the
    ``## Defaults`` block.
    """
    sections: dict[str, str] = {}
    matches = list(_HEADING_RE.finditer(body))
    for i, m in enumerate(matches):
        heading = m.group(1).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        sections[heading] = body[start:end].strip()
    return sections


def read_severidade_from_body(sections: dict[str, str]) -> str:
    """Extract ``severidade_validacao`` from the ``## Defaults`` section.

    Returns the literal token ('hard'|'warn'|'off') or ``DEFAULT_SEVERIDADE``
    if the section is missing or doesn't mention a known token. Unknown
    tokens fall back to default rather than raising — the C19 rule helper
    surfaces unknown-token issues separately.
    """
    block = sections.get("Defaults") or ""
    m = _SEVERIDADE_RE.search(block)
    if m:
        return m.group(1).lower()
    return DEFAULT_SEVERIDADE


# ---------------------------------------------------------------------------
# Schema layer
# ---------------------------------------------------------------------------


def _load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def validate_schema(frontmatter: dict) -> list[Issue]:
    """Draft 2020-12 — convert each ValidationError to a hard Issue."""
    schema = _load_schema()
    validator = Draft202012Validator(schema)
    issues: list[Issue] = []
    for err in validator.iter_errors(frontmatter):
        path = err.json_path or "$"
        issues.append(
            Issue(
                rule_id="schema",
                severity="hard",
                message=f"{path}: {err.message[:200]}",
            )
        )
    return issues


# ---------------------------------------------------------------------------
# Rule layer
# ---------------------------------------------------------------------------


def apply_rules(
    frontmatter: dict,
    body: str,
    matriz: dict,
    *,
    severidade: str,
    verify_evidence: bool,
) -> list[Issue]:
    """Run lib.iniciar.RULES with the documented severity overlay.

    Args:
        frontmatter: parsed YAML frontmatter mapping.
        body: markdown body text (post-frontmatter).
        matriz: optional matriz_teste mapping (may be ``{}``).
        severidade: 'hard' | 'warn' | 'off' — applies to SEVERITY_TUNABLE.
        verify_evidence: when False, C20 is skipped (D-014 opt-in).

    Returns:
        List of Issue findings with ``severity`` rewritten per the overlay.
    """
    if severidade not in ALLOWED_SEVERITIES:
        severidade = DEFAULT_SEVERIDADE

    issues: list[Issue] = []
    for rule_id, fn in RULES.items():
        # C20 is opt-in per D-014 — short-circuit before invoking the helper
        # so the rule's own default doesn't surface.
        if rule_id == "C20" and not verify_evidence:
            continue

        # Determine the effective severity for this rule.
        if rule_id in HARD_FAIL_RULES:
            effective = "hard"
        elif rule_id in SEVERITY_TUNABLE:
            if severidade == "off":
                continue  # skip the rule entirely
            effective = severidade
        else:
            # Defensive: an unknown rule id falls back to its helper's verdict.
            effective = "warn"

        result = fn(frontmatter, body, matriz, verify_evidence=verify_evidence)
        if result is None:
            continue

        # Rewrite severity per overlay — the helper's default is informational.
        issues.append(
            Issue(rule_id=result.rule_id, severity=effective, message=result.message)
        )

    return issues


# ---------------------------------------------------------------------------
# Top-level entry
# ---------------------------------------------------------------------------


def _emit_human(issues: list[Issue]) -> None:
    """Write a one-line-per-issue summary to stdout."""
    for issue in issues:
        print(f"[{issue.severity}] {issue.rule_id}: {issue.message}")
    n_hard = sum(1 for i in issues if i.severity == "hard")
    n_warn = sum(1 for i in issues if i.severity == "warn")
    print(f"summary: n_issues={len(issues)} n_hard={n_hard} n_warn={n_warn}")


def _emit_json(issues: list[Issue], exit_code: int) -> None:
    payload = {
        "issues": [asdict(i) for i in issues],
        "exit_code": exit_code,
    }
    print(json.dumps(payload, ensure_ascii=False))


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="validate_spec",
        description=(
            "External validator for context.md — schema + C1-C22 rule layer "
            "+ severity overlay (D-014)."
        ),
    )
    parser.add_argument(
        "context_md_path",
        type=Path,
        help="path to context.md (frontmatter + extended body)",
    )
    parser.add_argument(
        "--matriz",
        type=Path,
        default=None,
        help="path to matriz_teste.yaml (default: alongside context.md)",
    )
    parser.add_argument(
        "--verify-evidence",
        action="store_true",
        help="run C20 evidence-link verification (D-014 opt-in; default off)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="emit machine-readable JSON to stdout",
    )
    parser.add_argument(
        "--severity-override",
        choices=sorted(ALLOWED_SEVERITIES),
        default=None,
        help=(
            "force severidade for tunable rules (test convenience; "
            "production reads frontmatter)"
        ),
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)

    ctx_path: Path = args.context_md_path
    if not ctx_path.exists():
        print(f"missing: {ctx_path}", file=sys.stderr)
        return EXIT_MISSING

    try:
        text = ctx_path.read_text(encoding="utf-8")
        frontmatter, body = parse_frontmatter(text)
        body_sections = parse_body_sections(body)
    except yaml.YAMLError as e:
        print(f"yaml parse error: {e}", file=sys.stderr)
        return EXIT_RUNTIME
    except Exception as e:  # noqa: BLE001 — top-level surface
        print(f"runtime error: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    # Resolve matriz path: explicit flag wins, else look beside context.md.
    matriz_path = args.matriz or (ctx_path.parent / "matriz_teste.yaml")
    matriz: dict = {}
    if matriz_path.exists():
        try:
            loaded = yaml.safe_load(matriz_path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                matriz = loaded
        except yaml.YAMLError as e:
            print(f"matriz yaml parse error: {e}", file=sys.stderr)
            return EXIT_RUNTIME

    severidade = args.severity_override or read_severidade_from_body(body_sections)

    try:
        issues: list[Issue] = []
        issues += validate_schema(frontmatter)
        issues += apply_rules(
            frontmatter,
            body,
            matriz,
            severidade=severidade,
            verify_evidence=args.verify_evidence,
        )
    except Exception as e:  # noqa: BLE001 — top-level surface
        print(f"runtime error: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    has_hard = any(i.severity == "hard" for i in issues)
    exit_code = EXIT_FAIL if has_hard else EXIT_OK

    if args.json:
        _emit_json(issues, exit_code)
    else:
        _emit_human(issues)

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
