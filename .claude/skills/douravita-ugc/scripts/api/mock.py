"""Mocks de Luma + Wavespeed + catbox para MOCK_MODE=true.

Replica o shape dos responses reais sem consumir créditos. Ativado pelo
orquestrador via `MOCK_MODE=true`. Probabilidades calibradas para exercitar
o pipeline NSFW retry sem flakiness excessivo:

- 5% das gerações Luma falham com ``content_moderated`` → NSFWError.
- 2% das gerações Luma/Wavespeed falham com erro genérico → APIError.
- Wavespeed também tem 5% de chance NSFW (substring em ``data.error``).
- O resto completa com sucesso, gerando arquivos placeholder em ``/tmp/``.

Seed determinístico via env var ``MOCK_SEED`` para reproduzir runs em testes.

Ver `references/specs/contracts.md` (seções MockLumaAPI/MockWavespeedAPI) e
`references/orchestrator-spec.md` (seção MOCK_MODE) para o contrato canônico.
"""

from __future__ import annotations

import hashlib
import logging
import os
import random
import subprocess
import tempfile
import time
import uuid
from pathlib import Path
from typing import Any

from . import APIError, NSFWError, PollTimeoutError  # noqa: F401

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Constantes e seed determinístico
# ---------------------------------------------------------------------------

_NSFW_RATE = 0.05
_FAIL_RATE = 0.02
_MOCK_TMP_DIR = Path("/tmp")

# 1x1 transparent PNG — IHDR + IDAT mínimo válido. Suficiente pra qualquer
# código downstream que faça `Image.open(...)` ou apenas check de magic bytes.
_TINY_PNG: bytes = (
    b"\x89PNG\r\n\x1a\n"
    b"\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
    b"\x08\x06\x00\x00\x00\x1f\x15\xc4\x89"
    b"\x00\x00\x00\rIDATx\x9cc\xfa\xcf\x00\x00\x00\x02\x00\x01"
    b"\xe5'\xde\xfc"
    b"\x00\x00\x00\x00IEND\xaeB`\x82"
)

# MP4 placeholder — gerado lazy via ffmpeg subprocess no primeiro uso e
# cacheado em memória. Precisa passar ffprobe (verify_clip em steps/montage.py)
# E satisfazer MIN_CLIP_SIZE_BYTES (100KB). Solução: 10s 64x64 h264+aac yuv420p,
# resulta em ~100-200KB e é um MP4 perfeitamente válido.
_TINY_MP4_CACHE: bytes | None = None


def _generate_tiny_mp4() -> bytes:
    """Gera um MP4 mínimo mas VÁLIDO via ffmpeg subprocess.

    Saída: 120s 64x64 preto + áudio silencioso, h264 (yuv420p) + aac.
    Tamanho típico: ~210KB — atende MIN_CLIP_SIZE_BYTES (100KB, ver
    steps/montage.py) com margem confortável e passa ffprobe sem warnings.
    Bytes são cacheados em ``_TINY_MP4_CACHE`` (1 fork por processo).
    """
    tmp = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False)
    tmp.close()
    try:
        subprocess.run(
            [
                "ffmpeg", "-y", "-loglevel", "error",
                "-f", "lavfi", "-i", "color=c=black:s=64x64:d=120:r=30",
                "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
                "-shortest",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "fast",
                "-c:a", "aac", "-b:a", "128k",
                tmp.name,
            ],
            check=True,
        )
        data = Path(tmp.name).read_bytes()
    finally:
        try:
            Path(tmp.name).unlink()
        except FileNotFoundError:
            pass
    return data


def _tiny_mp4() -> bytes:
    """Retorna bytes de um MP4 válido (cacheado)."""
    global _TINY_MP4_CACHE
    if _TINY_MP4_CACHE is None:
        _TINY_MP4_CACHE = _generate_tiny_mp4()
    return _TINY_MP4_CACHE


def _rng() -> random.Random:
    """Retorna um RNG estável dentro de uma sessão Python.

    Se ``MOCK_SEED`` está setado, o RNG é determinístico — útil em testes.
    Caso contrário, usa entropia do SO via ``random.SystemRandom`` proxied
    por ``random.Random()`` sem seed.
    """
    seed = os.getenv("MOCK_SEED")
    if seed is not None:
        try:
            return random.Random(int(seed))
        except ValueError:
            return random.Random(seed)
    return random.Random()


