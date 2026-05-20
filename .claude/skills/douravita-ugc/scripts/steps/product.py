"""
Etapa 2 — Upload e hospedagem do produto.

Recebe a imagem local do produto (JPG/PNG), valida (existência, leitura,
tamanho < 200 MB, extensão de imagem suportada) e faz upload para o host
público canônico (catbox.moe). Atualiza o `PipelineState` com `local_path`
+ `public_url` e marca o step `upload` como concluído.

Em `MOCK_MODE=true` o upload real é substituído por `api.mock.mock_upload_file`
— mesma assinatura, devolve URL fake sem consumir rede/créditos.

Spec completa: references/specs/contracts.md (seções "host_public_url"
e "upload_to_catbox") + references/orchestrator-spec.md (Etapa 2).
"""

from __future__ import annotations

import logging
from pathlib import Path

from ..api import UploadError, catbox, mock
from ..api.upload import upload_with_fallback
from ..config import load_config
from ..state import PipelineState

logger = logging.getLogger(__name__)


# Extensões aceitas (alinhado com a docstring do contract — JPG/JPEG/PNG).
_ALLOWED_SUFFIXES: frozenset[str] = frozenset({".jpg", ".jpeg", ".png"})

# Limite do catbox (200 MB) — validado antes do upload pra falhar rápido.
_MAX_BYTES: int = 200 * 1024 * 1024


def _validate_product_file(product_path: Path) -> None:
    """Valida que o arquivo existe, é legível, é imagem suportada e cabe no host.

    Raises:
        FileNotFoundError: arquivo não existe ou não é arquivo regular.
        ValueError: extensão não suportada ou tamanho > 200 MB.
        PermissionError: arquivo sem permissão de leitura.
    """
    if not product_path.exists() or not product_path.is_file():
        raise FileNotFoundError(f"Produto não encontrado: {product_path}")

    suffix = product_path.suffix.lower()
    if suffix not in _ALLOWED_SUFFIXES:
        raise ValueError(
            f"Extensão {suffix!r} não suportada para produto "
            f"(esperado .jpg/.jpeg/.png): {product_path}"
        )

    size = product_path.stat().st_size
    if size <= 0:
        raise ValueError(f"Produto vazio (0 bytes): {product_path}")
    if size > _MAX_BYTES:
        raise ValueError(
            f"Produto excede 200 MB do catbox "
            f"({size / 1024 / 1024:.1f} MB): {product_path}"
        )

    # Sanity check de leitura — sobe PermissionError com contexto se falhar.
    try:
        with product_path.open("rb") as fh:
            fh.read(1)
    except OSError as exc:
        raise PermissionError(f"Não consigo ler {product_path}: {exc}") from exc


def run(state: PipelineState, product_path: Path) -> None:
    """Executa a Etapa 2 do pipeline UGC: upload do produto.

    Valida o arquivo, faz upload (catbox.moe ou mock), persiste a URL pública
    no state e marca o step `upload` como concluído.

    Args:
        state: PipelineState ativo (já criado/carregado pelo orquestrador).
        product_path: Caminho local da imagem do produto (JPG/JPEG/PNG).

    Raises:
        FileNotFoundError: `product_path` não existe.
        ValueError: arquivo inválido (extensão, tamanho 0 ou > 200 MB).
        UploadError: catbox retornou erro irrecuperável após retries.
    """
    cfg = load_config()
    product_path = Path(product_path)

    _validate_product_file(product_path)

    if cfg.mock_mode:
        logger.info("MOCK_MODE ativo — usando mock.mock_upload_file")
        public_url = mock.mock_upload_file(product_path, userhash=cfg.catbox_userhash)
    else:
        public_url = upload_with_fallback(
            product_path, cfg=cfg, state=state, item_id="product"
        )

    if not isinstance(public_url, str) or not public_url:
        raise UploadError(
            f"Upload retornou URL inválida para {product_path}: {public_url!r}"
        )

    state.set_product(local_path=str(product_path), public_url=public_url)

    # Decisão 14 — também sobe extra_refs declarados em boards_overrides[K].
    # Dedup por path (mesmo asset usado em múltiplos boards sobe uma vez).
    _upload_extra_refs(state, cfg)

    state.mark_step("upload")
    logger.info("Produto uploaded: %s", public_url)


def _upload_extra_refs(state: PipelineState, cfg) -> None:
    """Sobe pra catbox todos os extra_refs únicos declarados no briefing.

    Lê de state.state["briefing"]["boards_overrides"][K]["extra_refs"][*] e
    dedupa por `name` (assume mesmo name = mesmo asset). Resolve `path`
    relativo ao briefing.yaml (já feito no load_briefing).

    Idempotente — se state.extra_refs já tem o name, pula.
    """
    briefing = state.state.get("briefing")
    if not isinstance(briefing, dict):
        return
    overrides = briefing.get("boards_overrides") or {}
    if not overrides:
        return

    # extra_refs[*].path JÁ foi resolvido em briefing.load_briefing pra absoluto.
    seen_names: set[str] = set(state.state.get("extra_refs", {}).keys())
    uploaded = 0

    for _key, override in overrides.items():
        if not isinstance(override, dict):
            continue
        extras = override.get("extra_refs") or []
        for ref in extras:
            if not isinstance(ref, dict):
                continue
            name = ref.get("name")
            raw_path = ref.get("path")
            if not name or not raw_path or name in seen_names:
                continue
            ref_path = Path(raw_path)

            if cfg.mock_mode:
                public_url = mock.mock_upload_file(
                    ref_path, userhash=cfg.catbox_userhash
                )
            else:
                if not ref_path.exists():
                    raise FileNotFoundError(
                        f"extra_ref '{name}' não encontrado: {ref_path}"
                    )
                public_url = upload_with_fallback(
                    ref_path, cfg=cfg, state=state, item_id=f"extra_ref:{name}"
                )

            state.set_extra_ref(
                name=name,
                local_path=str(ref_path),
                public_url=public_url,
            )
            seen_names.add(name)
            uploaded += 1
            logger.info("[extra_ref] %s uploaded → %s", name, public_url)

    if uploaded:
        logger.info("Etapa 2: %d extra_ref(s) uploaded", uploaded)


__all__ = ["run"]
