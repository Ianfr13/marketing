"""Cliente HTTP síncrono para Lumalabs ``uni-1-max`` — geração e edição de imagens.

Usado pelo orquestrador nas etapas 3 (personagem) e 5 (boards). Implementação
``requests``-based com polling síncrono.

Funções públicas:

- :func:`submit_generation` — POST ``/v1/generations``; retorna ``gen_id``.
- :func:`poll` — GET ``/v1/generations/{gen_id}`` até estado terminal; retorna
  o JSON final ou levanta :class:`PollTimeoutError`, :class:`NSFWError` ou
  :class:`APIError`.
- :func:`download_output` — baixa um PNG da URL de saída (TTL=1h) pro disco.
- :func:`encode_base64_ref` — encoda PNG local pra ``image_ref`` inline (fallback
  quando catbox.moe não está disponível).

Spec completa em ``references/specs/contracts.md`` (seções ``poll_luma``,
``host_public_url`` / fallback inline, e ``Estado atual``). Detalhes de payload e
response shape em ``MIGRATION.md`` — seção ``lumalabs.py``.

Tier/item_id na :class:`NSFWError` levantada aqui são placeholders
(``tier=0, item_id="<unknown>"``) — o caller (``steps/character.py`` ou
``steps/boards.py``) captura, anota o contexto correto e re-levanta.
"""

from __future__ import annotations

import base64
import logging
import mimetypes
import time
import uuid
from pathlib import Path
from typing import Any

import requests

from . import APIError, NSFWError, PollTimeoutError, detect_nsfw
from ..config import LUMA_API_BASE, load_config

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Constantes do client
# ---------------------------------------------------------------------------

_HTTP_TIMEOUT: int = 30  # timeout por chamada HTTP (s)
_RETRY_BACKOFFS: tuple[float, ...] = (2.0, 5.0, 10.0, 20.0, 40.0)  # 5 tentativas — Luma rate-limits agressivos com candidatos paralelos
_TERMINAL_STATES: frozenset[str] = frozenset({"completed", "failed"})


def _auth_headers(api_key: str, request_id: str) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "X-Request-Id": request_id,
    }


def _coerce_request_id(request_id: str | None) -> str:
    """Garante um ``X-Request-Id`` — gera ``uuid4`` se o caller não passou."""
    return request_id or str(uuid.uuid4())


def _interpret_status(resp: requests.Response) -> None:
    """Trata códigos comuns 4xx/5xx fora do happy path.

    Não é exaustivo — só os códigos com semântica conhecida documentada em
    ``MIGRATION.md``. Outros 4xx caem na exceção genérica do caller.
    """
    if resp.status_code == 401:
        raise APIError("luma auth failed (401) — verifique LUMA_AGENTS_API_KEY")
    if resp.status_code == 402:
        raise APIError("luma no credits / budget exhausted (402)")


def _post_with_retry(
    url: str,
    headers: dict[str, str],
    payload: dict[str, Any],
) -> requests.Response:
    """POST com retry em 429/5xx — respeita ``Retry-After`` quando presente."""
    last_exc: Exception | None = None
    for attempt, backoff in enumerate(_RETRY_BACKOFFS, start=1):
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=_HTTP_TIMEOUT)
        except requests.RequestException as exc:
            last_exc = exc
            logger.warning("luma POST attempt %d/3 falhou (transport): %s", attempt, exc)
            time.sleep(backoff)
            continue

        # 401/402 são fatais — não fazem retry.
        if resp.status_code in (401, 402):
            _interpret_status(resp)

        if resp.status_code == 429:
            retry_after = resp.headers.get("Retry-After")
            wait = float(retry_after) if retry_after and retry_after.replace(".", "", 1).isdigit() else backoff
            logger.warning("luma 429 (attempt %d/3) — esperando %.1fs", attempt, wait)
            time.sleep(wait)
            continue

        if 500 <= resp.status_code < 600:
            logger.warning("luma %d (attempt %d/3) — backoff %.1fs", resp.status_code, attempt, backoff)
            time.sleep(backoff)
            continue

        return resp

    if last_exc is not None:
        raise APIError(f"luma POST falhou após 3 tentativas: {last_exc}")
    raise APIError("luma POST falhou após 3 tentativas (5xx/429 persistente)")


