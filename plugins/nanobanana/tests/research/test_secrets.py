"""Tests for lib.secrets — env-var validation + LGPD username hashing.

Per D5-17: missing env var → FoundationError subclass with actionable message
                pointing at Infisical SessionStart hook.
Per D5-12: hash_username uses sha256[:8], channel-salted to prevent
                cross-channel correlation of the same nickname.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

SKILLS = Path(__file__).resolve().parent.parent.parent / "skills" / "generate-ad"
sys.path.insert(0, str(SKILLS))

from lib.errors import FoundationError  # noqa: E402
from lib.api_secrets import MissingSecretError, hash_username, require_env  # noqa: E402


# ---------------- require_env ----------------


def test_require_env_returns_value_when_present(monkeypatch):
    monkeypatch.setenv("APIFY_TOKEN", "abc")
    assert require_env("APIFY_TOKEN") == "abc"


def test_require_env_raises_missing_secret_when_absent(monkeypatch):
    monkeypatch.delenv("APIFY_TOKEN", raising=False)
    with pytest.raises(MissingSecretError) as exc_info:
        require_env("APIFY_TOKEN")
    msg = str(exc_info.value)
    assert "APIFY_TOKEN" in msg
    assert "Infisical SessionStart" in msg


def test_require_env_treats_empty_string_as_missing(monkeypatch):
    # Empty string is the same risk surface as unset — must not silently pass.
    monkeypatch.setenv("APIFY_TOKEN", "")
    with pytest.raises(MissingSecretError):
        require_env("APIFY_TOKEN")


def test_missing_secret_error_subclasses_foundation_error():
    assert issubclass(MissingSecretError, FoundationError)


# ---------------- hash_username ----------------


def test_hash_username_returns_8_char_hex():
    result = hash_username("reddit", "user_jdoe_42")
    assert len(result) == 8
    assert all(c in "0123456789abcdef" for c in result), f"non-hex char in {result!r}"


def test_hash_username_is_deterministic():
    a = hash_username("reddit", "user_jdoe_42")
    b = hash_username("reddit", "user_jdoe_42")
    assert a == b


def test_hash_username_channel_salted():
    # Same raw nickname across two channels MUST produce different hashes
    # (D5-12: prevents cross-channel correlation).
    reddit_hash = hash_username("reddit", "X")
    youtube_hash = hash_username("youtube", "X")
    assert reddit_hash != youtube_hash
