"""TDD tests for scripts/refactor_format_hex.py — hex → semantic placeholder migration.

Phase 8.8-01: replace every hex literal `#[0-9A-Fa-f]{6}` inside `nano-banana-template`
blocks with semantic role placeholders ({BG_PRIMARY}, {CTA_BG}, {HIGHLIGHT_BURST}, etc.)
and write the original hex per role into a new frontmatter key `template_color_defaults`.

Tests A/B/D/H operate on synthetic strings (fast, no I/O).
Tests C/F/G load the real F121 fixture (read-only via tmp_path copy).
Test E iterates the entire formats_dir copied to tmp_path.

RED phase: scripts/refactor_format_hex.py does not yet exist. Module-import is guarded
behind try/except + `pytest.skip` at fixture level so suite collection stays green.
"""

from __future__ import annotations

import re
import shutil
import sys
import textwrap
from pathlib import Path

import pytest
import yaml

# sys.path bootstrap — let `scripts.refactor_format_hex` import resolve.
# Test file: plugins/nanobanana/tests/test_refactor_format_hex.py
# parents: [0]=tests, [1]=nanobanana, [2]=plugins, [3]=marketing
_NB_ROOT = Path(__file__).resolve().parents[1]  # plugins/nanobanana/
_SCRIPTS_DIR = _NB_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))


@pytest.fixture(scope="module")
def refactor():
    """Lazy-import refactor_format_hex; skip the whole module RED-phase."""
    try:
        import refactor_format_hex  # type: ignore
    except ImportError:
        pytest.skip("RED phase — scripts/refactor_format_hex not yet implemented")
    return refactor_format_hex


_REAL_F121 = (
    _NB_ROOT
    / "skills" / "generate-ad" / "references" / "formats"
    / "F121-price-drop-flash-card.md"
)
_REAL_FORMATS_DIR = _NB_ROOT / "skills" / "generate-ad" / "references" / "formats"


# ---------------------------------------------------------------------------
# Test A — infer_role heuristic per D-CONTEXT taxonomy
# ---------------------------------------------------------------------------
def test_infer_role_heuristic_matches_taxonomy(refactor):
    """infer_role(line, hex) returns canonical role name per D-CONTEXT."""
    assert refactor.infer_role(
        "- Background: gradient from deep red #E63946 to bright orange #FF6B35",
        "#E63946", position_in_line=0,
    ) == "BG_PRIMARY"
    assert refactor.infer_role(
        "- Background: gradient from deep red #E63946 to bright orange #FF6B35",
        "#FF6B35", position_in_line=1,
    ) == "BG_SECONDARY"

    # CTA bg
    assert refactor.infer_role(
        "- Bottom center: black #000000 rectangular CTA button with white text",
        "#000000", 0,
    ) == "CTA_BG"

    # CTA text — explicit "CTA ... text" context
    assert refactor.infer_role(
        "- CTA button text in white #FFFFFF bold",
        "#FFFFFF", 0,
    ) == "CTA_TEXT"

    # TEXT_MUTED — old price / strike
    assert refactor.infer_role(
        '- Just above new price: old price in medium gray #9CA3AF, strike-through',
        "#9CA3AF", 0,
    ) == "TEXT_MUTED"

    assert refactor.infer_role(
        '- preço antigo riscado em cinza #888888',
        "#888888", 0,
    ) == "TEXT_MUTED"

    # HIGHLIGHT_BURST — burst / highlight
    assert refactor.infer_role(
        "- bright yellow #FFD60A rectangular burst behind the price",
        "#FFD60A", 0,
    ) == "HIGHLIGHT_BURST"

    # BADGE
    assert refactor.infer_role(
        "- Top-right corner: circular red #E63946 badge with white text",
        "#E63946", 0,
    ) == "BADGE_BG"

    # BORDER
    assert refactor.infer_role(
        "- Thin divider line in #555555 between sections",
        "#555555", 0,
    ) == "BORDER"

    # TEXT_PRIMARY — headline / title
    assert refactor.infer_role(
        '- Top-left: headline "{HEADLINE}" in white #FFFFFF bold uppercase',
        "#FFFFFF", 0,
    ) == "TEXT_PRIMARY"

    # SHADOW — physics context, role==None or "SHADOW" with KEEP_LITERAL signal
    role = refactor.infer_role(
        "- Drop shadow: 45 degrees, blur 20px, #000000 30% opacity",
        "#000000", 0,
    )
    assert role in (None, "SHADOW", "KEEP_LITERAL"), (
        f"shadow physics context: hex must NOT be tagged as a substitutable role; got {role!r}"
    )

    # Generic black/white in physics context (grain, opacity) — keep literal
    assert refactor.infer_role(
        "- 5% film grain texture overlay #FFFFFF",
        "#FFFFFF", 0,
    ) in (None, "KEEP_LITERAL")
    assert refactor.infer_role(
        "- 30% opacity black #000000 noise grain",
        "#000000", 0,
    ) in (None, "KEEP_LITERAL", "SHADOW")


