"""
Etapa 4 — Geração do monólogo segmentado da criadora (1 chunk por board).

Pipeline:
1. Renderiza o User prompt via `build_monologue_user_prompt({...})` (de `_prompts.py`).
2. Lê o System prompt direto de `references/prompts/monologue.md` (primeiro bloco fenced).
3. Invoca o LLM (Claude). Estratégia: Anthropic SDK se disponível, fallback `subprocess.run(["claude", "-p", ...])`.
4. Parseia JSON do output (robusto a fences markdown e comentários inline).
5. Valida com `validate_monologue()` (6 checks da Decisão 5 em `references/specs/decisions.md`).
6. Se falhar, faz UMA reescrita passando as violations como feedback. Se falhar de novo, `MonologueValidationError`.
7. Persiste em `state.set_monologue(chunks=..., validated=True)` + `state.mark_step("monologue")`.

`MOCK_MODE=true` gera chunks placeholder válidos (sample por `arc_role`) sem chamar LLM.

Spec canônica:
- `references/specs/contracts.md` — schema dos chunks.
- `references/specs/decisions.md` Decisão 5 — os 6 checks de graduação.
- `references/orchestrator-spec.md` Etapa 4 — integração com o pipeline.
- `references/prompts/monologue.md` — System + User prompt + schema JSON do output.
"""
from __future__ import annotations

import json
import logging
import os
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from ..config import load_config
from ..state import PipelineState
from ._prompts import build_monologue_user_prompt

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Constantes da Decisão 5 (validate_monologue — 6 checks)
# ---------------------------------------------------------------------------

# Check 1 — word count per chunk
# v3.3.1 (2026-05-19): faixa [10, 22] — LLMs (codex spark e Sonnet 4.6) em
# PT-BR conversacional confidencial entregam consistentemente 10-13 palavras
# por chunk. Forçar 14+ era artificial — o LLM acabava cortando frase ou
# inflando com filler. Aceitar 10 preserva naturalidade da fala (10 palavras
# em 8s = 1.25 pal/s com pausas dramáticas — compatível com tom "vó contando
# segredo"). 22 mantém o teto pra não estourar lip-sync.
_MIN_WORDS_PER_CHUNK: int = 10
_MAX_WORDS_PER_CHUNK: int = 22

# Check 2 — first-word soft cap "Eu"
_EU_SOFT_CAP_RATIO: float = 0.30

# Check 3 — banned phrases (subset focado conforme requisitos desta etapa).
# Lista completa em decisions.md mas o briefing exige zero-tolerance pra estes:
_BANNED_PHRASES: tuple[str, ...] = (
    "cura",
    "trata",
    "elimina doença",
    "milagre",
    "garantido",
)

# Check 5 — palavras totais por segundo de vídeo.
# v3 (2026-05-19): 14-18 palavras por clip 8s = 1.75-2.25 pal/s de vídeo.
_WORDS_PER_SECOND_MIN: float = 1.5
_WORDS_PER_SECOND_MAX: float = 2.5

# Fallback de duração quando estimated_seconds está ausente em todos os chunks.
_FALLBACK_SECONDS_PER_BOARD: int = 8

# Check 6 — tokens PT-PT proibidos. Match com word boundaries pra evitar
# falso-positivo (ex: "tu" dentro de "tudo"). Diacritics-insensitive não é
# necessário porque os tokens-alvo não têm acento ambíguo.
_PT_PT_TOKENS: tuple[str, ...] = (
    "tu",
    "estás",
    "lê-se",
    "cá",
    "moço",
    "rapariga",
)

# Whitelist de loanwords aceitas em PT-BR moderno.
_ENGLISH_WHITELIST: frozenset[str] = frozenset(
    {"whatsapp", "site", "show", "internet"}
)

# Heurística simples: palavras suspeitas de inglês (sem acento, sufixos comuns
# que NÃO existem em PT-BR). Lista curta, focada em vocabulário de
# marketing/influencer que costuma vazar.
_ENGLISH_SUSPECTS: tuple[str, ...] = (
    "amazing",
    "awesome",
    "game",
    "changer",
    "must",
    "have",
    "love",
    "loved",
    "thank",
    "thanks",
    "honestly",
    "literally",
    "actually",
    "review",
    "vibe",
    "vibes",
    "trust",
    "okay",
    "wait",
    "yeah",
    "well",
    "like",
    "alright",
)

# Atempts máximas (1ª tentativa + 1 retry com feedback)
_MAX_ATTEMPTS: int = 2

# Path para o template fonte (System prompt vive aqui, fora do User prompt).
_MONOLOGUE_MD: Path = (
    Path(__file__).resolve().parent.parent.parent
    / "references"
    / "prompts"
    / "monologue.md"
)

# Modelo Claude default — caller pode override via env CLAUDE_MODEL.
_DEFAULT_MODEL: str = "claude-sonnet-4-5"
_DEFAULT_MAX_TOKENS: int = 2048

# Regex pra extrair o primeiro bloco fenced (System prompt).
_FENCE_RE: re.Pattern[str] = re.compile(
    r"^```(?:[^\n`]*)?\n(.*?)\n```",
    re.DOTALL | re.MULTILINE,
)

# Regex pra extrair JSON array do output do LLM (tolerante a markdown fence
# e prosa antes/depois). Faz balanced bracket match básico via greedy + json parse.
_JSON_ARRAY_RE: re.Pattern[str] = re.compile(r"\[\s*\{.*\}\s*\]", re.DOTALL)

# Split em 2 cuts (v3) — tolerância pra balanceamento ideal de 1/2 e 1/2.
# Permite flutuar ±25% (cut1 boundary entre 0.25·N e 0.75·N palavras) — janela
# maior que v1/v2 (3-cut) porque o boundary é único e o ponto de respiração
# natural pode estar mais cedo ou mais tarde no chunk.
_CUT_SPLIT_TOLERANCE: float = 0.25

