# Orquestrador skill.py — Estrutura e Mock Mode

**Objetivo:** Documentar como estruturar o arquivo principal que integra
todas as etapas do pipeline UGC, com um modo de teste que não consome
créditos reais.

---

## Arquitetura geral

```
skill.py                    ← ponto de entrada, orquestrador principal
├── config.py               ← variáveis de ambiente e configuração
├── state.py                ← persistência do estado entre etapas
├── api/
│   ├── higgsfield.py       ← chamadas reais à API
│   └── mock.py             ← respostas fake para desenvolvimento
├── steps/
│   ├── product.py          ← análise do produto
│   ├── character.py        ← geração do personagem
│   ← monologue.py         ← escrita do monólogo
│   ├── boards.py           ← geração dos boards
│   ├── clips.py            ← geração dos clips
│   └── montage.py          ← montagem final
└── output/                 ← gerado automaticamente
```

---

## O Mock Mode — por que é a primeira coisa a implementar

Cada execução completa do pipeline consome créditos reais:
- Personagem: ~2 créditos
- 15 boards: ~45 créditos
- 15 clips de 15s: ~225 créditos
- Total: ~272 créditos por pipeline completo

Se você testar a lógica de orquestração 10 vezes durante o desenvolvimento,
são ~2720 créditos gastos só em debugging — antes de qualquer geração real.

O mock mode substitui cada chamada de API por uma resposta fake que:
- Retorna imediatamente (sem esperar geração real)
- Retorna IDs e URLs plausíveis
- Simula falhas ocasionais para testar o tratamento de erro
- Não consome nenhum crédito

---

## config.py

```python
import os

class Config:
    # API
    HIGGSFIELD_API_KEY = os.getenv("HIGGSFIELD_API_KEY", "")
    
    # Mock mode — ativar com MOCK_MODE=true no ambiente
    MOCK_MODE = os.getenv("MOCK_MODE", "false").lower() == "true"
    
    # Limites do plano
    MAX_CONCURRENT_IMAGES = int(os.getenv("MAX_CONCURRENT_IMAGES", "8"))
    MAX_CONCURRENT_VIDEOS = int(os.getenv("MAX_CONCURRENT_VIDEOS", "8"))
    
    # Timeouts
    JOB_TIMEOUT_SECONDS = int(os.getenv("JOB_TIMEOUT", "900"))
    POLL_INTERVAL_SECONDS = int(os.getenv("POLL_INTERVAL", "5"))
    
    # Output
    OUTPUT_DIR = os.getenv("OUTPUT_DIR", "./output")
    STATE_FILE = os.getenv("STATE_FILE", "./pipeline_state.json")
    
    # Pipeline
    DEFAULT_LANGUAGE = os.getenv("LANGUAGE", "pt-BR")
    
    @classmethod
    def validate(cls):
        if not cls.MOCK_MODE and not cls.HIGGSFIELD_API_KEY:
            raise ValueError(
                "HIGGSFIELD_API_KEY não definida. "
                "Para desenvolvimento, use MOCK_MODE=true"
            )
```

---

## api/mock.py — O coração do mock mode

