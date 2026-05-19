# ffmpeg-contracts.md — Contratos das funções de montagem e SRT

Spec das funções que vivem em `scripts/steps/montage.py` e cobrem **etapa 7** (download/verify), **etapa 8** (concat) e **etapa 9** (SRT) do pipeline. Resolve os gaps de produção identificados em [`references/production-gaps.md`](../production-gaps.md) §3, §4 e §6 (drift de áudio, codec mismatch no `-c copy`, SRT estimado vs Whisper).

Toda a montagem assume que existe um `output_dir` com `clip_1.mp4 … clip_N.mp4` baixados via `download_clip` e que cada um já passou pelo `verify_clip` da etapa 7. Esta spec é a fonte de verdade para a implementação — qualquer divergência em `montage.py` é bug.

---

## Constantes canônicas

```python
# Parâmetros de re-encode canônicos (etapa 8 — fallback path)
CANONICAL_VIDEO_CODEC = "libx264"
CANONICAL_AUDIO_CODEC = "aac"
CANONICAL_RESOLUTION = "1080x1920"   # 9:16 portrait — upscale do 720p do Seedance
CANONICAL_FPS = 30
CANONICAL_AUDIO_BITRATE = "192k"
CANONICAL_AUDIO_SAMPLE_RATE = 48000  # uniforme em todos os clips — evita drift no concat
CANONICAL_VIDEO_PRESET = "fast"
CANONICAL_VIDEO_CRF = 18             # quase visualmente lossless

# Critérios de pass do verify_clip
MIN_CLIP_SIZE_BYTES = 100_000        # < 100KB = arquivo corrompido ou HTML de erro
MIN_CLIP_DURATION_S = 3.0            # clip Seedance é 15s; <3s = truncado

# Whisper
WHISPER_MODEL = "medium"             # bom equilíbrio acurácia/velocidade para PT-BR
WHISPER_LANGUAGE = "pt"
WHISPER_AUDIO_SAMPLE_RATE = 16000    # Whisper requer 16kHz mono PCM
```

### Decisão: 720p in, 1080p out

O Seedance 2.0 entrega **720p** (1280×720 ou 720×1280 em 9:16) — escolhido por custo (~$3.00 vs ~$5.00 por clip 15s). No fast path (`-c copy`) o final mantém 720p. No fallback path (re-encode) **upscale para 1080×1920** usando o filtro abaixo. Isso unifica o output em 1080p quando o re-encode é necessário (codec mismatch ou usuário forçou), sem custar nada além do tempo de CPU já consumido.

Filtro de scale + pad canônico:

```
scale=1080:1920:force_original_aspect_ratio=decrease,
pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black
```

### Decisão: drift de áudio

O drift de áudio (descrito em `production-gaps.md` §4 e `source/gaps_tecnicos_producao.md`) acontece quando clips concatenados têm sample rates diferentes OU o ffmpeg interpreta timestamps inconsistentes entre containers. Mitigações **obrigatórias** no fallback de re-encode:

1. **Sample rate uniforme:** `-ar 48000` em todos os clips antes do concat.
2. **Re-sync de timestamps:** `-async 1` no comando de re-encode (resample mínimo se necessário) **ou** `-vsync cfr` + `-r 30` (frame rate constante).
3. **Reset de timestamps no concat:** flag `-fflags +genpts` no demuxer concat.

Combinação testada (do `production-gaps.md`): `-c:v libx264 -preset fast -crf 18 -c:a aac -ar 48000 -ac 2 -vsync cfr -r 30`.

---

## `verify_clip(path) → (bool, dict | str)`

```python
def verify_clip(path: str | Path) -> tuple[bool, dict | str]:
    """Run ffprobe on a clip and validate it is usable for concat.

    Returns (ok, details_or_error).
    On success: details = {duration_s, size_mb, video_codec, audio_codec,
                          width, height, fps, sample_rate}
    On failure: details = error string ("missing", "too small",
                          "ffprobe failed", "no video stream",
                          "no audio stream", "duration too short").
    """
```

