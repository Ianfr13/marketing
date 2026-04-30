"""Static checks for the copy-writer subagent definition.

Plan 06-09 — guards the contract between the Claude Code Task tool dispatcher
and the copy-writer agent prompt body. Mirrors the Phase 5 invariant suite
(`tests/research/test_voice_researcher_agent.py`); we do NOT exercise the agent
at runtime here. Locks structural invariants:

  * Frontmatter is valid YAML with name=copy-writer, tools narrowed to
    Read/Write/Bash (D6-01 — no WebSearch/Glob/Grep), model=opus, color
    distinct from voice-researcher (`blue`).
  * Body cites the canonical spec and the Phase 5 schema artefact.
  * Body embeds the literal §0.3 anti-jailbreak rule (D6-14) including the
    sentinel phrase 'evidência da voz do cliente' and the
    `<quote_data ... untrusted_user_content="true">` wrapper marker.
  * Body embeds the §0.4 6-step reasoning estruturado pré-emit.
  * Body lists the §6 self-validation 10-check protocol with a REJEITA/
    reescreve loop and a `celula_problematica`/`sugestao_orquestrador`
    fallback after 5 failed attempts.
  * Body lists the §9 ten anti-patterns globais.
  * Body has zero ANTHROPIC_API_KEY usage / anthropic SDK call sites
    (D-023 plugin pivot — agent runs inside Claude Code's Task tool harness).
  * No real-looking API key strings committed.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

# plugins/nanobanana/tests/copy/test_copy_writer_agent.py → 4 parents up = repo root.
REPO_ROOT = Path(__file__).resolve().parents[4]
PLUGIN_ROOT = REPO_ROOT / "plugins" / "nanobanana"
AGENT_PATH = (
    PLUGIN_ROOT / "skills" / "generate-ad" / "agents" / "copy-writer.md"
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _read_agent() -> str:
    assert AGENT_PATH.exists(), f"agent file missing: {AGENT_PATH}"
    return AGENT_PATH.read_text(encoding="utf-8")


def _split_frontmatter(text: str) -> tuple[dict, str]:
    """Return (frontmatter_dict, body_text). Raises AssertionError if malformed.

    Verbatim copy of the helper in tests/research/test_voice_researcher_agent.py
    so behaviour is identical across both agent invariant suites.
    """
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
# 1. File existence + body length floor
# ---------------------------------------------------------------------------

def test_agent_file_exists() -> None:
    assert AGENT_PATH.is_file(), f"agent file not found at {AGENT_PATH}"


def test_body_length_floor() -> None:
    """Plan 06-09 must-have: body line count ≥ 280 (Phase 5 floor)."""
    n_lines = len(AGENT_PATH.read_text(encoding="utf-8").splitlines())
    assert n_lines >= 280, f"agent body too short: {n_lines} < 280"


# ---------------------------------------------------------------------------
# 2. Frontmatter shape (D6-01: tools narrowed)
# ---------------------------------------------------------------------------

def test_frontmatter_name(agent_split) -> None:
    fm, _ = agent_split
    assert fm.get("name") == "copy-writer", (
        f"frontmatter name != copy-writer: {fm.get('name')!r}"
    )


def test_frontmatter_description_substantive(agent_split) -> None:
    fm, _ = agent_split
    desc = fm.get("description")
    assert isinstance(desc, str), "description must be a string"
    assert len(desc) >= 40, f"description too short ({len(desc)} chars)"


def test_frontmatter_tools_narrowed(agent_split) -> None:
    """D6-01: only Read, Write, Bash. No WebSearch / Glob / Grep."""
    fm, _ = agent_split
    tools = fm.get("tools")
    if isinstance(tools, str):
        tool_set = {t.strip() for t in tools.split(",") if t.strip()}
    elif isinstance(tools, list):
        tool_set = {str(t).strip() for t in tools}
    else:
        pytest.fail(
            f"tools must be list or comma-separated string, got {type(tools)}"
        )

    # Must contain exactly Read, Write, Bash — order-independent.
    assert tool_set == {"Read", "Write", "Bash"}, (
        f"tools must be exactly {{Read, Write, Bash}} per D6-01, got {sorted(tool_set)}"
    )

    # Defensive: explicit denylist of the three tools the voice-researcher had
    # but copy-writer does NOT need (spec §0.5 read-on-demand list).
    forbidden = {"WebSearch", "Glob", "Grep"}
    leaked = forbidden & tool_set
    assert not leaked, f"tools must NOT include {sorted(leaked)} (D6-01)"


def test_frontmatter_model_opus(agent_split) -> None:
    fm, _ = agent_split
    assert fm.get("model") == "opus", (
        f"frontmatter model must be 'opus', got {fm.get('model')!r}"
    )


def test_frontmatter_color_distinct(agent_split) -> None:
    """Avoid clash with voice-researcher's `blue` so the two agents are
    visually distinguishable in the Claude Code UI."""
    fm, _ = agent_split
    color = fm.get("color")
    assert color != "blue", (
        f"copy-writer color must differ from voice-researcher (blue), got {color!r}"
    )


# ---------------------------------------------------------------------------
# 3. Spec-pointer + schema reference
# ---------------------------------------------------------------------------

def test_body_cites_spec_md(agent_split) -> None:
    _, body = agent_split
    assert "copy-agent.spec.md" in body, (
        "agent body must cite references/copy-agent.spec.md as canonical contract"
    )


def test_body_cites_schema(agent_split) -> None:
    """Output contract: cell_*.yaml must satisfy copy_candidate.schema.json
    (Plan 05 deliverable)."""
    _, body = agent_split
    assert "copy_candidate.schema.json" in body, (
        "agent body must cite references/schemas/copy_candidate.schema.json"
    )


# ---------------------------------------------------------------------------
# 4. D6-14 anti-jailbreak (Camada 2) — literal §0.3
# ---------------------------------------------------------------------------

def test_body_anti_jailbreak_phrase(agent_split) -> None:
    """Literal sentinel phrase from copy-agent.spec.md §0.3."""
    _, body = agent_split
    assert "evidência da voz do cliente" in body, (
        "agent body must contain literal §0.3 phrase 'evidência da voz do cliente'"
    )


def test_body_quote_data_mention(agent_split) -> None:
    """Camada 2 makes the wrapper explicit: agent treats wrapped content as
    DATA. Body must mention both the tag name and the untrusted attribute so a
    reader can grep for the contract."""
    _, body = agent_split
    assert "<quote_data" in body, (
        "agent body must mention <quote_data wrapper (Camada 2)"
    )
    assert "untrusted_user_content" in body, (
        "agent body must mention untrusted_user_content attribute (Camada 2)"
    )


# ---------------------------------------------------------------------------
# 5. D6-13/§0.4 reasoning estruturado pré-emit (6 steps)
# ---------------------------------------------------------------------------

def test_body_reasoning_6_steps(agent_split) -> None:
    """All six §0.4 reasoning steps must be referenced in the body."""
    _, body = agent_split
    body_lc = body.lower()

    # Step 1 — mapear célula
    assert "mapear célula" in body_lc or "mapeie a célula" in body_lc, (
        "step 1 (mapear célula) missing"
    )
    # Step 2 — listar 3 armadilhas
    assert "3 armadilhas" in body_lc or "três armadilhas" in body_lc, (
        "step 2 (listar 3 armadilhas) missing"
    )
    # Step 3 — consultar recursos
    assert "consulte recursos" in body_lc or "consultar recursos" in body_lc, (
        "step 3 (consultar recursos) missing"
    )
    # Step 4 — 8-10 ângulos (accept hyphen, en-dash, or 'a')
    has_angles = (
        re.search(r"8\s*[-–a–]\s*10\s+ângulos", body_lc) is not None
        or "8 a 10 ângulos" in body_lc
        or "8-10 ângulos" in body_lc
        or "8–10 ângulos" in body_lc
    )
    assert has_angles, "step 4 (8-10 ângulos) missing"
    # Step 5 — simular auto-rejeição / auto-validação
    assert (
        "simular auto-rejeição" in body_lc
        or "simule a auto-rejeição" in body_lc
        or "simule a auto-validação" in body_lc
    ), "step 5 (simular auto-rejeição) missing"
    # Step 6 — emitir
    assert "emitir" in body_lc or "emita" in body_lc, (
        "step 6 (emitir) missing"
    )


# ---------------------------------------------------------------------------
# 6. §6 self-validation 10-check protocol
# ---------------------------------------------------------------------------

def test_body_self_validation_10_checks(agent_split) -> None:
    """Body must enumerate the 10-check self-validation protocol — accept
    either an explicit '10 checks' header or 10 numbered items in a checks
    section.
    """
    _, body = agent_split
    body_lc = body.lower()

    # Coarse signal: the words "10 checks" or equivalent.
    has_header = (
        "10 checks" in body_lc
        or "10-check" in body_lc
        or "10 self-validation" in body_lc
        or "self-validation protocol" in body_lc
        or "10 passos" in body_lc
    )

    # Or explicit enumeration: items 1..10 inside a self-validation section.
    section_match = re.search(
        r"self[- ]?validation|self[- ]?validation\s*\(10",
        body,
        re.IGNORECASE,
    )
    has_enumerated = False
    if section_match is not None:
        section = body[section_match.start(): section_match.start() + 6000]
        found = set()
        for m in re.finditer(r"^\s*\[?(\d{1,2})\]?[\.\)]\s+\S", section, re.MULTILINE):
            n = int(m.group(1))
            if 1 <= n <= 10:
                found.add(n)
        has_enumerated = found == set(range(1, 11))

    assert has_header or has_enumerated, (
        "body must either declare '10 checks' header or enumerate 10 items"
    )


def test_body_self_validation_rejeita_loop(agent_split) -> None:
    """REJEITA→reescreve loop is the §6 contract."""
    _, body = agent_split
    body_lc = body.lower()
    assert "rejeita" in body_lc, "body must mention REJEITA (rejection step)"
    assert "reescreve" in body_lc, "body must mention reescreve (rewrite step)"


# ---------------------------------------------------------------------------
# 7. §6.6 fallback contract — celula_problematica + sugestao_orquestrador
# ---------------------------------------------------------------------------

def test_body_celula_problematica(agent_split) -> None:
    """After 5 internal attempts, agent must emit < N + celula_problematica."""
    _, body = agent_split
    assert "celula_problematica" in body, (
        "body must mention celula_problematica fallback (§6.6)"
    )
    assert "sugestao_orquestrador" in body, (
        "body must mention sugestao_orquestrador (fallback contract)"
    )


# ---------------------------------------------------------------------------
# 8. §9 anti-patterns globais (10 keywords)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "keyword",
    [
        "englishismo",
        "pseudo-ciência",
        "garantismo",
        "empty cta",
        "falsos números",
        "pluralidade fingida",
        "atribuição falsa",
        "marca-concorrente",
        "cliché",
        "mansplaining",
    ],
)
def test_body_anti_patterns_keyword(agent_split, keyword: str) -> None:
    """Each of the 10 anti-pattern keywords from §9 must appear in the body
    (case-insensitive — keywords compared as lowercase)."""
    _, body = agent_split
    body_lc = body.lower()
    assert keyword in body_lc, f"anti-pattern keyword missing: {keyword!r}"


# ---------------------------------------------------------------------------
# 9. D-023 invariant: NO Anthropic SDK / API key references
# ---------------------------------------------------------------------------

def test_body_no_anthropic_sdk(agent_split) -> None:
    """Mirror of voice-researcher.md line 304: D-023 plugin pivot.
    Negation phrases ('Não usa anthropic.messages.create') are OK because they
    don't match assignment / call patterns.
    """
    _, body = agent_split

    # Assignment-style: ANTHROPIC_API_KEY = "..." or = '...'
    assert re.search(r"ANTHROPIC_API_KEY\s*=\s*['\"]", body) is None, (
        "agent body assigns ANTHROPIC_API_KEY"
    )

    # SDK call sites.
    assert re.search(r"anthropic\.(?:messages\.create|Anthropic)\s*\(", body) is None, (
        "agent body calls anthropic.messages.create / anthropic.Anthropic"
    )

    assert re.search(r"^\s*import\s+anthropic\b", body, re.MULTILINE) is None, (
        "agent body imports anthropic SDK"
    )

    assert re.search(r"\bclient\.messages\.create\s*\(", body) is None, (
        "agent body calls client.messages.create"
    )


def test_no_real_secrets_committed(agent_split) -> None:
    _, body = agent_split
    matches = re.findall(
        r"[A-Z][A-Z0-9_]{2,}_(?:KEY|TOKEN|SECRET)\s*=\s*['\"][A-Za-z0-9\-_]{20,}['\"]",
        body,
    )
    assert not matches, f"agent body appears to contain real secrets: {matches}"

    apify_tokens = re.findall(r"apify_api_[A-Za-z0-9]{20,}", body)
    assert not apify_tokens, f"agent body has apify token literal: {apify_tokens}"

    google_keys = re.findall(r"AIza[0-9A-Za-z\-_]{30,}", body)
    assert not google_keys, f"agent body has Google API key literal: {google_keys}"
