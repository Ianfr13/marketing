"""
Etapa 0.5 — Persona brief expansion (opt-in via ``--persona "<descrição>"``).

Quando o usuário passa ``--persona "<texto livre>"`` na CLI, este módulo
expande a descrição em um bloco ``personagem`` completo via LLM, antes da
Etapa 3 (character keyframe). Sem ``--persona``, a etapa não roda e o
bloco ``personagem`` do briefing fica intocado.

Filosofia: o usuário descreve em linguagem natural só o que importa
(``"mulher 70, brasileira, em cozinha, tatuagem no pescoço"``) e a LLM
gera todo o resto respeitando constraints fixos (modesty, beauty floor,
registro Douravita longevidade). Sem catálogo, sem N, sem pool — descrição
direta → persona pronta pra render.

Estratégia:

1. ``persona_brief`` (string livre PT-BR ou EN) entra do CLI.
2. LLM recebe o brief + constraints rígidos e retorna JSON com
   ``age``, ``ethnicity``, ``hair``, ``outfit``, ``distinctive_features``,
   ``vibe``. Reusa ``_call_llm`` do monologue.py (OpenRouter Sonnet 4.6 →
   fallback codex CLI).
3. Bloco gerado SOBRESCREVE ``briefing.personagem`` por completo. O
   ``personagem`` original do briefing vira o exemplo/template a respeitar
   só nos casos onde o brief é silencioso (vibe, beauty floor).
4. Snapshot ``state.briefing.personagem._persona_brief`` rastreia o brief
   original pra auditoria.

Em ``MOCK_MODE=true`` pula LLM e gera persona deterministica do brief:
extrai age via regex, ethnicity por keyword, e usa o próprio brief como
``distinctive_features``. Suficiente pra validar o wiring sem queimar LLM.
"""

from __future__ import annotations

import json
import logging
import os
import re
from typing import Any

from .monologue import _call_llm, MonologueLLMError

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Constraints fixos da skill — TODA persona Douravita respeita esses limites,
# independente do brief do usuário. LLM recebe via system prompt.
# ---------------------------------------------------------------------------

_BRAND_CONSTRAINTS: str = (
    "Brand context: Douravita is a Brazilian longevity supplement brand "
    "targeting women aged 55-75 (target avatar). Personas must be:\n"
    "- Naturally beautiful, vibrant, warm — NEVER stock-photo grandma or "
    "  frail elderly stereotype.\n"
    "- Modestly dressed: closed crewneck or button collar, sleeves at least "
    "  to the elbow, no cleavage, no logos, no tight-fitting clothing.\n"
    "- Beauty floor: healthy vibrant skin, bright clear eyes, soft natural "
    "  makeup, well-groomed hair.\n"
    "- Age range: realistic for 18-99, but if the brief doesn't specify, "
    "  default to 55-75 (brand target).\n"
    "- Ethnicity: respect the brief; if silent, default to a Brazilian "
    "  ethnicity (broad — Brazilian, light brown / Brazilian, fair / "
    "  Brazilian-Japanese / Brazilian, dark brown — pick what fits the vibe)."
)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


class PersonaBriefError(RuntimeError):
    """Falha ao expandir persona brief — LLM ou parse."""


