"""design_color.py — color science primitives for design-writer (Phase 7).

Source-of-truth WCAG 2.1 contrast (manual sRGB→linear→luminance — D7-13) +
CIELAB ΔE 2000 via colormath==3.0.0 (D7-14) + palette-membership helpers
(D7-17 dupla-defesa for forbidden palettes).

The manual WCAG impl is the contract. The optional `wcag-contrast-ratio`
PyPI lib is convenience only — if it diverges from this module, the lib is
discarded (per D7-13). This module does NOT import wcag-contrast-ratio;
external validators may import it conditionally and fall back to the manual
implementation here, but that fallback is the source of truth.

Public API:
    contrast_ratio(hex_a, hex_b) -> float           (WCAG 2.1)
    relative_luminance(hex_str) -> float            (WCAG 2.1)
    delta_e_cie2000(hex_a, hex_b) -> float          (CIE Delta E 2000)
    is_within_palette(hex, paleta) -> bool          (D7 §3 derivativa)
    is_too_close_to_forbidden(hex, lst) -> bool     (D7-17 dupla-defesa)
    hex_to_rgb(hex_str) -> tuple[float, float, float]

Module-level constants:
    FORBIDDEN_DELTA_E_THRESHOLD: float = 15.0       (D7-17)
    DERIVATIVE_LUMINANCE_DELTA_MAX: float = 30.0    (D7 §3)

Pure stdlib + numpy + colormath. No LLM, no network. Deterministic.
"""
from __future__ import annotations

import re
from typing import Mapping, Sequence

# colormath==3.0.0 calls numpy.asscalar which was removed in numpy 1.16+.
# Patch it back BEFORE the colormath import so LabColor convert_color works.
# Using a direct attribute set (not importlib.metadata gating) keeps the patch
# resilient against both old and new numpy versions.
import numpy as _np

if not hasattr(_np, "asscalar"):
    # numpy.asscalar(a) was a thin wrapper around a.item(); reproduce verbatim.
    _np.asscalar = lambda a: a.item()  # type: ignore[attr-defined]

from colormath.color_conversions import convert_color  # noqa: E402
from colormath.color_diff import delta_e_cie2000 as _ce2000  # noqa: E402
from colormath.color_objects import LabColor, sRGBColor  # noqa: E402

# ----------------------------- Constants ---------------------------------

HEX_RE: re.Pattern[str] = re.compile(r"^#[0-9A-Fa-f]{6}$")

# D7-17 + design-agent.spec.md §3.1: ΔE 2000 < 15 = visualmente equivalente
# a uma cor proibida → descarte. Threshold conservador escolhido para pegar
# derivações sutis (concorrente azul-marinho com pequeno shift de saturação).
FORBIDDEN_DELTA_E_THRESHOLD: float = 15.0

# D7 §3: derivativa de cor da paleta primária/secundária aceita até ≤30% de
# diferença em L* (CIELAB lightness, escala 0–100). Acima disso, deixou de
# ser "tom da marca".
DERIVATIVE_LUMINANCE_DELTA_MAX: float = 30.0

# Internal: ΔE máximo ainda considerado "mesmo matiz" para is_within_palette.
# Necessário porque um simples shift de L* não é suficiente — duas cores podem
# coincidir em luminância e ser cromaticamente distantes (ex.: amarelo vs cinza
# médio). Calibrado em 2.5x o threshold de proibida (= 37.5). Não é parte do
# contrato público; o contrato é "≤30% L* shift" + "matiz preservado".
_PALETTE_DERIVATIVE_DELTA_E_MAX: float = FORBIDDEN_DELTA_E_THRESHOLD * 2.5


# ----------------------------- Helpers -----------------------------------


def _validate_hex(hex_str: str) -> str:
    """Validate #RRGGBB hex; return lowercased canonical form."""
    if not isinstance(hex_str, str) or not HEX_RE.fullmatch(hex_str):
        raise ValueError(
            f"invalid hex color: {hex_str!r} (expected ^#[0-9A-Fa-f]{{6}}$)"
        )
    return hex_str.lower()


def hex_to_rgb(hex_str: str) -> tuple[float, float, float]:
    """Return (r, g, b) floats in 0..1 from #RRGGBB.

    Raises:
        ValueError: hex_str fails HEX_RE.fullmatch.
    """
    h = _validate_hex(hex_str)
    return (
        int(h[1:3], 16) / 255.0,
        int(h[3:5], 16) / 255.0,
        int(h[5:7], 16) / 255.0,
    )


def _to_linear(c: float) -> float:
    """sRGB component (0..1) → linear-light per WCAG 2.1.

    Formula (D7-13, mirror of WCAG 2.1 §relative-luminance):
        c_lin = ((c + 0.055) / 1.055) ** 2.4   if c > 0.03928
                c / 12.92                       otherwise
    """
    return ((c + 0.055) / 1.055) ** 2.4 if c > 0.03928 else c / 12.92


