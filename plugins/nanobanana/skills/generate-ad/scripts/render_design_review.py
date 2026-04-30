"""Render ``design_bank.review.md`` from ``design_bank.yaml``.

Multi-AR coherence: entries are grouped by ``(formato, hook, copy_id)`` so a
single design cell shows its shared palette once and then one layout box per
placement/aspect ratio.
"""
from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import yaml

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.atomic import atomic_write_text  # noqa: E402
from lib.design_render import ALL_ROLES, render_design_box, render_swatch_line  # noqa: E402
from lib.design_validation import (  # noqa: E402
    REDUNDANCY_THRESHOLD,
    palette_similarity,
)

EXIT_OK: int = 0
EXIT_RUNTIME: int = 1
EXIT_MISSING: int = 2


def _cell(entry: Mapping[str, object]) -> Mapping[str, Any]:
    value = entry.get("cell")
    return value if isinstance(value, Mapping) else {}


def _cell_key(entry: Mapping[str, object]) -> tuple[str, str, str]:
    cell = _cell(entry)
    return (
        str(cell.get("formato", "?")),
        str(cell.get("hook", "?")),
        str(cell.get("copy_id", "?")),
    )


def _is_carousel(formato: str) -> bool:
    return formato.startswith("C") and not formato.startswith("CB")


def _entry_sort_key(entry: Mapping[str, object]) -> tuple[int, str, str]:
    cell = _cell(entry)
    slide = cell.get("slide_n")
    try:
        slide_n = int(slide)
    except (TypeError, ValueError):
        slide_n = 0
    return (slide_n, str(cell.get("placement", "")), str(entry.get("id", "")))


def _cell_label(key: tuple[str, str, str]) -> str:
    formato, hook, copy_id = key
    return f"{formato} · {hook} · {copy_id}"


def _render_shared_palette(entry: Mapping[str, object]) -> str:
    color_lock = entry.get("color_lock")
    if not isinstance(color_lock, Mapping):
        color_lock = {}
    lines = [
        "**paleta compartilhada (P0.6 - uma paleta serve todas as ARs da celula):**",
        "```",
    ]
    for role in ALL_ROLES:
        value = color_lock.get(role)
        if isinstance(value, str):
            try:
                lines.append(render_swatch_line(role, value))
            except ValueError:
                lines.append(f"!! invalid hex for {role}: {value}")
    lines.append("```")
    return "\n".join(lines)


def _render_shared_typography(entry: Mapping[str, object]) -> str:
    typography = entry.get("typography")
    if not isinstance(typography, Mapping) or not typography:
        return "**typography:** n/a"
    lines = ["**typography compartilhada:**"]
    for role, spec in sorted(typography.items()):
        if isinstance(spec, Mapping):
            bits = [f"{k}={v}" for k, v in sorted(spec.items())]
            lines.append(f"- {role}: " + ", ".join(bits))
        else:
            lines.append(f"- {role}: {spec}")
    return "\n".join(lines)


def _render_cell_section(
    key: tuple[str, str, str],
    entries: list[Mapping[str, object]],
) -> str:
    formato, hook, copy_id = key
    ordered = sorted(entries, key=_entry_sort_key)
    sections: list[str] = [f"## {_cell_label(key)}", ""]
    if ordered:
        sections.append(_render_shared_palette(ordered[0]))
        sections.append("")
        sections.append(_render_shared_typography(ordered[0]))
        sections.append("")
    if _is_carousel(formato):
        total = len(ordered)
        for index, entry in enumerate(ordered, start=1):
            sections.append(f"#### slide {index}/{total}")
            sections.append("")
            sections.append(
                render_design_box(entry, None, ar=str(_cell(entry).get("aspect_ratio", "?")))
            )
            sections.append("")
    else:
        for entry in ordered:
            sections.append(
                render_design_box(entry, None, ar=str(_cell(entry).get("aspect_ratio", "?")))
            )
            sections.append("")
    return "\n".join(sections).rstrip()


