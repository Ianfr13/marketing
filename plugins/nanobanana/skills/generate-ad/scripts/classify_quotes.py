"""Gemini classification + dedup for raw research quotes (Plan 05-06).

Reads:
    <workspace>/research/raw/*.json

Writes:
    <workspace>/research/classified/quotes.json

Pipeline (per research-agent.spec.md §3):
    1. Load every quote from raw/*.json (each file MUST carry a top-level
       "canal" key + a "quotes" list).
    2. Sort deterministically by (canal, raw_id) so reruns produce stable Q-IDs.
    3. Run langdetect — drop non-pt; flag PT-PT (european portuguese) but keep.
    4. Embed surviving quotes via Gemini embedding-001 in batches of 100
       (D5-07). Each batch finishes with a SyncExternalGuard.charge.
    5. Dedup via cosine ≥ 0.92 (D-009 + CON-dedup-cosine). When two quotes
       cluster, keep the one with the higher score_qualidade and record the
       raw_id of the loser under "dup_of" on the survivor.
    6. Classify each survivor's sentiment in batches of 50 (D5-07) into one of
       dor / desejo / objecao / prova-social / mito.
    7. Assign Q-IDs sequentially after dedup (Q01, Q02, ...).
    8. Atomic-write classified/quotes.json with embeddings stripped (768-dim
       arrays would explode disk usage).

Exit codes:
    0  ok
    1  runtime error (bad JSON, IO failure, classification SDK error)
    2  missing config (GEMINI_KEY unset or fixture-bank missing)

Real Gemini calls live behind `_real_gemini()` and are only constructed when
no `gemini_client_factory` is injected — tests pass a mock factory and never
touch the network.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from decimal import Decimal
from pathlib import Path
from typing import Callable, Iterable, Sequence

# Make `lib.*` importable when invoked as `python scripts/classify_quotes.py`.
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.api_secrets import MissingSecretError, require_env  # noqa: E402
from lib.atomic import atomic_write_text  # noqa: E402
from lib.external_guard import SyncExternalGuard  # noqa: E402
from lib.locks import workspace_lock  # noqa: E402
from lib.logger import log_event  # noqa: E402

EXIT_OK = 0
EXIT_RUNTIME = 1
EXIT_MISSING = 2

EMBED_BATCH = 100
CLASSIFY_BATCH = 50
DEDUP_THRESHOLD = 0.92

# European-portuguese tells (heuristic — spec §3.3 + §6 [7]).
# Match against lowercased text.
PT_PT_HINTS: tuple[str, ...] = (
    "autocarro",
    "frigorífico",
    "comboio",
    "telemóvel",
    "casa de banho",
)

# Per-batch cost markers. Real Gemini bills per 1k tokens; for the budget
# guardrail we use conservative per-batch flat amounts. CON-budget allows
# $0.30 target / $1.00 hard cap for the gemini provider over the whole
# pipeline run, so 100/embed-batch * 50 batches < $0.50 stays in target.
EMBED_BATCH_COST = Decimal("0.0050")
CLASSIFY_BATCH_COST = Decimal("0.0010")

VALID_BUCKETS: frozenset[str] = frozenset(
    {"dor", "desejo", "objecao", "prova-social", "mito"}
)

# WR-03: a 6th out-of-band bucket for outputs the model produced that don't
# match the 5 valid sentiments. Reported in the validator stats but NOT
# counted toward bucket-floor PASS in _check_buckets, so a flood of
# misclassified-as-dor doesn't mask thin desejo/objecao buckets.
UNCATEGORIZED_BUCKET: str = "uncategorized"

# Phase 8.4 / 8.6 lock — bare model name (NOT 'models/embedding-001'). Pinned
# at module top so audit greps catch model drift. Used by both `embed_batch`
# (mock-friendly call surface) and `_real_gemini` (real-network factory).
EMBEDDING_MODEL: str = "gemini-embedding-001"

# Phase 8.6 (BUG-11) — Google deprecates / overloads classify models in
# unpredictable windows. Try in order; first success wins. Each failure logs
# `gemini_classify_model_fallback` to stderr (the factory has no workspace
# handle, so log_event is not callable here — operator's
# `python scripts/classify_quotes.py 2>&1 | tee log` captures the trail).
# Confirmed live 2026-05-07: gemini-2.5-flash → 503 UNAVAILABLE,
# gemini-flash-latest ✅, gemini-2.5-flash-lite ✅.
CLASSIFY_FALLBACK_CHAIN: tuple[str, ...] = (
    "gemini-2.5-flash",
    "gemini-flash-latest",
    "gemini-2.5-flash-lite",
)

# WR-02: dedup determinism is incidental on the ORDER of input. The greedy
# single-pass implementation in dedup_by_cosine breaks transitivity, so
# changing the sort key silently re-clusters and re-numbers Q-IDs across
# reruns. This constant is the contract: any change MUST bump
# pipeline_version (research_global.schema.json) so cached results are
# invalidated. Keep `(canal, raw_id)` — both are stable per source row.
def DEDUP_SORT_KEY(q: dict) -> tuple[str, str]:
    """Stable, dedup-determinism-defining sort key. DO NOT CHANGE without
    bumping pipeline_version (see WR-02)."""
    return (q["canal"], q["raw_id"])

DEFAULT_GUARD_CONFIG: dict = {
    "target_total_usd": 25,
    "hard_cap_total_usd": 50,
    "per_provider": {
        "gemini": {"target": Decimal("0.30"), "hard_cap": Decimal("1.00")},
        "apify": {"target": 14, "hard_cap": 25},
        "wavespeed": {"target": 11, "hard_cap": 25},
    },
    "concorrencia_externa": {"gemini": 1, "apify": 1, "wavespeed": 1},
    "alerta_humano_em_pct": 80,
}


# ---------------------------------------------------------------------------
# Pure helpers
# ---------------------------------------------------------------------------


def cosine(a: Sequence[float], b: Sequence[float]) -> float:
    """Cosine similarity. Returns 0.0 when either vector has zero norm."""
    dot = 0.0
    na = 0.0
    nb = 0.0
    for x, y in zip(a, b):
        dot += x * y
        na += x * x
        nb += y * y
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot / (math.sqrt(na) * math.sqrt(nb))


def detect_pt_status(text: str) -> tuple[str, str | None]:
    """Return (status, flag).

    status is one of "pt" | "non-pt" | "unknown".
    flag is "pt-pt-suspeito" when the text contains an obvious european-PT
    marker (CON-pt-br-only); otherwise None.

    langdetect is non-deterministic by default — we set DetectorFactory.seed
    so reruns produce identical labels.
    """
    try:
        from langdetect import DetectorFactory, detect

        DetectorFactory.seed = 0
        lang = detect(text)
    except Exception:
        # Treat detector failure as "unknown" — the caller drops these too.
        return "unknown", None
    if lang != "pt":
        return "non-pt", None
    flag = "pt-pt-suspeito" if any(h in text.lower() for h in PT_PT_HINTS) else None
    return "pt", flag


def dedup_by_cosine(
    quotes_with_embeddings: list[dict],
    *,
    threshold: float = DEDUP_THRESHOLD,
) -> tuple[list[dict], list[str]]:
    """Greedy single-pass dedup.

    Iterates quotes (already sorted deterministically). For each quote:
      - If it clusters (cosine >= threshold) with any kept quote, the
        higher-scored member wins; the loser's raw_id is appended to the
        winner's "dup_of" list.
      - Otherwise it joins the kept set.

    Returns (kept, dropped_raw_ids).

    WR-02 — DETERMINISM CONTRACT:
        This is a greedy single-pass clusterer; it is NOT order-independent.
        Result depends on the input ordering. Callers MUST sort the input
        with `DEDUP_SORT_KEY` (defined at module top) before calling here;
        any change to that sort key requires bumping `pipeline_version` in
        research_global.schema.json so cached campaign outputs are
        invalidated. The current sort `(canal, raw_id)` is stable per source
        row and survives re-runs without renumbering Q-IDs downstream.
    """
    kept: list[dict] = []
    dropped: list[str] = []
    for q in quotes_with_embeddings:
        cluster_idx: int | None = None
        for i, k in enumerate(kept):
            if cosine(q["_embedding"], k["_embedding"]) >= threshold:
                cluster_idx = i
                break
        if cluster_idx is None:
            kept.append(q)
            continue
        winner = kept[cluster_idx]
        # Higher score_qualidade wins; ties keep the earlier (already-kept) one.
        q_score = int(q.get("score_qualidade") or 0)
        w_score = int(winner.get("score_qualidade") or 0)
        if q_score > w_score:
            # Replace winner with q, transfer dup lineage.
            q.setdefault("dup_of", []).extend(winner.get("dup_of", []))
            q["dup_of"].append(winner["raw_id"])
            dropped.append(winner["raw_id"])
            kept[cluster_idx] = q
        else:
            winner.setdefault("dup_of", []).append(q["raw_id"])
            dropped.append(q["raw_id"])
    return kept, dropped


# ---------------------------------------------------------------------------
# Gemini batch helpers (mock-friendly)
# ---------------------------------------------------------------------------


def embed_batch(client, texts: Sequence[str]) -> list[list[float]]:
    """Embed a batch of texts via the injected Gemini client.

    The mock and the real wrapper expose the same `embed_content(*, model, content)`
    surface (D5-06). We call once per text within the batch — the *batch*
    semantic for Gemini is a budget-charge boundary, not a multi-input API.
    """
    out: list[list[float]] = []
    for t in texts:
        resp = client.embed_content(model=EMBEDDING_MODEL, content=t)
        out.append(list(resp["embedding"]))
    return out


def classify_batch(client, texts: Sequence[str]) -> list[str]:
    """Classify sentiment for a batch via the injected Gemini client.

    The mock exposes `.classify(text) -> str`. The real wrapper translates a
    `generate_content` call into the same shape.

    WR-03: any output that does NOT match one of the 5 valid buckets
    becomes `uncategorized` rather than a silent coercion to `dor`. This
    keeps prompt-injection attempts and genuine classifier confusion
    visible in the validator stats instead of inflating the dor bucket
    (which would mask thin desejo/objecao floors in _check_buckets).
    """
    out: list[str] = []
    for t in texts:
        bucket = client.classify(t)
        if bucket not in VALID_BUCKETS:
            bucket = UNCATEGORIZED_BUCKET
        out.append(bucket)
    return out


# ---------------------------------------------------------------------------
# I/O helpers
# ---------------------------------------------------------------------------


def _stable_raw_id(canal: str, raw_id: str | None, texto: str) -> str:
    """Deterministic id seed: prefer the source-provided raw_id; fall back to a
    SHA-256 prefix of the text. Avoids Python's per-process hash randomization."""
    if raw_id:
        return f"{canal}:{raw_id}"
    import hashlib

    return f"{canal}:{hashlib.sha256(texto.encode('utf-8')).hexdigest()[:12]}"


