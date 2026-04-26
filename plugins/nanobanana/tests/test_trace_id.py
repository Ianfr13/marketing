import pytest
from lib.trace_id import TraceID


def test_from_cell_normalizes_uppercase_and_underscore():
    t = TraceID.from_cell(
        campaign_slug="creatina-douravita",
        persona="P1",
        hook="curiosity_gap",
        framework="PAS",
        formato_familia="F1XX_price",
        funnel="BOFU",
        placement="ig_feed",
        unix_ts=1714058400,
    )
    assert str(t) == (
        "creatina-douravita-p1-curiosity-gap-pas-f1xx-price-bofu-ig-feed-1714058400"
    )


def test_from_cell_validates_components():
    with pytest.raises(Exception):
        TraceID.from_cell(
            campaign_slug="UPPER",          # invalid slug
            persona="p1", hook="h", framework="f",
            formato_familia="fa", funnel="bofu", placement="ig-feed",
            unix_ts=1,
        )


def test_short_returns_8_hex():
    t = TraceID.from_cell(
        campaign_slug="creatina-douravita",
        persona="p1", hook="h", framework="f",
        formato_familia="fa", funnel="bofu", placement="ig-feed",
        unix_ts=1714058400,
    )
    s = t.short()
    assert len(s) == 8
    assert all(c in "0123456789abcdef" for c in s)


def test_parse_roundtrip():
    raw = "creatina-douravita-p1-curiosity-gap-pas-f1xx-price-bofu-ig-feed-1714058400"
    t = TraceID.parse(raw)
    assert str(t) == raw
    assert t.unix_ts == 1714058400


def test_parse_rejects_uppercase():
    with pytest.raises(Exception):
        TraceID.parse("Creatina-X")


def test_parse_is_best_effort_for_dimensions_with_hyphens():
    # f1xx-price contains a hyphen — parse will incorrectly split it.
    raw = "creatina-douravita-p1-h-f-f1xx-price-bofu-ig-feed-1"
    t = TraceID.parse(raw)
    # placement='feed', funnel='ig-feed' (wrong), but str round-trips.
    # The point: never use TraceID.parse to re-derive cell dimensions; only str round-trips.
    assert str(t) == raw
