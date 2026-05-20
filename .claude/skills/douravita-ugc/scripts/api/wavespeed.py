"""Cliente HTTP para Wavespeed Seedance 2.0 image-to-video (etapa 6 — clips).

Implementa o contrato definido em `references/specs/contracts.md`
(seções `poll_wavespeed`) e `references/orchestrator-spec.md` (Etapa 6 / clips).

Público:

- `submit_clip(image, prompt, duration, aspect_ratio, resolution,
              generate_audio, model_variant) -> pred_id`
  Envia `POST /api/v3/{model_variant}` com body documentado no `MIGRATION.md`.

- `poll(pred_id, timeout, interval) -> dict`
  Polling síncrono em `GET /api/v3/predictions/{pred_id}` até a resposta
  `data.status` cair em `{completed, failed}`. Converte sinal NSFW em
  `NSFWError`; demais falhas viram `APIError`. `PollTimeoutError` quando
  `timeout` estoura.

- `download_clip(url, local_path) -> None`
  Stream-download do MP4 final. Verifica tamanho mínimo (>100KB).

Envelope da resposta Wavespeed (ambos endpoints):

```
{"code": 200, "message": "...", "data": {"id": "...", "status": "...",
                                          "outputs": [...], "error": "..."}}
```

Acessamos sempre via `resp["data"]` — espelha o padrão validado em
`briefing/meta-ads/creatina/generate_wavespeed_batch.py`.
"""

from __future__ import annotations

import logging
import time
from pathlib import Path

import requests

from . import APIError, NSFWError, PollTimeoutError, detect_nsfw
from ..config import WAVESPEED_API_BASE, load_config

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Constantes do cliente
# ---------------------------------------------------------------------------

# Variantes válidas pra `model_variant` (path após /api/v3/).
_VALID_VARIANTS = (
    "bytedance/seedance-2.0/image-to-video",
    "bytedance/seedance-2.0-fast/image-to-video",
    "bytedance/seedance-2.0/reference-to-video",  # NEW (Decisão 14): multi-ref
    "bytedance/seedance-2.0-fast/reference-to-video",  # fast variant
    "kwaivgi/kling-v3.0-std/image-to-video",  # alternativa pra A/B test
    "wavespeed-ai/ltx-2.3/image-to-video",  # LTX-Video 2.3 (Wavespeed hosted)
    "openai/gpt-image-2/text-to-image",  # OpenAI gpt-image-2 text-to-image
)

# Timeout do HTTP request individual (não confundir com `timeout` do poll,
# que é o teto total de espera pela conclusão do job).
_HTTP_TIMEOUT = 75

# Retries pra erros transientes (429 / 5xx).
_MAX_RETRIES = 3
_BACKOFF_BASE = 1.0  # segundos — 1, 2, 4

# Tamanho mínimo aceitável pro MP4 baixado.
_MIN_CLIP_BYTES = 100 * 1024  # 100 KB

# Endpoint dedicado pro gpt-image-2/edit (image-to-image com 1-4 refs).
# Não entra em `_VALID_VARIANTS` porque seu payload difere
# (`images` array em vez de `image` single + sem `prompt-only`).
_GPT_IMAGE_2_EDIT_URL = (
    "https://api.wavespeed.ai/api/v3/openai/gpt-image-2/edit"
)


# ---------------------------------------------------------------------------
# Helpers privados
# ---------------------------------------------------------------------------


def _auth_headers(api_key: str) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }


def _request_id(resp: requests.Response) -> str | None:
    """Extrai request-id pra contexto em logs/erros."""
    return resp.headers.get("X-Request-Id") or resp.headers.get("x-request-id")


def _raise_for_auth(resp: requests.Response) -> None:
    if resp.status_code == 401:
        raise APIError(
            "Wavespeed auth failed; check WAVESPEED_KEY tier >= Silver "
            "(Bronze = 2 jobs concorrentes, insuficiente pra esta pipeline)."
        )


