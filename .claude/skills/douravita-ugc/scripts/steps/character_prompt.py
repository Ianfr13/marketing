"""Step CHARACTER PROMPT — Call 2 do pipeline.

Gera string final pro gpt-image-2/text-to-image. NÃO é o gerador do PNG —
esta etapa só produz o prompt string. O gerador real (scripts/steps/character.py)
consome esta string como input.
"""
from __future__ import annotations

import json
import logging

from scripts.api.llm import LLMError, call_llm
from scripts.lint.character_lint import validate_character_prompt
from scripts.lint.judge import judge_phase

logger = logging.getLogger(__name__)

CHARACTER_SCHEMA: dict = {
    "type": "object",
    "required": ["character_prompt"],
    "additionalProperties": False,
    "properties": {
        "character_prompt": {
            "type": "string",
            "minLength": 200,
            "maxLength": 1200,
        }
    }
}


class CharacterPromptError(RuntimeError):
    """Gerar character_prompt falhou após 2 tentativas."""


def _build_user_prompt(
    briefing: dict, prior_violations: list[str] | None = None,
) -> str:
    relevant = {
        "personagem": briefing.get("personagem"),
        "local": briefing.get("local"),
        "persona_descricao": briefing.get("persona_descricao"),
        "voz_notes": briefing.get("voz_notes"),
    }
    base = (
        "Briefing parcial para gerar o character keyframe prompt:\n\n"
        + json.dumps(relevant, ensure_ascii=False, indent=2, default=str)
    )
    if prior_violations:
        base += (
            "\n\n---\n\nTentativa anterior FALHOU validação:\n"
            + "\n".join(f"- {v}" for v in prior_violations)
            + "\n\nGere novamente corrigindo TODAS as violations."
        )
    return base


def generate_character_prompt(briefing: dict) -> str:
    """Roda Call 2 CHARACTER. Retorna o character_prompt string validado.

    Args:
        briefing: briefing v2 completo (usa personagem + local + persona_descricao + voz_notes).

    Returns:
        String final do character_prompt em inglês (80-120 palavras alvo).

    Raises:
        CharacterPromptError: 2 tentativas falharam validate_character_prompt.
        LLMError: API call falhou.
    """
    prior_violations: list[str] = []

    for attempt in (1, 2):
        user_prompt = _build_user_prompt(briefing, prior_violations or None)
        logger.info("character_prompt call attempt %d/2", attempt)
        try:
            out = call_llm(
                phase="character",
                user_prompt=user_prompt,
                response_schema=CHARACTER_SCHEMA,
                max_tokens=2048,
            )
        except LLMError:
            raise

        assert isinstance(out, dict)
        prompt_text = out["character_prompt"]
        passed, violations = validate_character_prompt(prompt_text)
        if passed:
            # Layer 2 — LLM judge
            try:
                jr = judge_phase("character", briefing, {"character_prompt": prompt_text})
            except Exception as exc:
                logger.warning("judge call failed; aceitando Layer 1 pass: %s", exc)
                return prompt_text
            if jr.approved:
                logger.info("character_prompt ok (attempt %d) — judge score=%d", attempt, jr.score)
                return prompt_text
            logger.warning(
                "character_prompt attempt %d: Layer 1 passed mas judge rejected (score=%d): %s",
                attempt, jr.score, jr.rationale,
            )
            prior_violations = jr.violations + [f"[judge] {jr.rationale}"]
            continue  # próximo attempt

        logger.warning(
            "character_prompt attempt %d failed: %d violations",
            attempt, len(violations),
        )
        prior_violations = violations

    raise CharacterPromptError(
        f"character_prompt failed after 2 attempts — last: {prior_violations}"
    )


__all__ = ["CharacterPromptError", "CHARACTER_SCHEMA", "generate_character_prompt"]
