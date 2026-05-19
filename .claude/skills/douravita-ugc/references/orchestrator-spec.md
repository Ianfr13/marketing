# Orquestrador skill.py — Estrutura e Mock Mode

**Objetivo:** Documentar como estruturar o arquivo principal que integra
todas as etapas do pipeline UGC, com um modo de teste que não consome
créditos reais.

---

> **Stack atual:** Lumalabs `uni-1-max` (imagens, etapas 3 e 5) + Wavespeed Seedance 2.0 i2v (clips com áudio, etapa 6). Spec migrada do Higgsfield — ver `MIGRATION.md` para o histórico.

## Arquitetura geral

```
skill.py                    ← ponto de entrada, orquestrador principal
├── config.py               ← variáveis de ambiente e configuração
├── state.py                ← persistência do estado entre etapas (pipeline_state.py)
├── api/
│   ├── lumalabs.py         ← cliente Luma uni-1-max (etapas 3, 5)
│   ├── wavespeed.py        ← cliente Wavespeed Seedance 2.0 i2v (etapa 6)
│   └── mock.py             ← respostas fake para desenvolvimento
├── steps/
│   ├── product.py          ← hospedagem do produto (URL pública / base64)
│   ├── character.py        ← geração do personagem (Luma)
│   ├── monologue.py        ← escrita do monólogo (LLM)
│   ├── boards.py           ← geração dos boards (Luma, com refs)
│   ├── clips.py            ← geração dos clips (Wavespeed)
│   └── montage.py          ← download + concat ffmpeg + SRT
└── output/                 ← gerado automaticamente
```

---

## O Mock Mode — por que é a primeira coisa a implementar

Cada execução completa do pipeline consome dólares reais (Luma + Wavespeed cobram por chamada). Estimativa para 220s, Seedance Standard:

| Item | Quantidade | Custo unitário | Subtotal |
|---|---|---|---|
| Personagem (Luma `uni-1-max`) | 1 (2-3 candidatos) | $0.10 – $0.106 | ~$0.22 – $0.33 |
| Boards (Luma `uni-1-max`, 2-3 refs) | 15 | $0.106 – $0.115 | ~$1.60 – $1.73 |
| Clips 15s 720p 9:16 (Wavespeed Seedance 2.0) | 15 | ~$3.24 | $48.60 |
| **Total 220s standard** | | | **~$50.43** |
| **Total 220s fast** (Seedance 2.0 Fast, −17%) | | | **~$42.21** |

Tabela detalhada por duração em `MIGRATION.md` ("Custos atualizados").

Testar a lógica de orquestração 10 vezes em modo real custaria ~$560 só em debugging. O mock mode substitui cada chamada de API por uma resposta fake que:
- Retorna imediatamente (sem esperar geração real)
- Retorna IDs e URLs plausíveis (`[MOCK-LUMA] abc12345`, `[MOCK-WS] xyz67890`)
- Simula falhas ocasionais (5% `content_moderated` Luma, 2% `failed` genérico)
- Não consome nenhum crédito real

> **Budget guard:** Antes de qualquer chamada real, instanciar `plugins/nanobanana/skills/generate-ad/lib/external_guard.py` com hard cap em USD por phase. Defaults sugeridos: Luma target `$2` / hard cap `$5`; Wavespeed target `$60` / hard cap `$120`. Cada submit registra custo decimal no `pipeline_state.py` via campo `cost_usd` por chamada.

---

## config.py

```python
import os

class Config:
    # API — Lumalabs (imagens) + Wavespeed (vídeo+áudio)
    LUMA_AGENTS_API_KEY = os.getenv("LUMA_AGENTS_API_KEY", "")   # novo (Infisical global)
    WAVESPEED_KEY = os.getenv("WAVESPEED_KEY", "")               # existente (Infisical global, SessionStart hook auto-exporta)

    # Mock mode — ativar com MOCK_MODE=true no ambiente
    MOCK_MODE = os.getenv("MOCK_MODE", "false").lower() == "true"

    # Concurrency — defaults conservadores
    MAX_CONCURRENT_IMAGES = int(os.getenv("MAX_CONCURRENT_IMAGES", "4"))   # Luma (rate limits UNKNOWN)
    MAX_CONCURRENT_VIDEOS = int(os.getenv("MAX_CONCURRENT_VIDEOS", "8"))   # Wavespeed Silver tier suporta

    # Polling — Luma é mais rápido que Wavespeed
    LUMA_POLL_INTERVAL = int(os.getenv("LUMA_POLL_INTERVAL", "2"))         # segundos
    WAVESPEED_POLL_INTERVAL = int(os.getenv("WAVESPEED_POLL_INTERVAL", "8"))

    # Timeouts
    JOB_TIMEOUT_SECONDS = int(os.getenv("JOB_TIMEOUT", "900"))

    # Output
    OUTPUT_DIR = os.getenv("OUTPUT_DIR", "./output")
    STATE_FILE = os.getenv("STATE_FILE", "./pipeline_state.json")

    # Pipeline
    DEFAULT_LANGUAGE = os.getenv("LANGUAGE", "pt-BR")

    @classmethod
    def validate(cls):
        if cls.MOCK_MODE:
            return
        missing = []
        if not cls.LUMA_AGENTS_API_KEY:
            missing.append("LUMA_AGENTS_API_KEY")
        if not cls.WAVESPEED_KEY:
            missing.append("WAVESPEED_KEY")
        if missing:
            raise ValueError(
                f"Env vars ausentes: {', '.join(missing)}. "
                "Para desenvolvimento, use MOCK_MODE=true."
            )
```