```python
import uuid
import time
import random

class MockAPI:
    """
    Simula a API da Higgsfield sem fazer chamadas reais.
    Retorna respostas com estrutura idêntica à API real.
    
    Ativar: Config.MOCK_MODE = True
    """
    
    # URLs de imagens reais para usar como placeholder nos mocks
    # (imagens públicas de domínio livre para não ter URL quebrada)
    MOCK_IMAGE_URL = "https://placehold.co/1080x1440/9333ea/ffffff?text=MOCK+BOARD"
    MOCK_VIDEO_URL = "https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4"
    
    # Taxa de falha simulada para testar tratamento de erro
    NSFW_RATE = 0.05      # 5% de chance de NSFW
    FAILURE_RATE = 0.02   # 2% de chance de falha genérica
    DELAY_SECONDS = 0.5   # delay simulado por job (vs 60-120s real)
    
    def submit_job(self, model, params):
        """Simula submissão de job. Retorna job_id fake."""
        job_id = str(uuid.uuid4())
        print(f"  [MOCK] Job submetido: {model} → {job_id[:8]}...")
        return job_id
    
    def get_job_status(self, job_id):
        """
        Simula polling de status.
        Introduz variância aleatória para testar código de retry.
        """
        time.sleep(self.DELAY_SECONDS)
        
        # Simular falhas ocasionais para testar tratamento
        roll = random.random()
        
        if roll < self.NSFW_RATE:
            print(f"  [MOCK] Job {job_id[:8]}... → NSFW (simulado)")
            return {
                "job_id": job_id,
                "status": "nsfw",
                "error": {"error_type": "nsfw_detected"}
            }
        
        if roll < self.NSFW_RATE + self.FAILURE_RATE:
            print(f"  [MOCK] Job {job_id[:8]}... → FAILED (simulado)")
            return {
                "job_id": job_id,
                "status": "failed",
                "error": {"error_type": "server_error"}
            }
        
        print(f"  [MOCK] Job {job_id[:8]}... → completed")
        return {
            "job_id": job_id,
            "status": "completed",
            "job_set_type": "imagegen_2_0",
            "result": {
                "type": "image",
                "url": self.MOCK_IMAGE_URL
            }
        }
    
    def get_balance(self):
        """Retorna saldo fake alto para não bloquear o pipeline."""
        return {"credits_balance": 99999, "subscription_balance": 99999}
    
    def upload_file(self, file_path):
        """Simula upload de arquivo."""
        fake_id = str(uuid.uuid4())
        print(f"  [MOCK] Upload: {file_path} → {fake_id[:8]}...")
        return {
            "id": fake_id,
            "url": self.MOCK_IMAGE_URL,
            "type": "media_input"
        }
```

---

## state.py — Persistência para retomar pipelines interrompidos

```python
import json
import os
from datetime import datetime

class PipelineState:
    """
    Salva o estado do pipeline em disco após cada etapa concluída.
    Permite retomar de onde parou em caso de falha ou interrupção.
    """
    
    def __init__(self, state_file):
        self.state_file = state_file
        self.state = self._load()
    
    def _load(self):
        if os.path.exists(self.state_file):
            with open(self.state_file) as f:
                existing = json.load(f)
                print(f"Estado anterior encontrado: {self.state_file}")
                print(f"  Retomando de: etapa '{existing.get('last_completed_step')}'")
                return existing
        return {
            "started_at": datetime.now().isoformat(),
            "last_completed_step": None,
            "character": None,
            "monologue": None,
            "boards": {},
            "clips": {},
            "final_video": None,
            "nsfw_log": []
        }
    
    def save(self):
        with open(self.state_file, "w") as f:
            json.dump(self.state, f, indent=2)
    
    # Setters que salvam automaticamente
    def set_character(self, job_id, url):
        self.state["character"] = {"job_id": job_id, "url": url, "type": "image_job"}
        self.state["last_completed_step"] = "character"
        self.save()
    
    def set_monologue(self, segments):
        self.state["monologue"] = segments
        self.state["last_completed_step"] = "monologue"
        self.save()
    
    def set_board(self, k, job_id, url):
        self.state["boards"][str(k)] = {
            "job_id": job_id, "url": url, "type": "image_job"
        }
        self.save()
    
    def set_clip(self, k, job_id, url, local_path=None):
        self.state["clips"][str(k)] = {
            "job_id": job_id, "url": url,
            "local_path": local_path, "type": "seedance_2_0_job"
        }
        self.save()
    
    def log_nsfw(self, step, k, details):
        self.state["nsfw_log"].append({
            "timestamp": datetime.now().isoformat(),
            "step": step, "k": k, "details": details
        })
        self.save()
    
    # Checkers para saber o que já foi feito
    def character_done(self):
        return self.state["character"] is not None
    
    def board_done(self, k):
        return str(k) in self.state["boards"]
    
    def clip_done(self, k):
        return str(k) in self.state["clips"]
    
    def all_boards_done(self, n):
        return all(self.board_done(k) for k in range(1, n + 1))
    
    def all_clips_done(self, n):
        return all(self.clip_done(k) for k in range(1, n + 1))
    
    # Getters de referência no formato correto para a API
    def get_character_ref(self):
        c = self.state["character"]
        return {"id": c["job_id"], "type": "image_job"}
    
    def get_board_ref(self, k):
        b = self.state["boards"][str(k)]
        return {"id": b["job_id"], "type": "image_job"}
    
    def get_clip_path(self, k):
        return self.state["clips"][str(k)]["local_path"]
```