def _sleep_with_retry_after(resp: requests.Response, attempt: int) -> None:
    """Para 429: respeita `Retry-After` se presente, senão usa backoff exponencial."""
    retry_after = resp.headers.get("Retry-After")
    if retry_after:
        try:
            delay = float(retry_after)
        except ValueError:
            delay = _BACKOFF_BASE * (2 ** attempt)
    else:
        delay = _BACKOFF_BASE * (2 ** attempt)
    logger.warning(
        "wavespeed 429 rate-limited; sleeping %.1fs (attempt %d/%d)",
        delay, attempt + 1, _MAX_RETRIES,
    )
    time.sleep(delay)


def _request_with_retries(
    method: str,
    url: str,
    api_key: str,
    *,
    json_body: dict | None = None,
) -> requests.Response:
    """Wrapper que aplica retries para 429 / 5xx e levanta APIError em falhas finais."""
    last_resp: requests.Response | None = None
    for attempt in range(_MAX_RETRIES):
        try:
            resp = requests.request(
                method,
                url,
                headers=_auth_headers(api_key),
                json=json_body,
                timeout=_HTTP_TIMEOUT,
            )
        except requests.RequestException as exc:
            # Network errors: backoff e retry
            if attempt < _MAX_RETRIES - 1:
                delay = _BACKOFF_BASE * (2 ** attempt)
                logger.warning(
                    "wavespeed %s %s network error: %s — retry em %.1fs",
                    method, url, exc, delay,
                )
                time.sleep(delay)
                continue
            raise APIError(f"Wavespeed network error after {_MAX_RETRIES} attempts: {exc}") from exc

        last_resp = resp
        _raise_for_auth(resp)

        if resp.status_code == 429:
            if attempt < _MAX_RETRIES - 1:
                _sleep_with_retry_after(resp, attempt)
                continue
            raise APIError(
                f"Wavespeed rate-limited (429) after {_MAX_RETRIES} attempts; "
                f"request_id={_request_id(resp)}"
            )

        if 500 <= resp.status_code < 600:
            if attempt < _MAX_RETRIES - 1:
                delay = _BACKOFF_BASE * (2 ** attempt)
                logger.warning(
                    "wavespeed %d on %s; retry em %.1fs (attempt %d/%d)",
                    resp.status_code, url, delay, attempt + 1, _MAX_RETRIES,
                )
                time.sleep(delay)
                continue
            raise APIError(
                f"Wavespeed server error {resp.status_code} after {_MAX_RETRIES} "
                f"attempts; request_id={_request_id(resp)}; body={resp.text[:500]}"
            )

        return resp

    # Defensivo — não deveria cair aqui (todos os caminhos acima ou retornam ou raise)
    assert last_resp is not None
    return last_resp


def _parse_json(resp: requests.Response) -> dict:
    try:
        return resp.json()
    except ValueError as exc:
        raise APIError(
            f"Wavespeed response not JSON (status={resp.status_code}): {resp.text[:500]}"
        ) from exc


# ---------------------------------------------------------------------------
# API pública
# ---------------------------------------------------------------------------