def apply_persona_brief(
    briefing: dict[str, Any],
    persona_brief: str,
    *,
    mock_mode: bool = False,
) -> dict[str, Any]:
    """Expande ``persona_brief`` em bloco ``personagem`` completo via LLM.

    Args:
        briefing: dict completo do briefing.yaml. O bloco ``personagem``
            será substituído (mutação in-place).
        persona_brief: descrição livre em PT-BR ou EN. Ex: "mulher 70,
            brasileira, em cozinha, tatuagem no pescoço". Pode incluir
            qualquer detalhe — LLM extrai e completa o resto.
        mock_mode: pula LLM, gera persona com extração regex + brief
            literal em distinctive_features.

    Returns:
        O mesmo ``briefing`` dict, com ``personagem`` substituído. Inclui
        ``personagem._persona_brief = persona_brief`` pra auditoria.

    Raises:
        PersonaBriefError: LLM falhou ou retorno inválido.
        ValueError: brief vazio.
    """
    brief = (persona_brief or "").strip()
    if not brief:
        raise ValueError("persona_brief vazio — passe uma descrição não-vazia")

    if mock_mode:
        generated = _mock_expand_brief(brief)
        logger.info(
            "[ 0.5/9 ] persona_brief (MOCK): brief=%r → age=%s ethnicity=%s",
            brief[:80], generated["age"], generated["ethnicity"],
        )
    else:
        try:
            generated = _llm_expand_brief(brief)
        except (MonologueLLMError, Exception) as exc:
            raise PersonaBriefError(
                f"LLM falhou ao expandir persona brief {brief!r}: {exc}"
            ) from exc
        logger.info(
            "[ 0.5/9 ] persona_brief: brief=%r → age=%s ethnicity=%s outfit=%s",
            brief[:80], generated.get("age"), generated.get("ethnicity"),
            generated.get("outfit", "")[:50],
        )

    # Sanitize/validate before overwriting.
    sanitized = _sanitize_persona(generated, brief)
    briefing["personagem"] = sanitized
    return briefing


# ---------------------------------------------------------------------------
# LLM expansion
# ---------------------------------------------------------------------------


_SYSTEM_PROMPT: str = (
    "You are a casting director for Brazilian wellness/longevity ads. "
    "Given a freeform description (in Portuguese or English) of a person, "
    "produce a complete persona block as a JSON object. Respect every "
    "detail the user mentioned (age, ethnicity, location/setting, distinctive "
    "physical features, outfit hints) and fill the rest with realistic, "
    "tasteful choices that fit the brand.\n\n"
    f"{_BRAND_CONSTRAINTS}\n\n"
    "Return ONLY a JSON object with these exact keys:\n"
    '  "age" (integer 18-99),\n'
    '  "ethnicity" (string, e.g. "Brazilian, light brown skin"),\n'
    '  "hair" (string describing length, color, style — modest, well-groomed),\n'
    '  "outfit" (string — modest crewneck/blouse, sleeves to elbow+, no logos, no cleavage),\n'
    '  "distinctive_features" (string — include EVERY physical feature the user mentioned, plus 1-2 tasteful additions),\n'
    '  "vibe" (short PT-BR phrase capturing the energy — e.g. "vibrante, classe A-B paulistana").\n\n'
    "Do NOT include markdown fences, prose, or explanation — JSON only."
)


_JSON_OBJECT_RE = re.compile(r"\{.*\}", re.DOTALL)


def _llm_expand_brief(brief: str) -> dict[str, Any]:
    """Chama LLM e parseia JSON object."""
    user_prompt = (
        f"Persona brief: {brief}\n\n"
        f"Generate the full JSON persona block now."
    )
    model = os.environ.get("OPENROUTER_MODEL", "anthropic/claude-sonnet-4.6")
    raw = _call_llm(_SYSTEM_PROMPT, user_prompt, model=model)

    # Tentativa 1: parse direto.
    try:
        parsed = json.loads(raw.strip())
        if isinstance(parsed, dict):
            return parsed
    except json.JSONDecodeError:
        pass

    # Tentativa 2: extrai primeiro objeto JSON do output.
    m = _JSON_OBJECT_RE.search(raw)
    if m:
        try:
            parsed = json.loads(m.group(0))
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError as exc:
            raise PersonaBriefError(
                f"LLM retornou JSON inválido: {exc} | raw: {raw[:400]}"
            ) from exc

    raise PersonaBriefError(
        f"LLM não retornou JSON parseável. raw: {raw[:400]}"
    )


# ---------------------------------------------------------------------------
# Mock expansion (sem LLM, suficiente pra smoke test do wiring)
# ---------------------------------------------------------------------------


