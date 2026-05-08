"""Phase 9.8-01: hand-curated MOFU + TOFU brief invariants.

Each new brief must:
  - Exist on disk at references/formats/<FID>-designer-brief.yaml
  - Validate against the Draft 2020-12 schema (additionalProperties:false)
  - Have format_id matching the filename stem
  - Be marked human_reviewed: true
  - Have ≥2 hero_options (per CONTEXT.md spec)
  - Have ≥5 forbidden supporting_elements including the standard anti-AI trio
  - Have ≥4 examples_to_avoid

Audit invariant: after Plan 9.8-01 lands, the catalog must show:
  - MOFU eligible (brief + {HERO_SCENE}): ≥8
  - TOFU eligible (brief + {HERO_SCENE}): ≥10
  - 30-cell smoke threshold met across funnel
"""
from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from lib.designer_brief import (
    has_designer_brief,
    load_designer_brief,
)


SKILL_ROOT = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILL_ROOT / "references" / "formats"

# Hand-curated picks per Phase 9.8-01 plan.
MOFU_NEW_BRIEFS = ["F239", "F154", "C55", "C60", "C69", "F223", "F252", "F443", "F236"]
TOFU_NEW_BRIEFS = ["F410", "F371", "F389", "G06"]
ALL_NEW_BRIEFS = MOFU_NEW_BRIEFS + TOFU_NEW_BRIEFS

# Standard anti-AI / anti-Mercado-Livre forbidden vocabulary.
STANDARD_FORBIDDEN_TOKENS = [
    "gibberish-bottle-label",
    "hallucinated-product-name",
    "mercado-livre-aesthetic",
]


@pytest.mark.parametrize("fid", ALL_NEW_BRIEFS)
def test_new_brief_exists(fid: str) -> None:
    assert has_designer_brief(fid, formats_dir=FORMATS_DIR), (
        f"missing {fid}-designer-brief.yaml in {FORMATS_DIR}"
    )


@pytest.mark.parametrize("fid", ALL_NEW_BRIEFS)
def test_new_brief_validates_against_schema(fid: str) -> None:
    # load_designer_brief runs validate_brief internally.
    brief = load_designer_brief(fid, formats_dir=FORMATS_DIR)
    assert brief["format_id"] == fid


@pytest.mark.parametrize("fid", ALL_NEW_BRIEFS)
def test_new_brief_human_reviewed(fid: str) -> None:
    brief = load_designer_brief(fid, formats_dir=FORMATS_DIR)
    assert brief["human_reviewed"] is True, (
        f"{fid}: hand-curated briefs must set human_reviewed: true"
    )


@pytest.mark.parametrize("fid", ALL_NEW_BRIEFS)
def test_new_brief_has_min_two_hero_options(fid: str) -> None:
    brief = load_designer_brief(fid, formats_dir=FORMATS_DIR)
    assert len(brief["hero_options"]) >= 2, (
        f"{fid}: per CONTEXT.md, hero_options must have ≥2 entries"
    )


@pytest.mark.parametrize("fid", ALL_NEW_BRIEFS)
def test_new_brief_forbids_standard_anti_patterns(fid: str) -> None:
    brief = load_designer_brief(fid, formats_dir=FORMATS_DIR)
    forbidden = set(brief["supporting_elements"]["forbidden"])
    missing = [
        token for token in STANDARD_FORBIDDEN_TOKENS
        if token not in forbidden
    ]
    assert not missing, (
        f"{fid}: forbidden list missing standard anti-patterns {missing}; "
        f"have={sorted(forbidden)}"
    )


@pytest.mark.parametrize("fid", ALL_NEW_BRIEFS)
def test_new_brief_has_min_four_examples_to_avoid(fid: str) -> None:
    brief = load_designer_brief(fid, formats_dir=FORMATS_DIR)
    assert len(brief["examples_to_avoid"]) >= 4, (
        f"{fid}: per CONTEXT.md, examples_to_avoid must have ≥4 entries"
    )


@pytest.mark.parametrize("fid", ALL_NEW_BRIEFS)
def test_new_brief_has_min_five_optional_supporting(fid: str) -> None:
    brief = load_designer_brief(fid, formats_dir=FORMATS_DIR)
    optional = brief["supporting_elements"]["optional"]
    assert len(optional) >= 5, (
        f"{fid}: per CONTEXT.md, optional supporting_elements must have ≥5 entries"
    )


@pytest.mark.parametrize("fid", ALL_NEW_BRIEFS)
def test_new_brief_has_min_three_mood_words(fid: str) -> None:
    brief = load_designer_brief(fid, formats_dir=FORMATS_DIR)
    assert len(brief["mood"]) >= 3, (
        f"{fid}: mood needs ≥3 adjectives for design-writer guidance"
    )


# ---- Audit invariant: 30-cell smoke eligibility -----------------------


def _eligible_per_stage() -> dict[str, list[str]]:
    """Replay the Phase 9.7 eligibility query: format_id whose audit-CSV
    primary stage is X AND who has a -designer-brief.yaml AND whose .md
    contains {HERO_SCENE}."""
    import csv
    audit_csv = SKILL_ROOT / "references" / "formats-funnel-audit.csv"
    existing_briefs = {
        f.stem.replace("-designer-brief", "")
        for f in FORMATS_DIR.glob("*-designer-brief.yaml")
    }
    eligible = {"tofu": [], "mofu": [], "bofu": []}
    with open(audit_csv) as fp:
        for row in csv.DictReader(fp):
            fid = row["format_id"]
            stage = row["primary_inferred"]
            try:
                conf = float(row["confidence"])
            except ValueError:
                continue
            if stage not in eligible or conf < 0.6:
                continue
            if fid not in existing_briefs:
                continue
            md_files = list(FORMATS_DIR.glob(f"{fid}-*.md"))
            if not md_files:
                continue
            text = md_files[0].read_text(encoding="utf-8")
            if "{HERO_SCENE}" not in text:
                continue
            eligible[stage].append(fid)
    return eligible


def test_audit_invariant_mofu_eligible_min_8() -> None:
    eligible = _eligible_per_stage()
    assert len(eligible["mofu"]) >= 8, (
        f"MOFU eligible (brief + HERO_SCENE) is "
        f"{len(eligible['mofu'])}/8 — gap closure incomplete: {eligible['mofu']}"
    )


def test_audit_invariant_tofu_eligible_min_10() -> None:
    eligible = _eligible_per_stage()
    assert len(eligible["tofu"]) >= 10, (
        f"TOFU eligible (brief + HERO_SCENE) is "
        f"{len(eligible['tofu'])}/10 — gap closure incomplete: {eligible['tofu']}"
    )


def test_audit_invariant_bofu_eligible_min_10() -> None:
    """BOFU was already ≥11 pre-9.8 — sanity check we didn't regress."""
    eligible = _eligible_per_stage()
    assert len(eligible["bofu"]) >= 10, (
        f"BOFU eligible regressed: {len(eligible['bofu'])}/10"
    )


def test_audit_invariant_total_eligible_min_30() -> None:
    eligible = _eligible_per_stage()
    total = sum(len(v) for v in eligible.values())
    assert total >= 30, (
        f"Total eligible (brief + HERO_SCENE) is {total}/30 — "
        f"30-cell smoke not feasible. Per stage: "
        f"TOFU={len(eligible['tofu'])} MOFU={len(eligible['mofu'])} "
        f"BOFU={len(eligible['bofu'])}"
    )
