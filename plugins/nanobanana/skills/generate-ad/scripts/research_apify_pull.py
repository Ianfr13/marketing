#!/usr/bin/env python3
"""research_apify_pull.py — orphan-dataset ingest CLI (Plan 08.5-02).

Closes PESQUISAR-GAPS G1 (raw files never materialized), G6 (cost not
registered retroactively), and BUG-3 (no fallback when actors 404).

Use case: when ``research_voice.py`` aborts midway (stale actor IDs returning
404, transient infra failures, etc.), a subagent or operator may keep paid
Apify dataset runs that never made it to ``<ws>/research/raw/<canal>.json``
— the agent dry-run on 2026-05-07 produced 4 SUCCEEDED runs ($0.45 actual
cost) that ``pipeline_state.cost_usd`` never saw because nothing called
``SyncExternalGuard.charge``.

This script materializes one such dataset into the workspace in the **exact**
shape ``research_voice.run_apify_scrape`` emits, applies
``lib.pii_filter.scrub_quotes`` (LGPD hard gate) BEFORE atomic_write, and
charges the retroactive cost server-side via
``RATE_USD_PER_UNIT[canal] × len(items)`` (mirrors BL-02 closure: actor reply
is advisory only, never billed).

Idempotency: if ``<ws>/research/raw/<canal>.json`` already exists, emits a
``cache_hit_local`` event and returns ``EXIT_OK`` without re-charging.

Invocation::

    python scripts/research_apify_pull.py \\
        --workspace /path/to/ws \\
        --canal reddit \\
        --dataset-id gC8VH2zW37gWcClGw \\
        [--trace-id <kebab-id>]

Tests inject ``dataset_factory`` (replaces the production
``ApifyClient(...).dataset(did).list_items().items`` call) and ``guard_factory``
(replaces ``SyncExternalGuard(workspace, DEFAULT_GUARD_CONFIG)``); see
``tests/research/test_research_apify_pull.py``.

Exit codes (mirrors ``research_voice.py`` convention):
  0  — success
  1  — runtime error
  2  — missing config / env / fixture / unknown canal
  3  — budget exceeded / circuit breaker open
"""
from __future__ import annotations

import argparse
import json
import sys
import traceback
from decimal import Decimal
from pathlib import Path
from typing import Any, Callable, Optional