# ---------------------------------------------------------------------------
# Test B — migrate_template_block on synthetic gradient line
# ---------------------------------------------------------------------------
def test_migrate_template_block_substitutes_hex_and_drops_adjective(refactor):
    """Hex pair plus their preceding color adjectives must be replaced by placeholders."""
    template_str = "- Background: gradient from deep red #E63946 to bright orange #FF6B35"
    new_body, defaults = refactor.migrate_template_block(template_str)

    # Hex literals removed
    assert "#E63946" not in new_body
    assert "#FF6B35" not in new_body
    # Placeholders inserted
    assert "{BG_PRIMARY}" in new_body
    assert "{BG_SECONDARY}" in new_body
    # Adjective dropped (the placeholder carries the color signal — re-anchoring is exactly
    # what we are trying to kill)
    assert "deep red" not in new_body
    assert "bright orange" not in new_body
    # Defaults captured the originals
    assert defaults["BG_PRIMARY"] == "#E63946"
    assert defaults["BG_SECONDARY"] == "#FF6B35"


# ---------------------------------------------------------------------------
# Test C — migrate F121 file, post-condition: zero hex inside template, key placeholders present
# ---------------------------------------------------------------------------
def test_migrate_file_f121_template_is_hex_free(refactor, tmp_path):
    if not _REAL_F121.exists():
        pytest.skip(f"F121 reference file missing: {_REAL_F121}")
    target = tmp_path / "F121.md"
    shutil.copy2(_REAL_F121, target)

    refactor.migrate_file(target)

    # Re-load via format_loader to extract the template block cleanly.
    skill_dir = _NB_ROOT / "skills" / "generate-ad"
    if str(skill_dir) not in sys.path:
        sys.path.insert(0, str(skill_dir))
    from lib.format_loader import load_format  # type: ignore

    fmt = load_format("F121", formats_dir=tmp_path)
    # Zero hex literals inside the operational template
    leftover = re.findall(r"#[0-9A-Fa-f]{6}", fmt.template)
    assert leftover == [], (
        f"F121 template still contains hex literals post-migration: {leftover}"
    )

    for placeholder in ("{BG_PRIMARY}", "{BG_SECONDARY}", "{HIGHLIGHT_BURST}",
                        "{TEXT_MUTED}", "{CTA_BG}", "{CTA_TEXT}"):
        assert placeholder in fmt.template, f"missing placeholder: {placeholder}"

    # Frontmatter records the original hex defaults
    assert "template_color_defaults" in fmt.frontmatter, (
        "F121 frontmatter missing template_color_defaults key post-migration"
    )
    defaults = fmt.frontmatter["template_color_defaults"]
    assert isinstance(defaults, dict)
    assert len(defaults) >= 6, f"expected >=6 default mappings, got {sorted(defaults)}"
    # Spot-check: BG_PRIMARY default is the original red
    assert defaults.get("BG_PRIMARY", "").upper() == "#E63946"


# ---------------------------------------------------------------------------
# Test D — Idempotency: second run reports zero changes; bytes stable
# ---------------------------------------------------------------------------
def test_migrate_file_idempotent(refactor, tmp_path):
    if not _REAL_F121.exists():
        pytest.skip(f"F121 reference file missing: {_REAL_F121}")
    target = tmp_path / "F121.md"
    shutil.copy2(_REAL_F121, target)

    refactor.migrate_file(target)
    bytes_after_first = target.read_bytes()

    second_run_changes = refactor.migrate_file(target)
    bytes_after_second = target.read_bytes()

    assert second_run_changes == 0, (
        f"second-run change_count must be 0 (idempotent); got {second_run_changes}"
    )
    assert bytes_after_first == bytes_after_second, (
        "file bytes mutated on idempotent re-run"
    )


# ---------------------------------------------------------------------------
# Test E — Real-formats-dir bulk: zero hex remains in any of 432 templates
# ---------------------------------------------------------------------------
def test_migrate_dir_clears_all_hex_literals(refactor, tmp_path):
    if not _REAL_FORMATS_DIR.is_dir():
        pytest.skip(f"real formats dir missing: {_REAL_FORMATS_DIR}")
    work_dir = tmp_path / "formats"
    shutil.copytree(_REAL_FORMATS_DIR, work_dir)

    refactor.migrate_dir(work_dir)

    skill_dir = _NB_ROOT / "skills" / "generate-ad"
    if str(skill_dir) not in sys.path:
        sys.path.insert(0, str(skill_dir))
    from lib.format_loader import load_format  # type: ignore

    bad = []
    for p in sorted(work_dir.glob("*.md")):
        fid = p.stem.split("-", 1)[0]
        fmt = load_format(fid, formats_dir=work_dir)
        if re.search(r"#[0-9A-Fa-f]{6}", fmt.template):
            bad.append(fid)
    assert bad == [], f"templates still contain hex post-migration: {bad[:10]}"


