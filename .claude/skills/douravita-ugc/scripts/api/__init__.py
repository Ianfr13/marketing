"""Camada de API dos providers do pipeline UGC.

Este módulo é o "home" canônico de:

- Exceções compartilhadas (`NSFWError`, `UploadError`, `PollTimeoutError`,
  `APIError`) — usadas pelos submódulos `lumalabs`, `wavespeed`, `catbox`.
- Função de detecção NSFW unificada (`detect_nsfw`) — classifica responses
  de Luma (determinístico via `failure_code`) e Wavespeed (heurístico via
  substring em `data.error`) num par `(is_nsfw, raw_signal)`.

A função `detect_nsfw` **não levanta** exceção — é função pura de
classificação. O caller (orquestrador) decide quando converter em
`NSFWError` para anotar o `tier` correto do retry.

Ver `references/nsfw-handling.md` e `references/specs/contracts.md` para
contrato completo.
"""

from __future__ import annotations

import logging
from typing import Literal

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Exceções
# ---------------------------------------------------------------------------


class NSFWError(Exception):
    """Provider rejeitou o item por moderação de conteúdo (NSFW).

    Levantada pelo caller após `detect_nsfw` retornar `(True, signal)`.
    O shape é canônico — ver `references/nsfw-handling.md`.

    Attributes:
        provider: ``"lumalabs"`` ou ``"wavespeed"``.
        item_id: identificador do item no pipeline (``"board_5"``, ``"clip_3"``).
        tier: tier de retry (1, 2 ou 3) no momento da rejeição.
        raw_signal: ``failure_code`` (Luma) ou substring de ``data.error``
            (Wavespeed) que disparou a detecção. Vai pro log pra calibrar
            a heurística depois.
        request_id: id do request no provider, pra tracing.
    """

    def __init__(
        self,
        provider: str,
        item_id: str,
        tier: int,
        raw_signal: str | None,
        request_id: str | None,
    ) -> None:
        self.provider = provider
        self.item_id = item_id
        self.tier = tier
        self.raw_signal = raw_signal
        self.request_id = request_id
        super().__init__(
            f"NSFW ({provider}): item={item_id} tier={tier} signal={raw_signal!r}"
        )


class UploadError(RuntimeError):
    """Upload pro host público (catbox) falhou.

    Casos: arquivo > 200MB, 5xx após 3 retries com backoff, ou response
    inesperado do catbox (não começa com ``https://files.catbox.moe/``).

    Hereda ``RuntimeError`` (spec contracts.md) — caller pode capturar
    como ``RuntimeError`` em fluxos genéricos.
    """


class PollTimeoutError(TimeoutError):
    """Polling de um job de provider excedeu o ``job_timeout`` configurado.

    Hereda ``TimeoutError`` (spec contracts.md) — caller pode capturar
    como ``TimeoutError`` builtin.
    """


class APIError(RuntimeError):
    """Erro genérico de provider (não-NSFW, não-timeout).

    Usar quando o provider retorna 4xx/5xx fora do espectro NSFW, ou
    quando o JSON de resposta tem shape inesperado.

    Hereda ``RuntimeError`` (spec contracts.md).
    """


# ---------------------------------------------------------------------------
# Detecção NSFW unificada
# ---------------------------------------------------------------------------


# Heurística inicial — refinar após primeira rejeição real do Wavespeed
# (gravar literal em references/nsfw-handling.md e ajustar a tupla).
WAVESPEED_NSFW_KEYWORDS: tuple[str, ...] = (
    "moderat",
    "nsfw",
    "safety",
    "content polic",
    "unsafe",
    "inappropriate",
)


def detect_nsfw(
    provider: Literal["lumalabs", "wavespeed"],
    response: dict,
) -> tuple[bool, str | None]:
    """Classifica response de provider como NSFW ou não.

    Função pura — não levanta exceção, retorna ``(is_nsfw, raw_signal)``.
    O ``raw_signal`` vai pro log do caller pra calibrar heurística.

    Args:
        provider: ``"lumalabs"`` ou ``"wavespeed"``.
        response: dict cru de ``requests.Response.json()`` do provider.

    Returns:
        ``(True, signal)`` quando o response bate o critério NSFW.
        ``(False, None)`` em qualquer outro caso (inclui ``completed`` e
        ``failed`` por motivo não-NSFW).

    Raises:
        ValueError: ``provider`` fora do conjunto esperado.
    """
    if provider == "lumalabs":
        if (
            response.get("state") == "failed"
            and response.get("failure_code") == "content_moderated"
        ):
            return True, "content_moderated"
        return False, None

    if provider == "wavespeed":
        data = response.get("data") or {}
        if data.get("status") != "failed":
            return False, None
        error = (data.get("error") or "").lower()
        if not error:
            return False, None
        for kw in WAVESPEED_NSFW_KEYWORDS:
            if kw in error:
                return True, error
        return False, None

    raise ValueError("provider must be 'lumalabs' or 'wavespeed'")


# ---------------------------------------------------------------------------
# Re-exports dos submódulos de provider
# ---------------------------------------------------------------------------
# Implementados em paralelo — imports podem falhar enquanto o pacote ainda
# está sendo montado. Quando todos landarem, `from scripts.api import lumalabs`
# etc. resolve.

from . import lumalabs, wavespeed, catbox, tmpup, mock, upload  # noqa: E402,F401

__all__ = [
    "NSFWError",
    "UploadError",
    "PollTimeoutError",
    "APIError",
    "WAVESPEED_NSFW_KEYWORDS",
    "detect_nsfw",
    "lumalabs",
    "wavespeed",
    "catbox",
    "tmpup",
    "mock",
    "upload",
    "logger",
]