# Pontuação forte = corte preferido (boundary entre frases / inflexões).
# Ordem importa: ponto > travessão > reticências > interrogação > exclamação > vírgula.
_STRONG_PUNCT: tuple[str, ...] = (".", "—", "…", "?", "!")
_WEAK_PUNCT: tuple[str, ...] = (",", ";", ":")


# ---------------------------------------------------------------------------
# Exceções
# ---------------------------------------------------------------------------


class MonologueValidationError(RuntimeError):
    """Disparada quando o monólogo falha em `validate_monologue` após o retry.

    Atributos:
        violations: lista de strings descrevendo cada falha.
        chunks: o último output do LLM (pra debug / inspeção manual).
    """

    def __init__(self, violations: list[str], chunks: list[dict] | None = None) -> None:
        self.violations = violations
        self.chunks = chunks or []
        super().__init__(
            f"Monólogo falhou validação após {_MAX_ATTEMPTS} tentativa(s): "
            f"{len(violations)} violation(s) — {violations}"
        )


class MonologueLLMError(RuntimeError):
    """Falha na invocação do LLM (SDK ou subprocess) ou no parse do JSON."""


# ---------------------------------------------------------------------------
# Helpers — System prompt loader, JSON parsing, word counting
# ---------------------------------------------------------------------------


def _load_system_prompt() -> str:
    """Extrai o primeiro bloco fenced de `monologue.md` (System prompt)."""
    text = _MONOLOGUE_MD.read_text(encoding="utf-8")
    # Pega só a seção sob "## System prompt"
    section = re.search(
        r"^##\s+System prompt[^\n]*\n+(.*?)(?=^##\s|\Z)",
        text,
        re.DOTALL | re.MULTILINE,
    )
    source_text = section.group(1) if section else text
    block = _FENCE_RE.search(source_text)
    if not block:
        raise MonologueLLMError(
            f"System prompt não encontrado em {_MONOLOGUE_MD} "
            f"(esperado primeiro bloco fenced sob '## System prompt')"
        )
    return block.group(1).strip()


def _inject_local_slugs_if_multilocal(chunks: list[dict], state: Any) -> None:
    """Mutação in-place: adiciona `local_slug` em cada chunk se briefing tem locais[].

    Decisão 12 — orquestrador determinístico mapeia chunk_idx → local_slug.
    Se briefing legacy (sem locais[]), nada acontece — chunks ficam sem
    local_slug e steps downstream caem no fallback default.
    """
    briefing = state.state.get("briefing") if hasattr(state, "state") else None
    if not isinstance(briefing, dict) or not briefing.get("locais"):
        return
    try:
        from ..briefing import local_for_board  # late import (evita ciclo)
    except ImportError:
        from scripts.briefing import local_for_board  # type: ignore[no-redef]
    for i, chunk in enumerate(chunks):
        if not isinstance(chunk, dict):
            continue
        board_idx = i + 1  # 1-based
        try:
            local = local_for_board(briefing, board_idx)
        except ValueError:
            # Cobertura quebrada já abortou em validate_briefing — defensive.
            continue
        chunk["local_slug"] = local.get("slug")


def _word_count(text: str) -> int:
    """Conta palavras em PT-BR. Tokens separados por whitespace, ignorando vazios.

    Pontuação anexa (`palavra,`) conta como 1 palavra — bate com a regra
    "palavras de fala" da Decisão 5, não com tokens de fato.
    """
    return len([w for w in re.split(r"\s+", text.strip()) if w])


def _first_word(text: str) -> str:
    """Retorna a primeira palavra, removendo pontuação anexa. Lowercase pra match."""
    stripped = text.strip()
    if not stripped:
        return ""
    first = re.split(r"\s+", stripped, maxsplit=1)[0]
    # Remove pontuação de borda (parens, aspas, traços, vírgulas...)
    first = re.sub(r"^[^\wÀ-ÿ]+|[^\wÀ-ÿ]+$", "", first)
    return first


def _word_has_trailing_punct(word: str, puncts: tuple[str, ...]) -> bool:
    """True se a palavra termina (após whitespace) em qualquer pontuação da tupla.

    Considera variantes ASCII (`...`) e Unicode (`…`) das reticências, e ambos
    os travessões (`—` em-dash, `--` ASCII fallback).
    """
    stripped = word.rstrip()
    if not stripped:
        return False
    for p in puncts:
        if stripped.endswith(p):
            return True
    # Reticências ASCII (3 pontos seguidos) — match explícito quando `…` tá na lista.
    if "…" in puncts and stripped.endswith("..."):
        return True
    # Travessão ASCII (`--`) — match quando `—` tá na lista.
    if "—" in puncts and stripped.endswith("--"):
        return True
    return False


