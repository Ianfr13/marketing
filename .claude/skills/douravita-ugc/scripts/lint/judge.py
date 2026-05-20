"""LLM judge (Layer 2 do D4) — score 0-10, verdict approve/reject.

Chama Sonnet 4.6 com prompt judge específico após Layer 1 (lints Python)
passar. Pega coerência semântica que regex não pega.
"""
from __future__ import annotations

import json
import logging
from dataclasses import dataclass

from scripts.api.llm import call_llm

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class JudgeResult:
    """Resultado da avaliação judge.

    Attrs:
        score: 0-10 (inteiro).
        verdict: "approve" ou "reject".
        violations: violations semânticas que regex não pegou.
        rationale: 1-3 frases explicando o score.
    """
    score: int
    verdict: str
    violations: list[str]
    rationale: str

    @property
    def approved(self) -> bool:
        """True sse verdict==approve E score>=7."""
        return self.verdict == "approve" and self.score >= 7


JUDGE_SCHEMA: dict = {
    "type": "object",
    "required": ["score", "verdict", "violations", "rationale"],
    "additionalProperties": False,
    "properties": {
        "score": {"type": "integer", "minimum": 0, "maximum": 10},
        "verdict": {"type": "string", "enum": ["approve", "reject"]},
        "violations": {"type": "array", "items": {"type": "string"}},
        "rationale": {"type": "string", "minLength": 10, "maxLength": 500},
    },
}

_JUDGE_INSTRUCTIONS = """\
Você é o revisor crítico do pipeline UGC Douravita. Recebe um output gerado
(plan, character_prompt ou visual_batch) e DEVOLVE JSON com:
- score: 0-10 (inteiro)
- verdict: "approve" | "reject"
- violations: violations semânticas que regex não pega
- rationale: 1-3 frases explicando o score

Reject SE:
- voz não bate com o avatar declarado no briefing (ex: linguagem feminina pra persona masculina)
- dialogue não tem fluxo narrativo coerente (clipes parecem desconectados)
- visual_action genérico ("standing in kitchen holding product" em mais de 1 board)
- tone enum tecnicamente correto mas emocionalmente inconsistente com o brief
- arc_role sequence não conta uma história (ex: HOOK seguido de APPLY+CLOSER sem REVEAL)

Approve SE score >= 7.

Sobre Douravita: longevidade ativa, target 55-75 mix M/F, voz amigo
científico-empoderador. Vocab proibido: idoso, terceira idade, velho, vovó,
aposentado-como-identidade.

Sem prosa fora do JSON.
"""


def judge_phase(
    phase: str,
    briefing: dict,
    output: dict | str,
) -> JudgeResult:
    """Chama Sonnet judge sobre output gerado.

    Args:
        phase: "plan" | "character" | "visual" (informativo apenas — system
            prompt do call_llm é selected por phase, mas judge sempre reusa
            o system prompt da phase=plan, que já carrega contexto da marca).
        briefing: snapshot do briefing relevante.
        output: dict ou string do output gerado pela call principal.

    Returns:
        JudgeResult.

    Raises:
        LLMError: API call falhou.
    """
    user_prompt = (
        _JUDGE_INSTRUCTIONS
        + "\n\n---\n\nBriefing snapshot:\n"
        + json.dumps(briefing, ensure_ascii=False, indent=2, default=str)
        + f"\n\nOutput gerado (phase={phase}):\n"
        + (json.dumps(output, ensure_ascii=False, indent=2, default=str)
           if isinstance(output, dict) else str(output))
    )

    # Reusa system prompt phase=plan (carrega contexto da marca + voz).
    result = call_llm(
        phase="plan",
        user_prompt=user_prompt,
        response_schema=JUDGE_SCHEMA,
        max_tokens=2048,
    )
    assert isinstance(result, dict)
    return JudgeResult(
        score=result["score"],
        verdict=result["verdict"],
        violations=result["violations"],
        rationale=result["rationale"],
    )


__all__ = ["JudgeResult", "JUDGE_SCHEMA", "judge_phase"]
