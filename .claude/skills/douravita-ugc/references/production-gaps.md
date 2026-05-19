# Gaps Técnicos — O Que Falta para o Pipeline Funcionar em Produção

**Objetivo:** Documentar os problemas técnicos que aparecem quando você
sai do "funciona na minha máquina" para "funciona de verdade com 15 clips
e 220 segundos de vídeo".

---

## 1. Polling robusto — o que o pseudocódigo não mostra

### O problema

"Aguardar o job terminar" parece simples. Na prática tem 7 estados possíveis
e cada um precisa de tratamento diferente.

### Os estados reais de um job (Lumalabs / Wavespeed)

Cada provider tem nomes próprios, mas a topologia de estados é a mesma. Os
clientes `api/lumalabs.py` e `api/wavespeed.py` normalizam para este vocabulário:

```python
TERMINAL_STATES = ["completed", "failed", "canceled", "nsfw"]
PROCESSING_STATES = ["queued", "processing", "pending"]

# "timeout" não é um estado da API — é o seu polling desistindo
# "nsfw" parece falha mas é tratamento diferente de "failed"
#   (Wavespeed Seedance pode rejeitar prompt/imagem por moderação — ver Decisão 6)
```

### Polling com retry e backoff

```python
import time

def poll_job(job_id, api_key, timeout=900, interval=5):
    """
    Polling com backoff exponencial para não hammerar a API.
    Retorna (status, result_url) ou levanta exceção no timeout.
    """
    elapsed = 0
    current_interval = interval
    
    while elapsed < timeout:
        response = get_job_status(job_id, api_key)
        status = response["status"]
        
        if status == "completed":
            return "completed", response["result"]["url"]
        
        elif status == "nsfw":
            # NÃO é retry automático — precisa regenerar com outfit diferente
            raise NSFWRejectionError(job_id=job_id, response=response)
        
        elif status == "failed":
            # Verificar se é falha transitória (servidor) ou permanente (prompt)
            error = response.get("error", {})
            if is_transient_error(error):
                # Esperar mais e tentar novamente — mas só 3 vezes
                raise TransientError(job_id=job_id, error=error)
            else:
                raise PermanentError(job_id=job_id, error=error)
        
        elif status == "canceled":
            raise CanceledError(job_id=job_id)
        
        # Status processing/queued/pending — continuar aguardando
        time.sleep(current_interval)
        elapsed += current_interval
        
        # Backoff: aumenta o intervalo gradualmente para não hammerar
        # Mas só até um máximo razoável
        current_interval = min(current_interval * 1.2, 30)
    
    raise TimeoutError(job_id=job_id, elapsed=elapsed)


def is_transient_error(error):
    """
    Erros de servidor (5xx) são transitórios — vale retry.
    Erros de prompt/conteúdo são permanentes — não vale retry.
    """
    transient_codes = ["server_error", "timeout", "overloaded"]
    return error.get("error_type") in transient_codes
```

### Por que backoff exponencial e não intervalo fixo

Com 8 jobs simultâneos em polling a cada 5 segundos você faz
8 requests a cada 5 segundos = 96 requests por minuto.

Com jobs de 15 segundos isso é ok. Com jobs de 220 segundos (o pipeline
inteiro) isso é desnecessário — os primeiros 60 segundos você pode
verificar a cada 15-20 segundos sem perder nada.

O backoff reduz a carga na API e evita rate limit de polling.

---

## 2. Gestão de IDs — a parte mais silenciosamente quebrada

### O problema

A API retorna IDs de jobs. Esses IDs precisam ser passados como inputs
para jobs subsequentes. O tipo do ID importa tanto quanto o ID em si.

### Os tipos de referência

```python
# Se o ID veio de um job de geração de IMAGEM:
{"id": "abc123", "type": "image_job"}

# Se o ID veio de um job de geração de VÍDEO (seedance_2_0):
{"id": "abc123", "type": "seedance_2_0_job"}

# Se o ID veio de um UPLOAD direto de imagem (asset de produto, foto-âncora):
{"id": "abc123", "type": "media_input"}
```