def _get_with_retry(url: str, headers: dict[str, str]) -> requests.Response:
    """GET com retry em 429/5xx — respeita ``Retry-After`` quando presente."""
    last_exc: Exception | None = None
    for attempt, backoff in enumerate(_RETRY_BACKOFFS, start=1):
        try:
            resp = requests.get(url, headers=headers, timeout=_HTTP_TIMEOUT)
        except requests.RequestException as exc:
            last_exc = exc
            logger.warning("luma GET attempt %d/3 falhou (transport): %s", attempt, exc)
            time.sleep(backoff)
            continue

        if resp.status_code in (401, 402):
            _interpret_status(resp)

        if resp.status_code == 429:
            retry_after = resp.headers.get("Retry-After")
            wait = float(retry_after) if retry_after and retry_after.replace(".", "", 1).isdigit() else backoff
            logger.warning("luma 429 (attempt %d/3) — esperando %.1fs", attempt, wait)
            time.sleep(wait)
            continue

        if 500 <= resp.status_code < 600:
            logger.warning("luma %d (attempt %d/3) — backoff %.1fs", resp.status_code, attempt, backoff)
            time.sleep(backoff)
            continue

        return resp

    if last_exc is not None:
        raise APIError(f"luma GET falhou após 3 tentativas: {last_exc}")
    raise APIError("luma GET falhou após 3 tentativas (5xx/429 persistente)")


# ---------------------------------------------------------------------------
# API pública
# ---------------------------------------------------------------------------


def submit_generation(
    prompt: str,
    aspect_ratio: str = "9:16",
    model: str = "uni-1",  # default Luma Studio — uni-1-max amplifica detalhes etários no prompt
    image_refs: list[dict] | None = None,
    web_search: bool = False,
    output_format: str = "png",
    request_id: str | None = None,
) -> str:
    """Envia uma geração de imagem ao Lumalabs e devolve o ``gen_id``.

    Endpoint: ``POST {LUMA_API_BASE}/generations``.

    Args:
        prompt: prompt em inglês (provider responde melhor).
        aspect_ratio: ``"9:16"`` (default), ``"1:1"``, ``"16:9"``, etc.
        model: ``"uni-1-max"`` (default — único validado pra UGC).
        image_refs: lista de dicts ``{"url": "..."}`` OU
            ``{"data": "<b64>", "media_type": "image/png"}``. Luma aceita os dois
            formatos misturados. Default ``None`` (sem refs).
        web_search: ``False`` (default) — manter falso pra boards, evita contaminar identidade.
        output_format: ``"png"`` (default).
        request_id: ``X-Request-Id`` opcional; se ``None`` gera ``uuid4``.

    Returns:
        ``gen_id`` do job submetido. Use com :func:`poll`.

    Raises:
        APIError: 401, 402, ou 4xx/5xx que persiste após 3 retries; ou response
            sem campo ``id``.
    """
    config = load_config()
    req_id = _coerce_request_id(request_id)
    url = f"{LUMA_API_BASE}/generations"

    payload: dict[str, Any] = {
        "model": model,
        "type": "image",
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
        "output_format": output_format,
        "web_search": web_search,
    }
    if image_refs:
        payload["image_ref"] = image_refs

    headers = _auth_headers(config.luma_api_key, req_id)

    resp = _post_with_retry(url, headers, payload)
    if resp.status_code >= 400:
        raise APIError(
            f"luma submit {resp.status_code}: {resp.text[:500]} (request_id={req_id})"
        )

    try:
        data = resp.json()
    except ValueError as exc:
        raise APIError(f"luma submit response não-JSON: {resp.text[:200]}") from exc

    gen_id = data.get("id")
    if not gen_id:
        raise APIError(
            f"luma submit response sem 'id': {data!r} (request_id={req_id})"
        )

    logger.info("luma submit ok: gen_id=%s request_id=%s", gen_id, req_id)
    return gen_id


