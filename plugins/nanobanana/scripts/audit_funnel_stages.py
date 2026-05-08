#!/usr/bin/env python3
"""Audit funnel-stage tagging across all format files (Phase 9.7-01).

Catalog inflation: 154/347 F-formats declare ``funnel_stages: [mofu, bofu]``
simultaneously and 125 declare ``[tofu, mofu]``. Filtering by funnel stage is
therefore semantically useless. F128 (Inventory Scarcity Alert) is tagged
"mofu+bofu" but is pure-BOFU; same for F378, F374, F370, F409, F399, F426, F127.

This module ranks each format's ``name + category + subcategory + angles +
best_for + event_tags`` against TOFU/MOFU/BOFU keyword lists, picks
``funnel_stage_primary = argmax(score)``, computes ``confidence = top/sum``,
and emits a CSV with one row per format. Plan 9.7-02 consumes the CSV to
inject ``funnel_stage_primary`` into each format's frontmatter.

Public surface:

* :data:`KEYWORDS_TOFU`, :data:`KEYWORDS_MOFU`, :data:`KEYWORDS_BOFU` — the
  keyword lists, exposed for tests and operator inspection.
* :func:`classify` — pure heuristic: takes a frontmatter dict, returns
  :class:`ClassifyResult`.
* :func:`main` — CLI entrypoint; writes CSV.

CLI:

    python plugins/nanobanana/scripts/audit_funnel_stages.py \\
        --formats-dir plugins/nanobanana/skills/generate-ad/references/formats \\
        --out plugins/nanobanana/skills/generate-ad/references/formats-funnel-audit.csv

Tie-breaker rule: when two stages tie on score, the first declared
``funnel_stages`` entry that maps to {tofu, mofu, bofu} wins. When all stages
score zero, we fall back to the first declared stage (lowercased), with
confidence ``0.0`` — the row is flagged ``low_confidence=true``.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Mapping

import yaml


# -----------------------------------------------------------------------------
# Keyword lists (Phase 9.7-01)
# -----------------------------------------------------------------------------
#
# Calibrated against the actual subcategories present in the 432-format
# catalog. Order is informational only — scoring is set-membership over
# matched keywords. We intentionally include both English and Brazilian
# Portuguese variants because subcategories mix both ("Confiança &
# Risco-Reverso", "Urgency & Scarcity", "Curiosity & Incompletion", ...).
#
# Whole-word matching is used (``\b``-style boundaries) so "off" doesn't
# accidentally match inside "office".
KEYWORDS_TOFU: list[str] = [
    "attention", "scroll-stop", "scroll stop", "scroll", "thumb-stop",
    "pattern interrupt", "pattern-interrupt",
    "curiosity", "curiosity-gap", "open loop", "open-loop", "incompletion",
    "hook", "intro", "awareness", "brand awareness",
    "visual world", "world-building", "controversial", "controversy",
    "bizarreness", "surprise", "shock", "bizarre", "weird", "strange",
    "trava-língua", "tongue twister", "mystery", "intriguing",
    "stop", "gancho", "atencao",
    "viral", "trend", "trending", "meme",
    "story arc", "story-arc",  # also MOFU but we credit story-driven attention TOFU
    "thumb stop",
]

KEYWORDS_MOFU: list[str] = [
    "myth", "fact", "faq", "frequently asked",
    "process", "workflow", "mechanism", "how it works", "how-it-works",
    "ingredient", "ingredients", "feature breakdown", "feature-breakdown",
    "infographic", "data visualization", "data viz", "chart", "graph",
    "comparison", "comparativo", "versus", "side-by-side", "side by side",
    "expert", "authority", "specialist", "doctor", "dr.",
    "explainer", "education", "educational", "tutorial", "how-to",
    "science", "research", "study", "evidence",
    "testimonial", "social proof", "social-proof", "depoimento",
    "before/after", "before-after",
    "transformation", "transformacao",
    "problem", "agitation", "solution", "pas",
    "narrative",
    "case study", "case-study",
    "demonstration", "demo",
    "review", "ranking", "best seller", "best-seller",
]

KEYWORDS_BOFU: list[str] = [
    "scarcity", "escassez", "urgency", "urgencia",
    "anchor", "ancoragem",
    "discount", "desconto", "off", "sale",
    "limited", "exclusiv", "exclusivo", "exclusivity", "restriction",
    "guarantee", "garantia", "risk reversal", "risk-reversal", "risco-reverso",
    "reclame aqui", "reclame-aqui",
    "offer", "oferta", "stock", "estoque", "countdown", "count-down",
    "shipping", "frete", "free trial", "teste gratis",
    "liquidation", "liquidacao", "flash sale", "flash-sale",
    "black friday", "black-friday", "cyber monday", "cyber-monday",
    "pricing", "price", "preco", "msrp", "anchor price",
    "retargeting", "last chance", "last-chance",
    "end-of-stock", "end of stock",
    "bundle", "kit", "combo", "upsell",
    "conversao", "conversion", "promo", "promotion",
    "collectible", "numbered", "limited edition",
    "fomo",
    "ultimo-estoque", "ultimo estoque",
    "trust", "confiança", "confianca",  # trust+risk-reverso = BOFU pre-purchase reassurance
]

_STAGES = ("tofu", "mofu", "bofu")


# -----------------------------------------------------------------------------
# Compile once
# -----------------------------------------------------------------------------
def _compile(keywords: list[str]) -> list[tuple[str, re.Pattern[str]]]:
    """Return [(keyword, compiled_regex)] with whole-word boundaries.

    We use lookbehind/lookahead on ``\\w`` rather than ``\\b`` because some
    keywords contain hyphens or accented characters that confuse Python's
    default word-boundary semantics under non-Unicode mode.
    """
    out: list[tuple[str, re.Pattern[str]]] = []
    for kw in keywords:
        pat = re.compile(rf"(?<!\w){re.escape(kw.lower())}(?!\w)", re.IGNORECASE)
        out.append((kw.lower(), pat))
    return out


_PATS: dict[str, list[tuple[str, re.Pattern[str]]]] = {
    "tofu": _compile(KEYWORDS_TOFU),
    "mofu": _compile(KEYWORDS_MOFU),
    "bofu": _compile(KEYWORDS_BOFU),
}


# -----------------------------------------------------------------------------
# Data
# -----------------------------------------------------------------------------
@dataclass(frozen=True)
class ClassifyResult:
    primary: str
    confidence: float
    scores: Mapping[str, int]
    evidence: Mapping[str, list[str]] = field(default_factory=dict)


# -----------------------------------------------------------------------------
# Heuristic
# -----------------------------------------------------------------------------
def _signal_text(meta: Mapping[str, object]) -> str:
    parts: list[str] = [
        str(meta.get("name") or ""),
        str(meta.get("category") or ""),
        str(meta.get("subcategory") or ""),
    ]
    for key in ("angles", "best_for", "event_tags"):
        v = meta.get(key) or []
        if isinstance(v, list):
            parts.extend(str(x) for x in v)
    return " ".join(parts).lower()


def _score(text: str, stage: str) -> tuple[int, list[str]]:
    score = 0
    matched: list[str] = []
    for kw, pat in _PATS[stage]:
        if pat.search(text):
            score += 1
            matched.append(kw)
    return score, matched


def _first_declared_in_known_set(funnel_stages: Iterable[object]) -> str:
    """Return the first declared stage that is one of {tofu, mofu, bofu}.

    Falls back to "mofu" if the declared list is empty or contains nothing
    in the known set (rare — observed only on `pos-venda` entries).
    """
    for raw in funnel_stages or []:
        s = str(raw).strip().lower()
        if s in _STAGES:
            return s
    return "mofu"


def classify(meta: Mapping[str, object]) -> ClassifyResult:
    """Score the format frontmatter against TOFU/MOFU/BOFU keyword lists.

    Returns ``ClassifyResult`` with:

    * ``primary`` — argmax stage. Ties broken by first declared
      ``funnel_stages`` entry that lives in {tofu, mofu, bofu}.
    * ``confidence`` — top_score / sum_scores (0 when no match).
    * ``scores`` — mapping of stage→raw count.
    * ``evidence`` — mapping of stage→list of matched keywords.
    """
    text = _signal_text(meta)
    scores: dict[str, int] = {}
    evidence: dict[str, list[str]] = {}
    for stage in _STAGES:
        s, matched = _score(text, stage)
        scores[stage] = s
        evidence[stage] = matched

    total = sum(scores.values())
    if total == 0:
        primary = _first_declared_in_known_set(meta.get("funnel_stages") or [])
        return ClassifyResult(
            primary=primary,
            confidence=0.0,
            scores=scores,
            evidence=evidence,
        )

    top = max(scores.values())
    tied = [s for s in _STAGES if scores[s] == top]
    if len(tied) == 1:
        primary = tied[0]
    else:
        # Tie-breaker: first declared funnel_stage in the tied set; if none,
        # fall back to the first tied stage in canonical order.
        declared = [str(x).strip().lower() for x in (meta.get("funnel_stages") or [])]
        primary = next(
            (d for d in declared if d in tied),
            tied[0],
        )

    return ClassifyResult(
        primary=primary,
        confidence=top / total,
        scores=scores,
        evidence=evidence,
    )


# -----------------------------------------------------------------------------
# Frontmatter loader (lightweight — does not require a template block)
# -----------------------------------------------------------------------------
def _parse_frontmatter(md_path: Path) -> dict:
    text = md_path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        raise ValueError(f"{md_path}: missing leading frontmatter delimiter")
    try:
        _, fm_block, _body = text.split("---\n", 2)
    except ValueError as e:
        raise ValueError(f"{md_path}: malformed frontmatter delimiters") from e
    fm = yaml.safe_load(fm_block) or {}
    if not isinstance(fm, dict):
        raise ValueError(f"{md_path}: frontmatter is not a YAML mapping")
    return fm


# -----------------------------------------------------------------------------
# CLI
# -----------------------------------------------------------------------------
DEFAULT_FORMATS_DIR = (
    Path(__file__).resolve().parent.parent
    / "skills" / "generate-ad" / "references" / "formats"
)
DEFAULT_OUT = (
    Path(__file__).resolve().parent.parent
    / "skills" / "generate-ad" / "references" / "formats-funnel-audit.csv"
)

CSV_COLUMNS = [
    "format_id",
    "current_stages",
    "primary_inferred",
    "confidence",
    "evidence_keywords",
    "low_confidence",
]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Audit funnel-stage tagging across format files. Emits a CSV with "
            "the heuristic-inferred funnel_stage_primary per format."
        ),
    )
    parser.add_argument(
        "--formats-dir", type=Path, default=DEFAULT_FORMATS_DIR,
        help="Directory containing format .md files (default: real formats dir)",
    )
    parser.add_argument(
        "--out", type=Path, default=DEFAULT_OUT,
        help="Output CSV path (default: references/formats-funnel-audit.csv)",
    )
    parser.add_argument(
        "--threshold", type=float, default=0.5,
        help="Confidence below this sets low_confidence=true (informational only).",
    )
    parser.add_argument(
        "--summary", action="store_true",
        help="After writing CSV, print stage distribution + low_confidence count.",
    )
    args = parser.parse_args(argv)

    if not args.formats_dir.is_dir():
        print(f"audit_funnel_stages: formats-dir not found: {args.formats_dir}",
              file=sys.stderr)
        return 2

    md_paths = sorted(args.formats_dir.glob("*.md"))
    if not md_paths:
        print(f"audit_funnel_stages: no .md files in {args.formats_dir}",
              file=sys.stderr)
        return 2

    rows: list[dict] = []
    stage_counts: dict[str, int] = {s: 0 for s in _STAGES}
    low_count = 0
    for path in md_paths:
        try:
            fm = _parse_frontmatter(path)
        except ValueError as e:
            print(f"audit_funnel_stages: skipping {path.name}: {e}",
                  file=sys.stderr)
            continue
        fmt_id = str(fm.get("id") or path.stem.split("-", 1)[0])
        current_stages = list(fm.get("funnel_stages") or [])
        res = classify(fm)
        evidence_flat: list[str] = []
        for stage in _STAGES:
            evidence_flat.extend(res.evidence.get(stage, []))
        # Deduplicate while preserving order
        seen: set[str] = set()
        evidence_dedup = [
            kw for kw in evidence_flat
            if not (kw in seen or seen.add(kw))
        ]
        low = res.confidence < args.threshold
        rows.append({
            "format_id": fmt_id,
            "current_stages": ";".join(str(s) for s in current_stages),
            "primary_inferred": res.primary,
            "confidence": f"{res.confidence:.3f}",
            "evidence_keywords": ";".join(evidence_dedup),
            "low_confidence": "true" if low else "false",
        })
        stage_counts[res.primary] += 1
        if low:
            low_count += 1

    rows.sort(key=lambda r: r["format_id"])

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        w.writeheader()
        w.writerows(rows)

    if args.summary:
        print(f"audit_funnel_stages: wrote {len(rows)} rows → {args.out}")
        for s in _STAGES:
            print(f"  {s.upper()}: {stage_counts[s]}")
        print(f"  low_confidence (<{args.threshold}): {low_count}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