Usar o tipo errado não gera erro imediato. O job é aceito, processa,
e entrega um resultado — mas o resultado é lixo porque o modelo
recebeu a referência errada.

### Como não errar

```python
class MediaReference:
    """
    Classe que força você a especificar o tipo ao criar uma referência.
    Nunca passe IDs como strings soltas.
    """
    def __init__(self, job_id, source_type):
        self.id = job_id
        
        # Valida o tipo na criação — não na hora de usar
        valid_types = ["image_job", "media_input", "seedance_2_0_job",
                       "nano_banana_2_job", "imagegen_2_0_job"]
        if source_type not in valid_types:
            raise ValueError(f"Tipo inválido: {source_type}")
        
        self.type = source_type
    
    def to_dict(self):
        return {"id": self.id, "type": self.type}

# Uso correto:
character_ref = MediaReference(job_id="abc123", source_type="image_job")
product_ref = MediaReference(job_id="def456", source_type="media_input")
board_ref = MediaReference(job_id="ghi789", source_type="image_job")
```

### Persistência de IDs entre etapas

Se o processo morrer no meio (timeout, crash, interrupção manual),
você precisa saber quais jobs já completaram para não regenerar do zero.

```python
import json
import os

class PipelineState:
    """
    Persiste o estado do pipeline em disco.
    Permite retomar de onde parou.
    """
    def __init__(self, state_file="pipeline_state.json"):
        self.state_file = state_file
        self.state = self._load()
    
    def _load(self):
        if os.path.exists(self.state_file):
            with open(self.state_file) as f:
                return json.load(f)
        return {
            "character": None,
            "boards": {},
            "clips": {},
            "status": "not_started"
        }
    
    def save(self):
        with open(self.state_file, "w") as f:
            json.dump(self.state, f, indent=2)
    
    def set_character(self, job_id, url):
        self.state["character"] = {"job_id": job_id, "url": url}
        self.save()
    
    def set_board(self, k, job_id, url):
        self.state["boards"][str(k)] = {"job_id": job_id, "url": url}
        self.save()
    
    def set_clip(self, k, job_id, url):
        self.state["clips"][str(k)] = {"job_id": job_id, "url": url}
        self.save()
    
    def is_board_done(self, k):
        return str(k) in self.state["boards"]
    
    def is_clip_done(self, k):
        return str(k) in self.state["clips"]
```

---

## 3. Download e verificação de clips

### O problema

Clips baixados podem estar corrompidos, truncados, ou ser páginas de erro
em HTML (quando a URL expirou). Passar um arquivo corrompido para o ffmpeg
não gera erro óbvio — pode gerar um vídeo final com um trecho preso ou mudo.

### Como verificar antes de montar

```python
import subprocess
import os

def verify_clip(path):
    """
    Verifica se o clip é válido antes de incluir na montagem.
    Retorna (valid, details).
    """
    if not os.path.exists(path):
        return False, "arquivo não existe"
    
    size = os.path.getsize(path)
    if size < 100_000:  # menos de 100KB é suspeito para um clip de vídeo
        return False, f"arquivo muito pequeno: {size} bytes"
    
    # Verificar com ffprobe se o arquivo é um vídeo válido
    result = subprocess.run([
        "ffprobe", "-v", "quiet",
        "-print_format", "json",
        "-show_streams", "-show_format",
        path
    ], capture_output=True, text=True)
    
    if result.returncode != 0:
        return False, "ffprobe falhou — arquivo corrompido ou não é vídeo"
    
    import json
    info = json.loads(result.stdout)
    
    # Verificar se tem stream de vídeo
    video_streams = [s for s in info.get("streams", [])
                     if s["codec_type"] == "video"]
    if not video_streams:
        return False, "sem stream de vídeo"
    
    # Verificar duração mínima
    duration = float(info["format"].get("duration", 0))
    if duration < 3:
        return False, f"duração muito curta: {duration}s"
    
    return True, {
        "duration": duration,
        "codec": video_streams[0]["codec_name"],
        "width": video_streams[0]["width"],
        "height": video_streams[0]["height"],
        "size_mb": size / 1024 / 1024
    }


def verify_all_clips(n_clips, output_dir):
    """
    Verifica todos os clips antes de passar para o ffmpeg.
    Para o pipeline se algum estiver corrompido.
    """
    problems = []
    specs = []
    
    for i in range(1, n_clips + 1):
        path = f"{output_dir}/clip_{i}.mp4"
        valid, details = verify_clip(path)
        
        if not valid:
            problems.append(f"clip_{i}: {details}")
        else:
            specs.append(details)
    
    if problems:
        raise ValueError(f"Clips com problema: {problems}")
    
    # Verificar consistência de codec e resolução
    codecs = set(s["codec"] for s in specs)
    resolutions = set((s["width"], s["height"]) for s in specs)
    
    if len(codecs) > 1:
        print(f"AVISO: codecs misturados: {codecs}")
        print("ffmpeg vai precisar re-encodar para normalizar")
    
    if len(resolutions) > 1:
        print(f"AVISO: resoluções mistas: {resolutions}")
        print("ffmpeg vai usar a menor resolução ou falhar")
    
    return specs
```