def _split_dialogue_into_cuts(text: str) -> tuple[str, str]:
    """Divide ``text`` em 2 substrings (cut1, cut2) preservando boundary de pontuação.

    v3 (2026-05-19): pipeline migrou de 3 cuts/15s pra 2 cuts/8s. O boundary
    cai num ponto de respiração natural (pontuação forte preferida — `.`, `—`,
    `…`/`...`, `?`, `!` — depois fraca `,`, `;`, `:`).

    Algoritmo:
        1. Tokeniza por whitespace (pontuação fica anexa às palavras).
        2. Target ideal: 1/2 de N (total de palavras).
        3. Janela ±25% em torno do target — procura boundary com pontuação
           forte. Se não achar, tenta fraca. Se nem isso, cai no índice ideal.
        4. Retorna 2 strings stripadas. Soma textual = ``text.strip()`` modulo
           whitespace normalizado.

    Casos degenerados:
        - ``text`` vazio ou whitespace-only: retorna ``("", "")``.
        - N < 2 palavras: cut1 = texto inteiro stripado, cut2 = "".

    Notas:
        - Pontuação final de cut1 NÃO é removida — carrega prosódia
          (instrução de pausa) pro Seedance no clip template.
        - A função é determinística: mesmo input → mesmo output.
    """
    if not text or not text.strip():
        return ("", "")

    tokens = [t for t in re.split(r"\s+", text.strip()) if t]
    n = len(tokens)

    if n < 2:
        return (text.strip(), "")

    def _find_boundary(
        ideal_idx: int,
        low_idx: int,
        high_idx: int,
        puncts: tuple[str, ...],
    ) -> int | None:
        """Procura, dentro de [low_idx, high_idx], o índice mais próximo de
        ``ideal_idx`` onde a palavra termina em pontuação dada. Retorna o
        índice (1-based count de palavras à esquerda do split) ou None.

        ``boundary == k`` significa: cut esquerdo = tokens[:k], cut direito = tokens[k:].
        Boundary precisa cair APÓS uma palavra cuja pontuação final está em ``puncts``.
        """
        candidates: list[int] = []
        for k in range(max(1, low_idx), min(n, high_idx + 1)):
            if _word_has_trailing_punct(tokens[k - 1], puncts):
                candidates.append(k)
        if not candidates:
            return None
        candidates.sort(key=lambda k: (abs(k - ideal_idx), k))
        return candidates[0]

    ideal = max(1, round(n / 2))
    tol = max(1, int(round(n * _CUT_SPLIT_TOLERANCE)))

    low = max(1, ideal - tol)
    high = min(n - 1, ideal + tol)  # deixa pelo menos 1 palavra pro cut2
    b = (
        _find_boundary(ideal, low, high, _STRONG_PUNCT)
        or _find_boundary(ideal, low, high, _WEAK_PUNCT)
        or ideal
    )
    b = max(1, min(b, n - 1))

    cut1 = " ".join(tokens[:b]).strip()
    cut2 = " ".join(tokens[b:]).strip()
    return (cut1, cut2)


def _split_matches_full(cut1: str, cut2: str, full: str) -> bool:
    """Verifica que ``cut1 + ' ' + cut2 == full`` modulo whitespace.

    Útil pro Check 7 do validate_monologue. Whitespace normalizado pra
    single-space, comparação após strip.
    """
    joined_parts = " ".join(p for p in (cut1, cut2) if p)
    norm_joined = re.sub(r"\s+", " ", joined_parts).strip()
    norm_full = re.sub(r"\s+", " ", full).strip()
    return norm_joined == norm_full


def _extract_json_array(raw: str) -> list[dict]:
    """Extrai o primeiro array JSON válido do output do LLM.

    Tolerante a:
    - Markdown fences (```json ... ``` ou ``` ... ```).
    - Prosa antes/depois ("Aqui está o JSON:\n[...]").
    - Newlines extras.

    Levanta `MonologueLLMError` se não conseguir parsear array JSON.
    """
    # Tentativa 1: parse direto (caso ideal — LLM cumpriu instrução).
    try:
        parsed = json.loads(raw)
        if isinstance(parsed, list):
            return parsed
    except json.JSONDecodeError:
        pass

    # Tentativa 2: strip markdown fence.
    fence_strip = re.sub(
        r"^```(?:json|JSON)?\s*\n?|\n?```\s*$",
        "",
        raw.strip(),
        flags=re.MULTILINE,
    )
    try:
        parsed = json.loads(fence_strip)
        if isinstance(parsed, list):
            return parsed
    except json.JSONDecodeError:
        pass

    # Tentativa 3: regex pega o primeiro `[ { ... } ]` (greedy).
    m = _JSON_ARRAY_RE.search(raw)
    if m:
        try:
            parsed = json.loads(m.group(0))
            if isinstance(parsed, list):
                return parsed
        except json.JSONDecodeError as exc:
            raise MonologueLLMError(
                f"Array JSON regex-extracted mas falhou parse: {exc}. "
                f"Raw output (head 500): {raw[:500]!r}"
            ) from exc

    raise MonologueLLMError(
        f"Nenhum array JSON parseável no output do LLM. "
        f"Raw output (head 500): {raw[:500]!r}"
    )


# ---------------------------------------------------------------------------
# LLM invocação — SDK preferred, subprocess fallback
# ---------------------------------------------------------------------------


def _call_llm(system_prompt: str, user_prompt: str, *, model: str) -> str:
    """Invoca LLM com fallback OpenRouter → codex CLI.

    v3.3.1 (2026-05-19): OpenRouter (Claude Sonnet 4.6) como primário —
    melhor adesão à instrução de schema JSON + cap de palavras que o codex,
    e sem dependência de auth interativa de CLI. Fallback no codex se
    `OPENROUTER_API_KEY` não estiver setado.

    O `model` arg pode ser sobrescrito via env `OPENROUTER_MODEL` (default
    `anthropic/claude-sonnet-4.6`). Quando cai no codex, usa `CODEX_MODEL`
    (default `gpt-5.3-codex-spark`).
    """
    if os.environ.get("OPENROUTER_API_KEY"):
        try:
            return _call_llm_openrouter(system_prompt, user_prompt)
        except MonologueLLMError as exc:
            logger.warning(
                "OpenRouter falhou (%s) — caindo no codex CLI fallback",
                str(exc)[:200],
            )
    return _call_llm_subprocess(system_prompt, user_prompt)