---

## api/mock.py — O coração do mock mode

Simula Luma + Wavespeed retornando responses com a mesma estrutura das APIs reais. Ativar: `MOCK_MODE=true`.

```python
import uuid
import time
import random

class MockLumaAPI:
    """Simula Lumalabs uni-1-max. Response shape igual à API real."""

    MOCK_IMAGE_URL = "file:///tmp/mock-assets/board-placeholder.png"
    CONTENT_MOD_RATE = 0.05   # 5% content_moderated
    FAILURE_RATE = 0.02       # 2% generation_failed
    DELAY_SECONDS = 0.5

    def submit(self, prompt, image_refs=None, aspect_ratio="9:16"):
        gen_id = f"[MOCK-LUMA] {uuid.uuid4().hex[:8]}"
        print(f"  [MOCK-LUMA] submit → {gen_id}")
        return {"id": gen_id, "state": "queued"}

    def get(self, gen_id):
        time.sleep(self.DELAY_SECONDS)
        roll = random.random()
        if roll < self.CONTENT_MOD_RATE:
            return {"id": gen_id, "state": "failed",
                    "failure_code": "content_moderated",
                    "failure_reason": "simulated NSFW"}
        if roll < self.CONTENT_MOD_RATE + self.FAILURE_RATE:
            return {"id": gen_id, "state": "failed",
                    "failure_code": "generation_failed"}
        return {"id": gen_id, "state": "completed",
                "output": [{"type": "image", "url": self.MOCK_IMAGE_URL}]}


class MockWavespeedAPI:
    """Simula Wavespeed Seedance 2.0 i2v. Response shape igual à API real."""

    MOCK_VIDEO_URL = "file:///tmp/mock-assets/clip-placeholder.mp4"
    FAILURE_RATE = 0.02
    DELAY_SECONDS = 1.0

    def submit(self, image_url, prompt, duration=15, aspect_ratio="9:16"):
        gen_id = f"[MOCK-WS] {uuid.uuid4().hex[:8]}"
        print(f"  [MOCK-WS] submit → {gen_id}")
        return {"code": 200, "data": {"id": gen_id, "status": "created"}}

    def get(self, gen_id):
        time.sleep(self.DELAY_SECONDS)
        if random.random() < self.FAILURE_RATE:
            return {"code": 200, "data": {
                "id": gen_id, "status": "failed",
                "error": "simulated nsfw content moderated"
            }}
        return {"code": 200, "data": {
            "id": gen_id, "status": "completed",
            "outputs": [self.MOCK_VIDEO_URL],
            "urls": {"get": f"https://mock/{gen_id}"}
        }}


def host_public_url(local_path):
    """Mock do hospedeiro de produto (R2/S3/CDN)."""
    fake_url = f"file://{local_path}"  # real: upload to R2/S3 and return CDN URL
    print(f"  [MOCK] host_public_url: {local_path} → {fake_url}")
    return fake_url
```

<!-- legacy Higgsfield: get_balance() removido (não há saldo pré-pago consultável em Luma/Wavespeed); upload_file → host_public_url (R2/S3/CDN); submit_job/get_job_status fundidos em submit/get por provider. -->


---

## state.py (pipeline_state.py) — Persistência para retomar pipelines interrompidos

> **Mudança vs Higgsfield:** refs agora carregam **URL pública** (não `image_job` id). Adicionado `cost_usd` por chamada (Decimal) e `provider` em cada item para auditoria/budget. Campos preservados: `character`, `monologue`, `boards[k]`, `clips[k]`, `nsfw_log`, `final_video`, `started_at`, `last_completed_step`.