def relative_luminance(hex_str: str) -> float:
    """WCAG 2.1 relative luminance L = 0.2126R + 0.7152G + 0.0722B (linear-light).

    Canonical:
        relative_luminance('#FFFFFF') == 1.0
        relative_luminance('#000000') == 0.0
    """
    r, g, b = hex_to_rgb(hex_str)
    return (
        0.2126 * _to_linear(r)
        + 0.7152 * _to_linear(g)
        + 0.0722 * _to_linear(b)
    )


def contrast_ratio(hex_a: str, hex_b: str) -> float:
    """WCAG 2.1 contrast ratio (L1 + 0.05) / (L2 + 0.05) with L1 >= L2.

    Order-independent; both arguments are validated as #RRGGBB.

    Canonical pairs:
        contrast_ratio('#FFFFFF', '#000000') == 21.0
        contrast_ratio('#777777', '#777777') == 1.0

    Raises:
        ValueError: either hex_a or hex_b fails HEX_RE.fullmatch.
    """
    la = relative_luminance(hex_a)
    lb = relative_luminance(hex_b)
    l1, l2 = (la, lb) if la >= lb else (lb, la)
    return (l1 + 0.05) / (l2 + 0.05)


# ----------------------------- CIELAB / ΔE 2000 --------------------------


def _to_lab(hex_str: str) -> LabColor:
    """Convert #RRGGBB → CIELAB via colormath sRGB→XYZ→Lab pipeline."""
    r, g, b = hex_to_rgb(hex_str)
    return convert_color(sRGBColor(r, g, b, is_upscaled=False), LabColor)


def delta_e_cie2000(hex_a: str, hex_b: str) -> float:
    """ΔE 2000 perceptual color difference (D7-14).

    Returns:
        float: 0.0 = identical, ~100 = max distance (white vs black).

    Canonical:
        delta_e_cie2000(x, x) == 0.0
        delta_e_cie2000('#FFFFFF', '#000000') ≈ 100
    """
    return float(_ce2000(_to_lab(hex_a), _to_lab(hex_b)))


def _luminance_l_star(hex_str: str) -> float:
    """CIELAB L* component (0..100) — used for derivativa luminance check."""
    return float(_to_lab(hex_str).lab_l)


# ----------------------------- Palette helpers ---------------------------


def is_within_palette(hex_str: str, paleta: Mapping[str, str]) -> bool:
    """True iff hex is in produto.paleta (literal) OR a luminance-shifted derivada.

    D7 §3: derivativa permitida = mesmo matiz com até 30% de variação em L*
    (CIELAB lightness). Pure L* match não basta — exige proximidade cromática
    (ΔE 2000 ≤ _PALETTE_DERIVATIVE_DELTA_E_MAX) para descartar coincidências
    de luminância entre matizes distintos.

    Args:
        hex_str: candidata em #RRGGBB.
        paleta: dict with optional keys 'primaria', 'secundaria' (#RRGGBB).
                Outras chaves são ignoradas. Empty/missing dict → False.

    Returns:
        bool: True se literal-match OR derivativa válida; False caso contrário.

    Raises:
        ValueError: hex_str é hex inválido.
    """
    cand = _validate_hex(hex_str)

    # Coleta bases válidas de primaria/secundaria (silenciosamente skip
    # entradas malformadas — paleta vem de YAML, defesa-em-profundidade).
    bases: list[str] = []
    for key in ("primaria", "secundaria"):
        v = paleta.get(key) if hasattr(paleta, "get") else None
        if isinstance(v, str) and HEX_RE.fullmatch(v):
            bases.append(v.lower())
    if not bases:
        return False

    if cand in bases:
        return True

    cand_l = _luminance_l_star(cand)
    for base in bases:
        if abs(cand_l - _luminance_l_star(base)) <= DERIVATIVE_LUMINANCE_DELTA_MAX:
            # Required AND: chromatic similarity. Pure L* shift sem proximidade
            # cromática não é derivativa — é cor diferente que coincide em
            # luminância.
            if delta_e_cie2000(cand, base) <= _PALETTE_DERIVATIVE_DELTA_E_MAX:
                return True
    return False


def is_too_close_to_forbidden(
    hex_str: str, paleta_proibidas: Sequence[str]
) -> bool:
    """D7-17 dupla-defesa: literal hex match OR ΔE 2000 < FORBIDDEN_DELTA_E_THRESHOLD.

    Args:
        hex_str: candidata em #RRGGBB.
        paleta_proibidas: lista de hex proibidos (#RRGGBB cada). Empty → False.

    Returns:
        bool: True se candidata é literal-match (case-insensitive) OU ΔE 2000
              < 15.0 contra QUALQUER entrada proibida.

    Raises:
        ValueError: hex_str ou qualquer entrada de paleta_proibidas é inválido.
                    Falha barulhento (não silencia entradas malformadas) — D7-17
                    exige defesa estrita.
    """
    cand = _validate_hex(hex_str)
    for forbidden in paleta_proibidas:
        f = _validate_hex(forbidden)
        if cand == f:
            return True
        if delta_e_cie2000(cand, f) < FORBIDDEN_DELTA_E_THRESHOLD:
            return True
    return False