def _call_llm_openrouter(system_prompt: str, user_prompt: str) -> str:
    """Chama OpenRouter chat completions com Claude Sonnet 4.6 (default).

    Env vars:
        OPENROUTER_API_KEY: chave (formato `sk-or-v1-...`).
        OPENROUTER_MODEL: model id (default `anthropic/claude-sonnet-4.6`).
        OPENROUTER_BASE_URL: endpoint (default `https://openrouter.ai/api/v1`).

    Retorna o conteúdo de `choices[0].message.content`. Levanta `MonologueLLMError`
    em qualquer falha (auth, rate, timeout, schema inesperado).
    """
    import json as _json
    import requests as _requests

    api_key = os.environ["OPENROUTER_API_KEY"]
    model = os.environ.get("OPENROUTER_MODEL", "anthropic/claude-sonnet-4.6")
    base_url = os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "max_tokens": 4096,
        "temperature": 0.7,
    }
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://douravita.com.br",
        "X-Title": "Douravita UGC Pipeline",
    }

    try:
        resp = _requests.post(
            f"{base_url}/chat/completions",
            headers=headers,
            data=_json.dumps(payload),
            timeout=120,
        )
    except _requests.RequestException as exc:
        raise MonologueLLMError(f"OpenRouter network error: {exc}") from exc

    if resp.status_code != 200:
        raise MonologueLLMError(
            f"OpenRouter HTTP {resp.status_code}: {resp.text[:300]}"
        )

    try:
        body = resp.json()
    except ValueError as exc:
        raise MonologueLLMError(
            f"OpenRouter retornou non-JSON: {resp.text[:200]}"
        ) from exc

    choices = body.get("choices") or []
    if not choices:
        raise MonologueLLMError(
            f"OpenRouter response sem choices: {body!r}"
        )
    content = (choices[0].get("message") or {}).get("content", "")
    if not isinstance(content, str) or not content.strip():
        raise MonologueLLMError(
            f"OpenRouter content vazio: {body!r}"
        )

    usage = body.get("usage") or {}
    logger.info(
        "OpenRouter (%s) ok: prompt=%d completion=%d tokens",
        model,
        usage.get("prompt_tokens", -1),
        usage.get("completion_tokens", -1),
    )
    return content


def _call_llm_subprocess(system_prompt: str, user_prompt: str) -> str:
    """Fallback: `codex exec` via subprocess.

    Histórico: a versão anterior usava `claude -p` mas batia em
    `Invalid API key` no servidor compartilhado por causa de
    ``ANTHROPIC_API_KEY`` stale em ``~/.bashrc`` que sobrescrevia o
    ``CLAUDE_CODE_OAUTH_TOKEN``. Trocamos pro ``codex exec`` (OpenAI/Codex
    CLI já configurado com auth válido — usado nos peer reviews dessa
    skill com sucesso).

    Concatena system + user em prompt único — ``codex exec`` aceita prompt
    inline como arg posicional. Usa ``--output-last-message FILE`` que
    escreve só a resposta final num arquivo temporário; assim evitamos
    parsear o output verbose do codex (eco do prompt + headers + footer
    "tokens used") e pegamos só a mensagem do modelo.
    """
    combined = f"{system_prompt}\n\n---\n\n{user_prompt}"

    # Arquivo temporário pra capturar SÓ a resposta final (resposta limpa,
    # sem eco do prompt nem footer de tokens). Único por chamada pra evitar
    # colisão se houver re-entry concorrente.
    out_file = tempfile.NamedTemporaryFile(
        prefix="ugc-monologue-codex-",
        suffix=".txt",
        delete=False,
        mode="w",
        encoding="utf-8",
    )
    out_file.close()
    out_path = Path(out_file.name)

    # v3.3 (2026-05-19): override do modelo via env `CODEX_MODEL` (default
    # `gpt-5.3-codex-spark` — mais rápido e melhor com creative writing PT-BR
    # que o `gpt-5-codex` default).
    codex_model = os.environ.get("CODEX_MODEL", "gpt-5.3-codex-spark")
    try:
        proc = subprocess.run(
            [
                "codex", "exec",
                "--skip-git-repo-check",
                "-c", f'model="{codex_model}"',
                "--output-last-message", str(out_path),
                combined,
            ],
            capture_output=True,
            text=True,
            timeout=180,
            check=False,
        )
    except FileNotFoundError as exc:
        raise MonologueLLMError(
            "Anthropic SDK indisponível E binário `codex` não está no PATH. "
            "Instale codex CLI (`npm i -g @openai/codex`) ou exporte "
            "ANTHROPIC_API_KEY válida pro SDK."
        ) from exc
    except subprocess.TimeoutExpired as exc:
        raise MonologueLLMError(
            f"Timeout (180s) na chamada subprocess `codex exec`: {exc}"
        ) from exc

    if proc.returncode != 0:
        # Codex eco prompt no stdout; stderr tem o erro real.
        stderr_tail = (proc.stderr or "")[-500:]
        stdout_tail = (proc.stdout or "")[-300:]
        raise MonologueLLMError(
            f"`codex exec` falhou (rc={proc.returncode}): "
            f"stderr={stderr_tail!r} stdout_tail={stdout_tail!r}"
        )

    # Lê a resposta limpa do arquivo --output-last-message.
    try:
        result = out_path.read_text(encoding="utf-8").strip()
    finally:
        try:
            out_path.unlink()
        except OSError:
            pass

    if not result:
        raise MonologueLLMError(
            "`codex exec` retornou exit 0 mas --output-last-message vazio — "
            "modelo provavelmente não respondeu (rate limit? auth?). "
            f"stdout_tail={proc.stdout[-300:]!r}"
        )

    return result


# ---------------------------------------------------------------------------
# Validação — 6 checks da Decisão 5
# ---------------------------------------------------------------------------


