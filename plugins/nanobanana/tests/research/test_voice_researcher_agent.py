"""Static checks for the voice-researcher subagent definition.

Plan 05-08 Task 2 — guards the contract between the Claude Code Task tool
dispatcher and the agent prompt body. We do NOT exercise the agent at runtime
here (that's Plan 09 + Phase 9 E2E); we lock structural invariants:

  * Frontmatter is valid YAML with name/description/tools.
  * Body cites the three Phase-5 script paths verbatim.
  * Body embeds the 10 self-validation checks + 10 anti-patterns.
  * Body embeds LGPD/dedup/cache_safe constraints.
  * Body has zero ANTHROPIC_API_KEY usage / anthropic SDK call site
    (D-023 plugin pivot — agent runs inside Claude Code's Task tool harness).
  * No real-looking API key strings committed.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

# plugins/nanobanana/tests/research/test_voice_researcher_agent.py → 4 parents up = repo root.
REPO_ROOT = Path(__file__).resolve().parents[4]
PLUGIN_ROOT = REPO_ROOT / "plugins" / "nanobanana"
AGENT_PATH = PLUGIN_ROOT / "skills" / "generate-ad" / "agents" / "voice-researcher.md"
SCRIPTS_DIR = PLUGIN_ROOT / "skills" / "generate-ad" / "scripts"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _read_agent() -> str:
    assert AGENT_PATH.exists(), f"agent file missing: {AGENT_PATH}"
    return AGENT_PATH.read_text(encoding="utf-8")


def _split_frontmatter(text: str) -> tuple[dict, str]:
    """Return (frontmatter_dict, body_text). Raises AssertionError if malformed."""
    assert text.startswith("---\n"), "missing leading frontmatter delimiter"
    end = text.find("\n---", 4)
    assert end != -1, "missing closing frontmatter delimiter"
    fm_raw = text[4:end]
    body = text[end + len("\n---"):].lstrip("\n")
    fm = yaml.safe_load(fm_raw)
    assert isinstance(fm, dict), f"frontmatter is not a dict: {type(fm)}"
    return fm, body


@pytest.fixture(scope="module")
def agent_text() -> str:
    return _read_agent()


@pytest.fixture(scope="module")
def agent_split(agent_text: str) -> tuple[dict, str]:
    return _split_frontmatter(agent_text)


# ---------------------------------------------------------------------------
# 1. File existence
# ---------------------------------------------------------------------------

def test_agent_file_exists() -> None:
    assert AGENT_PATH.is_file(), f"agent file not found at {AGENT_PATH}"
    # Plan must-have: min_lines 280.
    n_lines = len(AGENT_PATH.read_text(encoding="utf-8").splitlines())
    assert n_lines >= 280, f"agent body too short: {n_lines} < 280"


# ---------------------------------------------------------------------------
# 2. Frontmatter shape
# ---------------------------------------------------------------------------

def test_frontmatter_valid(agent_split) -> None:
    fm, _ = agent_split
    assert fm.get("name") == "voice-researcher", f"name != voice-researcher: {fm.get('name')!r}"

    desc = fm.get("description")
    assert isinstance(desc, str), "description must be a string"
    assert len(desc) >= 40, f"description too short ({len(desc)} chars)"

    tools = fm.get("tools")
    # Claude Code accepts either a YAML list or a comma-separated string.
    if isinstance(tools, str):
        tool_set = {t.strip() for t in tools.split(",") if t.strip()}
    elif isinstance(tools, list):
        tool_set = {str(t).strip() for t in tools}
    else:
        pytest.fail(f"tools must be list or comma-separated string, got {type(tools)}")

    # Per spec section 2.3 + agent-tools.json: at minimum these are required.
    required_tools = {"Bash", "Read", "Write", "Glob", "Grep", "WebSearch"}
    missing = required_tools - tool_set
    assert not missing, f"frontmatter tools missing required: {sorted(missing)}"


# ---------------------------------------------------------------------------
# 3. D-023 pivot: NO Anthropic SDK / API key references
# ---------------------------------------------------------------------------

def test_no_anthropic_api_key_usage(agent_split) -> None:
    """Agent must not reference Anthropic SDK call sites or assignment of
    ANTHROPIC_API_KEY. Negation phrases ('Não usa ANTHROPIC_API_KEY') are OK
    because they don't match assignment/call patterns.
    """
    _, body = agent_split

    # Assignment-style: ANTHROPIC_API_KEY = "..." or = '...'
    assert re.search(r"ANTHROPIC_API_KEY\s*=\s*['\"]", body) is None, \
        "agent body assigns ANTHROPIC_API_KEY"

    # SDK call sites.
    assert re.search(r"anthropic\.(?:messages\.create|Anthropic)\s*\(", body) is None, \
        "agent body calls anthropic.messages.create / anthropic.Anthropic"

    assert re.search(r"^\s*import\s+anthropic\b", body, re.MULTILINE) is None, \
        "agent body imports anthropic SDK"

    assert re.search(r"\bclient\.messages\.create\s*\(", body) is None, \
        "agent body calls client.messages.create"

    # tool_choice: {type: "tool", ...} — Anthropic API enforced-tool pattern.
    assert re.search(r"tool_choice\s*[:=]\s*\{?\s*['\"]?type['\"]?\s*:", body) is None, \
        "agent body uses Anthropic tool_choice forced-tool pattern"


# ---------------------------------------------------------------------------
# 4. Three exact script paths referenced (and exist where Phase 5 produced them)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "rel_path",
    [
        "scripts/research_voice.py",
        "scripts/classify_quotes.py",
        "scripts/validate_research_external.py",
    ],
)
def test_script_path_referenced(agent_split, rel_path: str) -> None:
    _, body = agent_split
    assert rel_path in body, f"agent body does not reference {rel_path!r}"


@pytest.mark.parametrize(
    "rel_path",
    [
        "scripts/research_voice.py",      # Plan 05-05
        "scripts/classify_quotes.py",     # Plan 05-06
    ],
)
def test_referenced_script_exists_on_disk(rel_path: str) -> None:
    """Plans 05-05 and 05-06 already produced these. Plan 05-07
    (validate_research_external.py) is a Wave-3 sibling; tested separately."""
    full = (PLUGIN_ROOT / "skills" / "generate-ad" / rel_path).resolve()
    assert full.is_file(), f"expected Phase-5 script missing: {full}"


def test_validate_research_external_referenced_even_if_pending() -> None:
    """The agent must reference validate_research_external.py because Plan 09
    will dispatch this agent at runtime. The script itself is built by sibling
    Plan 05-07 (Wave 3). If 05-07 has run, the file is present; if not, the
    reference still locks the contract."""
    _, body = _split_frontmatter(_read_agent())
    assert "scripts/validate_research_external.py" in body
    # Soft check: warn (not fail) if Plan 07 hasn't completed yet.
    full = (SCRIPTS_DIR / "validate_research_external.py").resolve()
    if not full.is_file():
        pytest.skip(
            "Plan 05-07 (validate_research_external.py) not yet executed — "
            "agent reference is contractual; script will appear when 05-07 lands."
        )


# ---------------------------------------------------------------------------
# 5. Self-validation checklist (10 items)
# ---------------------------------------------------------------------------

def test_self_validation_10_checks_listed(agent_split) -> None:
    _, body = agent_split
    # Look for an enumerated list of 10 items somewhere in the body. We
    # detect "self-validation" / "validation" header proximity by counting
    # numbered list items (1. through 10.) within a 4000-char window
    # starting at the self-validation section.
    section_start_match = re.search(
        r"##\s*7\.\s*[—-]?\s*Self-validation|Self-validation\s*\(10\s*checks", body, re.IGNORECASE
    )
    if section_start_match is None:
        # Fall back: just ensure 10 distinct numbered items exist somewhere.
        section = body
    else:
        section = body[section_start_match.start(): section_start_match.start() + 4000]

    # Match list items "N. " or "N) " at the start of a line for N=1..10.
    found = set()
    for m in re.finditer(r"^\s*(\d{1,2})[\.\)]\s+\S", section, re.MULTILINE):
        n = int(m.group(1))
        if 1 <= n <= 10:
            found.add(n)
    missing = set(range(1, 11)) - found
    assert not missing, f"self-validation list missing items: {sorted(missing)}"


# ---------------------------------------------------------------------------
# 6. Hard constraints (LGPD, PII, cache_safe, dedup ≥0.92)
# ---------------------------------------------------------------------------

def test_hard_constraints_lgpd_present(agent_split) -> None:
    _, body = agent_split
    assert "LGPD" in body, "agent body must mention LGPD"
    assert "PII" in body, "agent body must mention PII"
    assert "cache_safe" in body, "agent body must mention cache_safe"

    # Dedup threshold — accept either the symbol form or the prose form near "cosine".
    has_threshold_symbol = re.search(r"≥\s*0[.,]\s*92", body) is not None
    has_threshold_near_cosine = (
        re.search(r"cosine[^\n]{0,40}0[.,]\s*92", body, re.IGNORECASE) is not None
    )
    assert has_threshold_symbol or has_threshold_near_cosine, \
        "agent body must declare dedup cosine threshold ≥0.92"


# ---------------------------------------------------------------------------
# 7. Anti-patterns (≥10 numbered)
# ---------------------------------------------------------------------------

def test_anti_patterns_listed(agent_split) -> None:
    _, body = agent_split
    section_match = re.search(r"##\s*\d+\.\s*Anti-patterns?", body, re.IGNORECASE)
    assert section_match is not None, "agent body must have an Anti-patterns section"
    section = body[section_match.start(): section_match.start() + 3500]

    found = set()
    for m in re.finditer(r"^\s*(\d{1,2})[\.\)]\s+\*?\*?[A-ZÀ-Ý]", section, re.MULTILINE):
        n = int(m.group(1))
        if 1 <= n <= 20:
            found.add(n)
    assert len(found) >= 10, \
        f"anti-patterns must list ≥10 numbered items, found {sorted(found)}"


# ---------------------------------------------------------------------------
# 8. No committed API key strings
# ---------------------------------------------------------------------------

def test_no_real_secrets_committed(agent_split) -> None:
    _, body = agent_split
    # Pattern: ANY_TOKEN_KEY = base64-ish-blob ≥ 20 chars
    matches = re.findall(
        r"[A-Z][A-Z0-9_]{2,}_(?:KEY|TOKEN|SECRET)\s*=\s*['\"][A-Za-z0-9\-_]{20,}['\"]",
        body,
    )
    assert not matches, f"agent body appears to contain real secrets: {matches}"

    # Apify token format: apify_api_<32+ chars>
    apify_tokens = re.findall(r"apify_api_[A-Za-z0-9]{20,}", body)
    assert not apify_tokens, f"agent body has apify token literal: {apify_tokens}"

    # Generic Google/Gemini API key prefix (real ones start with AIza).
    google_keys = re.findall(r"AIza[0-9A-Za-z\-_]{30,}", body)
    assert not google_keys, f"agent body has Google API key literal: {google_keys}"
