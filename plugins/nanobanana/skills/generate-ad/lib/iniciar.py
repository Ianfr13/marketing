"""Pure-Python core of the `iniciar` subcommand.

Renders a schema-conformant ``context.md`` (YAML frontmatter + extended markdown
body) and expands operator-confirmed flags into a ``matriz_teste`` cell list.
Also exposes pure helper functions for the C1–C22 schema rules consumed by
``scripts/validate_spec.py`` (Phase 08.1-02).

Zero I/O, zero subprocess. Designed so the CLI script (08.1-03) and the
validator script (08.1-02) can both import from a single contract module.

Plan: 08.1-01 (Wave 1, autonomous, TDD).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence

import yaml

from .conventions import (
    PIPELINE_VERSION_RE,
    assert_valid_pipeline_version,
    assert_valid_relative_path,
    assert_valid_slug,
)


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

#: Allowed funnel stages — operator-confirmed semantic decision (08.1-CONTEXT).
ALLOWED_FUNNELS: frozenset[str] = frozenset({"tofu", "mofu", "bofu"})

#: Allowed severity settings for ``defaults.severidade_validacao``.
ALLOWED_SEVERITIES: frozenset[str] = frozenset({"hard", "warn", "off"})

#: Allowed values for ``defaults.bucket_floor_mode`` (Phase 8.5-05 / BUG-5).
#: ``strict`` (default, back-compat): each volume bucket needs ≥ 60% × target.
#: ``proportional``: floor scales with ``min(volume_scraped / target_total, 1.0)``
#: so small campaigns under target_total (145) hit a smaller floor; large
#: campaigns clamp back to strict behaviour.
#: ``off``: skip the bucket check entirely (dev / test only).
ALLOWED_BUCKET_FLOOR_MODES: frozenset[str] = frozenset({"strict", "proportional", "off"})

#: 5-segment matriz cell-id regex — distinct from the 6-segment ``CELL_ID_RE``
#: in lib.conventions.py (which targets the downstream pipeline cell id that
#: includes a sixth ``slug``/``oferta`` segment). The matriz expander emits
#: ``<persona>_<hook>_<framework>_<formato>_<placement>`` ids, scoped to the
#: cells the operator chose to test.
MATRIZ_CELL_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*(_[a-z0-9][a-z0-9-]*){4}$")

#: Documented incompatible (hook, placement) pairs that the expander must mark.
#: This is intentionally tiny — surface guidance for the operator rather than
#: an exhaustive catalogue. Expansion is the operator's responsibility.
#: NOTE: every dimension value is kebab-only (no underscores), because
#: ``MATRIZ_CELL_ID_RE`` uses ``_`` as the segment separator. Placement values
#: use ``ig-feed-static`` (kebab) rather than the platform-API form
#: ``ig_feed_static`` (snake). The CLI layer is responsible for normalising
#: operator input to kebab before passing it down.
INCOMPATIBLE_HOOK_PLACEMENT: frozenset[tuple[str, str]] = frozenset({
    # video-only hooks cannot live in a static-image placement
    ("video-only", "ig-feed-static"),
    # vertical-only hooks (e.g. full-bleed reels) do not fit feed squares
    ("vertical-only", "ig-feed-square"),
})

#: Human-readable reasons for the incompatibility flags above.
_INCOMPAT_REASONS: dict[tuple[str, str], str] = {
    ("video-only", "ig-feed-static"): "video-only hook cannot render in a static-image placement",
    ("vertical-only", "ig-feed-square"): "vertical-only hook does not fit a square placement",
}


# ---------------------------------------------------------------------------
# Inputs
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class IniciarInput:
    """Operator-confirmed inputs for ``iniciar``.

    All fields are kept frozen so that ``render_context_md`` and ``expand_matriz``
    cannot mutate the operator's payload. Validation runs at use-site (the
    renderer) rather than ``__post_init__`` so callers can construct invalid
    instances for testing/inspection purposes.
    """

    slug: str
    funnel: str
    persona: str
    oferta: str
    placements: Sequence[str]
    hooks: Sequence[str]
    frameworks: Sequence[str]
    formatos_familia: Sequence[str]
    big_idea: str
    mecanismo_unico: Mapping[str, Any]
    pipeline_version: str = "1.0"
    defaults: Mapping[str, Any] = field(
        default_factory=lambda: {
            "severidade_validacao": "warn",
            "bucket_floor_mode": "strict",  # Phase 8.5-05 — back-compat default
        }
    )
    copy_bank_ref: str = "copy_bank.yaml"
    design_bank_ref: str = "design_bank.yaml"


# ---------------------------------------------------------------------------
# Issue dataclass + rules registry
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Issue:
    """A rule-helper finding consumed by ``scripts/validate_spec.py``."""

    rule_id: str
    severity: str  # 'hard' | 'warn' | 'off'
    message: str


# ---------------------------------------------------------------------------
# Renderer
# ---------------------------------------------------------------------------


def _validate_payload(payload: IniciarInput) -> None:
    """Apply structural + semantic guards before rendering."""
    assert_valid_slug(payload.slug)

    if not isinstance(payload.pipeline_version, str) or not PIPELINE_VERSION_RE.fullmatch(
        payload.pipeline_version
    ):
        # Schema requires ``^\d+\.\d+$`` — re-route through the convention helper
        # to keep the error message consistent project-wide.
        assert_valid_pipeline_version(payload.pipeline_version)

    if payload.funnel not in ALLOWED_FUNNELS:
        raise ValueError(
            f"funnel must be one of {sorted(ALLOWED_FUNNELS)}, got {payload.funnel!r}"
        )

    assert_valid_relative_path(payload.copy_bank_ref)
    assert_valid_relative_path(payload.design_bank_ref)

    severity = payload.defaults.get("severidade_validacao", "warn") if payload.defaults else "warn"
    if severity not in ALLOWED_SEVERITIES:
        raise ValueError(
            f"defaults.severidade_validacao must be one of {sorted(ALLOWED_SEVERITIES)}, got {severity!r}"
        )

    bucket_mode = (
        payload.defaults.get("bucket_floor_mode", "strict") if payload.defaults else "strict"
    )
    if bucket_mode not in ALLOWED_BUCKET_FLOOR_MODES:
        raise ValueError(
            f"defaults.bucket_floor_mode must be one of "
            f"{sorted(ALLOWED_BUCKET_FLOOR_MODES)}, got {bucket_mode!r}"
        )

    for label, value in (
        ("persona", payload.persona),
        ("oferta", payload.oferta),
        ("big_idea", payload.big_idea),
    ):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{label} must be a non-empty string")

    for label, seq in (
        ("placements", payload.placements),
        ("hooks", payload.hooks),
        ("frameworks", payload.frameworks),
        ("formatos_familia", payload.formatos_familia),
    ):
        if not isinstance(seq, (list, tuple)) or len(seq) == 0:
            raise ValueError(f"{label} must be a non-empty list")


def _frontmatter_dict(payload: IniciarInput) -> dict[str, Any]:
    """Return ONLY the schema-strict fields (additionalProperties:false)."""
    return {
        "campanha_slug": payload.slug,
        "pipeline_version": payload.pipeline_version,
        "copy_bank_ref": payload.copy_bank_ref,
        "design_bank_ref": payload.design_bank_ref,
        "criativos": [],  # populated downstream by build_prompts
    }


def _format_list(items: Iterable[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def _render_extended_body(payload: IniciarInput) -> str:
    """Markdown sections that live OUTSIDE the schema-validated frontmatter."""
    severity = payload.defaults.get("severidade_validacao", "warn") if payload.defaults else "warn"
    bucket_mode = (
        payload.defaults.get("bucket_floor_mode", "strict") if payload.defaults else "strict"
    )

    mecanismo_lines: list[str] = []
    for key, value in payload.mecanismo_unico.items():
        mecanismo_lines.append(f"- **{key}:** {value}")
    mecanismo_block = "\n".join(mecanismo_lines) if mecanismo_lines else "_não informado_"

    placements_block = _format_list(payload.placements)
    hooks_block = _format_list(payload.hooks)
    frameworks_block = _format_list(payload.frameworks)
    formatos_block = _format_list(payload.formatos_familia)

    return (
        f"## Funil\n\n{payload.funnel}\n\n"
        f"## Persona\n\n{payload.persona}\n\n"
        f"## Oferta\n\n{payload.oferta}\n\n"
        f"## Big Idea\n\n{payload.big_idea}\n\n"
        f"## Mecanismo Único\n\n{mecanismo_block}\n\n"
        f"## Placements\n\n{placements_block}\n\n"
        f"## Hooks\n\n{hooks_block}\n\n"
        f"## Frameworks\n\n{frameworks_block}\n\n"
        f"## Formatos Família\n\n{formatos_block}\n\n"
        f"## Defaults\n\n"
        f"- **severidade_validacao:** {severity}\n"
        f"- **bucket_floor_mode:** {bucket_mode}\n"
    )


def render_context_md(payload: IniciarInput) -> str:
    """Render ``context.md`` from operator-confirmed inputs.

    The returned string layout::

        ---
        <YAML frontmatter — schema-strict subset only>
        ---

        ## Funil
        ...
        ## Defaults
        ...

    Frontmatter is guaranteed to validate against
    ``references/schemas/context.schema.json`` (Draft 2020-12).
    """
    _validate_payload(payload)

    fm = _frontmatter_dict(payload)
    fm_yaml = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False)
    body = _render_extended_body(payload)

    return f"---\n{fm_yaml}---\n\n{body}"


# ---------------------------------------------------------------------------
# Matriz expander
# ---------------------------------------------------------------------------


def _cell_id(persona: str, hook: str, framework: str, formato: str, placement: str) -> str:
    """Build a 5-segment kebab-of-snake cell id and assert its shape."""
    cell_id = f"{persona}_{hook}_{framework}_{formato}_{placement}"
    if not MATRIZ_CELL_ID_RE.fullmatch(cell_id):
        raise ValueError(
            f"matriz cell id {cell_id!r} violates 5-segment kebab convention "
            f"(each segment must match ^[a-z0-9][a-z0-9-]*$)"
        )
    return cell_id


def expand_matriz(
    *,
    personas: Sequence[str],
    hooks: Sequence[str],
    frameworks: Sequence[str],
    formatos_familia: Sequence[str],
    placements: Sequence[str],
) -> list[dict[str, Any]]:
    """Cartesian-product expansion of operator-confirmed dimensions.

    Returns a list of cell dicts shaped::

        {
          "id": "<persona>_<hook>_<framework>_<formato>_<placement>",
          "persona": str, "hook": str, "framework": str,
          "formato_familia": str, "placement": str,
          "incompatible": bool,
          "incompatible_reason": str | None,
        }

    Cells whose ``(hook, placement)`` pair is in ``INCOMPATIBLE_HOOK_PLACEMENT``
    carry ``incompatible=True`` and a populated reason. All other cells carry
    ``incompatible=False`` and ``incompatible_reason=None``.

    Phase 9.1 router integration: when ``formatos_familia`` is the singleton
    sentinel ``["__router__"]`` (see :data:`format_router.ROUTER_SENTINEL`),
    each hook's format is derived from
    :func:`format_router.derive_formatos_per_hook` and the cell receives an
    extra ``formato_router`` field carrying the uppercase F-id. The
    ``formato_familia`` field stores the lowercased form to satisfy
    ``MATRIZ_CELL_ID_RE``. Operator-supplied lists (anything other than the
    sentinel) preserve legacy override behaviour.
    """
    # Phase 9.1: optional router-driven derivation.
    from .format_router import ROUTER_SENTINEL, derive_formatos_per_hook

    formats_dir = (
        Path(__file__).resolve().parent.parent / "references" / "formats"
    )
    use_router = list(formatos_familia) == [ROUTER_SENTINEL]
    router_map: dict[str, str] = (
        derive_formatos_per_hook(list(hooks), formats_dir=formats_dir)
        if use_router else {}
    )

    cells: list[dict[str, Any]] = []
    for persona in personas:
        for hook in hooks:
            if use_router:
                resolved_uc = router_map[hook]
                effective_formatos = [resolved_uc.lower()]
            else:
                effective_formatos = list(formatos_familia)
            for framework in frameworks:
                for formato in effective_formatos:
                    for placement in placements:
                        cid = _cell_id(persona, hook, framework, formato, placement)
                        incompat = (hook, placement) in INCOMPATIBLE_HOOK_PLACEMENT
                        reason = _INCOMPAT_REASONS.get((hook, placement)) if incompat else None
                        cell = {
                            "id": cid,
                            "persona": persona,
                            "hook": hook,
                            "framework": framework,
                            "formato_familia": formato,
                            "placement": placement,
                            "incompatible": incompat,
                            "incompatible_reason": reason,
                        }
                        if use_router:
                            cell["formato_router"] = router_map[hook]
                        cells.append(cell)
    return cells


# ---------------------------------------------------------------------------
# C1–C22 rule helpers
# ---------------------------------------------------------------------------
#
# Each helper is pure: ``(frontmatter_dict, body_text, matriz_dict, *,
# verify_evidence: bool = False) -> Issue | None``.
#
# Severity policy (mirrors 08.1-CONTEXT.md):
#   - C1–C12 + C20: hard-fail unconditionally
#   - C13–C19 + C21–C22: severity comes from frontmatter/defaults at the
#     validator script (08.1-02). Helpers default to ``warn`` here; the
#     validator overrides per ``defaults.severidade_validacao``.
#   - C20: SKIP (return None) unless ``verify_evidence=True`` (D-014).
#
# Helpers report only the *minimal* viable check needed by 08.1-02 — deeper
# semantic coverage lands in dedicated plans. The contract this plan needs is:
# the registry exists, every rule id is callable, signatures are uniform.

RuleFn = Callable[..., "Issue | None"]


def _hard(rule_id: str, message: str) -> Issue:
    return Issue(rule_id=rule_id, severity="hard", message=message)


def _warn(rule_id: str, message: str) -> Issue:
    return Issue(rule_id=rule_id, severity="warn", message=message)


def _has_section(body: str, heading: str) -> bool:
    return heading in body


# ----- C1–C12: hard-fail rules ---------------------------------------------


def C01_campanha_slug_present(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C01 — campanha_slug must be present and non-empty."""
    if not fm.get("campanha_slug"):
        return _hard("C01", "campanha_slug missing or empty")
    return None