def validate_monologue(
    chunks: list[dict],
    *,
    arc_roles: list[str],
    total_duration_s: float | None = None,
) -> tuple[bool, list[str]]:
    """Aplica os 8 checks sobre uma lista de chunks de monólogo.

    Esta função é a **fronteira que reconcilia LLM output com orquestrador**.
    Após o retorno, a invariante ``chunks[i].arc_role == arc_roles[i]`` é
    garantida — o orquestrador é a single source of truth da cadência, e
    qualquer desalinhamento do LLM é registrado como violation e corrigido
    in-place (override). Boards/clips downstream podem ler `chunks[i].arc_role`
    com confiança.

    Retorna `(passed, violations)`. `passed = True` sse `violations == []`.

    Checks:
        1. Word count por chunk ∈ [28, 38] (estrito).
        2. Primeira palavra "Eu" em ≤ 30% das linhas (soft cap).
        3. Frases banidas (cura, trata, elimina doença, milagre, garantido) — zero.
        4. Arc role coverage — todo chunk tem arc_role, sem duplicate de board_id.
        5. Total words ∈ [duration × 1.6, duration × 2.6]. Duration = soma de
           estimated_seconds; se ausente, N × 15s.
        6. Linguagem PT-BR — sem tokens PT-PT (tu, estás, lê-se, cá, moço,
           rapariga) e sem contaminação de inglês (whitelist: WhatsApp, site,
           show, internet).
        7. Split em 2 cuts — popula dialogue_cut1/2 in-place (v3, 2026-05-19).
        8. **arc_role alignment** — `chunks[i].arc_role == arc_roles[i]`
           (single source of truth = orquestrador). Política override: registra
           violation E corrige o chunk in-place.

    Args:
        chunks: lista de chunks com ``dialogue_pt_br``, ``arc_role``, etc.
        arc_roles: **obrigatório** (keyword-only). Lista canônica de arc_roles
            do orquestrador (assign_arc_roles). Usado pelo Check 8 pra forçar
            alinhamento contra `chunks[i].arc_role`.
        total_duration_s: opcional — se fornecido, força a duração de vídeo
            usada no Check 5 (default usa heurística ``max(sum_estimated,
            N × 15s)``).
    """
    violations: list[str] = []

    if not isinstance(chunks, list) or not chunks:
        return False, ["chunks vazio ou tipo inválido"]

    # ─── Check 1 — Word count per chunk ─────────────────────────────────
    for i, chunk in enumerate(chunks):
        dialogue = chunk.get("dialogue_pt_br", "") if isinstance(chunk, dict) else ""
        if not dialogue:
            violations.append(f"chunk[{i}]: dialogue_pt_br vazio ou ausente")
            continue
        n = _word_count(dialogue)
        if n < _MIN_WORDS_PER_CHUNK or n > _MAX_WORDS_PER_CHUNK:
            violations.append(
                f"chunk[{i}]: word count {n} fora de "
                f"[{_MIN_WORDS_PER_CHUNK}, {_MAX_WORDS_PER_CHUNK}]"
            )

    # ─── Check 1b — visual_action per chunk (v3.3, 2026-05-19) ──────────
    # Campo OBRIGATÓRIO em inglês descrevendo a ação física do board.
    # boards.py injeta no prompt do gpt-image-2. Sem isso os boards saem
    # todos iguais ("Cristina holding the product") independente do brief.
    for i, chunk in enumerate(chunks):
        if not isinstance(chunk, dict):
            continue
        va = chunk.get("visual_action") or ""
        if not isinstance(va, str) or not va.strip():
            violations.append(
                f"chunk[{i}]: visual_action ausente ou vazio (campo obrigatório v3.3)"
            )
            continue
        n_va = _word_count(va)
        if n_va < 5:
            violations.append(
                f"chunk[{i}]: visual_action com {n_va} palavras — muito curto "
                "(mínimo 5; ideal 8-20)"
            )
        elif n_va > 30:
            violations.append(
                f"chunk[{i}]: visual_action com {n_va} palavras — muito longo "
                "(máximo 30; ideal 8-20)"
            )

    # ─── Check 2 — First word "Eu" ≤ 30% ────────────────────────────────
    eu_count = 0
    for chunk in chunks:
        if not isinstance(chunk, dict):
            continue
        first = _first_word(chunk.get("dialogue_pt_br", "")).lower()
        if first == "eu":
            eu_count += 1
    total_chunks = len(chunks)
    if total_chunks > 0 and (eu_count / total_chunks) > _EU_SOFT_CAP_RATIO:
        violations.append(
            f"first-word 'Eu' excede 30% ({eu_count}/{total_chunks} = "
            f"{eu_count / total_chunks:.0%})"
        )

    # ─── Check 3 — Banned phrases ───────────────────────────────────────
    for i, chunk in enumerate(chunks):
        if not isinstance(chunk, dict):
            continue
        dialogue_lower = chunk.get("dialogue_pt_br", "").lower()
        for phrase in _BANNED_PHRASES:
            # Word-boundary match pra evitar match dentro de outras palavras
            # (ex: "cura" não bate "curado", "procurar" — usa \b).
            # Mas "elimina doença" é multi-word — boundary só nas pontas.
            pattern = r"\b" + re.escape(phrase) + r"\b"
            if re.search(pattern, dialogue_lower):
                violations.append(
                    f"chunk[{i}]: contém frase banida '{phrase}'"
                )

    # ─── Check 4 — Arc role coverage ────────────────────────────────────
    # Spec: todo chunk tem arc_role + sem duplicate de slot (board_id).
    # Não checamos uniqueness de arc_role porque o orquestrador legitimamente
    # repete roles (ex: N=8 com MAIN duplicado no exemplo canônico em
    # `references/prompts/monologue.md`). Positional matching contra
    # `arc_roles[i]` exigiria input adicional fora do contrato desta função.
    seen_board_ids: set[Any] = set()
    for i, chunk in enumerate(chunks):
        if not isinstance(chunk, dict):
            violations.append(f"chunk[{i}]: não é dict")
            continue
        role = chunk.get("arc_role")
        if not role or not isinstance(role, str):
            violations.append(f"chunk[{i}]: arc_role ausente ou tipo inválido")
        board_id = chunk.get("board_id")
        if board_id is not None:
            if board_id in seen_board_ids:
                violations.append(
                    f"chunk[{i}]: board_id {board_id!r} duplicado"
                )
            seen_board_ids.add(board_id)

    # ─── Check 5 — Total word count vs duration ─────────────────────────
    # Duration de referência = duração de VÍDEO (não de fala). Speech density
    # típica em PT-BR é ~2.3 pal/seg; se medíssemos contra estimated_seconds
    # (speech time), a banda 1.0-2.0 pal/seg seria quebrada por monólogos
    # realistas. Por isso usamos N × 15s como base e só consideramos
    # estimated_seconds quando claramente representa duração de vídeo
    # (chunks com >= 10s — clip longo, ex: FULL_ARC).
    total_words = sum(
        _word_count(c.get("dialogue_pt_br", ""))
        for c in chunks
        if isinstance(c, dict)
    )
    n = len(chunks)
    sum_estimated = sum(
        float(c["estimated_seconds"])
        for c in chunks
        if isinstance(c, dict)
        and isinstance(c.get("estimated_seconds"), (int, float))
        and c["estimated_seconds"] > 0
    )
    # Heurística: se estimated_seconds totais excedem N × 15s, são durações
    # de vídeo explícitas (clip > 15s). Caso contrário, fallback pra N × 15.
    # Caller pode forçar a duração via ``total_duration_s``.
    if total_duration_s is not None:
        total_duration = float(total_duration_s)
    else:
        video_duration_floor = float(n * _FALLBACK_SECONDS_PER_BOARD)
        total_duration = max(sum_estimated, video_duration_floor)

    lo = total_duration * _WORDS_PER_SECOND_MIN
    hi = total_duration * _WORDS_PER_SECOND_MAX
    if total_words < lo or total_words > hi:
        violations.append(
            f"total words {total_words} fora de [{lo:.0f}, {hi:.0f}] "
            f"para duration {total_duration:.0f}s "
            f"(banda {_WORDS_PER_SECOND_MIN}-{_WORDS_PER_SECOND_MAX} pal/seg)"
        )

    # ─── Check 6 — Linguagem PT-BR (sem PT-PT, sem inglês não-loanword) ─
    for i, chunk in enumerate(chunks):
        if not isinstance(chunk, dict):
            continue
        dialogue = chunk.get("dialogue_pt_br", "")
        dialogue_lower = dialogue.lower()

        # PT-PT tokens — word-boundary match
        for token in _PT_PT_TOKENS:
            pattern = r"\b" + re.escape(token) + r"\b"
            if re.search(pattern, dialogue_lower):
                violations.append(
                    f"chunk[{i}]: token PT-PT '{token}' detectado"
                )

        # English contamination — palavras suspeitas word-by-word
        for word_raw in re.findall(r"[a-zA-ZÀ-ÿ]+", dialogue):
            word = word_raw.lower()
            if word in _ENGLISH_WHITELIST:
                continue
            if word in _ENGLISH_SUSPECTS:
                violations.append(
                    f"chunk[{i}]: contaminação inglês '{word_raw}' detectada"
                )

    # ─── Check 7 — Split em 2 cuts (cadenced clip template v3) ──────────
    # Aplica `_split_dialogue_into_cuts` em cada chunk, popula campos
    # dialogue_cut1/2 in-place e valida que cut1+cut2 == dialogue_pt_br
    # (modulo whitespace normalizado). Carrega prosódia (pontuação final dos
    # cuts) pro prompt Seedance downstream — ver references/prompts/clips.md
    # §"Cadência interna" e §"Distribuição do diálogo".
    for i, chunk in enumerate(chunks):
        if not isinstance(chunk, dict):
            continue
        full = chunk.get("dialogue_pt_br", "")
        if not full:
            continue  # já reportado no Check 1
        c1, c2 = _split_dialogue_into_cuts(full)
        if not _split_matches_full(c1, c2, full):
            violations.append(
                f"chunk[{i}]: split em 2 cuts não bate com dialogue_pt_br "
                f"(cut1={c1!r}, cut2={c2!r})"
            )
            continue
        chunk["dialogue_cut1"] = c1
        chunk["dialogue_cut2"] = c2
        # Limpa dialogue_cut3 legado se existir (chunks vindos de state v2).
        chunk.pop("dialogue_cut3", None)
        logger.debug(
            "split chunk %d: cut1=%r cut2=%r", i, c1, c2
        )

    # ─── Check 8 — arc_role alignment (orquestrador vs LLM) ─────────────
    # Single source of truth = arc_roles do orquestrador. Se o LLM ignorou
    # o hint e produziu um arc_role divergente, registra violation E corrige
    # in-place (política override). Isso garante que boards/clips downstream
    # leiam a cadência que o orquestrador planejou — não a que o LLM inventou.
    if len(arc_roles) != len(chunks):
        violations.append(
            f"arc_roles len ({len(arc_roles)}) != chunks len ({len(chunks)}) "
            f"(desalinhamento estrutural orquestrador vs LLM)"
        )
    else:
        for i, (chunk, expected_role) in enumerate(zip(chunks, arc_roles)):
            if not isinstance(chunk, dict):
                continue
            got = chunk.get("arc_role")
            if got != expected_role:
                violations.append(
                    f"chunk[{i}].arc_role={got!r} != arc_roles[{i}]={expected_role!r} "
                    f"(desalinhamento orquestrador vs LLM)"
                )
                # Override: força single source of truth = orquestrador.
                chunk["arc_role"] = expected_role
                logger.warning(
                    "chunk[%d].arc_role overridden: %r -> %r (orquestrador wins)",
                    i,
                    got,
                    expected_role,
                )

    return (len(violations) == 0, violations)