**Comportamento.** Roda `ffprobe -v quiet -print_format json -show_streams -show_format <path>` e valida que o arquivo é um vídeo MP4 válido com pelo menos 1 video stream + 1 audio stream, tamanho ≥ `MIN_CLIP_SIZE_BYTES` e duração ≥ `MIN_CLIP_DURATION_S`. Usado em etapa 7 (gate antes de aceitar download) e em etapa 8 (gate antes de concat e gate do output final).

**Inputs.** `path`: caminho local para o `.mp4`. **Outputs.** Tupla. **Não levanta exceção** — falhas viram `(False, str)` para que o caller decida re-download ou fail-fast.

**Edge cases.**
- Arquivo inexistente → `(False, "missing")`
- HTML de página de erro com 200 OK no curl (URL CloudFront expirada que serviu HTML) → tamanho geralmente < 100KB → `(False, "too small")`
- Arquivo MP4 truncado (download interrompido) → `ffprobe` retorna exit code ≠ 0 → `(False, "ffprobe failed: <stderr>")`
- Clip Seedance que voltou só com áudio (raro mas observado em falhas silenciosas) → `(False, "no video stream")`
- Clip sem áudio (Seedance pode entregar isso quando `generate_audio` falha) → `(False, "no audio stream")` — etapa 9 depende do áudio.

**Exemplo de uso.**

```python
# Comando ffprobe equivalente:
# ffprobe -v quiet -print_format json -show_streams -show_format clip_1.mp4
ok, details = verify_clip("output/clip_1.mp4")
if not ok:
    raise RuntimeError(f"clip_1 inválido: {details}")
print(f"clip_1: {details['duration_s']:.1f}s, {details['size_mb']:.1f}MB")
```

---

## `detect_codec_mismatch(clip_paths) → (bool, dict)`

```python
def detect_codec_mismatch(
    clip_paths: list[str | Path],
) -> tuple[bool, dict]:
    """Run verify_clip on each clip and detect codec/resolution uniformity.

    Returns (uniform, info) where:
      uniform = True iff all clips share the same video_codec, audio_codec,
                resolution AND sample_rate (the 4 dimensions that break
                `-c copy` concat).
      info    = {
        "video_codecs":  set[str],
        "audio_codecs":  set[str],
        "resolutions":   set[tuple[int, int]],
        "sample_rates":  set[int],
        "fps_values":    set[float],
        "per_clip":      list[dict],  # the verify_clip details per clip
      }
    """
```

**Comportamento.** Driver multi-clip. Roda `verify_clip` em cada path e agrega as 5 dimensões críticas. Considera **uniform** apenas se as 4 primeiras forem singleton sets — `fps` é tolerável (concat normaliza), mas codec/resolução/sample-rate **quebram** o `-c copy`. Usado por `concat_clips` para decidir entre fast path e fallback path.

**Inputs.** Lista de paths (geralmente `[output_dir/clip_1.mp4, ..., clip_N.mp4]`). **Outputs.** Tupla. **Raises** `RuntimeError` se algum clip falhar no `verify_clip` — o caller deve ter validado em etapa 7.

**Edge cases.**
- Lista vazia → `(True, {...})` com sets vazios (não é erro — `concat_clips` decide).
- Um clip único → sempre `uniform=True`.
- Codecs equivalentes com nomes diferentes (`h264` vs `avc1`) — ffprobe normaliza para `h264` em ambos. Não tratamos como caso especial.

**Exemplo.**

```python
uniform, info = detect_codec_mismatch([
    "output/clip_1.mp4", "output/clip_2.mp4", "output/clip_3.mp4"
])
if not uniform:
    print(f"Mismatch detected: codecs={info['video_codecs']}, "
          f"resolutions={info['resolutions']}")
```

---

## `concat_clips(clip_paths, output_path, force_reencode=False) → dict`