---

## skill.py — O orquestrador principal

```python
#!/usr/bin/env python3
"""
UGC Video Pipeline — Orquestrador Principal

Uso:
  python skill.py --product foto_produto.jpg --duration 30 --brief "mulher testando creatina para menopausa" --target "mulher 65 anos"
  
  # Modo mock (sem gastar créditos):
  MOCK_MODE=true python skill.py --product foto.jpg --duration 30 --brief "teste"
  
  # Retomar pipeline interrompido:
  python skill.py --resume --state pipeline_state.json
"""

import argparse
import os
import sys
import math
from concurrent.futures import ThreadPoolExecutor, as_completed

from config import Config
from state import PipelineState

# Importar API real ou mock baseado na configuração
if Config.MOCK_MODE:
    from api.mock import MockAPI as API
    print("⚠️  MOCK MODE ATIVO — nenhum crédito será consumido")
else:
    from api.higgsfield import HiggsFieldAPI as API


def parse_args():
    parser = argparse.ArgumentParser(description="UGC Video Pipeline")
    parser.add_argument("--product", help="Path para imagem do produto")
    parser.add_argument("--person", help="Path para foto da pessoa (opcional)")
    parser.add_argument("--duration", type=int, help="Duração em segundos")
    parser.add_argument("--brief", help="Descrição do testemunho")
    parser.add_argument("--target", help="Descrição do target (ex: 'mulher 65 anos menopausa')")
    parser.add_argument("--language", default="pt-BR", help="Idioma do monólogo")
    parser.add_argument("--resume", action="store_true", help="Retomar pipeline anterior")
    parser.add_argument("--state", default="./pipeline_state.json", help="Arquivo de estado")
    parser.add_argument("--output", default="./output", help="Diretório de output")
    return parser.parse_args()


def calculate_pipeline(duration_seconds):
    """Calcula N boards, durações por clip e arc roles."""
    if duration_seconds <= 15:
        n, durations = 1, [duration_seconds]
    elif duration_seconds <= 19:
        n, durations = 2, [duration_seconds - 4, 4]
    elif duration_seconds <= 30:
        n, durations = 2, [15, duration_seconds - 15]
    elif duration_seconds <= 45:
        n, durations = 3, [15, 15, duration_seconds - 30]
    elif duration_seconds <= 60:
        n, durations = 4, [15, 15, 15, duration_seconds - 45]
    else:
        n = math.ceil(duration_seconds / 15)
        durations = [15] * (n - 1) + [duration_seconds - 15 * (n - 1)]
    
    # Arc roles
    if n == 1:
        arc_roles = ["FULL_ARC"]
    elif n == 2:
        arc_roles = ["HOOK+SETUP", "APPLY+CLOSER"]
    elif n == 3:
        arc_roles = ["HOOK", "MAIN", "CLOSER"]
    elif n == 4:
        arc_roles = ["HOOK", "REVEAL", "APPLY", "CLOSER"]
    else:
        middle = ["MAIN"] * (n - 2)
        if len(middle) >= 2:
            middle[len(middle) // 2] = "REVEAL"
        arc_roles = ["HOOK"] + middle + ["CLOSER"]
    
    return n, durations, arc_roles


def run_pipeline(args):
    Config.validate()
    api = API(Config.HIGGSFIELD_API_KEY)
    state = PipelineState(args.state)
    os.makedirs(args.output, exist_ok=True)
    
    n_boards, clip_durations, arc_roles = calculate_pipeline(args.duration)
    print(f"\n Pipeline: {n_boards} boards × {clip_durations} segundos")
    print(f" Arc roles: {arc_roles}\n")
    
    # ────────────────────────────────────────────
    # ETAPA 1: Verificar saldo
    # ────────────────────────────────────────────
    print("[ 1/9 ] Verificando saldo...")
    balance_info = api.get_balance()
    print(f"        Saldo: {balance_info['credits_balance']} créditos")
    
    # ────────────────────────────────────────────
    # ETAPA 2: Upload do produto
    # ────────────────────────────────────────────
    print("[ 2/9 ] Fazendo upload do produto...")
    product_upload = api.upload_file(args.product)
    product_ref = {"id": product_upload["id"], "type": "media_input"}
    print(f"        Produto: {product_upload['id'][:8]}...")
    
    # ────────────────────────────────────────────
    # ETAPA 3: Personagem
    # ────────────────────────────────────────────
    if state.character_done():
        print("[ 3/9 ] Personagem já gerada — pulando")
        character_ref = state.get_character_ref()
    elif args.person:
        print("[ 3/9 ] Usando foto fornecida como personagem...")
        person_upload = api.upload_file(args.person)
        state.set_character(person_upload["id"], person_upload["url"])
        character_ref = {"id": person_upload["id"], "type": "media_input"}
    else:
        print("[ 3/9 ] Gerando personagem via Soul 2.0...")
        from steps.character import generate_character_prompt, variety_roll
        
        rolls = variety_roll()
        prompt = generate_character_prompt(
            rolls=rolls,
            target=args.target,
            product_image_url=product_upload["url"]
        )
        job_id = api.submit_job("text2image_soul_v2", {
            "prompt": prompt,
            "aspect_ratio": "3:4",
            "quality": "1080p",
            "enhance_prompt": False
        })
        status, url = api.poll_job(job_id)
        state.set_character(job_id, url)
        character_ref = state.get_character_ref()
        print(f"        Personagem gerada: {job_id[:8]}...")
    
    # ────────────────────────────────────────────
    # ETAPA 4: Monólogo
    # ────────────────────────────────────────────
    if state.state["monologue"]:
        print("[ 4/9 ] Monólogo já escrito — pulando")
        monologue_segments = state.state["monologue"]
    else:
        print("[ 4/9 ] Gerando monólogo...")
        from steps.monologue import generate_monologue
        
        monologue_segments = generate_monologue(
            brief=args.brief,
            target=args.target,
            n_boards=n_boards,
            clip_durations=clip_durations,
            arc_roles=arc_roles,
            language=args.language
        )
        state.set_monologue(monologue_segments)
        print(f"        {sum(len(s.split()) for s in monologue_segments)} palavras total")
    
    # ────────────────────────────────────────────
    # ETAPA 5: Boards em lotes
    # ────────────────────────────────────────────
    print(f"[ 5/9 ] Gerando {n_boards} boards...")
    
    # Board 1 — solo (âncora para os demais)
    if not state.board_done(1):
        print("        Board 1/1 solo...")
        from steps.boards import build_board_prompt
        prompt = build_board_prompt(
            k=1, n=n_boards,
            arc_role=arc_roles[0],
            duration=clip_durations[0],
            product_ref=product_ref,
            character_ref=character_ref,
            prev_board_ref=None,
            monologue_segment=monologue_segments[0]
        )
        job_id = api.submit_job("imagegen_2_0", {
            "prompt": prompt,
            "aspect_ratio": "16:9",
            "medias": [
                {"role": "image", "data": product_ref},
                {"role": "image", "data": character_ref}
            ]
        })
        _, url = api.poll_job(job_id, handle_nsfw=True, state=state, step="board", k=1)
        state.set_board(1, job_id, url)
    
    # Boards 2..N em lotes de MAX_CONCURRENT_IMAGES
    batch_start = 2
    while batch_start <= n_boards:
        batch_end = min(batch_start + Config.MAX_CONCURRENT_IMAGES - 1, n_boards)
        prev_board_ref = state.get_board_ref(batch_start - 1)
        
        # Filtrar apenas os que ainda não foram gerados
        pending = [k for k in range(batch_start, batch_end + 1)
                   if not state.board_done(k)]
        
        if pending:
            print(f"        Boards {batch_start}-{batch_end} ({len(pending)} pendentes)...")
            
            jobs = {}
            for k in pending:
                from steps.boards import build_board_prompt
                prompt = build_board_prompt(
                    k=k, n=n_boards,
                    arc_role=arc_roles[k-1],
                    duration=clip_durations[k-1],
                    product_ref=product_ref,
                    character_ref=character_ref,
                    prev_board_ref=prev_board_ref,
                    monologue_segment=monologue_segments[k-1]
                )
                job_id = api.submit_job("imagegen_2_0", {
                    "prompt": prompt,
                    "aspect_ratio": "16:9",
                    "medias": [
                        {"role": "image", "data": product_ref},
                        {"role": "image", "data": character_ref},
                        {"role": "image", "data": prev_board_ref}
                    ]
                })
                jobs[k] = job_id
            
            # Poll todos em paralelo
            with ThreadPoolExecutor(max_workers=len(jobs)) as executor:
                futures = {
                    executor.submit(api.poll_job, job_id): k
                    for k, job_id in jobs.items()
                }
                for future in as_completed(futures):
                    k = futures[future]
                    try:
                        status, url = future.result()
                        state.set_board(k, jobs[k], url)
                    except NSFWError as e:
                        handle_nsfw_board(k, e, state, api, character_ref, product_ref, arc_roles, clip_durations, monologue_segments, n_boards)
        
        batch_start = batch_end + 1
    
    print(f"        Todos os {n_boards} boards prontos ✓")
    
    # ────────────────────────────────────────────
    # ETAPA 6: Clips em lotes
    # ────────────────────────────────────────────
    print(f"[ 6/9 ] Gerando {n_boards} clips Seedance...")
    
    batch_start = 1
    while batch_start <= n_boards:
        batch_end = min(batch_start + Config.MAX_CONCURRENT_VIDEOS - 1, n_boards)
        pending = [k for k in range(batch_start, batch_end + 1)
                   if not state.clip_done(k)]
        
        if pending:
            print(f"        Clips {batch_start}-{batch_end} ({len(pending)} pendentes)...")
            
            jobs = {}
            for k in pending:
                from steps.clips import build_clip_prompt
                board_ref = state.get_board_ref(k)
                prompt = build_clip_prompt(
                    k=k, n=n_boards,
                    board_ref=board_ref,
                    character_ref=character_ref,
                    product_ref=product_ref,
                    arc_role=arc_roles[k-1],
                    duration=clip_durations[k-1],
                    monologue_segment=monologue_segments[k-1]
                )
                job_id = api.submit_job("seedance_2_0", {
                    "prompt": prompt,
                    "aspect_ratio": "9:16",
                    "resolution": "1080p",
                    "duration": clip_durations[k-1],
                    "generate_audio": True,
                    "medias": [
                        {"role": "image", "data": board_ref},
                        {"role": "image", "data": character_ref},
                        {"role": "image", "data": product_ref}
                    ]
                })
                jobs[k] = job_id
            
            with ThreadPoolExecutor(max_workers=len(jobs)) as executor:
                futures = {
                    executor.submit(api.poll_job, job_id): k
                    for k, job_id in jobs.items()
                }
                for future in as_completed(futures):
                    k = futures[future]
                    try:
                        status, url = future.result()
                        state.set_clip(k, jobs[k], url)
                    except NSFWError as e:
                        handle_nsfw_clip(k, e, state, api)
        
        batch_start = batch_end + 1
    
    print(f"        Todos os {n_boards} clips prontos ✓")
    
    # ────────────────────────────────────────────
    # ETAPA 7: Download dos clips
    # ────────────────────────────────────────────
    print("[ 7/9 ] Baixando clips...")
    from steps.montage import download_clip, verify_clip
    
    for k in range(1, n_boards + 1):
        clip_url = state.state["clips"][str(k)]["url"]
        local_path = f"{args.output}/clip_{k}.mp4"
        
        if not os.path.exists(local_path):
            download_clip(clip_url, local_path)
        
        valid, details = verify_clip(local_path)
        if not valid:
            raise RuntimeError(f"clip_{k}.mp4 inválido: {details}")
        
        state.set_clip(k, state.state["clips"][str(k)]["job_id"],
                       clip_url, local_path)
        print(f"        clip_{k}.mp4 → {details['size_mb']:.1f}MB ✓")
    
    # ────────────────────────────────────────────
    # ETAPA 8: Montagem
    # ────────────────────────────────────────────
    print("[ 8/9 ] Montando vídeo final...")
    from steps.montage import concat_clips
    
    clip_paths = [f"{args.output}/clip_{k}.mp4" for k in range(1, n_boards + 1)]
    final_path = f"{args.output}/final.mp4"
    
    concat_clips(clip_paths, final_path)
    print(f"        {final_path} ✓")
    
    # ────────────────────────────────────────────
    # ETAPA 9: SRT
    # ────────────────────────────────────────────
    print("[ 9/9 ] Gerando legendas sincronizadas...")
    try:
        from steps.montage import generate_synced_srt
        srt_path = f"{args.output}/subs.srt"
        generate_synced_srt(final_path, srt_path)
        print(f"        {srt_path} ✓")
    except ImportError:
        print("        Whisper não instalado — gerando SRT estimado")
        from steps.montage import generate_estimated_srt
        generate_estimated_srt(monologue_segments, clip_durations,
                               f"{args.output}/subs_estimated.srt")
    
    # ────────────────────────────────────────────
    # RESULTADO FINAL
    # ────────────────────────────────────────────
    print("\n" + "="*50)
    print("✓ Pipeline concluído!")
    print(f"  Vídeo final: {final_path}")
    print(f"  Duração: {sum(clip_durations)}s")
    print(f"  Clips gerados: {n_boards}")
    if Config.MOCK_MODE:
        print("  ⚠️  MOCK MODE — nenhum crédito foi consumido")
    print("="*50 + "\n")


if __name__ == "__main__":
    args = parse_args()
    
    if not args.resume and not args.product:
        print("Erro: --product é obrigatório")
        sys.exit(1)
    
    try:
        run_pipeline(args)
    except KeyboardInterrupt:
        print("\n\nPipeline interrompido pelo usuário.")
        print("Use --resume para continuar de onde parou.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nErro fatal: {e}")
        print("Use --resume para tentar continuar de onde parou.")
        raise
```

