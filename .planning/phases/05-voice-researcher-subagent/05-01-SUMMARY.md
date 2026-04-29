---
phase: 05-voice-researcher-subagent
plan: 01
status: complete
completed: 2026-04-29
requirements:
  - REQ-research-agent
  - REQ-secrets-management
tags: [pii, lgpd, secrets, infisical]
key_files:
  created:
    - plugins/nanobanana/skills/generate-ad/lib/pii_filter.py
    - plugins/nanobanana/skills/generate-ad/lib/api_secrets.py
    - plugins/nanobanana/skills/generate-ad/.env.example
    - plugins/nanobanana/tests/research/test_pii_filter.py
    - plugins/nanobanana/tests/research/test_secrets.py
  modified: []
commits:
  - 09f8bb5: feat(05-01) lib/pii_filter for LGPD PII detection
  - d77fd54: feat(05-01) lib/api_secrets + .env.example for secrets-management
test_count_delta: +22
---

# Phase 5 Plan 01: PII filter + secrets management — Summary

Two helper libraries that gate every other Phase 5 module: PII detection (LGPD per CON-lgpd, D5-10/D5-11/D5-12) and external-secret validation (REQ-secrets-management, D5-17/D5-18). Pure-Python, dependency-free, unblock Plans 02-09.

## Tasks completed

### Task 1: lib/pii_filter.py — LGPD PII detection (D5-10/D5-11)

- 4 compiled regex (CPF, email, BR phone, RG) at module load — one-shot per D5-10.
- `contains_pii(text)` searches across all four patterns; returns True on any match.
- `scrub_quotes(quotes) -> (kept, removed_count)` drops entire quotes on PII match (D5-11 — no partial strip).
- Word-boundary anchoring (`\b`) on numeric patterns prevents false positives on plain numeric noise ("9h", "1500" do not trip the phone regex).
- Defensive: `scrub_quotes` raises `ValueError` if a quote dict lacks the `texto` key.

### Task 2: lib/api_secrets.py + .env.example — REQ-secrets-management (D5-17/D5-18/D5-12)

- `require_env(name)` reads `os.environ`; missing or empty value raises `MissingSecretError` with actionable message pointing at the Infisical SessionStart hook.
- `MissingSecretError` subclasses `FoundationError` (consistent error hierarchy).
- `hash_username(channel, raw)` returns `sha256(f"{channel}:{raw}")[:8]` — channel-salted to prevent cross-channel correlation in research_global per D5-12.
- `.env.example` lists `APIFY_TOKEN`, `GEMINI_KEY`, `WAVESPEED_KEY` with placeholder values (`apify_api_xxxx…`, `AIzaSy_xxxx…`, `ws_xxxx…`); no real secrets committed.

## PII regex chosen (D5-10 baseline + word-boundary tightening)

| Category | Pattern |
|----------|---------|
| CPF      | `\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b` |
| Email    | `[\w._-]+@[\w.-]+\.\w{2,}` |
| Phone BR | `\b\(?\d{2}\)?\s?9?\d{4}-?\d{4}\b` |
| RG       | `\b\d{1,2}\.\d{3}\.\d{3}-?[\dXx]\b` |

Word boundaries added to numeric patterns vs. raw spec patterns — explicit guard against matches that span unrelated digits ("às 9h da manhã" stays clean).

## Hash-salt strategy (D5-12)

`sha256(f"{channel}:{raw_username}").hexdigest()[:8]`

- Channel prefix is the salt — same nick on Reddit vs. YouTube produces different hashes (cross-channel correlation prevention).
- 8 hex chars = 32-bit collision space; acceptable per D5-12 because research_global is per-niche and local (not cross-tenant).
- Deterministic: same input always returns same output (cache keys reproducible).

## MissingSecretError exception hierarchy

```
Exception
└── FoundationError              (lib/errors.py — base for all Foundation typed errors)
    └── MissingSecretError       (lib/api_secrets.py — actionable Infisical-pointer msg)
```

Mirrors the established pattern (LockTimeout, BudgetExceeded, etc.).