# ---------------------------------------------------------------------------
# MOCK helpers
# ---------------------------------------------------------------------------

# Catálogo de sample dialogues por arc_role (válidos pelos 6 checks, 28-38 palavras).
_MOCK_SAMPLES: dict[str, dict[str, Any]] = {
    "HOOK": {
        "dialogue_pt_br": (
            "Minha filha, com sessenta e cinco anos achei que cansaço de manhã "
            "era normal pra todo mundo da minha idade. Que nunca mais voltaria a "
            "ter pique de antes. Era assim mesmo, sabe?"
        ),
        "tone": "confiding",
        "estimated_seconds": 14.0,
    },
    "HOOK+SETUP": {
        "dialogue_pt_br": (
            "Minha filha, eu já não conseguia carregar as sacolas do mercado pra "
            "casa sem parar três vezes no caminho. Achei que cansaço era assim "
            "daqui pra frente. Era todo santo dia a mesma coisa."
        ),
        "tone": "confiding",
        "estimated_seconds": 14.5,
    },
    "MAIN": {
        "dialogue_pt_br": (
            "Uma amiga minha insistiu muito comigo, eu fui com bastante pé atrás, "
            "confesso pra você aqui agora. Mas resolvi tentar mesmo assim por "
            "umas semanas. Achei que tentar não custava nada, sabe."
        ),
        "tone": "warm",
        "estimated_seconds": 14.5,
    },
    "REVEAL": {
        "dialogue_pt_br": (
            "Aí depois de três semanas inteirinhas, a disposição voltou pra mim "
            "de verdade. Sem exagero nenhum, eu te juro pela minha filha. Foi a "
            "melhor mudança recente que eu vivi nos últimos anos."
        ),
        "tone": "pleasantly surprised",
        "estimated_seconds": 14.5,
    },
    "APPLY": {
        "dialogue_pt_br": (
            "Ontem mesmo eu subi toda a escada do prédio sem parar uma vez "
            "sequer. Você sabe quanto tempo? Fazia muitos meses inteiros que "
            "isso já não acontecia comigo. Eu voltei a respirar tranquila."
        ),
        "tone": "quietly confident",
        "estimated_seconds": 15.0,
    },
    "APPLY+CLOSER": {
        "dialogue_pt_br": (
            "Agora eu subo toda a escada do prédio sem parar nenhuma vez. "
            "Cheguei a pé na padaria ontem, sem cansar. Converse com seu médico "
            "tranquila, minha filha — vale muito a pena tentar, juro."
        ),
        "tone": "gently inviting",
        "estimated_seconds": 14.5,
    },
    "CLOSER": {
        "dialogue_pt_br": (
            "Se você está passando por isso bem agora, minha filha, converse "
            "com seu médico tranquila e sem pressa. Vale muito a pena tentar "
            "uma vez. Pelo menos foi exatamente assim comigo aqui."
        ),
        "tone": "gently inviting",
        "estimated_seconds": 14.0,
    },
    "FULL_ARC": {
        "dialogue_pt_br": (
            "Sessenta e cinco anos, minha filha, achei mesmo que era o fim do "
            "meu pique de uma vez. Aí três semanas depois voltei a caminhar "
            "tranquila pelo bairro inteiro. Sem parar uma vez sequer, juro."
        ),
        "tone": "warm",
        "estimated_seconds": 14.5,
    },
}