```python
def concat_clips(
    clip_paths: list[str | Path],
    output_path: str | Path,
    force_reencode: bool = False,
) -> dict:
    """Concatenate clips into final mp4 using ffmpeg, choosing strategy
    automatically based on codec uniformity.

    Strategy:
      1. detect_codec_mismatch(clip_paths)
      2. If uniform AND not force_reencode → FAST PATH (`-c copy`, ~5s for 220s)
      3. Else                              → FALLBACK PATH (re-encode, ~2-5min)
      4. Validate output with verify_clip before returning

    Returns: {
      "output_path": str,
      "duration_s": float,
      "size_mb": float,
      "mode": "copy" | "reencode",
      "elapsed_s": float,
      "input_clips": int,
    }
    Raises: ConcatError on validation failure of output (output exists
            but verify_clip fails — indicates ffmpeg succeeded silently
            with a broken file, the worst failure mode).
    """
```

**Comportamento.** Gera um arquivo `concat_list.txt` em diretório temporário com `file '<abs_path>'` por linha (uma por clip, na ordem da lista). Roda `ffmpeg -f concat -safe 0 -i concat_list.txt [stratégia] <output>`. **Sempre** valida o output com `verify_clip` antes de retornar — se ffmpeg retornar 0 mas o arquivo for inválido (caso mais traiçoeiro de `-c copy` com mismatch silencioso), levanta `ConcatError`.

### Fast path (`-c copy`)

```bash
# Equivalente bash do fast path:
ffmpeg -y -f concat -safe 0 -fflags +genpts \
  -i concat_list.txt \
  -c copy \
  output/final.mp4
```

- `-safe 0`: obrigatório para paths absolutos no concat_list (default ffmpeg rejeita).
- `-fflags +genpts`: regenera PTS — evita drift acumulado entre clips com timestamps inconsistentes.
- `-c copy`: stream copy, sem re-encode. ~5s para 220s de vídeo final.

### Fallback path (re-encode canônico)

```bash
# Equivalente bash do fallback (drift de áudio + codec normalization):
ffmpeg -y -f concat -safe 0 -fflags +genpts \
  -i concat_list.txt \
  -c:v libx264 -preset fast -crf 18 \
  -vf "scale=1080:1920:force_original_aspect_ratio=decrease,\
       pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black" \
  -r 30 -vsync cfr \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -async 1 \
  output/final.mp4
```

- `-vsync cfr -r 30`: frame rate constante 30fps — necessário para sync estável de áudio em vídeo longo.
- `-async 1`: resample mínimo do áudio para alinhar com o vídeo — combate drift acumulado.
- `-ar 48000 -ac 2`: sample rate + canais uniformes em todos os clips.
- Upscale via filtro `scale+pad` para `CANONICAL_RESOLUTION` quando re-encode acontecer (decisão acima — 720p in, 1080p out apenas no fallback).

**Inputs.** Lista de paths, path de output, flag opcional. **Outputs.** Dict de telemetria. **Raises** `ConcatError` (subclasse `RuntimeError`) se: (a) ffmpeg retornar ≠ 0; (b) output não passar no `verify_clip`; (c) duração do output divergir > 1s da soma das durações dos inputs (sintoma de frames perdidos no copy).

**Edge cases.**
- Apenas 1 clip de entrada → ainda passa pelo demuxer concat (ffmpeg aceita); fast path normalmente possível.
- Codec exótico que `libx264` rejeita no input (raro com Seedance) → ffmpeg falha no fallback; surfaça o stderr no `ConcatError`.
- Disk full durante encode → ffmpeg falha; o caller (orchestrator) checa `shutil.disk_usage` no preflight (ver `production-gaps.md` §8).
- `force_reencode=True` quando os clips JÁ são uniformes e o usuário só quer upscale 720p→1080p ou normalizar áudio drift suspeito.

**Exemplo.**