def C02_pipeline_version_format(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C02 — pipeline_version must match ^\\d+\\.\\d+$."""
    v = fm.get("pipeline_version")
    if not isinstance(v, str) or not re.fullmatch(r"^\d+\.\d+$", v):
        return _hard("C02", f"pipeline_version invalid: {v!r}")
    return None


def C03_copy_bank_ref_relative(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C03 — copy_bank_ref must be a safe relative path."""
    ref = fm.get("copy_bank_ref")
    if not isinstance(ref, str) or not ref or ref.startswith("/") or ".." in ref.split("/"):
        return _hard("C03", f"copy_bank_ref invalid (must be relative, no '..'): {ref!r}")
    return None


def C04_design_bank_ref_relative(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C04 — design_bank_ref must be a safe relative path."""
    ref = fm.get("design_bank_ref")
    if not isinstance(ref, str) or not ref or ref.startswith("/") or ".." in ref.split("/"):
        return _hard("C04", f"design_bank_ref invalid (must be relative, no '..'): {ref!r}")
    return None


def C05_criativos_is_array(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C05 — criativos must be a list (possibly empty at iniciar time)."""
    if not isinstance(fm.get("criativos"), list):
        return _hard("C05", "criativos must be a list")
    return None


def C06_criativos_unique_ids(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C06 — criativos[].id values must be unique within the array."""
    items = fm.get("criativos", [])
    if not isinstance(items, list):
        return None  # C05 will fire
    ids = [it.get("id") for it in items if isinstance(it, dict)]
    if len(ids) != len(set(ids)):
        return _hard("C06", "criativos contains duplicate ids")
    return None


def C07_criativos_required_fields(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C07 — every criativo must declare id, formato, aspect_ratio, copy_id, design_id."""
    required = {"id", "formato", "aspect_ratio", "copy_id", "design_id"}
    for idx, item in enumerate(fm.get("criativos", []) or []):
        if not isinstance(item, dict):
            return _hard("C07", f"criativos[{idx}] is not an object")
        missing = required - set(item.keys())
        if missing:
            return _hard("C07", f"criativos[{idx}] missing fields: {sorted(missing)}")
    return None


def C08_funil_section_present(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C08 — body must declare a Funil section (operator-confirmed funnel)."""
    if not _has_section(body, "## Funil"):
        return _hard("C08", "body missing '## Funil' section")
    return None


def C09_persona_section_present(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C09 — body must declare a Persona section."""
    if not _has_section(body, "## Persona"):
        return _hard("C09", "body missing '## Persona' section")
    return None


def C10_oferta_section_present(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C10 — body must declare an Oferta section."""
    if not _has_section(body, "## Oferta"):
        return _hard("C10", "body missing '## Oferta' section")
    return None


def C11_big_idea_section_present(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C11 — body must declare a Big Idea section."""
    if not _has_section(body, "## Big Idea"):
        return _hard("C11", "body missing '## Big Idea' section")
    return None


def C12_mecanismo_unico_section_present(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C12 — body must declare a Mecanismo Único section."""
    if not _has_section(body, "## Mecanismo Único"):
        return _hard("C12", "body missing '## Mecanismo Único' section")
    return None


# ----- C13–C19: severity-configurable rules --------------------------------


def C13_defaults_section_present(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C13 — body should declare a Defaults section with severity setting."""
    if not _has_section(body, "## Defaults"):
        return _warn("C13", "body missing '## Defaults' section")
    return None


def C14_matriz_has_cells(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C14 — matriz_teste should declare at least one cell."""
    cells = matriz.get("cells") if isinstance(matriz, Mapping) else None
    if not isinstance(cells, list) or len(cells) == 0:
        return _warn("C14", "matriz_teste.cells is empty or missing")
    return None


def C15_matriz_cells_have_ids(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C15 — every matriz cell should carry a 5-segment id."""
    for idx, cell in enumerate(matriz.get("cells", []) or []):
        cid = (cell or {}).get("id") if isinstance(cell, Mapping) else None
        if not isinstance(cid, str) or not MATRIZ_CELL_ID_RE.fullmatch(cid):
            return _warn("C15", f"matriz_teste.cells[{idx}].id invalid or missing: {cid!r}")
    return None


def C16_matriz_cells_unique_ids(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C16 — matriz cell ids must be unique within the matriz."""
    ids = [(c or {}).get("id") for c in (matriz.get("cells", []) or []) if isinstance(c, Mapping)]
    if len(ids) != len(set(ids)):
        return _warn("C16", "matriz_teste.cells contains duplicate ids")
    return None


def C17_incompatible_cells_flagged(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C17 — cells matching INCOMPATIBLE_HOOK_PLACEMENT must carry incompatible=True."""
    for idx, cell in enumerate(matriz.get("cells", []) or []):
        if not isinstance(cell, Mapping):
            continue
        pair = (cell.get("hook"), cell.get("placement"))
        if pair in INCOMPATIBLE_HOOK_PLACEMENT and not cell.get("incompatible"):
            return _warn("C17", f"matriz_teste.cells[{idx}] hook/placement {pair} not flagged incompatible")
    return None


def C18_dimensions_non_empty(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C18 — every cell must declare all 5 dimensions populated."""
    needed = {"persona", "hook", "framework", "formato_familia", "placement"}
    for idx, cell in enumerate(matriz.get("cells", []) or []):
        if not isinstance(cell, Mapping):
            continue
        missing = [k for k in needed if not cell.get(k)]
        if missing:
            return _warn("C18", f"matriz_teste.cells[{idx}] missing dimensions: {missing}")
    return None


def C19_severity_setting_known(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C19 — Defaults section should mention a known severity token."""
    if "## Defaults" not in body:
        return None  # C13 already warns
    if not any(tok in body for tok in ("hard", "warn", "off")):
        return _warn("C19", "Defaults section does not mention a known severity (hard|warn|off)")
    return None


# ----- C20: opt-in evidence verification (D-014) ---------------------------


def C20_evidence_links(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C20 — evidence-link verification.

    SKIPPED unless ``verify_evidence=True`` (D-014: opt-in via
    ``--verify-evidence`` flag, default off in dev / on in prod). When enabled,
    body claims under '## Mecanismo Único' should reference at least one URL.
    """
    if not verify_evidence:
        return None
    if "## Mecanismo Único" not in body:
        return None  # C12 will fire on the missing section
    # Crude URL scan — deeper resolution is out of scope for the helper layer.
    if not re.search(r"https?://\S+", body):
        return _hard("C20", "no evidence URL found under '## Mecanismo Único' (verify_evidence enabled)")
    return None


# ----- C21–C22: severity-configurable cross-cutting checks -----------------


def C21_copy_design_refs_distinct(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C21 — copy_bank_ref and design_bank_ref must point at distinct files."""
    cb, db = fm.get("copy_bank_ref"), fm.get("design_bank_ref")
    if cb and db and cb == db:
        return _warn("C21", f"copy_bank_ref and design_bank_ref must differ (got {cb!r})")
    return None


def C22_no_unknown_funnel_in_body(fm: Mapping[str, Any], body: str, matriz: Mapping[str, Any], *, verify_evidence: bool = False) -> Issue | None:
    """C22 — '## Funil' section must reference a known stage."""
    if "## Funil" not in body:
        return None  # C08 already fires
    funil_block = body.split("## Funil", 1)[1].split("##", 1)[0].lower()
    if not any(stage in funil_block for stage in ALLOWED_FUNNELS):
        return _warn("C22", f"'## Funil' section does not reference a known stage {sorted(ALLOWED_FUNNELS)}")
    return None


#: Public registry consumed by ``scripts/validate_spec.py``.
RULES: dict[str, RuleFn] = {
    "C01": C01_campanha_slug_present,
    "C02": C02_pipeline_version_format,
    "C03": C03_copy_bank_ref_relative,
    "C04": C04_design_bank_ref_relative,
    "C05": C05_criativos_is_array,
    "C06": C06_criativos_unique_ids,
    "C07": C07_criativos_required_fields,
    "C08": C08_funil_section_present,
    "C09": C09_persona_section_present,
    "C10": C10_oferta_section_present,
    "C11": C11_big_idea_section_present,
    "C12": C12_mecanismo_unico_section_present,
    "C13": C13_defaults_section_present,
    "C14": C14_matriz_has_cells,
    "C15": C15_matriz_cells_have_ids,
    "C16": C16_matriz_cells_unique_ids,
    "C17": C17_incompatible_cells_flagged,
    "C18": C18_dimensions_non_empty,
    "C19": C19_severity_setting_known,
    "C20": C20_evidence_links,
    "C21": C21_copy_design_refs_distinct,
    "C22": C22_no_unknown_funnel_in_body,
}


__all__ = [
    "ALLOWED_BUCKET_FLOOR_MODES",
    "ALLOWED_FUNNELS",
    "ALLOWED_SEVERITIES",
    "INCOMPATIBLE_HOOK_PLACEMENT",
    "IniciarInput",
    "Issue",
    "MATRIZ_CELL_ID_RE",
    "RULES",
    "expand_matriz",
    "render_context_md",
]