def submit_clip(
    image: str,
    prompt: str,
    duration: int = 15,
    aspect_ratio: str = "9:16",
    resolution: str = "720p",
    generate_audio: bool = True,
    model_variant: str = "bytedance/seedance-2.0/image-to-video",
) -> str:
    """Envia um clip pro Seedance 2.0 i2v e devolve o `pred_id`.

    Args:
        image: URL pública da imagem-board fonte (Catbox / R2 / etc).
        prompt: prompt em inglês com diálogo PT-BR inline:
            `... She speaks in Portuguese: "..."`.
        duration: 5, 10 ou 15 segundos (Seedance suporta múltiplos de 5).
        aspect_ratio: `9:16` para Reels/Stories (default).
        resolution: `480p` | `720p` | `1080p` (default `720p`).
        generate_audio: True → áudio sincronizado/lip-sync na mesma chamada.
        model_variant: path após `/api/v3/`. Aceita variante `fast` (-17% custo).

    Returns:
        `pred_id` (`data.id`) — usar em `poll(pred_id)`.

    Raises:
        ValueError: parâmetro inválido (variant fora do whitelist, resolution
            fora do enum, etc).
        APIError: auth falhou, resposta sem `data.id`, ou falha após retries.
    """
    if model_variant not in _VALID_VARIANTS:
        raise ValueError(
            f"model_variant inválido: {model_variant!r}. "
            f"Esperado um de: {_VALID_VARIANTS}"
        )
    if resolution not in {"480p", "720p", "1080p"}:
        raise ValueError(
            f"resolution inválida: {resolution!r}. Esperado 480p|720p|1080p."
        )

    cfg = load_config()
    url = f"{WAVESPEED_API_BASE}/{model_variant}"
    payload = {
        "image": image,
        "prompt": prompt,
        "duration": duration,
        "aspect_ratio": aspect_ratio,
        "resolution": resolution,
        "generate_audio": generate_audio,
    }

    logger.info(
        "wavespeed.submit_clip variant=%s duration=%ds resolution=%s aspect=%s audio=%s",
        model_variant, duration, resolution, aspect_ratio, generate_audio,
    )

    resp = _request_with_retries("POST", url, cfg.wavespeed_key, json_body=payload)
    body = _parse_json(resp)

    if resp.status_code != 200:
        raise APIError(
            f"Wavespeed submit_clip failed (status={resp.status_code}); "
            f"request_id={_request_id(resp)}; "
            f"message={body.get('message') or body.get('error') or str(body)[:300]}"
        )

    data = body.get("data") or {}
    pred_id = data.get("id")
    if not pred_id:
        raise APIError(
            f"Wavespeed submit_clip response missing data.id; "
            f"request_id={_request_id(resp)}; body={str(body)[:500]}"
        )

    logger.info("wavespeed.submit_clip ok pred_id=%s", pred_id)
    return pred_id


def submit_reference_clip(
    first_frame_url: str,
    reference_images: list[str],
    prompt: str,
    duration: int = 15,
    aspect_ratio: str = "9:16",
    resolution: str = "720p",
    generate_audio: bool = True,
    model_variant: str = "bytedance/seedance-2.0/reference-to-video",
) -> str:
    """Multi-ref Seedance 2.0 (Decisão 14). Endpoint NÃO validado em smoke real.

    Diferente de `submit_clip` (single-image i2v):
    - `image` → `first_frame_url` (board K como frame inicial do clip).
    - `reference_images` → lista 1-3 URLs catbox de refs adicionais
      (props, style, environment). Esses refs vão como `reference_image` role.

    Payload otimista (formato flat):
        {
          "prompt": "...",
          "image": "<first_frame>",
          "reference_images": ["<ref1>", "<ref2>"],
          "duration": 15, "aspect_ratio": "9:16", "resolution": "720p",
          "generate_audio": true
        }

    Se 4xx persistente, caller deve fazer fallback pra `submit_clip` single-ref
    e logar warning (ver clips.py _process_one_clip).

    Returns:
        ``pred_id`` (data.id) — usar em poll(pred_id). Polling envelope é idêntico
        ao do submit_clip.

    Raises:
        ValueError: model_variant fora do whitelist, ou reference_images
            fora de [1, 3].
        APIError: 4xx/5xx, response sem data.id.
    """
    if model_variant not in _VALID_VARIANTS:
        raise ValueError(
            f"model_variant inválido: {model_variant!r}. "
            f"Esperado um de: {_VALID_VARIANTS}"
        )
    if resolution not in {"480p", "720p", "1080p"}:
        raise ValueError(
            f"resolution inválida: {resolution!r}. Esperado 480p|720p|1080p."
        )
    if not isinstance(reference_images, list) or not (1 <= len(reference_images) <= 3):
        raise ValueError(
            f"reference_images deve ser lista de 1 a 3 URLs. "
            f"Recebido: {len(reference_images) if isinstance(reference_images, list) else type(reference_images).__name__}"
        )
    for j, u in enumerate(reference_images):
        if not isinstance(u, str) or not u:
            raise ValueError(f"reference_images[{j}] deve ser URL string não-vazia")

    cfg = load_config()
    url = f"{WAVESPEED_API_BASE}/{model_variant}"
    payload = {
        "image": first_frame_url,
        "reference_images": list(reference_images),
        "prompt": prompt,
        "duration": duration,
        "aspect_ratio": aspect_ratio,
        "resolution": resolution,
        "generate_audio": generate_audio,
    }

    logger.info(
        "wavespeed.submit_reference_clip variant=%s refs=%d duration=%ds resolution=%s",
        model_variant, len(reference_images), duration, resolution,
    )

    resp = _request_with_retries("POST", url, cfg.wavespeed_key, json_body=payload)
    body = _parse_json(resp)

    if resp.status_code != 200:
        raise APIError(
            f"Wavespeed submit_reference_clip failed (status={resp.status_code}); "
            f"request_id={_request_id(resp)}; "
            f"message={body.get('message') or body.get('error') or str(body)[:300]}"
        )

    data = body.get("data") or {}
    pred_id = data.get("id")
    if not pred_id:
        raise APIError(
            f"Wavespeed submit_reference_clip response missing data.id; "
            f"request_id={_request_id(resp)}; body={str(body)[:500]}"
        )

    logger.info("wavespeed.submit_reference_clip ok pred_id=%s refs=%d",
                pred_id, len(reference_images))
    return pred_id