```python
result = concat_clips(
    [f"output/clip_{k}.mp4" for k in range(1, 16)],
    "output/final.mp4",
)
print(f"Mode: {result['mode']}, took {result['elapsed_s']:.1f}s, "
      f"{result['size_mb']:.1f}MB")
# → "Mode: copy, took 4.8s, 178.3MB"  (fast path, happy case)
# → "Mode: reencode, took 184.2s, 215.6MB"  (mismatch fallback)
```

---

## `extract_audio_for_srt(video_path) → Path`

```python
def extract_audio_for_srt(video_path: str | Path) -> Path:
    """Extract audio track to .wav (16kHz mono PCM) for Whisper.

    Returns absolute Path to the .wav in a temp dir managed by tempfile.
    Caller is responsible for cleanup (or use a contextmanager wrapper).
    """
```

**Comportamento.** Roda ffmpeg para extrair áudio do final.mp4 num formato que Whisper consome diretamente: 16kHz mono PCM 16-bit. Arquivo grande (`~30MB/min`) mas Whisper exige isso.

```bash
# Equivalente:
ffmpeg -y -i final.mp4 -vn -acodec pcm_s16le -ar 16000 -ac 1 audio.wav
```

**Inputs.** Path do vídeo final. **Outputs.** Path da .wav em `tempfile.gettempdir()`. **Raises** `RuntimeError` se ffmpeg falhar.

**Edge cases.**
- Vídeo sem áudio → ffmpeg gera .wav vazio; caller deve `verify_clip` antes (que já checa audio stream).
- Disco temp cheio → ffmpeg falha; preflight cobre.

---

## `generate_srt_whisper(audio_path, language="pt") → str`

```python
def generate_srt_whisper(
    audio_path: str | Path,
    language: str = "pt",
) -> str:
    """Run Whisper on extracted audio and return SRT-formatted string.

    Whisper segments don't cleanly align with clip boundaries — segments
    that straddle a clip cut must be split at the boundary (snap to nearest
    clip boundary if a segment crosses one). This avoids subtitles that
    span hard cuts and confuse the reader.
    """
```

**Comportamento.** Carrega `WHISPER_MODEL` (`medium`), transcreve em `WHISPER_LANGUAGE` (`pt`), pega `result["segments"]`, formata SRT (UTF-8 sem BOM, timestamps `HH:MM:SS,mmm`). Antes de formatar, **snap to clip boundary**: se um segmento Whisper `[start, end]` cruzar uma fronteira de clip (offset acumulado conhecido pela duração de cada clip), divide o segmento em dois com `end = boundary` e `start = boundary` no próximo. Isso requer passar `clip_durations` para o snap — assinatura completa pode aceitar `clip_durations: list[float] | None = None` (None desliga o snap).

**Inputs.** Path do .wav extraído (de `extract_audio_for_srt`). **Outputs.** String SRT pronta para `open(srt_path, "w").write(s)`. **Raises** `ImportError` se whisper não estiver instalado (caller faz fallback para `generate_srt_estimated`); `RuntimeError` em falha de transcrição.

**Edge cases.**
- Áudio só com ruído ambiente (Seedance falhou em gerar fala) → Whisper retorna 0 segmentos → SRT vazio (header só); caller deve avisar mas não falhar.
- Whisper segmenta longe demais (segmentos > 8s) — quebra ruim de leitura. Mitigação opcional: pós-processar segmentos longos quebrando por word-boundary do `result["words"]` se disponível no modo `word_timestamps=True`.
- Encoding: SRT em PT-BR DEVE ser UTF-8 **sem BOM**. Caracteres acentuados quebram em players (VLC, ffmpeg burn-in) se vier com BOM.

---

## `generate_srt_estimated(monologue_chunks, clip_durations) → str`