### O problema do TTL da URL

URLs assinadas de CDN (CloudFront / equivalente) retornadas pelos providers
Lumalabs e Wavespeed expiram (TTL curto). Se você demorar muito entre buscar
a URL do job e fazer o download do arquivo, o download vai falhar com 403/404.

```python
import time

def download_with_retry(url, output_path, max_retries=3):
    """
    Tenta baixar com retry. Se falhar por 403/404, refresca a URL.
    """
    for attempt in range(max_retries):
        result = subprocess.run([
            "curl", "-L", "-o", output_path,
            "-w", "%{http_code}",
            "--silent", url
        ], capture_output=True, text=True)
        
        http_code = result.stdout.strip()
        
        if http_code == "200":
            return True
        
        elif http_code in ["403", "404"]:
            print(f"URL expirada (HTTP {http_code}). "
                  f"Não é possível redownload sem nova URL do job.")
            # Você precisaria buscar o job status de novo para pegar URL fresca
            return False
        
        time.sleep(5 * (attempt + 1))
    
    return False
```

---

## 4. ffmpeg — os casos não óbvios

### Quando -c copy falha silenciosamente

O stream copy funciona quando todos os clips têm o mesmo codec, container
e parâmetros. Quando não têm, pode gerar um arquivo que parece válido mas
tem sync quebrado ou frames faltando.

```bash
# SEMPRE verificar consistência antes de concatenar
for i in $(seq 1 $N); do
  echo "=== clip_$i ==="
  ffprobe -v quiet -select_streams v:0 \
    -show_entries stream=codec_name,width,height,r_frame_rate \
    -of csv=p=0 output/clip_$i.mp4
done

# Se tudo igual → -c copy
# Se diferente → precisa re-encodar para normalizar
```

### Quando precisa re-encodar para normalizar

```bash
# Re-encodar todos para o mesmo formato antes de concat
for i in $(seq 1 $N); do
  ffmpeg -i output/clip_$i.mp4 \
    -c:v libx264 -preset fast -crf 18 \
    -vf "scale=1080:1920:force_original_aspect_ratio=decrease,
         pad=1080:1920:(ow-iw)/2:(oh-ih)/2" \
    -c:a aac -ar 44100 \
    output/clip_${i}_norm.mp4
done

# Atualizar filelist para usar arquivos normalizados
```

### O -safe 0 e por que é necessário

```bash
# Sem -safe 0:
# ffmpeg rejeita paths absolutos no filelist por segurança
# Vai falhar com: "Unsafe file name"

# Com -safe 0:
# ffmpeg aceita qualquer path
# Necessário quando os clips estão em /tmp ou caminhos absolutos

ffmpeg -f concat -safe 0 -i filelist.txt -c copy output/final.mp4
#                ^^^^^^^
#                Obrigatório para paths absolutos
```

---

## 5. Verificação de saldo antes de iniciar

### Por que isso é crítico

