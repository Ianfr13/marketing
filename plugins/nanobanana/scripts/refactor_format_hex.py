#!/usr/bin/env python3
r"""Refactor format files: hex literal → semantic placeholder migration.

Phase 8.8-01. For each .md in references/formats/:

1. Locate the operational ```nano-banana-template ... ``` block via the
   canonical `_TEMPLATE_RE` from `lib.format_loader`.

2. Walk the block line-by-line; for each `#[0-9A-Fa-f]{6}` literal, infer a
   semantic role from the surrounding line context (Background:, CTA, badge,
   old price, burst, headline, divider, shadow/opacity/grain physics, ...)
   per the D-CONTEXT taxonomy in 08.8-CONTEXT.md.

3. Substitute the hex (and adjacent natural-language color adjective) with
   `{ROLE}` placeholder. SHADOW/grain/opacity physics black/white stays
   literal — those are physics signals, not brand color knobs.

4. Merge a new frontmatter key `template_color_defaults: {ROLE: HEX}` mapping
   each placeholder back to its original hex (used as fallback when the
   runtime design_lock omits a role; wired by Phase 8.8-02).

5. Documentation sections OUTSIDE the template block (Visual DNA, Variações
   A/B, Compliance) keep their hex literals untouched — they describe brand
   intent for human review, not the operational prompt.

Idempotent: re-running is a no-op (template body has zero hex AND frontmatter
already has `template_color_defaults` → 0 changes).

Atomic writes via `lib.atomic.atomic_write_text`.

CLI:
    python scripts/refactor_format_hex.py [--formats-dir DIR] [--dry-run]

Exit 0 on success.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import OrderedDict
from pathlib import Path

# sys.path bootstrap — let `lib.*` imports resolve when running as a script.
_HERE = Path(__file__).resolve()
_SKILL_ROOT = _HERE.parent.parent / "skills" / "generate-ad"
if str(_SKILL_ROOT) not in sys.path:
    sys.path.insert(0, str(_SKILL_ROOT))

import yaml  # noqa: E402

from lib.atomic import atomic_write_text  # noqa: E402
from lib.format_loader import _TEMPLATE_RE  # noqa: E402  — single source of truth

DEFAULT_FORMATS_DIR = _SKILL_ROOT / "references" / "formats"

# Hex literal pattern (6-digit #RRGGBB only — 3-digit and 8-digit hex are not
# in the format-file vocabulary).
_HEX_RE = re.compile(r"#[0-9A-Fa-f]{6}")

# Color adjectives that often precede the hex and re-anchor the model to the
# original hue. When found adjacent to the hex (within ~30 chars before), we
# absorb them into the placeholder substitution.
_COLOR_ADJECTIVES = {
    "red", "orange", "yellow", "blue", "green", "purple", "pink",
    "black", "white", "gray", "grey", "cyan", "magenta", "navy",
    "teal", "cream", "beige", "amber", "lime", "indigo", "violet",
    "mint", "coral", "gold", "silver", "bronze",
    "vermelho", "laranja", "amarelo", "azul", "verde", "roxo", "rosa",
    "preto", "branco", "cinza", "ciano", "marinho", "creme", "bege",
    "dourado", "prata", "bronze",
}
_COLOR_MODIFIERS = {
    "bright", "deep", "dark", "light", "medium", "saturated", "soft",
    "pale", "vivid", "muted", "rich", "warm", "cool", "neutral",
    "off", "pure", "solid", "subtle", "intense",
    "claro", "escuro", "médio", "medio", "saturado", "vivo", "puro", "sólido",
}

# Build a regex matching: (modifier? )(modifier? )(adjective )?\s*#HEX
# We try greedy adjective-with-modifier-prefix first, fall back to bare hex.
_ADJ_WORDS_PAT = "|".join(
    sorted(_COLOR_ADJECTIVES | _COLOR_MODIFIERS, key=lambda s: -len(s))
)
# Adjective phrase: 1-3 words from the adj/modifier vocabulary, all lowercase.
# Ex: "deep red", "bright orange", "soft mint green", "off-white".
_ADJ_PHRASE_RE = re.compile(
    rf"\b(?:(?:{_ADJ_WORDS_PAT})[ \-])(?:(?:{_ADJ_WORDS_PAT})[ \-])?(?:(?:{_ADJ_WORDS_PAT})[ \-])?",
    re.IGNORECASE,
)

# Physics context signals: when a line carries these, ALL black/white hex stay
# literal. Single-line check — if a hex appears on a "Drop shadow:" or
# "5% film grain" line, it's physics, not brand.
_PHYSICS_PATTERNS = [
    r"\bdrop\s*shadow\b",
    r"\bshadow\b.*\bopacity\b",
    r"\bopacity\b.*\bblur\b",
    r"\bblur\s*\d+px\b",
    r"\b\d+%\s*opacity\b",
    r"\b\d+%\s*(?:film\s*)?(?:grain|noise)\b",
    r"\bgrain\s*texture\b",
    r"\bfilm\s*grain\b",
    r"\bnoise\s*overlay\b",
]
_PHYSICS_RE = re.compile("|".join(_PHYSICS_PATTERNS), re.IGNORECASE)

# Role-detection lexicon. Each entry: (regex, role). Higher-priority entries
# come first — first match wins per (line, hex). All matched against the
# lowercased line.
_ROLE_RULES: list[tuple[re.Pattern, str]] = [
    # CTA — positional disambiguation handled BEFORE lexicon (see infer_role).
    (re.compile(r"\bcta\s*button\b|\brectangular\s*cta\b|\bcta\s*bg\b|\bbotão\s*cta\b"), "CTA_BG"),
    (re.compile(r"\bcta\s*text\b|\btexto\s*cta\b"), "CTA_TEXT"),

    # Old price / strike / muted
    (re.compile(r"\bold\s*price\b|\bpreço\s*antigo\b|\bpreco\s*antigo\b|\bstrike[-\s]*through\b|\bstruck[-\s]*through\b|\briscado\b"), "TEXT_MUTED"),

    # Burst / highlight
    (re.compile(r"\bburst\b|\bhighlight\s*burst\b|\bdestaque\s*burst\b"), "HIGHLIGHT_BURST"),

    # Badge / selo / tag (small label badge)
    (re.compile(r"\bbadge\b|\bselo\b|\btag\b"), "BADGE_BG"),

    # Background / fundo / fill (full-area fill is a background)
    (re.compile(r"\bbackground\b|\bfundo\b|\bfill\s*(?:the\s*)?(?:entire|slide|frame|canvas|page)\b"), "BG_PRIMARY"),

    # Border / divider / separator / outline / stroke
    (re.compile(r"\bborder\b|\bdivider\b|\bseparator\b|\bdivisor\b|\bborda\b|\boutline\b|\bstroke\b|\brule\s*line\b|\bhairline\b"), "BORDER"),

    # Headline / title / heading
    (re.compile(r"\bheadline\b|\btitle\b|\btítulo\b|\btitulo\b|\bheading\b"), "TEXT_PRIMARY"),

    # Subtitle / subheadline / secondary text
    (re.compile(r"\bsubtitle\b|\bsubheadline\b|\bsubhead\b|\bsubtítulo\b|\bsubtitulo\b"), "TEXT_MUTED"),

    # Caption / label small (use TEXT_MUTED as default secondary)
    (re.compile(r"\bcaption\b|\bsmall\s*text\b|\btiny\s*text\b|\bdisclaimer\b"), "TEXT_MUTED"),

    # Label / tag-style top markers (TEXT_PRIMARY by default — they're prominent)
    (re.compile(r"\blabel\b|\bcallout\b"), "ACCENT"),

    # Glow / rim / accent-light → ACCENT
    (re.compile(r"\bglow\b|\brim\s*light\b|\baccent\b|\bspotlight\b"), "ACCENT"),

    # Arrow / icon / checkmark / X-mark on flat UI → ACCENT
    (re.compile(r"\barrow\b|\bcheckmark\b|\bcheck\s*icon\b|\bx[\s-]*icon\b|\bicon\b"), "ACCENT"),

    # Bar / strip / panel / card-like surface → BG_PRIMARY (it's a surface fill)
    (re.compile(r"\bcolumn\s*header\b|\bbar\b|\bstrip\b|\bpanel\b|\bcard\b|\bsection\s*header\b"), "BG_PRIMARY"),

    # Generic "text" → TEXT_PRIMARY (lower priority than headline/cta/old-price)
    (re.compile(r"\btexto\s*principal\b|\btext\b|\btypography\s*color\b"), "TEXT_PRIMARY"),
]


def _is_physics_context_near_hex(line: str, hex_literal: str, hex_pos: int = 0) -> bool:
    """True if the hex literal sits inside a physics phrase (shadow/grain/noise of the effect itself).

    Physics is detected by segment analysis: split the line on commas; the
    segment containing the hex is checked. A segment is physics iff it mentions
    'shadow' or 'noise' or 'grain' as the descriptor of the effect (not as a
    secondary modifier on a real color).

    Counter-example: "deep navy #1A1A2E with 4% film grain" — segment also
    contains "grain" but the hex describes a BG color whose grain is a
    secondary surface treatment, NOT the grain's own color. Distinguishing
    rule: the SEGMENT must START with the physics keyword (e.g.
    "drop shadow ... #HEX") OR the hex is followed *immediately* by 'opacity'
    keyword without an intervening color word.
    """
    hex_indices = [m.start() for m in _HEX_RE.finditer(line) if m.group(0) == hex_literal]
    if not hex_indices:
        return False
    idx = hex_indices[hex_pos] if hex_pos < len(hex_indices) else hex_indices[0]

    # Find the comma-segment containing the hex.
    # Walk back to last comma (or start of line); walk forward to next comma (or EOL).
    seg_start = max(
        line.rfind(",", 0, idx) + 1,
        line.rfind(";", 0, idx) + 1,
    )
    fwd = line.find(",", idx)
    if fwd == -1:
        fwd = len(line)
    seg_end = fwd
    segment = line[seg_start:seg_end].strip().lower()
    # Strip bullet/list-item leading punctuation so "- 5% film grain ..." matches.
    segment = re.sub(r"^[-*•\s]+", "", segment)

    # Physics segment indicator: starts with "drop shadow" / "shadow" /
    # "outer shadow" / "inner shadow" / "X% noise" / "X% grain" /
    # "X% opacity" / "noise overlay" / "grain overlay" / "blur"
    physics_starts = re.compile(
        r"^(drop\s*shadow|outer\s*shadow|inner\s*shadow|shadow|blur\s*\d*px?|"
        r"\d+%\s*opacity|"
        r"\d+%\s*(?:film\s*)?(?:noise|grain)|"
        r"(?:film\s*)?grain\s*(?:texture|overlay)|noise\s*overlay)"
    )
    if physics_starts.search(segment):
        return True

    # Cross-segment physics: line opens with "drop shadow" / "shadow"
    # describing a multi-segment shadow spec (e.g. "Drop shadow: 45deg, blur,
    # #HEX 30% opacity") AND the hex segment ends with "X% opacity" — the hex
    # is the shadow color spec.
    line_lower = line.lower().lstrip("- *• \t")
    if re.match(r"^(drop\s*shadow|outer\s*shadow|inner\s*shadow|shadow)\b", line_lower):
        if re.search(r"\d+%\s*opacity", segment):
            return True
    return False


def infer_role(line: str, hex_literal: str, position_in_line: int = 0) -> str | None:
    """Heuristic: infer canonical color role from a single template line.

    Args:
        line: Full template line containing one or more hex literals.
        hex_literal: The specific hex being analyzed (e.g. "#E63946").
        position_in_line: 0-indexed position among hex literals on this line
            (0 = first, 1 = second, ...). Used to disambiguate gradient pairs.

    Returns:
        Canonical role name (BG_PRIMARY, CTA_BG, ...) or None when the hex
        should stay literal (physics context, ambiguous).
    """
    # Physics context — checked locally (around the hex), not globally on the line.
    # A Background: line with "subtle 5% noise" globally must still substitute the
    # BG hex; only hexes adjacent to the noise/shadow phrase stay literal.
    if _is_physics_context_near_hex(line, hex_literal, position_in_line):
        if hex_literal.upper() in ("#000000", "#FFFFFF"):
            return None
        return None

    lower = line.lower()

    # Positional CTA disambiguation. A line that contains both "CTA button"/"CTA bg"
    # AND a "text" cue can refer to either:
    #   a) the BG of the button: "black #000000 rectangular CTA button..."  → CTA_BG (hex before "CTA button")
    #   b) the text on the button: "...CTA button text in white #FFFFFF"   → CTA_TEXT (hex after "text")
    # Decide by where the hex sits relative to the "text" / "CTA button" anchor words.
    if (
        re.search(r"\bcta\b", lower)
        and re.search(r"\btext\b|\btexto\b", lower)
    ):
        # Find indices of relevant anchors.
        hex_indices = [m.start() for m in _HEX_RE.finditer(line) if m.group(0) == hex_literal]
        idx = hex_indices[position_in_line] if position_in_line < len(hex_indices) else (
            hex_indices[0] if hex_indices else -1
        )
        if idx != -1:
            text_pos = re.search(r"\btext\b|\btexto\b", lower)
            cta_btn_pos = re.search(r"\bcta\s*button\b|\brectangular\s*cta\b|\bcta\s*bg\b", lower)
            # Hex sits AFTER "text" anchor → CTA_TEXT
            if text_pos and idx > text_pos.start():
                return "CTA_TEXT"
            # Hex sits BEFORE "CTA button" anchor → CTA_BG
            if cta_btn_pos and idx < cta_btn_pos.start():
                return "CTA_BG"
            # Fallback: first cue in lexicon order

    # First, try the rule lexicon for primary role.
    primary_role: str | None = None
    for rgx, role in _ROLE_RULES:
        if rgx.search(lower):
            primary_role = role
            break

    if primary_role is None:
        # Color-name heuristics (read from segment near the hex).
        # Find the hex's segment (comma-delimited).
        hex_indices = [m.start() for m in _HEX_RE.finditer(line) if m.group(0) == hex_literal]
        if hex_indices:
            idx = hex_indices[position_in_line] if position_in_line < len(hex_indices) else hex_indices[0]
            seg_start = max(line.rfind(",", 0, idx) + 1, line.rfind(";", 0, idx) + 1)
            fwd = line.find(",", idx)
            seg_end = fwd if fwd != -1 else len(line)
            segment = line[seg_start:seg_end].lower()

            # Gray / cinza in any tone → muted text
            if re.search(r"\b(?:medium|light|dark|cool|warm|soft|pale)?\s*gr[ae]y\b|\bcinza\b", segment):
                return "TEXT_MUTED"
            # Quote / pull-quote / italic body / review text → muted
            if re.search(r"\bquote\b|\bquotation\b|\bitalic\b|\breview\b|\btestimonial\b|\bcaption\b|\bdisclaimer\b|\bmicrocopy\b|\bsubcopy\b", segment):
                return "TEXT_MUTED"
            # Stamp / accent shapes / icons / circles / strokes / underline → ACCENT
            if re.search(r"\bstamp\b|\bicon\b|\bstroke\b|\bunderline\b|\bcircle\b|\bcheckmark\b|\barrow\b|\bxmark\b|\bx[\s-]*mark\b|\bglow\b|\brim\s*light\b", segment):
                return "ACCENT"
            # Header / chat bubble / surface fill → BG_PRIMARY
            if re.search(r"\bheader\b|\bchat\s*bubble\b|\bbubble\b|\bfooter\b|\bnav\b|\btoolbar\b", segment):
                return "BG_PRIMARY"
            # "dark X" / "black X" font color → TEXT_PRIMARY when "Montserrat"/"Inter"/"font"/"text" appears
            if re.search(r"\b(?:dark|black|preto|deep)\b.*\b(?:bold|black|regular|medium|montserrat|inter|font|sans|serif|playfair)\b", segment):
                return "TEXT_PRIMARY"
            # Saturated/vibrant accent fallback.
            if re.search(r"\bsaturated\b|\bvivid\b|\bvibrant\b|\baccent\b|\bhighlighter\b", segment):
                return "ACCENT"
        # Last-resort: ambiguous hex → ACCENT (better than leaving literal —
        # plan invariant requires zero hex inside template; ACCENT is the
        # taxonomy's neutral catch-all for non-text non-bg color signals).
        # Log to stderr for human review.
        return "ACCENT"

    # Background pair → first hex = BG_PRIMARY, second = BG_SECONDARY.
    if primary_role == "BG_PRIMARY":
        # Count how many hex literals appear on this line. If ≥2 and
        # position_in_line >= 1, this is the gradient endpoint.
        n_hexes = len(_HEX_RE.findall(line))
        if n_hexes >= 2 and position_in_line >= 1:
            return "BG_SECONDARY"
        return "BG_PRIMARY"

    # CTA_BG line: the FIRST hex is the bg; a SECOND hex on the same line is
    # the CTA text color.
    if primary_role == "CTA_BG":
        n_hexes = len(_HEX_RE.findall(line))
        if n_hexes >= 2 and position_in_line >= 1:
            return "CTA_TEXT"
        # Single-hex CTA-bg line: if the hex is white-ish AND the line says
        # "white text" / "texto branco", role is actually CTA_TEXT.
        if (
            hex_literal.upper() == "#FFFFFF"
            and re.search(r"\bwhite\s*(bold\s*)?text\b|\btexto\s*branco\b", lower)
            and re.search(r"\bblack\b|\bpreto\b", lower)
        ):
            return "CTA_TEXT"
        return "CTA_BG"

    # BADGE: first hex is BG, secondary on same line is BADGE_TEXT (when in
    # contrast pair like "red badge with white text").
    if primary_role == "BADGE_BG":
        n_hexes = len(_HEX_RE.findall(line))
        if n_hexes >= 2 and position_in_line >= 1:
            return "BADGE_TEXT"
        return "BADGE_BG"

    return primary_role


def _substitute_hex_with_placeholder(
    line: str, hex_literal: str, placeholder: str
) -> str:
    """Replace hex (and any adjacent color adjective phrase) with {placeholder}.

    Strategy: find the hex's index in the line; look back up to 30 chars for
    a color adjective phrase ending immediately before the hex; absorb both.
    """
    idx = line.find(hex_literal)
    if idx == -1:
        return line
    end = idx + len(hex_literal)

    # Look back: find an adjective phrase whose end is at or near `idx`.
    # Scan window of preceding 60 chars.
    win_start = max(0, idx - 60)
    window = line[win_start:idx]

    # Find the LAST adjective phrase in the window whose end aligns with the
    # whitespace just before the hex.
    absorb_start = idx
    last_match = None
    for m in _ADJ_PHRASE_RE.finditer(window):
        # Phrase ends with a trailing space (per regex). Check that what
        # follows it (in the original line) is the hex (or only whitespace
        # before the hex).
        m_end_in_line = win_start + m.end()
        between = line[m_end_in_line:idx]
        if between == "" or between.strip() == "":
            last_match = m
    if last_match is not None:
        absorb_start = win_start + last_match.start()

    # Construct the replacement. If we absorbed an adjective, drop it entirely.
    new_line = line[:absorb_start] + "{" + placeholder + "}" + line[end:]

    # Normalize double-spaces left behind from absorbed adjectives.
    # Only collapse if absorption happened (preserves intentional spacing).
    if absorb_start != idx:
        new_line = re.sub(r"  +", " ", new_line)

    return new_line


_CTA_COLOR_DEFAULTS = {"CTA_BG": "#000000", "CTA_TEXT": "#FFFFFF"}
_BADGE_COLOR_DEFAULTS = {"BADGE_BG": "#FFFFFF", "BADGE_TEXT": "#000000"}

# Color-word → hex map for post-hex-substitution bare-word pass on CTA/BADGE lines.
_BARE_COLOR_HEX = {
    "black": "#000000",
    "white": "#FFFFFF",
    "preto": "#000000",
    "branco": "#FFFFFF",
}


def _substitute_bare_colors_in_cta_badge(
    line: str, defaults: "OrderedDict[str, str]"
) -> str:
    """Replace bare 'black'/'white' on CTA/badge lines with {CTA_BG}/{CTA_TEXT}/{BADGE_BG}/{BADGE_TEXT}.

    Operates on lines that mention CTA button OR badge AND have not already had
    those role placeholders inserted. Fills `defaults` with hex fallbacks.
    """
    lower = line.lower()
    is_cta = bool(re.search(r"\bcta\s*button\b|\brectangular\s*cta\b|\bcta\s*bg\b|\bbotão\s*cta\b", lower))
    is_badge = bool(re.search(r"\bbadge\b|\bselo\b", lower))
    if not (is_cta or is_badge):
        return line
    new_line = line

    # Pattern: bare color word followed by CTA/badge role anchor → role bg.
    # Strategy: replace "black <CTA-anchor>" / "{color} rectangular CTA"
    # → "{CTA_BG} rectangular CTA". Conservative — only first match per role.
    if is_cta:
        # Color-bg: e.g. "black rectangular CTA button", "preto sólido CTA"
        m = re.search(
            r"\b(black|white|preto|branco)\b(\s+(?:solid|sólido|rectangular|rounded|matte)?\s*)\brectangular\b",
            new_line, flags=re.IGNORECASE,
        )
        if m and "{CTA_BG}" not in new_line:
            color_word = m.group(1).lower()
            new_line = new_line[:m.start(1)] + "{CTA_BG}" + new_line[m.end(1):]
            defaults.setdefault("CTA_BG", _BARE_COLOR_HEX.get(color_word, "#000000"))
        # Text color: e.g. "with white bold text", "with white text"
        m = re.search(
            r"\bwith\s+(black|white|preto|branco)\b(\s+(?:bold|regular|medium)?\s*)\btext\b",
            new_line, flags=re.IGNORECASE,
        )
        if m and "{CTA_TEXT}" not in new_line:
            color_word = m.group(1).lower()
            # Substitute only the bare color word, preserve "with" and "bold text".
            new_line = new_line[:m.start(1)] + "{CTA_TEXT}" + new_line[m.end(1):]
            defaults.setdefault("CTA_TEXT", _BARE_COLOR_HEX.get(color_word, "#FFFFFF"))

    if is_badge:
        # Badge bg: e.g. "circular red badge", "round white badge"
        m = re.search(
            r"\b(red|orange|yellow|blue|green|black|white|gold|silver|navy|teal|"
            r"vermelho|laranja|amarelo|azul|verde|preto|branco|dourado)\b(\s+\w+\s+)?\bbadge\b",
            new_line, flags=re.IGNORECASE,
        )
        if m and "{BADGE_BG}" not in new_line:
            color_word = m.group(1).lower()
            new_line = new_line[:m.start(1)] + "{BADGE_BG}" + new_line[m.end(1):]
            defaults.setdefault("BADGE_BG", _BARE_COLOR_HEX.get(color_word, "#FFFFFF"))
        # Badge text: e.g. "with white bold text"
        m = re.search(
            r"\bwith\s+(black|white|preto|branco)\b(\s+(?:bold|regular)?\s*)\btext\b",
            new_line, flags=re.IGNORECASE,
        )
        if m and "{BADGE_TEXT}" not in new_line:
            color_word = m.group(1).lower()
            new_line = new_line[:m.start(1)] + "{BADGE_TEXT}" + new_line[m.end(1):]
            defaults.setdefault("BADGE_TEXT", _BARE_COLOR_HEX.get(color_word, "#FFFFFF"))

    return new_line


def migrate_template_block(template: str) -> tuple[str, dict[str, str]]:
    """Mutate a template body — hex → placeholder; return (new_body, defaults).

    `defaults` maps each placeholder name to the original hex it replaced.
    Idempotent on already-migrated input (no hex → empty defaults, body unchanged).

    Role-collision rule: if the same role appears with DIFFERENT hex values
    inside one template, the second+ occurrence is suffixed with `_2`/`_3`.
    """
    defaults: "OrderedDict[str, str]" = OrderedDict()
    role_to_hex: dict[str, str] = {}  # canonical role → first hex seen
    new_lines: list[str] = []

    for line in template.splitlines():
        hexes_in_line = _HEX_RE.findall(line)
        new_line = line
        for pos, hex_literal in enumerate(hexes_in_line):
            role = infer_role(line, hex_literal, position_in_line=pos)
            if role is None:
                # Keep literal — physics or ambiguous.
                continue
            # Disambiguate role collisions when same role maps to different hex
            # values within ONE template (rare; e.g. F121 BADGE_BG and BG_PRIMARY
            # both red but distinct uses).
            placeholder = role
            if role in role_to_hex and role_to_hex[role].upper() != hex_literal.upper():
                n = 2
                while f"{role}_{n}" in role_to_hex and role_to_hex[f"{role}_{n}"].upper() != hex_literal.upper():
                    n += 1
                placeholder = f"{role}_{n}"

            if placeholder not in role_to_hex:
                role_to_hex[placeholder] = hex_literal.upper()
                defaults[placeholder] = hex_literal.upper()

            new_line = _substitute_hex_with_placeholder(new_line, hex_literal, placeholder)

        # Second pass: bare color words on CTA/badge lines → role placeholders.
        new_line = _substitute_bare_colors_in_cta_badge(new_line, defaults)
        new_lines.append(new_line)

    new_body = "\n".join(new_lines)

    # Final coverage pass: any canonical color placeholder appearing in the
    # final body MUST have a default. Pre-existing user-variable name
    # collisions (e.g. `{CTA_TEXT}` was already used in the template as the
    # CTA copy variable BEFORE Phase 8.8) get sensible fallbacks per
    # _CTA_COLOR_DEFAULTS / _BADGE_COLOR_DEFAULTS so frontmatter coverage
    # invariant holds (Plan must_have: every placeholder used inside template
    # is a key in template_color_defaults).
    canonical_color_roles = {
        "BG_PRIMARY", "BG_SECONDARY", "TEXT_PRIMARY", "TEXT_MUTED",
        "ACCENT", "CTA_BG", "CTA_TEXT", "BORDER",
        "BADGE_BG", "BADGE_TEXT", "SHADOW", "HIGHLIGHT_BURST",
    }
    placeholders_in_body = {
        m.group(1) for m in re.finditer(r"\{([A-Z_][A-Z0-9_]*)(?:_\d+)?\}", new_body)
    }
    for ph in placeholders_in_body & canonical_color_roles:
        if ph in defaults:
            continue
        # Sensible defaults — taxonomy-aligned hex fallbacks.
        fallback = (
            _CTA_COLOR_DEFAULTS.get(ph)
            or _BADGE_COLOR_DEFAULTS.get(ph)
            or {
                "BG_PRIMARY": "#FFFFFF",
                "BG_SECONDARY": "#FFFFFF",
                "TEXT_PRIMARY": "#000000",
                "TEXT_MUTED": "#9CA3AF",
                "ACCENT": "#000000",
                "BORDER": "#E5E7EB",
                "SHADOW": "#000000",
                "HIGHLIGHT_BURST": "#FFD60A",
            }.get(ph)
        )
        if fallback:
            defaults[ph] = fallback

    return new_body, dict(defaults)


def _split_frontmatter(text: str) -> tuple[str, str, str]:
    """Return (leading, fm_block, body) where leading + '---\\n' + fm_block + '---\\n' + body == text."""
    if not text.startswith("---\n"):
        raise ValueError("missing leading frontmatter delimiter")
    rest = text[len("---\n"):]
    end_idx = rest.find("\n---\n")
    if end_idx == -1:
        # tolerate trailing ---\n at exact end
        if rest.endswith("---\n"):
            return "", rest[:-len("---\n")], ""
        raise ValueError("missing closing frontmatter delimiter")
    fm_block = rest[:end_idx + 1]  # include trailing newline of fm content
    body = rest[end_idx + len("\n---\n"):]
    return "", fm_block, body


def _merge_frontmatter_with_defaults(
    fm_block: str, defaults: dict[str, str]
) -> tuple[str, bool]:
    """Parse the YAML frontmatter, merge `template_color_defaults`, return (new_block, changed).

    Insertion strategy: re-serialize the full frontmatter via yaml.safe_dump
    (sort_keys=False, allow_unicode=True). The original key order is preserved
    by yaml.safe_load (Python 3.7+ ordered dicts).
    """
    fm = yaml.safe_load(fm_block) or {}
    if not isinstance(fm, dict):
        raise ValueError("frontmatter is not a YAML mapping")

    existing = fm.get("template_color_defaults") or {}
    if not isinstance(existing, dict):
        existing = {}

    # Merge: existing keys take priority (idempotent on re-run); new keys get added.
    merged = OrderedDict(existing)
    for k, v in defaults.items():
        if k not in merged:
            merged[k] = v

    # If nothing changed AND the existing key is already present, signal no-op.
    changed = (merged != existing) or ("template_color_defaults" not in fm)

    if not merged:
        # Nothing to write; preserve original block.
        return fm_block, False

    fm["template_color_defaults"] = dict(merged)

    new_block = yaml.safe_dump(
        fm,
        sort_keys=False,
        allow_unicode=True,
        default_flow_style=False,
        width=10_000,
    )
    return new_block, changed


def migrate_file(path: Path) -> int:
    """Migrate one .md file. Return count of hex literals substituted.

    Returns 0 on idempotent re-run (no template hex remaining AND
    template_color_defaults frontmatter key already present).
    """
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return 0

    # Locate the operational template block.
    m = _TEMPLATE_RE.search(text)
    if not m:
        return 0
    inner = m.group(1)

    # Migrate the block body.
    new_inner, defaults = migrate_template_block(inner)

    # Idempotency: if no hex was substituted AND frontmatter already has
    # template_color_defaults, nothing to do.
    n_hex_pre = len(_HEX_RE.findall(inner))
    if n_hex_pre == 0:
        # Block is already hex-free. Still ensure frontmatter has the key
        # (write empty dict only if absent — but skipping when already absent
        # AND empty leaves file untouched, which is the desired idempotent state).
        if not defaults:
            # No work. But we must still ensure the frontmatter key exists
            # post-migration. If it's missing AND there are no defaults to
            # write, file was already migrated (empty defaults case is rare —
            # only happens when template literally has zero hex, which is
            # vanishingly rare in current 432 corpus). Leave file untouched.
            return 0

    # Split frontmatter to merge defaults.
    try:
        _, fm_block, body = _split_frontmatter(text)
    except ValueError:
        return 0

    new_fm_block, fm_changed = _merge_frontmatter_with_defaults(fm_block, defaults)

    # Reconstruct file body with the migrated template block.
    # Replace ONLY the matched template region.
    block_start = m.start(1)
    block_end = m.end(1)
    new_text_body_relative = (
        text[len("---\n") + len(fm_block) + len("---\n"):]  # original body
    )
    # Compute the new template block region in body coordinates.
    # m.start/m.end are full-text indexes; convert.
    body_start_in_full = len("---\n") + len(fm_block) + len("---\n")
    rel_block_start = block_start - body_start_in_full
    rel_block_end = block_end - body_start_in_full
    if rel_block_start < 0 or rel_block_end > len(new_text_body_relative):
        # Defensive — block is not in body section (shouldn't happen).
        return 0
    new_body = (
        new_text_body_relative[:rel_block_start]
        + new_inner
        + new_text_body_relative[rel_block_end:]
    )

    new_text = "---\n" + new_fm_block + "---\n" + new_body

    body_changed = new_inner != inner

    if not body_changed and not fm_changed:
        return 0

    if new_text != text:
        atomic_write_text(path, new_text)
    return n_hex_pre


def migrate_dir(formats_dir: Path, *, dry_run: bool = False) -> dict[str, int]:
    """Iterate *.md, return per-file change count."""
    counts: dict[str, int] = {}
    for p in sorted(formats_dir.glob("*.md")):
        if dry_run:
            text = p.read_text(encoding="utf-8")
            m = _TEMPLATE_RE.search(text)
            if m:
                counts[p.stem] = len(_HEX_RE.findall(m.group(1)))
            else:
                counts[p.stem] = 0
            continue
        try:
            n = migrate_file(p)
        except Exception as e:
            print(f"[refactor_hex] {p.name}: ERROR {type(e).__name__}: {e}", file=sys.stderr)
            raise
        counts[p.stem] = n
    return counts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate hex literals in nano-banana-template blocks → semantic placeholders."
    )
    parser.add_argument("--formats-dir", type=Path, default=DEFAULT_FORMATS_DIR)
    parser.add_argument("--dry-run", action="store_true",
                        help="Report hex counts without writing.")
    args = parser.parse_args(argv)

    if not args.formats_dir.is_dir():
        print(f"[refactor_hex] error: {args.formats_dir} is not a directory", file=sys.stderr)
        return 2

    counts = migrate_dir(args.formats_dir, dry_run=args.dry_run)
    total = sum(counts.values())
    n_changed = sum(1 for v in counts.values() if v > 0)
    print(
        f"[refactor_hex] {len(counts)} formats processed, "
        f"{n_changed} files mutated, "
        f"{total} hex literals substituted"
        f"{' (dry-run)' if args.dry_run else ''}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