def _load_raw_quotes(workspace: Path) -> list[dict]:
    raw_dir = workspace / "research" / "raw"
    if not raw_dir.is_dir():
        return []
    quotes: list[dict] = []
    for fp in sorted(raw_dir.glob("*.json")):
        try:
            data = json.loads(fp.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            raise RuntimeError(f"failed to parse {fp}: {e}") from e
        canal = data.get("canal") or fp.stem
        for q in data.get("quotes", []):
            texto = q.get("texto")
            if not texto or not isinstance(texto, str):
                continue
            quotes.append(
                {
                    **q,
                    "canal": canal,
                    "raw_id": _stable_raw_id(canal, q.get("raw_id"), texto),
                }
            )
    return quotes


# ---------------------------------------------------------------------------
# Real Gemini wrapper (only constructed when no factory injected)
# ---------------------------------------------------------------------------


def _real_gemini():
    """Build a thin shim with the same `.embed_content` / `.classify` surface
    the mock provides. Uses the new `google.genai` SDK (Phase 8.4 lock);
    classify model uses fallback chain (Phase 8.6 / BUG-11) for 503/404
    resilience.

    Raises MissingSecretError when GEMINI_KEY is unset.
    """
    api_key = require_env("GEMINI_KEY")
    from google import genai  # type: ignore[import-not-found]

    client = genai.Client(api_key=api_key)

    class _RealGemini:
        def embed_content(self, *, model: str, content: str) -> dict:
            # Honor the caller's `model` keyword for surface compat with the
            # mock, but pin to EMBEDDING_MODEL at the API boundary so the
            # real path always uses the bare 'gemini-embedding-001' name.
            resp = client.models.embed_content(
                model=EMBEDDING_MODEL, contents=content
            )
            return {"embedding": list(resp.embeddings[0].values)}

        def classify(self, text: str) -> str:
            prompt = (
                "Classifique o sentimento desta quote em UMA palavra "
                "(dor|desejo|objecao|prova-social|mito): " + text
            )
            last_err: Exception | None = None
            for m in CLASSIFY_FALLBACK_CHAIN:
                try:
                    resp = client.models.generate_content(
                        model=m, contents=prompt
                    )
                    raw = (resp.text or "").strip().lower()
                    tok = raw.split()[0] if raw else ""
                    # WR-03: surface stray model output as `uncategorized`,
                    # NOT silently coerced to `dor`.
                    return tok if tok in VALID_BUCKETS else UNCATEGORIZED_BUCKET
                except Exception as e:  # 503 UNAVAILABLE / 404 NOT_FOUND / network
                    last_err = e
                    # Audit-log via stderr — `_real_gemini` has no workspace
                    # handle (constructed once per `main()` call, not per
                    # workspace). Operator's `2>&1 | tee log` captures the
                    # trail; coupling to log_event would require threading
                    # workspace+trace_id through the factory signature.
                    import sys as _sys
                    print(
                        f"[gemini_classify_model_fallback] model={m} "
                        f"error={type(e).__name__}: {e}",
                        file=_sys.stderr,
                    )
                    continue
            # All models in the chain failed — re-raise the last exception
            # so `classify_batch` returns EXIT_RUNTIME via main(). WR-03
            # contract preserved: UNCATEGORIZED is reserved for stray
            # VALID_BUCKETS tokens, NOT API failure.
            assert last_err is not None  # narrowing for type-checkers
            raise last_err

    return _RealGemini()


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------


def main(
    argv: Iterable[str] | None = None,
    *,
    gemini_client_factory: Callable[[], object] | None = None,
    guard_factory: Callable[[Path], SyncExternalGuard] | None = None,
) -> int:
    parser = argparse.ArgumentParser(prog="classify_quotes.py")
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--trace-id", default="research-classify")
    args = parser.parse_args(list(argv) if argv is not None else None)

    workspace: Path = args.workspace
    trace_id: str = args.trace_id

    # 1. Build the Gemini client. require_env runs inside the real factory so
    #    a missing GEMINI_KEY surfaces here as exit 2.
    try:
        client = (
            gemini_client_factory() if gemini_client_factory is not None else _real_gemini()
        )
    except MissingSecretError as e:
        print(str(e), file=sys.stderr)
        return EXIT_MISSING

    # 2. Build the budget guard.
    try:
        guard: SyncExternalGuard = (
            guard_factory(workspace)
            if guard_factory is not None
            else SyncExternalGuard(workspace=workspace, config=DEFAULT_GUARD_CONFIG)
        )
    except Exception as e:  # pragma: no cover — defensive
        print(f"failed to construct external guard: {e}", file=sys.stderr)
        return EXIT_RUNTIME

    # 3. Load + canonicalize raw quotes.
    try:
        all_quotes = _load_raw_quotes(workspace)
    except RuntimeError as e:
        print(str(e), file=sys.stderr)
        return EXIT_RUNTIME

    # Stable sort — drives Q-ID determinism downstream (WR-02).
    all_quotes.sort(key=DEDUP_SORT_KEY)
    n_input = len(all_quotes)

    # 4. Langdetect filter — drops non-pt; flags pt-pt but keeps.
    kept_pt: list[dict] = []
    n_dropped_non_pt = 0
    n_flagged_pt_pt = 0
    for q in all_quotes:
        status, flag = detect_pt_status(q["texto"])
        if status != "pt":
            n_dropped_non_pt += 1
            continue
        if flag:
            q["flag"] = flag
            n_flagged_pt_pt += 1
        kept_pt.append(q)

    # 5. Embed in batches of EMBED_BATCH; charge guard once per batch finish.
    for i in range(0, len(kept_pt), EMBED_BATCH):
        batch = kept_pt[i : i + EMBED_BATCH]
        try:
            embeddings = embed_batch(client, [q["texto"] for q in batch])
        except Exception as e:
            print(f"gemini embed failed: {e}", file=sys.stderr)
            return EXIT_RUNTIME
        for q, emb in zip(batch, embeddings):
            q["_embedding"] = emb
        try:
            guard.charge(
                provider="gemini",
                amount_usd=EMBED_BATCH_COST,
                phase="phase_1_research",
                trace_id=trace_id,
            )
        except Exception as e:
            print(f"budget guard rejected gemini embed charge: {e}", file=sys.stderr)
            return EXIT_RUNTIME

    # 6. Dedup via cosine.
    deduped, _dropped = dedup_by_cosine(kept_pt, threshold=DEDUP_THRESHOLD)

    # 7. Classify in batches of CLASSIFY_BATCH; charge guard per batch.
    for i in range(0, len(deduped), CLASSIFY_BATCH):
        batch = deduped[i : i + CLASSIFY_BATCH]
        try:
            sentimentos = classify_batch(client, [q["texto"] for q in batch])
        except Exception as e:
            print(f"gemini classify failed: {e}", file=sys.stderr)
            return EXIT_RUNTIME
        for q, s in zip(batch, sentimentos):
            q["sentimento"] = s
        try:
            guard.charge(
                provider="gemini",
                amount_usd=CLASSIFY_BATCH_COST,
                phase="phase_1_research",
                trace_id=trace_id,
            )
        except Exception as e:
            print(f"budget guard rejected gemini classify charge: {e}", file=sys.stderr)
            return EXIT_RUNTIME

    # 8. Assign Q-IDs and strip embeddings before persistence.
    buckets = {b: 0 for b in sorted(VALID_BUCKETS)}
    n_uncategorized = 0  # WR-03: surfaced separately — not counted toward floors
    out_quotes: list[dict] = []
    for idx, q in enumerate(deduped, start=1):
        q.pop("_embedding", None)
        q["id"] = f"Q{idx:02d}"
        sentimento = q.get("sentimento", "dor")
        if sentimento in buckets:
            buckets[sentimento] += 1
        elif sentimento == UNCATEGORIZED_BUCKET:
            n_uncategorized += 1
        out_quotes.append(q)

    out = {
        "quotes": out_quotes,
        "stats": {
            "n_input": n_input,
            "n_after_dedup": len(out_quotes),
            "n_dropped_non_pt": n_dropped_non_pt,
            "n_flagged_pt_pt": n_flagged_pt_pt,
            "n_per_bucket": buckets,
            "n_uncategorized": n_uncategorized,
        },
        "trace_id": trace_id,
    }

    out_path = workspace / "research" / "classified" / "quotes.json"
    # WR-06: serialize the classified-output write through the workspace
    # flock so a concurrent research_voice cannot clobber the file. Same
    # contract as Phase-4 build_tasks/run_tasks.
    with workspace_lock(workspace, blocking=True):
        atomic_write_text(out_path, json.dumps(out, ensure_ascii=False, indent=2))

    log_event(
        workspace,
        phase="research",
        event="classify_done",
        trace_id=trace_id,
        n_input=n_input,
        n_after_dedup=len(out_quotes),
        n_dropped_non_pt=n_dropped_non_pt,
        n_flagged_pt_pt=n_flagged_pt_pt,
    )
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