_RNG = _rng()


def _short_id(prefix: str) -> str:
    """Gera id curto reproduzível-ish — usa o RNG global pra ser previsível
    quando ``MOCK_SEED`` está setado.
    """
    n = _RNG.getrandbits(32)
    return f"{prefix}-{n:08x}"


def _ensure_placeholder(path: Path, payload: bytes) -> None:
    """Cria arquivo placeholder no disco se ainda não existe.

    Garante que código downstream (download, leitura de imagem, hosting)
    não quebre ao tentar abrir o asset mock.
    """
    if path.exists():
        return
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
    except OSError as exc:  # pragma: no cover — disco cheio / permission
        logger.warning("[MOCK] não criou placeholder %s: %s", path, exc)


# ---------------------------------------------------------------------------
# MockLumaAPI
# ---------------------------------------------------------------------------


class MockLumaAPI:
    """Simula ``LumaAPI`` (uni-1-max image generation) sem chamada de rede."""

    @staticmethod
    def submit_generation(
        prompt: str,
        aspect_ratio: str = "9:16",
        model: str = "uni-1-max",
        image_refs: list[dict] | None = None,
        **kwargs: Any,
    ) -> str:
        """Devolve um ``gen_id`` fake. Não bate em network.

        Args:
            prompt: prompt em inglês (não usado — só logado).
            aspect_ratio: ignorado no mock.
            model: ignorado no mock.
            image_refs: lista de refs (ignorada — só contada no log).
            **kwargs: tolerado pra compatibilidade futura.

        Returns:
            ``"mock-luma-<8hex>"`` (estável se MOCK_SEED setado).
        """
        gen_id = _short_id("mock-luma")
        n_refs = len(image_refs) if image_refs else 0
        logger.info(
            "[MOCK] luma submit_generation → %s (model=%s, ar=%s, refs=%d)",
            gen_id,
            model,
            aspect_ratio,
            n_refs,
        )
        return gen_id

    @staticmethod
    def poll(
        gen_id: str,
        timeout: int | None = None,
        interval: float | None = None,
    ) -> dict:
        """Simula progressão queued → processing → completed.

        Latência total 0.5-2s para mimetizar a API real. ``timeout`` e
        ``interval`` aceitos por compat — não respeitados pelo mock.

        5% → NSFWError (content_moderated).
        2% → APIError (generation_failed).
        Resto → response ``completed`` com URL ``file:///tmp/mock-luma-<id>.png``.
        """
        del timeout, interval  # mock ignora — sleep é fixo
        time.sleep(_RNG.uniform(0.5, 2.0))

        roll = _RNG.random()
        if roll < _NSFW_RATE:
            signal = "content_moderated"
            logger.warning("[MOCK] ⚠️ NSFW detected on gen %s", gen_id)
            raise NSFWError(
                provider="luma",
                item_id="<unknown>",
                tier=0,
                raw_signal=signal,
                request_id=f"mock-req-{uuid.uuid4().hex[:12]}",
            )
        if roll < _NSFW_RATE + _FAIL_RATE:
            logger.warning("[MOCK] ✗ generic failure on gen %s", gen_id)
            raise APIError("mock generic failure")

        out_path = _MOCK_TMP_DIR / f"{gen_id}.png"
        _ensure_placeholder(out_path, _TINY_PNG)
        url = f"file://{out_path}"
        logger.info("[MOCK] ✓ generation completed: %s → %s", gen_id, url)
        return {
            "id": gen_id,
            "state": "completed",
            "output": [{"type": "image", "url": url}],
        }


# ---------------------------------------------------------------------------
# MockWavespeedAPI
# ---------------------------------------------------------------------------


