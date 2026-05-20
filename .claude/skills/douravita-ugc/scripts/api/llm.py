"""Cliente OpenRouter unificado para as 3 calls Sonnet 4.6 (PLAN, CHARACTER, VISUAL).

Habilita:
- prompt caching automático quando `OPENROUTER_MODEL` começa com `anthropic/`
- structured output via `response_format: json_schema strict`
- env override de modelo (`OPENROUTER_MODEL`)
- retry on transient via `@retry_on_transient`

Spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md §8.
"""
from __future__ import annotations

import json
import logging
import os
from typing import Any

import requests

from scripts.api._retry import retry_on_transient
from scripts.steps._prompts import PHASES, load_system_prompt

logger = logging.getLogger(__name__)

OPENROUTER_URL: str = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL: str = "anthropic/claude-sonnet-4.6"
DEFAULT_TIMEOUT_S: float = 90.0


class LLMError(RuntimeError):
    """Falha em call_llm (API down, auth, schema violation, malformed)."""


# Anthropic structured outputs (e provider Bedrock) não suportam alguns
# constraints quantitativos em JSON Schema strict mode. Stripamos antes de
# mandar — os validators Python (Layer 1) ainda enforçam essas semânticas.
_UNSUPPORTED_CONSTRAINT_KEYS: tuple[str, ...] = (
    "minimum", "maximum",
    "exclusiveMinimum", "exclusiveMaximum",
    "minLength", "maxLength",
    "minItems", "maxItems",
    "pattern",
    "multipleOf",
)


def _strip_unsupported_constraints(schema: Any) -> Any:
    """Recursivamente remove constraints que Anthropic rejeita em strict mode."""
    if isinstance(schema, dict):
        return {
            k: _strip_unsupported_constraints(v)
            for k, v in schema.items()
            if k not in _UNSUPPORTED_CONSTRAINT_KEYS
        }
    if isinstance(schema, list):
        return [_strip_unsupported_constraints(item) for item in schema]
    return schema


def call_llm(
    *,
    phase: str,
    user_prompt: str,
    response_schema: dict | None = None,
    model: str | None = None,
    max_tokens: int = 4096,
    use_cache: bool = True,
    timeout_s: float = DEFAULT_TIMEOUT_S,
) -> dict | str:
    """Chamada única ao Sonnet 4.6 (ou modelo overrideado) via OpenRouter.

    Args:
        phase: "plan" | "character" | "visual" — define qual system prompt
            carregar via load_system_prompt(phase).
        user_prompt: mensagem user.
        response_schema: JSON Schema dict. Quando passado, força
            `response_format: json_schema strict` e retorna `dict` parsed.
            Quando None, retorna `str` (raw content).
        model: override do `OPENROUTER_MODEL` env.
        max_tokens: limite de output.
        use_cache: aplica `cache_control: ephemeral` no system message
            (efetivo apenas pra modelos `anthropic/*`).
        timeout_s: timeout HTTP.

    Returns:
        `dict` se `response_schema` fornecido; senão `str`.

    Raises:
        LLMError: api key ausente, phase inválida, HTTP error não-transient,
            schema violation após retries, JSON malformed.
    """
    if phase not in PHASES:
        raise LLMError(f"phase desconhecida: {phase!r}. Esperado: {PHASES}")

    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise LLMError(
            "OPENROUTER_API_KEY não definida — checar Infisical/env."
        )

    chosen_model = model or os.environ.get("OPENROUTER_MODEL", DEFAULT_MODEL)
    is_anthropic = chosen_model.startswith("anthropic/")

    system_prompt = load_system_prompt(phase)

    if use_cache and is_anthropic:
        system_content: Any = [
            {
                "type": "text",
                "text": system_prompt,
                "cache_control": {"type": "ephemeral"},
            }
        ]
    else:
        system_content = system_prompt

    payload: dict[str, Any] = {
        "model": chosen_model,
        "messages": [
            {"role": "system", "content": system_content},
            {"role": "user", "content": user_prompt},
        ],
        "max_tokens": max_tokens,
    }

    # OpenRouter routing — pra modelos anthropic/* preferimos provider Anthropic
    # direto (não Amazon Bedrock, que rejeita minimum/maximum em integer schema).
    if is_anthropic:
        payload["provider"] = {
            "order": ["Anthropic"],
            "allow_fallbacks": False,
        }

    if response_schema is not None:
        payload["response_format"] = {
            "type": "json_schema",
            "json_schema": {
                "name": phase,
                "schema": _strip_unsupported_constraints(response_schema),
                "strict": True,
            },
        }

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://douravita.com.br",
        "X-Title": "douravita-ugc",
    }
    if is_anthropic and use_cache:
        headers["anthropic-beta"] = "prompt-caching-2024-07-31"

    raw_content = _post_with_retry(payload, headers, timeout_s)

    if response_schema is None:
        return raw_content

    try:
        return json.loads(raw_content)
    except json.JSONDecodeError as exc:
        raise LLMError(
            f"LLM output não é JSON válido (schema={phase}): "
            f"{exc} — content[:200]={raw_content[:200]!r}"
        ) from exc


@retry_on_transient(max_attempts=3, base_backoff_s=1.0)
def _post_with_retry(
    payload: dict, headers: dict, timeout_s: float,
) -> str:
    """POST OpenRouter com retry. Retorna `choices[0].message.content`."""
    resp = requests.post(
        OPENROUTER_URL, json=payload, headers=headers, timeout=timeout_s,
    )
    if resp.status_code != 200:
        resp.raise_for_status()

    body = resp.json()
    try:
        return body["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise LLMError(
            f"OpenRouter response malformed: {exc} — body[:300]={str(body)[:300]}"
        ) from exc


__all__ = ["LLMError", "call_llm"]