```python
import json
import os
from decimal import Decimal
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
            "product": None,        # {"local_path", "public_url"}
            "character": None,      # {"gen_id", "url", "provider", "cost_usd"}
            "monologue": None,
            "boards": {},           # k -> {"gen_id", "url", "provider", "cost_usd"}
            "clips": {},            # k -> {"gen_id", "url", "local_path", "provider", "cost_usd"}
            "final_video": None,
            "nsfw_log": [],
            "cost_total_usd": "0.00"   # Decimal serialized as string
        }

    def save(self):
        with open(self.state_file, "w") as f:
            json.dump(self.state, f, indent=2, default=str)

    def _accumulate_cost(self, cost_usd):
        if cost_usd is None:
            return
        total = Decimal(self.state.get("cost_total_usd", "0.00")) + Decimal(str(cost_usd))
        self.state["cost_total_usd"] = str(total)

    # Setters que salvam automaticamente
    def set_product(self, local_path, public_url):
        self.state["product"] = {"local_path": local_path, "public_url": public_url}
        self.state["last_completed_step"] = "product"
        self.save()

    def set_character(self, gen_id, url, cost_usd=None, provider="lumalabs"):
        self.state["character"] = {
            "gen_id": gen_id, "url": url,
            "provider": provider, "cost_usd": str(cost_usd) if cost_usd else None
        }
        self._accumulate_cost(cost_usd)
        self.state["last_completed_step"] = "character"
        self.save()

    def set_monologue(self, segments):
        self.state["monologue"] = segments
        self.state["last_completed_step"] = "monologue"
        self.save()

    def set_board(self, k, gen_id, url, cost_usd=None, provider="lumalabs"):
        self.state["boards"][str(k)] = {
            "gen_id": gen_id, "url": url,
            "provider": provider, "cost_usd": str(cost_usd) if cost_usd else None
        }
        self._accumulate_cost(cost_usd)
        self.save()

    def set_clip(self, k, gen_id, url, local_path=None, cost_usd=None, provider="wavespeed"):
        self.state["clips"][str(k)] = {
            "gen_id": gen_id, "url": url, "local_path": local_path,
            "provider": provider, "cost_usd": str(cost_usd) if cost_usd else None
        }
        self._accumulate_cost(cost_usd)
        self.save()

    def log_nsfw(self, step, k, details):
        """details: {provider, tier, failure_code, request_id, prompt_used}"""
        self.state["nsfw_log"].append({
            "timestamp": datetime.now().isoformat(),
            "step": step, "k": k, "details": details
        })
        self.save()

    # Checkers
    def character_done(self): return self.state["character"] is not None
    def board_done(self, k):  return str(k) in self.state["boards"]
    def clip_done(self, k):   return str(k) in self.state["clips"]
    def all_boards_done(self, n): return all(self.board_done(k) for k in range(1, n + 1))
    def all_clips_done(self, n):  return all(self.clip_done(k) for k in range(1, n + 1))

    # Getters — agora retornam URL pública (Luma/Wavespeed precisam disso)
    def get_character_url(self):
        return self.state["character"]["url"]

    def get_board_url(self, k):
        return self.state["boards"][str(k)]["url"]

    def get_clip_path(self, k):
        return self.state["clips"][str(k)]["local_path"]

    def total_cost_usd(self):
        return Decimal(self.state.get("cost_total_usd", "0.00"))
```

---

## skill.py — O orquestrador principal

