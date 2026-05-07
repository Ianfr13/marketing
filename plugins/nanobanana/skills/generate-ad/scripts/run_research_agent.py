#!/usr/bin/env python3
"""run_research_agent.py — Orchestrator entry point for /generate-ad pesquisar.

Plan 05-09 / Phase 5. The Skill subcommand wires `pesquisar` to two calls of
this script (D5-08 lifecycle):

  1. `--mode bootstrap` — first invocation:
       - bootstraps workspace via lib.workspace.bootstrap
       - reads operator briefing from --briefing-json
       - renders <ws>/research/.partial/initial_briefing.md
       - exits 0; the Skill (operator-level Claude Code) then dispatches
         Task(subagent_type="voice-researcher", prompt=<file content>)

  2. `--mode finalize` — second invocation, after subagente claims completion:
       - asserts the 7 expected outputs exist in <ws>/research/
       - runs validate_research_external.py (subprocess) on the workspace
       - on validator pass: lib.research_cache.save (gated by cache_safe)
       - on validator fail with no prior retry: writes retry_briefing.md and
         exits 4 (signal to Skill: re-dispatch Task once)
       - on validator fail with retry already attempted: exits 3 (humano decide)

D-023 invariant: this script does NOT call the Anthropic API. The Skill
itself dispatches Task; this Python is the I/O wrapper.

Exit codes:
  0 — ok
  1 — runtime error
  2 — missing config / outputs
  3 — validator failed AFTER 1 retry (humano decide)
  4 — validator failed; retry signal to Skill (re-dispatch Task with
      retry_briefing.md as prompt)
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Callable, Optional

# Day shape used both by --day validation and by the inferred-from-path
# fallback in _run_bootstrap. WR-07.
_DAY_RE = re.compile(r"\d{4}-\d{2}-\d{2}")

# ---------------------------------------------------------------------------
# sys.path bootstrap — let `lib.*` imports work regardless of how the script
# is invoked (`python scripts/run_research_agent.py`, `python -m scripts.run_research_agent`,
# or imported directly from tests).
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

import yaml  # noqa: E402

from lib.atomic import atomic_write_text  # noqa: E402
from lib.conventions import now_iso  # noqa: E402
from lib.logger import log_event  # noqa: E402
from lib.pipeline_state import PipelineState  # noqa: E402
from lib.research_cache import (  # noqa: E402
    CacheUnsafe,
    RESEARCH_GLOBAL_DIR,
    save as cache_save,
)
from lib.workspace import bootstrap as ws_bootstrap  # noqa: E402

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

EXIT_OK: int = 0
EXIT_RUNTIME: int = 1
EXIT_MISSING: int = 2
EXIT_FAIL: int = 3
EXIT_RETRY: int = 4

REQUIRED_OUTPUTS: tuple[str, ...] = (
    "voz_cliente.yaml",
    "objecoes-mapeadas.yaml",
    "concorrencia.yaml",
    "vocabulario.yaml",
    "metaforas.txt",
    "research-report.md",
    "briefing-suggestions.yaml",
)

SPEC_REL_PATH: str = (
    "plugins/nanobanana/skills/generate-ad/references/research-agent.spec.md"
)

# Cache validity window — research-agent.spec.md §3.9 / D5-14: 90 days.
CACHE_VALIDITY_DAYS: int = 90


# ---------------------------------------------------------------------------
# Briefing rendering
# ---------------------------------------------------------------------------


def _load_cache_index(
    ws: Path | None = None,
    *,
    trace_id: str | None = None,
) -> dict[str, str]:
    """Walk references/research_global/ and return {slug: cache_validade}.

    WR-05: corrupt YAML entries are skipped (so a single bad file does not
    take down the briefing render) but now emit a `cache_index_skip`
    research.jsonl event so the operator notices the rot rather than
    silently proceeding with a smaller cache index.
    """
    if not RESEARCH_GLOBAL_DIR.exists():
        return {}
    out: dict[str, str] = {}
    for f in RESEARCH_GLOBAL_DIR.glob("*.yaml"):
        try:
            d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
            out[f.stem] = str(d.get("cache_validade", "?"))
        except Exception as exc:  # noqa: BLE001 — corrupted cache entry: skip
            if ws is not None:
                try:
                    log_event(
                        ws, phase="research", event="cache_index_skip",
                        trace_id=trace_id, file=str(f),
                        error=type(exc).__name__, message=str(exc),
                    )
                except Exception:  # pragma: no cover — never fail the bootstrap on log
                    pass
            continue
    return out


def _existing_raw_canais(ws: Path) -> list[str]:
    """List <canal>.json files already on disk under <ws>/research/raw/.

    These are channels the agent must NOT re-scrape (resume semantics, D5-09).
    """
    raw_dir = ws / "research" / "raw"
    if not raw_dir.exists():
        return []
    return sorted(f.name for f in raw_dir.glob("*.json"))


def render_initial_briefing(
    briefing: dict[str, Any], cache_index: dict[str, str], ws: Path
) -> str:
    """Render the markdown briefing the Skill copies into Task prompt.

    Sections (PT-BR):
      - Identidade do subagente + referência à spec
      - Inputs (briefing fields)
      - Constraints inegociáveis ($25 cap, LGPD, dedup, bucket floor)
      - Cache disponível (se houver entradas em research_global/)
      - Trabalho parcial detectado (raw/<canal>.json existentes)
      - Outputs esperados (7 arquivos)
      - Workflow (passos numerados)
    """
    produto = briefing.get("produto") or {}
    lines: list[str] = [
        "# Briefing Inicial — voice-researcher",
        "",
        "## Você é o subagente voice-researcher.",
        f"Leia `{SPEC_REL_PATH}` por inteiro antes de começar.",
        "",
        "## Inputs",
        f"- Nicho: {briefing.get('nicho', '?')}",
        f"- Produto: {produto.get('nome', '?')} "
        f"({produto.get('categoria', '?')}, {produto.get('marca', '?')})",
        f"- Público-alvo: {briefing.get('publico_alvo', '?')}",
        f"- Profundidade: {briefing.get('profundidade', 'standard')}",
        f"- Slug da campanha: {briefing.get('campanha_slug', '?')}",
        f"- Workspace: {ws}",
        "",
        "## Constraints inegociáveis",
        "- Custo cap: $20 Apify + $5 Gemini = $25 total por campanha",
        "- LGPD strip aplicado pelos scripts (lib.pii_filter) — quote com "
        "CPF/email/telefone é REMOVIDA, não strip parcial",
        "- Dedup cosine ≥ 0.92 via Gemini embedding-004 (D-009)",
        "- Bucket floor: cada bucket de sentimento ≥ 60% do target "
        "(dor 50, desejo 30, objecao 30, prova-social 20, mito 15)",
        "- Cache: cache_safe=true E cache_validade > hoje E pipeline_version atual",
        "- Idioma: PT-BR apenas (PT-PT flagged via langdetect)",
        "",
    ]

    if cache_index:
        lines.append("## Cache disponível (references/research_global/)")
        for slug, validade in sorted(cache_index.items()):
            lines.append(f"- `{slug}.yaml` — válido até {validade}")
        lines.append("")

    existing_raw = _existing_raw_canais(ws)
    if existing_raw:
        lines.append("## Trabalho parcial detectado (resume)")
        for fname in existing_raw:
            lines.append(
                f"- `research/raw/{fname}` já existe — canal cacheado, "
                "NÃO re-rodar Apify para esse canal"
            )
        lines.append("")

    lines.append("## Outputs esperados (escreva via Write tool)")
    for fname in REQUIRED_OUTPUTS:
        lines.append(f"- `{ws}/research/{fname}`")
    lines.append("")

    lines += [
        "## Workflow",
        "1. Cache check: `Read references/research_global/<slug>.yaml` — "
        "se válido, herdar vocabulário/metáforas/objeções; pular para passo 6.",
        "2. Exploração inicial (3 WebSearch em PT-BR para descobrir subreddits, "
        "comunidades, ângulos de discussão).",
        "3. Gere `research-config.yaml` listando canais + actor IDs + parâmetros.",
        f"4. Bash: python {SPEC_REL_PATH.replace('references/research-agent.spec.md', 'scripts/research_voice.py')} "
        f"--workspace {ws} --config {ws}/research-config.yaml",
        f"5. Bash: python {SPEC_REL_PATH.replace('references/research-agent.spec.md', 'scripts/classify_quotes.py')} "
        f"--workspace {ws}",
        "6. Sintetize os 7 arquivos de output (Write tool, atomic).",
        "7. Self-validation: aplique os 10 checks da spec §6 antes de reportar.",
        f"8. Bash: python {SPEC_REL_PATH.replace('references/research-agent.spec.md', 'scripts/validate_research_external.py')} "
        f"--workspace {ws}",
        "9. Reporte ao operador no formato spec §11.1 (quotes, buckets, "
        "personas, objeções, custo, alertas, próximo passo).",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Finalize helpers
# ---------------------------------------------------------------------------


def _missing_outputs(ws: Path) -> list[str]:
    return [f for f in REQUIRED_OUTPUTS if not (ws / "research" / f).exists()]


def _retry_count(ws: Path) -> int:
    p = ws / "research" / ".partial" / "retry_count.txt"
    if not p.exists():
        return 0
    try:
        return int(p.read_text().strip())
    except Exception:  # noqa: BLE001
        return 0


def _bump_retry(ws: Path) -> None:
    p = ws / "research" / ".partial" / "retry_count.txt"
    p.parent.mkdir(parents=True, exist_ok=True)
    n = _retry_count(ws) + 1
    atomic_write_text(p, str(n))


def _default_validator(ws: Path) -> int:
    """Subprocess call to validate_research_external.py.

    Used as the default `validator_runner` in main(); tests inject lambdas
    instead so we never shell out under pytest.
    """
    return subprocess.call([
        sys.executable,
        str(SCRIPT_DIR / "validate_research_external.py"),
        "--workspace", str(ws),
    ])


def _saved_briefing_path(ws: Path) -> Path:
    return ws / "research" / ".partial" / "briefing.json"


def _resolve_trace_id_default(ws: Path) -> str:
    """Derive the default trace_id from pipeline_state.trace_id_root.

    Plan 05.1-03 (WIRING_GAP-7): when --trace-id is not passed, this
    function derives it from the workspace's `pipeline_state.trace_id_root`
    with a `-research` suffix (so design/build/run/validate can chain
    similar suffixes later).

    Returns the legacy literal `"research-orchestrator"` if
    pipeline_state.json is missing, corrupted, or doesn't carry a
    `trace_id_root` field. Failures are swallowed — the function never
    raises; the caller decides how to surface the degraded state via
    audit events.
    """
    legacy = "research-orchestrator"
    try:
        state = PipelineState.read(ws).data
    except Exception:  # noqa: BLE001 — corrupt/missing state must not crash
        return legacy
    root = state.get("trace_id_root")
    if not isinstance(root, str) or not root:
        return legacy
    return f"{root}-research"


# ---------------------------------------------------------------------------
# Public main
# ---------------------------------------------------------------------------


def main(
    argv: list[str] | None = None,
    *,
    validator_runner: Optional[Callable[[Path], int]] = None,
) -> int:
    parser = argparse.ArgumentParser(
        prog="run_research_agent",
        description="Orchestrator for /generate-ad pesquisar (D5-08).",
    )
    parser.add_argument(
        "--mode", choices=["bootstrap", "finalize"], required=True,
        help="bootstrap renders prompt; finalize validates + saves cache",
    )
    parser.add_argument(
        "--workspace", required=True, type=Path,
        help="campaign workspace path (<root>/<day>/<slug>/)",
    )
    parser.add_argument(
        "--briefing-json", type=Path, default=None,
        help="path to JSON file with operator briefing (bootstrap only)",
    )
    parser.add_argument(
        "--day", default=None,
        help="day part of workspace path (defaults to today UTC)",
    )
    parser.add_argument(
        "--trace-id", default=None,
        help=(
            "trace_id propagated into jsonl events; defaults to "
            "<pipeline_state.trace_id_root>-research, falling back to "
            "'research-orchestrator' if pipeline_state.json is unreadable"
        ),
    )
    args = parser.parse_args(argv)

    # Plan 05.1-03 (WIRING_GAP-7): resolve --trace-id default from
    # pipeline_state.trace_id_root with safe fallback.
    if args.trace_id is None:
        args.trace_id = _resolve_trace_id_default(args.workspace)
        if args.trace_id == "research-orchestrator":
            # Best-effort observability — only emit if the workspace exists.
            # In _run_bootstrap pre-write the workspace dir might not yet
            # exist, so silence-on-error.
            try:
                log_event(
                    args.workspace, phase="research",
                    event="trace_id_default_fallback",
                    trace_id=args.trace_id,
                    reason="pipeline_state_unreadable",
                )
            except Exception:  # noqa: BLE001
                pass

    if args.mode == "bootstrap":
        return _run_bootstrap(args)
    # finalize
    return _run_finalize(args, validator_runner=validator_runner or _default_validator)


def _run_bootstrap(args) -> int:
    if args.briefing_json is None or not args.briefing_json.exists():
        print("missing --briefing-json", file=sys.stderr)
        return EXIT_MISSING
    try:
        briefing = json.loads(args.briefing_json.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"runtime: cannot parse briefing-json: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    slug = briefing.get("campanha_slug")
    if not slug:
        print("missing campanha_slug in briefing", file=sys.stderr)
        return EXIT_MISSING

    # Workspace path: --workspace points to <root>/<day>/<slug>/
    # bootstrap takes (workspace_root, slug, day). Derive root + day.
    ws_arg: Path = args.workspace
    if args.day is not None:
        day = args.day
        workspace_root = ws_arg.parent.parent
    else:
        # WR-07: previously this branch always took ws_arg.parent.name as
        # `day` and parent.parent as the root, even when the path was
        # relative (`./creatina-test`) or shaped wrong (`/foo/bar`). That
        # silently bootstrapped the workspace at the wrong location with a
        # bogus day label like "bar". Now we require the inferred segment
        # to look like YYYY-MM-DD; otherwise the operator gets a clear
        # actionable error.
        inferred_day = ws_arg.parent.name
        if not _DAY_RE.fullmatch(inferred_day):
            print(
                f"--day omitted and {inferred_day!r} (parent of "
                f"{ws_arg!s}) is not in YYYY-MM-DD shape — pass --day "
                f"explicitly or invoke with the canonical workspace "
                f"layout <root>/<YYYY-MM-DD>/<slug>/",
                file=sys.stderr,
            )
            return EXIT_MISSING
        day = inferred_day
        workspace_root = ws_arg.parent.parent

    try:
        ws = ws_bootstrap(workspace_root=workspace_root, slug=slug, day=day)
    except Exception as e:  # noqa: BLE001
        print(f"runtime: workspace bootstrap failed: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    (ws / "research" / ".partial").mkdir(parents=True, exist_ok=True)
    # Persist the briefing JSON so finalize can re-read it (for retry render).
    atomic_write_text(_saved_briefing_path(ws), json.dumps(briefing, ensure_ascii=False, indent=2))

    text = render_initial_briefing(
        briefing, _load_cache_index(ws, trace_id=args.trace_id), ws
    )
    out_path = ws / "research" / ".partial" / "initial_briefing.md"
    atomic_write_text(out_path, text)

    log_event(
        ws, phase="research", event="bootstrap_complete",
        trace_id=args.trace_id, slug=slug,
    )
    print(f"briefing written to {out_path}")
    return EXIT_OK


def _run_finalize(args, *, validator_runner: Callable[[Path], int]) -> int:
    ws: Path = args.workspace
    if not ws.exists():
        print(f"missing workspace: {ws}", file=sys.stderr)
        return EXIT_MISSING

    missing = _missing_outputs(ws)
    if missing:
        print(f"missing outputs: {missing}", file=sys.stderr)
        log_event(
            ws, phase="research", event="finalize_missing_outputs",
            trace_id=args.trace_id, missing=missing,
        )
        return EXIT_MISSING

    # Run validator — exit 0 means pass; non-zero means fail.
    try:
        result_code = validator_runner(ws)
    except Exception as e:  # noqa: BLE001
        print(f"runtime: validator crashed: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    if result_code == 0:
        return _on_validator_pass(ws, trace_id=args.trace_id)

    # Validator failed — retry policy (max 1 retry; D5-08 #6).
    return _on_validator_fail(ws, trace_id=args.trace_id)


def _mutate_phase_1_research_status(
    ws: Path, *, status: str, trace_id: str
) -> None:
    """Mutate phases.phase_1_research.status under PipelineState.transaction.

    Mirrors `scripts/build_copy.py:_mutate_pipeline_state` (D-028, D-031).
    Failures are logged but never re-raised — the validator outcome is
    the source of truth for the operator. Phase 5.1 closure: WIRING_GAP-1
    (research finalize) + WIRING_GAP-7 (trace_id default).
    """
    assert status in ("completed", "failed", "in_progress"), status
    try:
        with PipelineState.transaction(
            ws, holder_label="research-orchestrator"
        ) as txn:
            phases = txn.data.setdefault("phases", {})
            phase = phases.setdefault("phase_1_research", {"status": "pending"})
            phase["status"] = status
            ts = now_iso()
            phase.setdefault("started", ts)
            phase["ended"] = ts
    except Exception as e:  # noqa: BLE001 — never mask validator outcome
        log_event(
            ws, phase="research",
            event="pipeline_state_mutation_failed",
            trace_id=trace_id, error=str(e),
            error_type=type(e).__name__,
            target_status=status,
        )


def _on_validator_pass(ws: Path, *, trace_id: str) -> int:
    """Validator passed: attempt cache save (gated by cache_safe in lib.research_cache)."""
    # Phase 5.1 closure: validator pass is the authoritative success
    # signal — mark phase_1_research completed atomically BEFORE any
    # cache-resolution branching so all validator-pass return paths
    # (including cache_skip_*) leave the canonical state coherent.
    _mutate_phase_1_research_status(ws, status="completed", trace_id=trace_id)

    voz_path = ws / "research" / "voz_cliente.yaml"
    try:
        voz = yaml.safe_load(voz_path.read_text(encoding="utf-8")) or {}
    except Exception as e:  # noqa: BLE001
        print(f"runtime: cannot parse voz_cliente.yaml: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    # Resolve slug — first try saved briefing.json, fall back to research_run_id.
    slug = None
    bp = _saved_briefing_path(ws)
    if bp.exists():
        try:
            slug = json.loads(bp.read_text(encoding="utf-8")).get("campanha_slug")
        except Exception:  # noqa: BLE001
            pass
    if not slug:
        # research_run_id pattern: VR-YYYY-MM-DD-<slug>
        rrid = voz.get("research_run_id", "") or ""
        if rrid.startswith("VR-") and rrid.count("-") >= 4:
            # VR-YYYY-MM-DD-slug → split off first 4 dashes
            parts = rrid.split("-", 4)
            if len(parts) == 5:
                slug = parts[4]

    # WR-08: validate the slug shape inline. Previously a malformed
    # research_run_id like "VR-2026-04-29-" produced an empty slug here,
    # which then crashed inside cache_save under assert_valid_slug and
    # got swallowed by the bare `except Exception` below as a generic
    # cache_skip_error — operator never saw the actual reason. Now we
    # emit an explicit cache_skip_invalid_slug event with the offending
    # value before hitting cache_save.
    _SLUG_RE = re.compile(r"[a-z0-9][a-z0-9-]*")
    if slug and not _SLUG_RE.fullmatch(slug):
        log_event(
            ws, phase="research", event="cache_skip_invalid_slug",
            trace_id=trace_id, attempted_slug=slug,
        )
        return EXIT_OK

    if not slug:
        log_event(
            ws, phase="research", event="cache_skip_no_slug",
            trace_id=trace_id,
        )
        return EXIT_OK

    # voz_cliente.yaml on disk has additionalProperties:false, so cache_validade
    # is NOT in it. Inject it here for the research_global write — research_global
    # schema requires it. Default window is 90 days from today (D5-14).
    voz_for_cache = dict(voz)
    if "cache_validade" not in voz_for_cache:
        voz_for_cache["cache_validade"] = (
            date.today() + timedelta(days=CACHE_VALIDITY_DAYS)
        ).isoformat()

    try:
        cache_save(slug, voz_for_cache)
        log_event(
            ws, phase="research", event="cache_saved",
            trace_id=trace_id, slug=slug,
        )
    except CacheUnsafe as e:
        log_event(
            ws, phase="research", event="cache_skip_unsafe",
            trace_id=trace_id, reason=str(e),
        )
    except Exception as e:  # noqa: BLE001 — schema validation, etc.
        log_event(
            ws, phase="research", event="cache_skip_error",
            trace_id=trace_id, reason=str(e),
        )

    log_event(
        ws, phase="research", event="finalize_complete",
        trace_id=trace_id,
    )
    return EXIT_OK


def _on_validator_fail(ws: Path, *, trace_id: str) -> int:
    """Validator failed: write retry_briefing if first attempt; else exit 3."""
    attempts = _retry_count(ws)
    if attempts >= 1:
        # Phase 5.1 closure: retry exhausted → mark phase_1_research failed.
        _mutate_phase_1_research_status(ws, status="failed", trace_id=trace_id)
        log_event(
            ws, phase="research", event="finalize_failed_retry_exhausted",
            trace_id=trace_id, attempts=attempts,
        )
        return EXIT_FAIL  # 3 — no more retries

    _bump_retry(ws)

    # Re-render briefing with a RETRY suffix so the subagente sees what failed.
    bp = _saved_briefing_path(ws)
    briefing: dict[str, Any] = {}
    if bp.exists():
        try:
            briefing = json.loads(bp.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            briefing = {}

    body = render_initial_briefing(
        briefing, _load_cache_index(ws, trace_id=trace_id), ws
    )
    body += (
        "\n\n## RETRY: validador externo falhou na primeira tentativa.\n"
        "- Releia stdout do validador (.log/research.jsonl, eventos "
        "`validation_check_fail` e `validation_discrepancy`).\n"
        "- Corrija os arquivos sintetizados (não apenas o relatório de "
        "self-validation — o validador re-checa do disco, conforme D-015).\n"
        "- Re-execute do passo 6 do workflow original.\n"
    )
    retry_path = ws / "research" / ".partial" / "retry_briefing.md"
    atomic_write_text(retry_path, body)

    log_event(
        ws, phase="research", event="finalize_retry_requested",
        trace_id=trace_id, retry_briefing=str(retry_path),
    )
    return EXIT_RETRY  # 4


if __name__ == "__main__":
    sys.exit(main())