def submit_text_to_image(
    prompt: str,
    aspect_ratio: str = "9:16",
    model_variant: str = "openai/gpt-image-2/text-to-image",
    output_format: str = "png",
) -> str:
    """Envia um job text-to-image (ex: OpenAI gpt-image-2) e devolve o `pred_id`.

    Wavespeed endpoint testado e confirmado: POST /api/v3/openai/gpt-image-2/text-to-image
    Polling reusa `poll()` — mesma forma do Seedance/Kling. Response shape igual:
    `data.outputs[0]` é a URL pública (string direto, não `output[0].url` do Luma).

    Custo estimado: ~$0.20/imagem (gpt-image-2 — ajustar quando pricing real
    estiver documentado).

    Note: gpt-image-2 é text-to-image only — sem image refs. Boards perdem
    continuidade visual via ref e dependem exclusivamente do prompt detalhado.

    Args:
        prompt: prompt em inglês descrevendo a imagem.
        aspect_ratio: `9:16` para Reels/Stories (default).
        model_variant: path após `/api/v3/`. Default `openai/gpt-image-2/text-to-image`.
        output_format: `png` (default) | `jpg`.

    Returns:
        `pred_id` (`data.id`) — usar em `poll(pred_id)`.

    Raises:
        ValueError: model_variant inválido.
        APIError: auth falhou, resposta sem `data.id`, ou falha após retries.
    """
    if model_variant not in _VALID_VARIANTS:
        raise ValueError(
            f"model_variant inválido: {model_variant!r}. "
            f"Esperado um de: {_VALID_VARIANTS}"
        )

    cfg = load_config()
    url = f"{WAVESPEED_API_BASE}/{model_variant}"
    payload = {
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
        "output_format": output_format,
    }

    logger.info(
        "wavespeed.submit_text_to_image variant=%s aspect=%s output_format=%s",
        model_variant, aspect_ratio, output_format,
    )

    resp = _request_with_retries("POST", url, cfg.wavespeed_key, json_body=payload)
    body = _parse_json(resp)

    if resp.status_code != 200:
        raise APIError(
            f"Wavespeed submit_text_to_image failed (status={resp.status_code}); "
            f"request_id={_request_id(resp)}; "
            f"message={body.get('message') or body.get('error') or str(body)[:300]}"
        )

    data = body.get("data") or {}
    pred_id = data.get("id")
    if not pred_id:
        raise APIError(
            f"Wavespeed submit_text_to_image response missing data.id; "
            f"request_id={_request_id(resp)}; body={str(body)[:500]}"
        )

    logger.info("wavespeed.submit_text_to_image ok pred_id=%s", pred_id)
    return pred_id