```python
#!/usr/bin/env python3
"""
UGC Video Pipeline — Orquestrador Principal

Stack: Lumalabs uni-1-max (imagens) + Wavespeed Seedance 2.0 i2v (clips com áudio).

Uso:
  python skill.py --product foto_produto.jpg --duration 30 \
      --brief "mulher testando creatina para menopausa" --target "mulher 65 anos"

  # Modo mock (sem gastar dólares):
  MOCK_MODE=true python skill.py --product foto.jpg --duration 30 --brief "teste"

  # Retomar pipeline interrompido:
  python skill.py --resume --state pipeline_state.json

  # Calibração (extensões — não estavam no spec Higgsfield):
  python skill.py --only-character --target "mulher 65 anos" --output ./calib
  python skill.py --only-boards --resume --state ./calib/pipeline_state.json
"""

import argparse
import os
import sys
import math
from decimal import Decimal
from concurrent.futures import ThreadPoolExecutor, as_completed

from config import Config
from state import PipelineState

# Importar APIs reais ou mocks baseado na configuração
if Config.MOCK_MODE:
    from api.mock import MockLumaAPI as LumaAPI, MockWavespeedAPI as WavespeedAPI
    from api.mock import host_public_url
    print("⚠️  MOCK MODE ATIVO — nenhum dólar será consumido")
else:
    from api.lumalabs import LumaAPI
    from api.wavespeed import WavespeedAPI
    from api.hosting import host_public_url   # R2/S3/CDN uploader


def parse_args():
    parser = argparse.ArgumentParser(description="UGC Video Pipeline (Luma + Wavespeed)")
    parser.add_argument("--product", help="Path para imagem do produto")
    parser.add_argument("--person", help="Path para foto da pessoa (opcional)")
    parser.add_argument("--duration", type=int, help="Duração em segundos")
    parser.add_argument("--brief", help="Descrição do testemunho")
    parser.add_argument("--target", help="Descrição do target (ex: 'mulher 65 anos menopausa')")
    parser.add_argument("--language", default="pt-BR", help="Idioma do monólogo")
    parser.add_argument("--resume", action="store_true", help="Retomar pipeline anterior")
    parser.add_argument("--state", default="./pipeline_state.json", help="Arquivo de estado")
    parser.add_argument("--output", default="./output", help="Diretório de output")
    # Extensões para calibração — NÃO estavam no spec Higgsfield original
    parser.add_argument("--only-character", action="store_true",
                        help="(extensão) Roda só etapa 3 — gera 2-3 candidatos de personagem e para.")
    parser.add_argument("--only-boards", action="store_true",
                        help="(extensão) Roda só etapas 3-5 — gera personagem + boards e para (sem clips).")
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
    luma = LumaAPI(Config.LUMA_AGENTS_API_KEY)
    wavespeed = WavespeedAPI(Config.WAVESPEED_KEY)
    state = PipelineState(args.state)
    os.makedirs(args.output, exist_ok=True)

    n_boards, clip_durations, arc_roles = calculate_pipeline(args.duration)
    print(f"\n Pipeline: {n_boards} boards × {clip_durations} segundos")
    print(f" Arc roles: {arc_roles}\n")

    # ────────────────────────────────────────────
    # ETAPA 1: Budget guard
    # ────────────────────────────────────────────
    # Provider: external_guard (plugins/nanobanana/skills/generate-ad/lib/external_guard.py)
    # Substitui o GET /balance da Higgsfield. Luma e Wavespeed não expõem saldo
    # pré-pago consultável — usamos hard cap em USD por phase no lugar.
    print("[ 1/9 ] Inicializando budget guard...")
    from lib.external_guard import ExternalGuard
    guard = ExternalGuard.from_defaults(
        phase="ugc-pipeline",
        providers={"lumalabs": ("2.00", "5.00"),
                   "wavespeed": ("60.00", "120.00")}
    )
    print(f"        Cap Luma: ${guard.cap('lumalabs')} | Cap Wavespeed: ${guard.cap('wavespeed')}")

    # ────────────────────────────────────────────
    # ETAPA 2: Hospedar produto em URL pública (catbox.moe)
    # ────────────────────────────────────────────
    # Provider: catbox.moe (api/catbox.py :: upload_file()). Luma exige URL pública
    # OU base64 inline (≤50MB); Wavespeed exige URL pública. catbox.moe é o host
    # canônico (Decisão 6 — ver references/specs/decisions.md).
    #
    # Request shape:
    #   POST https://catbox.moe/user/api.php
    #   form-data:
    #     reqtype=fileupload
    #     fileToUpload=@<local_path>
    #     userhash=<CATBOX_USERHASH>   # opcional; vazio = anônimo
    #
    # Response: 200 OK, corpo plain-text = URL final
    #   ex: "https://files.catbox.moe/abc123.png"
    #
    # Python (requests):
    #   import requests
    #   files = {"fileToUpload": open(local_path, "rb")}
    #   data = {"reqtype": "fileupload"}
    #   if os.getenv("CATBOX_USERHASH"):
    #       data["userhash"] = os.environ["CATBOX_USERHASH"]
    #   r = requests.post("https://catbox.moe/user/api.php", data=data, files=files, timeout=60)
    #   r.raise_for_status()
    #   public_url = r.text.strip()   # plain-text body, não JSON
    #
    # Limites: 200MB/arquivo, permanente até deletar. Trade-off de exposure
    # pública aceito até migração para R2/S3 (Decisão 6).
    # Substitui Higgsfield upload → media_input id.
    print("[ 2/9 ] Hospedando produto em URL pública (catbox.moe)...")
    if state.state.get("product"):
        product_url = state.state["product"]["public_url"]
        print(f"        Produto já hospedado: {product_url}")
    else:
        product_url = host_public_url(args.product)
        state.set_product(args.product, product_url)
        print(f"        Produto: {product_url}")

    # ────────────────────────────────────────────
    # ETAPA 3: Personagem (Lumalabs uni-1-max)
    # ────────────────────────────────────────────
    # Provider: Lumalabs uni-1-max (atualizado de Soul 2.0). Sem seed, sem character_id —
    # over-generate 2-3 candidatos e o orquestrador (ou humano em --only-character)
    # escolhe o melhor. Prompt template em references/prompts/character.md.
    # Variety roll continua existindo como conceito (personagem precisa variar entre vídeos)
    # mas o mecanismo é prompt + ref images, não um knob específico de provider.
    # Ver references/character-calibration.md.
    if state.character_done():
        print("[ 3/9 ] Personagem já gerada — pulando")
        character_url = state.get_character_url()
    elif args.person:
        print("[ 3/9 ] Usando foto fornecida como personagem...")
        person_url = host_public_url(args.person)
        state.set_character(gen_id="user-provided", url=person_url,
                            cost_usd=0, provider="user")
        character_url = person_url
    else:
        print("[ 3/9 ] Gerando personagem via Lumalabs uni-1-max...")
        from steps.character import build_character_prompt, pick_best_candidate

        prompt = build_character_prompt(target=args.target, product_url=product_url)
        # Over-generate 2-3 candidatos (mitigação de "sem seed = sem reprodutibilidade")
        N_CANDIDATES = 3
        candidates = []
        for i in range(N_CANDIDATES):
            sub = luma.submit(prompt=prompt, aspect_ratio="9:16", image_refs=[])
            guard.charge("lumalabs", "0.10")
            gen = luma.poll(sub["id"], state=state, step="character", k=0)
            candidates.append({"gen_id": gen["id"], "url": gen["output"][0]["url"], "cost_usd": "0.10"})

        chosen = pick_best_candidate(candidates)   # heurística + opcional revisão humana
        state.set_character(chosen["gen_id"], chosen["url"],
                            cost_usd=sum(Decimal(c["cost_usd"]) for c in candidates))
        character_url = chosen["url"]
        print(f"        Personagem escolhida: {chosen['gen_id']}")

    if args.only_character:
        print("\n[--only-character] parando aqui — candidatos em state.json")
        return

    # ────────────────────────────────────────────
    # ETAPA 4: Monólogo
    # ────────────────────────────────────────────
    # Sem mudança de provider. Ajuste de limite: Seedance audio-sync degrada >10s
    # de fala contínua → 5-10 palavras × 2 linhas por clip de 15s.
    if state.state["monologue"]:
        print("[ 4/9 ] Monólogo já escrito — pulando")
        monologue_segments = state.state["monologue"]
    else:
        print("[ 4/9 ] Gerando monólogo (5-10 palavras × 2 linhas por clip)...")
        from steps.monologue import generate_monologue

        monologue_segments = generate_monologue(
            brief=args.brief,
            target=args.target,
            n_boards=n_boards,
            clip_durations=clip_durations,
            arc_roles=arc_roles,
            language=args.language,
            max_words_per_line=10,    # Seedance audio sync constraint
            lines_per_clip=2
        )
        state.set_monologue(monologue_segments)
        print(f"        {sum(len(s.split()) for s in monologue_segments)} palavras total")

    # ────────────────────────────────────────────
    # ETAPA 5: Boards (Lumalabs uni-1-max com refs)
    # ────────────────────────────────────────────
    # Provider: Lumalabs uni-1-max (atualizado de imagegen_2_0/@Image3).
    # Cada board usa 2-3 image_refs com roles labeled no prompt:
    #   (a) face do personagem — preserve identity
    #   (b) board anterior — continuidade visual (k>1)
    #   (c) opcional: style/scene ref
    # Refs por URL pública. web_search: false para não contaminar identidade.
    print(f"[ 5/9 ] Gerando {n_boards} boards via Lumalabs...")

    # Board 1 — solo (âncora dos demais; usa só personagem + produto como refs)
    if not state.board_done(1):
        print("        Board 1/1 solo (sem prev_board)...")
        from steps.boards import build_board_prompt
        prompt = build_board_prompt(
            k=1, n=n_boards,
            arc_role=arc_roles[0],
            duration=clip_durations[0],
            product_url=product_url,
            character_url=character_url,
            prev_board_url=None,
            monologue_segment=monologue_segments[0]
        )
        sub = luma.submit(prompt=prompt, aspect_ratio="9:16",
                          image_refs=[{"url": character_url}, {"url": product_url}])
        guard.charge("lumalabs", "0.115")
        gen = luma.poll(sub["id"], state=state, step="board", k=1)
        state.set_board(1, gen["id"], gen["output"][0]["url"], cost_usd="0.115")

    # Boards 2..N em lotes de MAX_CONCURRENT_IMAGES
    batch_start = 2
    while batch_start <= n_boards:
        batch_end = min(batch_start + Config.MAX_CONCURRENT_IMAGES - 1, n_boards)
        prev_board_url = state.get_board_url(batch_start - 1)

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
                    product_url=product_url,
                    character_url=character_url,
                    prev_board_url=prev_board_url,
                    monologue_segment=monologue_segments[k-1]
                )
                sub = luma.submit(
                    prompt=prompt, aspect_ratio="9:16",
                    image_refs=[
                        {"url": character_url},       # role: face — preserve identity
                        {"url": prev_board_url},      # role: previous frame — continuity
                        {"url": product_url},         # role: product — visual anchor
                    ]
                )
                guard.charge("lumalabs", "0.115")
                jobs[k] = sub["id"]

            # Poll todos em paralelo
            with ThreadPoolExecutor(max_workers=len(jobs)) as executor:
                futures = {
                    executor.submit(luma.poll, gen_id, state=state, step="board", k=k): k
                    for k, gen_id in jobs.items()
                }
                for future in as_completed(futures):
                    k = futures[future]
                    try:
                        gen = future.result()
                        state.set_board(k, jobs[k], gen["output"][0]["url"], cost_usd="0.115")
                    except NSFWError as e:
                        handle_nsfw_board(k, e, state, luma, character_url, product_url,
                                          arc_roles, clip_durations, monologue_segments, n_boards)

        batch_start = batch_end + 1

    print(f"        Todos os {n_boards} boards prontos ✓")

    if args.only_boards:
        print("\n[--only-boards] parando aqui — boards em state.json + diretório local")
        return

    # ────────────────────────────────────────────
    # ETAPA 6: Clips (Wavespeed Seedance 2.0 i2v com áudio)
    # ────────────────────────────────────────────
    # Provider: Wavespeed Seedance 2.0 image-to-video (atualizado de Higgsfield Seedance).
    # generate_audio=true → áudio sincronizado com lip-sync gerado na mesma chamada.
    # Diálogo PT-BR inline no prompt: '...She speaks in Portuguese: "..."'
    # Considerar variante seedance-2.0-fast (~17% mais barata).
    print(f"[ 6/9 ] Gerando {n_boards} clips via Wavespeed Seedance 2.0...")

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
                board_url = state.get_board_url(k)
                prompt = build_clip_prompt(
                    k=k, n=n_boards,
                    board_url=board_url,
                    character_url=character_url,
                    product_url=product_url,
                    arc_role=arc_roles[k-1],
                    duration=clip_durations[k-1],
                    monologue_segment=monologue_segments[k-1],   # inline em PT-BR
                    language=args.language
                )
                sub = wavespeed.submit(
                    image_url=board_url,
                    prompt=prompt,
                    duration=clip_durations[k-1],
                    aspect_ratio="9:16",
                    resolution="720p",
                    generate_audio=True
                )
                guard.charge("wavespeed", "3.24")
                jobs[k] = sub["data"]["id"]

            with ThreadPoolExecutor(max_workers=len(jobs)) as executor:
                futures = {
                    executor.submit(wavespeed.poll, gen_id, state=state, step="clip", k=k): k
                    for k, gen_id in jobs.items()
                }
                for future in as_completed(futures):
                    k = futures[future]
                    try:
                        gen = future.result()
                        # Wavespeed URLs são efêmeros (TTL <24h, possivelmente bem menos)
                        # — download imediato é feito na etapa 7.
                        state.set_clip(k, jobs[k], gen["data"]["outputs"][0], cost_usd="3.24")
                    except NSFWError as e:
                        handle_nsfw_clip(k, e, state, wavespeed, luma,
                                         character_url, product_url, monologue_segments,
                                         arc_roles, clip_durations, n_boards)

        batch_start = batch_end + 1

    print(f"        Todos os {n_boards} clips prontos ✓")
    
    # ────────────────────────────────────────────
    # ETAPA 7: Download dos clips
    # ────────────────────────────────────────────
    # URLs do Wavespeed expiram (TTL UNKNOWN, tratar como <24h — provavelmente bem menos).
    # URLs do Luma têm TTL = 1h. Por isso baixamos IMEDIATAMENTE após o `completed`.
    # Esta etapa também serve para validar integridade (probe ffmpeg).
    print("[ 7/9 ] Baixando clips (URLs Wavespeed expiram rápido)...")
    from steps.montage import download_clip, verify_clip

    for k in range(1, n_boards + 1):
        clip_url = state.state["clips"][str(k)]["url"]
        local_path = f"{args.output}/clip_{k}.mp4"

        if not os.path.exists(local_path):
            download_clip(clip_url, local_path)

        valid, details = verify_clip(local_path)
        if not valid:
            raise RuntimeError(f"clip_{k}.mp4 inválido: {details}")

        state.set_clip(k, state.state["clips"][str(k)]["gen_id"],
                       clip_url, local_path=local_path)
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
    # Áudio vem dentro do .mp4 do Seedance — Whisper roda direto no final.mp4.
    print("[ 9/9 ] Gerando legendas sincronizadas...")
    try:
        from steps.montage import generate_synced_srt
        srt_path = f"{args.output}/subs.srt"
        generate_synced_srt(final_path, srt_path)
        print(f"        {srt_path} ✓")
    except ImportError:
        print("        Whisper não instalado — gerando SRT estimado a partir do monólogo")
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
    print(f"  Custo total: ${state.total_cost_usd()}")
    if Config.MOCK_MODE:
        print("  ⚠️  MOCK MODE — nenhum dólar foi consumido")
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

Para calibração (gerar só personagem ou só boards e parar — extensões nossas):
```python
result = terminal(
    command="python skill.py --only-character "
            "--target 'mulher 65 anos menopausa' "
            "--output /tmp/ugc_calib"
)
```

---

## .env.example

```bash
# APIs — ambas vêm do Infisical global (SessionStart hook auto-exporta)
LUMA_AGENTS_API_KEY=lk_xxx       # novo — adicionar ao Infisical project global
WAVESPEED_KEY=wsk_xxx            # já existe no Infisical