def _mock_expand_brief(brief: str) -> dict[str, Any]:
    """Gera persona deterministica do brief — sem LLM.

    - age: regex `\\d+` no brief; fallback 65.
    - ethnicity: keyword-based; fallback Brazilian, light brown skin.
    - hair: default "shoulder-length warm chestnut with subtle silver at temples".
    - outfit: default "cream silk blouse, crewneck, three-quarter sleeves, no logos".
    - distinctive_features: usa o próprio brief literal como hint.
    - vibe: default "vibrante, brasileira, registro Douravita".
    """
    lower = brief.lower()

    # age
    m = re.search(r"\b(\d{2,3})\b", brief)
    age = int(m.group(1)) if m and 18 <= int(m.group(1)) <= 99 else 65

    # ethnicity (keyword scan)
    if "japon" in lower or "asia" in lower or "nikkei" in lower:
        ethnicity = "Brazilian-Japanese, fair-medium skin"
    elif "negra" in lower or "preta" in lower or "afro" in lower or "black" in lower:
        ethnicity = "Brazilian, dark brown skin"
    elif "loira" in lower or "blonde" in lower or "ruiva" in lower:
        ethnicity = "Brazilian, fair skin"
    elif "morena" in lower:
        ethnicity = "Brazilian, medium-tan skin"
    else:
        ethnicity = "Brazilian, light brown skin"

    # hair (keyword scan)
    if "loira" in lower or "blonde" in lower:
        hair = "shoulder-length honey blonde with subtle highlights"
    elif "ruiva" in lower:
        hair = "shoulder-length auburn waves with warm highlights"
    elif "grisalh" in lower or "silver" in lower or "branco" in lower:
        hair = "shoulder-length silver-gray waves with soft volume"
    elif "curt" in lower or "short" in lower or "pixie" in lower:
        hair = "neat chin-length bob with side part"
    else:
        hair = "shoulder-length warm chestnut with subtle silver at temples"

    # outfit (keyword scan — default modesty)
    if "azul" in lower or "blue" in lower:
        outfit = "navy linen blouse, three-quarter sleeves, crewneck, no logos"
    elif "verde" in lower or "green" in lower:
        outfit = "olive linen shirt, long sleeves rolled to elbow, no logos"
    elif "branco" in lower or "white" in lower:
        outfit = "soft white blouse, crewneck, long sleeves, no logos"
    else:
        outfit = "cream silk blouse, crewneck, three-quarter sleeves, no logos"

    return {
        "age": age,
        "ethnicity": ethnicity,
        "hair": hair,
        "outfit": outfit,
        # distinctive_features: usa o brief literal pra preservar detalhes
        # específicos (tatuagem, pinta, etc) que o regex acima não cobre.
        "distinctive_features": f"warm hazel eyes, soft natural makeup; brief details: {brief}",
        "vibe": "vibrante, brasileira, registro Douravita",
    }


# ---------------------------------------------------------------------------
# Sanitize — clamp ranges + garantir todos os 6 campos + brief audit
# ---------------------------------------------------------------------------


_REQUIRED_FIELDS: tuple[str, ...] = (
    "age", "ethnicity", "hair", "outfit", "distinctive_features", "vibe",
)


def _sanitize_persona(generated: dict[str, Any], brief: str) -> dict[str, Any]:
    """Garante todos os 6 campos, clampa age, anexa _persona_brief."""
    out: dict[str, Any] = {}

    # age — clamp 18-99
    age_raw = generated.get("age")
    if isinstance(age_raw, int):
        age = age_raw
    elif isinstance(age_raw, str):
        m = re.search(r"\d+", age_raw)
        age = int(m.group(0)) if m else 65
    else:
        age = 65
    out["age"] = max(18, min(99, age))

    # strings — fallback genérico se LLM omitir
    out["ethnicity"] = str(generated.get("ethnicity") or "Brazilian, light brown skin").strip()
    out["hair"] = str(generated.get("hair") or "shoulder-length warm chestnut").strip()
    out["outfit"] = str(generated.get("outfit") or "cream silk blouse, crewneck, three-quarter sleeves, no logos").strip()
    out["distinctive_features"] = str(generated.get("distinctive_features") or "warm hazel eyes, soft natural makeup").strip()
    out["vibe"] = str(generated.get("vibe") or "vibrante, brasileira, registro Douravita").strip()

    # Audit trail — preserva o brief original.
    out["_persona_brief"] = brief
    return out


__all__ = ["apply_persona_brief", "PersonaBriefError"]
