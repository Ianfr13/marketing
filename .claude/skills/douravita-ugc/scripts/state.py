"""
PipelineState — persistência atômica do estado do pipeline UGC.

Schema canônico conforme Decisão 10 (ver references/specs/decisions.md).
Custos em Decimal serializados como string no JSON; horários em ISO8601
UTC aware (`datetime.now(timezone.utc).isoformat()`).

Resumir uma execução interrompida: `PipelineState.load(path)` lê o JSON
existente; `last_completed_step` é a chave do resume. Setters chamam
`save()` ao final — escrita atômica via tempfile + os.replace.

Uso típico:
    state = PipelineState.new(Path("pipeline_state.json"))
    state.set_product(local, url)
    state.set_character(gen_id, "wavespeed-gpt-image-2", local, url, Decimal("0.50"), 0)
    state.mark_step("character")
"""

from __future__ import annotations

import json
import logging
import os
import tempfile
import uuid
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
from typing import Any, Literal

logger = logging.getLogger(__name__)


# Etapas válidas (Decisão 10). "product" é o nome canônico para o upload.
StepName = Literal[
    "saldo",
    "upload",
    "product",
    "character",
    "monologue",
    "boards",
    "clips",
    "download",
    "montage",
    "srt",
]


def _now_iso() -> str:
    """ISO8601 timezone-aware UTC (sufixo +00:00)."""
    return datetime.now(timezone.utc).isoformat()


def _dec(value: Decimal | str | int | float | None) -> Decimal:
    """Converte valor para Decimal sem passar por float quando possível."""
    if value is None:
        return Decimal("0")
    if isinstance(value, Decimal):
        return value
    return Decimal(str(value))