# Desenvolvimento
MOCK_MODE=false                  # true para testar sem gastar dólares

# Concurrency — defaults conservadores
MAX_CONCURRENT_IMAGES=4          # Luma (rate limits UNKNOWN, ajustar após smoke)
MAX_CONCURRENT_VIDEOS=8          # Wavespeed (Silver tier suporta)

# Polling — Luma é mais rápido que Wavespeed
LUMA_POLL_INTERVAL=2             # segundos
WAVESPEED_POLL_INTERVAL=8        # segundos

# Timeouts
JOB_TIMEOUT=900                  # segundos — 15 minutos por job

# Pipeline
LANGUAGE=pt-BR
OUTPUT_DIR=./output
STATE_FILE=./pipeline_state.json
```

---

## API call examples (concretos)

### Lumalabs uni-1-max — submit + poll

```python
import os, time, requests

LUMA_BASE = "https://agents.lumalabs.ai/v1"
HEADERS = {
    "Authorization": f"Bearer {os.environ['LUMA_AGENTS_API_KEY']}",
    "Content-Type": "application/json",
}

# Submit (board com 2 image refs)
payload = {
    "model": "uni-1-max",
    "type": "image",
    "prompt": (
        "Brazilian woman, 65 yo, kitchen, holding creatine jar, mid-conversation gesture. "
        "9:16 portrait. First ref is the character's face — preserve identity exactly. "
        "Second is the previous frame for visual continuity (camera angle, lighting, wardrobe)."
    ),
    "aspect_ratio": "9:16",
    "output_format": "png",
    "image_ref": [
        {"url": "https://cdn.douravita.com.br/ugc/character-7a8b.png"},   # face — preserve identity
        {"url": "https://cdn.douravita.com.br/ugc/board-04.png"},          # previous frame
    ],
    "web_search": False,   # não contaminar identidade
}
r = requests.post(f"{LUMA_BASE}/generations", json=payload, headers=HEADERS, timeout=30)
r.raise_for_status()
gen_id = r.json()["id"]   # e.g. "gen_abc123..."

