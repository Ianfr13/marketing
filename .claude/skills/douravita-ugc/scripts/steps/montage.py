"""
Etapas 7-9 do pipeline UGC — verify de clips, concat ffmpeg e geracao de SRT.

Spec canonica: references/specs/ffmpeg-contracts.md (fonte de verdade).
Pitfalls cobertos: production-gaps.md §3 (clips corrompidos), §4 (drift de audio),
§6 (SRT estimado vs Whisper).

Fluxo:
    Etapa 7 (run_download) — verifica que cada clip ja baixado em state.clips
        passa no ffprobe (verify_clip). Re-download e responsabilidade de
        steps/clips.py; aqui so e o gate final antes da montagem.
    Etapa 8 (run_montage) — concat dos clip_1..N.mp4 em final.mp4. Escolhe
        fast path (-c copy) se codecs uniformes, fallback re-encode caso
        contrario. Sempre valida o output com verify_clip.
    Etapa 9 (run_srt)     — extrai audio, transcreve via Whisper (se
        instalado) com snap-to-clip-boundary; fallback para SRT estimado
        a partir dos chunks do monologo.

Todas as funcoes deste modulo presumem `ffmpeg` e `ffprobe` no PATH.
"""

from __future__ import annotations

import json
import logging
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Any

from ..state import PipelineState

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Constantes canonicas (ffmpeg-contracts.md)
# ---------------------------------------------------------------------------
CANONICAL_VIDEO_CODEC = "libx264"
CANONICAL_AUDIO_CODEC = "aac"
CANONICAL_RESOLUTION = "1080x1920"  # 9:16 portrait — upscale somente no re-encode
CANONICAL_FPS = 30
CANONICAL_AUDIO_BITRATE = "192k"
CANONICAL_AUDIO_SAMPLE_RATE = 48000
CANONICAL_AUDIO_CHANNELS = 2
CANONICAL_VIDEO_PRESET = "fast"
CANONICAL_VIDEO_CRF = 18

MIN_CLIP_SIZE_BYTES = 100_000
MIN_CLIP_DURATION_S = 3.0

WHISPER_MODEL = "medium"
WHISPER_LANGUAGE = "pt"
WHISPER_AUDIO_SAMPLE_RATE = 16000

DEFAULT_CLIP_DURATION_S = 15

# Tolerancia entre duracao do output e soma das duracoes dos inputs (segundos).
CONCAT_DURATION_TOLERANCE_S = 1.0

# Crossfade default entre clips (xfade=fade + acrossfade). Decisão 15 (2026-05-20):
# 0.3s é o sweet-spot — suaviza hard-cut sem perder timing de fala. Setar pra 0
# (via env XFADE_DURATION_S=0) volta ao concat stream-copy raw. Requer ffmpeg
# 4.3+ pro filtro xfade; se indisponível, cai silenciosamente pro fast/reencode.
XFADE_DEFAULT_S = float(os.environ.get("XFADE_DURATION_S", "0.3"))

# Binário ffmpeg — resolve preguiçoso via _resolve_ffmpeg_bin().
# Ordem de preferência:
#   1. env FFMPEG_BIN (override explícito).
#   2. ~/.cache/douravita-ugc/ffmpeg-static/ffmpeg-*-amd64-static/ffmpeg (cache).
#   3. `ffmpeg` do PATH — se tiver xfade (≥ 4.3), usa.
#   4. Download lazy do static build johnvansickle 7.0+ pra (2).
# Cache global resolved só após primeira chamada.
_FFMPEG_BIN_CACHE: str | None = None
_FFMPEG_STATIC_CACHE_DIR = Path.home() / ".cache" / "douravita-ugc" / "ffmpeg-static"
_FFMPEG_STATIC_URL = (
    "https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz"
)


# ---------------------------------------------------------------------------
# Excecoes
# ---------------------------------------------------------------------------
class MontageError(RuntimeError):
    """Falha em qualquer etapa de montagem (verify, concat, SRT)."""


class ConcatError(MontageError):
    """Falha no concat_clips: ffmpeg retornou ok mas output e invalido,
    ou ffmpeg falhou com stderr capturado.

    Atributos:
      stderr: ffmpeg stderr (truncado a 2KB)
      mode:   "copy" | "reencode" — qual estrategia falhou
      output_path: caminho que ffmpeg escreveu (pode estar parcial)
    """

    def __init__(
        self,
        message: str,
        *,
        stderr: str = "",
        mode: str = "",
        output_path: str = "",
    ) -> None:
        super().__init__(message)
        self.stderr = stderr[-2048:] if stderr else ""
        self.mode = mode
        self.output_path = output_path


# ---------------------------------------------------------------------------
# Helpers internos
# ---------------------------------------------------------------------------
def _run(cmd: list[str], *, check: bool = True, capture: bool = True) -> subprocess.CompletedProcess:
    """Wrapper de subprocess.run com logging consistente."""
    logger.debug("exec: %s", " ".join(cmd))
    return subprocess.run(
        cmd,
        check=check,
        capture_output=capture,
        text=True,
    )