Um pipeline de 15 boards + 15 clips começa a gerar custos imediatamente.
Se você ficar sem crédito no clip 12, perdeu o trabalho dos clips 1-11
e precisa regenerar tudo de um board X em diante.

### Como verificar antes

```python
def estimate_pipeline_cost(n_boards, clip_duration_seconds, has_character_gen=True):
    """
    Estimativa de custo antes de iniciar.
    Os valores abaixo são estimativas — verifique os preços atuais na API.
    """
    # Custos aproximados por geração (verificar documentação atual)
    COSTS = {
        "soul_v2_image": 2,          # personagem
        "imagegen_2_0_board": 3,      # por board
        "seedance_2_0_per_second": 1, # por segundo de clip
    }
    
    cost = 0
    
    if has_character_gen:
        cost += COSTS["soul_v2_image"]
    
    cost += n_boards * COSTS["imagegen_2_0_board"]
    
    cost += n_boards * clip_duration_seconds * COSTS["seedance_2_0_per_second"]
    
    return cost


def check_balance_before_pipeline(estimated_cost, api_key):
    """
    Verifica se tem saldo suficiente. Para o pipeline se não tiver.
    Adiciona margem de 20% para possíveis retries de NSFW.
    """
    balance = get_current_balance(api_key)
    required = estimated_cost * 1.2  # margem de segurança
    
    if balance < required:
        raise InsufficientCreditsError(
            balance=balance,
            required=required,
            message=f"Saldo insuficiente. Tem: {balance}, precisa: {required}"
        )
    
    print(f"Saldo OK: {balance} disponível, ~{estimated_cost} necessário")
    return True
```

---

## 6. SRT sincronizado de verdade

### O problema com SRT manual

O SRT que você escreve baseado no monólogo tem timecodes estimados.
O áudio gerado pelo Seedance não é exatamente o monólogo que você escreveu —
o modelo interpreta, adapta ritmo, adiciona pausas. Os timecodes ficam
fora de sync depois dos primeiros 30 segundos.

### Como fazer certo — Whisper no áudio gerado

```python
import subprocess

def extract_audio_from_video(video_path, audio_path):
    subprocess.run([
        "ffmpeg", "-i", video_path,
        "-vn", "-acodec", "pcm_s16le",
        "-ar", "16000", "-ac", "1",
        audio_path
    ], check=True)

def transcribe_with_whisper(audio_path, language="pt"):
    """
    Usa Whisper para transcrever o áudio gerado e gerar SRT com
    timecodes reais — não estimados.
    
    Instalar: pip install openai-whisper
    """
    import whisper
    
    model = whisper.load_model("medium")
    result = model.transcribe(audio_path, language=language)
    
    # Retorna segmentos com start, end, text
    return result["segments"]

def segments_to_srt(segments, output_path):
    """
    Converte segmentos do Whisper para formato SRT.
    """
    def format_time(seconds):
        h = int(seconds // 3600)
        m = int((seconds % 3600) // 60)
        s = int(seconds % 60)
        ms = int((seconds % 1) * 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
    
    lines = []
    for i, seg in enumerate(segments, 1):
        # Quebrar segmentos longos em linhas de ~40 chars
        text = seg["text"].strip()
        
        lines.append(str(i))
        lines.append(f"{format_time(seg['start'])} --> {format_time(seg['end'])}")
        lines.append(text)
        lines.append("")
    
    # Encoding UTF-8 sem BOM — obrigatório para pt-BR
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
```

### O processo completo

```python
def generate_synced_srt(final_video_path, output_srt_path):
    """
    Extrai áudio do vídeo final, transcreve com Whisper,
    gera SRT com timecodes reais.
    """
    audio_path = final_video_path.replace(".mp4", "_audio.wav")
    
    # 1. Extrair áudio
    extract_audio_from_video(final_video_path, audio_path)
    
    # 2. Transcrever
    segments = transcribe_with_whisper(audio_path, language="pt")
    
    # 3. Gerar SRT
    segments_to_srt(segments, output_srt_path)
    
    # 4. Limpar arquivo temporário
    os.remove(audio_path)
    
    print(f"SRT gerado: {output_srt_path}")
    print(f"Segmentos: {len(segments)}")
```