# Poll
while True:
    g = requests.get(f"{LUMA_BASE}/generations/{gen_id}", headers=HEADERS, timeout=30).json()
    state = g["state"]   # queued | processing | completed | failed
    if state == "completed":
        image_url = g["output"][0]["url"]    # TTL = 1h — baixar imediato
        break
    if state == "failed":
        raise RuntimeError(f"Luma failed: {g.get('failure_code')} — {g.get('failure_reason')}")
    time.sleep(2)    # LUMA_POLL_INTERVAL
```

Estados: `queued | processing | completed | failed`.
Failure codes a tratar: `content_moderated`, `generation_failed`, `budget_exhausted`, `output_not_found`.
Headers úteis: `X-Request-Id` (echo para logging), rate-limit headers.

### Wavespeed Seedance 2.0 i2v — submit + poll

```python
import os, time, requests

WS_BASE = "https://api.wavespeed.ai/api/v3"
HEADERS = {
    "Authorization": f"Bearer {os.environ['WAVESPEED_KEY']}",
    "Content-Type": "application/json",
}

# Submit (clip 15s 720p 9:16 com áudio PT-BR inline)
payload = {
    "image": "https://cdn.douravita.com.br/ugc/board-04.png",
    "prompt": (
        "Brazilian woman, kitchen, holds creatine jar to camera, warm afternoon light. "
        "She speaks in Portuguese: \"Eu tinha 65 anos quando comecei a creatina.\" "
        "She nods, then continues: \"Hoje subo escada sem cansar.\" "
        "Natural lip-sync, calm cadence."
    ),
    "duration": 15,
    "aspect_ratio": "9:16",
    "resolution": "720p",
    "generate_audio": True,
}
r = requests.post(
    f"{WS_BASE}/bytedance/seedance-2.0/image-to-video",   # ou seedance-2.0-fast (~17% mais barato)
    json=payload, headers=HEADERS, timeout=30,
)
r.raise_for_status()
gen_id = r.json()["data"]["id"]

