#!/usr/bin/env python3
"""research_voice.py — Apify orchestrator for the voice-researcher subagent.

Plan 05-05 / Phase 5. Invoked as a Bash subprocess by the voice-researcher
subagente; runs deterministically per its YAML config and returns control with
a stable exit code that the agent can branch on.

Behaviour (D5-03 / D5-04 / D5-11 / D5-12):
  - Reads research-config.yaml (channels list, profundidade, guard config).
  - For each channel: invokes the corresponding Apify actor (locked IDs from
    lib.research_sources.ACTORS) in parallel via ThreadPoolExecutor capped at
    ≤ 10 concurrent runs (CON-circuit-breaker apify cap).
  - Per actor finish: derives the charge **server-side** as
    `RATE_USD_PER_UNIT[canal] × len(items)` and forwards that value to
    SyncExternalGuard.charge (provider="apify", phase="phase_1_research").
    The actor-reported `run['cost_usd']` is advisory only — used for drift
    detection (`cost_drift_detected` event when divergence > 20%), never
    for billing. This closes BL-02: a mock or compromised actor cannot
    spoof the budget guard.
  - Streams quotes through pii_filter.scrub_quotes BEFORE atomic_write_text
    (LGPD hard gate — D5-11 drops the entire quote, never partial-strip).
  - Reddit / YouTube / TikTok / Instagram authors are hashed via
    api_secrets.hash_username (D5-12); marketplace nicknames are kept literal.
  - Writes <workspace>/research/raw/<canal>.json atomically.
  - Resume safety: if <canal>.json already exists, the channel is skipped and
    a `cache_hit_local` event is emitted (no re-charge).

Exit codes:
  0 — success
  1 — runtime error
  2 — missing config / env / fixture
  3 — budget exceeded / circuit breaker open

Production invocation:
    python -m scripts.research_voice \\
        --workspace /path/to/ws \\
        --config /path/to/research-config.yaml \\
        [--trace-id <kebab-id>]

Tests inject mocks via the apify_client_factory + guard_factory keyword
arguments to main() (see tests/research/test_research_voice.py).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Callable, Optional

# ---------------------------------------------------------------------------
# sys.path bootstrap — let `lib.*` imports work regardless of how the script
# is invoked (`python scripts/research_voice.py`, `python -m scripts.research_voice`,
# or imported directly from tests).
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

import yaml  # noqa: E402

from lib.api_secrets import MissingSecretError, hash_username, require_env  # noqa: E402
from lib.atomic import atomic_write_text  # noqa: E402
from lib.errors import BudgetExceeded, CircuitBreakerOpen  # noqa: E402
from lib.external_guard import SyncExternalGuard  # noqa: E402
from lib.locks import workspace_lock  # noqa: E402
from lib.logger import log_event  # noqa: E402
from lib.pii_filter import scrub_quotes  # noqa: E402
from lib.research_sources import ACTORS, RATE_USD_PER_UNIT, profundidade_volumes  # noqa: E402

# Plan 08.5-03 (BUG-7): hoist langdetect upstream — single source of truth
# is `classify_quotes.detect_pt_status` (PT_PT_HINTS + DetectorFactory.seed=0).
# Importing it here lets `filter_pt_quotes` run BEFORE PII strip + Gemini
# embedding, so non-PT (espanhol/inglês) items are dropped at the scrape
# boundary instead of after a full embedding pass. classify_quotes still
# runs detect_pt_status as defense-in-depth (mostly-PT input expected now).
from classify_quotes import detect_pt_status  # noqa: E402

# ---------------------------------------------------------------------------
# Module-level constants (D5-12 / D5-04)
# ---------------------------------------------------------------------------

# Channels whose author handle gets sha256-hashed (private user accounts).
ANONYMOUS_CHANNELS: frozenset[str] = frozenset(
    {"reddit", "youtube", "tiktok", "instagram"}
)
# Channels whose nickname is already public information and is preserved.
PUBLIC_CHANNELS: frozenset[str] = frozenset(
    {"mercado_livre", "amazon", "reclame_aqui", "google_maps"}
)

# Concurrency cap (CON-circuit-breaker apify) — never exceed 10 simultaneous
# Apify runs even if the operator configures 8 channels (still ≤ 10).
APIFY_CONCURRENCY_CAP: int = 10

# Quote length filter (research-agent.spec.md §3.4).
MIN_QUOTE_CHARS: int = 40
MAX_QUOTE_CHARS: int = 2000

# Exit codes (run_tasks.py / Phase 3 convention).
EXIT_OK: int = 0
EXIT_RUNTIME: int = 1
EXIT_MISSING: int = 2
EXIT_BUDGET: int = 3

# BL-02: per-call cost ceiling (defense in depth before guard.charge).
# No single Apify run for any of the supported channels should ever exceed
# this — the table in lib.research_sources tops out around $1.50/run on the
# `deep` profile. $10 is a generous ceiling that still catches any
# inflated/spoofed cost_usd well before the $25 hard cap is at risk.
SINGLE_CALL_MAX_USD: Decimal = Decimal("10.00")


class BudgetSanityError(ValueError):
    """Raised when the server-derived cost (`RATE_USD_PER_UNIT[canal] ×
    len(items)`) exceeds SINGLE_CALL_MAX_USD — a defense-in-depth tripwire
    against rate-table or volume-table mistakes. The value is refused and
    never forwarded to SyncExternalGuard.charge. Surfaced as exit 1
    (runtime) by main().

    Pre-BL-02 (Plan 05.1-02 closure): this class also fired when the
    actor-reported cost was negative / NaN / non-numeric / inflated. After
    server-side derivation the actor reply is no longer billed, so those
    paths are obsolete — the class is retained because the
    server-derivation-exceeds-ceiling tripwire still uses it."""


# ---------------------------------------------------------------------------
# Quote normalisation (Apify item → uniform shape)
# ---------------------------------------------------------------------------


def _extract_text(canal: str, raw: dict) -> str:
    """Pull the textual body out of an Apify item.

    Apify actors return different field names per channel (selftext for
    Reddit, body for marketplaces, text for comments); we accept any of the
    common ones. Empty string is returned if no text-like field exists.
    """
    for key in ("text", "body", "selftext", "comment", "content"):
        v = raw.get(key)
        if isinstance(v, str) and v.strip():
            return v
    # Reddit posts include a title we use as a last-resort.
    title = raw.get("title")
    return title if isinstance(title, str) else ""


def _extract_author(canal: str, raw: dict) -> str:
    """Pull the author handle out of an Apify item.

    Field name varies (author / nickname / username / channel_id / user).
    Falls back to "anon" when nothing matches.
    """
    for key in ("author", "nickname", "username", "channel_id", "user"):
        v = raw.get(key)
        if isinstance(v, str) and v.strip():
            return v
    return "anon"


def _normalize_quote(canal: str, raw: dict) -> Optional[dict]:
    """Map a raw Apify item to a uniform quote dict.

    Returns None when the quote is below the minimum length floor (research-
    agent.spec.md §3.4 — drop "Top!", "Adoro", "+1", etc.). Long quotes are
    truncated to the first 500 characters with a "[...]" marker.

    Author handling is channel-aware (D5-12):
      anonymous channel → autor_origem = "<canal>/<8-char hash>"
      public channel    → autor_origem = "<canal>/<raw nickname>"
    """
    text = _extract_text(canal, raw)
    if len(text) < MIN_QUOTE_CHARS:
        return None
    if len(text) > MAX_QUOTE_CHARS:
        text = text[:500] + "[...]"

    author_raw = _extract_author(canal, raw)
    if canal in ANONYMOUS_CHANNELS:
        autor_origem = f"{canal}/{hash_username(canal, author_raw)}"
    else:
        # Marketplaces: nickname is already public, preserve it (D5-12).
        autor_origem = f"{canal}/{author_raw}"

    return {
        "id": None,  # assigned by classify_quotes.py downstream (Plan 05-06).
        "texto": text,
        "autor_origem": autor_origem,
        "canal": canal,
        "url_original": raw.get("permalink") or raw.get("url"),
        "engagement": raw.get("score") or raw.get("like_count") or raw.get("rating") or 0,
        "raw_id": raw.get("id") or raw.get("comment_id") or raw.get("review_id")
                  or raw.get("complaint_id"),
    }


# ---------------------------------------------------------------------------
# Plan 08.5-03 (BUG-7): pre-PII language filter
# ---------------------------------------------------------------------------


def filter_pt_quotes(quotes: list[dict]) -> tuple[list[dict], int]:
    """Drop non-PT quotes BEFORE PII strip + Gemini embedding.

    Single-pass wrapper over `classify_quotes.detect_pt_status`:
      - status == "pt" → keep. If `flag == "pt-pt-suspeito"`, mutate
        `q["flag"]` so the downstream classify_quotes [7] idioma check still
        observes it (CON-pt-br-only honored — PT-PT survivors flagged but
        kept).
      - status in {"non-pt", "unknown"} → drop, count.

    Returns (kept_quotes, n_dropped). Pure — does not log; the calling
    `run_apify_scrape` decides whether to emit `scrape_yielded_zero` based
    on the post-PII count.

    Cost note (BUG-7): items dropped here still cost Apify money — server-
    side derivation is `RATE × len(items)` (raw count). What we save is
    Gemini embedding cycles in classify_quotes downstream.
    """
    kept: list[dict] = []
    n_dropped = 0
    for q in quotes:
        status, flag = detect_pt_status(q.get("texto", ""))
        if status != "pt":
            n_dropped += 1
            continue
        if flag:
            q["flag"] = flag
        kept.append(q)
    return kept, n_dropped


# ---------------------------------------------------------------------------
# Per-channel scrape (called from the thread pool)
# ---------------------------------------------------------------------------


def _posts_per_hint(canal: str, profundidade: str) -> int:
    """Best-effort posts/comments-per-unit hint for the actor run_input.

    Falls back to 50 when the volume table doesn't define an obvious unit
    (the actor's own defaults take over).
    """
    try:
        vol = profundidade_volumes(profundidade).get(canal, {})
    except ValueError:
        vol = {}
    for key in ("posts_per", "comments_per", "complaints_per",
                "reviews_per_produto", "reviews_per_local"):
        if key in vol:
            return int(vol[key])
    return 50


def run_apify_scrape(
    workspace: Path,
    canal: str,
    profundidade: str,
    *,
    client: Any,
    guard: SyncExternalGuard,
    trace_id: str,
) -> dict:
    """Drive one Apify actor run end-to-end for a single channel.

    Steps (D5-03 / D5-11 / D5-12):
      1. Emit scrape_started.
      2. Call the actor (`actor.call(run_input=...)`).
      3. Pull dataset items, normalise via _normalize_quote.
      4. Run scrub_quotes BEFORE any disk write (LGPD hard gate).
      5. Emit pii_stripped (with removed/kept counters).
      6. Charge server-derived cost (RATE_USD_PER_UNIT[canal] × len(items))
         through SyncExternalGuard. Actor-reported `run['cost_usd']` is
         advisory only — never billed (BL-02 closure). Any
         CircuitBreakerOpen or BudgetExceeded propagates up — main()
         converts it to exit 3.
      7. Atomic write to <ws>/research/raw/<canal>.json.
      8. Emit scrape_completed.
    """
    log_event(workspace, phase="research", event="scrape_started",
              trace_id=trace_id, canal=canal)

    if canal not in ACTORS:
        raise ValueError(f"unknown channel {canal!r} (not in ACTORS mapping)")
    actor_id = ACTORS[canal]

    # Consult the breaker BEFORE the (paid) actor call. SyncExternalGuard.charge
    # alone doesn't gate on breaker state — rate_limit_sync does — so we
    # acquire it here. Open breaker → CircuitBreakerOpen propagates to main()
    # which converts it to exit 3.
    with guard.rate_limit_sync("apify"):
        run_input = {"limit": _posts_per_hint(canal, profundidade)}
        run = client.actor(actor_id).call(run_input=run_input)
        items = client.dataset(run["defaultDatasetId"]).list_items().items

    normalized = [
        q for q in (_normalize_quote(canal, it) for it in items) if q is not None
    ]

    # Plan 08.5-03 (BUG-7): langdetect BEFORE PII strip + Gemini embedding.
    # Drops non-PT quotes early, saves ~25% Gemini tokens on mixed datasets.
    pt_kept, n_idioma_removed = filter_pt_quotes(normalized)

    # PII strip BEFORE atomic_write (D5-11) — only on PT-only survivors.
    kept, removed = scrub_quotes(pt_kept)
    log_event(workspace, phase="research", event="pii_stripped",
              trace_id=trace_id, canal=canal, removed=removed, kept=len(kept))

    # BL-02 closure: the charge is derived server-side from the locked
    # rate table × the number of dataset items returned by the actor. The
    # actor-reported `run["cost_usd"]` is treated as advisory only — used
    # for drift detection, never for billing. A misbehaving actor / mock
    # cannot influence the budget guard regardless of what it returns.
    n_items = len(items)
    rate = RATE_USD_PER_UNIT[canal]
    cost = (Decimal(n_items) * rate).quantize(Decimal("0.0001"))

    # Defense in depth: server-side derivation is bounded by leaf-units ×
    # locked rate, so by construction it cannot exceed the deep-profile
    # ceiling. SINGLE_CALL_MAX_USD remains as a tripwire if someone later
    # bumps the rate table or volumes incorrectly. BudgetSanityError is
    # still raised by this path (the class is preserved for back-compat).
    if cost > SINGLE_CALL_MAX_USD:
        log_event(workspace, phase="research",
                  event="cost_sanity_violation", trace_id=trace_id,
                  canal=canal, reason="server_derivation_exceeds_ceiling",
                  derived=str(cost), n_items=n_items, rate=str(rate),
                  ceiling=str(SINGLE_CALL_MAX_USD))
        raise BudgetSanityError(
            f"server-derived cost {cost} for {canal} "
            f"({n_items} items × {rate}) exceeds per-call ceiling "
            f"{SINGLE_CALL_MAX_USD}"
        )

    # Drift detection: compare to actor-reported value if any, log if
    # >20% absolute drift. The recorded charge is still `cost` (server
    # value); drift detection is best-effort and never raises.
    reported_raw = run.get("cost_usd")
    if reported_raw is not None:
        try:
            reported = (
                reported_raw if isinstance(reported_raw, Decimal)
                else Decimal(str(reported_raw))
            )
            if not reported.is_nan() and cost > 0:
                drift_ratio = abs(reported - cost) / cost
                if drift_ratio > Decimal("0.20"):
                    log_event(
                        workspace, phase="research",
                        event="cost_drift_detected", trace_id=trace_id,
                        canal=canal, server_derived=str(cost),
                        actor_reported=str(reported),
                        drift_ratio=str(drift_ratio.quantize(Decimal("0.001"))),
                    )
        except (InvalidOperation, TypeError, ValueError):
            # Drift detection is best-effort; the server value is
            # authoritative regardless of what the actor returned.
            pass

    guard.charge(provider="apify", amount_usd=cost,
                 phase="phase_1_research", trace_id=trace_id)

    # Plan 08.5-03 (BUG-2): zero-result events surface silent scrape failures.
    # Both are warnings (non-fatal) — the orchestrator merges logs and lets
    # the operator see config drift instantly when an actor returns garbage.
    if len(items) > 0 and len(kept) == 0:
        log_event(
            workspace, phase="research", event="scrape_yielded_zero",
            trace_id=trace_id, canal=canal, n_brutos=len(items),
            n_idioma_removed=n_idioma_removed, n_pii_removed=removed,
            hint=("all quotes failed langdetect+PII; "
                  "check actor input or query relevance"),
        )
    elif len(items) == 0 and run.get("status") == "SUCCEEDED":
        log_event(
            workspace, phase="research", event="scrape_empty_result",
            trace_id=trace_id, canal=canal, run_id=run.get("id"),
            hint=("actor returned zero items despite SUCCEEDED status; "
                  "verify actor_input shape (subreddits, hashtags, etc.)"),
        )

    out_path = workspace / "research" / "raw" / f"{canal}.json"
    payload = {
        "canal": canal,
        "actor": actor_id,
        "n_brutos": len(items),
        "n_quotes_removidas_idioma": n_idioma_removed,
        "n_aceitos": len(kept),
        "n_quotes_removidas_lgpd": removed,
        "cost_usd": f"{cost:.4f}",
        "trace_id": trace_id,
        "quotes": kept,
    }
    # WR-06: serialize disk writes through the workspace flock so a
    # concurrent classify_quotes / second research_voice instance cannot
    # clobber this output. blocking=True so siblings on the same workspace
    # queue up rather than crashing — Phase-5 scripts inside this run are
    # supposed to cooperate.
    with workspace_lock(workspace, blocking=True):
        atomic_write_text(out_path, json.dumps(payload, ensure_ascii=False, indent=2))

    log_event(workspace, phase="research", event="scrape_completed",
              trace_id=trace_id, canal=canal, n_kept=len(kept),
              n_brutos=len(items), removed=removed)
    return {"canal": canal, "n_kept": len(kept), "removed": removed,
            "cost": f"{cost:.4f}"}


# ---------------------------------------------------------------------------
# CLI / orchestrator entry point
# ---------------------------------------------------------------------------


def _validate_config(cfg: Any) -> tuple[list[str], str, dict]:
    """Validate the parsed YAML config dict; return (channels, profundidade, guard).

    Raises ValueError on shape violations — main() converts to exit 2.
    """
    if not isinstance(cfg, dict):
        raise ValueError("research-config.yaml top-level must be a mapping")
    channels = cfg.get("channels")
    if not isinstance(channels, list) or not channels:
        raise ValueError("research-config.yaml.channels must be a non-empty list")
    unknown = [c for c in channels if c not in ACTORS]
    if unknown:
        raise ValueError(f"unknown channels (not in ACTORS): {unknown}")
    profundidade = cfg.get("profundidade", "standard")
    if profundidade not in {"quick", "standard", "deep"}:
        raise ValueError(f"unknown profundidade {profundidade!r}")
    guard = cfg.get("guard")
    if not isinstance(guard, dict):
        raise ValueError("research-config.yaml.guard must be a mapping")
    return list(channels), profundidade, guard


def _default_trace_id(workspace: Path) -> str:
    """Generate a kebab-case trace id when the operator didn't provide one."""
    # Match TRACE_ID_RE: ^[a-z0-9][a-z0-9-]*$ — no underscores allowed.
    return f"{workspace.name.lower().replace('_', '-')}-{int(time.time())}"


def main(
    argv: Optional[list[str]] = None,
    *,
    apify_client_factory: Optional[Callable[[], Any]] = None,
    guard_factory: Optional[Callable[[Path], SyncExternalGuard]] = None,
) -> int:
    """CLI entry point. Returns one of EXIT_OK / EXIT_RUNTIME / EXIT_MISSING /
    EXIT_BUDGET.

    Tests inject `apify_client_factory` (typically `lambda: mock_apify_client`)
    and `guard_factory` (`lambda ws: SyncExternalGuard(ws, cfg)`) to bypass the
    production env-var lookup and SDK import.
    """
    parser = argparse.ArgumentParser(prog="research_voice.py")
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--trace-id", default=None)
    args = parser.parse_args(argv)

    workspace: Path = args.workspace
    config_path: Path = args.config

    # 1. Parse config (exit 2 on bad YAML / missing file / shape).
    try:
        if not config_path.exists():
            raise FileNotFoundError(f"config not found: {config_path}")
        cfg_text = config_path.read_text(encoding="utf-8")
        cfg = yaml.safe_load(cfg_text)
        channels, profundidade, guard_cfg = _validate_config(cfg)
    except (FileNotFoundError, yaml.YAMLError, ValueError) as e:
        print(f"config error: {e}", file=sys.stderr)
        return EXIT_MISSING

    # 2. Build Apify client (exit 2 on missing token / missing SDK).
    # Token check runs FIRST so a missing APIFY_TOKEN always wins over a
    # missing SDK install — operators get the actionable Infisical message
    # before any pip-install hint, since secrets management is the more
    # common deployment issue.
    try:
        if apify_client_factory is None:
            token = require_env("APIFY_TOKEN")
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
        else:
            client = apify_client_factory()
    except MissingSecretError as e:
        print(str(e), file=sys.stderr)
        return EXIT_MISSING

    # 3. Build SyncExternalGuard (DI in tests, default in prod).
    if guard_factory is not None:
        guard = guard_factory(workspace)
    else:
        guard = SyncExternalGuard(workspace=workspace, config=guard_cfg)

    trace_id = args.trace_id or _default_trace_id(workspace)

    # 4. Skip channels with an existing per-canal JSON output (resume).
    raw_dir = workspace / "research" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    pending: list[str] = []
    for canal in channels:
        if (raw_dir / f"{canal}.json").exists():
            log_event(workspace, phase="research", event="cache_hit_local",
                      trace_id=trace_id, canal=canal)
        else:
            pending.append(canal)

    if not pending:
        return EXIT_OK

    # 5. Run all pending channels in parallel, capped at APIFY_CONCURRENCY_CAP.
    #
    # WR-01: any worker exception cancels still-pending futures so siblings
    # don't keep charging the budget after the orchestrator has decided to
    # fail. Budget/breaker errors abort hard (exit 3); BudgetSanityError
    # (BL-02) and any other runtime error are logged with a full traceback
    # to research.jsonl and exit 1. The first exception wins; subsequent
    # ones are suppressed but not lost (the breaker / per-canal log retains
    # them).
    max_workers = min(APIFY_CONCURRENCY_CAP, len(pending))
    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        futs = {
            ex.submit(
                run_apify_scrape, workspace, canal, profundidade,
                client=client, guard=guard, trace_id=trace_id,
            ): canal
            for canal in pending
        }
        try:
            for fut in as_completed(futs):
                fut.result()
        except CircuitBreakerOpen as e:
            for f in futs:
                f.cancel()
            log_event(workspace, phase="research", event="breaker_open",
                      trace_id=trace_id, provider=e.provider,
                      retries_until=e.retries_until)
            print(f"breaker open: {e}", file=sys.stderr)
            return EXIT_BUDGET
        except BudgetExceeded as e:
            for f in futs:
                f.cancel()
            log_event(workspace, phase="research", event="budget_exceeded",
                      trace_id=trace_id, provider=e.provider,
                      used=e.used, cap=e.cap)
            print(f"budget: {e}", file=sys.stderr)
            return EXIT_BUDGET
        except BudgetSanityError as e:
            for f in futs:
                f.cancel()
            log_event(workspace, phase="research",
                      event="scrape_runtime_error", trace_id=trace_id,
                      error="BudgetSanityError", message=str(e))
            print(f"runtime: BudgetSanityError: {e}", file=sys.stderr)
            return EXIT_RUNTIME
        except Exception as e:
            for f in futs:
                f.cancel()
            tb = traceback.format_exc()
            log_event(workspace, phase="research",
                      event="scrape_runtime_error", trace_id=trace_id,
                      error=type(e).__name__, message=str(e),
                      traceback=tb)
            print(f"runtime: {type(e).__name__}: {e}", file=sys.stderr)
            return EXIT_RUNTIME

    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