---

## 7. Concorrência segura para lotes paralelos

### O problema

Quando você submete 8 jobs em paralelo e usa threads para fazer polling,
dois threads podem tentar atualizar o mesmo dicionário ao mesmo tempo.

```python
# PROBLEMA: race condition
boards = {}

def poll_and_store(k, job_id):
    url = poll_job(job_id)
    boards[k] = url  # dois threads podem fazer isso ao mesmo tempo

# SOLUÇÃO: usar estrutura thread-safe
import threading

boards_lock = threading.Lock()
boards = {}

def poll_and_store_safe(k, job_id):
    url = poll_job(job_id)
    with boards_lock:
        boards[k] = url
```

### Usando concurrent.futures corretamente

```python
from concurrent.futures import ThreadPoolExecutor, as_completed

def submit_and_poll_batch(batch_specs, api_key, max_workers=8):
    """
    Submete um lote de jobs e aguarda todos completarem.
    Retorna dict de {k: url} para os que completaram.
    
    batch_specs: list de (k, prompt, medias)
    """
    results = {}
    errors = {}
    
    # Fase 1: submeter todos em paralelo
    job_ids = {}
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(submit_job, spec, api_key): spec[0]
            for spec in batch_specs
        }
        for future in as_completed(futures):
            k = futures[future]
            try:
                job_id = future.result()
                job_ids[k] = job_id
            except Exception as e:
                errors[k] = str(e)
    
    # Fase 2: poll todos em paralelo
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(poll_job, job_id, api_key): k
            for k, job_id in job_ids.items()
        }
        for future in as_completed(futures):
            k = futures[future]
            try:
                status, url = future.result()
                results[k] = url
            except NSFWRejectionError as e:
                errors[k] = ("nsfw", e)
            except Exception as e:
                errors[k] = ("error", e)
    
    return results, errors
```

---

## 8. O checklist de pré-voo completo

Antes de iniciar qualquer pipeline longo, execute este checklist:

```python
def preflight_check(n_boards, clip_duration, api_key):
    checks = []
    
    # 1. Verificar conectividade com a API
    try:
        balance = get_current_balance(api_key)
        checks.append(("API conectada", True, f"saldo: {balance}"))
    except Exception as e:
        checks.append(("API conectada", False, str(e)))
    
    # 2. Verificar saldo suficiente
    estimated = estimate_pipeline_cost(n_boards, clip_duration)
    sufficient = balance >= estimated * 1.2
    checks.append(("Saldo suficiente", sufficient,
                  f"necessário: ~{estimated}, disponível: {balance}"))
    
    # 3. Verificar ffmpeg instalado
    result = subprocess.run(["ffmpeg", "-version"],
                           capture_output=True)
    checks.append(("ffmpeg instalado", result.returncode == 0, ""))
    
    # 4. Verificar espaço em disco
    # Um clip de 15s é ~15MB. 15 clips = ~225MB. final = ~180MB. Total: ~400MB
    import shutil
    free_gb = shutil.disk_usage("/tmp").free / 1024**3
    enough_space = free_gb > 1.0
    checks.append(("Espaço em disco", enough_space,
                  f"{free_gb:.1f}GB livres"))
    
    # 5. Verificar Whisper se vai gerar SRT sincronizado
    try:
        import whisper
        checks.append(("Whisper disponível", True, ""))
    except ImportError:
        checks.append(("Whisper disponível", False,
                      "pip install openai-whisper"))
    
    # Imprimir resultado
    all_ok = True
    for name, ok, detail in checks:
        status = "✓" if ok else "✗"
        print(f"{status} {name}: {detail}")
        if not ok:
            all_ok = False
    
    if not all_ok:
        raise RuntimeError("Preflight falhou. Corrija os problemas antes de iniciar.")
    
    return True
```

---

*Documento de gaps técnicos para implementação em produção*
*Baseado nos problemas reais encontrados durante o pipeline de 220s*