# ---------------------------------------------------------------------------
# sys.path bootstrap — let `lib.*` and `scripts.research_voice` imports work
# regardless of how the script is invoked.
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
for _p in (str(SKILL_DIR), str(SCRIPT_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from lib.api_secrets import MissingSecretError, require_env  # noqa: E402
from lib.atomic import atomic_write_text  # noqa: E402
from lib.errors import BudgetExceeded, CircuitBreakerOpen  # noqa: E402
from lib.external_guard import SyncExternalGuard  # noqa: E402
from lib.locks import workspace_lock  # noqa: E402
from lib.logger import log_event  # noqa: E402
from lib.pii_filter import scrub_quotes  # noqa: E402
from lib.research_sources import ACTORS, RATE_USD_PER_UNIT  # noqa: E402

# Reuse — never duplicate — quote normalisation + exit codes from
# research_voice. classify_quotes is the single source of truth for
# DEFAULT_GUARD_CONFIG (research_voice does not export it).
from research_voice import (  # noqa: E402
    EXIT_BUDGET,
    EXIT_MISSING,
    EXIT_OK,
    EXIT_RUNTIME,
    _normalize_quote,
    filter_pt_quotes,
)
from classify_quotes import DEFAULT_GUARD_CONFIG  # noqa: E402


# ---------------------------------------------------------------------------
# Core ingest
# ---------------------------------------------------------------------------


def pull_dataset(
    workspace: Path,
    canal: str,
    dataset_id: str,
    *,
    dataset_factory: Callable[[str], list[dict]],
    guard: Any,
    trace_id: str,
) -> dict:
    """Materialize one Apify dataset into ``<ws>/research/raw/<canal>.json``.

    Steps (parallel structure to ``research_voice.run_apify_scrape``):

      0. Idempotency: if the per-canal output already exists, emit
         ``cache_hit_local`` and return early — NO charge, NO disk write.
      1. Validate canal is in ``ACTORS`` (single source of truth).
      2. Emit ``dataset_pull_started``.
      3. ``items = dataset_factory(dataset_id)`` — production wires this to
         the real Apify SDK; tests inject a closure over a fixture.
      4. If empty: emit ``dataset_empty``, write zero-quote payload, skip
         the charge (no work happened).
      5. Otherwise: normalize via ``_normalize_quote``, run ``scrub_quotes``
         (PII strip BEFORE disk write — LGPD hard gate), charge server-
         derived cost (``RATE_USD_PER_UNIT[canal] × len(items)``).
      6. Atomic write under workspace flock.
      7. Emit ``dataset_pull_completed``.

    Returns a small summary dict ``{canal, n_kept, removed, cost}``. The
    full payload is what gets persisted on disk.

    Raises:
      ValueError: unknown canal (caller maps to EXIT_MISSING).
      CircuitBreakerOpen / BudgetExceeded: propagate (caller → EXIT_BUDGET).
      Anything else: propagates (caller → EXIT_RUNTIME with traceback log).
    """
    out_path = workspace / "research" / "raw" / f"{canal}.json"

    # Step 0 — idempotency check (must run BEFORE the canal validation so a
    # stale on-disk file is honoured even if the canal is later removed
    # from ACTORS; in practice ACTORS is stable so order is moot).
    if out_path.exists():
        log_event(workspace, phase="research", event="cache_hit_local",
                  trace_id=trace_id, canal=canal)
        existing = json.loads(out_path.read_text(encoding="utf-8"))
        return {
            "canal": canal,
            "n_kept": existing.get("n_aceitos", 0),
            "removed": existing.get("n_quotes_removidas_lgpd", 0),
            "cost": existing.get("cost_usd", "0.0000"),
            "cache_hit": True,
        }

    # Step 1 — canal whitelist.
    if canal not in ACTORS:
        raise ValueError(f"unknown canal {canal!r} (not in ACTORS mapping)")
    actor_id = ACTORS[canal]

    # Step 2.
    log_event(workspace, phase="research", event="dataset_pull_started",
              trace_id=trace_id, canal=canal, dataset_id=dataset_id)

    # Step 3 — fetch.
    raw_items = dataset_factory(dataset_id)
    items: list[dict] = list(raw_items) if raw_items is not None else []
    n_brutos = len(items)

    # Step 4 — empty-dataset short circuit. Write a zero-quote payload so
    # downstream tooling sees a real artefact (not a missing file) and
    # emit a loud event so the operator knows the actor returned nothing.
    if n_brutos == 0:
        log_event(
            workspace, phase="research", event="dataset_empty",
            trace_id=trace_id, canal=canal, dataset_id=dataset_id,
            message=("dataset returned 0 items — check Apify run status / "
                     "dataset_id"),
        )
        payload = {
            "canal": canal,
            "actor": actor_id,
            "n_brutos": 0,
            "n_quotes_removidas_idioma": 0,
            "n_aceitos": 0,
            "n_quotes_removidas_lgpd": 0,
            "cost_usd": "0.0000",
            "trace_id": trace_id,
            "quotes": [],
        }
        with workspace_lock(workspace, blocking=True):
            atomic_write_text(
                out_path,
                json.dumps(payload, ensure_ascii=False, indent=2),
            )
        log_event(workspace, phase="research", event="dataset_pull_completed",
                  trace_id=trace_id, canal=canal, n_kept=0, n_brutos=0,
                  removed=0, cost_usd="0.0000")
        return {"canal": canal, "n_kept": 0, "removed": 0, "cost": "0.0000"}

    # Step 5 — normalize + langdetect (Plan 08.5-03 BUG-7) + PII strip.
    normalized = [
        q for q in (_normalize_quote(canal, it) for it in items) if q is not None
    ]
    pt_kept, n_idioma_removed = filter_pt_quotes(normalized)
    kept, removed = scrub_quotes(pt_kept)
    log_event(workspace, phase="research", event="pii_stripped",
              trace_id=trace_id, canal=canal, removed=removed, kept=len(kept))

    # Server-derived cost (BL-02): RATE × n_items, bills retroactively.
    cost = (Decimal(n_brutos) * RATE_USD_PER_UNIT[canal]).quantize(
        Decimal("0.0001")
    )

    # Charge through the guard surface — same call shape as research_voice,
    # so circuit breaker / budget cap behaviours are identical.
    with guard.rate_limit_sync("apify"):
        guard.charge(provider="apify", amount_usd=cost,
                     phase="phase_1_research", trace_id=trace_id)

    # Step 6 — atomic write under workspace flock (mirrors WR-06).
    payload = {
        "canal": canal,
        "actor": actor_id,
        "n_brutos": n_brutos,
        "n_quotes_removidas_idioma": n_idioma_removed,
        "n_aceitos": len(kept),
        "n_quotes_removidas_lgpd": removed,
        "cost_usd": f"{cost:.4f}",
        "trace_id": trace_id,
        "quotes": kept,
    }
    with workspace_lock(workspace, blocking=True):
        atomic_write_text(
            out_path,
            json.dumps(payload, ensure_ascii=False, indent=2),
        )

    # Step 7.
    log_event(workspace, phase="research", event="dataset_pull_completed",
              trace_id=trace_id, canal=canal, n_kept=len(kept),
              n_brutos=n_brutos, removed=removed, cost_usd=f"{cost:.4f}")
    return {"canal": canal, "n_kept": len(kept), "removed": removed,
            "cost": f"{cost:.4f}"}


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------


def _resolve_default_trace_id(workspace: Path) -> str:
    """Resolve --trace-id default via lib.trace_id (Phase 8.3-01 helper).

    Falls back to the legacy literal if the helper or pipeline_state.json
    is unavailable / unreadable. Mirrors research_voice's fallback so a
    pipeline run without bootstrapped state still produces a stable id.
    """
    try:
        from lib.trace_id import resolve_default

        return resolve_default(workspace, "research")
    except Exception:
        return "research-orchestrator"


def main(
    argv: Optional[list[str]] = None,
    *,
    dataset_factory: Optional[Callable[[str], list[dict]]] = None,
    guard_factory: Optional[Callable[[Path], Any]] = None,
) -> int:
    """CLI entry point. Returns one of EXIT_OK / EXIT_RUNTIME / EXIT_MISSING /
    EXIT_BUDGET.

    Tests inject ``dataset_factory`` (a callable taking ``dataset_id`` and
    returning ``list[dict]``) and ``guard_factory`` (``Path -> guard``) to
    bypass the production env-var lookup and SDK import.
    """
    parser = argparse.ArgumentParser(prog="research_apify_pull.py")
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--canal", required=True)
    parser.add_argument("--dataset-id", required=True, dest="dataset_id")
    parser.add_argument("--trace-id", default=None, dest="trace_id")
    args = parser.parse_args(argv)

    workspace: Path = args.workspace
    canal: str = args.canal
    dataset_id: str = args.dataset_id

    # Whitelist canal up front so unknown values exit with the actionable
    # EXIT_MISSING (operator typo / supports only the locked ACTORS list).
    if canal not in ACTORS:
        print(
            f"unknown canal {canal!r}; expected one of {sorted(ACTORS)}",
            file=sys.stderr,
        )
        return EXIT_MISSING

    # Build dataset_factory production path when not injected.
    factory: Callable[[str], list[dict]]
    if dataset_factory is None:
        try:
            token = require_env("APIFY_TOKEN")
        except MissingSecretError as e:
            print(str(e), file=sys.stderr)
            return EXIT_MISSING
        try:
            from apify_client import ApifyClient  # type: ignore
        except ImportError as e:
            print(
                f"apify-client not installed: {e}. "
                "Install via `pip install apify-client`.",
                file=sys.stderr,
            )
            return EXIT_MISSING
        client = ApifyClient(token=token)

        def _prod_factory(did: str) -> list[dict]:
            return client.dataset(did).list_items().items

        factory = _prod_factory
    else:
        factory = dataset_factory

    # Build guard.
    guard: Any
    if guard_factory is not None:
        guard = guard_factory(workspace)
    else:
        guard = SyncExternalGuard(workspace=workspace,
                                  config=DEFAULT_GUARD_CONFIG)

    # Resolve trace_id (CLI > pipeline_state.trace_id_root > legacy literal).
    trace_id: str = args.trace_id or _resolve_default_trace_id(workspace)

    # Ensure raw dir exists so atomic_write_text doesn't fail on parent.
    (workspace / "research" / "raw").mkdir(parents=True, exist_ok=True)

    # Drive the ingest, mapping known exception classes to canonical exit
    # codes (mirrors research_voice.main lines 477-513).
    try:
        pull_dataset(
            workspace=workspace,
            canal=canal,
            dataset_id=dataset_id,
            dataset_factory=factory,
            guard=guard,
            trace_id=trace_id,
        )
    except CircuitBreakerOpen as e:
        log_event(workspace, phase="research", event="breaker_open",
                  trace_id=trace_id, provider=e.provider,
                  retries_until=e.retries_until)
        print(f"breaker open: {e}", file=sys.stderr)
        return EXIT_BUDGET
    except BudgetExceeded as e:
        log_event(workspace, phase="research", event="budget_exceeded",
                  trace_id=trace_id, provider=e.provider,
                  used=e.used, cap=e.cap)
        print(f"budget: {e}", file=sys.stderr)
        return EXIT_BUDGET
    except ValueError as e:
        # Defensive: pull_dataset re-validates canal; CLI should have caught
        # it already, but keep the mapping consistent if pull_dataset is
        # ever invoked directly.
        print(f"missing/invalid: {e}", file=sys.stderr)
        return EXIT_MISSING
    except Exception as e:
        tb = traceback.format_exc()
        log_event(workspace, phase="research",
                  event="dataset_pull_runtime_error", trace_id=trace_id,
                  error=type(e).__name__, message=str(e), traceback=tb)
        print(f"runtime: {type(e).__name__}: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