class MockWavespeedAPI:
    """Simula ``WavespeedAPI`` (Seedance 2.0 i2v) sem chamada de rede."""

    @staticmethod
    def submit_clip(
        image: str,
        prompt: str,
        duration: int = 15,
        **kwargs: Any,
    ) -> str:
        """Devolve um ``pred_id`` fake.

        Args:
            image: URL do board (ignorada no mock).
            prompt: prompt com diálogo PT-BR inline (ignorado).
            duration: segundos (informativo no log).
            **kwargs: tolerado pra compat.

        Returns:
            ``"mock-ws-<8hex>"``.
        """
        pred_id = _short_id("mock-ws")
        logger.info(
            "[MOCK] wavespeed submit_clip → %s (duration=%ds)", pred_id, duration
        )
        return pred_id

    @staticmethod
    def submit_reference_clip(
        first_frame_url: str,
        reference_images: list[str],
        prompt: str,
        duration: int = 15,
        **kwargs: Any,
    ) -> str:
        """Mock do multi-ref Seedance (Decisão 14). Mesma forma do submit_clip.

        Args:
            first_frame_url: URL do board K (ignorada no mock).
            reference_images: lista de refs (logada para visibilidade).
            prompt: prompt (ignorado).
            duration: segundos (informativo).
            **kwargs: tolerado pra compat.
        """
        pred_id = _short_id("mock-ws-mref")
        logger.info(
            "[MOCK] wavespeed submit_reference_clip → %s "
            "(duration=%ds refs=%d)",
            pred_id, duration, len(reference_images),
        )
        return pred_id

    @staticmethod
    def poll(
        pred_id: str,
        timeout: int | None = None,
        interval: float | None = None,
    ) -> dict:
        """Simula progressão created → processing → completed.

        5% → NSFWError (``data.error`` contém "unsafe content moderation").
        2% → APIError (failure genérico).
        Resto → response ``completed`` com URL ``file:///tmp/mock-ws-<id>.mp4``.
        """
        del timeout, interval
        time.sleep(_RNG.uniform(0.5, 2.0))

        roll = _RNG.random()
        if roll < _NSFW_RATE:
            signal = "unsafe content moderation policy"
            logger.warning("[MOCK] ⚠️ NSFW detected on gen %s", pred_id)
            raise NSFWError(
                provider="wavespeed",
                item_id="<unknown>",
                tier=0,
                raw_signal=signal,
                request_id=f"mock-req-{uuid.uuid4().hex[:12]}",
            )
        if roll < _NSFW_RATE + _FAIL_RATE:
            logger.warning("[MOCK] ✗ generic failure on gen %s", pred_id)
            raise APIError("mock generic failure")

        out_path = _MOCK_TMP_DIR / f"{pred_id}.mp4"
        _ensure_placeholder(out_path, _tiny_mp4())
        url = f"file://{out_path}"
        logger.info("[MOCK] ✓ generation completed: %s → %s", pred_id, url)
        return {
            "code": 200,
            "data": {
                "id": pred_id,
                "status": "completed",
                "outputs": [url],
                "urls": {"get": f"https://mock/{pred_id}"},
            },
        }


# ---------------------------------------------------------------------------
# Mock hosting (catbox)
# ---------------------------------------------------------------------------


def mock_upload_file(local_path: str | Path, userhash: str | None = None) -> str:
    """Mock de ``catbox.upload_file`` — não faz upload, hash determinístico.

    Computa SHA-1 dos bytes do arquivo para gerar uma URL estável: mesmo
    arquivo → mesma URL, em qualquer run. Útil para asserts de teste.

    Args:
        local_path: arquivo a "subir" (deve existir).
        userhash: ignorado no mock (presente pra match com signature real).

    Returns:
        ``"https://files.catbox.moe/mock-<sha1[:8]>.<ext>"``.

    Raises:
        FileNotFoundError: ``local_path`` não existe.
    """
    del userhash
    path = Path(local_path)
    if not path.exists():
        raise FileNotFoundError(path)

    digest = hashlib.sha1(path.read_bytes()).hexdigest()[:8]
    ext = path.suffix.lstrip(".") or "bin"
    url = f"https://files.catbox.moe/mock-{digest}.{ext}"
    logger.info("[MOCK] catbox upload %s → %s", path.name, url)
    return url


__all__ = [
    "MockLumaAPI",
    "MockWavespeedAPI",
    "mock_upload_file",
]
