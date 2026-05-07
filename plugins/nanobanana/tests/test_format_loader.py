from pathlib import Path
import pytest
from lib.format_loader import load_format, FormatNotFound, FormatParseError


REPO = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = REPO / "references" / "formats"


def test_load_format_returns_frontmatter_dict_and_body():
    fmt = load_format("C51", formats_dir=FORMATS_DIR)
    assert fmt.id == "C51"
    assert fmt.frontmatter["template_version"] == "2.0"
    assert fmt.frontmatter["name"] == "How-To Tutorial Carousel"
    assert "tofu" in fmt.frontmatter["funnel_stages"]
    assert isinstance(fmt.body_md, str)
    assert "Visual DNA" in fmt.body_md
    assert fmt.body_md.startswith("# How-To Tutorial Carousel")


def test_load_format_raises_when_id_unknown():
    with pytest.raises(FormatNotFound, match="Z999"):
        load_format("Z999", formats_dir=FORMATS_DIR)


def test_load_format_raises_when_frontmatter_missing():
    """A .md file without --- frontmatter is malformed."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        bad = Path(td) / "BAD-no-fm.md"
        bad.write_text("# Just markdown, no frontmatter\n\nbody")
        with pytest.raises(FormatParseError, match="frontmatter"):
            load_format("BAD-no-fm", formats_dir=Path(td))


def test_format_frontmatter_is_read_only():
    """Mutating fmt.frontmatter must raise — Format is a value object."""
    fmt = load_format("C51", formats_dir=FORMATS_DIR)
    with pytest.raises(TypeError):
        fmt.frontmatter["template_version"] = "3.0"


def test_format_recommended_aspect_ratio_picks_flagged_one():
    fmt = load_format("C51", formats_dir=FORMATS_DIR)
    # C51 frontmatter has "4:5": { ..., recommended: true }
    assert fmt.recommended_aspect_ratio() == "4:5"


def test_format_pixels_for_returns_string():
    fmt = load_format("C51", formats_dir=FORMATS_DIR)
    assert fmt.pixels_for("4:5") == "1080x1350"
    assert fmt.pixels_for("1:1") == "1080x1080"


def test_format_pixels_for_unknown_ar_raises():
    fmt = load_format("C51", formats_dir=FORMATS_DIR)
    with pytest.raises(KeyError, match="3:2"):
        fmt.pixels_for("3:2")


# ---------------------------------------------------------------------------
# Phase 8.7-01: Format.template extraction (nano-banana-template marker)
# ---------------------------------------------------------------------------
#
# RC-2 of PROMPT-BUILDER-RC.md: format files mix human docs, brand-specific
# examples ("Exemplo Renderizado Douravita Creatina"), and the operational
# template the model substitutes. Without an explicit marker, prompt_builder
# dumps body_md whole and Nano Banana anchors on the example, ignoring the
# COPY_LOCK / DESIGN_LOCK at the bottom.
#
# Solution: each format's "## Prompt Template Nano Banana Pro" base block is
# tagged with ```nano-banana-template ... ```. format_loader extracts ONLY
# that block into Format.template. body_md remains intact for back-compat
# with Phase 7 design callers (writers/readers that walk full markdown).


def test_format_template_field_contains_canonical_variables():
    """F121 template exposes {VARIABLES} the prompt_builder will substitute."""
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    assert isinstance(fmt.template, str)
    assert "{PRODUCT_NAME}" in fmt.template
    assert "{ASPECT_RATIO}" in fmt.template
    assert "{HEADLINE}" in fmt.template
    assert "{CTA_TEXT}" in fmt.template
    assert "{NEW_PRICE}" in fmt.template


def test_format_template_excludes_brand_specific_example_and_docs():
    """Test B: F121.template strips brand example + docs sections.

    body_md retains them (back-compat); template is the operational block only.
    """
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    # Example renderizado lived in body_md before — now extracted to fixture.
    assert "Creatina Douravita" not in fmt.template
    assert "R$ 89" not in fmt.template
    assert "R$ 149" not in fmt.template
    # Variables table ("## Variáveis") is documentation, not template.
    assert "## Variáveis" not in fmt.template
    assert "Obrigatória" not in fmt.template


def test_format_template_strips_marker_fence_lines():
    """Test C: the literal ```nano-banana-template fence is consumed by the parser."""
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    assert "```nano-banana-template" not in fmt.template
    # Closing fence is also consumed.
    assert not fmt.template.rstrip().endswith("```")


def test_format_load_raises_when_marker_missing(tmp_path):
    """Test D: a format file with bare ``` (untagged) raises FormatParseError.

    Fail-loud — prompt_builder must never silently fall back to body_md.
    """
    bad = tmp_path / "BAD-no-marker.md"
    bad.write_text(
        "---\n"
        "id: BAD\n"
        "template_version: 2.0\n"
        "name: Untagged Format\n"
        "aspect_ratios:\n"
        "  \"4:5\": { pixels: \"1080x1350\", recommended: true }\n"
        "---\n"
        "\n"
        "# Untagged Format\n"
        "\n"
        "## Prompt Template Nano Banana Pro\n"
        "\n"
        "```\n"
        "Create an ad for {PRODUCT_NAME} in {ASPECT_RATIO}.\n"
        "```\n",
        encoding="utf-8",
    )
    with pytest.raises(FormatParseError, match="nano-banana-template"):
        load_format("BAD-no-marker", formats_dir=tmp_path)


