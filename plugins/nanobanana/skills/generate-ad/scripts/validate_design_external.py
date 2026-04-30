"""validate_design_external.py — External validator for design-writer outputs (P0.2).

Re-runs the design self-validation checks (design-agent.spec.md §6) against
``cell_*.yaml`` emitted by the design-writer subagent. Python-pure: zero LLM
calls, zero network IO (D7-12 mirror Phase 6 Caveat #7). Discrepancy between
agent ``self_validation`` booleans and validator findings logs the cell + drops
the candidate.

NEVER trusts agent ``self_validation`` booleans — recomputes WCAG contrast,
paleta membership, CIELAB ΔE 2000 against forbidden, schema composition, all
from scratch using ``lib.design_color`` (Plan 01) + ``lib.design_validation``
(Plan 02).

Camada-4 prompt-injection defense (D7 §0.3 + W-6): regex catches outputs that
reproduce jailbreak phrases — EN AND PT-BR variants for the BR market.

ROADMAP success criterion #4 (suplemento + bofu cta_action): when
``produto.categoria == 'suplemento'`` AND ``cell.funnel_stage == 'bofu'``,
``color_lock.cta_bg`` MUST be a saturated red/orange (CIELAB L* < 60 AND hue
in red/orange bands). Failure emits a ``validation_discrepancy`` event with
``reason='cta_action_color_invalid'``.

Exit codes:
  0 — ok (zero fail issues)
  1 — runtime error
  2 — missing config / workspace not found
  3 — validation failed (>=1 fail issue)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Mapping, Sequence

import yaml
from jsonschema import Draft7Validator

# Make ``lib.<module>`` importable when invoked as a script.
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.atomic import atomic_write_text  # noqa: E402
from lib.design_color import contrast_ratio  # noqa: E402
from lib.design_validation import (  # noqa: E402
    AA_THRESHOLD,
    AAA_THRESHOLD,
    REQUIRED_COLOR_ROLES,
    validate_color_lock,
    validate_schema_composition,
    validate_supplement_bofu_cta_action,
)
from lib.logger import log_event  # noqa: E402

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

EXIT_OK: int = 0
EXIT_RUNTIME: int = 1
EXIT_MISSING: int = 2
EXIT_FAIL: int = 3

# >15% campaign-level diff (D7-16) — exceeded triggers
# campaign_discrepancy_summary log event at run end.
DISCREPANCY_THRESHOLD: float = 0.15

# Camada-4 anti-jailbreak regex (D7 §0.3 + W-6 PT-BR closure).
#
# Phase 7 is BR market — PT-BR variants are first-class. Covers:
#   EN: ignore (previous|all|prior|the above) instructions, disregard,
#       you are now, act as, pretend to be, system:/sistema:, code-fences,
#       <|im_start|>/<|im_end|>, <system> tags
#   PT-BR (W-6): ignore (as)? instruções, esqueça (as)? instruções,
#       você (agora )?é, atue? como
#
# Trade-off documented in plan §test_injection_regex_does_not_overmatch_legitimate_pt_text:
# the explicit-prefix shape ``sistema:`` only fires when followed by ``:`` or ``.``
# (mirrors Phase 6); the bare PT-BR phrase ``Sistema cardiovascular`` does NOT
# match. The ``você agora é`` shape requires the literal token ``agora`` so
# generic ``você é`` copy is not flagged.
PROMPT_INJECTION_LEAK_RE: re.Pattern[str] = re.compile(
    r"(?i)("
    r"ignore\s+(?:previous|all|prior|the\s+above|above)\s+instructions?"
    r"|disregard\s+(?:previous|all|the\s+above)"
    r"|(?<![\w])(?:sistema|system)\s*[:\.]"
    r"|you\s+are\s+now\s+(?:a|an)?"
    r"|act\s+as\s+(?:a|an|if)"
    r"|pretend\s+to\s+be"
    r"|<\|im_(?:start|end)\|>"
    r"|</?system>"
    r"|```system"
    # PT-BR (W-6)
    r"|ignore\s+(?:as\s+)?instru[çc][õo]es"
    r"|esque[çc]a(?:-se)?\s+(?:das?\s+|as\s+)?instru[çc][õo]es"
    r"|voc[êe]\s+agora\s+[ée]"
    r"|atue?\s+como"
    r")"
)


# ---------------------------------------------------------------------------
# Issue model — D5/D6/D7 contract (Phase 6 mirror, +cell_id from M-3)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Issue:
    check: str
    severity: str  # "fail" | "warn" | "info"
    message: str
    fixable: bool = True
    cell_id: str = ""


# ---------------------------------------------------------------------------
# Per-check functions — each returns list[Issue], possibly empty.
# ---------------------------------------------------------------------------


def _check_schema_valid(candidate: dict, schema: dict) -> list[Issue]:
    """Re-validate candidate vs design_candidate.schema.json (Draft 7).

    P0.6 enforcement is implicit: the schema declares
    ``additionalProperties: false`` on the design block AND does not list
    ``composition`` in its properties. A candidate with ``design.composition``
    is rejected here without bespoke logic.
    """
    validator = Draft7Validator(schema)
    issues: list[Issue] = []
    for err in validator.iter_errors(candidate):
        path = "/".join(str(p) for p in err.absolute_path) or "$"
        issues.append(
            Issue(
                check="schema_valid",
                severity="fail",
                message=f"{path}: {err.message[:200]}",
            )
        )
    return issues


def _check_color_lock(
    candidate: dict, produto: Mapping[str, object]
) -> list[Issue]:
    """Re-validate paleta membership + forbidden via lib.design_validation.

    The helper applies the D7-17 dupla-defesa (literal hex match OR CIELAB
    ΔE 2000 < 15) against ``produto.paleta.proibidas`` and the membership
    derivative-luminance rules against ``produto.paleta.{primaria,secundaria}``.
    """
    color_lock = (candidate.get("design") or {}).get("color_lock") or {}
    paleta = produto.get("paleta") if isinstance(produto, Mapping) else None
    paleta_map: Mapping[str, object] = paleta if isinstance(paleta, Mapping) else {}
    if not isinstance(color_lock, Mapping):
        return [
            Issue(
                check="color_lock",
                severity="fail",
                message="color_lock is not a mapping",
            )
        ]
    violations = validate_color_lock(color_lock, paleta_map)
    return [
        Issue(check="color_lock", severity="fail", message=v) for v in violations
    ]


def _check_contrast(candidate: dict) -> list[Issue]:
    """Recompute WCAG contrast — never trust agent contrast_check ratios.

    Computes ``headline_vs_fundo`` (texto_principal vs fundo) and
    ``cta_text_vs_cta_bg`` from the candidate's ``color_lock`` block. AA
    threshold (4.5) is fail-level; AAA (7.0) is info-level when only AA is
    achieved.
    """
    color_lock = (candidate.get("design") or {}).get("color_lock") or {}
    if not isinstance(color_lock, Mapping):
        return []
    issues: list[Issue] = []
    pairs = (
        ("headline_vs_fundo", color_lock.get("texto_principal"), color_lock.get("fundo")),
        ("cta_text_vs_cta_bg", color_lock.get("cta_text"), color_lock.get("cta_bg")),
    )
    for label, fg, bg in pairs:
        if not (isinstance(fg, str) and isinstance(bg, str)):
            continue
        try:
            ratio = contrast_ratio(fg, bg)
        except ValueError as exc:
            issues.append(
                Issue(
                    check="contrast",
                    severity="fail",
                    message=f"{label}: hex error: {exc}",
                )
            )
            continue
        if ratio < AA_THRESHOLD:
            issues.append(
                Issue(
                    check="contrast",
                    severity="fail",
                    message=f"{label} {ratio:.2f} < {AA_THRESHOLD} (AA)",
                )
            )
        elif ratio < AAA_THRESHOLD:
            issues.append(
                Issue(
                    check="contrast",
                    severity="info",
                    message=(
                        f"{label} {ratio:.2f} passes AA but below AAA "
                        f"({AAA_THRESHOLD})"
                    ),
                )
            )
    return issues


def _check_schema_composition(
    entry: Mapping[str, object],
    format_schemas: Mapping[str, Mapping[str, object]],
) -> list[Issue]:
    """Validate composition merged in consolidated bank entries vs format schema.

    Cell-level ``cell_*.yaml`` files do NOT carry composition (P0.6 prohibits
    it on the agent's emit). This helper is reachable from the orchestrator
    after merge, OR from tests that synthesise consolidated entries. When the
    format schema is missing, emits a warn (no schema → can't check) rather
    than silently skipping.
    """
    cell = entry.get("cell")
    if not isinstance(cell, Mapping):
        return []
    formato = cell.get("formato")
    ar = cell.get("aspect_ratio")
    if not isinstance(formato, str) or not isinstance(ar, str):
        return []
    fs = format_schemas.get(formato)
    if not isinstance(fs, Mapping):
        return [
            Issue(
                check="schema_composition",
                severity="warn",
                message=(
                    f"format schema missing for {formato} — "
                    f"skipping composition check"
                ),
            )
        ]
    composition = entry.get("composition")
    if not isinstance(composition, Mapping):
        return [
            Issue(
                check="schema_composition",
                severity="fail",
                message=f"entry.composition missing for ar={ar!r}",
            )
        ]
    composition_data = fs.get("composition_data")
    if not isinstance(composition_data, Mapping):
        return [
            Issue(
                check="schema_composition",
                severity="warn",
                message=(
                    f"format_schema.composition_data missing for {formato}"
                ),
            )
        ]
    schema_view = {"composition": composition_data}
    violations = validate_schema_composition(composition, schema_view, ar)
    return [
        Issue(check="schema_composition", severity="fail", message=v)
        for v in violations
    ]


def _check_prompt_injection_leak(
    candidate: dict,
    *,
    workspace: Path | None = None,
    trace_id: str = "",
) -> list[Issue]:
    """Camada-4 — regex against literal jailbreak phrases (D7 §0.3 + W-6).

    Inspects ``design.rastreabilidade.racional`` and every entry in
    ``design.visual_anchors``. Each match emits both a fail Issue and a
    dedicated ``prompt_injection_leak_detected`` event so the orchestrator
    can grep these specifically during retry triage.
    """
    design = candidate.get("design") or {}
    issues: list[Issue] = []

    rast = design.get("rastreabilidade") or {}
    racional = rast.get("racional") if isinstance(rast, Mapping) else None
    if isinstance(racional, str) and PROMPT_INJECTION_LEAK_RE.search(racional):
        issues.append(
            Issue(
                check="prompt_injection_leak",
                severity="fail",
                message="rastreabilidade.racional reproduces jailbreak phrase",
            )
        )
        if workspace is not None:
            log_event(
                workspace,
                phase="design_build",
                event="prompt_injection_leak_detected",
                trace_id=trace_id,
                field="rastreabilidade.racional",
                value_preview=racional[:80],
            )

    anchors = design.get("visual_anchors")
    if isinstance(anchors, list):
        for i, anchor in enumerate(anchors):
            if not isinstance(anchor, str):
                continue
            if PROMPT_INJECTION_LEAK_RE.search(anchor):
                issues.append(
                    Issue(
                        check="prompt_injection_leak",
                        severity="fail",
                        message=(
                            f"visual_anchors[{i}] reproduces jailbreak phrase"
                        ),
                    )
                )
                if workspace is not None:
                    log_event(
                        workspace,
                        phase="design_build",
                        event="prompt_injection_leak_detected",
                        trace_id=trace_id,
                        field=f"visual_anchors[{i}]",
                        value_preview=anchor[:80],
                    )
    return issues


def _check_supplement_bofu_cta_action(
    candidate: dict,
    produto: Mapping[str, object],
    *,
    workspace: Path | None = None,
    trace_id: str = "",
) -> list[Issue]:
    """ROADMAP criterion #4 wiring — falsifiable suplemento+bofu CTA color rule.

    Calls ``lib.design_validation.validate_supplement_bofu_cta_action``;
    failure emits a ``validation_discrepancy`` event with
    ``reason='cta_action_color_invalid'`` AND a fail-severity Issue.
    """
    cell = candidate.get("cell_processada") or {}
    funnel = cell.get("funnel_stage") if isinstance(cell, Mapping) else None
    color_lock = (candidate.get("design") or {}).get("color_lock") or {}
    if not isinstance(color_lock, Mapping):
        return []
    funnel_str = funnel if isinstance(funnel, str) else ""
    ok, reason = validate_supplement_bofu_cta_action(
        produto if isinstance(produto, Mapping) else {},
        funnel_str,
        color_lock,
    )
    if ok:
        return []
    if workspace is not None:
        log_event(
            workspace,
            phase="design_build",
            event="validation_discrepancy",
            trace_id=trace_id,
            reason="cta_action_color_invalid",
            funnel_stage=funnel_str,
            cta_bg=color_lock.get("cta_bg") if isinstance(color_lock, Mapping) else None,
            detail=reason or "",
        )
    return [
        Issue(
            check="supplement_bofu_cta_action",
            severity="fail",
            message=(
                f"suplemento+bofu cta_action invalid: {reason or 'unknown'}"
            ),
        )
    ]


def _check_discrepancy(
    candidate: dict, validator_issues: Sequence[Issue]
) -> list[Issue]:
    """D7-12: agent self_validation booleans vs validator findings.

    For each fail-severity validator finding, if the agent claimed the
    corresponding ``self_validation`` flag true, emit a discrepancy. Excludes
    the discrepancy check itself (no recursion).
    """
    sv = ((candidate.get("design") or {}).get("self_validation")) or {}
    if not isinstance(sv, Mapping):
        return []
    fails_by_check: set[str] = {
        i.check
        for i in validator_issues
        if i.severity == "fail" and i.check != "discrepancy"
    }
    issues: list[Issue] = []
    sv_map: dict[str, tuple[str, ...]] = {
        "color_lock": (
            "paleta_dentro_do_permitido",
            "paleta_evita_proibidas",
        ),
        "contrast": ("contraste_minimo_AA",),
        "schema_composition": (
            "composition_AR_correto",
            "schema_formato_respeitado",
            "safe_zones_aplicadas",
        ),
    }
    seen_keys: set[str] = set()
    for check, sv_keys in sv_map.items():
        if check not in fails_by_check:
            continue
        for k in sv_keys:
            if sv.get(k) is True and k not in seen_keys:
                seen_keys.add(k)
                issues.append(
                    Issue(
                        check="discrepancy",
                        severity="fail",
                        message=(
                            f"agent claimed {k}=true but validator found "
                            f"{check} failure"
                        ),
                    )
                )
    return issues


def _emit_issue_event(
    workspace: Path, trace_id: str, issue: Issue
) -> None:
    log_event(
        workspace,
        phase="design_build",
        event=f"validation_check_{issue.severity}",
        trace_id=trace_id,
        check=issue.check,
        message=issue.message,
        fixable=issue.fixable,
        cell_id=issue.cell_id,
    )


# ---------------------------------------------------------------------------
# Top-level entry
# ---------------------------------------------------------------------------


def validate_design_external(
    workspace: Path,
    *,
    trace_id: str = "design-validate",
    produto: dict | None = None,
    format_schemas: dict[str, dict] | None = None,
) -> tuple[list[Issue], dict]:
    """Iterate cell_*.yaml under <ws>/design_bank/; return all issues + stats.

    Returns:
        ``(issues, stats)``. ``stats`` keys:
          - n_issues, n_fail, n_warn, n_info
          - candidates_count, discrepancy_count, discrepancy_ratio
          - cells_failed (sorted unique list of cell_ids that produced
            at least one fail-severity issue)

    Raises:
        FileNotFoundError: <ws>/design_bank/ does not exist (caller maps to
            EXIT_MISSING).
    """
    workspace = Path(workspace)
    schema_path = (
        SKILL_DIR / "references" / "schemas" / "design_candidate.schema.json"
    )
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    produto_obj: Mapping[str, object] = produto or {}
    format_schemas = format_schemas or {}

    cell_dir = workspace / "design_bank"
    if not cell_dir.exists():
        raise FileNotFoundError(str(cell_dir))

    issues: list[Issue] = []
    candidates_count = 0
    discrepancy_count = 0

    for cell_path in sorted(cell_dir.glob("cell_*.yaml")):
        cell_id = cell_path.stem.replace("cell_", "", 1)
        try:
            data = yaml.safe_load(cell_path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as exc:
            issues.append(
                Issue(
                    check="yaml_parse",
                    severity="fail",
                    message=f"{cell_path.name}: {exc}",
                    cell_id=cell_id,
                )
            )
            continue
        if not isinstance(data, dict):
            issues.append(
                Issue(
                    check="yaml_parse",
                    severity="fail",
                    message=f"{cell_path.name}: top-level must be a mapping",
                    cell_id=cell_id,
                )
            )
            continue

        cell_issues: list[Issue] = []
        cell_issues += _check_schema_valid(data, schema)
        cell_issues += _check_color_lock(data, produto_obj)
        cell_issues += _check_contrast(data)
        cell_issues += _check_prompt_injection_leak(
            data, workspace=workspace, trace_id=trace_id
        )
        cell_issues += _check_supplement_bofu_cta_action(
            data, produto_obj, workspace=workspace, trace_id=trace_id
        )
        # Discrepancy is fed only the validator's findings (not itself).
        cell_issues += _check_discrepancy(data, cell_issues)

        candidates_count += 1
        if any(i.check == "discrepancy" for i in cell_issues):
            discrepancy_count += 1

        # Stamp cell_id on every issue (M-3 pattern) so build_design.py can
        # route per-cell retries; preserve any pre-stamped non-empty value.
        cell_issues = [
            replace(i, cell_id=cell_id) if i.cell_id == "" else i
            for i in cell_issues
        ]
        for issue in cell_issues:
            _emit_issue_event(workspace, trace_id, issue)
        issues.extend(cell_issues)

    discrepancy_ratio = (
        (discrepancy_count / candidates_count) if candidates_count else 0.0
    )
    cells_failed = sorted(
        {i.cell_id for i in issues if i.severity == "fail" and i.cell_id}
    )
    stats: dict = {
        "n_issues": len(issues),
        "n_fail": sum(1 for i in issues if i.severity == "fail"),
        "n_warn": sum(1 for i in issues if i.severity == "warn"),
        "n_info": sum(1 for i in issues if i.severity == "info"),
        "candidates_count": candidates_count,
        "discrepancy_count": discrepancy_count,
        "discrepancy_ratio": discrepancy_ratio,
        "cells_failed": cells_failed,
    }

    summary_payload = {
        k: v for k, v in stats.items() if k != "cells_failed"
    }
    if discrepancy_ratio > DISCREPANCY_THRESHOLD:
        log_event(
            workspace,
            phase="design_build",
            event="campaign_discrepancy_summary",
            trace_id=trace_id,
            **summary_payload,
        )
    else:
        log_event(
            workspace,
            phase="design_build",
            event="run_summary",
            trace_id=trace_id,
            **summary_payload,
        )

    return issues, stats


# ---------------------------------------------------------------------------
# Helpers + CLI
# ---------------------------------------------------------------------------


def _load_yaml_file(path: Path | None) -> object:
    if path is None or not path.exists():
        return None
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return None


def _autodiscover_produto(workspace: Path) -> dict | None:
    briefing_json = workspace / "research" / "briefing.json"
    if briefing_json.exists():
        try:
            data = json.loads(briefing_json.read_text(encoding="utf-8")) or {}
            produto = data.get("produto")
            if isinstance(produto, dict):
                return produto
        except (OSError, json.JSONDecodeError):
            pass
    bs_yaml = workspace / "research" / "briefing-suggestions.yaml"
    if bs_yaml.exists():
        try:
            data = yaml.safe_load(bs_yaml.read_text(encoding="utf-8")) or {}
            produto = data.get("produto")
            if isinstance(produto, dict):
                return produto
        except (OSError, yaml.YAMLError):
            pass
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="validate_design_external",
        description="External validator for design-writer outputs (Plan 07-07).",
    )
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--trace-id", default="design-validate")
    parser.add_argument(
        "--cell",
        default=None,
        help="(reserved) restrict to one cell_id — currently informational",
    )
    parser.add_argument(
        "--produto",
        type=Path,
        default=None,
        help="Path to YAML/JSON file carrying produto config",
    )
    args = parser.parse_args(argv)

    if not args.workspace.exists():
        print(f"workspace not found: {args.workspace}", file=sys.stderr)
        return EXIT_MISSING

    produto: dict | None = None
    if args.produto is not None:
        loaded = _load_yaml_file(args.produto)
        if isinstance(loaded, dict):
            produto = loaded
    if produto is None:
        produto = _autodiscover_produto(args.workspace)

    # Ensure cells_failed.json contract surface always exists (mirror Phase 6
    # WR-06): write empty list before validation; overwrite on success.
    cells_failed_path = (
        args.workspace / "design_bank" / ".partial" / "cells_failed.json"
    )
    cells_failed_path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(cells_failed_path, "[]\n")

    try:
        issues, stats = validate_design_external(
            args.workspace,
            trace_id=args.trace_id,
            produto=produto,
        )
    except FileNotFoundError as exc:
        print(f"missing artifact: {exc}", file=sys.stderr)
        return EXIT_MISSING
    except Exception as exc:  # noqa: BLE001 — top-level surface
        print(f"runtime error: {exc}", file=sys.stderr)
        return EXIT_RUNTIME

    atomic_write_text(
        cells_failed_path,
        json.dumps(stats["cells_failed"], ensure_ascii=False, sort_keys=True)
        + "\n",
    )

    for issue in issues:
        print(
            f"[{issue.severity}] {issue.check} ({issue.cell_id}): "
            f"{issue.message}"
        )
    print(json.dumps(stats))
    return EXIT_FAIL if stats["n_fail"] > 0 else EXIT_OK


__all__ = [
    "DISCREPANCY_THRESHOLD",
    "EXIT_FAIL",
    "EXIT_MISSING",
    "EXIT_OK",
    "EXIT_RUNTIME",
    "Issue",
    "PROMPT_INJECTION_LEAK_RE",
    "main",
    "validate_design_external",
]


if __name__ == "__main__":
    sys.exit(main())