def submit_image_edit(
    prompt: str,
    images: list[str],
    aspect_ratio: str = "9:16",
    output_format: str = "png",
) -> str:
    """Submete um job `gpt-image-2/edit` ao Wavespeed (image-to-image com refs).

    Endpoint validado em smoke 2026-05-19:
    `POST /api/v3/openai/gpt-image-2/edit`. Polling reusa `poll(pred_id)` —
    mesmo envelope `data.id` / `data.outputs[0]` do text-to-image.

    Custo estimado: ~$0.10-0.20 por imagem (a confirmar quando pricing real
    estiver documentado).

    Args:
        prompt: texto descrevendo a ação/cena. ~15-50 palavras (boards.md).
        images: lista de 1-4 URLs públicas usadas como refs. Ordem importa
            (IMAGE1, IMAGE2, ...). `gpt-image-2/edit` preserva identidade da
            primeira ref e produto/objeto da segunda — ver boards.md §Refs.
        aspect_ratio: ``"9:16"`` (default). Aceita os mesmos valores do Luma.
        output_format: ``"png"`` (default) ou ``"jpeg"``.

    Returns:
        ``pred_id`` do job submetido. Polling via ``poll(pred_id)``
        (endpoint do result: ``/api/v3/predictions/<id>/result``).

    Raises:
        ValueError: ``images`` vazio, com mais de 4 entradas, ou contendo
            item não-string.
        APIError: 401, 4xx/5xx após retries; ou response sem ``data.id``.
    """
    if not isinstance(images, list) or len(images) < 1 or len(images) > 4:
        raise ValueError(
            f"images deve ter entre 1 e 4 URLs (recebido: {len(images) if isinstance(images, list) else type(images).__name__})"
        )
    for idx, item in enumerate(images):
        if not isinstance(item, str) or not item:
            raise ValueError(
                f"images[{idx}] deve ser string URL não-vazia (recebido: {type(item).__name__})"
            )

    cfg = load_config()
    payload = {
        "prompt": prompt,
        "images": images,
        "aspect_ratio": aspect_ratio,
        "output_format": output_format,
    }

    logger.info(
        "wavespeed.submit_image_edit images=%d aspect=%s output_format=%s",
        len(images), aspect_ratio, output_format,
    )

    resp = _request_with_retries(
        "POST", _GPT_IMAGE_2_EDIT_URL, cfg.wavespeed_key, json_body=payload
    )
    body = _parse_json(resp)

    if resp.status_code != 200:
        raise APIError(
            f"Wavespeed submit_image_edit failed (status={resp.status_code}); "
            f"request_id={_request_id(resp)}; "
            f"message={body.get('message') or body.get('error') or str(body)[:300]}"
        )

    data = body.get("data") or {}
    pred_id = data.get("id")
    if not pred_id:
        raise APIError(
            f"Wavespeed submit_image_edit response missing data.id; "
            f"request_id={_request_id(resp)}; body={str(body)[:500]}"
        )

    logger.info(
        "wavespeed gpt-image-2/edit submitted: pred_id=%s images=%d",
        pred_id, len(images),
    )
    return pred_id