def _cross_batch_conflicts(
    entries_by_key: Mapping[tuple[str, str, str], list[Mapping[str, object]]]
) -> list[tuple[float, tuple[str, str, str], tuple[str, str, str]]]:
    keys = sorted(entries_by_key)
    first_palette: dict[tuple[str, str, str], Mapping[str, str]] = {}
    for key in keys:
        first = entries_by_key[key][0] if entries_by_key[key] else {}
        palette = first.get("color_lock") if isinstance(first, Mapping) else {}
        first_palette[key] = palette if isinstance(palette, Mapping) else {}

    conflicts: list[tuple[float, tuple[str, str, str], tuple[str, str, str]]] = []
    for index, key_a in enumerate(keys):
        for key_b in keys[index + 1:]:
            score = palette_similarity(first_palette[key_a], first_palette[key_b])
            if score > REDUNDANCY_THRESHOLD:
                conflicts.append((score, key_a, key_b))
    conflicts.sort(key=lambda item: item[0], reverse=True)
    return conflicts


def _render_conflicts(
    entries_by_key: Mapping[tuple[str, str, str], list[Mapping[str, object]]]
) -> list[str]:
    conflicts = _cross_batch_conflicts(entries_by_key)
    if not conflicts:
        return []
    lines = [
        "## Conflitos cross-batch",
        "",
        "Pares de celulas com `palette_similarity > 0.85` (humano resolve manualmente):",
        "",
    ]
    for score, key_a, key_b in conflicts:
        lines.append(
            f"- Cell {_cell_label(key_a)} vs Cell {_cell_label(key_b)}: similarity={score:.2f}"
        )
    return lines


def _render_problem_sections(bank: Mapping[str, object]) -> list[str]:
    lines: list[str] = []
    problem_cells = bank.get("celulas_problematicas")
    if isinstance(problem_cells, list) and problem_cells:
        lines.extend(["## Celulas problematicas", ""])
        for item in problem_cells:
            if isinstance(item, Mapping):
                lines.append(
                    f"- {item.get('cell_id', '?')}: {item.get('motivo', '?')} -> "
                    f"{item.get('sugestao_orquestrador', '?')}"
                )
            else:
                lines.append(f"- {item}")
        lines.append("")

    fallbacks = bank.get("fallbacks_pendentes")
    if isinstance(fallbacks, list) and fallbacks:
        lines.extend(["## Fallbacks pendentes", ""])
        for item in fallbacks:
            if isinstance(item, Mapping):
                lines.append(f"- {item.get('cell_id', '?')} (tentativas={item.get('tentativas', '?')})")
            else:
                lines.append(f"- {item}")
        lines.append("")
    return lines


def render_review(workspace: Path, slug: str) -> str:
    """Return review markdown for ``workspace/design_bank.yaml``."""
    bank_path = workspace / "design_bank.yaml"
    bank = yaml.safe_load(bank_path.read_text(encoding="utf-8")) or {}
    if not isinstance(bank, Mapping):
        raise ValueError("design_bank.yaml must contain a mapping")
    raw_entries = bank.get("entries") or []
    entries = [e for e in raw_entries if isinstance(e, Mapping)]

    grouped: dict[tuple[str, str, str], list[Mapping[str, object]]] = defaultdict(list)
    for entry in entries:
        grouped[_cell_key(entry)].append(entry)

    sections: list[str] = [
        f"# Design Review - {slug}",
        "",
        f"**design_run_id:** {bank.get('design_run_id', '?')}",
        f"**research_data:** {bank.get('research_data', '?')}",
        "",
    ]
    for key in sorted(grouped):
        sections.append(_render_cell_section(key, grouped[key]))
        sections.append("")

    conflicts = _render_conflicts(grouped)
    if conflicts:
        sections.extend(conflicts)
        sections.append("")

    sections.extend(_render_problem_sections(bank))
    return "\n".join(sections).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Render design_bank.review.md from design_bank.yaml"
    )
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--slug", required=True)
    args = parser.parse_args(argv)

    if not args.workspace.exists():
        print(f"workspace not found: {args.workspace}", file=sys.stderr)
        return EXIT_MISSING
    if not (args.workspace / "design_bank.yaml").exists():
        print("design_bank.yaml missing - run build_design --mode finalize first", file=sys.stderr)
        return EXIT_MISSING

    try:
        text = render_review(args.workspace, args.slug)
        out = args.workspace / "design_bank.review.md"
        atomic_write_text(out, text)
    except Exception as exc:  # noqa: BLE001 - CLI boundary maps to exit code 1.
        print(f"runtime: {exc}", file=sys.stderr)
        return EXIT_RUNTIME
    print(f"wrote {out}")
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
