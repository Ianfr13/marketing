"""
Configuração tipada da pipeline UGC Douravita.

Lê variáveis de ambiente (Infisical global project SessionStart hook auto-exporta)
e devolve um `Config` frozen dataclass via `load_config()`.

Env vars canônicos (espelham scripts/.env.example):

- LUMA_AGENTS_API_KEY      auth Lumalabs `uni-1-max` (etapas 3, 5). Obrigatório
                           fora de MOCK_MODE. Vem do Infisical global.
- WAVESPEED_KEY            auth Wavespeed Seedance 2.0 i2v (etapa 6). Obrigatório
                           fora de MOCK_MODE. Vem do Infisical global via
                           SessionStart hook.
- CATBOX_USERHASH          opcional. Vazio/None = upload anônimo em catbox.moe;
                           preenchido = arquivos ficam tied à conta catbox da
                           Douravita. Ver Decisão 6 (references/specs/decisions.md)
                           e host_public_url (references/specs/contracts.md).
- MOCK_MODE                "true" = não consome créditos; "false" = chama API real.
- LUMA_POLL_INTERVAL       segundos entre polls Luma (default 2.0).
- WAVESPEED_POLL_INTERVAL  segundos entre polls Wavespeed (default 8.0).
- MAX_CONCURRENT_IMAGES    paralelismo Luma (default 4).
- MAX_CONCURRENT_VIDEOS    paralelismo Wavespeed (default 8 — exige tier Silver+).
- JOB_TIMEOUT              timeout por job em segundos (default 900).
- NSFW_REBUILD_THRESHOLD   override do threshold de rebuild de prior boards
                           após regen de personagem por NSFW. Default None =
                           orchestrator cai pra floor(N/3) (Decisão 11).

Spec completa: references/orchestrator-spec.md (seção "config.py").
"""

from __future__ import annotations

import os
from dataclasses import dataclass

# ---------------------------------------------------------------------------
# Endpoints fixos das APIs externas (não vêm de env — são constantes do contrato).
# ---------------------------------------------------------------------------

LUMA_API_BASE: str = "https://agents.lumalabs.ai/v1"
WAVESPEED_API_BASE: str = "https://api.wavespeed.ai/api/v3"
CATBOX_API: str = "https://catbox.moe/user/api.php"


class MissingSecretError(Exception):
    """Erro disparado quando um segredo obrigatório está ausente fora de MOCK_MODE.

    A mensagem aponta pro Infisical global project — fonte de verdade dos
    secrets pessoais/credenciais de ferramentas (ver `~/.claude/CLAUDE.md`).
    """


@dataclass(frozen=True)
class Config:
    """Snapshot imutável da configuração da pipeline UGC.

    Construir via `load_config()` — não instanciar diretamente.
    """

    luma_api_key: str
    wavespeed_key: str
    catbox_userhash: str | None
    mock_mode: bool
    luma_poll_interval: float
    wavespeed_poll_interval: float
    max_concurrent_images: int
    max_concurrent_videos: int
    job_timeout: int
    nsfw_rebuild_threshold: int | None
    openrouter_api_key: str | None
    openrouter_model: str
    tmpup_api_key: str | None
    seedance_model: str          # "standard" | "fast"
    ugc_dynamic_prompts: bool    # feature flag — Phase 1 do migration plan


def _parse_bool(raw: str | None, default: bool) -> bool:
    if raw is None or raw == "":
        return default
    return raw.strip().lower() in {"1", "true", "yes", "y", "on"}


def _parse_optional_int(raw: str | None) -> int | None:
    if raw is None or raw.strip() == "":
        return None
    return int(raw)


def _parse_optional_str(raw: str | None) -> str | None:
    if raw is None or raw.strip() == "":
        return None
    return raw.strip()


def load_config(env: dict | None = None) -> Config:
    """Lê `os.environ` (ou dict passado) e devolve um `Config` validado.

    Args:
        env: Mapeamento de env vars. None (default) = usa `os.environ`.
             Passar dict vazio `{}` carrega só os defaults — útil em testes.

    Raises:
        MissingSecretError: se `LUMA_AGENTS_API_KEY` ou `WAVESPEED_KEY`
            faltarem e `MOCK_MODE` não estiver ativo.
    """
    if env is None:
        env = os.environ
    mock_mode = _parse_bool(env.get("MOCK_MODE"), default=False)

    luma_api_key = env.get("LUMA_AGENTS_API_KEY", "").strip()
    wavespeed_key = env.get("WAVESPEED_KEY", "").strip()

    if not mock_mode:
        missing: list[str] = []
        if not luma_api_key:
            missing.append("LUMA_AGENTS_API_KEY")
        if not wavespeed_key:
            missing.append("WAVESPEED_KEY")
        if missing:
            raise MissingSecretError(
                "Env vars ausentes: "
                + ", ".join(missing)
                + ". Esses secrets vivem no Infisical global project "
                "(77c4f0fb-d5b5-427e-9e2c-bf1406c8fc8b, env=dev) e são "
                "auto-exportados pelo SessionStart hook. Verifique o "
                "Infisical ou rode com MOCK_MODE=true pra desenvolvimento."
            )

    return Config(
        luma_api_key=luma_api_key,
        wavespeed_key=wavespeed_key,
        catbox_userhash=_parse_optional_str(env.get("CATBOX_USERHASH")),
        mock_mode=mock_mode,
        luma_poll_interval=float(env.get("LUMA_POLL_INTERVAL", "2.0")),
        wavespeed_poll_interval=float(env.get("WAVESPEED_POLL_INTERVAL", "8.0")),
        max_concurrent_images=int(env.get("MAX_CONCURRENT_IMAGES", "4")),
        max_concurrent_videos=int(env.get("MAX_CONCURRENT_VIDEOS", "8")),
        job_timeout=int(env.get("JOB_TIMEOUT", "900")),
        nsfw_rebuild_threshold=_parse_optional_int(env.get("NSFW_REBUILD_THRESHOLD")),
        openrouter_api_key=_parse_optional_str(env.get("OPENROUTER_API_KEY")),
        openrouter_model=env.get("OPENROUTER_MODEL", "anthropic/claude-sonnet-4.6"),
        tmpup_api_key=_parse_optional_str(env.get("TMPUP_API_KEY")),
        seedance_model=env.get("SEEDANCE_MODEL", "standard"),
        ugc_dynamic_prompts=_parse_bool(env.get("UGC_DYNAMIC_PROMPTS"), default=False),
    )


__all__ = [
    "LUMA_API_BASE",
    "WAVESPEED_API_BASE",
    "CATBOX_API",
    "Config",
    "MissingSecretError",
    "load_config",
]