```python
def generate_srt_estimated(
    monologue_chunks: list[dict],
    clip_durations: list[int | float],
) -> str:
    """Fallback when Whisper not installed: estimate timing from monologue
    chunks + clip durations (no transcription).

    Each chunk maps to its clip's duration window; within the window,
    distribution is LINEAR over the chunk's text length (longer text ->
    longer segment). Snap segment boundaries to clip boundaries (segments
    never cross a hard cut).

    Format of monologue_chunks: list of dicts like
      {"clip_idx": 0, "text": "Olha o que mudou na minha vida."}
    """
```

**Comportamento.** Para cada clip `k` de duração `d_k`, agrupa todos os chunks com `clip_idx == k` e divide a janela `[Σ d_{j<k}, Σ d_{j≤k}]` proporcionalmente ao número de **caracteres** de cada chunk (proxy razoável para duração da fala em PT-BR, sem fonemas). Gera SRT pronto. Inferior ao Whisper porque assume que a fala do Seedance bate exatamente com o monólogo escrito (não bate — ver `production-gaps.md` §6) mas é o fallback aceitável quando o usuário não quer instalar Whisper.

**Inputs.** Chunks do monólogo (output da etapa 4), durações por clip (15.0 para cada clip Seedance no setup padrão). **Outputs.** String SRT. **Raises** `ValueError` se algum chunk apontar para `clip_idx` fora do range de `clip_durations`.

**Edge cases.**
- Clip sem nenhum chunk (slot puramente físico, sem fala) → janela vazia no SRT, próximo clip recebe seu próprio range normalmente.
- Chunk com texto vazio → ignora; não gera linha SRT vazia.
- Soma das durações pode não bater com a duração real do final.mp4 (drift residual de ~0.5s/clip). Tolerável no SRT estimado — quem precisa de precisão sub-segundo usa Whisper.

**Exemplo.**

```python
chunks = [
    {"clip_idx": 0, "text": "Olha o que mudou na minha vida."},
    {"clip_idx": 1, "text": "Eu não acreditava no início."},
    # ...
]
durations = [15, 15, 15]  # 3 clips
srt = generate_srt_estimated(chunks, durations)
Path("output/subs_estimated.srt").write_text(srt, encoding="utf-8")
```

---

## Fluxo integrado (etapa 7 → 8 → 9)

```python
# Etapa 7 — download + verify (gate cedo, antes da montagem)
for k in range(1, n_boards + 1):
    download_clip(state.clip_url(k), f"output/clip_{k}.mp4")
    ok, details = verify_clip(f"output/clip_{k}.mp4")
    if not ok:
        raise RuntimeError(f"clip_{k} inválido: {details}")

# Etapa 8 — concat (escolhe fast/fallback automaticamente)
result = concat_clips(
    [f"output/clip_{k}.mp4" for k in range(1, n_boards + 1)],
    "output/final.mp4",
)
print(f"Montagem: {result['mode']}, {result['elapsed_s']:.1f}s")

# Etapa 9 — SRT (Whisper preferido, estimado como fallback)
try:
    audio_path = extract_audio_for_srt("output/final.mp4")
    srt = generate_srt_whisper(audio_path, language="pt")
    Path(audio_path).unlink()  # cleanup
except ImportError:
    srt = generate_srt_estimated(monologue_chunks, [15] * n_boards)
Path("output/subs.srt").write_text(srt, encoding="utf-8")
```

---

## ConcatError

```python
class ConcatError(RuntimeError):
    """Raised when concat_clips output fails post-validation.

    Attributes:
      stderr: ffmpeg stderr (truncated to last 2KB)
      mode:   "copy" | "reencode" — which path failed
      output_path: the path ffmpeg wrote (may be partial / unusable)
    """
```

Erro distinto de `RuntimeError` genérico para que o orchestrator possa, em retry futuro, forçar `force_reencode=True` na segunda tentativa quando o `mode` da primeira foi `"copy"`.

---

*Spec dos contratos ffmpeg — etapas 7, 8 e 9 do pipeline UGC.*
*Resolve gaps técnicos de `production-gaps.md` §3, §4 e §6.*
