"""render_copy_review.py — Render copy_bank.yaml as human-review markdown.

Produces ``<workspace>/copy_bank.review.md`` containing:

  * Header — ISO date, ``copy_run_id``, totals (candidates / células
    problemáticas / fallbacks pendentes).
  * Per-candidate ASCII mockups (D6-18, copy-agent.spec.md §11.1) rendered
    via :func:`lib.copy_render.render_box`.
  * ``## Conflitos cross-batch`` — pairs of entries whose stored
    ``_embedding`` cosine exceeds ``THRESHOLD_GLOBAL`` (D6-19, lazy).
  * ``## Células Problemáticas`` — entries from ``celulas_problematicas``
    listed with motivo + sugestao_orquestrador.

Atomic write via :func:`lib.atomic.atomic_write_text`. The renderer does
NOT validate — that is :mod:`scripts.validate_copy_external`'s job. Hence
exit code 3 is unused.

Exit codes
----------
0
    OK — review markdown written.
1
    Runtime error (YAML parse failure, render exception, write error).
2
    Missing workspace OR missing ``copy_bank.yaml`` inside workspace.

CLI
---
``--workspace`` (required) — path to the campaign workspace.
``--trace-id`` (default ``"copy-review"``) — propagated into log events.
``--out`` (optional) — override output path; default is
``<workspace>/copy_bank.review.md``.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import sys
from pathlib import Path

import yaml

# Make `lib.<module>` importable when invoked as ``python -m`` or directly.
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

import json  # noqa: E402

from lib.atomic import atomic_write_text  # noqa: E402
from lib.copy_embeddings import THRESHOLD_GLOBAL, cosine  # noqa: E402
from lib.copy_render import render_box  # noqa: E402
from lib.logger import log_event  # noqa: E402

EXIT_OK: int = 0
EXIT_RUNTIME: int = 1
EXIT_MISSING: int = 2


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _format_cell_label(cell: dict) -> str:
    """Return ``"P1 × curiosity-gap × PAS"`` from a cell dict."""
    return (
        f"{cell.get('persona', '?')} × "
        f"{cell.get('hook', '?')} × "
        f"{cell.get('framework', '?')}"
    )


def _detect_conflicts(
    entries: list[dict],
    *,
    threshold: float = THRESHOLD_GLOBAL,
    embeddings_by_id: dict[str, list[float]] | None = None,
) -> list[tuple[str, str, float, str, str]]:
    """Return cross-batch cosine pairs ``> threshold`` sorted by sim desc.

    Each tuple is ``(id_a, id_b, sim, cell_a_label, cell_b_label)``.

    BL-N1 (Phase 6 re-review): post-WR-07 the consolidated bank no longer
    carries ``_embedding`` on entries (additionalProperties:false strips
    reserved-prefix fields). The validator instead writes a sidecar
    ``copy_bank.embeddings.json`` mapping ``{copy_id: vector}``; this
    function accepts that map via ``embeddings_by_id`` and resolves each
    entry's vector from sidecar first, with the legacy ``_embedding`` key
    as a backward-compat fallback for older banks / synthetic test
    fixtures. When neither source carries a vector for a given pair, that
    pair is skipped — section stays intentionally lazy (D6-19).
    """
    sidecar = embeddings_by_id or {}

    def _emb(entry: dict) -> list[float] | None:
        legacy = entry.get("_embedding")
        if legacy:
            return list(legacy)
        eid = entry.get("id")
        if isinstance(eid, str):
            v = sidecar.get(eid)
            if v:
                return list(v)
        return None

    out: list[tuple[str, str, float, str, str]] = []
    n = len(entries)
    for i in range(n):
        ei = _emb(entries[i])
        if not ei:
            continue
        for j in range(i + 1, n):
            ej = _emb(entries[j])
            if not ej:
                continue
            sim = cosine(ei, ej)
            if sim > threshold:
                out.append(
                    (
                        entries[i].get("id", "?"),
                        entries[j].get("id", "?"),
                        sim,
                        _format_cell_label(entries[i].get("cell", {}) or {}),
                        _format_cell_label(entries[j].get("cell", {}) or {}),
                    )
                )
    out.sort(key=lambda t: t[2], reverse=True)
    return out


def _entry_block(entry: dict) -> str:
    """Render one ASCII candidate block via :func:`render_box`."""
    cell = entry.get("cell") or {}
    text_lock = entry.get("text_lock") or {}
    rast = entry.get("rastreabilidade") or {}
    score_obj = entry.get("score_aderencia") or {}
    score_val = score_obj.get("valor", 0.0)

    raw_id = entry.get("id", "COPY_?")
    # render_box prefixes 'COPY_' itself, so strip the prefix from the
    # numeric suffix to avoid 'COPY_COPY_001'.
    if isinstance(raw_id, str) and raw_id.startswith("COPY_"):
        copy_id = raw_id[len("COPY_"):]
    else:
        copy_id = str(raw_id)

    formato_compativel = entry.get("formato_compativel") or []
    if formato_compativel:
        formato = formato_compativel[0]
    else:
        formato = cell.get("formato_familia", "?")

    label = _format_cell_label(cell)

    return render_box(
        headline=text_lock.get("headline", ""),
        sub_headline=text_lock.get("sub_headline", ""),
        cta_button=text_lock.get("cta_button", ""),
        copy_id=copy_id,
        formato=formato,
        label=label,
        score=float(score_val),
        vocab=rast.get("vocabulario_in") or [],
        quotes=rast.get("quotes_inspiradoras") or [],
    )


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def render_review(
    bank: dict,
    *,
    embeddings_by_id: dict[str, list[float]] | None = None,
) -> str:
    """Build the full review markdown body as a single string.

    No I/O — caller is responsible for writing the result via
    :func:`atomic_write_text`. ``bank`` is the parsed ``copy_bank.yaml``
    dict (as defined by ``copy_bank.schema.json``).

    BL-N1: ``embeddings_by_id`` is the parsed
    ``copy_bank.embeddings.json`` sidecar map ``{copy_id: vector}`` used
    by :func:`_detect_conflicts`. When ``None`` the conflicts section
    falls back to the legacy ``entry["_embedding"]`` lookup which is
    empty post-WR-07 — so the cross-batch section is simply omitted.
    """
    today = _dt.date.today().isoformat()
    entries = bank.get("entries") or []
    fallbacks = bank.get("fallbacks_pendentes") or []
    celulas_prob = bank.get("celulas_problematicas") or []
    copy_run_id = bank.get("copy_run_id", "unknown")
    pipeline_version = bank.get("pipeline_version", "?")

    lines: list[str] = [
        f"# Copy Bank Review — {copy_run_id}",
        "",
        f"**Data:** {today}",
        f"**Pipeline version:** {pipeline_version}",
        f"**Total de candidatos:** {len(entries)}",
        f"**Células problemáticas:** {len(celulas_prob)}",
        f"**Fallbacks pendentes:** {len(fallbacks)}",
        "",
        "---",
        "",
        "## Candidatos",
        "",
    ]

    for entry in entries:
        block = _entry_block(entry)
        lines.append(block)
        lines.append("")

    # Conflitos cross-batch (D6-19) — only render section header when at
    # least one pair exceeds the threshold; otherwise omit silently to keep
    # the review focused.
    conflicts = _detect_conflicts(entries, embeddings_by_id=embeddings_by_id)
    if conflicts:
        lines.extend(["", "## Conflitos cross-batch", ""])
        for id_a, id_b, sim, cell_a, cell_b in conflicts:
            lines.append(
                f"- {id_a} ↔ {id_b} — cosine {sim:.2f} ({cell_a} vs {cell_b})"
            )
        lines.append("")

    # Células problemáticas — listed with motivo + sugestão.
    if celulas_prob:
        lines.extend(["", "## Células Problemáticas", ""])
        for cp in celulas_prob:
            lines.append(
                f"- **{cp.get('cell_id', '?')}** — {cp.get('motivo', '?')}"
            )
            sug = cp.get("sugestao_orquestrador")
            if sug:
                lines.append(f"  - sugestão: {sug}")
        lines.append("")

    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    """CLI entry point.

    Parses ``--workspace`` / ``--trace-id`` / ``--out``; reads
    ``<workspace>/copy_bank.yaml``; renders; writes atomically.
    """
    parser = argparse.ArgumentParser(
        description="Render copy_bank.yaml as human-review markdown."
    )
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--trace-id", default="copy-review")
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)

    workspace: Path = args.workspace
    trace_id: str = args.trace_id

    if not workspace.exists():
        print(f"workspace not found: {workspace}", file=sys.stderr)
        return EXIT_MISSING

    bank_path = workspace / "copy_bank.yaml"
    if not bank_path.exists():
        print(
            f"copy_bank.yaml not found in {workspace}",
            file=sys.stderr,
        )
        return EXIT_MISSING

    try:
        bank = yaml.safe_load(bank_path.read_text(encoding="utf-8")) or {}
        # BL-N1: load <ws>/copy_bank.embeddings.json sidecar (written by
        # validate_copy_external) so the cross-batch conflicts section
        # can resolve embeddings post-WR-07. Absence is benign — the
        # section just stays empty.
        sidecar_path = workspace / "copy_bank.embeddings.json"
        embeddings_by_id: dict[str, list[float]] | None = None
        if sidecar_path.exists():
            try:
                raw = json.loads(sidecar_path.read_text(encoding="utf-8"))
                if isinstance(raw, dict):
                    embeddings_by_id = {
                        str(k): list(v)
                        for k, v in raw.items()
                        if isinstance(v, list) and v
                    }
            except (OSError, json.JSONDecodeError):
                embeddings_by_id = None
        text = render_review(bank, embeddings_by_id=embeddings_by_id)
        out_path: Path = args.out if args.out is not None else (
            workspace / "copy_bank.review.md"
        )
        atomic_write_text(out_path, text)
        # Best-effort log; failure here must not crash the renderer.
        try:
            log_event(
                workspace,
                phase="copy_build",
                event="copy_review_rendered",
                trace_id=trace_id,
                out_path=str(out_path),
                n_candidates=len(bank.get("entries") or []),
            )
        except Exception:
            pass
    except Exception as exc:  # noqa: BLE001 — surface as runtime exit code
        print(f"runtime error: {exc}", file=sys.stderr)
        return EXIT_RUNTIME

    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
