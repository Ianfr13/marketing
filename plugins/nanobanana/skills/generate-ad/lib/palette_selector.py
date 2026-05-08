"""Palette selector — Phase 9.3 (Plan 09.3-01).

Resolves a palette name from `(hook, tone)` inputs and exposes the underlying
12-role color map. The named-palette layer (urgency/premium) is back-compat
additive over the inline `template_color_defaults` Phase 8.8 contract — when
neither tone nor hook is supplied, callers fall back to inline defaults
exactly as before.

Public surface:

* :func:`load_palettes` — read ``references/palettes.yaml`` once and cache.
* :func:`select_palette` — pure ``(hook, tone) -> palette_name`` resolver.
* :func:`get_palette_colors` — palette_name → role→hex map.
* :data:`HOOK_TO_PALETTE` — module-level frozen view of the hook heuristic.
* :data:`DEFAULT_PALETTE` — fallback name (currently ``"urgency"``).

Precedence applied by callers (e.g. ``prompt_builder._build_color_vars``):

  1. ``design_lock.color_lock`` (operator/agent override)
  2. ``format.frontmatter.tone`` (explicit format-author choice)
  3. hook heuristic (this module's :data:`HOOK_TO_PALETTE`)
  4. inline ``template_color_defaults`` (Phase 8.8 legacy fallback)
"""
from __future__ import annotations

import functools
from pathlib import Path
from typing import Mapping

import yaml


_DEFAULT_PALETTES_PATH: Path = (
    Path(__file__).resolve().parent.parent / "references" / "palettes.yaml"
)


def _load_raw(path: Path) -> dict:
    if not path.exists():
        raise FileNotFoundError(f"palettes file not found: {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError(f"palettes file {path}: top-level must be a mapping")
    return data


@functools.lru_cache(maxsize=4)
def _load_cached(path: Path) -> dict:
    return _load_raw(path)


def load_palettes(path: Path | None = None) -> dict[str, dict[str, str]]:
    """Return the ``palettes:`` mapping from palettes.yaml.

    Cached on path so repeated calls are O(1). Use ``path=...`` for tests
    pointing at fixtures; default is ``references/palettes.yaml`` shipped
    with the skill.
    """
    raw = _load_cached(path or _DEFAULT_PALETTES_PATH)
    palettes = raw.get("palettes")
    if not isinstance(palettes, dict):
        raise ValueError("palettes.yaml: 'palettes' key missing or not a mapping")
    return palettes


def _load_meta(path: Path | None = None) -> dict:
    return _load_cached(path or _DEFAULT_PALETTES_PATH)


def _read_default_palette(path: Path | None = None) -> str:
    meta = _load_meta(path)
    name = meta.get("default_palette") or "urgency"
    return str(name)


def _read_hook_to_palette(path: Path | None = None) -> dict[str, str]:
    meta = _load_meta(path)
    h = meta.get("hook_to_palette") or {}
    if not isinstance(h, dict):
        raise ValueError("palettes.yaml: 'hook_to_palette' must be a mapping")
    return {str(k): str(v) for k, v in h.items()}


# Frozen module-level views (read once at import).
DEFAULT_PALETTE: str = _read_default_palette()
HOOK_TO_PALETTE: Mapping[str, str] = _read_hook_to_palette()


def select_palette(
    *,
    hook: str | None = None,
    tone: str | None = None,
    palettes: dict[str, dict[str, str]] | None = None,
) -> str:
    """Resolve a palette name from optional (hook, tone) inputs.

    * ``tone`` (if given and known) wins outright.
    * Otherwise the hook is looked up in :data:`HOOK_TO_PALETTE`.
    * Otherwise :data:`DEFAULT_PALETTE`.

    Unknown ``tone`` falls through to hook/default rather than raising —
    format authors may evolve tone names ahead of palettes.yaml updates.
    """
    available = palettes if palettes is not None else load_palettes()

    if tone is not None and tone in available:
        return tone
    if hook is not None and hook in HOOK_TO_PALETTE:
        return HOOK_TO_PALETTE[hook]
    return DEFAULT_PALETTE


def get_palette_colors(
    name: str,
    palettes: dict[str, dict[str, str]] | None = None,
) -> dict[str, str]:
    """Return the role→hex map for the named palette.

    Raises ``KeyError`` if the palette is not defined — callers must either
    fall back via :func:`select_palette` or guard with ``in load_palettes()``.
    """
    available = palettes if palettes is not None else load_palettes()
    if name not in available:
        raise KeyError(f"unknown palette: {name!r}")
    cols = available[name]
    if not isinstance(cols, dict):
        raise ValueError(f"palette {name!r}: must be a mapping of role→hex")
    return dict(cols)
