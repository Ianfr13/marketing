"""External-API secret validation + LGPD username hashing.

NOTE on naming: this module is `api_secrets` (not `secrets`) to avoid
shadowing Python's stdlib `secrets` module. `lib.pipeline_state` imports
stdlib `secrets`, and when it runs as a CLI script its own dir (`lib/`)
lands on sys.path first — a `lib/secrets.py` would silently override the
stdlib. The deviation from the plan name is a Rule 1 fix (correctness over
plan literal).

Per D5-17/D5-18:
  - Secrets (APIFY_TOKEN, GEMINI_KEY, WAVESPEED_KEY) live in Infisical and are
    auto-exported to os.environ by the SessionStart hook (see ~/.claude/CLAUDE.md).
  - Scripts read os.environ directly via require_env(); a missing variable raises
    MissingSecretError with an actionable message pointing at Infisical.
  - No real .env file is committed; only .env.example as a template.

Per D5-12:
  - LGPD requires that usernames in research_global never expose the raw nick.
  - hash_username() returns sha256(channel + ":" + raw)[:8] — channel-salted so
    the same nickname on Reddit vs. YouTube produces different hashes,
    preventing cross-channel correlation.
"""
from __future__ import annotations

import hashlib
import os

from .errors import FoundationError


class MissingSecretError(FoundationError):
    """Raised when a required external-API secret is not present in os.environ.

    Carries an actionable message pointing the operator at the Infisical
    SessionStart hook (D5-17).
    """


def require_env(name: str) -> str:
    """Return os.environ[name] or raise MissingSecretError.

    Empty string is treated as missing — an unset-but-present env var carries
    the same risk surface as a fully missing one.

    Args:
        name: Environment variable name (e.g. "APIFY_TOKEN").

    Returns:
        The non-empty string value.

    Raises:
        MissingSecretError: if the variable is unset OR set to an empty string.
    """
    val = os.environ.get(name)
    if not val:
        raise MissingSecretError(
            f"{name} missing — check Infisical SessionStart hook "
            f"(global project, env=dev). See "
            f"plugins/nanobanana/skills/generate-ad/.env.example for the "
            f"required variables."
        )
    return val


def hash_username(channel: str, raw_username: str) -> str:
    """Return an 8-char hex SHA-256 of `channel:raw_username` (D5-12).

    The channel prefix acts as a salt: the same nickname appearing on Reddit
    and YouTube must NOT collide, preventing cross-channel correlation in
    research_global.

    Args:
        channel: Source channel slug (e.g. "reddit", "youtube", "tiktok").
        raw_username: The raw nickname/handle as it appears on the source.

    Returns:
        Lowercase hex string, exactly 8 characters.
    """
    h = hashlib.sha256(f"{channel}:{raw_username}".encode("utf-8")).hexdigest()
    return h[:8]