def poll(
    gen_id: str,
    timeout: int | None = None,
    interval: float | None = None,
) -> dict:
    """Faz polling de ``GET /v1/generations/{gen_id}`` até estado terminal.

    Loop síncrono. Retorna o JSON final quando ``state ∈ {completed, failed}``.

    Args:
        gen_id: id retornado por :func:`submit_generation`.
        timeout: segundos antes de levantar :class:`PollTimeoutError`. Default
            vem de ``config.job_timeout``.
        interval: segundos entre polls. Default vem de
            ``config.luma_poll_interval``.

    Returns:
        Dict completo do response Luma — caller decide o que fazer com
        ``state == "completed"`` (baixar via ``output[0].url``).

    Raises:
        PollTimeoutError: tempo total excedeu ``timeout``.
        NSFWError: ``state == "failed"`` com ``failure_code == "content_moderated"``.
            Levantada com ``tier=0, item_id="<unknown>"`` — caller anota o
            contexto e re-levanta.
        APIError: outros ``failure_code`` (``generation_failed``,
            ``budget_exhausted``, ``output_not_found``), ``gen_id`` 404, ou
            resposta corrompida.
    """
    config = load_config()
    if timeout is None:
        timeout = config.job_timeout
    if interval is None:
        interval = config.luma_poll_interval

    url = f"{LUMA_API_BASE}/generations/{gen_id}"
    req_id = _coerce_request_id(None)
    headers = _auth_headers(config.luma_api_key, req_id)

    deadline = time.monotonic() + timeout
    while True:
        if time.monotonic() >= deadline:
            raise PollTimeoutError(
                f"Luma poll timeout após {timeout}s (gen_id={gen_id})"
            )

        resp = _get_with_retry(url, headers)

        if resp.status_code == 404:
            raise APIError(f"Luma gen_id not found: {gen_id}")
        if resp.status_code >= 400:
            raise APIError(
                f"luma poll {resp.status_code}: {resp.text[:500]} (gen_id={gen_id})"
            )

        try:
            data = resp.json()
        except ValueError as exc:
            raise APIError(
                f"luma poll response não-JSON (gen_id={gen_id}): {resp.text[:200]}"
            ) from exc

        state = data.get("state")
        if state is None:
            raise APIError(f"luma poll response sem 'state' (gen_id={gen_id}): {data!r}")

        if state in _TERMINAL_STATES:
            if state == "completed":
                logger.info("luma poll completed: gen_id=%s", gen_id)
                return data

            # state == "failed" — verifica se é NSFW antes de levantar genérico.
            is_nsfw, signal = detect_nsfw("lumalabs", data)
            if is_nsfw:
                logger.warning(
                    "luma NSFW signal: gen_id=%s failure_code=%s reason=%s",
                    gen_id,
                    signal,
                    data.get("failure_reason"),
                )
                raise NSFWError(
                    provider="luma",
                    item_id="<unknown>",
                    tier=0,
                    raw_signal=signal,
                    request_id=gen_id,
                )

            failure_code = data.get("failure_code") or "unknown"
            failure_reason = data.get("failure_reason") or ""
            raise APIError(
                f"luma generation failed: gen_id={gen_id} "
                f"failure_code={failure_code} reason={failure_reason}"
            )

        # Estados não-terminais: queued | processing. Continua polling.
        logger.debug("luma poll: gen_id=%s state=%s", gen_id, state)
        time.sleep(interval)


def download_output(url: str, local_path: Path) -> None:
    """Baixa o PNG de saída pro disco — TTL Luma = 1h, baixar imediato.

    Args:
        url: URL pública do output (``data["output"][0]["url"]``).
        local_path: destino em disco (diretórios são criados se necessário).

    Raises:
        APIError: HTTP != 200, conteúdo vazio, ou erro de transport persistente.
    """
    local_path = Path(local_path)
    local_path.parent.mkdir(parents=True, exist_ok=True)

    last_exc: Exception | None = None
    for attempt, backoff in enumerate(_RETRY_BACKOFFS, start=1):
        try:
            with requests.get(url, stream=True, timeout=_HTTP_TIMEOUT) as resp:
                if resp.status_code >= 400:
                    if 500 <= resp.status_code < 600 and attempt < len(_RETRY_BACKOFFS):
                        logger.warning(
                            "luma download %d (attempt %d/3) — backoff %.1fs",
                            resp.status_code,
                            attempt,
                            backoff,
                        )
                        time.sleep(backoff)
                        continue
                    raise APIError(
                        f"luma download {resp.status_code} ({url}): {resp.text[:200]}"
                    )

                with local_path.open("wb") as fh:
                    for chunk in resp.iter_content(chunk_size=64 * 1024):
                        if chunk:
                            fh.write(chunk)

            if local_path.stat().st_size <= 0:
                raise APIError(f"luma download vazio: {url} → {local_path}")

            logger.info(
                "luma download ok: %s → %s (%d bytes)",
                url,
                local_path,
                local_path.stat().st_size,
            )
            return
        except requests.RequestException as exc:
            last_exc = exc
            logger.warning(
                "luma download attempt %d/3 falhou (transport): %s", attempt, exc
            )
            time.sleep(backoff)

    raise APIError(f"luma download falhou após 3 tentativas ({url}): {last_exc}")


def encode_base64_ref(local_path: Path) -> dict:
    """Encoda PNG local como ``image_ref`` inline base64.

    Fallback pra quando catbox.moe está indisponível — Luma aceita inline
    base64 com limite total de payload ≈ 50MB. Não funciona pra Wavespeed
    (que exige URL pública).

    Args:
        local_path: caminho local de um PNG/JPG existente.

    Returns:
        Dict no shape ``{"data": "<b64>", "media_type": "image/png"}`` pronto
        pra ser entry de ``image_refs`` em :func:`submit_generation`.

    Raises:
        FileNotFoundError: ``local_path`` não existe.
    """
    p = Path(local_path)
    if not p.exists():
        raise FileNotFoundError(p)

    media_type, _ = mimetypes.guess_type(str(p))
    return {
        "data": base64.b64encode(p.read_bytes()).decode("ascii"),
        "media_type": media_type or "image/png",
    }


# ---------------------------------------------------------------------------
# Canonical aliases (contracts.md) — manter nomes pré-existentes como primários.
# ---------------------------------------------------------------------------
poll_luma = poll
inline_base64_ref = encode_base64_ref


__all__ = [
    "submit_generation",
    "poll",
    "poll_luma",
    "download_output",
    "encode_base64_ref",
    "inline_base64_ref",
]