def _format_srt_timestamp(seconds: float) -> str:
    """Formata segundos como HH:MM:SS,mmm (timestamp SRT)."""
    if seconds < 0:
        seconds = 0.0
    total_ms = int(round(seconds * 1000))
    hours, remainder = divmod(total_ms, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    secs, millis = divmod(remainder, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def _srt_block(idx: int, start_s: float, end_s: float, text: str) -> str:
    """Monta um bloco SRT (numero, timestamps, texto, linha em branco)."""
    text = text.strip()
    return (
        f"{idx}\n"
        f"{_format_srt_timestamp(start_s)} --> {_format_srt_timestamp(end_s)}\n"
        f"{text}\n\n"
    )


# ---------------------------------------------------------------------------
# verify_clip
# ---------------------------------------------------------------------------
def verify_clip(path: str | Path) -> tuple[bool, dict[str, Any] | str]:
    """Roda ffprobe num clip e valida que e usavel para concat.

    Retorna (ok, details_or_error).
    On success: details = {duration_s, size_mb, video_codec, audio_codec,
                          width, height, fps, sample_rate}
    On failure: details = string com a causa.
    """
    p = Path(path)
    if not p.exists() or not p.is_file():
        return False, "missing"

    size = p.stat().st_size
    if size < MIN_CLIP_SIZE_BYTES:
        return False, "too small"

    cmd = [
        "ffprobe",
        "-v", "quiet",
        "-print_format", "json",
        "-show_streams",
        "-show_format",
        str(p),
    ]
    try:
        proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
    except FileNotFoundError as exc:
        return False, f"ffprobe missing: {exc}"

    if proc.returncode != 0:
        return False, f"ffprobe failed: {proc.stderr.strip()[:300]}"

    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        return False, f"ffprobe json parse failed: {exc}"

    streams = data.get("streams", []) or []
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if video is None:
        return False, "no video stream"
    if audio is None:
        return False, "no audio stream"

    fmt = data.get("format", {}) or {}
    try:
        duration_s = float(fmt.get("duration") or video.get("duration") or 0.0)
    except (TypeError, ValueError):
        duration_s = 0.0
    if duration_s < MIN_CLIP_DURATION_S:
        return False, "duration too short"

    # fps via r_frame_rate ("30/1") com fallback para avg_frame_rate
    fps = 0.0
    for key in ("r_frame_rate", "avg_frame_rate"):
        raw = video.get(key)
        if not raw or raw == "0/0":
            continue
        try:
            if "/" in raw:
                num, den = raw.split("/", 1)
                den_f = float(den)
                if den_f != 0:
                    fps = float(num) / den_f
                    break
            else:
                fps = float(raw)
                break
        except (TypeError, ValueError):
            continue

    try:
        sample_rate = int(audio.get("sample_rate") or 0)
    except (TypeError, ValueError):
        sample_rate = 0

    details = {
        "duration_s": duration_s,
        "size_mb": size / (1024 * 1024),
        "video_codec": video.get("codec_name", ""),
        "audio_codec": audio.get("codec_name", ""),
        "width": int(video.get("width") or 0),
        "height": int(video.get("height") or 0),
        "fps": fps,
        "sample_rate": sample_rate,
    }
    return True, details


# ---------------------------------------------------------------------------
# detect_codec_mismatch
# ---------------------------------------------------------------------------
def detect_codec_mismatch(
    clip_paths: list[str | Path],
) -> tuple[bool, dict[str, Any]]:
    """Roda verify_clip em cada clip e detecta uniformidade codec/resolucao.

    Retorna (uniform, info). uniform=True so se video_codec, audio_codec,
    resolucao e sample_rate forem singleton sets. fps mismatch e tolerado
    (concat normaliza). Se algum clip falhar no verify_clip, levanta
    RuntimeError — o caller deveria ter validado antes (etapa 7).
    """
    video_codecs: set[str] = set()
    audio_codecs: set[str] = set()
    resolutions: set[tuple[int, int]] = set()
    sample_rates: set[int] = set()
    fps_values: set[float] = set()
    per_clip: list[dict[str, Any]] = []

    for path in clip_paths:
        ok, details = verify_clip(path)
        if not ok:
            raise RuntimeError(f"verify_clip falhou em {path}: {details}")
        assert isinstance(details, dict)
        per_clip.append(details)
        video_codecs.add(details["video_codec"])
        audio_codecs.add(details["audio_codec"])
        resolutions.add((details["width"], details["height"]))
        sample_rates.add(details["sample_rate"])
        fps_values.add(round(float(details["fps"]), 2))

    uniform = (
        len(video_codecs) <= 1
        and len(audio_codecs) <= 1
        and len(resolutions) <= 1
        and len(sample_rates) <= 1
    )
    info = {
        "video_codecs": video_codecs,
        "audio_codecs": audio_codecs,
        "resolutions": resolutions,
        "sample_rates": sample_rates,
        "fps_values": fps_values,
        "per_clip": per_clip,
    }
    return uniform, info


# ---------------------------------------------------------------------------
# concat_clips
# ---------------------------------------------------------------------------
def _build_concat_list(clip_paths: list[Path], dest: Path) -> None:
    """Escreve concat_list.txt no formato exigido pelo demuxer concat."""
    lines = []
    for p in clip_paths:
        abs_path = str(p.resolve()).replace("'", r"'\''")
        lines.append(f"file '{abs_path}'\n")
    dest.write_text("".join(lines), encoding="utf-8")


def _fast_path_cmd(concat_list: Path, output_path: Path) -> list[str]:
    return [
        _resolve_ffmpeg_bin(), "-y",
        "-f", "concat", "-safe", "0",
        "-fflags", "+genpts",
        "-i", str(concat_list),
        "-c", "copy",
        str(output_path),
    ]


_xfade_support_cache: bool | None = None


def _ffmpeg_has_xfade(bin_path: str) -> bool:
    """Roda `<bin> -filters` e verifica se 'xfade' aparece. False em qualquer erro."""
    try:
        proc = subprocess.run(
            [bin_path, "-hide_banner", "-filters"],
            capture_output=True, text=True, timeout=10, check=False,
        )
        return " xfade " in proc.stdout
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
        return False


def _find_cached_static_ffmpeg() -> str | None:
    """Procura ffmpeg static já extraído em _FFMPEG_STATIC_CACHE_DIR."""
    if not _FFMPEG_STATIC_CACHE_DIR.is_dir():
        return None
    # johnvansickle extrai pra ffmpeg-<version>-amd64-static/ffmpeg
    for child in _FFMPEG_STATIC_CACHE_DIR.iterdir():
        candidate = child / "ffmpeg"
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return str(candidate)
    return None


def _download_static_ffmpeg() -> str:
    """Baixa + extrai static ffmpeg 7.0+ pra cache local. Idempotente.

    Returns:
        Path absoluto do binário extraído (com xfade support garantido).

    Raises:
        MontageError: se download falhar e nenhum ffmpeg moderno estiver disponível.
    """
    _FFMPEG_STATIC_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    tar_path = _FFMPEG_STATIC_CACHE_DIR / "ffmpeg-release.tar.xz"

    logger.info(
        "[montage] baixando ffmpeg static (%s) — primeira run, ~80MB",
        _FFMPEG_STATIC_URL,
    )
    try:
        # curl é mais resiliente que urllib pra arquivos grandes em CI
        proc = subprocess.run(
            ["curl", "-fsSL", "--retry", "3", "-o", str(tar_path), _FFMPEG_STATIC_URL],
            capture_output=True, text=True, timeout=300, check=False,
        )
        if proc.returncode != 0:
            raise MontageError(
                f"_download_static_ffmpeg curl falhou (rc={proc.returncode}): "
                f"{proc.stderr.strip()[-300:]}"
            )
        proc = subprocess.run(
            ["tar", "xf", str(tar_path), "-C", str(_FFMPEG_STATIC_CACHE_DIR)],
            capture_output=True, text=True, timeout=120, check=False,
        )
        if proc.returncode != 0:
            raise MontageError(f"_download_static_ffmpeg tar falhou: {proc.stderr}")
    finally:
        try:
            tar_path.unlink()
        except OSError:
            pass

    bin_path = _find_cached_static_ffmpeg()
    if bin_path is None:
        raise MontageError(
            f"_download_static_ffmpeg: extração ok mas binário não encontrado em "
            f"{_FFMPEG_STATIC_CACHE_DIR}"
        )
    if not _ffmpeg_has_xfade(bin_path):
        raise MontageError(
            f"_download_static_ffmpeg: {bin_path} extraído mas não tem xfade — "
            f"mirror diferente do esperado?"
        )
    logger.info("[montage] ffmpeg static instalado: %s", bin_path)
    return bin_path


def _resolve_ffmpeg_bin() -> str:
    """Resolve qual ffmpeg usar. Cached por process.

    Ordem (Decisão 15 — zero setup pro usuário):
      1. env FFMPEG_BIN (override explícito).
      2. Cache local em ~/.cache/douravita-ugc/ffmpeg-static/.
      3. `ffmpeg` do PATH se suporta xfade (sistema moderno).
      4. Download lazy do static 7.0+ pra cache (sem xfade no PATH).

    Sempre retorna um caminho — se download falhar, retorna `ffmpeg` do PATH
    como último recurso (caller cai pro fallback raw sem xfade).
    """
    global _FFMPEG_BIN_CACHE
    if _FFMPEG_BIN_CACHE is not None:
        return _FFMPEG_BIN_CACHE

    # 1. Override explícito
    env_bin = os.environ.get("FFMPEG_BIN")
    if env_bin:
        _FFMPEG_BIN_CACHE = env_bin
        return env_bin

    # 2. Cache local de static download anterior
    cached = _find_cached_static_ffmpeg()
    if cached and _ffmpeg_has_xfade(cached):
        _FFMPEG_BIN_CACHE = cached
        return cached

    # 3. PATH ffmpeg se já moderno (ffmpeg ≥ 4.3)
    if _ffmpeg_has_xfade("ffmpeg"):
        _FFMPEG_BIN_CACHE = "ffmpeg"
        return "ffmpeg"

    # 4. Lazy download static
    try:
        downloaded = _download_static_ffmpeg()
        _FFMPEG_BIN_CACHE = downloaded
        return downloaded
    except MontageError as exc:
        logger.warning(
            "[montage] download static ffmpeg falhou (%s) — usando 'ffmpeg' do PATH "
            "sem xfade. Pipeline completa com concat raw.",
            exc,
        )
        _FFMPEG_BIN_CACHE = "ffmpeg"
        return "ffmpeg"


def _detect_xfade_support() -> bool:
    """Detect if resolved ffmpeg suporta xfade (4.3+). Cached por process."""
    global _xfade_support_cache
    if _xfade_support_cache is not None:
        return _xfade_support_cache
    _xfade_support_cache = _ffmpeg_has_xfade(_resolve_ffmpeg_bin())
    return _xfade_support_cache


def _probe_duration_s(p: Path) -> float:
    """ffprobe duration em segundos. Raises ConcatError em falha."""
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", str(p)],
            capture_output=True, text=True, check=True, timeout=20,
        )
        return float(r.stdout.strip())
    except (subprocess.CalledProcessError, ValueError, subprocess.TimeoutExpired) as exc:
        raise ConcatError(f"_probe_duration_s failed for {p}: {exc}") from exc


def _xfade_cmd(
    clip_paths: list[Path],
    output_path: Path,
    xfade_d: float,
) -> tuple[list[str], float]:
    """Constrói ffmpeg cmd com filter_complex de xfade+acrossfade chain.

    Returns (cmd, expected_duration_s). Re-encode obrigatório (xfade não
    funciona com -c copy). Ordem dos clips importa — cada elo do chain depende
    do anterior.

    Decisão 15 (2026-05-20): xfade=transition=fade (cross-dissolve simétrico).
    Outros transitions (fadeblack, wipeleft, slideup) ficam pra customização futura.
    """
    durations = [_probe_duration_s(p) for p in clip_paths]
    n = len(clip_paths)
    inputs: list[str] = []
    for p in clip_paths:
        inputs += ["-i", str(p)]

    filters: list[str] = []
    v_prev = "[0:v]"
    a_prev = "[0:a]"
    prev_total = durations[0]
    for i in range(1, n):
        v_out = f"[v{i:02d}]" if i < n - 1 else "[vout]"
        a_out = f"[a{i:02d}]" if i < n - 1 else "[aout]"
        offset = prev_total - xfade_d
        filters.append(
            f"{v_prev}[{i}:v]xfade=transition=fade:duration={xfade_d}:"
            f"offset={offset:.3f}{v_out}"
        )
        filters.append(f"{a_prev}[{i}:a]acrossfade=d={xfade_d}{a_out}")
        v_prev = v_out
        a_prev = a_out
        prev_total = prev_total + durations[i] - xfade_d

    cmd = [
        _resolve_ffmpeg_bin(), "-y",
        *inputs,
        "-filter_complex", ";".join(filters),
        "-map", "[vout]",
        "-map", "[aout]",
        "-c:v", CANONICAL_VIDEO_CODEC,
        "-preset", CANONICAL_VIDEO_PRESET,
        "-crf", str(CANONICAL_VIDEO_CRF),
        "-c:a", CANONICAL_AUDIO_CODEC,
        "-b:a", CANONICAL_AUDIO_BITRATE,
        "-ar", str(CANONICAL_AUDIO_SAMPLE_RATE),
        "-ac", str(CANONICAL_AUDIO_CHANNELS),
        "-movflags", "+faststart",
        str(output_path),
    ]
    expected = sum(durations) - (n - 1) * xfade_d
    return cmd, expected


def _reencode_cmd(concat_list: Path, output_path: Path) -> list[str]:
    vf = (
        f"scale={CANONICAL_RESOLUTION.replace('x', ':')}:"
        f"force_original_aspect_ratio=decrease,"
        f"pad={CANONICAL_RESOLUTION.replace('x', ':')}:(ow-iw)/2:(oh-ih)/2:black"
    )
    return [
        _resolve_ffmpeg_bin(), "-y",
        "-f", "concat", "-safe", "0",
        "-fflags", "+genpts",
        "-i", str(concat_list),
        "-c:v", CANONICAL_VIDEO_CODEC,
        "-preset", CANONICAL_VIDEO_PRESET,
        "-crf", str(CANONICAL_VIDEO_CRF),
        "-vf", vf,
        "-r", str(CANONICAL_FPS),
        "-vsync", "cfr",
        "-c:a", CANONICAL_AUDIO_CODEC,
        "-b:a", CANONICAL_AUDIO_BITRATE,
        "-ar", str(CANONICAL_AUDIO_SAMPLE_RATE),
        "-ac", str(CANONICAL_AUDIO_CHANNELS),
        "-async", "1",
        str(output_path),
    ]


def concat_clips(
    clip_paths: list[str | Path],
    output_path: str | Path,
    force_reencode: bool = False,
    xfade_duration_s: float | None = None,
) -> dict[str, Any]:
    """Concatena clips em final.mp4 escolhendo estrategia automaticamente.

    Estratégias (em ordem de preferência):
      1. `xfade` — quando xfade_duration_s > 0 E ffmpeg ≥ 4.3 (suporta filtro
         xfade). Re-encode obrigatório. Resultado: 17 transições suaves entre
         18 clips. Decisão 15 (default 0.3s).
      2. `copy` — fast-path stream-copy quando uniforme e not force_reencode.
         Hard cuts crus entre clips.
      3. `reencode` — fallback canônico (codec mismatch ou force_reencode).

    Args:
        xfade_duration_s: segundos de crossfade entre clips. None = lê env
            XFADE_DURATION_S (default 0.3s). 0 = desliga, vai pra fast/reencode.

    Sempre valida o output com verify_clip antes de retornar.
    """
    if not clip_paths:
        raise ConcatError("concat_clips: lista de clip_paths vazia")

    if xfade_duration_s is None:
        xfade_duration_s = XFADE_DEFAULT_S

    paths = [Path(p) for p in clip_paths]
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    uniform, info = detect_codec_mismatch(paths)

    # Decisão 15: xfade default-on quando suportado. Re-encode obrigatório.
    use_xfade = xfade_duration_s > 0 and len(paths) >= 2 and _detect_xfade_support()
    if xfade_duration_s > 0 and not use_xfade and len(paths) >= 2:
        logger.warning(
            "concat_clips: xfade_duration_s=%.2f mas ffmpeg=%s não suporta "
            "filtro xfade (ffmpeg < 4.3 ou indisponível). Caindo pra concat raw. "
            "Setar FFMPEG_BIN pra binário moderno (ex: static 7.0).",
            xfade_duration_s, _resolve_ffmpeg_bin(),
        )

    use_copy = uniform and not force_reencode and not use_xfade
    if use_xfade:
        mode = "xfade"
    elif use_copy:
        mode = "copy"
    else:
        mode = "reencode"
    logger.info(
        "concat_clips: %d clips, uniform=%s, force_reencode=%s, "
        "xfade_duration_s=%.2f, mode=%s",
        len(paths), uniform, force_reencode, xfade_duration_s, mode,
    )

    expected_duration = sum(float(d["duration_s"]) for d in info["per_clip"])
    if use_xfade:
        expected_duration -= (len(paths) - 1) * xfade_duration_s

    with tempfile.TemporaryDirectory(prefix="ugc_concat_") as tmpdir:
        concat_list = Path(tmpdir) / "concat_list.txt"
        if use_xfade:
            cmd, _exp = _xfade_cmd(paths, output_path, xfade_duration_s)
        else:
            _build_concat_list(paths, concat_list)
            cmd = (
                _fast_path_cmd(concat_list, output_path)
                if use_copy
                else _reencode_cmd(concat_list, output_path)
            )

        start = time.monotonic()
        proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
        elapsed = time.monotonic() - start

        if proc.returncode != 0:
            # Se fast path falhou (ex.: codec mismatch silencioso), tenta
            # uma vez o re-encode automaticamente — a menos que ja fosse re-encode.
            if use_copy:
                logger.warning(
                    "concat fast path falhou (rc=%s), tentando re-encode: %s",
                    proc.returncode, proc.stderr.strip()[-500:],
                )
                mode = "reencode"
                cmd = _reencode_cmd(concat_list, output_path)
                start = time.monotonic()
                proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
                elapsed = time.monotonic() - start

            if proc.returncode != 0:
                raise ConcatError(
                    f"ffmpeg concat falhou (rc={proc.returncode})",
                    stderr=proc.stderr,
                    mode=mode,
                    output_path=str(output_path),
                )

    ok, details = verify_clip(output_path)
    if not ok:
        raise ConcatError(
            f"output do concat invalido: {details}",
            stderr="",
            mode=mode,
            output_path=str(output_path),
        )
    assert isinstance(details, dict)

    actual_duration = float(details["duration_s"])
    drift = abs(actual_duration - expected_duration)
    if expected_duration > 0 and drift > CONCAT_DURATION_TOLERANCE_S:
        # Em fast path, drift > 1s sugere frames perdidos no -c copy.
        # No re-encode, pode acontecer com -async 1 reamostrando aggressivamente.
        logger.warning(
            "concat duration drift: expected=%.2fs, actual=%.2fs, mode=%s",
            expected_duration, actual_duration, mode,
        )
        if mode == "copy":
            raise ConcatError(
                f"duration drift de {drift:.2f}s no fast path (esperado={expected_duration:.2f}, "
                f"obtido={actual_duration:.2f})",
                stderr="",
                mode=mode,
                output_path=str(output_path),
            )

    return {
        "output_path": str(output_path),
        "duration_s": actual_duration,
        "size_mb": float(details["size_mb"]),
        "mode": mode,
        "elapsed_s": elapsed,
        "input_clips": len(paths),
    }


# ---------------------------------------------------------------------------
# extract_audio_for_srt
# ---------------------------------------------------------------------------
def extract_audio_for_srt(video_path: str | Path) -> Path:
    """Extrai trilha de audio em .wav 16kHz mono PCM (formato Whisper)."""
    video_path = Path(video_path)
    if not video_path.exists():
        raise MontageError(f"extract_audio_for_srt: video nao encontrado: {video_path}")

    tmpdir = Path(tempfile.mkdtemp(prefix="ugc_srt_audio_"))
    audio_path = tmpdir / f"{video_path.stem}.wav"

    cmd = [
        _resolve_ffmpeg_bin(), "-y",
        "-i", str(video_path),
        "-vn",
        "-acodec", "pcm_s16le",
        "-ar", str(WHISPER_AUDIO_SAMPLE_RATE),
        "-ac", "1",
        str(audio_path),
    ]
    proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
    if proc.returncode != 0:
        # cleanup defensivo
        shutil.rmtree(tmpdir, ignore_errors=True)
        raise MontageError(
            f"ffmpeg extract audio falhou: {proc.stderr.strip()[-500:]}"
        )

    if not audio_path.exists() or audio_path.stat().st_size == 0:
        shutil.rmtree(tmpdir, ignore_errors=True)
        raise MontageError("extract_audio_for_srt: arquivo .wav vazio")

    return audio_path


# ---------------------------------------------------------------------------
# Whisper SRT
# ---------------------------------------------------------------------------
def _snap_segments_to_boundaries(
    segments: list[dict[str, Any]],
    clip_durations: list[float],
) -> list[dict[str, Any]]:
    """Divide segmentos que cruzam fronteiras de clip (cortes hard cut).

    boundaries = [d_1, d_1+d_2, ..., sum(d)] — pontos de corte cumulativos.
    Para cada segmento [s, e], se existir uma boundary b tal que s < b < e,
    divide em [s, b] e [b, e] (recursivamente, caso atravesse multiplas).
    """
    if not clip_durations:
        return segments

    boundaries: list[float] = []
    acc = 0.0
    for d in clip_durations[:-1]:  # ultima fronteira (fim total) nao interessa
        acc += float(d)
        boundaries.append(acc)

    if not boundaries:
        return segments

    out: list[dict[str, Any]] = []
    queue: list[dict[str, Any]] = list(segments)
    while queue:
        seg = queue.pop(0)
        s = float(seg.get("start", 0.0))
        e = float(seg.get("end", 0.0))
        text = (seg.get("text") or "").strip()
        if e <= s or not text:
            continue

        crossed = next((b for b in boundaries if s < b < e), None)
        if crossed is None:
            out.append({"start": s, "end": e, "text": text})
            continue

        # Divide proporcionalmente ao tempo (proxy aceitavel sem word timestamps).
        ratio = (crossed - s) / (e - s) if (e - s) > 0 else 0.5
        split_idx = max(1, min(len(text) - 1, int(round(len(text) * ratio))))
        # Tenta nao quebrar palavras: ajusta para o espaco mais proximo.
        space_left = text.rfind(" ", 0, split_idx)
        space_right = text.find(" ", split_idx)
        if space_left == -1 and space_right == -1:
            best = split_idx
        elif space_left == -1:
            best = space_right
        elif space_right == -1:
            best = space_left
        else:
            best = space_left if (split_idx - space_left) <= (space_right - split_idx) else space_right
        left_text = text[:best].strip()
        right_text = text[best:].strip()
        if left_text:
            out.append({"start": s, "end": crossed, "text": left_text})
        if right_text:
            # Re-enfileira o lado direito — pode atravessar outra boundary.
            queue.insert(0, {"start": crossed, "end": e, "text": right_text})

    return out


def generate_srt_whisper(
    audio_path: str | Path,
    language: str = "pt",
    clip_durations: list[int] | list[float] | None = None,
) -> str:
    """Roda Whisper no audio extraido e retorna string SRT pronta.

    Aplica snap-to-clip-boundary se clip_durations for passado: nenhum
    segmento atravessa cortes hard cut entre clips.

    Levanta ImportError se whisper nao estiver instalado (caller faz
    fallback para generate_srt_estimated).
    """
    import whisper  # type: ignore  # noqa: F401  # ImportError -> caller fallback

    audio_path = Path(audio_path)
    if not audio_path.exists():
        raise MontageError(f"generate_srt_whisper: audio nao encontrado: {audio_path}")

    logger.info("generate_srt_whisper: carregando modelo %s (language=%s)", WHISPER_MODEL, language)
    try:
        model = whisper.load_model(WHISPER_MODEL)
        result = model.transcribe(
            str(audio_path),
            language=language,
            verbose=False,
            word_timestamps=False,
        )
    except Exception as exc:
        raise MontageError(f"whisper transcribe falhou: {exc}") from exc

    raw_segments = result.get("segments") or []
    segments = [
        {
            "start": float(s.get("start", 0.0)),
            "end": float(s.get("end", 0.0)),
            "text": (s.get("text") or "").strip(),
        }
        for s in raw_segments
        if (s.get("text") or "").strip()
    ]

    if clip_durations:
        segments = _snap_segments_to_boundaries(
            segments, [float(d) for d in clip_durations]
        )

    if not segments:
        logger.warning("generate_srt_whisper: 0 segmentos — audio sem fala detectada")
        return ""

    parts: list[str] = []
    for idx, seg in enumerate(segments, start=1):
        parts.append(_srt_block(idx, seg["start"], seg["end"], seg["text"]))
    return "".join(parts)


# ---------------------------------------------------------------------------
# SRT estimado (fallback sem Whisper)
# ---------------------------------------------------------------------------
def generate_srt_estimated(
    monologue_chunks: list[dict[str, Any]],
    clip_durations: list[int] | list[float],
) -> str:
    """Fallback sem Whisper: estima timing dos chunks linearmente por
    contagem de caracteres dentro da janela [Sum(d<k), Sum(d<=k)] de cada
    clip. Snap implicito: chunks nunca atravessam fronteiras.

    Schema canonico dos chunks (Decisao 5 + prompts/monologue.md):
        ``board_id``        — indice 1-based do clip (campo canonico).
        ``dialogue_pt_br``  — texto PT-BR a transcrever (campo canonico).

    Aceita tambem o schema legacy (``clip_idx``/``text``) como fallback.
    `clip_idx` legacy assumido 1-based pra consistencia com board_id.
    """
    if not clip_durations:
        raise ValueError("generate_srt_estimated: clip_durations vazio")

    durations = [float(d) for d in clip_durations]
    n_clips = len(durations)

    # Agrupar chunks por board_id (canonico, 1-based), normalizando pra 0-based.
    by_clip: dict[int, list[dict[str, Any]]] = {k: [] for k in range(n_clips)}
    for chunk in monologue_chunks:
        raw_k = chunk.get("board_id", chunk.get("clip_idx"))
        try:
            board_id = int(raw_k)
        except (TypeError, ValueError) as exc:
            raise ValueError(
                f"chunk sem board_id/clip_idx valido: {chunk!r}"
            ) from exc
        # Canonico = 1-based; converte pra 0-based pro array interno.
        k = board_id - 1
        if k < 0 or k >= n_clips:
            raise ValueError(
                f"board_id {board_id} fora do range [1, {n_clips}] (chunks={len(monologue_chunks)})"
            )
        text = (chunk.get("dialogue_pt_br") or chunk.get("text") or "").strip()
        if not text:
            continue
        by_clip[k].append({"text": text})

    # Offsets cumulativos por clip.
    offsets: list[float] = [0.0]
    for d in durations:
        offsets.append(offsets[-1] + d)

    parts: list[str] = []
    counter = 1
    for k in range(n_clips):
        chunks_k = by_clip[k]
        if not chunks_k:
            continue
        window_start = offsets[k]
        window_dur = durations[k]
        total_chars = sum(len(c["text"]) for c in chunks_k)
        if total_chars <= 0:
            continue

        cursor = window_start
        for i, c in enumerate(chunks_k):
            share = (len(c["text"]) / total_chars) * window_dur
            seg_start = cursor
            seg_end = seg_start + share
            # Ultimo chunk do clip: garante encerramento exato no boundary.
            if i == len(chunks_k) - 1:
                seg_end = window_start + window_dur
            parts.append(_srt_block(counter, seg_start, seg_end, c["text"]))
            counter += 1
            cursor = seg_end

    return "".join(parts)


# ---------------------------------------------------------------------------
# Etapa 7 — run_download (gate de verificacao)
# ---------------------------------------------------------------------------
def run_download(state: PipelineState, output_dir: Path = Path("./output")) -> None:
    """Etapa 7. Verifica que todos os clips ja baixados (em state.clips)
    passam no verify_clip. Re-download e responsabilidade da steps/clips.py.

    Levanta MontageError com a lista de clips defeituosos.
    """
    output_dir = Path(output_dir)
    clips = state.state.get("clips") or {}
    if not clips:
        raise MontageError("run_download: state.clips vazio — nada para verificar")

    # Ordena por idx numerico (1-based).
    try:
        clip_items = sorted(clips.items(), key=lambda kv: int(kv[0]))
    except ValueError as exc:
        raise MontageError(f"run_download: chave nao numerica em state.clips: {exc}") from exc

    bad: list[dict[str, Any]] = []
    for key, clip in clip_items:
        local_path = clip.get("local_path")
        if not local_path:
            bad.append({"idx": key, "reason": "missing local_path em state"})
            continue
        ok, details = verify_clip(local_path)
        if not ok:
            bad.append({"idx": key, "path": local_path, "reason": details})
        else:
            assert isinstance(details, dict)
            logger.info(
                "verify_clip ok: clip_%s = %.1fs, %.1fMB",
                key, details["duration_s"], details["size_mb"],
            )

    if bad:
        raise MontageError(f"run_download: {len(bad)} clips invalidos: {bad}")

    state.mark_step("download")
    logger.info("run_download: %d clips verificados", len(clip_items))


# ---------------------------------------------------------------------------
# Etapa 8 — run_montage
# ---------------------------------------------------------------------------
FADE_OUT_S: float = 0.5  # v3.2 — fade-out aplicado no fim do final.mp4


def _apply_fadeout(input_path: Path, output_path: Path, fade_s: float, duration_s: float) -> None:
    """Aplica fade-out de ``fade_s`` segundos no final do vídeo + áudio.

    Roda como pass adicional após concat (re-encode forçado, fast path não
    aceita filtros). Sobrescreve ``output_path``.
    """
    start = max(0.0, duration_s - fade_s)
    vf = f"fade=t=out:st={start:.3f}:d={fade_s:.3f}"
    af = f"afade=t=out:st={start:.3f}:d={fade_s:.3f}"
    cmd = [
        _resolve_ffmpeg_bin(), "-y",
        "-i", str(input_path),
        "-vf", vf,
        "-af", af,
        "-c:v", CANONICAL_VIDEO_CODEC,
        "-preset", CANONICAL_VIDEO_PRESET,
        "-crf", str(CANONICAL_VIDEO_CRF),
        "-c:a", CANONICAL_AUDIO_CODEC,
        "-b:a", CANONICAL_AUDIO_BITRATE,
        str(output_path),
    ]
    proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
    if proc.returncode != 0:
        raise MontageError(
            f"_apply_fadeout falhou (rc={proc.returncode}): {proc.stderr.strip()[-400:]}"
        )


def run_montage(state: PipelineState, output_dir: Path = Path("./output")) -> None:
    """Etapa 8. Concat dos clips em output/final.mp4 + fade-out 0.5s nos
    últimos 0.5s do vídeo. Registra em state.final_video.local_path."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    clips = state.state.get("clips") or {}
    if not clips:
        raise MontageError("run_montage: state.clips vazio")

    try:
        ordered = sorted(clips.items(), key=lambda kv: int(kv[0]))
    except ValueError as exc:
        raise MontageError(f"run_montage: chave nao numerica em state.clips: {exc}") from exc

    clip_paths: list[Path] = []
    for key, clip in ordered:
        local = clip.get("local_path")
        if not local:
            raise MontageError(f"run_montage: clip {key} sem local_path")
        p = Path(local)
        if not p.exists():
            raise MontageError(f"run_montage: clip {key} nao existe em disco: {p}")
        clip_paths.append(p)

    # Pass 1 — concat pra arquivo intermediário.
    intermediate_path = output_dir / "final.preFade.mp4"
    result = concat_clips(clip_paths, intermediate_path)
    logger.info(
        "run_montage: concat mode=%s, elapsed=%.1fs, duration=%.1fs, size=%.1fMB",
        result["mode"], result["elapsed_s"], result["duration_s"], result["size_mb"],
    )

    # Pass 2 — fade-out 0.5s no final do vídeo + áudio (v3.2).
    final_path = output_dir / "final.mp4"
    _apply_fadeout(intermediate_path, final_path, FADE_OUT_S, float(result["duration_s"]))
    try:
        intermediate_path.unlink()
    except OSError:
        pass

    # Verify do final após fade pass.
    ok, details = verify_clip(final_path)
    if not ok:
        raise MontageError(f"run_montage: final.mp4 inválido após fade-out: {details}")
    assert isinstance(details, dict)
    logger.info(
        "run_montage: fade-out aplicado (%.2fs); duration=%.1fs, size=%.1fMB",
        FADE_OUT_S, details["duration_s"], details["size_mb"],
    )

    final_video = state.state.get("final_video") or {}
    final_video["local_path"] = str(final_path)
    final_video["mode"] = result["mode"] + "+fadeout"
    final_video["duration_s"] = float(details["duration_s"])
    final_video["size_mb"] = float(details["size_mb"])
    state.state["final_video"] = final_video
    state.mark_step("montage")


# ---------------------------------------------------------------------------
# Etapa 9 — run_srt
# ---------------------------------------------------------------------------
def _clip_durations_from_state(state: PipelineState) -> list[float]:
    """Le duracoes dos clips do state (via verify_clip ao vivo) — fallback
    para DEFAULT_CLIP_DURATION_S se o probe falhar por algum motivo."""
    clips = state.state.get("clips") or {}
    try:
        ordered = sorted(clips.items(), key=lambda kv: int(kv[0]))
    except ValueError:
        ordered = list(clips.items())

    durations: list[float] = []
    for _, clip in ordered:
        local = clip.get("local_path")
        if local:
            ok, details = verify_clip(local)
            if ok and isinstance(details, dict):
                durations.append(float(details["duration_s"]))
                continue
        durations.append(float(DEFAULT_CLIP_DURATION_S))
    return durations


def run_srt(
    state: PipelineState,
    output_dir: Path = Path("./output"),
    language: str = "pt",
) -> None:
    """Etapa 9. Gera output/subs.srt a partir do audio do final.mp4.

    Tenta Whisper; se ImportError, fallback para generate_srt_estimated
    com os chunks do monologo. Em qualquer caso escreve o arquivo SRT
    (mesmo vazio) e marca step="srt".
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    final = state.state.get("final_video") or {}
    final_local = final.get("local_path")
    if not final_local:
        raise MontageError("run_srt: final_video.local_path ausente (rode run_montage antes)")
    final_path = Path(final_local)
    if not final_path.exists():
        raise MontageError(f"run_srt: final.mp4 nao existe em disco: {final_path}")

    srt_path = output_dir / "subs.srt"
    clip_durations = _clip_durations_from_state(state)
    srt_text = ""
    used_whisper = False

    audio_path: Path | None = None
    try:
        audio_path = extract_audio_for_srt(final_path)
        srt_text = generate_srt_whisper(
            audio_path,
            language=language,
            clip_durations=clip_durations,
        )
        used_whisper = True
    except ImportError:
        logger.info("run_srt: whisper indisponivel — usando SRT estimado")
        monologue = state.state.get("monologue") or {}
        chunks = monologue.get("chunks") or []
        if not chunks:
            raise MontageError(
                "run_srt: whisper indisponivel e state.monologue.chunks vazio — sem fallback"
            )
        if not clip_durations:
            n_clips = len(state.state.get("clips") or {})
            clip_durations = [float(DEFAULT_CLIP_DURATION_S)] * n_clips
        srt_text = generate_srt_estimated(chunks, clip_durations)
    finally:
        if audio_path is not None:
            # Cleanup do tempdir criado por extract_audio_for_srt.
            shutil.rmtree(audio_path.parent, ignore_errors=True)

    # UTF-8 sem BOM — caracteres acentuados PT-BR quebram em players com BOM.
    with open(srt_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(srt_text)

    final_video = state.state.get("final_video") or {}
    final_video["srt_path"] = str(srt_path)
    final_video["srt_engine"] = "whisper" if used_whisper else "estimated"
    state.state["final_video"] = final_video
    state.mark_step("srt")
    logger.info(
        "run_srt: %s gerado (%d bytes, engine=%s)",
        srt_path, len(srt_text.encode("utf-8")), final_video["srt_engine"],
    )


__all__ = [
    # Excecoes
    "ConcatError",
    "MontageError",
    # Constantes canonicas
    "CANONICAL_VIDEO_CODEC",
    "CANONICAL_AUDIO_CODEC",
    "CANONICAL_RESOLUTION",
    "CANONICAL_FPS",
    "CANONICAL_AUDIO_BITRATE",
    "CANONICAL_AUDIO_SAMPLE_RATE",
    "CANONICAL_AUDIO_CHANNELS",
    # Helpers
    "verify_clip",
    "detect_codec_mismatch",
    "concat_clips",
    "extract_audio_for_srt",
    "generate_srt_whisper",
    "generate_srt_estimated",
    # Public API (etapas 7-9)
    "run_download",
    "run_montage",
    "run_srt",
]
