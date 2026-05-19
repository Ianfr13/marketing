"""Retry decorator unificado pra calls externas (D11).

Backoff exponencial 1s → 4s → 16s (4x cada step). Classifica erros como
transient (HTTP 5xx, 429, timeout, connection reset, malformed JSON) vs
permanent (4xx exceto 429, auth, schema violation).

Cada retry deve ser registrado pelo caller em `state.retry_log[]`.
"""
from __future__ import annotations

import functools
import logging
import time
from typing import Callable, TypeVar

import requests

logger = logging.getLogger(__name__)

T = TypeVar("T")

# Erros HTTP transientes
_TRANSIENT_STATUSES: frozenset[int] = frozenset({429, 500, 502, 503, 504})


class RetryExhausted(RuntimeError):
    """Levantada quando todas as tentativas falharam.

    Atributo `last_exception` carrega a última exceção observada.
    """

    def __init__(self, attempts: int, last_exception: BaseException) -> None:
        self.attempts = attempts
        self.last_exception = last_exception
        super().__init__(
            f"RetryExhausted after {attempts} attempts; "
            f"last error: {type(last_exception).__name__}: {last_exception}"
        )


def is_transient_error(exc: BaseException) -> bool:
    """Classifica uma exceção como transient (vale retry) ou permanent."""
    if isinstance(exc, (requests.exceptions.Timeout,
                        requests.exceptions.ConnectionError)):
        return True
    if isinstance(exc, requests.exceptions.HTTPError):
        resp = getattr(exc, "response", None)
        if resp is not None:
            status = getattr(resp, "status_code", None)
            return status in _TRANSIENT_STATUSES
        return False
    # ValueError / JSONDecodeError = malformed payload, retry vale
    if isinstance(exc, (ValueError,)) and "json" in str(exc).lower():
        return True
    return False


def retry_on_transient(
    *,
    max_attempts: int = 3,
    base_backoff_s: float = 1.0,
    backoff_multiplier: float = 4.0,
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    """Decorator: re-tenta `fn` em erros transientes.

    Args:
        max_attempts: número TOTAL de tentativas (incluindo a primeira).
        base_backoff_s: delay antes do 1º retry (default 1s → 4s → 16s).
        backoff_multiplier: fator de crescimento (default 4x).

    Raises:
        RetryExhausted: após `max_attempts` falhas transientes.
        Original exception: se erro for permanent (passthrough).
    """
    def decorator(fn: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(fn)
        def wrapper(*args, **kwargs) -> T:
            last_exc: BaseException | None = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return fn(*args, **kwargs)
                except BaseException as exc:
                    if not is_transient_error(exc):
                        raise
                    last_exc = exc
                    if attempt >= max_attempts:
                        break
                    delay = base_backoff_s * (backoff_multiplier ** (attempt - 1))
                    logger.warning(
                        "retry_on_transient: %s attempt %d/%d failed (%s); "
                        "sleeping %.1fs",
                        fn.__name__, attempt, max_attempts,
                        type(exc).__name__, delay,
                    )
                    time.sleep(delay)
            assert last_exc is not None
            raise RetryExhausted(max_attempts, last_exc)
        return wrapper
    return decorator


__all__ = ["RetryExhausted", "is_transient_error", "retry_on_transient"]