def test_no_brand_contamination_in_templates():
    """Test E: audit — zero brand-specific strings inside any of the 432 templates.

    body_md may retain creatina mentions in docs (Variáveis table, etc.) — the
    audit is scoped to the template field only (what the model actually sees).
    """
    brand_terms = ("Creatina Douravita", "R$ 89", "R$ 149", "R$ 60")
    contam = []
    for md in sorted(FORMATS_DIR.glob("*.md")):
        format_id = md.stem.split("-", 1)[0]
        fmt = load_format(format_id, formats_dir=FORMATS_DIR)
        for term in brand_terms:
            if term in fmt.template:
                contam.append((format_id, term))
    assert not contam, f"brand contamination in templates: {contam[:10]}"


def test_format_body_md_preserved_for_backcompat():
    """Test F: body_md stays intact (Phase 7 design callers still read it)."""
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    assert isinstance(fmt.body_md, str)
    assert fmt.body_md.startswith("# Price-Drop Flash Card")
    assert "## Visual DNA" in fmt.body_md


def test_f121_template_starts_with_canonical_anchor():
    """Test G: F121 template begins with the literal opening of its base block."""
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    assert fmt.template.startswith(
        "Create a high-impact Price-Drop Flash Card ad"
    )


# ---------------------------------------------------------------------------
# Phase 8.8-02: Format.template_color_defaults extraction
# ---------------------------------------------------------------------------
#
# Plan 08.8-01 wrote `template_color_defaults` frontmatter (12-role taxonomy,
# only roles whose hex appears in the template body). Plan 08.8-02 exposes
# that mapping as a read-only Format field so prompt_builder can use it as
# the FALLBACK layer when design_lock omits a color role.
#
# Precedence (locked in CONTEXT.md): design_lock > template_color_defaults >
# universal default (only BADGE_TEXT/SHADOW have one).


def test_format_template_color_defaults_populated_for_f121():
    """Test H: F121 (post-08.8-01) exposes the 7-key default palette."""
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    tcd = fmt.template_color_defaults
    # Plan 08.8-01 wrote 7 keys for F121 (per STATE.md migration audit).
    assert tcd["BG_PRIMARY"] == "#E63946"
    assert tcd["BG_SECONDARY"] == "#FF6B35"
    assert tcd["HIGHLIGHT_BURST"] == "#FFD60A"
    assert tcd["TEXT_MUTED"] == "#9CA3AF"
    assert tcd["CTA_BG"] == "#000000"
    assert tcd["CTA_TEXT"] == "#FFFFFF"


def test_format_template_color_defaults_empty_when_absent(tmp_path):
    """Test I: format file WITHOUT template_color_defaults frontmatter → {}.

    Back-compat: any non-migrated format must load without KeyError. The
    field defaults to an empty mapping (NOT None — call sites can do
    `defaults.get(...)` unconditionally).
    """
    bare = tmp_path / "BARE-no-tcd.md"
    bare.write_text(
        "---\n"
        "id: BARE\n"
        "template_version: 2.0\n"
        "name: No Color Defaults\n"
        "aspect_ratios:\n"
        "  \"4:5\": { pixels: \"1080x1350\", recommended: true }\n"
        "---\n"
        "\n"
        "# Bare\n"
        "\n"
        "## Prompt Template Nano Banana Pro\n"
        "\n"
        "```nano-banana-template\n"
        "Create an ad for {PRODUCT_NAME} in {ASPECT_RATIO}.\n"
        "```\n",
        encoding="utf-8",
    )
    fmt = load_format("BARE-no-tcd", formats_dir=tmp_path)
    assert fmt.template_color_defaults == {}


def test_format_template_color_defaults_is_read_only():
    """Test J: mutating template_color_defaults raises (MappingProxyType)."""
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    with pytest.raises(TypeError):
        fmt.template_color_defaults["BG_PRIMARY"] = "#000000"


def test_format_template_color_defaults_non_hex_value_passes_through(tmp_path):
    """Test K: format_loader stays neutral on hex-validity.

    A bad value like `BG_PRIMARY: "red"` flows through unchanged — validation
    of hex shape is the prompt_builder layer's job (substitution time).
    Format loads cleanly so audit tooling can grep + flag at scan time.
    """
    bad = tmp_path / "BADHEX.md"
    bad.write_text(
        "---\n"
        "id: BADHEX\n"
        "template_version: 2.0\n"
        "name: Non-hex Default\n"
        "aspect_ratios:\n"
        "  \"4:5\": { pixels: \"1080x1350\", recommended: true }\n"
        "template_color_defaults:\n"
        "  BG_PRIMARY: red\n"
        "---\n"
        "\n"
        "# Badhex\n"
        "\n"
        "## Prompt Template Nano Banana Pro\n"
        "\n"
        "```nano-banana-template\n"
        "Create an ad for {PRODUCT_NAME} in {ASPECT_RATIO}.\n"
        "```\n",
        encoding="utf-8",
    )
    fmt = load_format("BADHEX", formats_dir=tmp_path)
    assert fmt.template_color_defaults["BG_PRIMARY"] == "red"