---

## Como o Claude Code invoca a skill

No Claude Code, a skill é invocada assim:

```python
# O modelo executa via terminal
result = terminal(
    command="python skill.py --product /tmp/produto.jpg --duration 30 "
            "--brief 'mulher 65 anos falando sobre creatina para menopausa' "
            "--target 'mulher 65 anos menopausa' "
            "--output /tmp/ugc_output"
)
```

Para desenvolvimento:
```python
result = terminal(
    command="MOCK_MODE=true python skill.py --product /tmp/produto.jpg "
            "--duration 30 --brief 'teste'"
)
```

---

## .env.example

```bash
# API
HIGGSFIELD_API_KEY=hf_sua_chave_aqui

# Desenvolvimento
MOCK_MODE=false          # true para testar sem gastar créditos

# Limites do plano (ajuste para o seu plano)
MAX_CONCURRENT_IMAGES=8
MAX_CONCURRENT_VIDEOS=8

# Timeouts
JOB_TIMEOUT=900          # segundos — 15 minutos por job
POLL_INTERVAL=5          # segundos entre checks de status

# Pipeline
LANGUAGE=pt-BR
OUTPUT_DIR=./output
STATE_FILE=./pipeline_state.json
```

---

## requirements.txt

```
# Core
requests>=2.31.0
python-dotenv>=1.0.0

# Processamento de vídeo
ffmpeg-python>=0.2.0    # wrapper Python para ffmpeg

# Legendas sincronizadas (opcional mas recomendado)
openai-whisper>=20231117

# Utilitários
tqdm>=4.66.0             # barras de progresso
```

---

*Documentação do orquestrador — implementar após ter os módulos individuais funcionando*