# ---------------------------------------------------------------------------
# Test F — Frontmatter coverage: every placeholder used by a template has a default
# ---------------------------------------------------------------------------
def test_template_color_defaults_covers_every_placeholder(refactor, tmp_path):
    if not _REAL_F121.exists():
        pytest.skip(f"F121 reference file missing: {_REAL_F121}")
    target = tmp_path / "F121.md"
    shutil.copy2(_REAL_F121, target)
    refactor.migrate_file(target)

    skill_dir = _NB_ROOT / "skills" / "generate-ad"
    if str(skill_dir) not in sys.path:
        sys.path.insert(0, str(skill_dir))
    from lib.format_loader import load_format  # type: ignore

    fmt = load_format("F121", formats_dir=tmp_path)
    # Color-role placeholders in the template (filter out non-color vars like
    # {ASPECT_RATIO}, {PRODUCT_NAME}, etc. — only those declared in the canonical taxonomy).
    color_roles = {
        "BG_PRIMARY", "BG_SECONDARY", "TEXT_PRIMARY", "TEXT_MUTED",
        "ACCENT", "CTA_BG", "CTA_TEXT", "BORDER",
        "BADGE_BG", "BADGE_TEXT", "SHADOW", "HIGHLIGHT_BURST",
    }
    found = {
        m.group(1) for m in re.finditer(r"\{([A-Z_][A-Z0-9_]*)\}", fmt.template)
    }
    color_used = found & color_roles
    # Allow numeric suffixes (BG_PRIMARY_2 etc.) for rare repeat-with-different-hex case.
    color_used_with_suffix = {
        m.group(1) for m in re.finditer(r"\{([A-Z_][A-Z0-9_]*)(?:_\d+)?\}", fmt.template)
        if m.group(1) in color_roles
    }
    color_used |= color_used_with_suffix

    defaults = fmt.frontmatter.get("template_color_defaults") or {}
    missing = sorted(color_used - set(defaults))
    assert not missing, (
        f"template uses color placeholders without defaults: {missing}; "
        f"defaults present: {sorted(defaults)}"
    )


# ---------------------------------------------------------------------------
# Test G — Documentation sections OUTSIDE the template are byte-identical
# ---------------------------------------------------------------------------
def test_migrate_file_preserves_documentation_sections(refactor, tmp_path):
    if not _REAL_F121.exists():
        pytest.skip(f"F121 reference file missing: {_REAL_F121}")
    target = tmp_path / "F121.md"
    shutil.copy2(_REAL_F121, target)

    pre_text = target.read_text(encoding="utf-8")
    refactor.migrate_file(target)
    post_text = target.read_text(encoding="utf-8")

    # Visual DNA section: hex MUST stay literal (descriptive intent, not template body)
    visual_pre = _slice_section(pre_text, "## Visual DNA")
    visual_post = _slice_section(post_text, "## Visual DNA")
    assert visual_pre == visual_post, (
        "## Visual DNA mutated; documentation hex literals must survive untouched"
    )

    var_pre = _slice_section(pre_text, "## Variações A/B do Formato")
    var_post = _slice_section(post_text, "## Variações A/B do Formato")
    assert var_pre == var_post, (
        "## Variações A/B mutated; documentation must survive untouched"
    )


def _slice_section(text: str, heading: str) -> str:
    """Return content from `heading` up to the next `## ` heading (or end of file)."""
    idx = text.find(heading)
    if idx == -1:
        return ""
    rest = text[idx + len(heading):]
    nxt = re.search(r"\n##[ \t]+(?!#)", rest)
    end = nxt.start() if nxt else len(rest)
    return rest[:end]


# ---------------------------------------------------------------------------
# Test H — SHADOW exception: physics context preserves literal black/white
# ---------------------------------------------------------------------------
def test_shadow_physics_preserves_literal_black(refactor):
    """Drop-shadow line containing #000000 must NOT be substituted; defaults dict must NOT add SHADOW."""
    template_str = "- Drop shadow: 45 degrees, blur 20px, #000000 30% opacity"
    new_body, defaults = refactor.migrate_template_block(template_str)
    # Hex literal stays
    assert "#000000" in new_body, (
        "shadow physics context lost its #000000 literal — placeholder leaked into shadow line"
    )
    # No {SHADOW} placeholder substituted
    assert "{SHADOW}" not in new_body, (
        "shadow physics context was incorrectly placeholderized"
    )
    # Defaults must NOT register a SHADOW key
    assert "SHADOW" not in defaults, (
        f"defaults dict added SHADOW key for physics context: {defaults}"
    )
