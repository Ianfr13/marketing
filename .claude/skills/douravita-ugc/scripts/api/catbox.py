"""Cliente HTTP para catbox.moe — upload público de arquivos.

Substitui o antigo `tmpup.py` e quebra a dependência de hosts internos
Google-OAuth-gated. Catbox é o host canônico da skill (Decisão 6 em
`references/specs/decisions.md`): API aberta, sem auth obrigatória,
URLs permanentes (sem TTL), limite 200 MB por arquivo.

Endpoint:
    POST https://catbox.moe/user/api.php
    multipart/form-data com:
      - reqtype=fileupload  (literal)
      - fileToUpload=<binário>
      - userhash=<CATBOX_USERHASH>  (opcional — tied a conta)

Resposta:
    200 OK + corpo plain-text contendo a URL final
    (ex.: "https://files.catbox.moe/abc123.png"). NÃO é JSON.

Política de erros:
    - Arquivo > 200 MB → UploadError imediato.
    - 5xx ou network error → 3 tentativas com backoff exponencial (1s, 2s, 4s).
    - Resposta que não bate `https://files.catbox.moe/<id>.<ext>` → UploadError.

Spec completa: references/specs/contracts.md (seções "host_public_url"
e "Estado atual — catbox.moe é o host canônico").
"""

from __future__ import annotations

import logging
import os
import time
from pathlib import Path

import requests

from . import UploadError

logger = logging.getLogger(__name__)

# NOTE: catbox.moe/user/api.php bloqueia uploads de IPs de datacenter
# ("Invalid uploader" HTTP 412). Litterbox (mesma infra, TTL configurável)
# aceita normalmente. Trocamos pro litterbox como host padrão; uploads
# ficam válidos por até 72h — suficiente pra pipeline + análise pós-run.
# Override via env var: CATBOX_ENDPOINT + CATBOX_RETENTION (1h/12h/24h/72h).
CATBOX_API: str = os.environ.get(
    "CATBOX_ENDPOINT",
    "https://litterbox.catbox.moe/resources/internals/api.php",
)
CATBOX_RETENTION: str = os.environ.get("CATBOX_RETENTION", "72h")  # litterbox-only
MAX_BYTES: int = 200 * 1024 * 1024  # 200 MB hard limit
REQUEST_TIMEOUT: int = 120
_BACKOFF_DELAYS: tuple[int, ...] = (1, 2, 4)

# Detecção MIME por extensão — fallback conservador.
_MIME_BY_EXT: dict[str, str] = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
    ".mp4": "video/mp4",
    ".mov": "video/quicktime",
    ".webm": "video/webm",
    ".m4v": "video/mp4",
}


def _guess_mime(path: Path) -> str:
    """Mapeia extensão → MIME type. Default: application/octet-stream."""
    return _MIME_BY_EXT.get(path.suffix.lower(), "application/octet-stream")


def upload_file(local_path: Path, userhash: str | None = None) -> str:
    """Upload de arquivo público — dispatcher entre tmpup (default) e catbox.

    v3.3 (2026-05-19): Por padrão delega pro tmpup.douravita.com.br quando
    `UPLOAD_PROVIDER` não está set ou está `tmpup` (default), já que litterbox
    estava sendo bloqueado pelo Wavespeed esporadicamente. Mantém compat com
    callers existentes — assinatura `(local_path, userhash=None)` preservada.
    O `userhash` é ignorado em modo tmpup.

    Para forçar catbox/litterbox legacy: `export UPLOAD_PROVIDER=catbox`.

    Args:
        local_path: Caminho de arquivo PNG / MP4 / etc. já gerado em disco.
        userhash: Override de userhash catbox (legacy). Ignorado em modo tmpup.

    Returns:
        URL pública. `https://tmpup.douravita.com.br/d/{id}/{name}` em modo
        tmpup; `https://files.catbox.moe/{id}.{ext}` em modo catbox.

    Raises:
        FileNotFoundError: `local_path` não existe.
        UploadError: provider falhou após retries.
    """
    provider = os.environ.get("UPLOAD_PROVIDER", "tmpup").lower().strip()
    if provider == "tmpup":
        # Import lazy pra evitar ciclo + permitir override em testes.
        from . import tmpup
        return tmpup.upload_file(Path(local_path))

    # Legacy: catbox / litterbox (provider == "catbox" / "litterbox" / qualquer outro)
    return _upload_catbox_legacy(local_path, userhash)