## Test count delta

| File | Tests added |
|------|-------------|
| test_pii_filter.py | 15 |
| test_secrets.py | 7 |
| **Total** | **+22** |

Test names:

- test_pii_filter.py: `contains_pii_formatted_cpf`, `..._unformatted_cpf`, `..._email`, `..._phone_with_parens`, `..._phone_without_parens`, `..._rg_with_x`, `..._clean_text`, `..._does_not_match_plain_time`, `..._short_number_not_phone`, `scrub_quotes_drops_entire_quote_with_pii`, `..._empty_input`, `..._all_clean`, `..._all_dirty`, `..._raises_on_missing_texto_key`, `pii_patterns_dict_shape`.
- test_secrets.py: `require_env_returns_value_when_present`, `require_env_raises_missing_secret_when_absent`, `require_env_treats_empty_string_as_missing`, `missing_secret_error_subclasses_foundation_error`, `hash_username_returns_8_char_hex`, `hash_username_is_deterministic`, `hash_username_channel_salted`.

Full suite before plan: 213 passing. After plan: 260 passing. (Delta of +47 includes 22 from this plan plus 25 from a previously-untracked Plan 05-02 RED-phase test file `test_research_sources.py` whose implementation was also already on disk; not touched by this plan.)

## Deviations from plan

### Rule 1 — Bug: module renamed lib.secrets → lib.api_secrets

- **Found during:** Task 2, full-suite verification.
- **Issue:** Naming the module `lib/secrets.py` shadows Python's stdlib `secrets`. `lib/pipeline_state.py` does `import secrets` (stdlib). When `pipeline_state.py` runs as a CLI subprocess (`python lib/pipeline_state.py …`), Python auto-prepends the script's directory to `sys.path[0]`, so the local `lib/secrets.py` resolves first. This broke 5 `test_pipeline_state_cli` tests with `ImportError: attempted relative import with no known parent package` (the local `lib/secrets.py` tried `from .errors import …` from a non-package context).
- **Fix:** Renamed the module to `lib/api_secrets.py`. The new name is explicit ("api secrets") and avoids the stdlib collision permanently. Documented the rationale in the module docstring so future readers do not "fix" the name back.
- **Files modified:** `lib/api_secrets.py` (renamed from `lib/secrets.py`); `tests/research/test_secrets.py` (import path updated).
- **Commit:** d77fd54
- **Public API impact:** Plans 02-09 that import from `lib.secrets` per the original D5-17 plan must instead import from `lib.api_secrets`. The exported names (`require_env`, `hash_username`, `MissingSecretError`) are unchanged.

No other deviations. Authentication gates: none.

## Verification (per plan §verification)

- `pytest plugins/nanobanana/tests/research/ -x -q` → 49 passed.
- `python -c "from lib.pii_filter import contains_pii, scrub_quotes, PII_PATTERNS"` from skill root → OK.
- `python -c "from lib.api_secrets import require_env, hash_username, MissingSecretError"` from skill root → OK.
- Full suite `pytest plugins/nanobanana/tests/ -q` → 260 passed (no warnings; `filterwarnings=error` honored).
- `.env.example` contains `APIFY_TOKEN`, `GEMINI_KEY`, `WAVESPEED_KEY` with placeholder shape (no real secrets); `grep -rE "(APIFY_TOKEN|GEMINI_KEY)\s*=\s*[a-zA-Z0-9]{20,}" --include='*.py' plugins/nanobanana/` → 0 matches.

## Self-Check: PASSED

- File `plugins/nanobanana/skills/generate-ad/lib/pii_filter.py`: FOUND
- File `plugins/nanobanana/skills/generate-ad/lib/api_secrets.py`: FOUND
- File `plugins/nanobanana/skills/generate-ad/.env.example`: FOUND
- File `plugins/nanobanana/tests/research/test_pii_filter.py`: FOUND
- File `plugins/nanobanana/tests/research/test_secrets.py`: FOUND
- Commit `09f8bb5` (Task 1): FOUND
- Commit `d77fd54` (Task 2): FOUND
