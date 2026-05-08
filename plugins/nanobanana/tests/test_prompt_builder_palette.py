"""Phase 9.3: prompt_builder palette wiring (Plan 09.3-01).

Verifies the precedence in _build_color_vars when called via the
new (hook, tone) channel:
  design_lock > format.tone > hook heuristic > inline defaults > universal
"""
from __future__ import annotations

from types import SimpleNamespace

import pytest

from lib.palette_selector import get_palette_colors


def _fake_format(tone: str | None = None, *, defaults: dict | None = None):
    """Lightweight stand-in for lib.format_loader.Format.

    _build_color_vars only consults .frontmatter and .template_color_defaults,
    so we can fake the structure with SimpleNamespace.
    """
    fm = {"id": "FAKE", "name": "fake", "aspect_ratios": {"1:1": {"pixels": "1080x1080", "recommended": True}}}
    if tone is not None:
        fm["tone"] = tone
    return SimpleNamespace(
        id="FAKE",
        frontmatter=fm,
        body_md="",
        template="",
        template_color_defaults=defaults or {},
        source_path=None,
    )


def test_color_vars_uses_urgency_palette_for_pas_hook() -> None:
    from lib.prompt_builder import _build_color_vars

    fmt = _fake_format()
    cols = _build_color_vars(design_entry={}, fmt=fmt, hook="pas")
    urgency = get_palette_colors("urgency")
    assert cols["BG_PRIMARY"] == urgency["BG_PRIMARY"]
    assert cols["CTA_BG"] == urgency["CTA_BG"]


def test_color_vars_uses_premium_palette_for_testimonial_hook() -> None:
    from lib.prompt_builder import _build_color_vars

    fmt = _fake_format()
    cols = _build_color_vars(design_entry={}, fmt=fmt, hook="testimonial")
    premium = get_palette_colors("premium")
    assert cols["BG_PRIMARY"] == premium["BG_PRIMARY"]
    assert cols["ACCENT"] == premium["ACCENT"]


def test_color_vars_format_tone_overrides_hook() -> None:
    from lib.prompt_builder import _build_color_vars

    fmt = _fake_format(tone="premium")
    cols = _build_color_vars(design_entry={}, fmt=fmt, hook="pas")
    premium = get_palette_colors("premium")
    assert cols["BG_PRIMARY"] == premium["BG_PRIMARY"]


def test_color_vars_design_lock_overrides_palette() -> None:
    from lib.prompt_builder import _build_color_vars

    fmt = _fake_format(tone="premium")
    design_entry = {"color_lock": {"fundo": "#ABCDEF"}}
    cols = _build_color_vars(design_entry=design_entry, fmt=fmt, hook="testimonial")
    assert cols["BG_PRIMARY"] == "#ABCDEF"


def test_color_vars_no_hook_no_tone_uses_legacy_inline_defaults() -> None:
    """Phase 8.8 back-compat: with neither hook nor tone, inline defaults win."""
    from lib.prompt_builder import _build_color_vars

    fmt = _fake_format(defaults={
        "BG_PRIMARY": "#111111",
        "CTA_BG": "#222222",
        "CTA_TEXT": "#FFFFFF",
        "TEXT_PRIMARY": "#FFFFFF",
    })
    cols = _build_color_vars(design_entry={}, fmt=fmt)
    assert cols["BG_PRIMARY"] == "#111111"
    assert cols["CTA_BG"] == "#222222"


def test_color_vars_back_compat_no_hook_kwarg() -> None:
    """The hook kwarg is optional — calls without it must keep working."""
    from lib.prompt_builder import _build_color_vars

    fmt = _fake_format(defaults={"BG_PRIMARY": "#111111", "TEXT_PRIMARY": "#FFFFFF"})
    cols = _build_color_vars(design_entry={}, fmt=fmt)
    assert cols["BG_PRIMARY"] == "#111111"


def test_color_vars_unknown_hook_falls_through_to_default_palette() -> None:
    """Unknown hook still picks the default (urgency) palette."""
    from lib.prompt_builder import _build_color_vars

    fmt = _fake_format()
    urgency = get_palette_colors("urgency")
    cols = _build_color_vars(design_entry={}, fmt=fmt, hook="zzz-unknown")
    assert cols["BG_PRIMARY"] == urgency["BG_PRIMARY"]


def test_color_vars_premium_accent_appears_in_resolved_map() -> None:
    """Smoke — premium hex (#C9A86A) flows through to ACCENT slot."""
    from lib.prompt_builder import _build_color_vars

    fmt = _fake_format(tone="premium")
    cols = _build_color_vars(design_entry={}, fmt=fmt, hook="testimonial")
    assert cols["ACCENT"] == "#C9A86A"
    assert cols["BG_PRIMARY"] == "#0F1B3D"