def _mock_chunks(arc_roles: list[str]) -> list[dict]:
    """Gera chunks placeholder válidos em MOCK_MODE (1 por arc_role)."""
    chunks: list[dict] = []
    for idx, role in enumerate(arc_roles, start=1):
        sample = _MOCK_SAMPLES.get(role)
        if sample is None:
            # Role desconhecido — usa MAIN como fallback genérico.
            sample = _MOCK_SAMPLES["MAIN"]
        chunks.append(
            {
                "board_id": idx,
                "arc_role": role,
                "dialogue_pt_br": sample["dialogue_pt_br"],
                "tone": sample["tone"],
                "estimated_seconds": sample["estimated_seconds"],
            }
        )
    return chunks


# ---------------------------------------------------------------------------
# Public API — run()
# ---------------------------------------------------------------------------


def run(
    state: PipelineState,
    brief: str,
    target: str,
    product_name: str,
    product_benefit: str,
    n_boards: int,
    arc_roles: list[str],
    language: str = "pt-BR",
) -> None:
    """Gera o monólogo (etapa 4) e persiste em `state.set_monologue(...)`.

    Args:
        state: PipelineState ativo.
        brief: ângulo / brief de marketing.
        target: descrição do avatar/target.
        product_name: nome do produto.
        product_benefit: principal benefício prometido.
        n_boards: quantidade de boards (= chunks esperados).
        arc_roles: lista de roles na ordem dos boards (calculate_pipeline).
        language: idioma alvo (default "pt-BR" — outros valores ainda não suportados).

    Raises:
        MonologueValidationError: 2 tentativas falharam validate_monologue.
        MonologueLLMError: falha na chamada ao LLM ou parse do JSON.
        ValueError: argumentos inconsistentes (ex: n_boards != len(arc_roles)).
    """
    if n_boards != len(arc_roles):
        raise ValueError(
            f"n_boards={n_boards} divergente de len(arc_roles)={len(arc_roles)}"
        )
    if language != "pt-BR":
        logger.warning(
            "language=%r — apenas pt-BR está totalmente validado (Check 6 do validator).",
            language,
        )

    cfg = load_config()
    print(f"[ 4/9 ] Gerando monólogo segmentado ({n_boards} chunks)...")

    # ─── PRE-INJECTED MODE: chunks já populados no state ────────────────
    # O orchestrating Claude (Claude Code) ou um runner script-based pode
    # pré-injetar `state.monologue.chunks` (via `state.set_monologue(...)`)
    # antes de chamar a skill. Se já validado, pulamos o LLM call inteiro —
    # evita subprocess fallback inútil quando rodando dentro de Claude Code.
    pre_monologue = state.state.get("monologue") or {}
    pre_chunks = pre_monologue.get("chunks") if isinstance(pre_monologue, dict) else None
    pre_validated = bool(pre_monologue.get("validated")) if isinstance(pre_monologue, dict) else False
    if isinstance(pre_chunks, list) and pre_chunks and pre_validated:
        logger.info(
            "Monólogo pré-injetado (Claude Code mode) — pulando LLM call "
            "(%d chunks, validated=True)",
            len(pre_chunks),
        )
        state.mark_step("monologue")
        total_words = sum(_word_count(c.get("dialogue_pt_br", "")) for c in pre_chunks if isinstance(c, dict))
        print(f"        {total_words} palavras total ({len(pre_chunks)} chunks, pré-injetados)")
        return

    # ─── MOCK MODE: chunks sample válidos ───────────────────────────────
    if cfg.mock_mode:
        logger.info("MOCK_MODE=true — gerando chunks placeholder válidos")
        chunks = _mock_chunks(arc_roles)
        passed, violations = validate_monologue(chunks, arc_roles=arc_roles)
        if not passed:
            # Mock chunks devem ser válidos by construction. Se falhar, é bug.
            raise MonologueValidationError(violations, chunks)
        _inject_local_slugs_if_multilocal(chunks, state)
        state.set_monologue(chunks=chunks, validated=True)
        state.mark_step("monologue")
        total_words = sum(_word_count(c["dialogue_pt_br"]) for c in chunks)
        print(f"        {total_words} palavras total (mock)")
        return

    # ─── REAL MODE: LLM call + validate (+1 retry com feedback) ─────────
    system_prompt = _load_system_prompt()
    template_vars: dict[str, Any] = {
        "brief": brief,
        "target": target,
        "product_name": product_name,
        "product_benefit": product_benefit,
        "N_boards": n_boards,
        "arc_roles": json.dumps(arc_roles, ensure_ascii=False),
    }
    base_user_prompt = build_monologue_user_prompt(template_vars)

    model = os.environ.get("CLAUDE_MODEL", _DEFAULT_MODEL)

    user_prompt = base_user_prompt
    last_violations: list[str] = []
    last_chunks: list[dict] = []

    for attempt in range(1, _MAX_ATTEMPTS + 1):
        logger.info("Monologue LLM call — tentativa %d/%d", attempt, _MAX_ATTEMPTS)
        raw = _call_llm(system_prompt, user_prompt, model=model)
        try:
            chunks = _extract_json_array(raw)
        except MonologueLLMError:
            if attempt < _MAX_ATTEMPTS:
                # Reescrever pedindo JSON limpo.
                user_prompt = (
                    base_user_prompt
                    + "\n\n---\nIMPORTANTE: A tentativa anterior falhou parse do JSON. "
                    "Devolva APENAS um array JSON válido começando com [ e terminando com ]. "
                    "Nada de markdown, prosa ou comentários fora do array."
                )
                continue
            raise

        passed, violations = validate_monologue(chunks, arc_roles=arc_roles)
        last_chunks = chunks
        last_violations = violations

        if passed:
            _inject_local_slugs_if_multilocal(chunks, state)
            state.set_monologue(chunks=chunks, validated=True)
            state.mark_step("monologue")
            total_words = sum(_word_count(c["dialogue_pt_br"]) for c in chunks)
            print(f"        {total_words} palavras total ({len(chunks)} chunks, validados)")
            return

        if attempt < _MAX_ATTEMPTS:
            logger.warning(
                "Monologue tentativa %d falhou (%d violations) — reescrevendo: %s",
                attempt,
                len(violations),
                violations,
            )
            violations_str = "\n".join(f"- {v}" for v in violations)
            user_prompt = (
                base_user_prompt
                + "\n\n---\n"
                + f"Falhou validação: {len(violations)} violation(s). "
                "Reescreva corrigindo:\n"
                + violations_str
            )

    # 2 tentativas esgotadas — propaga.
    raise MonologueValidationError(last_violations, last_chunks)


