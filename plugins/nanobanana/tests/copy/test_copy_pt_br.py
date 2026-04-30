"""Tests for lib.copy_pt_br — PT-BR charset gate (C12 enforcement, Phase 6 Plan 02).

D6 caveat: PT-accented words (mágico, infalível, créatina) MUST NOT be flagged
as EN. Accent preservation is the regression guard for the heuristic.

Whitelist file: references/schemas/pt-br-exceptions.txt
  - one term per line (lowercase)
  - '#' starts a comment
  - blank lines ignored
  - maintained MANUALLY (no auto-update)

Public API exercised:
  - load_exceptions() -> frozenset[str]
  - detect_en_words(text: str) -> list[str]
  - EN_HINTS: tuple[str, ...]
  - EXCEPTIONS_PATH: pathlib.Path
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

SKILL_DIR = (
    Path(__file__).resolve().parent.parent.parent
    / "skills" / "generate-ad"
)
sys.path.insert(0, str(SKILL_DIR))

from lib.copy_pt_br import (  # noqa: E402
    EN_HINTS,
    EXCEPTIONS_PATH,
    detect_en_words,
    load_exceptions,
)


# ---------------- load_exceptions ---------------------------------------


def test_load_exceptions_returns_frozenset():
    result = load_exceptions()
    assert isinstance(result, frozenset)


def test_load_exceptions_lowercased():
    result = load_exceptions()
    assert "monohydrate" in result
    # File seed is lowercase; uppercase variant must NOT be present.
    assert "MONOHYDRATE" not in result


def test_load_exceptions_skips_comments_and_blanks(tmp_path, monkeypatch):
    """Loader must ignore '#' lines and blank lines."""
    fake_path = tmp_path / "fake-exceptions.txt"
    fake_path.write_text(
        "# top-level comment\n"
        "\n"
        "foo\n"
        "  # indented comment-ish but starts with whitespace+#\n"
        "\n"
        "BAR\n",
        encoding="utf-8",
    )
    # Patch EXCEPTIONS_PATH and clear lru_cache to force re-read
    import lib.copy_pt_br as mod
    monkeypatch.setattr(mod, "EXCEPTIONS_PATH", fake_path)
    mod.load_exceptions.cache_clear()
    try:
        result = mod.load_exceptions()
        assert "foo" in result
        assert "bar" in result  # lowercased
        # The "indented comment-ish" line starts with spaces then '#';
        # after strip() it begins with '#' so it must be skipped.
        assert "# indented comment-ish but starts with whitespace+#" not in result
        # Should be exactly the two real entries
        assert result == frozenset({"foo", "bar"})
    finally:
        mod.load_exceptions.cache_clear()


def test_load_exceptions_memoised():
    """lru_cache means consecutive calls return the SAME object (id eq)."""
    load_exceptions.cache_clear()
    a = load_exceptions()
    b = load_exceptions()
    assert id(a) == id(b)


def test_load_exceptions_seed_terms():
    """The shipped seed file must contain the canonical D6 whitelist."""
    load_exceptions.cache_clear()
    result = load_exceptions()
    expected_subset = {"monohydrate", "whey", "scoop", "creatine", "amino acid"}
    assert expected_subset <= result, (
        f"missing seed terms: {expected_subset - result}"
    )


def test_exceptions_path_points_to_schemas_dir():
    """Sanity: EXCEPTIONS_PATH resolves under references/schemas/."""
    assert EXCEPTIONS_PATH.name == "pt-br-exceptions.txt"
    assert EXCEPTIONS_PATH.parent.name == "schemas"
    assert EXCEPTIONS_PATH.parent.parent.name == "references"


# ---------------- detect_en_words ---------------------------------------


def test_detect_en_words_clean_pt():
    """A plain PT sentence with one accented word returns []."""
    assert detect_en_words("Energia de volta aos 55 sem mágica") == []


def test_detect_en_words_finds_en():
    """Clear EN markers ('the','best','amazing','results') flagged.

    'whey' and 'nutrition' are whitelisted → must NOT be flagged.
    Order in the returned list must match input order.
    """
    text = "the best whey nutrition for amazing results"
    flagged = detect_en_words(text)
    assert "the" in flagged
    assert "best" in flagged
    assert "amazing" in flagged
    assert "results" in flagged
    assert "whey" not in flagged
    assert "nutrition" not in flagged


def test_detect_en_words_ignores_short_tokens():
    """Tokens of length ≤2 (de/a/o/um — well, 'um' is 2 chars too) ignored."""
    # All tokens are ≤2 chars: 'um','a','o','de' — none should be flagged.
    assert detect_en_words("um a o de") == []


def test_detect_en_words_preserves_accents():
    """Critical regression guard: PT-accented tokens MUST NOT be flagged."""
    assert detect_en_words("infalível mágico créatina") == []


def test_detect_en_words_rejects_non_string():
    """Type guard: non-str input raises TypeError."""
    with pytest.raises(TypeError):
        detect_en_words(123)  # type: ignore[arg-type]


def test_en_hints_is_tuple_of_str():
    """EN_HINTS is the canonical small constant set of EN markers."""
    assert isinstance(EN_HINTS, tuple)
    assert all(isinstance(t, str) for t in EN_HINTS)
    # Sanity: must include the markers used in the plan tests.
    for marker in ("the", "best", "amazing", "results"):
        assert marker in EN_HINTS, f"EN_HINTS missing required marker: {marker!r}"