# Poll
while True:
    g = requests.get(f"{WS_BASE}/predictions/{gen_id}", headers=HEADERS, timeout=30).json()
    status = g["data"]["status"]   # created | processing | completed | failed
    if status == "completed":
        video_url = g["data"]["outputs"][0]   # TTL UNKNOWN (<24h) — baixar imediato
        break
    if status == "failed":
        raise RuntimeError(f"Wavespeed failed: {g['data'].get('error')}")
    time.sleep(8)    # WAVESPEED_POLL_INTERVAL
```

Quirks Wavespeed (do `MIGRATION.md`):
- Diálogo PT-BR vai inline no `prompt`, formato `She speaks in Portuguese: "..."`. Não é param separado.
- Audio sync degrada após ~10s de fala contínua — quebrar em 2 linhas curtas por clip de 15s.
- PT-BR não é benchmarked publicamente — gerar 2-3 testes de QA antes de bater nos 220s.
- Refs adicionais (até 4): param name UNKNOWN — provavelmente `reference_images: []`, confirmar.
- `webhook_url` é suportado mas estamos usando polling.

---

## NSFW handling — por provider

A estratégia original (3 tiers progressivos: outfit safe → simplificação → regeneração) é mantida, mas os sinais e o custo de retry mudam por provider.

### Lumalabs (etapas 3 e 5)

| Item | Detalhe |
|---|---|
| Sinal | `state == "failed"` AND `failure_code == "content_moderated"` |
| Refund | **Automático** — retry é cost-safe |
| Tier 1 | Adicionar `SAFE_OUTFIT_SUFFIX` ao prompt (camisa fechada, calça longa, etc.) |
| Tier 2 | Regenerar com prompt simplificado (sem pose explícita) |
| Tier 3 | Regenerar personagem do zero (raro — só se Luma rejeita o personagem-base) |
| Log | `state.nsfw_log[] += {phase, item_id, tier, failure_code, request_id, prompt_used}` |

```python
def handle_nsfw_board(k, err, state, luma, character_url, product_url, ...):
    SAFE_OUTFIT_SUFFIX = ", wearing closed shirt, long pants, modest framing"
    for tier in (1, 2, 3):
        prompt = build_board_prompt(...)
        if tier == 1:
            prompt += SAFE_OUTFIT_SUFFIX
        elif tier == 2:
            prompt = simplify_pose(prompt)
        # tier 3 → regenerar personagem antes
        sub = luma.submit(prompt=prompt, image_refs=[...])
        try:
            gen = luma.poll(sub["id"])
            state.set_board(k, gen["id"], gen["output"][0]["url"], cost_usd="0.115")
            state.log_nsfw("board", k, {"provider": "lumalabs", "tier": tier,
                                        "failure_code": err.code, "request_id": err.request_id})
            return
        except NSFWError:
            continue
    raise RuntimeError(f"board {k}: NSFW 3 tiers — fail")
