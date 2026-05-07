"""Tests for lib.iniciar — context.md renderer + matriz expander + C1–C22 rule helpers.

Plan: 08.1-01 (Wave 1, autonomous). RED phase asserts that the public API
(`IniciarInput`, `render_context_md`, `expand_matriz`, `INCOMPATIBLE_HOOK_PLACEMENT`)
exists and behaves per the contract; before lib/iniciar.py lands, these tests fail
with ImportError, satisfying TDD's RED gate.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest
import yaml

_SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))

# Imported lazily inside tests so that, during the RED phase, collection still
# succeeds and individual tests fail with ImportError rather than the whole
# module being unloadable.

FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"
SCHEMA_PATH = _SKILL_DIR / "references" / "schemas" / "context.schema.json"


def _minimal_payload_kwargs() -> dict:
    """Standard kwargs for IniciarInput, mirroring the YAML fixture."""
    return {
        "slug": "omega-3",
        "pipeline_version": "1.0",
        "funnel": "bofu",
        "persona": "ana-55",
        "oferta": "trial",
        "placements": ["ig_feed", "ig_stories"],
        "hooks": ["dor", "ganho", "prova"],
        "frameworks": ["AIDA", "PAS"],
        "formatos_familia": ["F121", "F122"],
        "big_idea": "Energia que volta aos 55 com ômega-3 de pesca direta",
        "mecanismo_unico": {
            "nome": "EPA+DHA 1:1 forma triglicerídea",
            "por_que_funciona": "absorção 70% maior vs. forma etil-éster, comprovado em ensaio clínico",
        },
        "defaults": {"severidade_validacao": "warn"},
        "copy_bank_ref": "copy_bank.yaml",
        "design_bank_ref": "design_bank.yaml",
    }


# ---------------------------------------------------------------------------
# render_context_md
# ---------------------------------------------------------------------------


def test_render_context_md_emits_schema_conformant_frontmatter():
    """Frontmatter must validate against context.schema.json (Draft 2020-12)."""
    from jsonschema import Draft202012Validator

    from lib.iniciar import IniciarInput, render_context_md

    payload = IniciarInput(**_minimal_payload_kwargs())
    rendered = render_context_md(payload)

    assert isinstance(rendered, str)
    assert rendered.startswith("---\n"), "must open with YAML frontmatter delimiter"

    # Split first --- block from body.
    head, _, rest = rendered.partition("\n---\n")
    assert head.startswith("---\n")
    fm_text = head[len("---\n"):]

    fm = yaml.safe_load(fm_text)
    assert isinstance(fm, dict)

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator(schema).validate(fm)

    # Schema-strict subset only — additionalProperties:false on the root object.
    assert set(fm.keys()) == {
        "campanha_slug",
        "pipeline_version",
        "copy_bank_ref",
        "design_bank_ref",
        "criativos",
    }
    assert fm["campanha_slug"] == "omega-3"
    assert fm["pipeline_version"] == "1.0"
    assert fm["criativos"] == []


def test_render_context_md_includes_extended_section_in_body():
    """The markdown body must carry operator-confirmed semantic sections."""
    from lib.iniciar import IniciarInput, render_context_md

    payload = IniciarInput(**_minimal_payload_kwargs())
    rendered = render_context_md(payload)
    _, _, body = rendered.partition("\n---\n")

    for heading in (
        "## Funil",
        "## Persona",
        "## Oferta",
        "## Big Idea",
        "## Mecanismo Único",
        "## Defaults",
    ):
        assert heading in body, f"missing extended-section heading: {heading}"


def test_render_context_md_loads_minimal_fixture():
    """The YAML fixture mirrors the dataclass payload and renders successfully."""
    from lib.iniciar import IniciarInput, render_context_md

    fixture = yaml.safe_load((FIXTURES_DIR / "iniciar_minimal_input.yaml").read_text(encoding="utf-8"))
    payload = IniciarInput(**fixture)
    rendered = render_context_md(payload)
    assert "campanha_slug: omega-3" in rendered


# ---------------------------------------------------------------------------
# expand_matriz
# ---------------------------------------------------------------------------


def test_expand_matriz_cartesian_product():
    from lib.iniciar import expand_matriz

    cells = expand_matriz(
        personas=["a", "b"],
        hooks=["h1", "h2", "h3"],
        frameworks=["aida", "pas"],
        formatos_familia=["f1", "f2"],
        placements=["ig-feed", "ig-stories"],
    )

    # 2 * 3 * 2 * 2 * 2 = 48
    assert len(cells) == 48
    ids = [c["id"] for c in cells]
    assert len(set(ids)) == 48, "cell ids must be unique"

    for c in cells:
        assert set(c.keys()) >= {
            "id",
            "persona",
            "hook",
            "framework",
            "formato_familia",
            "placement",
            "incompatible",
            "incompatible_reason",
        }
        # 5-segment id `<persona>_<hook>_<framework>_<formato>_<placement>`
        # — segments separated by '_', so exactly 4 underscores.
        assert c["id"].count("_") == 4
        parts = c["id"].split("_")
        assert parts == [c["persona"], c["hook"], c["framework"], c["formato_familia"], c["placement"]]
        # Each segment must be kebab/digits to keep IDs operationally clean.
        seg_re = re.compile(r"^[a-z0-9][a-z0-9-]*$")
        for seg in parts:
            assert seg_re.fullmatch(seg), f"bad segment: {seg!r} in {c['id']!r}"


def test_expand_matriz_marks_incompatible_cells():
    from lib.iniciar import INCOMPATIBLE_HOOK_PLACEMENT, expand_matriz

    assert isinstance(INCOMPATIBLE_HOOK_PLACEMENT, frozenset)
    assert len(INCOMPATIBLE_HOOK_PLACEMENT) >= 1
    # Pick any documented incompatible (hook, placement) pair.
    bad_hook, bad_placement = next(iter(INCOMPATIBLE_HOOK_PLACEMENT))

    cells = expand_matriz(
        personas=["x"],
        hooks=[bad_hook, "neutral-hook"],
        frameworks=["aida"],
        formatos_familia=["f1"],
        placements=[bad_placement, "ig-feed"],
    )

    by_combo = {(c["hook"], c["placement"]): c for c in cells}
    flagged = by_combo[(bad_hook, bad_placement)]
    assert flagged["incompatible"] is True
    assert flagged["incompatible_reason"]
    assert isinstance(flagged["incompatible_reason"], str)

    # Cells outside the incompatible set must be False with reason None.
    safe = by_combo[("neutral-hook", "ig-feed")]
    assert safe["incompatible"] is False
    assert safe["incompatible_reason"] is None


def test_expand_matriz_emits_yaml_compatible_structure():
    from lib.iniciar import expand_matriz

    cells = expand_matriz(
        personas=["a"],
        hooks=["h1", "h2"],
        frameworks=["aida"],
        formatos_familia=["f1"],
        placements=["ig-feed"],
    )
    payload = {"cells": cells}
    dumped = yaml.safe_dump(payload, allow_unicode=True, sort_keys=False)
    reloaded = yaml.safe_load(dumped)
    assert reloaded == payload


# ---------------------------------------------------------------------------
# IniciarInput validation
# ---------------------------------------------------------------------------


def test_input_validation_rejects_bad_slug():
    from lib.iniciar import IniciarInput, render_context_md

    kwargs = _minimal_payload_kwargs()
    kwargs["slug"] = "Omega-3"  # uppercase — violates assert_valid_slug
    payload = IniciarInput(**kwargs)
    with pytest.raises((ValueError, Exception)) as exc_info:
        render_context_md(payload)
    # ConventionViolation is a subclass of Exception; ensure it's about the slug.
    assert "slug" in str(exc_info.value).lower() or "campaign" in str(exc_info.value).lower()


def test_input_validation_rejects_unknown_funnel():
    from lib.iniciar import IniciarInput, render_context_md

    kwargs = _minimal_payload_kwargs()
    kwargs["funnel"] = "MID"  # not in {"tofu","mofu","bofu"}
    payload = IniciarInput(**kwargs)
    with pytest.raises(ValueError) as exc_info:
        render_context_md(payload)
    assert "funnel" in str(exc_info.value).lower() or "funil" in str(exc_info.value).lower()


# ---------------------------------------------------------------------------
# Rule helpers — registry sanity (deeper coverage in 08.1-02)
# ---------------------------------------------------------------------------


def test_rules_registry_exposes_c01_through_c22():
    from lib.iniciar import RULES

    expected = {f"C{n:02d}" for n in range(1, 23)}
    assert set(RULES.keys()) == expected
    for rule_id, fn in RULES.items():
        assert callable(fn), f"{rule_id} must be callable"


def test_rule_helpers_pure_no_io(tmp_path):
    """Rules accept (frontmatter, body, matriz, *, verify_evidence) and return Issue|None."""
    from lib.iniciar import RULES

    # Minimal valid-ish payload — many rules will return None on this.
    fm = {
        "campanha_slug": "omega-3",
        "pipeline_version": "1.0",
        "copy_bank_ref": "copy_bank.yaml",
        "design_bank_ref": "design_bank.yaml",
        "criativos": [],
    }
    body = "## Funil\nbofu\n\n## Persona\nana-55\n"
    matriz = {"cells": []}

    for rule_id, fn in RULES.items():
        result = fn(fm, body, matriz, verify_evidence=False)
        # Must be either None or an Issue with the rule_id field set.
        if result is not None:
            assert getattr(result, "rule_id", None) == rule_id
            assert getattr(result, "severity", None) in {"hard", "warn", "off"}
            assert isinstance(getattr(result, "message", None), str)


def test_c20_skipped_unless_verify_evidence_flag():
    """C20 (`evidence-link verification`) is opt-in per D-014."""
    from lib.iniciar import RULES

    fm = {
        "campanha_slug": "omega-3",
        "pipeline_version": "1.0",
        "copy_bank_ref": "copy_bank.yaml",
        "design_bank_ref": "design_bank.yaml",
        "criativos": [],
    }
    body = "## Mecanismo Único\nclaim sem link de evidência\n"
    matriz = {"cells": []}

    # With verify_evidence=False, C20 must short-circuit to None.
    assert RULES["C20"](fm, body, matriz, verify_evidence=False) is None