def _upload_catbox_legacy(local_path: Path, userhash: str | None = None) -> str:
    """Implementação legacy do upload via catbox.moe / litterbox.catbox.moe.

    Usado quando `UPLOAD_PROVIDER=catbox` (override explícito). Mantém o
    comportamento original — POST multipart/form-data com reqtype=fileupload.
    """
    p = Path(local_path)
    if not p.exists():
        raise FileNotFoundError(p)

    size = p.stat().st_size
    if size > MAX_BYTES:
        raise UploadError(
            f"{p} excede limite catbox de 200MB ({size / 1024 / 1024:.1f}MB)"
        )

    if userhash is None:
        # Catbox aceita upload anônimo — não exige load_config() (que falha
        # se LUMA_AGENTS_API_KEY estiver ausente, ortogonal ao catbox).
        userhash = os.getenv("CATBOX_USERHASH") or None

    data: dict[str, str] = {"reqtype": "fileupload"}
    if userhash:
        data["userhash"] = userhash
    # Litterbox exige time=<retention>; catbox principal ignora.
    if "litterbox" in CATBOX_API:
        data["time"] = CATBOX_RETENTION

    mime_type = _guess_mime(p)
    last_err: Exception | None = None

    for attempt, delay in enumerate(_BACKOFF_DELAYS, start=1):
        try:
            with p.open("rb") as fh:
                resp = requests.post(
                    CATBOX_API,
                    data=data,
                    files={"fileToUpload": (p.name, fh, mime_type)},
                    timeout=REQUEST_TIMEOUT,
                )
        except requests.RequestException as exc:
            last_err = exc
            logger.warning(
                "catbox upload tentativa %d/%d falhou (network): %s",
                attempt,
                len(_BACKOFF_DELAYS),
                exc,
            )
            time.sleep(delay)
            continue

        if 500 <= resp.status_code < 600:
            last_err = UploadError(
                f"catbox 5xx: HTTP {resp.status_code} — {resp.text[:200]!r}"
            )
            logger.warning(
                "catbox upload tentativa %d/%d retornou 5xx %d; retry em %ds",
                attempt,
                len(_BACKOFF_DELAYS),
                resp.status_code,
                delay,
            )
            time.sleep(delay)
            continue

        if 400 <= resp.status_code < 500:
            raise UploadError(
                f"catbox 4xx: HTTP {resp.status_code} — {resp.text[:500]!r}"
            )

        url = resp.text.strip()
        # Aceita ambos: files.catbox.moe (permanente) e litter.catbox.moe (temporário 72h)
        if not (
            url.startswith("https://files.catbox.moe/")
            or url.startswith("https://litter.catbox.moe/")
        ):
            raise UploadError(f"catbox response inesperado: {url!r}")

        logger.info("catbox upload ok: %s → %s (%d bytes)", p.name, url, size)
        return url

    raise UploadError(
        f"catbox upload falhou após {len(_BACKOFF_DELAYS)} tentativas: {last_err}"
    )


# ---------------------------------------------------------------------------
# Canonical aliases (contracts.md)
# ---------------------------------------------------------------------------
upload_to_catbox = upload_file
host_public_url = upload_file


__all__ = [
    "upload_file",
    "upload_to_catbox",
    "host_public_url",
    "CATBOX_API",
    "MAX_BYTES",
]