def poll(
    pred_id: str,
    timeout: int | None = None,
    interval: float | None = None,
) -> dict:
    """Polla `GET /predictions/{pred_id}` até `data.status` terminal.

    Args:
        pred_id: id retornado por `submit_clip`.
        timeout: teto total em segundos. Default = `config.job_timeout` (900s).
        interval: cadência entre polls em segundos. Default =
            `config.wavespeed_poll_interval` (8.0s).

    Returns:
        Response JSON final (envelope completo, incluindo `data.outputs`).

    Raises:
        PollTimeoutError: se `timeout` estourou.
        NSFWError: se `data.status == failed` e o sinal de erro bate em
            heurística NSFW (via `detect_nsfw`). `tier=0` indica que o
            tier real será atribuído pelo caller (`steps/clips.py`) com
            base no histórico de retries.
        APIError: outras falhas — `data` ausente, status `failed` não-NSFW,
            `outputs` vazio quando `completed`, etc.
    """
    cfg = load_config()
    effective_timeout = timeout if timeout is not None else cfg.job_timeout
    effective_interval = interval if interval is not None else cfg.wavespeed_poll_interval

    # NOTE: Wavespeed exige sufixo /result no endpoint de poll (sem ele = 404).
    # Conferido contra briefing/meta-ads/creatina/generate_wavespeed_batch.py.
    url = f"{WAVESPEED_API_BASE}/predictions/{pred_id}/result"
    deadline = time.monotonic() + effective_timeout

    logger.info(
        "wavespeed.poll pred_id=%s timeout=%ds interval=%.1fs",
        pred_id, effective_timeout, effective_interval,
    )

    while True:
        if time.monotonic() >= deadline:
            raise PollTimeoutError(
                f"Wavespeed poll timeout após {effective_timeout}s "
                f"(pred_id={pred_id})"
            )

        resp = _request_with_retries("GET", url, cfg.wavespeed_key)
        body = _parse_json(resp)

        if resp.status_code == 404:
            raise APIError(f"Wavespeed pred_id {pred_id} not found (404)")

        if resp.status_code != 200:
            raise APIError(
                f"Wavespeed poll failed (status={resp.status_code}); "
                f"pred_id={pred_id}; request_id={_request_id(resp)}; "
                f"body={str(body)[:300]}"
            )

        data = body.get("data")
        if not isinstance(data, dict):
            raise APIError(
                f"Wavespeed response missing data field; pred_id={pred_id}; "
                f"body={str(body)[:300]}"
            )

        status = data.get("status")
        logger.debug("wavespeed.poll pred_id=%s status=%s", pred_id, status)

        if status == "completed":
            outputs = data.get("outputs") or []
            if not outputs:
                raise APIError(
                    f"Wavespeed reported completed but outputs empty; "
                    f"pred_id={pred_id}"
                )
            logger.info(
                "wavespeed.poll completed pred_id=%s outputs=%d",
                pred_id, len(outputs),
            )
            return body

        if status == "failed":
            is_nsfw, signal = detect_nsfw("wavespeed", body)
            if is_nsfw:
                raise NSFWError(
                    provider="wavespeed",
                    item_id="<unknown>",  # caller (steps/clips.py) reescreve com clip_k
                    tier=0,                # caller atribui tier baseado no histórico
                    raw_signal=signal,
                    request_id=pred_id,
                )
            raise APIError(
                f"Wavespeed job failed (non-NSFW); pred_id={pred_id}; "
                f"error={data.get('error') or '<no error field>'}"
            )

        # status in {"created", "processing"} ou desconhecido em movimento
        time.sleep(effective_interval)


def download_clip(url: str, local_path: Path) -> None:
    """Stream-download do MP4 para `local_path`. Verifica tamanho > 100KB.

    Wavespeed URLs expiram rapidamente (TTL UNKNOWN, tratado como <24h),
    então essa função é chamada imediatamente após `poll` retornar `completed`.

    Args:
        url: URL pública do clip (de `data.outputs[0]`).
        local_path: destino. Diretórios pais criados se necessário.

    Raises:
        APIError: download falhou ou arquivo resultante é menor que 100KB
            (provavelmente HTML de erro ou arquivo truncado).
    """
    local_path = Path(local_path)
    local_path.parent.mkdir(parents=True, exist_ok=True)

    logger.info("wavespeed.download_clip url=%s → %s", url, local_path)

    try:
        with requests.get(url, stream=True, timeout=_HTTP_TIMEOUT) as resp:
            if resp.status_code != 200:
                raise APIError(
                    f"Wavespeed download failed (status={resp.status_code}) "
                    f"for {url}"
                )
            with local_path.open("wb") as fh:
                for chunk in resp.iter_content(chunk_size=64 * 1024):
                    if chunk:
                        fh.write(chunk)
    except requests.RequestException as exc:
        raise APIError(f"Wavespeed download network error: {exc}") from exc

    size = local_path.stat().st_size
    if size < _MIN_CLIP_BYTES:
        raise APIError(
            f"Wavespeed clip suspeito (size={size}B < {_MIN_CLIP_BYTES}B); "
            f"path={local_path}"
        )

    logger.info("wavespeed.download_clip ok size=%.2fMB", size / 1024 / 1024)


# ---------------------------------------------------------------------------
# Canonical aliases (contracts.md)
# ---------------------------------------------------------------------------
poll_wavespeed = poll


__all__ = [
    "submit_clip",
    "submit_text_to_image",
    "submit_image_edit",
    "poll",
    "poll_wavespeed",
    "download_clip",
]
