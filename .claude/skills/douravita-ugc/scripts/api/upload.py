"""Helper de upload com fallback: tmpup primário, catbox secundário (D12).

Centraliza a lógica de "tenta tmpup; se falhar, usa catbox" para todos os
call-sites do pipeline. Callers que não têm acesso ao ``PipelineState``
(ex.: ``_upload_public`` em steps sem state) podem omitir o parâmetro
``state`` — o fallback ainda ocorre, mas sem log_retry no state.
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..config import Config
    from ..state import PipelineState

logger = logging.getLogger(__name__)


def upload_with_fallback(
    local_path: Path,
    *,
    cfg: "Config",
    state: "PipelineState | None" = None,
    item_id: str = "asset",
) -> str:
    """Upload primário via tmpup; fallback catbox se tmpup falhar.

    Args:
        local_path: arquivo local a fazer upload.
        cfg: Config com ``tmpup_api_key`` e ``catbox_userhash``.
        state: PipelineState opcional — quando fornecido, registra fallback
            em ``state.retry_log`` para auditoria.
        item_id: identificador do asset (para log e retry_log).

    Returns:
        URL pública do asset.

    Raises:
        Exception: se tanto tmpup quanto catbox falharem.
    """
    from . import catbox, tmpup
    from ._retry import RetryExhausted

    if cfg.tmpup_api_key:
        try:
            return tmpup.upload_file(local_path, api_key=cfg.tmpup_api_key)
        except (RetryExhausted, Exception) as exc:
            logger.warning(
                "tmpup upload falhou para %s, usando catbox como fallback: %s",
                item_id,
                exc,
            )
            if state is not None:
                try:
                    state.log_retry(
                        phase="upload",
                        item_id=item_id,
                        attempt=1,
                        error=f"tmpup failed: {exc}",
                        backoff_s=0.0,
                    )
                except Exception:
                    pass  # log_retry não deve travar o pipeline

    # Fallback (ou tmpup_api_key não configurada)
    return catbox.upload_file(local_path, userhash=cfg.catbox_userhash)


__all__ = ["upload_with_fallback"]
