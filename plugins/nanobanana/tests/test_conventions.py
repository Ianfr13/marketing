import pytest
from lib.conventions import (
    CAMPAIGN_SLUG_RE,
    CELL_ID_RE,
    COPY_ID_RE,
    DESIGN_ID_RE,
    CRIATIVO_ID_RE,
    TRACE_ID_RE,
    PIPELINE_VERSION_RE,
    assert_valid_slug,
    assert_valid_cell_id,
    assert_valid_relative_path,
)
from lib.errors import ConventionViolation


@pytest.mark.parametrize("slug", [
    "creatina-douravita",
    "abc123",
    "douravita-2026-launch",
])
def test_slug_accepts(slug):
    assert_valid_slug(slug)


@pytest.mark.parametrize("slug", [
    "",
    "ab",                      # too short
    "-creatina",               # leading hyphen
    "creatina-",               # trailing hyphen
    "creatina_douravita",      # underscore
    "Creatina",                # uppercase
    "x" * 51,                  # too long
])
def test_slug_rejects(slug):
    with pytest.raises(ConventionViolation):
        assert_valid_slug(slug)


def test_cell_id_accepts():
    cid = "p1_curiosity-gap_pas_f1xx-price_bofu_ig-feed"
    assert_valid_cell_id(cid)


@pytest.mark.parametrize("cid", [
    "p1_curiosity-gap_pas_f1xx-price_bofu",            # 5 dimensions, need 6
    "p1_curiosity-gap_pas_f1xx-price_bofu_ig-feed_x",  # 7 dimensions
    "P1_curiosity_pas_f1_bofu_ig",                     # uppercase
    "p1_curiosity_pas_f1_bofu_ig_",                    # trailing _
])
def test_cell_id_rejects(cid):
    with pytest.raises(ConventionViolation):
        assert_valid_cell_id(cid)


@pytest.mark.parametrize("path", [
    "copy_bank/cell_x.yaml",
    "prompts/abc12345-F121-v1.txt",
    "output/abc12345-F121-v1.png",
])
def test_relative_path_accepts(path):
    assert_valid_relative_path(path)


@pytest.mark.parametrize("path", [
    "/abs/path",
    "~/home",
    "../escape",
    "x/../y",
    "x\x00y",         # NUL byte
    "",
])
def test_relative_path_rejects(path):
    with pytest.raises(ConventionViolation):
        assert_valid_relative_path(path)


def test_trace_id_regex():
    assert TRACE_ID_RE.fullmatch("creatina-douravita-p1-curiosity-gap-pas-f1xx-price-bofu-ig-feed-1714058400")
    assert not TRACE_ID_RE.fullmatch("Creatina-X")
    assert not TRACE_ID_RE.fullmatch("a_b")  # underscore
