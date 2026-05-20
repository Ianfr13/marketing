"""Step PLAN — Call 1 do pipeline. LLM-as-orchestrator.

Recebe briefing v2 e devolve plano completo (chunks[] com slot1/slot2,
diálogo, tone, etc). Validator: validate_plan() + 1 retry com violations
como feedback. Falha persistente → PlanError.

Spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md §3, §7.
"""
from __future__ import annotations

import json
import logging

from scripts.api.llm import LLMError, call_llm
from scripts.lint.judge import judge_phase
from scripts.lint.plan_lint import validate_plan

logger = logging.getLogger(__name__)


# JSON Schema do output (espelha spec §6 phase=plan).
PLAN_SCHEMA: dict = {
    "type": "object",
    "required": ["n_clips", "rationale", "chunks"],
    "additionalProperties": False,
    "properties": {
        "n_clips": {"type": "integer", "minimum": 1, "maximum": 30},
        "rationale": {"type": "string", "minLength": 20, "maxLength": 800},
        "chunks": {
            "type": "array",
            "minItems": 1,
            "maxItems": 30,
            "items": {
                "type": "object",
                "required": [
                    "board_id", "arc_role", "dialogue_pt_br", "tone",
                    "estimated_seconds", "visual_action", "ambient_audio",
                    "slot1", "slot2",
                ],
                "additionalProperties": False,
                "properties": {
                    "board_id": {"type": "integer", "minimum": 1},
                    "arc_role": {
                        "type": "string",
                        "enum": [
                            "HOOK", "HOOK+SETUP", "SETUP", "MAIN", "REVEAL",
                            "APPLY", "APPLY+CLOSER", "CLOSER", "FULL_ARC",
                        ],
                    },
                    "dialogue_pt_br": {"type": "string", "minLength": 10, "maxLength": 280},
                    "tone": {
                        "type": "string",
                        "enum": [
                            "warm", "confiding", "pleasantly surprised",
                            "quietly confident", "gently inviting",
                        ],
                    },
                    "estimated_seconds": {"type": "number", "minimum": 3, "maximum": 15},
                    "visual_action": {"type": "string", "minLength": 20, "maxLength": 250},
                    "ambient_audio": {"type": "string", "minLength": 5, "maxLength": 150},
                    "slot1": {"$ref": "#/$defs/slot"},
                    "slot2": {"$ref": "#/$defs/slot"},
                },
            },
        },
    },
    "$defs": {
        "slot": {
            "type": "object",
            "required": ["pov", "distance", "action", "hand_allocation", "emotional_beat"],
            "additionalProperties": False,
            "properties": {
                "pov": {"type": "string", "enum": ["SELFIE", "TRIPOD"]},
                "distance": {
                    "type": "string",
                    "enum": [
                        "TIGHT_CLOSE_UP", "MEDIUM_CLOSE_UP", "MEDIUM",
                        "MEDIUM_WIDE", "THREE_QUARTER", "FULL_BODY_WIDE", "MACRO",
                    ],
                },
                "action": {"type": "string", "minLength": 10, "maxLength": 200},
                "hand_allocation": {"type": "string", "minLength": 10, "maxLength": 200},
                "emotional_beat": {"type": "string", "minLength": 3, "maxLength": 80},
            },
        },
    },
}


class PlanError(RuntimeError):
    """Plan generation falhou após 2 tentativas (validator persistente)."""


def _build_user_prompt(
    briefing: dict, prior_violations: list[str] | None = None,
) -> str:
    """Monta user prompt: briefing snapshot + (opcional) feedback do retry."""
    base = (
        "Briefing v2 do vídeo (JSON):\n\n"
        + json.dumps(briefing, ensure_ascii=False, indent=2, default=str)
    )
    if prior_violations:
        base += (
            "\n\n---\n\nTentativa anterior FALHOU validação. Violations:\n"
            + "\n".join(f"- {v}" for v in prior_violations)
            + "\n\nCorrija TODAS as violations acima e gere o plano novamente."
        )
    return base


def generate_plan(briefing: dict) -> dict:
    """Roda Call 1 PLAN. Retorna plan validado.

    Args:
        briefing: briefing v2 (já validado em Etapa 0).

    Returns:
        Dict do plan validado.

    Raises:
        PlanError: 2 tentativas falharam validate_plan.
        LLMError: API call falhou (5xx persistente, auth, etc).
    """
    prior_violations: list[str] = []

    for attempt in (1, 2):
        user_prompt = _build_user_prompt(briefing, prior_violations or None)

        logger.info("plan call attempt %d/2", attempt)
        try:
            plan = call_llm(
                phase="plan",
                user_prompt=user_prompt,
                response_schema=PLAN_SCHEMA,
                max_tokens=8192,
            )
        except LLMError:
            raise

        assert isinstance(plan, dict)
        passed, violations = validate_plan(plan, briefing)
        if passed:
            # Layer 2 — LLM judge
            try:
                jr = judge_phase("plan", briefing, plan)
            except Exception as exc:
                logger.warning("judge call failed; aceitando Layer 1 pass: %s", exc)
                return plan
            if jr.approved:
                logger.info("plan ok (attempt %d) — judge score=%d", attempt, jr.score)
                return plan
            logger.warning(
                "plan attempt %d: Layer 1 passed mas judge rejected (score=%d): %s",
                attempt, jr.score, jr.rationale,
            )
            prior_violations = jr.violations + [f"[judge] {jr.rationale}"]
            continue  # próximo attempt

        logger.warning(
            "plan attempt %d failed validate_plan: %d violations",
            attempt, len(violations),
        )
        prior_violations = violations

    raise PlanError(
        f"plan generation failed after 2 tentativas — last violations: "
        f"{prior_violations}"
    )


__all__ = ["PlanError", "PLAN_SCHEMA", "generate_plan"]
