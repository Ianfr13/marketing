"""Step VISUAL PROMPTS — Call 3 do pipeline.

Recebe plan + character_url + product_url e devolve N+1 boards prompts + N
clips prompts. Validators: validate_board_prompts + validate_clip_prompts.
"""
from __future__ import annotations

import json
import logging

from scripts.api.llm import LLMError, call_llm
from scripts.lint.judge import judge_phase
from scripts.lint.visual_lint import (
    validate_board_prompts,
    validate_clip_prompts,
)

logger = logging.getLogger(__name__)

VISUAL_SCHEMA: dict = {
    "type": "object",
    "required": ["boards", "clips"],
    "additionalProperties": False,
    "properties": {
        "boards": {
            "type": "array",
            "minItems": 2,
            "items": {
                "type": "object",
                "required": ["board_id", "role", "arc_role",
                             "board_prompt", "refs", "used_by_clips"],
                "additionalProperties": False,
                "properties": {
                    "board_id": {"type": "integer", "minimum": 1},
                    "role": {
                        "type": "string",
                        "enum": ["clip_start", "transition", "video_end"],
                    },
                    "arc_role": {"type": "string"},
                    "board_prompt": {"type": "string", "minLength": 30, "maxLength": 400},
                    "refs": {
                        "type": "array",
                        "items": {"type": "string", "enum": ["IMAGE1", "IMAGE2"]},
                        "minItems": 1,
                        "maxItems": 2,
                    },
                    "used_by_clips": {
                        "type": "array",
                        "items": {"type": "integer"},
                        "minItems": 1,
                        "maxItems": 2,
                    },
                },
            },
        },
        "clips": {
            "type": "array",
            "minItems": 1,
            "items": {
                "type": "object",
                "required": ["clip_id", "arc_role", "clip_prompt", "input_board_id"],
                "additionalProperties": False,
                "properties": {
                    "clip_id": {"type": "integer", "minimum": 1},
                    "arc_role": {"type": "string"},
                    "clip_prompt": {"type": "string", "minLength": 400, "maxLength": 4000},
                    "input_board_id": {"type": "integer", "minimum": 1},
                },
            },
        },
    },
}


class VisualPromptsError(RuntimeError):
    """Visual prompts geração falhou após 2 tentativas."""


def _build_user_prompt(
    briefing: dict,
    plan: dict,
    character_url: str,
    product_url: str,
    prior_violations: list[str] | None = None,
) -> str:
    base = (
        "PLAN aprovado do vídeo:\n\n"
        + json.dumps(plan, ensure_ascii=False, indent=2, default=str)
        + f"\n\ncharacter_url (IMAGE1): {character_url}"
        + f"\nproduct_url (IMAGE2): {product_url}"
        + "\n\nBriefing snapshot:\n\n"
        + json.dumps(briefing, ensure_ascii=False, indent=2, default=str)
    )
    if prior_violations:
        base += (
            "\n\n---\n\nTentativa anterior FALHOU:\n"
            + "\n".join(f"- {v}" for v in prior_violations)
            + "\n\nCorrija TODAS as violations e gere de novo."
        )
    return base


def generate_visual_prompts(
    briefing: dict,
    plan: dict,
    character_url: str,
    product_url: str,
) -> dict:
    """Roda Call 3 VISUAL. Retorna `{"boards": [...], "clips": [...]}`.

    Args:
        briefing: briefing v2.
        plan: plan completo aprovado pela Call 1.
        character_url: URL pública do character keyframe (IMAGE1).
        product_url: URL pública do produto (IMAGE2).

    Returns:
        Dict com `boards` (N+1 items) e `clips` (N items).

    Raises:
        VisualPromptsError: 2 tentativas falharam validate_board_prompts ou _clip_prompts.
        LLMError: API call falhou.
    """
    prior_violations: list[str] = []

    for attempt in (1, 2):
        user_prompt = _build_user_prompt(
            briefing, plan, character_url, product_url,
            prior_violations or None,
        )
        logger.info("visual_prompts call attempt %d/2", attempt)
        try:
            out = call_llm(
                phase="visual",
                user_prompt=user_prompt,
                response_schema=VISUAL_SCHEMA,
                max_tokens=16384,
            )
        except LLMError:
            raise

        assert isinstance(out, dict)
        boards = out.get("boards", [])
        clips = out.get("clips", [])

        b_passed, b_violations = validate_board_prompts(boards, plan)
        c_passed, c_violations = validate_clip_prompts(clips, plan)

        if b_passed and c_passed:
            # Layer 2 — LLM judge
            try:
                jr = judge_phase("visual", briefing, out)
            except Exception as exc:
                logger.warning("judge call failed; aceitando Layer 1 pass: %s", exc)
                return out
            if jr.approved:
                logger.info(
                    "visual_prompts ok (attempt %d) — %d boards / %d clips — judge score=%d",
                    attempt, len(boards), len(clips), jr.score,
                )
                return out
            logger.warning(
                "visual_prompts attempt %d: Layer 1 passed mas judge rejected (score=%d): %s",
                attempt, jr.score, jr.rationale,
            )
            prior_violations = jr.violations + [f"[judge] {jr.rationale}"]
            continue  # próximo attempt

        prior_violations = b_violations + c_violations
        logger.warning(
            "visual_prompts attempt %d failed: %d violations",
            attempt, len(prior_violations),
        )

    raise VisualPromptsError(
        f"visual_prompts failed after 2 attempts — last: {prior_violations}"
    )


__all__ = ["VisualPromptsError", "VISUAL_SCHEMA", "generate_visual_prompts"]