class PipelineState:
    """Estado persistido do pipeline UGC com escrita atômica em disco."""

    def __init__(self, path: Path, state: dict[str, Any]) -> None:
        self.path: Path = Path(path)
        self.state: dict[str, Any] = state

    # ------------------------------------------------------------------
    # Factory / loaders
    # ------------------------------------------------------------------
    @classmethod
    def new(cls, path: Path) -> "PipelineState":
        """Cria um state fresh com trace_id novo e timestamp de início."""
        trace_id = uuid.uuid4().hex[:12]
        state: dict[str, Any] = {
            "started_at": _now_iso(),
            "last_completed_step": None,
            "trace_id": trace_id,
            # Etapa 0: snapshot integral do briefing.yaml validado.
            # Trava a fundação imutável da run (personagem, local, produto,
            # video, camera_strategy). `produto.imagem` é serializado como
            # string absoluta pra ser JSON-safe.
            "briefing": None,
            "product": None,
            "character": None,
            "monologue": None,
            # Etapa 5: output de camera_table.validate_band_coverage —
            # {"distribution": {...}, "missing_bands": [...], "ok": bool}.
            # None antes da Etapa 5 rodar.
            "bands_distribution": None,
            "boards": {},
            "clips": {},
            "nsfw_log": [],
            "cost_total_usd": "0.00",
            "final_video": None,
            # D10/D11 — dynamic-prompts fields
            "plan": None,
            "character_prompt": None,
            "visual_prompts": None,
            "retry_log": [],
            # Decisão 14 — multi-ref pool global (deduped por path em product step)
            # Schema: {name: {local_path, public_url, uploaded_at}}
            "extra_refs": {},
            # Warnings não-fatais (ex: multiref_fallback no clip K).
            # Schema do item: {phase, item_id, code, message, ts}
            "warnings": [],
        }
        instance = cls(Path(path), state)
        instance.save()
        logger.info("PipelineState criado: %s (trace_id=%s)", path, trace_id)
        return instance

    @classmethod
    def load(cls, path: Path) -> "PipelineState":
        """Carrega state existente do disco. Retoma a partir do JSON salvo."""
        path = Path(path)
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        last = data.get("last_completed_step")
        trace = data.get("trace_id", "<missing>")
        # Backwards-compat: states antigos (pré-briefing-driven) não tinham
        # esses campos. Garante presença com default None e avisa que pipeline
        # provavelmente falha na Etapa 0 — usuário deveria iniciar run nova.
        if "briefing" not in data:
            logger.warning(
                "loading legacy state without briefing — pipeline will likely "
                "fail on Etapa 0 — recommend new run"
            )
            data["briefing"] = None
        if "bands_distribution" not in data:
            data["bands_distribution"] = None
        # D10/D11 backwards-compat: states antigos não tinham esses campos.
        data.setdefault("plan", None)
        data.setdefault("character_prompt", None)
        data.setdefault("visual_prompts", None)
        data.setdefault("retry_log", [])
        # Backwards-compat: states pré-2026-05-19 usavam Lumalabs uni-1-max
        # como provider de character/boards. Apenas avisa — não muta o campo;
        # o resume vai re-gerar com gpt-image-2 a partir do step interrompido.
        char = data.get("character") or {}
        if char.get("provider") == "lumalabs":
            logger.debug(
                "state legacy detectado — character.provider='lumalabs'; "
                "pipeline atual usa gpt-image-2, resume vai re-gerar com novo provider."
            )
        boards = data.get("boards") or {}
        if any(
            (b or {}).get("provider") == "lumalabs" for b in boards.values()
        ):
            logger.debug(
                "state legacy detectado — boards com provider='lumalabs'; "
                "pipeline atual usa gpt-image-2, resume vai re-gerar com novo provider."
            )
        logger.info(
            "PipelineState carregado: %s (trace_id=%s, last_completed_step=%s)",
            path,
            trace,
            last,
        )
        return cls(path, data)

    # ------------------------------------------------------------------
    # Persistência atômica
    # ------------------------------------------------------------------
    def save(self) -> None:
        """Escreve o JSON no disco de forma atômica (tempfile + os.replace)."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        # NamedTemporaryFile no mesmo diretório garante replace atômico em FS POSIX.
        fd, tmp_name = tempfile.mkstemp(
            prefix=self.path.name + ".",
            suffix=".tmp",
            dir=str(self.path.parent),
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                json.dump(self.state, fh, indent=2, ensure_ascii=False, default=str)
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(tmp_name, self.path)
        except Exception:
            # Best-effort cleanup; não mascarar a exceção original.
            try:
                os.unlink(tmp_name)
            except OSError:
                pass
            raise

    # ------------------------------------------------------------------
    # Custo
    # ------------------------------------------------------------------
    def _accumulate_cost(self, cost_usd: Decimal | str | int | float | None) -> None:
        if cost_usd is None:
            return
        total = _dec(self.state.get("cost_total_usd", "0.00")) + _dec(cost_usd)
        self.state["cost_total_usd"] = str(total)

    def total_cost_usd(self) -> Decimal:
        """Retorna o custo total acumulado como Decimal."""
        return _dec(self.state.get("cost_total_usd", "0.00"))

    # ------------------------------------------------------------------
    # Setters
    # ------------------------------------------------------------------
    def set_briefing(self, briefing: dict[str, Any]) -> None:
        """Etapa 0: salva cópia integral do briefing validado.

        Converte `produto.imagem` (que pode chegar como `pathlib.Path`) para
        string absoluta — o JSON precisa ser serializável sem `default=str`
        comer informação importante. Demais campos seguem dict-puro.
        """
        snapshot: dict[str, Any] = dict(briefing)
        produto = snapshot.get("produto")
        if isinstance(produto, dict) and "imagem" in produto:
            produto = dict(produto)
            imagem = produto["imagem"]
            if isinstance(imagem, Path):
                produto["imagem"] = str(imagem.resolve())
            else:
                # str / PathLike — normaliza para str absoluta quando possível.
                produto["imagem"] = str(Path(str(imagem)).resolve())
            snapshot["produto"] = produto
        self.state["briefing"] = snapshot
        # BUG fix (2026-05-19): só marca "briefing" se o state for fresh.
        # Antes, set_briefing era chamado a TODA invocação (inclusive
        # --resume) e sobrescrevia last_completed_step="briefing", forçando
        # o resume a re-executar TODOS os steps subsequentes (character,
        # monologue, boards...) e regerando crédito a cada run.
        if self.state.get("last_completed_step") is None:
            self.state["last_completed_step"] = "briefing"
        self.save()

    def set_bands_distribution(self, result: dict[str, Any]) -> None:
        """Etapa 5: salva output de `camera_table.validate_band_coverage`.

        Esperado: `{"distribution": {TIGHT: int, MID: int, WIDE: int},
        "missing_bands": [...], "ok": bool}`.
        """
        self.state["bands_distribution"] = dict(result)
        self.state["last_completed_step"] = "band_coverage"
        self.save()

    def set_product(self, local_path: str, public_url: str) -> None:
        """Registra produto após upload para catbox."""
        self.state["product"] = {
            "local_path": local_path,
            "public_url": public_url,
            "uploaded_at": _now_iso(),
        }
        self.state["last_completed_step"] = "product"
        self.save()

    def set_character(
        self,
        gen_id: str,
        provider: str,
        local_path: str,
        public_url: str,
        cost_usd: Decimal,
        candidate_idx: int,
        visual_description: str | None = None,
    ) -> None:
        """Registra character keyframe escolhido entre N candidatos.

        `visual_description` (opcional) — descrição extraída por VLM da
        personagem realmente gerada. Quando presente, override do prompt
        hardcoded em boards.py (lido via `get_character_visual_description`).
        """
        cost_str = str(_dec(cost_usd))
        entry: dict[str, Any] = {
            "gen_id": gen_id,
            "provider": provider,
            "local_path": local_path,
            "public_url": public_url,
            "cost_usd": cost_str,
            "created_at": _now_iso(),
            "candidate_idx": candidate_idx,
        }
        if visual_description is not None:
            entry["visual_description"] = visual_description
        self.state["character"] = entry
        self._accumulate_cost(cost_usd)
        self.state["last_completed_step"] = "character"
        self.save()

    def set_monologue(self, chunks: list[dict[str, Any]], validated: bool) -> None:
        """Registra monólogo (lista de chunks board-aligned) + flag de validação."""
        self.state["monologue"] = {
            "chunks": chunks,
            "validated": validated,
        }
        self.state["last_completed_step"] = "monologue"
        self.save()

    def set_board(
        self,
        idx: int,
        gen_id: str,
        provider: str,
        local_path: str,
        public_url: str,
        cost_usd: Decimal,
        arc_role: str,
        *,
        local_slug: str | None = None,
        extra_ref_names: list[str] | None = None,
        is_transition_board: bool = False,
    ) -> None:
        """Registra board #idx (1-based). Preserva retry_count acumulado.

        Campos opcionais v2 additive:
          - local_slug: identificador do local (de briefing.locais[]) — None se legacy.
          - extra_ref_names: lista de nomes em state.extra_refs usados como refs
            adicionais no gpt-image-2/edit. Default [].
          - is_transition_board: True se board é último do local A antes de B.
        """
        cost_str = str(_dec(cost_usd))
        key = str(idx)
        prev = self.state["boards"].get(key, {})
        retry_count = int(prev.get("retry_count", 0))
        entry: dict[str, Any] = {
            "gen_id": gen_id,
            "provider": provider,
            "local_path": local_path,
            "public_url": public_url,
            "cost_usd": cost_str,
            "created_at": _now_iso(),
            "arc_role": arc_role,
            "retry_count": retry_count,
        }
        if local_slug is not None:
            entry["local_slug"] = local_slug
        if extra_ref_names:
            entry["extra_ref_names"] = list(extra_ref_names)
        if is_transition_board:
            entry["is_transition_board"] = True
        self.state["boards"][key] = entry
        self._accumulate_cost(cost_usd)
        self.save()

    def set_clip(
        self,
        idx: int,
        gen_id: str,
        provider: str,
        local_path: str,
        public_url: str | None,
        cost_usd: Decimal,
        *,
        endpoint_used: str | None = None,
    ) -> None:
        """Registra clip i2v #idx (1-based). public_url pode ser None (só local).

        Campo opcional v2: endpoint_used identifica qual chamada Seedance produziu
        este clip (ex: "image-to-video", "reference-to-video",
        "image-to-video (fallback)"). None se legacy.
        """
        cost_str = str(_dec(cost_usd))
        key = str(idx)
        prev = self.state["clips"].get(key, {})
        retry_count = int(prev.get("retry_count", 0))
        entry: dict[str, Any] = {
            "gen_id": gen_id,
            "provider": provider,
            "local_path": local_path,
            "public_url": public_url,
            "cost_usd": cost_str,
            "created_at": _now_iso(),
            "retry_count": retry_count,
        }
        if endpoint_used is not None:
            entry["endpoint_used"] = endpoint_used
        self.state["clips"][key] = entry
        self._accumulate_cost(cost_usd)
        self.save()

    # ------------------------------------------------------------------
    # v2 additive helpers — extra_refs pool + warnings
    # ------------------------------------------------------------------

    def set_extra_ref(self, name: str, local_path: str, public_url: str) -> None:
        """Registra ref extra (multi-ref pool). Idempotente — dedup por name."""
        self.state.setdefault("extra_refs", {})[name] = {
            "local_path": local_path,
            "public_url": public_url,
            "uploaded_at": _now_iso(),
        }
        self.save()

    def get_extra_ref_url(self, name: str) -> str | None:
        """URL catbox do extra ref, ou None se não foi uploaded."""
        entry = self.state.get("extra_refs", {}).get(name)
        if not entry:
            return None
        return entry.get("public_url")

    def get_extra_refs_for_board(
        self, briefing: dict[str, Any], board_idx: int
    ) -> list[str]:
        """URLs dos extra refs para board K, na ordem declarada no briefing.

        Lê `briefing.boards_overrides[K].extra_refs[*].name` e mapeia via
        state.extra_refs. Retorna [] se nenhum override ou pool vazio.
        """
        overrides = briefing.get("boards_overrides") or {}
        ov = overrides.get(board_idx) or overrides.get(str(board_idx))
        if not isinstance(ov, dict):
            return []
        extras = ov.get("extra_refs") or []
        urls: list[str] = []
        for ref in extras:
            if not isinstance(ref, dict):
                continue
            name = ref.get("name")
            url = self.get_extra_ref_url(name) if name else None
            if url:
                urls.append(url)
        return urls

    def log_warning(
        self, phase: str, item_id: Any, code: str, message: str
    ) -> None:
        """Loga warning não-fatal em state.warnings[]. Persiste em disco."""
        self.state.setdefault("warnings", []).append({
            "phase": phase,
            "item_id": item_id,
            "code": code,
            "message": message,
            "ts": _now_iso(),
        })
        self.save()

    def log_nsfw(
        self,
        phase: str,
        item_id: str,
        provider: str,
        tier: int,
        failure_code: str,
        request_id: str,
    ) -> None:
        """Anexa uma entrada ao nsfw_log com timestamp UTC."""
        self.state["nsfw_log"].append(
            {
                "phase": phase,
                "item_id": item_id,
                "provider": provider,
                "tier": tier,
                "failure_code": failure_code,
                "request_id": request_id,
                "timestamp": _now_iso(),
            }
        )
        self.save()

    # ------------------------------------------------------------------
    # D10/D11 — dynamic-prompts setters
    # ------------------------------------------------------------------
    def set_plan(self, plan: dict) -> None:
        """Salva o output da Call 1 (PLAN) em state['plan']."""
        self.state["plan"] = plan
        self.save()

    def set_character_prompt(self, prompt: str) -> None:
        """Salva o output da Call 2 em state['character_prompt']."""
        self.state["character_prompt"] = prompt
        self.save()

    def set_visual_prompts(self, vp: dict) -> None:
        """Salva o output da Call 3 em state['visual_prompts'] com boards/clips."""
        self.state["visual_prompts"] = vp
        self.save()

    def log_retry(
        self,
        phase: str,
        item_id: str,
        attempt: int,
        error: str,
        backoff_s: float,
    ) -> None:
        """Adiciona entry ao retry_log[] com timestamp UTC."""
        entry = {
            "phase": phase,
            "item_id": item_id,
            "attempt": attempt,
            "error": error,
            "backoff_s": backoff_s,
            "timestamp": _now_iso(),
        }
        self.state.setdefault("retry_log", []).append(entry)
        self.save()

    def mark_step(self, step: str) -> None:
        """Atualiza last_completed_step e persiste."""
        self.state["last_completed_step"] = step
        self.save()

    def increment_retry(self, kind: Literal["board", "clip"], idx: int) -> int:
        """Incrementa retry_count do board/clip idx. Retorna o novo valor.

        Cria a entrada com retry_count=1 se ainda não existe (caso útil
        quando tentativas anteriores falharam antes de chamar set_board/set_clip).
        """
        if kind == "board":
            bucket = self.state["boards"]
        elif kind == "clip":
            bucket = self.state["clips"]
        else:  # defensive — Literal já filtra estática
            raise ValueError(f"increment_retry: kind inválido: {kind!r}")

        key = str(idx)
        entry = bucket.get(key)
        if entry is None:
            entry = {"retry_count": 1}
            bucket[key] = entry
        else:
            entry["retry_count"] = int(entry.get("retry_count", 0)) + 1
        self.save()
        return int(entry["retry_count"])

    # ------------------------------------------------------------------
    # Getters
    # ------------------------------------------------------------------
    def get_character_url(self) -> str | None:
        """URL pública do character keyframe, ou None se ainda não gerado."""
        char = self.state.get("character")
        if not char:
            return None
        return char.get("public_url")

    def get_character_visual_description(self) -> str | None:
        """Descrição visual da personagem realmente gerada — extraída por VLM
        (ou inserida manualmente) após a etapa 3. Quando presente, sobrescreve
        a descrição hardcoded em boards.py, evitando drift de idade/aparência
        causado por defaults genéricos no prompt do board."""
        char = self.state.get("character")
        if not char:
            return None
        return char.get("visual_description")

    def get_prev_board_url(self, board_idx: int) -> str | None:
        """URL pública do board imediatamente anterior a `board_idx` (1-based).

        Retorna None se board_idx <= 1 ou se o board anterior ainda não existe.
        """
        if board_idx <= 1:
            return None
        prev = self.state["boards"].get(str(board_idx - 1))
        if not prev:
            return None
        return prev.get("public_url")

    def get_product_url(self) -> str | None:
        """URL pública do produto, ou None se nenhum produto registrado."""
        prod = self.state.get("product")
        if not prod:
            return None
        return prod.get("public_url")

    def get_briefing(self) -> dict[str, Any] | None:
        """Snapshot do briefing salvo na Etapa 0 (ou None em states legacy)."""
        return self.state.get("briefing")

    def get_bands_distribution(self) -> dict[str, Any] | None:
        """Output de validate_band_coverage da Etapa 5 (None antes da Etapa 5)."""
        return self.state.get("bands_distribution")