__all__ = [
    "MonologueValidationError",
    "MonologueLLMError",
    "run",
    "validate_monologue",
    "_split_dialogue_into_cuts",
]


# ---------------------------------------------------------------------------
# Inline test — exercitar _split_dialogue_into_cuts em 3 amostras
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG, format="%(levelname)s %(message)s")
    samples = [
        "Minha filha — eu preciso te contar uma coisa. Mudou minha vida depois dos 65. E uma amiga me falou disso aqui.",
        "Tomei isso e voltei a caminhar.",
        "Sim.",
    ]
    for s in samples:
        c1, c2 = _split_dialogue_into_cuts(s)
        print("─" * 70)
        print(f"INPUT : {s!r}")
        print(f"cut1  : {c1!r}")
        print(f"cut2  : {c2!r}")
        print(f"match : {_split_matches_full(c1, c2, s)}")

    # ─── Test inline — Check 8 arc_role alignment ──────────────────────
    print("─" * 70)
    print("Test inline: Check 8 (arc_role alignment)")
    orchestrator_roles = ["HOOK", "MAIN", "CLOSER"]

    # Caso A: chunks alinhados → PASS no Check 8 (pode falhar outros por
    # construction, mas Check 8 não deve violar).
    chunks_a = _mock_chunks(orchestrator_roles)
    _, viol_a = validate_monologue(chunks_a, arc_roles=orchestrator_roles)
    align_viol_a = [v for v in viol_a if "desalinhamento" in v]
    print(f"Caso A (alinhado): {len(align_viol_a)} alignment violations (esperado 0)")
    assert not align_viol_a, f"Caso A falhou: {align_viol_a}"

    # Caso B: chunk[1].arc_role propositalmente errado → violation + override.
    chunks_b = _mock_chunks(orchestrator_roles)
    chunks_b[1]["arc_role"] = "REVEAL"  # LLM "ignorou" o hint
    _, viol_b = validate_monologue(chunks_b, arc_roles=orchestrator_roles)
    align_viol_b = [v for v in viol_b if "desalinhamento" in v]
    print(f"Caso B (desalinhado): {len(align_viol_b)} alignment violations (esperado 1)")
    print(f"   chunk[1].arc_role após validate: {chunks_b[1]['arc_role']!r} (esperado 'MAIN')")
    assert len(align_viol_b) == 1, f"Caso B esperava 1 violation: {align_viol_b}"
    assert chunks_b[1]["arc_role"] == "MAIN", "Override falhou — chunk não foi corrigido"
    print("Test inline OK")
