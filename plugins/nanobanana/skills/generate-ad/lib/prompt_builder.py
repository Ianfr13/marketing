"""Deterministic prompt builder.

Joins a format template + a copy_bank entry + a design_bank entry into the final
text prompt fed to the image provider. No LLM, no randomness. Same inputs always
produce byte-identical output (so build_tasks.py can checksum and detect drift).
"""

from __future__ import annotations

from typing import Any

from .format_loader import Format


class PromptBuildError(ValueError):
    """Raised when a criativo cannot be merged with its referenced copy/design entries."""


def build_prompt(*, criativo: dict[str, Any], copy_entry: dict[str, Any],
                 design_entry: dict[str, Any], fmt: Format) -> str:
    """Return the final prompt text for one image.

    The prompt has four sections in fixed order:
      1. Format header (id, name, aspect_ratio, pixels)
      2. Visual DNA (from format body)
      3. Copy locks (headline, cta, optional subheadline/body) — exact strings
      4. Design locks (palette hex, typography)
    """
    ar = criativo["aspect_ratio"]
    try:
        pixels = fmt.pixels_for(ar)
    except KeyError as e:
        raise PromptBuildError(
            f"criativo {criativo['id']!r}: aspect_ratio {ar!r} not supported by format {fmt.id}"
        ) from e

    text_lock = copy_entry["text_lock"]
    headline = text_lock["headline"]
    # Phase 6 (D6-04) renamed cta -> cta_button, subheadline -> sub_headline
    # to match agent-tools.json#/copy_writer schema. Accept both for back-compat
    # during the transition.
    cta = text_lock.get("cta_button") or text_lock["cta"]
    subheadline = text_lock.get("sub_headline") or text_lock.get("subheadline")
    body = text_lock.get("body")

    # Phase 7 (D7-04/D7-08) migrated design_bank.schema.json to the consolidated
    # shape: color_lock is now a closed dict (fundo/texto_principal/cta_bg/cta_text +
    # 6 optional roles) and typography is a descritor visual (D-003 — no font-name).
    # Accept both legacy (list/strings) and new (dict/descritor) shapes for the
    # transition until Phase 8 wires the new pipeline.
    color_lock_raw = design_entry["color_lock"]
    if isinstance(color_lock_raw, dict):
        # New shape: emit the 4 required roles in canonical order.
        palette = ", ".join(
            color_lock_raw[k] for k in ("fundo", "texto_principal", "cta_bg", "cta_text")
        )
    else:
        palette = ", ".join(color_lock_raw)

    typo = design_entry["typography"]
    if "headline_font" in typo:
        # Legacy primitive shape — font-name strings.
        headline_font = typo["headline_font"]
        body_font = typo["body_font"]
    else:
        # New descritor visual shape (D-003): role/weight/case/size_relative.
        # Render as a deterministic descritor string so prompt output stays stable.
        h = typo.get("headline", {})
        headline_font = (
            f"{h.get('role', 'primaria')} {h.get('weight', 'regular')} "
            f"{h.get('case', 'title')}"
        ).strip()
        sub = typo.get("sub_headline") or {}
        body_font = (
            f"{sub.get('role', 'secundaria')} {sub.get('weight', 'regular')} "
            f"{sub.get('case', 'sentence')}"
        ).strip()

    sections: list[str] = []
    sections.append(
        f"FORMAT: {fmt.id} — {fmt.frontmatter.get('name', '')}\n"
        f"ASPECT_RATIO: {ar} ({pixels})\n"
    )
    sections.append("VISUAL DNA:\n" + fmt.body_md.strip() + "\n")
    copy_block = [f'HEADLINE (exact, no edits): "{headline}"',
                  f'CTA (exact, no edits): "{cta}"']
    if subheadline:
        copy_block.append(f'SUBHEADLINE (exact): "{subheadline}"')
    if body:
        copy_block.append(f'BODY (exact): "{body}"')
    sections.append("COPY LOCK:\n" + "\n".join(copy_block) + "\n")
    sections.append(
        "DESIGN LOCK:\n"
        f"Palette (use these hex values exactly): {palette}\n"
        f"Headline font: {headline_font}\n"
        f"Body font: {body_font}\n"
    )
    return "\n".join(sections)