```

### Wavespeed Seedance (etapa 6)

| Item | Detalhe |
|---|---|
| Sinal | `data.status == "failed"` AND `data.error` contém keyword (UNKNOWN exato — probar em produção) |
| Refund | **UNKNOWN** — provavelmente não automático, confirmar no primeiro hit |
| Tier 1 | Adicionar SAFE suffix ao prompt do clip |
| Tier 2 | Regenerar board (etapa 5) com pose simplificada, depois re-submeter clip |
| Tier 3 | Falhar pipeline e logar — Seedance não rejeita personagem, só conteúdo do clip |
| Log | igual ao Luma, com `provider: "wavespeed"` |

```python
def handle_nsfw_clip(k, err, state, wavespeed, luma, character_url, product_url, ...):
    SAFE_CLIP_SUFFIX = ", modest framing, no skin focus, hands visible"
    # Tier 1
    prompt = build_clip_prompt(...) + SAFE_CLIP_SUFFIX
    sub = wavespeed.submit(image_url=state.get_board_url(k), prompt=prompt, ...)
    try:
        gen = wavespeed.poll(sub["data"]["id"])
        state.set_clip(k, sub["data"]["id"], gen["data"]["outputs"][0], cost_usd="3.24")
        state.log_nsfw("clip", k, {"provider": "wavespeed", "tier": 1, ...})
        return
    except NSFWError:
        pass
    # Tier 2 — regenerar board com pose simplificada e re-submeter
    # ... (regen board via luma com pose simplificada, depois novo clip)
    # Tier 3 — fail pipeline
    raise RuntimeError(f"clip {k}: NSFW 3 tiers — fail")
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

*Documentação do orquestrador — Lumalabs uni-1-max + Wavespeed Seedance 2.0 i2v. Histórico Higgsfield em `MIGRATION.md`.*

