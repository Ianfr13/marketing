"""Cliente HTTP para tmpup.douravita.com.br — upload privado com TTL configurável.

Provider alternativo ao catbox/litterbox. Diferenças:
- Auth obrigatória via header `X-API-Key` (env `TMPUP_API_KEY`).
- TTL configurável de 1 a 31_536_000 segundos; `0` = never expires.
- URL pública sem auth: `https://tmpup.douravita.com.br/d/{id}/{filename}`.
- Domínio próprio (`douravita.com.br`) — menos sujeito a bloqueio do Wavespeed
  do que catbox/litterbox.

Endpoint:
    POST https://tmpup.douravita.com.br/api/upload
    Headers:
      - X-API-Key: <chave secreta>
      - X-Filename: <nome do arquivo, URL-encoded p/ non-ASCII>
      - X-TTL: <segundos; 0 = never>
    Body: bytes brutos do arquivo

Resposta:
    200 OK + JSON `{"url": ..., "id": ..., "expires_in": ...}`
    401 sem auth / API key inválida
    400 body vazio ou TTL inválido

Spec do servidor: https://github.com/Ianfr13/tmpup (`app.py:upload_file`).
"""

from __future__ import annotations

import logging
import os
import time
from pathlib import Path
from urllib.parse import quote

import requests

from . import UploadError
from ._retry import retry_on_transient

logger = logging.getLogger(__name__)

TMPUP_ENDPOINT: str = os.environ.get(
    "TMPUP_ENDPOINT", "https://tmpup.douravita.com.br/api/upload"
)
# TTL default — `0` = never expires (preserva durante pós-mortem e debug).
TMPUP_TTL_S: int = int(os.environ.get("TMPUP_TTL_S", "0"))
MAX_BYTES: int = 500 * 1024 * 1024  # 500 MB (Railway aceita)
REQUEST_TIMEOUT: int = 180
_BACKOFF_DELAYS: tuple[int, ...] = (1, 2, 4)


@retry_on_transient(max_attempts=3, base_backoff_s=1.0)
def upload_file(local_path: Path, api_key: str | None = None, ttl_s: int | None = None) -> str:
    """Upload de arquivo local pro tmpup. Retorna URL pública (`/d/{id}/{filename}`).

    Args:
        local_path: arquivo local existente.
        api_key: override explícito. Default = `TMPUP_API_KEY` env var.
        ttl_s: override de TTL. Default = `TMPUP_TTL_S` env var ou `0` (never).

    Raises:
        FileNotFoundError: arquivo não existe.
        UploadError: API key ausente, arquivo > 500MB, retries esgotados em
            5xx, ou resposta inválida.
    """
    p = Path(local_path)
    if not p.exists():
        raise FileNotFoundError(p)

    size = p.stat().st_size
    if size > MAX_BYTES:
        raise UploadError(
            f"{p} excede limite tmpup de 500MB ({size / 1024 / 1024:.1f}MB)"
        )

    key = api_key if api_key is not None else os.environ.get("TMPUP_API_KEY", "")
    if not key:
        raise UploadError(
            "TMPUP_API_KEY ausente — exporte a env var ou passe api_key explicitamente"
        )

    ttl = ttl_s if ttl_s is not None else TMPUP_TTL_S
    headers = {
        "X-API-Key": key,
        "X-Filename": quote(p.name, safe=""),
        "X-TTL": str(ttl),
        "Content-Type": "application/octet-stream",
    }

    last_exc: Exception | None = None
    for attempt, delay in enumerate((0, *_BACKOFF_DELAYS), start=1):
        if delay:
            time.sleep(delay)
        try:
            with p.open("rb") as fh:
                resp = requests.post(
                    TMPUP_ENDPOINT,
                    headers=headers,
                    data=fh,
                    timeout=REQUEST_TIMEOUT,
                )
        except requests.RequestException as exc:
            last_exc = exc
            logger.warning(
                "tmpup upload network error (attempt %d/%d): %s",
                attempt, len(_BACKOFF_DELAYS) + 1, exc,
            )
            continue

        if resp.status_code == 401:
            raise UploadError(
                f"tmpup 401 — X-API-Key inválida ou ausente: {resp.text[:200]}"
            )
        if resp.status_code == 400:
            raise UploadError(
                f"tmpup 400 — payload inválido: {resp.text[:200]}"
            )
        if 500 <= resp.status_code < 600:
            last_exc = UploadError(
                f"tmpup {resp.status_code}: {resp.text[:200]}"
            )
            logger.warning(
                "tmpup 5xx (attempt %d/%d): %s",
                attempt, len(_BACKOFF_DELAYS) + 1, resp.status_code,
            )
            continue
        if resp.status_code != 200:
            raise UploadError(
                f"tmpup unexpected {resp.status_code}: {resp.text[:200]}"
            )

        # 200 — parsing JSON e extração da URL.
        try:
            body = resp.json()
        except ValueError as exc:
            raise UploadError(
                f"tmpup retornou 200 mas body não-JSON: {resp.text[:200]}"
            ) from exc

        url = body.get("url")
        if not isinstance(url, str) or not url.startswith("http"):
            raise UploadError(
                f"tmpup 200 mas resposta sem 'url' válido: {body!r}"
            )

        logger.info(
            "tmpup upload ok: %s → %s (%d bytes, ttl=%s)",
            p.name, url, size, "never" if ttl == 0 else f"{ttl}s",
        )
        return url

    raise UploadError(
        f"tmpup upload falhou após {len(_BACKOFF_DELAYS) + 1} tentativas: {last_exc}"
    )


__all__ = ["upload_file", "TMPUP_ENDPOINT", "TMPUP_TTL_S"]
