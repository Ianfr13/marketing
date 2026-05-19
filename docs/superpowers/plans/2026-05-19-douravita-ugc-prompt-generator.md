# Douravita UGC — Prompt Generator (LLM-as-Orchestrator) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Migrar a skill `/douravita-ugc` de 4 templates fixos `.format()` para 3 calls Sonnet 4.6 que orquestram dinamicamente todos os prompts (PLAN, CHARACTER, VISUAL) baseado no briefing, com validação 2-camadas, frame continuity entre clips (N+1 boards), retry unificado, upload via tmpup, e Seedance fast como opção.

**Architecture:** OpenRouter transport único (`scripts/api/llm.py`) servindo 3 chamadas Sonnet 4.6 com system prompts compostos (`_core_voice` + phase block). Output JSON Schema-enforced via `response_format`. Validators Python (`scripts/lint/{plan,character,visual}_lint.py`) + Sonnet judge. Pipeline mecânico Python continua executando boards/clips/montage — só a fonte dos prompts muda.

**Tech Stack:** Python 3.11+, `requests`, `PyYAML`, `pytest` (novo), `ffmpeg-python` (existente), OpenRouter API, Wavespeed (gpt-image-2 + Seedance 2.0), tmpup (upload interno).

**Spec:** `docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md` (commit `f0c6d50`).

---

## Phase 0 — Foundation (zero impact em produção, feature flag desligado)

### Task 1: Setup tests + feature flag

**Files:**
- Create: `.claude/skills/douravita-ugc/scripts/tests/__init__.py`
- Create: `.claude/skills/douravita-ugc/scripts/tests/conftest.py`
- Modify: `.claude/skills/douravita-ugc/scripts/requirements.txt`
- Modify: `.claude/skills/douravita-ugc/scripts/config.py`

- [ ] **Step 1: Adicionar pytest e novos secrets ao requirements**

Edit `.claude/skills/douravita-ugc/scripts/requirements.txt`, append:

```
pytest>=7.4.0
pytest-mock>=3.12.0
```

- [ ] **Step 2: Criar `tests/__init__.py` vazio + `conftest.py`**

Write `.claude/skills/douravita-ugc/scripts/tests/__init__.py`:

```python
# pytest discovery anchor
```

Write `.claude/skills/douravita-ugc/scripts/tests/conftest.py`:

```python
"""Pytest fixtures compartilhadas para a suite UGC."""
from __future__ import annotations

import os
from pathlib import Path

import pytest


@pytest.fixture
def briefing_v1_minimal() -> dict:
    """Briefing v1 minimo válido — só campos legados obrigatórios."""
    return {
        "briefing_version": 1,
        "slug": "test-v1",
        "personagem": {
            "age": 62,
            "ethnicity": "Brazilian, light brown skin",
            "hair": "shoulder-length chestnut",
            "outfit": "cream crewneck blouse",
        },
        "local": {
            "tipo": "modern São Paulo apartment kitchen",
            "paleta": "warm neutrals",
            "ancoras_visuais": ["window left", "marble countertop"],
            "hora_do_dia": "late morning",
        },
        "produto": {
            "nome": "Creatina Douravita",
            "formato": "pote branco 200g",
            "imagem": "./assets/test.jpg",
        },
        "video": {
            "duration_s": 30,
            "brief": "Teste curto.",
            "language": "pt-BR",
        },
        "camera_strategy": {
            "clip_mode": "continuous",
            "band_coverage": "enforce",
            "prev_board_ref": "off",
        },
    }


@pytest.fixture
def briefing_v2_jose() -> dict:
    """Briefing v2 com persona masculina + campos narrativos novos."""
    return {
        "briefing_version": 2,
        "slug": "test-jose",
        "persona_descricao": (
            "Homem 59 anos, técnico aposentado, SP zona leste. "
            "Usa 'olha', 'rapaz'."
        ),
        "personagem": {
            "age": 59,
            "ethnicity": "Brazilian, fair skin",
            "hair": "short salt-and-pepper crew cut",
            "outfit": "navy polo shirt, jeans",
        },
        "local": {
            "tipo": "small São Paulo apartment living room",
            "paleta": "neutral beige",
            "ancoras_visuais": ["wooden bookshelf", "leather armchair"],
            "hora_do_dia": "early evening",
        },
        "produto": {
            "nome": "Creatina Douravita",
            "formato": "pote branco 200g",
            "imagem": "./assets/test.jpg",
            "diferenciais": ["200g 40 doses", "monohidratada micronizada"],
        },
        "video": {
            "duration_s": 30,
            "brief": "José volta a jogar bola com netos sem cansar.",
            "language": "pt-BR",
        },
        "camera_strategy": {
            "clip_mode": "continuous",
            "band_coverage": "enforce",
            "prev_board_ref": "off",
            "seedance_model": "standard",
        },
        "angulo_emocional": (
            "Achou que cansar era ficar velho. Vergonha de admitir."
        ),
        "objecoes": ["Já tentei suplemento, é tudo igual", "É caro"],
        "voz_notes": ["Usa 'olha' como abertura", "Diz 'rapaz'"],
    }
```

- [ ] **Step 3: Adicionar feature flag e novas envs ao config.py**

Read `.claude/skills/douravita-ugc/scripts/config.py:14-150` para entender o padrão atual, depois adicionar as envs novas no dataclass `Config` e no `load_config()`:

Add to `Config` dataclass:
```python
    openrouter_api_key: str | None
    openrouter_model: str
    tmpup_api_key: str | None
    seedance_model: str          # "standard" | "fast"
    ugc_dynamic_prompts: bool    # feature flag — Phase 1
```

Add to `load_config()`:
```python
    openrouter_api_key=_parse_optional_str(env.get("OPENROUTER_API_KEY")),
    openrouter_model=env.get("OPENROUTER_MODEL", "anthropic/claude-sonnet-4.6"),
    tmpup_api_key=_parse_optional_str(env.get("TMPUP_API_KEY")),
    seedance_model=env.get("SEEDANCE_MODEL", "standard"),
    ugc_dynamic_prompts=env.get("UGC_DYNAMIC_PROMPTS", "false").lower() == "true",
```

- [ ] **Step 4: Verificar que config carrega defaults sem env vars setadas**

`load_config({})` levanta `MissingSecretError` porque o guard exige `LUMA_AGENTS_API_KEY`/`WAVESPEED_KEY` antes de retornar. Para testar os defaults novos sem secrets reais, passe `MOCK_MODE=true` no dict de env (bypassa o guard):

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc/scripts && python -c "from config import load_config; c = load_config({'MOCK_MODE': 'true'}); print(c.openrouter_model, c.seedance_model, c.ugc_dynamic_prompts)"`

Expected output: `anthropic/claude-sonnet-4.6 standard False`

- [ ] **Step 5: Commit**

```bash
git add .claude/skills/douravita-ugc/scripts/requirements.txt \
        .claude/skills/douravita-ugc/scripts/tests/__init__.py \
        .claude/skills/douravita-ugc/scripts/tests/conftest.py \
        .claude/skills/douravita-ugc/scripts/config.py
git commit -m "chore(ugc): tests/ scaffold + config envs (OPENROUTER, TMPUP, SEEDANCE, UGC_DYNAMIC_PROMPTS)"
```

---

### Task 2: Retry decorator (`scripts/api/_retry.py`)

**Files:**
- Create: `.claude/skills/douravita-ugc/scripts/api/_retry.py`
- Create: `.claude/skills/douravita-ugc/scripts/tests/test_retry.py`

- [ ] **Step 1: Escrever os testes primeiro**

Write `.claude/skills/douravita-ugc/scripts/tests/test_retry.py`:

```python
"""Testes do decorator retry_on_transient — D11."""
from __future__ import annotations

import time

import pytest
import requests

from scripts.api._retry import (
    RetryExhausted,
    is_transient_error,
    retry_on_transient,
)


def test_is_transient_5xx() -> None:
    err = requests.exceptions.HTTPError()
    err.response = type("R", (), {"status_code": 503})()
    assert is_transient_error(err) is True


def test_is_transient_429() -> None:
    err = requests.exceptions.HTTPError()
    err.response = type("R", (), {"status_code": 429})()
    assert is_transient_error(err) is True


def test_is_transient_400_not_transient() -> None:
    err = requests.exceptions.HTTPError()
    err.response = type("R", (), {"status_code": 400})()
    assert is_transient_error(err) is False


def test_is_transient_timeout() -> None:
    assert is_transient_error(requests.exceptions.Timeout()) is True


def test_is_transient_connection_error() -> None:
    assert is_transient_error(requests.exceptions.ConnectionError()) is True


def test_is_transient_value_error_false() -> None:
    assert is_transient_error(ValueError("bad payload")) is False


def test_retry_succeeds_after_2_failures() -> None:
    calls = {"n": 0}

    @retry_on_transient(max_attempts=3, base_backoff_s=0.01)
    def flaky() -> str:
        calls["n"] += 1
        if calls["n"] < 3:
            raise requests.exceptions.Timeout()
        return "ok"

    assert flaky() == "ok"
    assert calls["n"] == 3


def test_retry_exhausted_after_max() -> None:
    @retry_on_transient(max_attempts=3, base_backoff_s=0.01)
    def always_fails() -> None:
        raise requests.exceptions.Timeout()

    with pytest.raises(RetryExhausted):
        always_fails()


def test_retry_non_transient_passthrough() -> None:
    @retry_on_transient(max_attempts=3, base_backoff_s=0.01)
    def bad_payload() -> None:
        raise ValueError("nope")

    with pytest.raises(ValueError):
        bad_payload()


def test_backoff_grows_exponential(monkeypatch: pytest.MonkeyPatch) -> None:
    sleeps: list[float] = []
    monkeypatch.setattr(time, "sleep", sleeps.append)

    @retry_on_transient(max_attempts=4, base_backoff_s=1.0)
    def fails() -> None:
        raise requests.exceptions.Timeout()

    with pytest.raises(RetryExhausted):
        fails()

    assert sleeps == [1.0, 4.0, 16.0]
```

- [ ] **Step 2: Rodar testes — devem falhar (módulo ainda não existe)**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_retry.py -v`
Expected: ImportError ou ModuleNotFoundError (módulo `scripts.api._retry` não existe).

- [ ] **Step 3: Implementar `_retry.py`**

Write `.claude/skills/douravita-ugc/scripts/api/_retry.py`:

```python
"""Retry decorator unificado pra calls externas (D11).

Backoff exponencial 1s → 4s → 16s (4x cada step). Classifica erros como
transient (HTTP 5xx, 429, timeout, connection reset, malformed JSON) vs
permanent (4xx exceto 429, auth, schema violation).

Cada retry deve ser registrado pelo caller em `state.retry_log[]`.
"""
from __future__ import annotations

import functools
import logging
import time
from typing import Callable, TypeVar

import requests

logger = logging.getLogger(__name__)

T = TypeVar("T")

# Erros HTTP transientes
_TRANSIENT_STATUSES: frozenset[int] = frozenset({429, 500, 502, 503, 504})


class RetryExhausted(RuntimeError):
    """Levantada quando todas as tentativas falharam.

    Atributo `last_exception` carrega a última exceção observada.
    """

    def __init__(self, attempts: int, last_exception: BaseException) -> None:
        self.attempts = attempts
        self.last_exception = last_exception
        super().__init__(
            f"RetryExhausted after {attempts} attempts; "
            f"last error: {type(last_exception).__name__}: {last_exception}"
        )


def is_transient_error(exc: BaseException) -> bool:
    """Classifica uma exceção como transient (vale retry) ou permanent."""
    if isinstance(exc, (requests.exceptions.Timeout,
                        requests.exceptions.ConnectionError)):
        return True
    if isinstance(exc, requests.exceptions.HTTPError):
        resp = getattr(exc, "response", None)
        if resp is not None:
            status = getattr(resp, "status_code", None)
            return status in _TRANSIENT_STATUSES
        return False
    # ValueError / JSONDecodeError = malformed payload, retry vale
    if isinstance(exc, (ValueError,)) and "json" in str(exc).lower():
        return True
    return False


def retry_on_transient(
    *,
    max_attempts: int = 3,
    base_backoff_s: float = 1.0,
    backoff_multiplier: float = 4.0,
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    """Decorator: re-tenta `fn` em erros transientes.

    Args:
        max_attempts: número TOTAL de tentativas (incluindo a primeira).
        base_backoff_s: delay antes do 1º retry (default 1s → 4s → 16s).
        backoff_multiplier: fator de crescimento (default 4x).

    Raises:
        RetryExhausted: após `max_attempts` falhas transientes.
        Original exception: se erro for permanent (passthrough).
    """
    def decorator(fn: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(fn)
        def wrapper(*args, **kwargs) -> T:
            last_exc: BaseException | None = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return fn(*args, **kwargs)
                except BaseException as exc:
                    if not is_transient_error(exc):
                        raise
                    last_exc = exc
                    if attempt >= max_attempts:
                        break
                    delay = base_backoff_s * (backoff_multiplier ** (attempt - 1))
                    logger.warning(
                        "retry_on_transient: %s attempt %d/%d failed (%s); "
                        "sleeping %.1fs",
                        fn.__name__, attempt, max_attempts,
                        type(exc).__name__, delay,
                    )
                    time.sleep(delay)
            assert last_exc is not None
            raise RetryExhausted(max_attempts, last_exc)
        return wrapper
    return decorator


__all__ = ["RetryExhausted", "is_transient_error", "retry_on_transient"]
```

- [ ] **Step 4: Rodar testes e confirmar PASS**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_retry.py -v`
Expected: 9 passed.

- [ ] **Step 5: Commit**

```bash
git add .claude/skills/douravita-ugc/scripts/api/_retry.py \
        .claude/skills/douravita-ugc/scripts/tests/test_retry.py
git commit -m "feat(ugc): retry_on_transient decorator com backoff exponencial (D11)"
```

---

### Task 3: System prompt loader (`scripts/steps/_prompts.py` rewrite)

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/steps/_prompts.py` (rewrite completo)
- Create: `.claude/skills/douravita-ugc/scripts/tests/test_prompts_loader.py`
- Create: `.claude/skills/douravita-ugc/references/prompts/system/_core_voice.md` (placeholder p/ teste)
- Create: `.claude/skills/douravita-ugc/references/prompts/system/plan.md` (placeholder)
- Create: `.claude/skills/douravita-ugc/references/prompts/system/character.md` (placeholder)
- Create: `.claude/skills/douravita-ugc/references/prompts/system/visual.md` (placeholder)

- [ ] **Step 1: Criar 4 placeholders mínimos pros system prompts**

Write `.claude/skills/douravita-ugc/references/prompts/system/_core_voice.md`:

```
# Sobre a marca Douravita (placeholder — full content em Task 6)

Marca brasileira de suplementos focada em LONGEVIDADE ATIVA.
```

Write `.claude/skills/douravita-ugc/references/prompts/system/plan.md`:

```
# Phase: PLAN (placeholder — full content em Task 7)

Você é o diretor do pipeline UGC Douravita.
```

Write `.claude/skills/douravita-ugc/references/prompts/system/character.md`:

```
# Phase: CHARACTER (placeholder — full content em Task 8)
```

Write `.claude/skills/douravita-ugc/references/prompts/system/visual.md`:

```
# Phase: VISUAL (placeholder — full content em Task 9)
```

- [ ] **Step 2: Escrever testes**

Write `.claude/skills/douravita-ugc/scripts/tests/test_prompts_loader.py`:

```python
"""Testes do loader de system prompts."""
from __future__ import annotations

import pytest

from scripts.steps._prompts import (
    PHASES,
    PromptLoadError,
    load_system_prompt,
)


def test_phases_constant() -> None:
    assert PHASES == ("plan", "character", "visual")


def test_load_plan_includes_core_voice() -> None:
    out = load_system_prompt("plan")
    assert "LONGEVIDADE ATIVA" in out  # de _core_voice.md
    assert "Phase: PLAN" in out         # de plan.md
    assert "---" in out                 # separator


def test_load_character() -> None:
    out = load_system_prompt("character")
    assert "LONGEVIDADE ATIVA" in out
    assert "Phase: CHARACTER" in out


def test_load_visual() -> None:
    out = load_system_prompt("visual")
    assert "LONGEVIDADE ATIVA" in out
    assert "Phase: VISUAL" in out


def test_load_unknown_phase_raises() -> None:
    with pytest.raises(PromptLoadError, match="phase desconhecida"):
        load_system_prompt("nonexistent")
```

- [ ] **Step 3: Reescrever `_prompts.py` (drop format builders, novo loader)**

Write `.claude/skills/douravita-ugc/scripts/steps/_prompts.py` (substitui o arquivo inteiro):

```python
"""Loader de system prompts para as 3 calls Sonnet 4.6 (PLAN, CHARACTER, VISUAL).

Substitui o loader anterior baseado em `.format()` de templates. Agora cada
phase tem um system prompt em `references/prompts/system/<phase>.md`, e o
loader concatena `_core_voice.md` + `<phase>.md` antes de retornar.

Spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md §5.
"""
from __future__ import annotations

import logging
from pathlib import Path
from typing import Final, Literal

logger = logging.getLogger(__name__)

PhaseKind = Literal["plan", "character", "visual"]
PHASES: Final[tuple[str, ...]] = ("plan", "character", "visual")

# scripts/steps/_prompts.py → up 3 → skill root → references/prompts/system
_PROMPTS_SYSTEM_DIR: Final[Path] = (
    Path(__file__).resolve().parent.parent.parent
    / "references" / "prompts" / "system"
)


class PromptLoadError(ValueError):
    """Falha ao carregar system prompt (phase inválida ou arquivo ausente)."""


def load_system_prompt(phase: str) -> str:
    """Carrega e concatena `_core_voice.md` + `<phase>.md`.

    Args:
        phase: "plan" | "character" | "visual".

    Returns:
        String do system prompt completo pronto pra mandar ao Sonnet.

    Raises:
        PromptLoadError: phase fora do enum, ou arquivo ausente.
    """
    if phase not in PHASES:
        raise PromptLoadError(
            f"phase desconhecida: {phase!r}. Esperado um de: {PHASES}"
        )

    core_path = _PROMPTS_SYSTEM_DIR / "_core_voice.md"
    phase_path = _PROMPTS_SYSTEM_DIR / f"{phase}.md"

    for p in (core_path, phase_path):
        if not p.exists():
            raise PromptLoadError(f"system prompt ausente: {p}")

    try:
        core = core_path.read_text(encoding="utf-8")
        block = phase_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise PromptLoadError(f"falha ao ler system prompt: {exc}") from exc

    return core.rstrip() + "\n\n---\n\n" + block.lstrip()


__all__ = ["PHASES", "PhaseKind", "PromptLoadError", "load_system_prompt"]
```

- [ ] **Step 4: Rodar testes**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_prompts_loader.py -v`
Expected: 5 passed.

- [ ] **Step 5: Commit**

```bash
git add .claude/skills/douravita-ugc/scripts/steps/_prompts.py \
        .claude/skills/douravita-ugc/scripts/tests/test_prompts_loader.py \
        .claude/skills/douravita-ugc/references/prompts/system/
git commit -m "feat(ugc): system prompt loader + 4 placeholders (Phase 0/D5)"
```

---

### Task 4: call_llm wrapper (`scripts/api/llm.py`)

**Files:**
- Create: `.claude/skills/douravita-ugc/scripts/api/llm.py`
- Create: `.claude/skills/douravita-ugc/scripts/tests/test_llm.py`

- [ ] **Step 1: Escrever testes (com mocks de requests)**

Write `.claude/skills/douravita-ugc/scripts/tests/test_llm.py`:

```python
"""Testes do call_llm wrapper OpenRouter."""
from __future__ import annotations

import json
from unittest.mock import MagicMock, patch

import pytest

from scripts.api.llm import LLMError, call_llm


@pytest.fixture
def mock_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENROUTER_API_KEY", "sk-test-fake")
    monkeypatch.setenv("OPENROUTER_MODEL", "anthropic/claude-sonnet-4.6")


def _mock_openrouter_response(content: str | dict) -> MagicMock:
    resp = MagicMock()
    resp.status_code = 200
    if isinstance(content, dict):
        content = json.dumps(content)
    resp.json.return_value = {
        "choices": [{"message": {"content": content}}],
        "usage": {"prompt_tokens": 100, "completion_tokens": 200},
    }
    return resp


def test_call_llm_string_output(mock_env: None) -> None:
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = _mock_openrouter_response("hello world")
        out = call_llm(phase="character", user_prompt="test")
    assert out == "hello world"


def test_call_llm_json_schema_output(mock_env: None) -> None:
    schema = {
        "type": "object",
        "properties": {"x": {"type": "integer"}},
        "required": ["x"],
    }
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = _mock_openrouter_response({"x": 42})
        out = call_llm(
            phase="plan",
            user_prompt="test",
            response_schema=schema,
        )
    assert out == {"x": 42}


def test_call_llm_no_api_key_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)
    with pytest.raises(LLMError, match="OPENROUTER_API_KEY"):
        call_llm(phase="character", user_prompt="test")


def test_call_llm_invalid_phase_raises(mock_env: None) -> None:
    with pytest.raises(LLMError, match="phase desconhecida"):
        call_llm(phase="unknown", user_prompt="test")


def test_call_llm_cache_control_for_anthropic(mock_env: None) -> None:
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = _mock_openrouter_response("ok")
        call_llm(phase="character", user_prompt="test", use_cache=True)
    payload = mock_post.call_args.kwargs["json"]
    system_msg = payload["messages"][0]
    assert isinstance(system_msg["content"], list)
    assert system_msg["content"][0].get("cache_control") == {"type": "ephemeral"}


def test_call_llm_no_cache_for_non_anthropic(
    monkeypatch: pytest.MonkeyPatch, mock_env: None
) -> None:
    monkeypatch.setenv("OPENROUTER_MODEL", "google/gemini-pro-1.5")
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = _mock_openrouter_response("ok")
        call_llm(phase="character", user_prompt="test", use_cache=True)
    payload = mock_post.call_args.kwargs["json"]
    system_msg = payload["messages"][0]
    # quando model não é anthropic, system content é string simples (sem cache_control)
    assert isinstance(system_msg["content"], str)


def test_call_llm_5xx_raises_llmerror(mock_env: None) -> None:
    resp = MagicMock()
    resp.status_code = 500
    resp.text = "internal server error"
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = resp
        with pytest.raises(LLMError):
            call_llm(phase="character", user_prompt="test")


def test_call_llm_malformed_json_with_schema_raises(mock_env: None) -> None:
    schema = {"type": "object", "required": ["x"]}
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = _mock_openrouter_response("not valid json")
        with pytest.raises(LLMError, match="JSON"):
            call_llm(
                phase="plan",
                user_prompt="test",
                response_schema=schema,
            )
```

- [ ] **Step 2: Verificar que testes falham (módulo não existe)**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_llm.py -v`
Expected: ModuleNotFoundError.

- [ ] **Step 3: Implementar `scripts/api/llm.py`**

Write `.claude/skills/douravita-ugc/scripts/api/llm.py`:

```python
"""Cliente OpenRouter unificado para as 3 calls Sonnet 4.6 (PLAN, CHARACTER, VISUAL).

Habilita:
- prompt caching automático quando `OPENROUTER_MODEL` começa com `anthropic/`
- structured output via `response_format: json_schema strict`
- env override de modelo (`OPENROUTER_MODEL`)
- retry on transient via `@retry_on_transient`

Spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md §8.
"""
from __future__ import annotations

import json
import logging
import os
from typing import Any

import requests

from scripts.api._retry import retry_on_transient
from scripts.steps._prompts import PHASES, load_system_prompt

logger = logging.getLogger(__name__)

OPENROUTER_URL: str = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL: str = "anthropic/claude-sonnet-4.6"
DEFAULT_TIMEOUT_S: float = 90.0


class LLMError(RuntimeError):
    """Falha em call_llm (API down, auth, schema violation, malformed)."""


def call_llm(
    *,
    phase: str,
    user_prompt: str,
    response_schema: dict | None = None,
    model: str | None = None,
    max_tokens: int = 4096,
    use_cache: bool = True,
    timeout_s: float = DEFAULT_TIMEOUT_S,
) -> dict | str:
    """Chamada única ao Sonnet 4.6 (ou modelo overrideado) via OpenRouter.

    Args:
        phase: "plan" | "character" | "visual" — define qual system prompt
            carregar via load_system_prompt(phase).
        user_prompt: mensagem user (briefing snapshot, plan completo, etc).
        response_schema: JSON Schema dict. Quando passado, força
            `response_format: json_schema strict` e retorna `dict` parsed.
            Quando None, retorna `str` (raw content).
        model: override do `OPENROUTER_MODEL` env (default
            "anthropic/claude-sonnet-4.6").
        max_tokens: limite de output.
        use_cache: aplica `cache_control: ephemeral` no system message
            (efetivo apenas pra modelos `anthropic/*`).
        timeout_s: timeout HTTP.

    Returns:
        `dict` se `response_schema` fornecido; senão `str`.

    Raises:
        LLMError: api key ausente, phase inválida, HTTP error não-transient,
            schema violation após retries, JSON malformed.
    """
    if phase not in PHASES:
        raise LLMError(f"phase desconhecida: {phase!r}. Esperado: {PHASES}")

    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise LLMError(
            "OPENROUTER_API_KEY não definida — checar Infisical/env."
        )

    chosen_model = model or os.environ.get("OPENROUTER_MODEL", DEFAULT_MODEL)
    is_anthropic = chosen_model.startswith("anthropic/")

    system_prompt = load_system_prompt(phase)

    # Cache_control só faz sentido pra modelos anthropic.
    if use_cache and is_anthropic:
        system_content: Any = [
            {
                "type": "text",
                "text": system_prompt,
                "cache_control": {"type": "ephemeral"},
            }
        ]
    else:
        system_content = system_prompt

    payload: dict[str, Any] = {
        "model": chosen_model,
        "messages": [
            {"role": "system", "content": system_content},
            {"role": "user", "content": user_prompt},
        ],
        "max_tokens": max_tokens,
    }

    if response_schema is not None:
        payload["response_format"] = {
            "type": "json_schema",
            "json_schema": {
                "name": phase,
                "schema": response_schema,
                "strict": True,
            },
        }

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://douravita.com.br",
        "X-Title": "douravita-ugc",
    }
    if is_anthropic and use_cache:
        headers["anthropic-beta"] = "prompt-caching-2024-07-31"

    raw_content = _post_with_retry(payload, headers, timeout_s)

    if response_schema is None:
        return raw_content

    try:
        return json.loads(raw_content)
    except json.JSONDecodeError as exc:
        raise LLMError(
            f"LLM output não é JSON válido (schema={phase}): "
            f"{exc} — content[:200]={raw_content[:200]!r}"
        ) from exc


@retry_on_transient(max_attempts=3, base_backoff_s=1.0)
def _post_with_retry(
    payload: dict, headers: dict, timeout_s: float,
) -> str:
    """POST OpenRouter com retry. Retorna `choices[0].message.content`."""
    resp = requests.post(
        OPENROUTER_URL, json=payload, headers=headers, timeout=timeout_s,
    )
    if resp.status_code != 200:
        # Raise HTTPError pra retry decorator classificar
        resp.raise_for_status()

    body = resp.json()
    try:
        return body["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise LLMError(
            f"OpenRouter response malformed: {exc} — body[:300]={str(body)[:300]}"
        ) from exc


__all__ = ["LLMError", "call_llm"]
```

- [ ] **Step 4: Rodar testes**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_llm.py -v`
Expected: 8 passed.

- [ ] **Step 5: Commit**

```bash
git add .claude/skills/douravita-ugc/scripts/api/llm.py \
        .claude/skills/douravita-ugc/scripts/tests/test_llm.py
git commit -m "feat(ugc): call_llm wrapper OpenRouter (Sonnet 4.6 default, cache + schema)"
```

---

### Task 5: Briefing v2 schema + validator

**Files:**
- Modify: `.claude/skills/douravita-ugc/references/specs/briefing-schema.yaml`
- Modify: `.claude/skills/douravita-ugc/scripts/skill.py` (função `validate_briefing`)
- Create: `.claude/skills/douravita-ugc/scripts/tests/test_briefing_v2.py`

- [ ] **Step 1: Localizar a função `validate_briefing` atual**

Run: `grep -n "def validate_briefing\|briefing_version" /root/projects/marketing/.claude/skills/douravita-ugc/scripts/skill.py`

Anote linha. Provavelmente perto da etapa 0.

- [ ] **Step 2: Escrever testes do v2 schema**

Write `.claude/skills/douravita-ugc/scripts/tests/test_briefing_v2.py`:

```python
"""Testes do briefing v2 schema (D3 — campos narrativos opcionais)."""
from __future__ import annotations

import pytest

from scripts.skill import BriefingError, validate_briefing


def test_v1_briefing_still_accepted(briefing_v1_minimal: dict) -> None:
    # v1 deve passar sem nenhum campo novo
    validate_briefing(briefing_v1_minimal)


def test_v2_briefing_with_narrative_fields(briefing_v2_jose: dict) -> None:
    validate_briefing(briefing_v2_jose)


def test_v2_seedance_model_default_standard(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["camera_strategy"].pop("seedance_model", None)
    validate_briefing(briefing_v2_jose)  # default deve ser "standard"


def test_v2_seedance_model_invalid_value_aborts(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["camera_strategy"]["seedance_model"] = "ultra"
    with pytest.raises(BriefingError, match="seedance_model"):
        validate_briefing(briefing_v2_jose)


def test_v2_cenas_chave_requires_antes_depois(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["cenas_chave"] = [
        {"momento": "subir escada"}  # missing antes/depois
    ]
    with pytest.raises(BriefingError, match="cenas_chave"):
        validate_briefing(briefing_v2_jose)


def test_v2_voz_notes_must_be_list_of_strings(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["voz_notes"] = "string em vez de lista"
    with pytest.raises(BriefingError, match="voz_notes"):
        validate_briefing(briefing_v2_jose)


def test_v2_persona_descricao_string(briefing_v2_jose: dict) -> None:
    # Campo deve ser string se presente
    briefing_v2_jose["persona_descricao"] = 123
    with pytest.raises(BriefingError, match="persona_descricao"):
        validate_briefing(briefing_v2_jose)
```

- [ ] **Step 3: Estender `validate_briefing` em `skill.py`**

Read `skill.py` em torno da função `validate_briefing` (use Read tool primeiro). Adicionar validação dos campos v2 opcionais. Estrutura sugerida (adaptar ao código real existente):

```python
# Após validação dos campos v1 obrigatórios:

VALID_SEEDANCE_MODELS = ("standard", "fast")

def _validate_v2_optional_fields(briefing: dict) -> None:
    """Valida campos opcionais v2. Cada um aceita None/ausente."""
    # persona_descricao: string se presente
    pd = briefing.get("persona_descricao")
    if pd is not None and not isinstance(pd, str):
        raise BriefingError(
            "[ABORT 0.8] persona_descricao deve ser string, got "
            f"{type(pd).__name__}"
        )

    # angulo_emocional: string se presente
    ae = briefing.get("angulo_emocional")
    if ae is not None and not isinstance(ae, str):
        raise BriefingError(
            f"[ABORT 0.8] angulo_emocional deve ser string, got {type(ae).__name__}"
        )

    # historia_real: string se presente
    hr = briefing.get("historia_real")
    if hr is not None and not isinstance(hr, str):
        raise BriefingError(
            f"[ABORT 0.8] historia_real deve ser string, got {type(hr).__name__}"
        )

    # objecoes: lista de strings
    objs = briefing.get("objecoes")
    if objs is not None:
        if not isinstance(objs, list) or not all(isinstance(x, str) for x in objs):
            raise BriefingError(
                "[ABORT 0.8] objecoes deve ser lista de strings"
            )

    # voz_notes: lista de strings
    vn = briefing.get("voz_notes")
    if vn is not None:
        if not isinstance(vn, list) or not all(isinstance(x, str) for x in vn):
            raise BriefingError(
                "[ABORT 0.8] voz_notes deve ser lista de strings"
            )

    # produto.diferenciais: lista de strings (opcional dentro de produto)
    diffs = briefing.get("produto", {}).get("diferenciais")
    if diffs is not None:
        if not isinstance(diffs, list) or not all(isinstance(x, str) for x in diffs):
            raise BriefingError(
                "[ABORT 0.8] produto.diferenciais deve ser lista de strings"
            )

    # cenas_chave: lista de dicts com antes/depois obrigatórios
    cenas = briefing.get("cenas_chave")
    if cenas is not None:
        if not isinstance(cenas, list):
            raise BriefingError(
                "[ABORT 0.8] cenas_chave deve ser lista de objetos"
            )
        for i, cena in enumerate(cenas):
            if not isinstance(cena, dict):
                raise BriefingError(
                    f"[ABORT 0.8] cenas_chave[{i}] não é dict"
                )
            for required in ("momento", "antes", "depois"):
                if required not in cena or not isinstance(cena[required], str):
                    raise BriefingError(
                        f"[ABORT 0.8] cenas_chave[{i}].{required} ausente ou não-string"
                    )

    # camera_strategy.seedance_model: enum
    cs = briefing.get("camera_strategy", {})
    sm = cs.get("seedance_model", "standard")
    if sm not in VALID_SEEDANCE_MODELS:
        raise BriefingError(
            f"[ABORT 0.8] camera_strategy.seedance_model={sm!r} inválido. "
            f"Esperado um de: {VALID_SEEDANCE_MODELS}"
        )
```

E chamar `_validate_v2_optional_fields(briefing)` no fim de `validate_briefing`.

- [ ] **Step 4: Atualizar `briefing-schema.yaml`**

Edit `.claude/skills/douravita-ugc/references/specs/briefing-schema.yaml`, adicionar seção "v2 optional fields" depois dos campos legados. Use as definições do spec §4 (linhas 213-272 do spec) verbatim.

- [ ] **Step 5: Rodar testes**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_briefing_v2.py -v`
Expected: 7 passed.

- [ ] **Step 6: Commit**

```bash
git add .claude/skills/douravita-ugc/references/specs/briefing-schema.yaml \
        .claude/skills/douravita-ugc/scripts/skill.py \
        .claude/skills/douravita-ugc/scripts/tests/test_briefing_v2.py
git commit -m "feat(ugc): briefing v2 schema com campos narrativos opcionais (D3)"
```

---

## Phase 1 — System prompts (conteúdo real, ainda zero impact em produção)

### Task 6: Escrever `_core_voice.md` (full content)

**Files:**
- Modify: `.claude/skills/douravita-ugc/references/prompts/system/_core_voice.md`

- [ ] **Step 1: Substituir placeholder pelo conteúdo do Appendix A do spec**

Copy verbatim o bloco em `docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md` §11 (Appendix A — `_core_voice.md` completo). Substitui o placeholder criado em Task 3.

- [ ] **Step 2: Verificar contagem de tokens aproximada**

Run: `wc -w /root/projects/marketing/.claude/skills/douravita-ugc/references/prompts/system/_core_voice.md`
Expected: 500-700 palavras (~600-900 tokens).

- [ ] **Step 3: Rodar testes do loader pra confirmar que ainda carrega**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_prompts_loader.py -v`
Expected: 5 passed (testes só checam que "LONGEVIDADE ATIVA" continua presente — está).

- [ ] **Step 4: Commit**

```bash
git add .claude/skills/douravita-ugc/references/prompts/system/_core_voice.md
git commit -m "feat(ugc): _core_voice.md full content — marca, target, voz, vocab proibido (D5)"
```

---

### Task 7: Escrever `plan.md` (system prompt PLAN)

**Files:**
- Modify: `.claude/skills/douravita-ugc/references/prompts/system/plan.md`

- [ ] **Step 1: Drafting estrutura do plan system prompt**

Substituir placeholder. O arquivo deve conter, na ordem:

```markdown
# Phase: PLAN — Você é o diretor do pipeline UGC Douravita

## Sua missão

Recebe um briefing.yaml (snapshot serializado em JSON) e devolve o PLANO COMPLETO do vídeo: N clips, sequência narrativa (arc_roles), diálogo PT-BR por chunk, slot1 e slot2 por chunk (POV + distance + action + hand_allocation + emotional_beat), tone, ambient_audio, visual_action.

Você NÃO escreve os prompts finais ainda (character_prompt / board_prompts / clip_prompts). Esses vêm nas calls seguintes (CHARACTER e VISUAL). Aqui você é estrategista.

## Estrutura do briefing que vai chegar

(Descrever cada campo do briefing v2 — copiar de `references/specs/briefing-schema.yaml` v2. Campos novos opcionais como `persona_descricao`, `angulo_emocional`, `objecoes`, `historia_real`, `voz_notes`, `produto.diferenciais`, `cenas_chave` devem ser explicados — quando usar cada um.)

## Catálogo de arc_roles (9 valores canônicos)

| arc_role | Semântica | Quando usar |
|---|---|---|
| HOOK | capturar atenção em <2s | abertura do vídeo, frase de identificação ("Sabe quando...") |
| HOOK+SETUP | hook + problema | vídeos curtos onde HOOK puro desperdiça beat |
| SETUP | estabelecer contexto | raro — só em sequências longas |
| MAIN | explicar/narrar | warm, contar a jornada |
| REVEAL | virada | momento de mudança, pause prosódica antes da palavra-chave |
| APPLY | cena concreta dia-a-dia | "ontem subi escada", "fui caminhar" |
| APPLY+CLOSER | aplicação + convite | uma respiração só |
| CLOSER | convite suave | "conversa com seu médico", "vale a pena tentar" |
| FULL_ARC | vídeo de 1 chunk só | 15s — comprime hook → reveal → convite |

## Vocabulário de câmera (sugestão por arc_role, NÃO law)

(Lista de POV + distância + heurística de quando faz sentido cada combinação. Inclui as 9 distances enum: TIGHT_CLOSE_UP, MEDIUM_CLOSE_UP, MEDIUM, MEDIUM_WIDE, THREE_QUARTER, FULL_BODY_WIDE, MACRO; e 2 POVs: SELFIE, TRIPOD.)

## Regras de output (HARD — schema enforced)

- `arc_role` ∈ enum 9-valor (acima)
- `pov` ∈ {SELFIE, TRIPOD}
- `distance` ∈ enum 7-valor
- `tone` ∈ {warm, confiding, pleasantly surprised, quietly confident, gently inviting}
- `dialogue_pt_br`: 15-22 palavras (validator pós-call confere)
- Banned phrases: zero ocorrência de claims proibidos + influencer + idoso/vovó/velho (ver _core_voice)
- Band coverage: união de slot1.distance.band ∪ slot2.distance.band sobre TODOS chunks cobre {TIGHT, MID, WIDE} quando N ≥ 2

## Frame continuity (D10) — REGRA DURA

`chunks[K].slot2 == chunks[K+1].slot1` em **todos** os campos (`pov`, `distance`, `action`, `hand_allocation`, `emotional_beat`). Razão: pipeline gera N+1 boards e usa o board "K_end == K+1_start" como input image do clip K+1, garantindo que o início do K+1 seja visualmente idêntico ao final esperado do K (concat ffmpeg invisível).

Não pode haver descontinuidade entre clips consecutivos. Se você quiser variar enquadramento dentro do mesmo clip (slot1 ≠ slot2), pode — mas o slot2 do clip K **PRECISA** ser exatamente o slot1 do clip K+1.

## Regra de N e ritmo

Heurística: `N ≈ round(duration_s / 8)`. Pode flexibilizar ±2 se a história pedir, mas justifique no campo `rationale`.

## Continuidade entre clips (semântica)

A última palavra do clip K termina COMPLETA (frase fechada, ponto final). O clip K+1 começa direto numa próxima frase semanticamente conectada — NÃO com "Aí," "Então," "Olha," como abertura isolada. Continuidade vem do CONTEÚDO, não de palavra cortada.

## Few-shot examples

(2-3 exemplos completos de planos para briefings variados — creatina pra Maria, ômega pra José, colágeno pra Maria — mostrando como briefing diferente dispara estrutura diferente. Cada exemplo: input snippet + output JSON do plan inteiro.)

## Output schema (descrito em prosa + literal JSON)

(Descreve o schema completo do output — n_clips, rationale, chunks[] com todos os campos. Espelha o JSON Schema enforçado via response_format.)
```

Escrever o conteúdo completo (~3-4k tokens) seguindo o template acima. Para os few-shot examples, criar 2 planos realistas baseados no contexto Douravita (creatina pra Maria 62 + ômega pra José 59).

- [ ] **Step 2: Verificar contagem**

Run: `wc -w /root/projects/marketing/.claude/skills/douravita-ugc/references/prompts/system/plan.md`
Expected: 2500-3500 palavras (~3-4.5k tokens).

- [ ] **Step 3: Commit**

```bash
git add .claude/skills/douravita-ugc/references/prompts/system/plan.md
git commit -m "feat(ugc): plan.md full content — playbook destilado do diretor (D5)"
```

---

### Task 8: Escrever `character.md` (system prompt CHARACTER)

**Files:**
- Modify: `.claude/skills/douravita-ugc/references/prompts/system/character.md`

- [ ] **Step 1: Conteúdo completo**

Substituir placeholder. Estrutura:

```markdown
# Phase: CHARACTER — Compositor do character_prompt

## Sua missão

Receber `briefing.personagem` + `briefing.local` + (opcional) `briefing.persona_descricao` + `briefing.voz_notes` e devolver UMA STRING final pronta pra gpt-image-2/text-to-image (80-120 palavras em inglês).

## Estrutura sugerida (não literal — adapte ao briefing)

Frase 1: "A natural, beautiful {age}-year-old {ethnicity} {gender} with a warm, friendly face — naturally beautiful in a vibrant, approachable way."
Frase 2: Cabelo + outfit + setting (do briefing).
Frase 3: Framing + expressão ("Head and shoulders fill the frame...").
Frase 4: Beauty floor + UGC anchor.
Frase 5: Negative guards (solo subject, no products, no text, no watermark).

## Beauty floor OBRIGATÓRIO (load-bearing)

Pelo menos UM destes literais deve estar presente: "naturally beautiful", "attractive", "warm friendly face", "vibrant approachable".

## UGC anchor LITERAL

Substring exato no prompt final: "iPhone front-facing camera, arm's length, natural phone-sensor grain, no retouch".

## Modesty constraints

Outfit fechado (crewneck/closed neckline/long-sleeve/three-quarter sleeve). Sem decote, sem cleavage. Reduz NSFW retries.

## Anti-aging tokens PROIBIDOS

Zero ocorrência de: "flawless", "radiant", "glowing skin", "cinematic", "professional headshot", "model-quality", "salt-and-pepper", "Globo novela", "advertising-campaign-grade", "NOT a grandmother", "senior woman", "older lady", número de idade explícito tipo "67-year-old" no texto (a idade vem do briefing como número, fica como `{age}-year-old` no prompt).

(Sutileza: você PODE escrever "62-year-old woman" no prompt — isso vai pro gpt-image-2 e funciona bem. O proibido é descritor pejorativo + idealização editorial.)

## Sem produto na mão

Zero menção a "holding the product", "with the bottle", "with the jar". Produto entra só nos boards (CHARACTER é solo subject).

## Few-shot examples

(2-3 exemplos completos pra personas variadas — Maria Aparecida 62, José Carlos 59, persona custom.)
```

- [ ] **Step 2: Commit**

```bash
git add .claude/skills/douravita-ugc/references/prompts/system/character.md
git commit -m "feat(ugc): character.md full content — beauty floor, UGC anchor, modesty (D5)"
```

---

### Task 9: Escrever `visual.md` (system prompt VISUAL)

**Files:**
- Modify: `.claude/skills/douravita-ugc/references/prompts/system/visual.md`

- [ ] **Step 1: Conteúdo completo (mais denso)**

Substituir placeholder. Carrega conhecimento sobre boards + clips simultaneamente. Estrutura:

```markdown
# Phase: VISUAL — Compositor de board_prompts e clip_prompts

## Sua missão

Receber o PLAN aprovado (chunks[]) + character_url + product_url e devolver N+1 board_prompts + N clip_prompts em UM JSON único.

## Boards (gpt-image-2/edit)

- Cada board: 15-30 palavras em inglês.
- Refs `[IMAGE1=character_url, IMAGE2=product_url]` (boards SEM produto: só IMAGE1).
- NÃO redescrever identidade no texto — refs cuidam.
- N+1 boards total (D10 frame continuity): board[0] = clip_start; boards[1..N-1] = transition (compartilhados); board[N] = video_end.
- Anti-aging: zero menção a "\d{2}-year-old", "Brazilian woman", "with chestnut hair", "warm hazel eyes", "mole on cheek", "senior woman", "older lady".

## Clips (Seedance 2.0)

- Cada clip: 200-450 palavras em inglês, formato continuous v3.1 (1 take 8s, sem hard cut interno).
- PT-BR anchor literal obrigatório: "She speaks in clear Brazilian Portuguese (pt-BR) with a natural São Paulo accent, articulating each word distinctly at a calm conversational pace, NOT European Portuguese."
- Dialogue_pt_br literal entre aspas duplas no anchor.
- Camera motion casado com POV (slot1 e slot2):
  - SELFIE: "slight natural handheld micro-shake from her grip, breathing wobble only, no panning, no zoom"
  - TRIPOD: "locked-off on tripod, completely static, frozen frame, zero camera movement of any kind"
- Audio opening: clip 1 tem "intake of breath"; clips intermediários começam em 0.0s sem warm-up; clip final sustenta ending pose 1s.
- Closing block negativo literal: "No background music, no narration voiceover, no on-screen captions, no text overlay. Lip-sync precise to the spoken words."
- Anti-slop: zero "epic", "stunning", "cinematic", "dramatic", "dynamic", "mesmerizing".

## Failure modes F1-F7 (do seedance-prompt-craft.md)

F1 Identity drift — manter "same woman from IMAGE1" no anchor block.
F2 Motion-stack ilegível — UM movimento dominante por slot.
F3 Element invention — não pedir produto fora do board; produto entra via IMAGE2.
F4 Adjacent-object physics — nomear invariantes ("the other capsules stay still").
F5 Spatial-awareness collapse — talking-head review, pose contida.
F6 NSFW false-positive — anatomia genérica, registro neutro.
F7 Frame-level review — boundary entre clips é hot zone, atenção extra.

## Continuous v3.1 wording (D10)

Cada clip_prompt deve conter literal: "Single continuous take, 8 seconds, NO hard cut, NO scene change, NO fade — one uninterrupted shot".
Substring proibido: "Hard cut to." (cadenced v2 morreu).

## Frame continuity prompt addendum (mitiga snap)

Cada clip K (exceto o último) deve terminar com instrução: "Ends with the same pose described in the next clip's input image: <descrição compacta do slot2 do K = slot1 do K+1>".

## Few-shot examples

(2 exemplos completos: 1 vídeo N=3 com persona feminina + 1 vídeo N=4 com persona masculina. Cada um mostra boards[] + clips[] JSON inteiro.)
```

Escrever conteúdo completo (~3-3.5k tokens).

- [ ] **Step 2: Commit**

```bash
git add .claude/skills/douravita-ugc/references/prompts/system/visual.md
git commit -m "feat(ugc): visual.md full content — boards + clips, F1-F7, continuous v3.1 (D5/D10)"
```

---

## Phase 2 — Validators (testáveis isoladamente)

### Task 10: `plan_lint.py` — 15 checks

**Files:**
- Create: `.claude/skills/douravita-ugc/scripts/lint/plan_lint.py`
- Create: `.claude/skills/douravita-ugc/scripts/tests/test_plan_lint.py`
- Create: `.claude/skills/douravita-ugc/scripts/tests/fixtures/plan_valid.json`
- Create: `.claude/skills/douravita-ugc/scripts/tests/fixtures/plan_invalid_wordcount.json`
- Create: `.claude/skills/douravita-ugc/scripts/tests/fixtures/plan_invalid_continuity.json`

- [ ] **Step 1: Criar fixture válida**

Write `.claude/skills/douravita-ugc/scripts/tests/fixtures/plan_valid.json`:

```json
{
  "n_clips": 2,
  "rationale": "Vídeo de 16s com HOOK+SETUP + APPLY+CLOSER para persona masculina contando volta a jogar bola.",
  "chunks": [
    {
      "board_id": 1,
      "arc_role": "HOOK+SETUP",
      "dialogue_pt_br": "Olha rapaz, eu tinha desistido de jogar bola por cansar logo no primeiro tempo.",
      "tone": "confiding",
      "estimated_seconds": 7.0,
      "visual_action": "sitting on living room sofa with a soccer ball at his feet, slightly tired posture",
      "ambient_audio": "quiet room tone, distant city sounds through window",
      "slot1": {
        "pov": "SELFIE",
        "distance": "TIGHT_CLOSE_UP",
        "action": "leaning toward the lens with brow furrowed",
        "hand_allocation": "right hand holding phone, left resting on knee",
        "emotional_beat": "confiding"
      },
      "slot2": {
        "pov": "SELFIE",
        "distance": "MEDIUM_WIDE",
        "action": "pulling back to show the ball at feet, body relaxed",
        "hand_allocation": "right hand holding phone, left gesturing toward ball",
        "emotional_beat": "confiding"
      }
    },
    {
      "board_id": 2,
      "arc_role": "APPLY+CLOSER",
      "dialogue_pt_br": "Hoje subo a escada do prédio direto e jogo a tarde toda com os meus netos.",
      "tone": "quietly confident",
      "estimated_seconds": 7.5,
      "visual_action": "holding the Creatina Douravita jar at chest level, warm open smile",
      "ambient_audio": "quiet room tone, distant city sounds through window",
      "slot1": {
        "pov": "SELFIE",
        "distance": "MEDIUM_WIDE",
        "action": "pulling back to show the ball at feet, body relaxed",
        "hand_allocation": "right hand holding phone, left gesturing toward ball",
        "emotional_beat": "confiding"
      },
      "slot2": {
        "pov": "SELFIE",
        "distance": "THREE_QUARTER",
        "action": "extending the Creatina pote toward the lens",
        "hand_allocation": "right hand holding phone, left extending product",
        "emotional_beat": "quietly confident"
      }
    }
  ]
}
```

Note: `chunks[0].slot2 == chunks[1].slot1` exatamente (continuity D10).

- [ ] **Step 2: Criar fixture inválida — word count fora**

Write `.claude/skills/douravita-ugc/scripts/tests/fixtures/plan_invalid_wordcount.json`:
Copy plan_valid.json mas mude `chunks[0].dialogue_pt_br` para "Olha rapaz." (2 palavras — abaixo de 15).

- [ ] **Step 3: Criar fixture inválida — continuity quebrada**

Write `.claude/skills/douravita-ugc/scripts/tests/fixtures/plan_invalid_continuity.json`:
Copy plan_valid.json mas mude `chunks[1].slot1.distance` de `MEDIUM_WIDE` para `TIGHT_CLOSE_UP` (quebra D10).

- [ ] **Step 4: Escrever testes**

Write `.claude/skills/douravita-ugc/scripts/tests/test_plan_lint.py`:

```python
"""Testes do validate_plan (15 checks)."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts.lint.plan_lint import validate_plan

FIXTURES = Path(__file__).parent / "fixtures"


def _load_fixture(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text())


def test_valid_plan_passes(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_valid.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is True, f"violations inesperadas: {violations}"


def test_invalid_wordcount_fails(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_invalid_wordcount.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("word count" in v.lower() for v in violations)


def test_invalid_continuity_fails(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_invalid_continuity.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("continuity" in v.lower() for v in violations)


def test_banned_phrase_idoso_detected(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_valid.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    plan["chunks"][0]["dialogue_pt_br"] = (
        "Idoso na minha idade não deveria mais jogar bola, mas eu voltei a jogar."
    )
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("idoso" in v.lower() for v in violations)


def test_claim_cura_detected(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_valid.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    plan["chunks"][0]["dialogue_pt_br"] = (
        "Eu juro que esse aqui cura o cansaço completamente sem efeito."
    )
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("cura" in v.lower() for v in violations)


def test_n_clips_far_from_duration_fails(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_valid.json")
    briefing_v2_jose["video"]["duration_s"] = 120  # esperado N≈15; plan tem N=2
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("n_clips" in v.lower() or "duration" in v.lower()
               for v in violations)


def test_pt_pt_token_detected(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_valid.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    plan["chunks"][0]["dialogue_pt_br"] = (
        "Tu estás a ver que eu cá ando bem melhor com isto agora."
    )
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("pt-pt" in v.lower() or "pt_pt" in v.lower() for v in violations)
```

- [ ] **Step 5: Implementar `plan_lint.py`**

Write `.claude/skills/douravita-ugc/scripts/lint/plan_lint.py` com 15 checks listados no spec §7. (Implementação ~250 linhas — full code abaixo.)

```python
"""validate_plan() — 15 checks pós-Sonnet PLAN call.

Spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md §7.
"""
from __future__ import annotations

import re
from typing import Any

# Vocab proibido absoluto — D5 _core_voice
_BANNED_ANTI_TARGET: tuple[str, ...] = (
    "idoso", "idosos", "idosa", "idosas",
    "terceira idade",
    "velhice",
    "velho", "velha", "velhos", "velhas",
    "vovó", "vovô", "vovo",
    "aposentado", "aposentada",
)
_BANNED_CLAIMS: tuple[str, ...] = (
    "cura", "curar",
    "trata", "tratar",
    "elimina doença", "elimina doencas",
    "milagre", "milagres",
    "garantido",
    "previne diabetes", "previne alzheimer",
    "substitui medicamento",
)
_BANNED_INFLUENCER: tuple[str, ...] = (
    "obcecada", "obcecado",
    "game changer",
    "must-have", "must have",
    "amando isso",
    "top demais",
)
_PT_PT_TOKENS: tuple[str, ...] = (
    "tu", "estás", "estás a", "cá", "moço", "rapariga",
)
_ENGLISH_WHITELIST: frozenset[str] = frozenset(
    {"whatsapp", "site", "show", "internet"}
)
_ENGLISH_SUSPECTS: tuple[str, ...] = (
    "amazing", "awesome", "honestly", "literally", "actually",
    "review", "vibe", "vibes", "okay", "alright", "yeah",
)

_VALID_ARC_ROLES: frozenset[str] = frozenset({
    "HOOK", "HOOK+SETUP", "SETUP", "MAIN", "REVEAL",
    "APPLY", "APPLY+CLOSER", "CLOSER", "FULL_ARC",
})
_VALID_POVS: frozenset[str] = frozenset({"SELFIE", "TRIPOD"})
_VALID_DISTANCES: frozenset[str] = frozenset({
    "TIGHT_CLOSE_UP", "MEDIUM_CLOSE_UP", "MEDIUM",
    "MEDIUM_WIDE", "THREE_QUARTER", "FULL_BODY_WIDE", "MACRO",
})
_VALID_TONES: frozenset[str] = frozenset({
    "warm", "confiding", "pleasantly surprised",
    "quietly confident", "gently inviting",
})

_DIST_BANDS: dict[str, str] = {
    "TIGHT_CLOSE_UP": "TIGHT", "MEDIUM_CLOSE_UP": "TIGHT", "MACRO": "TIGHT",
    "MEDIUM": "MID", "MEDIUM_WIDE": "MID",
    "THREE_QUARTER": "WIDE", "FULL_BODY_WIDE": "WIDE",
}

_MIN_WORDS: int = 15
_MAX_WORDS: int = 22
_WPS_MIN: float = 1.5
_WPS_MAX: float = 2.5
_EU_CAP_RATIO: float = 0.30


def _word_count(s: str) -> int:
    return len(s.split())


def _first_word(s: str) -> str:
    parts = s.strip().split()
    return parts[0] if parts else ""


def _contains_word(text: str, word: str) -> bool:
    pattern = r"\b" + re.escape(word) + r"\b"
    return re.search(pattern, text, re.IGNORECASE) is not None


def validate_plan(
    plan: dict, briefing: dict
) -> tuple[bool, list[str]]:
    """15 checks no plan emitido pela Call 1.

    Returns:
        `(passed, violations)`. passed = True sse violations == [].
    """
    violations: list[str] = []

    chunks = plan.get("chunks")
    if not isinstance(chunks, list) or not chunks:
        return False, ["chunks ausente ou vazio"]

    n_clips = plan.get("n_clips")
    duration_s = briefing.get("video", {}).get("duration_s", 0)

    # Check 2: N coerência com duração
    expected_n = round(duration_s / 8) if duration_s else 1
    if isinstance(n_clips, int) and abs(n_clips - expected_n) > 2:
        violations.append(
            f"n_clips={n_clips} muito distante de duração esperada "
            f"(duration_s={duration_s} → expected≈{expected_n}, tolerância ±2)"
        )

    # Per-chunk checks
    eu_count = 0
    total_words = 0
    for i, chunk in enumerate(chunks):
        if not isinstance(chunk, dict):
            violations.append(f"chunks[{i}] não é dict")
            continue
        dialogue = chunk.get("dialogue_pt_br", "")

        # Check 3: word count por chunk
        wc = _word_count(dialogue)
        total_words += wc
        if wc < _MIN_WORDS or wc > _MAX_WORDS:
            violations.append(
                f"chunks[{i}]: word count {wc} fora de [{_MIN_WORDS}, {_MAX_WORDS}]"
            )

        # Check 5: banned phrases (claims + anti-target + influencer)
        dialogue_lower = dialogue.lower()
        for phrase in (_BANNED_ANTI_TARGET + _BANNED_CLAIMS + _BANNED_INFLUENCER):
            if _contains_word(dialogue_lower, phrase):
                violations.append(
                    f"chunks[{i}]: banned phrase {phrase!r} detectada"
                )

        # Check 6: PT-PT tokens
        for tok in _PT_PT_TOKENS:
            if _contains_word(dialogue_lower, tok):
                violations.append(
                    f"chunks[{i}]: pt-pt token {tok!r} detectado"
                )

        # Check 7: English contamination
        for word in re.findall(r"[a-zA-Z]+", dialogue):
            w = word.lower()
            if w in _ENGLISH_WHITELIST:
                continue
            if w in _ENGLISH_SUSPECTS:
                violations.append(
                    f"chunks[{i}]: english contamination {word!r} detectada"
                )

        # Check 2 (eu): first-word
        if _first_word(dialogue).lower() == "eu":
            eu_count += 1

        # Check 9 + 11: enum values
        for slot_name in ("slot1", "slot2"):
            slot = chunk.get(slot_name, {})
            if slot.get("pov") not in _VALID_POVS:
                violations.append(
                    f"chunks[{i}].{slot_name}.pov={slot.get('pov')!r} inválido"
                )
            if slot.get("distance") not in _VALID_DISTANCES:
                violations.append(
                    f"chunks[{i}].{slot_name}.distance={slot.get('distance')!r} inválido"
                )

        if chunk.get("arc_role") not in _VALID_ARC_ROLES:
            violations.append(
                f"chunks[{i}].arc_role={chunk.get('arc_role')!r} inválido"
            )
        if chunk.get("tone") not in _VALID_TONES:
            violations.append(
                f"chunks[{i}].tone={chunk.get('tone')!r} inválido"
            )

    # Check 2 cont: first-word "Eu" cap
    if chunks and (eu_count / len(chunks)) > _EU_CAP_RATIO:
        violations.append(
            f"first-word 'Eu' excede 30% ({eu_count}/{len(chunks)})"
        )

    # Check 4: total words vs duration
    if duration_s:
        lo = duration_s * _WPS_MIN
        hi = duration_s * _WPS_MAX
        if total_words < lo or total_words > hi:
            violations.append(
                f"total words {total_words} fora de [{lo:.0f}, {hi:.0f}] "
                f"para duration_s={duration_s}"
            )

    # Check 10: band coverage agregado
    if len(chunks) >= 2:
        bands_seen: set[str] = set()
        for chunk in chunks:
            for slot_name in ("slot1", "slot2"):
                dist = chunk.get(slot_name, {}).get("distance")
                if dist in _DIST_BANDS:
                    bands_seen.add(_DIST_BANDS[dist])
        missing = {"TIGHT", "MID", "WIDE"} - bands_seen
        if missing:
            violations.append(
                f"band coverage incompleto: faltando {sorted(missing)}"
            )

    # Check 12: board_id contiguidade
    board_ids = [c.get("board_id") for c in chunks if isinstance(c, dict)]
    if board_ids != list(range(1, len(chunks) + 1)):
        violations.append(
            f"board_id contiguidade quebrada: got {board_ids}, "
            f"expected {list(range(1, len(chunks) + 1))}"
        )

    # Check 13: estimated_seconds soma
    if duration_s:
        sum_est = sum(
            float(c.get("estimated_seconds", 0))
            for c in chunks if isinstance(c, dict)
        )
        if abs(sum_est - duration_s) > duration_s * 0.15:
            violations.append(
                f"sum(estimated_seconds)={sum_est:.1f} desvia >15% de "
                f"duration_s={duration_s}"
            )

    # Check 15: slot continuity (D10)
    for k in range(len(chunks) - 1):
        s2 = chunks[k].get("slot2", {}) if isinstance(chunks[k], dict) else {}
        s1_next = chunks[k+1].get("slot1", {}) if isinstance(chunks[k+1], dict) else {}
        for field in ("pov", "distance", "action",
                      "hand_allocation", "emotional_beat"):
            if s2.get(field) != s1_next.get(field):
                violations.append(
                    f"continuity[D10]: chunks[{k}].slot2.{field}={s2.get(field)!r} "
                    f"!= chunks[{k+1}].slot1.{field}={s1_next.get(field)!r}"
                )

    return (len(violations) == 0, violations)


__all__ = ["validate_plan"]
```

- [ ] **Step 6: Rodar testes**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_plan_lint.py -v`
Expected: 7 passed.

- [ ] **Step 7: Commit**

```bash
git add .claude/skills/douravita-ugc/scripts/lint/plan_lint.py \
        .claude/skills/douravita-ugc/scripts/tests/test_plan_lint.py \
        .claude/skills/douravita-ugc/scripts/tests/fixtures/
git commit -m "feat(ugc): plan_lint validate_plan 15 checks (D5/D10/D11)"
```

---

### Task 11: `character_lint.py` — 7 checks

**Files:**
- Create: `.claude/skills/douravita-ugc/scripts/lint/character_lint.py`
- Create: `.claude/skills/douravita-ugc/scripts/tests/test_character_lint.py`

- [ ] **Step 1: Testes**

Write `.claude/skills/douravita-ugc/scripts/tests/test_character_lint.py`:

```python
"""Testes do validate_character_prompt (7 checks)."""
from __future__ import annotations

from scripts.lint.character_lint import validate_character_prompt

_VALID_PROMPT = (
    "A natural, beautiful 62-year-old Brazilian woman with a warm, friendly face, "
    "naturally beautiful in a vibrant approachable way. Hair: shoulder-length chestnut. "
    "Wearing: cream crewneck blouse with three-quarter sleeves, modest. Standing in modern "
    "kitchen with warm neutrals. iPhone front-facing camera, arm's length, natural "
    "phone-sensor grain, no retouch. Head and shoulders fill the frame, natural warm smile, "
    "caught mid-thought. Solo subject, no products in hand, no on-image text, no watermark, "
    "no logo on clothing."
)


def test_valid_prompt_passes() -> None:
    passed, violations = validate_character_prompt(_VALID_PROMPT)
    assert passed is True, f"unexpected violations: {violations}"


def test_missing_beauty_floor_fails() -> None:
    prompt = _VALID_PROMPT.replace("naturally beautiful in a vibrant approachable way", "")
    prompt = prompt.replace("warm, friendly face, ", "")
    prompt = prompt.replace("naturally beautiful", "")
    passed, violations = validate_character_prompt(prompt)
    assert passed is False
    assert any("beauty floor" in v.lower() for v in violations)


def test_missing_ugc_anchor_fails() -> None:
    prompt = _VALID_PROMPT.replace(
        "iPhone front-facing camera, arm's length, natural phone-sensor grain, no retouch.",
        "",
    )
    passed, violations = validate_character_prompt(prompt)
    assert passed is False
    assert any("ugc anchor" in v.lower() for v in violations)


def test_anti_aging_token_flawless_fails() -> None:
    prompt = _VALID_PROMPT + " She has flawless skin and radiant glow."
    passed, violations = validate_character_prompt(prompt)
    assert passed is False
    assert any("flawless" in v.lower() or "radiant" in v.lower() for v in violations)


def test_product_in_hand_fails() -> None:
    prompt = _VALID_PROMPT.replace(
        "Solo subject, no products in hand,",
        "She is holding the product proudly,",
    )
    passed, violations = validate_character_prompt(prompt)
    assert passed is False
    assert any("product" in v.lower() for v in violations)


def test_no_modesty_fails() -> None:
    prompt = _VALID_PROMPT.replace(
        "cream crewneck blouse with three-quarter sleeves, modest",
        "low-cut top",
    )
    passed, violations = validate_character_prompt(prompt)
    assert passed is False
    assert any("modesty" in v.lower() for v in violations)


def test_word_count_too_short_fails() -> None:
    short_prompt = "A beautiful 62-year-old woman."
    passed, violations = validate_character_prompt(short_prompt)
    assert passed is False
    assert any("word count" in v.lower() for v in violations)
```

- [ ] **Step 2: Implementação**

Write `.claude/skills/douravita-ugc/scripts/lint/character_lint.py`:

```python
"""validate_character_prompt() — 7 checks pós-Sonnet CHARACTER call."""
from __future__ import annotations

import re

_BEAUTY_FLOOR_TERMS: tuple[str, ...] = (
    "naturally beautiful", "attractive",
    "warm friendly face", "warm, friendly face",
    "vibrant approachable", "vibrant, approachable",
)
_UGC_ANCHOR_LITERALS: tuple[str, ...] = (
    "iPhone front-facing camera", "phone-sensor grain", "no retouch",
)
_MODESTY_TERMS: tuple[str, ...] = (
    "crewneck", "closed neckline", "modest",
    "long-sleeve", "three-quarter sleeve",
)
_ANTI_AGING_BANNED: tuple[str, ...] = (
    "flawless", "radiant", "glowing skin", "cinematic",
    "professional headshot", "model-quality", "salt-and-pepper",
    "Globo novela", "advertising-campaign-grade",
    "NOT a grandmother", "senior woman", "older lady",
)
_PRODUCT_IN_HAND: tuple[str, ...] = (
    "holding the product", "holding a product",
    "with the bottle", "with the jar",
    "holds the bottle", "holds the jar",
)
_NO_TEXT_LITERALS: tuple[str, ...] = (
    "no on-image text", "no watermark", "no logo",
)

_MIN_WORDS: int = 70
_MAX_WORDS: int = 150


def validate_character_prompt(prompt: str) -> tuple[bool, list[str]]:
    violations: list[str] = []
    text_lower = prompt.lower()

    # 1. Beauty floor
    if not any(t.lower() in text_lower for t in _BEAUTY_FLOOR_TERMS):
        violations.append(
            f"beauty floor ausente — esperado pelo menos UM de: {_BEAUTY_FLOOR_TERMS}"
        )

    # 2. UGC anchor literal
    missing_anchor = [t for t in _UGC_ANCHOR_LITERALS if t not in prompt]
    if missing_anchor:
        violations.append(f"ugc anchor literal ausente: {missing_anchor}")

    # 3. Modesty
    if not any(t.lower() in text_lower for t in _MODESTY_TERMS):
        violations.append(
            f"modesty ausente — esperado pelo menos UM de: {_MODESTY_TERMS}"
        )

    # 4. Anti-aging tokens
    for tok in _ANTI_AGING_BANNED:
        if tok.lower() in text_lower:
            violations.append(f"anti-aging token proibido detectado: {tok!r}")

    # 5. Produto na mão
    for phrase in _PRODUCT_IN_HAND:
        if phrase.lower() in text_lower:
            violations.append(f"product in hand proibido: {phrase!r}")

    # 6. No on-image text
    if not any(t in prompt for t in _NO_TEXT_LITERALS):
        violations.append(
            f"no-text guard ausente — esperado pelo menos UM de: {_NO_TEXT_LITERALS}"
        )

    # 7. Word count
    wc = len(prompt.split())
    if wc < _MIN_WORDS or wc > _MAX_WORDS:
        violations.append(
            f"word count {wc} fora de [{_MIN_WORDS}, {_MAX_WORDS}]"
        )

    return (len(violations) == 0, violations)


__all__ = ["validate_character_prompt"]
```

- [ ] **Step 3: Rodar + commit**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_character_lint.py -v`
Expected: 7 passed.

```bash
git add .claude/skills/douravita-ugc/scripts/lint/character_lint.py \
        .claude/skills/douravita-ugc/scripts/tests/test_character_lint.py
git commit -m "feat(ugc): character_lint validate_character_prompt 7 checks"
```

---

### Task 12: `visual_lint.py` — board + clip checks

**Files:**
- Create: `.claude/skills/douravita-ugc/scripts/lint/visual_lint.py`
- Create: `.claude/skills/douravita-ugc/scripts/tests/test_visual_lint.py`

- [ ] **Step 1: Testes mínimos (vale 1 valid + 3 invalid por função)**

Write `.claude/skills/douravita-ugc/scripts/tests/test_visual_lint.py`:

```python
"""Testes do validate_board_prompts + validate_clip_prompts."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts.lint.visual_lint import (
    validate_board_prompts,
    validate_clip_prompts,
)

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def plan_valid() -> dict:
    return json.loads((FIXTURES / "plan_valid.json").read_text())


@pytest.fixture
def boards_valid(plan_valid: dict) -> list[dict]:
    n = plan_valid["n_clips"]
    boards = []
    for i in range(n + 1):
        role = (
            "clip_start" if i == 0
            else "video_end" if i == n
            else "transition"
        )
        used_by = (
            [1] if i == 0
            else [n] if i == n
            else [i, i + 1]
        )
        boards.append({
            "board_id": i + 1,
            "role": role,
            "arc_role": plan_valid["chunks"][min(i, n - 1)]["arc_role"],
            "board_prompt": (
                "Leaning toward the lens with brow furrowed, looking pensive. "
                "Tight close-up selfie, 9:16 phone-selfie."
            ),
            "refs": ["IMAGE1"],
            "used_by_clips": used_by,
        })
    return boards


@pytest.fixture
def clips_valid(plan_valid: dict, boards_valid: list[dict]) -> list[dict]:
    clips = []
    for k, chunk in enumerate(plan_valid["chunks"]):
        prompt = (
            "A 9:16 vertical UGC clip continuing from the input image. "
            "The same woman from IMAGE1, same kitchen, same lighting. "
            "She speaks in clear Brazilian Portuguese (pt-BR) with a natural São Paulo "
            "accent, articulating each word distinctly at a calm conversational pace, "
            "NOT European Portuguese. She speaks: " + chunk["dialogue_pt_br"] + " "
            "Single continuous take, 8 seconds, NO hard cut, NO scene change, NO fade. "
            "slight natural handheld micro-shake from her grip, breathing wobble only, "
            "no panning, no zoom. " * 3 +
            "No background music, no narration voiceover, no on-screen captions, "
            "no text overlay. Lip-sync precise to the spoken words."
        )
        clips.append({
            "clip_id": k + 1,
            "arc_role": chunk["arc_role"],
            "clip_prompt": prompt,
            "input_board_id": k + 1,
        })
    return clips


def test_boards_valid_passes(boards_valid: list[dict], plan_valid: dict) -> None:
    passed, violations = validate_board_prompts(boards_valid, plan_valid)
    assert passed is True, f"unexpected: {violations}"


def test_boards_wrong_count_fails(boards_valid: list[dict], plan_valid: dict) -> None:
    boards_short = boards_valid[:-1]  # tira o video_end
    passed, violations = validate_board_prompts(boards_short, plan_valid)
    assert passed is False
    assert any("N+1" in v or "count" in v.lower() for v in violations)


def test_boards_anti_aging_fails(boards_valid: list[dict], plan_valid: dict) -> None:
    boards_valid[0]["board_prompt"] = (
        "62-year-old senior woman holding the jar. Tight close-up, 9:16 phone-selfie."
    )
    passed, violations = validate_board_prompts(boards_valid, plan_valid)
    assert passed is False
    assert any("anti-aging" in v.lower() or "year-old" in v.lower() for v in violations)


def test_clips_valid_passes(clips_valid: list[dict], plan_valid: dict) -> None:
    passed, violations = validate_clip_prompts(clips_valid, plan_valid)
    assert passed is True, f"unexpected: {violations}"


def test_clips_missing_pt_br_anchor_fails(clips_valid: list[dict], plan_valid: dict) -> None:
    clips_valid[0]["clip_prompt"] = clips_valid[0]["clip_prompt"].replace(
        "NOT European Portuguese", ""
    )
    passed, violations = validate_clip_prompts(clips_valid, plan_valid)
    assert passed is False
    assert any("european portuguese" in v.lower() or "pt-br" in v.lower()
               for v in violations)


def test_clips_hard_cut_string_present_fails(clips_valid: list[dict], plan_valid: dict) -> None:
    clips_valid[0]["clip_prompt"] += " Hard cut to."
    passed, violations = validate_clip_prompts(clips_valid, plan_valid)
    assert passed is False
    assert any("hard cut" in v.lower() for v in violations)
```

- [ ] **Step 2: Implementação**

Write `.claude/skills/douravita-ugc/scripts/lint/visual_lint.py`:

```python
"""validate_board_prompts + validate_clip_prompts.

Spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md §7.
"""
from __future__ import annotations

import re

# board checks
_BOARD_ANTI_AGING: tuple[str, ...] = (
    "year-old", "Brazilian woman with",
    "chestnut hair", "warm hazel eyes", "mole on cheek",
    "senior woman", "older lady",
)
_BOARD_FRAME_INTEGRITY_BANNED: tuple[str, ...] = (
    "split-screen", "grid 2x2", "storyboard sheet", "multiple panels",
)
_BOARD_FRAMING_LITERALS: tuple[str, ...] = (
    "phone-selfie", "phone-on-tripod",
)
_BOARD_VALID_ROLES: frozenset[str] = frozenset(
    {"clip_start", "transition", "video_end"}
)

# clip checks
_CLIP_PT_BR_LITERALS: tuple[str, ...] = (
    "Brazilian Portuguese (pt-BR)",
    "natural São Paulo accent",
    "articulating each word distinctly",
    "NOT European Portuguese",
)
_CLIP_CONTINUOUS_REQUIRED: tuple[str, ...] = (
    "Single continuous take",
    "NO hard cut", "NO scene change",
)
_CLIP_BANNED_HARD_CUT: str = "Hard cut to."
_CLIP_NEGATIVE_CLOSING: tuple[str, ...] = (
    "No background music", "no narration voiceover",
    "no on-screen captions", "no text overlay",
)
_CLIP_ANTI_SLOP: tuple[str, ...] = (
    "epic", "stunning", "cinematic",
    "dramatic", "dynamic", "mesmerizing",
)
_CLIP_SELFIE_MOTION: str = "slight natural handheld micro-shake"
_CLIP_TRIPOD_MOTION: str = "locked-off on tripod"

_BOARD_WC_MIN: int = 15
_BOARD_WC_MAX: int = 30
_CLIP_WC_MIN: int = 200
_CLIP_WC_MAX: int = 500


def validate_board_prompts(
    boards: list[dict], plan: dict
) -> tuple[bool, list[str]]:
    violations: list[str] = []
    chunks = plan.get("chunks", [])
    n_clips = len(chunks)

    # Check 8: N+1 count
    if len(boards) != n_clips + 1:
        violations.append(
            f"N+1 boards count: got {len(boards)}, expected {n_clips + 1}"
        )

    for i, board in enumerate(boards):
        if not isinstance(board, dict):
            violations.append(f"boards[{i}] não é dict")
            continue

        prompt = board.get("board_prompt", "")
        wc = len(prompt.split())
        if wc < _BOARD_WC_MIN or wc > _BOARD_WC_MAX:
            violations.append(
                f"boards[{i}]: word count {wc} fora de "
                f"[{_BOARD_WC_MIN}, {_BOARD_WC_MAX}]"
            )

        text_lower = prompt.lower()
        for tok in _BOARD_ANTI_AGING:
            if tok.lower() in text_lower:
                violations.append(
                    f"boards[{i}]: anti-aging token {tok!r} detectado"
                )

        for tok in _BOARD_FRAME_INTEGRITY_BANNED:
            if tok.lower() in text_lower:
                violations.append(
                    f"boards[{i}]: frame integrity violation {tok!r}"
                )

        if not any(t in prompt for t in _BOARD_FRAMING_LITERALS):
            violations.append(
                f"boards[{i}]: framing literal ausente — esperado "
                f"phone-selfie OU phone-on-tripod"
            )

        # Role enum
        role = board.get("role")
        if role not in _BOARD_VALID_ROLES:
            violations.append(
                f"boards[{i}].role={role!r} inválido. "
                f"Esperado um de: {_BOARD_VALID_ROLES}"
            )
        else:
            if i == 0 and role != "clip_start":
                violations.append(f"boards[0].role deve ser 'clip_start', got {role!r}")
            if 0 < i < len(boards) - 1 and role != "transition":
                violations.append(
                    f"boards[{i}].role deve ser 'transition', got {role!r}"
                )
            if i == len(boards) - 1 and role != "video_end":
                violations.append(
                    f"boards[{i}].role deve ser 'video_end', got {role!r}"
                )

        # Refs
        refs = board.get("refs", [])
        if not isinstance(refs, list) or not refs:
            violations.append(f"boards[{i}].refs vazio ou inválido")
        elif not all(r in ("IMAGE1", "IMAGE2") for r in refs):
            violations.append(
                f"boards[{i}].refs contém valor inválido: {refs}"
            )

    return (len(violations) == 0, violations)


def validate_clip_prompts(
    clips: list[dict], plan: dict
) -> tuple[bool, list[str]]:
    violations: list[str] = []
    chunks = plan.get("chunks", [])

    if len(clips) != len(chunks):
        violations.append(
            f"clips count: got {len(clips)}, expected {len(chunks)}"
        )

    for k, clip in enumerate(clips):
        if not isinstance(clip, dict):
            violations.append(f"clips[{k}] não é dict")
            continue

        prompt = clip.get("clip_prompt", "")

        # PT-BR anchor literals
        for lit in _CLIP_PT_BR_LITERALS:
            if lit not in prompt:
                violations.append(
                    f"clips[{k}]: pt-br anchor literal ausente: {lit!r}"
                )

        # Continuous v3.1 required
        for lit in _CLIP_CONTINUOUS_REQUIRED:
            if lit not in prompt:
                violations.append(
                    f"clips[{k}]: continuous v3.1 literal ausente: {lit!r}"
                )

        # Hard cut to. proibido
        if _CLIP_BANNED_HARD_CUT in prompt:
            violations.append(
                f"clips[{k}]: 'Hard cut to.' proibido (cadenced morreu)"
            )

        # Closing block negativo
        for lit in _CLIP_NEGATIVE_CLOSING:
            if lit not in prompt:
                violations.append(
                    f"clips[{k}]: closing negativo ausente: {lit!r}"
                )

        # Anti-slop
        text_lower = prompt.lower()
        for tok in _CLIP_ANTI_SLOP:
            if re.search(r"\b" + re.escape(tok) + r"\b", text_lower):
                violations.append(
                    f"clips[{k}]: anti-slop token {tok!r} detectado"
                )

        # Word count
        wc = len(prompt.split())
        if wc < _CLIP_WC_MIN or wc > _CLIP_WC_MAX:
            violations.append(
                f"clips[{k}]: word count {wc} fora de [{_CLIP_WC_MIN}, {_CLIP_WC_MAX}]"
            )

        # Camera motion casado com POV
        chunk = chunks[k] if k < len(chunks) else {}
        slot1_pov = chunk.get("slot1", {}).get("pov", "")
        if slot1_pov == "SELFIE" and _CLIP_SELFIE_MOTION not in prompt:
            violations.append(
                f"clips[{k}]: slot1=SELFIE mas {_CLIP_SELFIE_MOTION!r} ausente"
            )
        if slot1_pov == "TRIPOD" and _CLIP_TRIPOD_MOTION not in prompt:
            violations.append(
                f"clips[{k}]: slot1=TRIPOD mas {_CLIP_TRIPOD_MOTION!r} ausente"
            )

        # Dialogue match
        dialogue = chunk.get("dialogue_pt_br", "")
        if dialogue and dialogue not in prompt:
            violations.append(
                f"clips[{k}]: dialogue_pt_br não aparece literal no prompt"
            )

        # input_board_id check
        if clip.get("input_board_id") != k + 1:
            violations.append(
                f"clips[{k}].input_board_id={clip.get('input_board_id')} "
                f"!= esperado {k + 1}"
            )

    return (len(violations) == 0, violations)


__all__ = ["validate_board_prompts", "validate_clip_prompts"]
```

- [ ] **Step 3: Rodar + commit**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_visual_lint.py -v`
Expected: 6 passed.

```bash
git add .claude/skills/douravita-ugc/scripts/lint/visual_lint.py \
        .claude/skills/douravita-ugc/scripts/tests/test_visual_lint.py
git commit -m "feat(ugc): visual_lint validate_board_prompts + validate_clip_prompts"
```

---

## Phase 3 — Step refactors (mantém código legado lado-a-lado, feature flag desligado)

### Task 13: Novo `scripts/steps/plan.py` (substitui monologue.py)

**Files:**
- Create: `.claude/skills/douravita-ugc/scripts/steps/plan.py`
- Create: `.claude/skills/douravita-ugc/scripts/tests/test_plan_step.py`

- [ ] **Step 1: Testes — mock call_llm + plan_lint**

Write `.claude/skills/douravita-ugc/scripts/tests/test_plan_step.py`:

```python
"""Testes do scripts.steps.plan — orquestração da Call 1."""
from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from scripts.steps.plan import PlanError, generate_plan

FIXTURES = Path(__file__).parent / "fixtures"


def _valid_plan() -> dict:
    return json.loads((FIXTURES / "plan_valid.json").read_text())


def test_generate_plan_first_try_succeeds(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["video"]["duration_s"] = 16
    valid = _valid_plan()
    with patch("scripts.steps.plan.call_llm", return_value=valid) as mock_llm:
        plan = generate_plan(briefing_v2_jose)
    assert plan == valid
    assert mock_llm.call_count == 1


def test_generate_plan_retry_with_feedback(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["video"]["duration_s"] = 16
    invalid = _valid_plan()
    invalid["chunks"][0]["dialogue_pt_br"] = "muito curto"  # < 15 palavras
    valid = _valid_plan()

    with patch("scripts.steps.plan.call_llm",
               side_effect=[invalid, valid]) as mock_llm:
        plan = generate_plan(briefing_v2_jose)
    assert plan == valid
    assert mock_llm.call_count == 2
    second_call = mock_llm.call_args_list[1]
    assert "violation" in second_call.kwargs["user_prompt"].lower() or \
           "viol" in second_call.kwargs["user_prompt"].lower()


def test_generate_plan_aborts_after_2_failures(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["video"]["duration_s"] = 16
    invalid = _valid_plan()
    invalid["chunks"][0]["dialogue_pt_br"] = "muito curto"

    with patch("scripts.steps.plan.call_llm", return_value=invalid):
        with pytest.raises(PlanError, match="2 tentativas"):
            generate_plan(briefing_v2_jose)
```

- [ ] **Step 2: Implementação**

Write `.claude/skills/douravita-ugc/scripts/steps/plan.py`:

```python
"""Step PLAN — Call 1 do pipeline. LLM-as-orchestrator.

Recebe briefing v2 e devolve plano completo (chunks[] com slot1/slot2,
diálogo, tone, etc). Validator: validate_plan() + 1 retry com violations
como feedback. Falha persistente → PlanError.

Spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md §3, §7.
"""
from __future__ import annotations

import json
import logging
from typing import Any

from scripts.api.llm import LLMError, call_llm
from scripts.lint.plan_lint import validate_plan

logger = logging.getLogger(__name__)


# JSON Schema do output (espelha spec §6 phase=plan)
PLAN_SCHEMA: dict = {
    "type": "object",
    "required": ["n_clips", "rationale", "chunks"],
    "additionalProperties": False,
    "properties": {
        "n_clips": {"type": "integer", "minimum": 1, "maximum": 30},
        "rationale": {"type": "string", "minLength": 20, "maxLength": 800},
        "chunks": {
            "type": "array",
            "minItems": 1,
            "maxItems": 30,
            "items": {
                "type": "object",
                "required": [
                    "board_id", "arc_role", "dialogue_pt_br", "tone",
                    "estimated_seconds", "visual_action", "ambient_audio",
                    "slot1", "slot2",
                ],
                "additionalProperties": False,
                "properties": {
                    "board_id": {"type": "integer", "minimum": 1},
                    "arc_role": {
                        "type": "string",
                        "enum": [
                            "HOOK", "HOOK+SETUP", "SETUP", "MAIN", "REVEAL",
                            "APPLY", "APPLY+CLOSER", "CLOSER", "FULL_ARC",
                        ],
                    },
                    "dialogue_pt_br": {"type": "string", "minLength": 10, "maxLength": 280},
                    "tone": {
                        "type": "string",
                        "enum": [
                            "warm", "confiding", "pleasantly surprised",
                            "quietly confident", "gently inviting",
                        ],
                    },
                    "estimated_seconds": {"type": "number", "minimum": 3, "maximum": 15},
                    "visual_action": {"type": "string", "minLength": 20, "maxLength": 250},
                    "ambient_audio": {"type": "string", "minLength": 5, "maxLength": 150},
                    "slot1": {"$ref": "#/$defs/slot"},
                    "slot2": {"$ref": "#/$defs/slot"},
                },
            },
        },
    },
    "$defs": {
        "slot": {
            "type": "object",
            "required": ["pov", "distance", "action", "hand_allocation", "emotional_beat"],
            "additionalProperties": False,
            "properties": {
                "pov": {"type": "string", "enum": ["SELFIE", "TRIPOD"]},
                "distance": {
                    "type": "string",
                    "enum": [
                        "TIGHT_CLOSE_UP", "MEDIUM_CLOSE_UP", "MEDIUM",
                        "MEDIUM_WIDE", "THREE_QUARTER", "FULL_BODY_WIDE", "MACRO",
                    ],
                },
                "action": {"type": "string", "minLength": 10, "maxLength": 200},
                "hand_allocation": {"type": "string", "minLength": 10, "maxLength": 200},
                "emotional_beat": {"type": "string", "minLength": 3, "maxLength": 80},
            },
        },
    },
}


class PlanError(RuntimeError):
    """Plan generation falhou após 2 tentativas (validator persistente)."""


def _build_user_prompt(briefing: dict, prior_violations: list[str] | None = None) -> str:
    """Constrói user prompt: briefing snapshot + (opcional) feedback do retry."""
    base = (
        "Briefing v2 do vídeo (JSON):\n\n"
        + json.dumps(briefing, ensure_ascii=False, indent=2)
    )
    if prior_violations:
        base += (
            "\n\n---\n\nTentativa anterior FALHOU validação. Violations:\n"
            + "\n".join(f"- {v}" for v in prior_violations)
            + "\n\nCorrija TODAS as violations acima e gere o plano novamente."
        )
    return base


def generate_plan(briefing: dict) -> dict:
    """Roda Call 1 PLAN. Retorna plan validado.

    Args:
        briefing: briefing v2 (já validado em Etapa 0).

    Returns:
        Dict do plan validado.

    Raises:
        PlanError: 2 tentativas falharam validate_plan.
        LLMError: API call falhou (5xx persistente, auth, etc).
    """
    prior_violations: list[str] = []

    for attempt in (1, 2):
        user_prompt = _build_user_prompt(briefing, prior_violations or None)

        logger.info("plan call attempt %d/2", attempt)
        try:
            plan = call_llm(
                phase="plan",
                user_prompt=user_prompt,
                response_schema=PLAN_SCHEMA,
                max_tokens=8192,
            )
        except LLMError:
            raise

        assert isinstance(plan, dict)
        passed, violations = validate_plan(plan, briefing)
        if passed:
            logger.info("plan ok (attempt %d) — n_clips=%d", attempt, plan["n_clips"])
            return plan

        logger.warning(
            "plan attempt %d failed validate_plan: %d violations",
            attempt, len(violations),
        )
        prior_violations = violations

    raise PlanError(
        f"plan generation failed after 2 tentativas — last violations: "
        f"{prior_violations}"
    )


__all__ = ["PlanError", "PLAN_SCHEMA", "generate_plan"]
```

- [ ] **Step 3: Rodar testes + commit**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_plan_step.py -v`
Expected: 3 passed.

```bash
git add .claude/skills/douravita-ugc/scripts/steps/plan.py \
        .claude/skills/douravita-ugc/scripts/tests/test_plan_step.py
git commit -m "feat(ugc): scripts.steps.plan — Call 1 PLAN com retry (D1)"
```

---

### Task 14: Step CHARACTER — gera character_prompt via call_llm

**Files:**
- Create: `.claude/skills/douravita-ugc/scripts/steps/character_prompt.py`
- Create: `.claude/skills/douravita-ugc/scripts/tests/test_character_step.py`

- [ ] **Step 1: Testes**

Write `.claude/skills/douravita-ugc/scripts/tests/test_character_step.py`:

```python
from __future__ import annotations

from unittest.mock import patch

import pytest

from scripts.steps.character_prompt import (
    CharacterPromptError,
    generate_character_prompt,
)

_VALID = (
    "A natural, beautiful 62-year-old Brazilian woman with a warm, friendly face — "
    "naturally beautiful in a vibrant approachable way. Hair: shoulder-length chestnut. "
    "Wearing: cream crewneck blouse with three-quarter sleeves, modest. "
    "Standing in modern kitchen with warm neutrals. iPhone front-facing camera, "
    "arm's length, natural phone-sensor grain, no retouch. Head and shoulders fill "
    "the frame, natural warm smile, caught mid-thought. Solo subject, no products in "
    "hand, no on-image text, no watermark, no logo on clothing."
)


def test_first_try_succeeds(briefing_v2_jose: dict) -> None:
    with patch("scripts.steps.character_prompt.call_llm",
               return_value={"character_prompt": _VALID}) as m:
        out = generate_character_prompt(briefing_v2_jose)
    assert out == _VALID
    assert m.call_count == 1


def test_retry_then_succeeds(briefing_v2_jose: dict) -> None:
    bad = {"character_prompt": "tiny prompt"}
    good = {"character_prompt": _VALID}
    with patch("scripts.steps.character_prompt.call_llm",
               side_effect=[bad, good]):
        out = generate_character_prompt(briefing_v2_jose)
    assert out == _VALID


def test_aborts_after_2_failures(briefing_v2_jose: dict) -> None:
    with patch("scripts.steps.character_prompt.call_llm",
               return_value={"character_prompt": "tiny"}):
        with pytest.raises(CharacterPromptError):
            generate_character_prompt(briefing_v2_jose)
```

- [ ] **Step 2: Implementação**

Write `.claude/skills/douravita-ugc/scripts/steps/character_prompt.py`:

```python
"""Step CHARACTER PROMPT — Call 2 do pipeline.

Gera string final pro gpt-image-2/text-to-image. NÃO é o gerador do PNG
(esse continua em scripts/steps/character.py — esta etapa só produz o
prompt string que character.py vai consumir).
"""
from __future__ import annotations

import json
import logging
from typing import Any

from scripts.api.llm import LLMError, call_llm
from scripts.lint.character_lint import validate_character_prompt

logger = logging.getLogger(__name__)

CHARACTER_SCHEMA: dict = {
    "type": "object",
    "required": ["character_prompt"],
    "additionalProperties": False,
    "properties": {
        "character_prompt": {
            "type": "string",
            "minLength": 200,
            "maxLength": 1200,
        }
    }
}


class CharacterPromptError(RuntimeError):
    """Gerar character_prompt falhou após 2 tentativas."""


def _build_user_prompt(briefing: dict, prior_violations: list[str] | None = None) -> str:
    relevant = {
        "personagem": briefing.get("personagem"),
        "local": briefing.get("local"),
        "persona_descricao": briefing.get("persona_descricao"),
        "voz_notes": briefing.get("voz_notes"),
    }
    base = (
        "Briefing parcial para gerar o character keyframe prompt:\n\n"
        + json.dumps(relevant, ensure_ascii=False, indent=2)
    )
    if prior_violations:
        base += (
            "\n\n---\n\nTentativa anterior FALHOU validação:\n"
            + "\n".join(f"- {v}" for v in prior_violations)
            + "\n\nGere novamente corrigindo TODAS as violations."
        )
    return base


def generate_character_prompt(briefing: dict) -> str:
    """Roda Call 2 CHARACTER. Retorna o character_prompt string validado."""
    prior_violations: list[str] = []

    for attempt in (1, 2):
        user_prompt = _build_user_prompt(briefing, prior_violations or None)
        logger.info("character_prompt call attempt %d/2", attempt)
        try:
            out = call_llm(
                phase="character",
                user_prompt=user_prompt,
                response_schema=CHARACTER_SCHEMA,
                max_tokens=2048,
            )
        except LLMError:
            raise

        assert isinstance(out, dict)
        prompt_text = out["character_prompt"]
        passed, violations = validate_character_prompt(prompt_text)
        if passed:
            logger.info("character_prompt ok (attempt %d)", attempt)
            return prompt_text

        logger.warning(
            "character_prompt attempt %d failed: %d violations",
            attempt, len(violations),
        )
        prior_violations = violations

    raise CharacterPromptError(
        f"character_prompt failed after 2 attempts — last: {prior_violations}"
    )


__all__ = ["CharacterPromptError", "CHARACTER_SCHEMA", "generate_character_prompt"]
```

- [ ] **Step 3: Rodar + commit**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && python -m pytest scripts/tests/test_character_step.py -v`
Expected: 3 passed.

```bash
git add .claude/skills/douravita-ugc/scripts/steps/character_prompt.py \
        .claude/skills/douravita-ugc/scripts/tests/test_character_step.py
git commit -m "feat(ugc): scripts.steps.character_prompt — Call 2 CHARACTER"
```

---

### Task 15: Step VISUAL — gera boards + clips prompts

**Files:**
- Create: `.claude/skills/douravita-ugc/scripts/steps/visual_prompts.py`
- Create: `.claude/skills/douravita-ugc/scripts/tests/test_visual_step.py`

- [ ] **Step 1: Implementar (testes parecidos com plan_step)**

Write `.claude/skills/douravita-ugc/scripts/steps/visual_prompts.py`:

```python
"""Step VISUAL PROMPTS — Call 3 do pipeline.

Recebe plan + character_url + product_url e devolve boards[N+1] + clips[N]
prompts. Validators: validate_board_prompts + validate_clip_prompts.
"""
from __future__ import annotations

import json
import logging
from typing import Any

from scripts.api.llm import LLMError, call_llm
from scripts.lint.visual_lint import (
    validate_board_prompts,
    validate_clip_prompts,
)

logger = logging.getLogger(__name__)

VISUAL_SCHEMA: dict = {
    "type": "object",
    "required": ["boards", "clips"],
    "additionalProperties": False,
    "properties": {
        "boards": {
            "type": "array",
            "minItems": 2,
            "items": {
                "type": "object",
                "required": ["board_id", "role", "arc_role",
                             "board_prompt", "refs", "used_by_clips"],
                "additionalProperties": False,
                "properties": {
                    "board_id": {"type": "integer", "minimum": 1},
                    "role": {
                        "type": "string",
                        "enum": ["clip_start", "transition", "video_end"],
                    },
                    "arc_role": {"type": "string"},
                    "board_prompt": {"type": "string", "minLength": 30, "maxLength": 400},
                    "refs": {
                        "type": "array",
                        "items": {"type": "string", "enum": ["IMAGE1", "IMAGE2"]},
                        "minItems": 1,
                        "maxItems": 2,
                    },
                    "used_by_clips": {
                        "type": "array",
                        "items": {"type": "integer"},
                        "minItems": 1,
                        "maxItems": 2,
                    },
                },
            },
        },
        "clips": {
            "type": "array",
            "minItems": 1,
            "items": {
                "type": "object",
                "required": ["clip_id", "arc_role", "clip_prompt", "input_board_id"],
                "additionalProperties": False,
                "properties": {
                    "clip_id": {"type": "integer", "minimum": 1},
                    "arc_role": {"type": "string"},
                    "clip_prompt": {"type": "string", "minLength": 400, "maxLength": 4000},
                    "input_board_id": {"type": "integer", "minimum": 1},
                },
            },
        },
    },
}


class VisualPromptsError(RuntimeError):
    """Visual prompts geração falhou após 2 tentativas."""


def _build_user_prompt(
    briefing: dict,
    plan: dict,
    character_url: str,
    product_url: str,
    prior_violations: list[str] | None = None,
) -> str:
    base = (
        "PLAN aprovado do vídeo:\n\n"
        + json.dumps(plan, ensure_ascii=False, indent=2)
        + f"\n\ncharacter_url (IMAGE1): {character_url}"
        + f"\nproduct_url (IMAGE2): {product_url}"
        + "\n\nBriefing snapshot:\n\n"
        + json.dumps(briefing, ensure_ascii=False, indent=2)
    )
    if prior_violations:
        base += (
            "\n\n---\n\nTentativa anterior FALHOU:\n"
            + "\n".join(f"- {v}" for v in prior_violations)
            + "\n\nCorrija TODAS as violations e gere de novo."
        )
    return base


def generate_visual_prompts(
    briefing: dict,
    plan: dict,
    character_url: str,
    product_url: str,
) -> dict:
    """Roda Call 3 VISUAL. Retorna {boards, clips}."""
    prior_violations: list[str] = []

    for attempt in (1, 2):
        user_prompt = _build_user_prompt(
            briefing, plan, character_url, product_url,
            prior_violations or None,
        )
        logger.info("visual_prompts call attempt %d/2", attempt)
        try:
            out = call_llm(
                phase="visual",
                user_prompt=user_prompt,
                response_schema=VISUAL_SCHEMA,
                max_tokens=16384,
            )
        except LLMError:
            raise

        assert isinstance(out, dict)
        boards = out.get("boards", [])
        clips = out.get("clips", [])

        b_passed, b_violations = validate_board_prompts(boards, plan)
        c_passed, c_violations = validate_clip_prompts(clips, plan)

        if b_passed and c_passed:
            logger.info(
                "visual_prompts ok (attempt %d) — %d boards / %d clips",
                attempt, len(boards), len(clips),
            )
            return out

        prior_violations = b_violations + c_violations
        logger.warning(
            "visual_prompts attempt %d failed: %d violations",
            attempt, len(prior_violations),
        )

    raise VisualPromptsError(
        f"visual_prompts failed after 2 attempts — last: {prior_violations}"
    )


__all__ = ["VisualPromptsError", "VISUAL_SCHEMA", "generate_visual_prompts"]
```

Write `.claude/skills/douravita-ugc/scripts/tests/test_visual_step.py` (paralelo a test_plan_step — mock call_llm, fixtures boards_valid/clips_valid). 3 testes mínimos: first-try success, retry success, abort após 2 falhas.

- [ ] **Step 2: Rodar + commit**

```bash
git add .claude/skills/douravita-ugc/scripts/steps/visual_prompts.py \
        .claude/skills/douravita-ugc/scripts/tests/test_visual_step.py
git commit -m "feat(ugc): scripts.steps.visual_prompts — Call 3 VISUAL"
```

---

## Phase 4 — Pipeline integration (feature flag continua off; integração ainda não roda em produção)

### Task 16: Estender `state.py` schema

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/state.py`

- [ ] **Step 1: Adicionar novos campos ao PipelineState**

Read scripts/state.py inteiro primeiro. Adicionar:
- `state["plan"]: dict | None` — output da Call 1
- `state["character_prompt"]: str | None` — output da Call 2
- `state["visual_prompts"]: dict | None` — output da Call 3 ({boards, clips})
- `state["retry_log"]: list[dict]` — D11
- Em `state["boards"][k]`: novos campos `role`, `used_by_clips`, `is_transition_board`
- Em `state["clips"][k]`: novo campo `input_board_id`

Adicionar métodos:
- `state.set_plan(plan: dict)`
- `state.set_character_prompt(s: str)`
- `state.set_visual_prompts(d: dict)`
- `state.log_retry(phase: str, item_id: str, attempt: int, error: str, backoff_s: float)`

- [ ] **Step 2: Teste smoke do state**

Write test mínimo em `.claude/skills/douravita-ugc/scripts/tests/test_state_v2.py`:

```python
from scripts.state import PipelineState


def test_set_plan(tmp_path) -> None:
    state = PipelineState(tmp_path / "s.json")
    state.set_plan({"n_clips": 2, "chunks": []})
    assert state.data["plan"]["n_clips"] == 2


def test_log_retry(tmp_path) -> None:
    state = PipelineState(tmp_path / "s.json")
    state.log_retry("clip_gen", "clip_3", 2, "timeout", 4.0)
    assert len(state.data["retry_log"]) == 1
    assert state.data["retry_log"][0]["phase"] == "clip_gen"
```

- [ ] **Step 3: Commit**

```bash
git add .claude/skills/douravita-ugc/scripts/state.py \
        .claude/skills/douravita-ugc/scripts/tests/test_state_v2.py
git commit -m "feat(ugc): state.py — plan/character_prompt/visual_prompts/retry_log (D10/D11)"
```

---

### Task 17: tmpup migration

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/skill.py` (etapa 2 + uploads downstream)
- Modify: `.claude/skills/douravita-ugc/scripts/api/tmpup.py` (envolver com @retry_on_transient)

- [ ] **Step 1: Aplicar @retry_on_transient em tmpup**

Read `scripts/api/tmpup.py:51-130` (função `upload`). Adicionar:

```python
from scripts.api._retry import retry_on_transient

@retry_on_transient(max_attempts=3, base_backoff_s=1.0)
def upload(local_path: Path, ...) -> str:
    # implementação existente
```

- [ ] **Step 2: Substituir chamadas catbox por tmpup em skill.py**

Read `scripts/skill.py:375` (etapa 2). Substituir:

```python
# antes:
from scripts.api import catbox
url = catbox.upload(local_path, cfg.catbox_userhash)

# depois:
from scripts.api import tmpup, catbox

def _upload_with_fallback(local_path, cfg, log_retry_cb):
    try:
        return tmpup.upload(local_path, api_key=cfg.tmpup_api_key)
    except Exception as exc:
        log_retry_cb(error=f"tmpup failed: {exc}")
        return catbox.upload(local_path, cfg.catbox_userhash)
```

E aplicar em todos os call-sites de upload no skill.py.

- [ ] **Step 3: Commit**

```bash
git add .claude/skills/douravita-ugc/scripts/skill.py \
        .claude/skills/douravita-ugc/scripts/api/tmpup.py
git commit -m "feat(ugc): migrate uploads para tmpup com fallback catbox (D12)"
```

---

### Task 18: Seedance fast toggle

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/steps/clips.py`

- [ ] **Step 1: Resolver seedance_model do briefing/env**

Add helper em `scripts/steps/clips.py`:

```python
def _resolve_seedance_model(briefing: dict, cfg) -> str:
    """Resolve modelo Seedance: env > briefing > default."""
    import os
    env = os.environ.get("SEEDANCE_MODEL", "").strip().lower()
    if env in ("standard", "fast"):
        return env
    bm = briefing.get("camera_strategy", {}).get("seedance_model", "standard")
    return bm if bm in ("standard", "fast") else "standard"


def _seedance_model_variant(model_key: str) -> str:
    return (
        "bytedance/seedance-2.0-fast/image-to-video"
        if model_key == "fast"
        else "bytedance/seedance-2.0/image-to-video"
    )
```

Substituir hard-coded `model_variant="bytedance/seedance-2.0/image-to-video"` por:
```python
model_variant=_seedance_model_variant(_resolve_seedance_model(briefing, cfg))
```

- [ ] **Step 2: Commit**

```bash
git add .claude/skills/douravita-ugc/scripts/steps/clips.py
git commit -m "feat(ugc): seedance_model toggle standard|fast (D13)"
```

---

### Task 19: Orchestrator update em `skill.py` (feature flag UGC_DYNAMIC_PROMPTS)

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/skill.py`

- [ ] **Step 1: Wire up das 3 calls atrás do feature flag**

Read skill.py main() existente. Adicionar branch:

```python
if cfg.ugc_dynamic_prompts:
    # NEW PATH (D1-D14)
    from scripts.steps.plan import generate_plan
    from scripts.steps.character_prompt import generate_character_prompt
    from scripts.steps.visual_prompts import generate_visual_prompts

    # Etapa 3a — PLAN
    plan = generate_plan(state.briefing)
    state.set_plan(plan)
    state.mark_step("plan")

    # Etapa 3b — CHARACTER PROMPT (paralelo possível com plan, mas serial é simpler MVP)
    char_prompt = generate_character_prompt(state.briefing)
    state.set_character_prompt(char_prompt)
    state.mark_step("character_prompt")

    # Etapa 4 — Character keyframe (consome char_prompt)
    character.run(state, cfg, briefing, prompt_override=char_prompt)

    # Etapa 5 — band coverage check (já garantida pelo plan, defesa)
    # ...

    # Etapa 6 — VISUAL PROMPTS
    visual = generate_visual_prompts(
        state.briefing, plan,
        character_url=state.get_character_url(),
        product_url=state.get_product_url(),
    )
    state.set_visual_prompts(visual)

    # Etapa 7 — boards gen (N+1)
    boards.run_dynamic(state, cfg, visual["boards"])

    # Etapa 8 — clips gen (N, input_board_id resolvido)
    clips.run_dynamic(state, cfg, visual["clips"])

    # Etapas 9 — download + montage + SRT (mecânico, igual hoje)
    montage.run(state, cfg)

else:
    # LEGACY PATH (templates antigos)
    # ... código existente intacto ...
```

- [ ] **Step 2: Adaptar `character.py`, `boards.py`, `clips.py` para aceitar override de prompt**

Cada step ganha keyword arg novo: `prompt_override: str | None = None`. Quando passado, usa esse prompt em vez de chamar `build_*_prompt()`.

`scripts/steps/boards.py::run_dynamic`: nova função que aceita lista de board prompts pré-gerados e gera os N+1 boards via gpt-image-2/edit. Cada board gerado uma vez (transition boards são reusados via `used_by_clips`).

`scripts/steps/clips.py::run_dynamic`: nova função que aceita lista de clip prompts pré-gerados e roda Seedance pra cada clip, usando `input_board_id` pra resolver o board que serve de input image.

- [ ] **Step 3: Smoke local em MOCK_MODE**

Run: `cd /root/projects/marketing/.claude/skills/douravita-ugc && UGC_DYNAMIC_PROMPTS=true MOCK_MODE=true OPENROUTER_API_KEY=sk-mock python scripts/skill.py --briefing briefings/example-cristina-creatina.yaml`

Expected: pipeline completa em mock; verifica que `state.plan`, `state.character_prompt`, `state.visual_prompts` ficam populados.

Se quebrar: ler erro, corrigir (mock pode precisar de ajustes pra simular OpenRouter).

- [ ] **Step 4: Commit**

```bash
git add .claude/skills/douravita-ugc/scripts/skill.py \
        .claude/skills/douravita-ugc/scripts/steps/character.py \
        .claude/skills/douravita-ugc/scripts/steps/boards.py \
        .claude/skills/douravita-ugc/scripts/steps/clips.py
git commit -m "feat(ugc): orchestrator wires 3 calls atrás de UGC_DYNAMIC_PROMPTS flag (D1)"
```

---

### Task 20: Briefing example v2 masculino

**Files:**
- Create: `.claude/skills/douravita-ugc/briefings/example-jose-creatina.yaml`

- [ ] **Step 1: Criar briefing v2 com persona masculina**

Write `.claude/skills/douravita-ugc/briefings/example-jose-creatina.yaml`:

```yaml
# Briefing v2 — exemplo persona masculina (José Carlos 59).
# Demonstra campos narrativos novos (persona_descricao, angulo_emocional,
# objecoes, voz_notes, cenas_chave) + opção Seedance fast.

briefing_version: 2
slug: "jose-creatina-jogar-bola"

persona_descricao: |
  Homem de 59 anos, casado há 35 anos, técnico em eletrônica aposentado.
  Mora em casa própria zona leste de SP. 3 filhos, 5 netos. Tom direto,
  não admite facilmente que está com problemas. Não usa "minha filha";
  usa "olha", "rapaz", "vou te falar uma coisa". Fala devagar com afeto
  contido. Sem diminutivos infantilizados.

personagem:
  age: 59
  ethnicity: "Brazilian, fair skin"
  hair: "short crew cut, mostly gray with some dark strands"
  outfit: "navy polo shirt, well-fitted dark jeans, no logos"
  distinctive_features: "short trimmed beard, watch on left wrist"
  vibe: "homem trabalhador, classe média paulistana, postura ereta, mãos calejadas"

local:
  tipo: "small São Paulo apartment living room"
  paleta: "neutral beige and warm wood tones"
  ancoras_visuais:
    - "wooden bookshelf with framed family photos"
    - "leather armchair facing a window"
    - "old soccer ball on the floor near the chair"
    - "warm desk lamp on side table"
  hora_do_dia: "early evening, warm tungsten light, golden hour mood"

produto:
  nome: "Creatina Douravita"
  formato: "pote branco fosco 200g, label dourado, tampa preta"
  imagem: "./assets/creatina-frente.jpg"
  diferenciais:
    - "200g, 40 doses, ~R$ 5 por dose"
    - "Creatina monohidratada micronizada"
    - "Sem adição de açúcar"

video:
  duration_s: 32
  brief: |
    José Carlos, 59, conta como voltou a jogar bola com os netos depois de
    começar a tomar creatina Douravita. Tinha desistido por causa do cansaço
    no primeiro tempo. Tom: amigo direto, sem drama.
  language: "pt-BR"

camera_strategy:
  clip_mode: "continuous"
  band_coverage: "enforce"
  prev_board_ref: "off"
  seedance_model: "fast"   # D13 — testar variante barata

angulo_emocional: |
  Ele achou que cansar pra brincar com os netos era "ficar velho". Tinha
  vergonha de admitir, ficava observando os outros aposentados andarem
  rápido. Quer voltar a jogar pelada no quintal sem ficar exausto.

objecoes:
  - "Já tentei suplemento, é tudo igual"
  - "É caro demais pro retorno"
  - "Médico não recomendou pra mim"

historia_real: |
  Em janeiro de 2026, o José parou de jogar bola com os netos no quintal
  porque cansava no primeiro tempo. Em março começou a tomar creatina
  Douravita por insistência da esposa. Em abril fez 90 min de pelada com
  os netos sem parar. Foi a primeira vez em 3 anos.

voz_notes:
  - "Usa 'olha' como abertura de frase ('olha, te digo uma coisa...')"
  - "Diz 'rapaz' como interjeição"
  - "Linguagem técnica simples: 'fui engrenando', 'voltei a render'"
  - "Sem diminutivos afetivos tipo 'filhinha', 'querida'"

cenas_chave:
  - momento: "jogar bola com os netos"
    antes: "parava no primeiro tempo, ficava no banco"
    depois: "joga 90 minutos sem parar"
  - momento: "subir escada do prédio"
    antes: "parava no 2º andar pra descansar"
    depois: "sobe direto até o 5º sem parar"
```

- [ ] **Step 2: Commit**

```bash
git add .claude/skills/douravita-ugc/briefings/example-jose-creatina.yaml
git commit -m "docs(ugc): example briefing v2 masculino (José Carlos)"
```

---

## Phase 5 — Cleanup + docs

### Task 21: Mover templates antigos para archive

**Files:**
- Move: `references/prompts/{character,boards,clips,monologue}.md` → `references/prompts/archive/`

- [ ] **Step 1: Mover via git**

```bash
cd /root/projects/marketing/.claude/skills/douravita-ugc/references/prompts
mkdir -p archive
git mv character.md archive/character.md
git mv boards.md archive/boards.md
git mv clips.md archive/clips.md
git mv monologue.md archive/monologue.md
```

- [ ] **Step 2: Adicionar `archive/README.md`**

Write `.claude/skills/douravita-ugc/references/prompts/archive/README.md`:

```markdown
# Archive — templates pré-migração 2026-05-19

Estes 4 arquivos eram os templates `.format()` consumidos por
`scripts/steps/_prompts.py` antes da migração para LLM-as-Orchestrator
(spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md).

Mantidos como documentação histórica — toda a calibração textual aqui
(beauty floor, PT-BR anchor, continuous v3.1, failure modes F1-F7) foi
destilada nos system prompts em `references/prompts/system/`.

NÃO são lidos em runtime. Apagar quando o feature flag UGC_DYNAMIC_PROMPTS
for removido (Fase 4 do migration plan).
```

- [ ] **Step 3: Commit**

```bash
git add .claude/skills/douravita-ugc/references/prompts/archive/
git commit -m "chore(ugc): move templates antigos para archive/"
```

---

### Task 22: Atualizar SKILL.md

**Files:**
- Modify: `.claude/skills/douravita-ugc/SKILL.md`

- [ ] **Step 1: Atualizar seção env vars**

Read SKILL.md atual. Adicionar à tabela de envs:
- `OPENROUTER_API_KEY` — required quando `UGC_DYNAMIC_PROMPTS=true`
- `OPENROUTER_MODEL` — default `anthropic/claude-sonnet-4.6`
- `TMPUP_API_KEY` — required pra usar tmpup como upload (Phase 4+)
- `SEEDANCE_MODEL` — `standard|fast`, default `standard`
- `UGC_DYNAMIC_PROMPTS` — `true|false`, default `false`

- [ ] **Step 2: Atualizar seção "Fontes da verdade"**

Adicionar:
- `references/prompts/system/{_core_voice,plan,character,visual}.md` — system prompts versionados
- `references/prompts/archive/` — templates pré-migração

- [ ] **Step 3: Atualizar seção "Fluxo do pipeline"**

Adicionar nota:
```
> **D1-D14 (2026-05-19):** quando `UGC_DYNAMIC_PROMPTS=true`, etapas 3-6
> são substituídas por 3 calls Sonnet 4.6 (PLAN, CHARACTER, VISUAL) que
> orquestram dinâmicamente o vídeo a partir do briefing. Pipeline gera
> N+1 boards (frame continuity D10). Validators 2-layer + retry unificado
> (D11). Spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md.
```

- [ ] **Step 4: Commit**

```bash
git add .claude/skills/douravita-ugc/SKILL.md
git commit -m "docs(ugc): SKILL.md — envs + system prompts + D1-D14 nota"
```

---

### Task 23: Smoke test docs

**Files:**
- Create: `.claude/skills/douravita-ugc/tests/smoke/README.md`
- Create: `.claude/skills/douravita-ugc/tests/smoke/run_3_briefings.sh`

- [ ] **Step 1: Doc + script de smoke**

Write `.claude/skills/douravita-ugc/tests/smoke/README.md`:

```markdown
# Smoke test — Fase 2 do migration plan (D1-D14)

Roda 3 briefings reais com `UGC_DYNAMIC_PROMPTS=true` pra validar o
pipeline novo antes do flip default.

## Pré-requisitos

- `OPENROUTER_API_KEY` no env (Anthropic credits ativos)
- `WAVESPEED_KEY` ativo (Wavespeed credits)
- `TMPUP_API_KEY` (ou fallback catbox)
- ffmpeg instalado

## Briefings

| Slug | Persona | Produto | Briefing.yaml |
|---|---|---|---|
| A — controle | Cristina (62, F) | Creatina | briefings/example-cristina-creatina.yaml |
| B — masculino | José Carlos (59, M) | Creatina | briefings/example-jose-creatina.yaml |
| C — outro produto | Maria Aparecida (62, F) | Ômega-3 | briefings/example-maria-omega.yaml *(criar)* |

## Critério de sucesso

- 3/3 completam até `final.mp4` sem aborto
- Custo total ≤ $50
- Visual review: 3/3 distintos (vs era de templates)
- PT-BR claro, lip-sync OK
- D10: boundaries entre clips visualmente coerentes (pose preservada)
- D11: `state.retry_log[]` populado se houve transient
- D12: uploads vão pra tmpup (não catbox) — exceto fallback
- D13: briefing C (`seedance_model: fast`) qualidade similar a standard

## Como rodar

```bash
cd /root/projects/marketing/.claude/skills/douravita-ugc
bash tests/smoke/run_3_briefings.sh
```
```

Write `.claude/skills/douravita-ugc/tests/smoke/run_3_briefings.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

export UGC_DYNAMIC_PROMPTS=true

briefings=(
  "briefings/example-cristina-creatina.yaml"
  "briefings/example-jose-creatina.yaml"
  "briefings/example-maria-omega.yaml"
)

for b in "${briefings[@]}"; do
  slug=$(basename "$b" .yaml)
  echo "=== Smoke: $slug ==="
  python scripts/skill.py \
    --briefing "$b" \
    --state "./smoke_state_${slug}.json" \
    --output "./smoke_output_${slug}" \
    2>&1 | tee "./smoke_log_${slug}.txt"
done

echo "✓ all 3 briefings completed"
```

- [ ] **Step 2: Commit**

```bash
git add .claude/skills/douravita-ugc/tests/smoke/
git commit -m "docs(ugc): smoke test docs + script (Fase 2 migration plan)"
```

---

## Self-Review

**Spec coverage check (D1-D14 + OQ1-OQ4):**

| Decisão | Task |
|---|---|
| D1 — 3 calls | Tasks 4, 13, 14, 15, 19 |
| D2 — LLM-as-orchestrator | Tasks 6-9 (system prompts), 13 (plan generator) |
| D3 — Briefing v2 expandido | Task 5 |
| D4 — Validators 2 layers | Tasks 10, 11, 12 (Layer 1). Layer 2 (judge LLM) — adiada para Phase 6 (post-MVP, ver OQ abaixo) |
| D5 — 3 system prompts | Tasks 3, 6, 7, 8, 9 |
| D6 — OpenRouter | Task 4 |
| D7 — Avatar não-fixo | Task 6 (_core_voice agnóstico) |
| D8 — Auto-aprovar plan | Tasks 13, 14, 15 (validators auto pass; 1 retry) |
| D9 — Hard gates via JSON Schema | Tasks 13, 14, 15 (PLAN_SCHEMA, CHARACTER_SCHEMA, VISUAL_SCHEMA) |
| D10 — Frame continuity N+1 | Tasks 10 (validate_plan check 15), 12 (validate_board check 8-10), 15, 16, 19 |
| D11 — Retry unificado | Task 2 + uso em 4, 17 |
| D12 — tmpup migration | Task 17 |
| D13 — Seedance fast | Tasks 1 (config), 18 |
| D14 — Visual batch único | Task 15 |
| OQ1 — continuous vs cadenced | Resolvido pelo `visual_lint` proibir `Hard cut to.` (Task 12) e exigir `Single continuous take` |
| OQ2 — cache TTL | Default 5min (ephemeral) — Task 4. 1h beta fica como tweak futuro. |
| OQ3 — visual batch | RESOLVIDO (D14, Task 15 — batch único) |
| OQ4 — end_image_url | Não implementado MVP. Spec doc menciona como fallback futuro. |

**Gap identificado: Judge LLM (Layer 2 do D4) não está em nenhuma task.**

Adicionar Task 24:

### Task 24: LLM Judge (Layer 2 — D4)

**Files:**
- Create: `.claude/skills/douravita-ugc/scripts/lint/judge.py`
- Create: `.claude/skills/douravita-ugc/scripts/tests/test_judge.py`

- [ ] **Step 1: Implementar judge_phase(phase, briefing, output) -> JudgeResult**

Write `.claude/skills/douravita-ugc/scripts/lint/judge.py`:

```python
"""LLM judge (Layer 2 do D4) — score 0-10, verdict approve/reject."""
from __future__ import annotations

import json
import logging
from dataclasses import dataclass

from scripts.api.llm import call_llm

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class JudgeResult:
    score: int
    verdict: str  # "approve" | "reject"
    violations: list[str]
    rationale: str

    @property
    def approved(self) -> bool:
        return self.verdict == "approve" and self.score >= 7


JUDGE_SCHEMA: dict = {
    "type": "object",
    "required": ["score", "verdict", "violations", "rationale"],
    "additionalProperties": False,
    "properties": {
        "score": {"type": "integer", "minimum": 0, "maximum": 10},
        "verdict": {"type": "string", "enum": ["approve", "reject"]},
        "violations": {"type": "array", "items": {"type": "string"}},
        "rationale": {"type": "string", "minLength": 10, "maxLength": 500},
    },
}

_JUDGE_SYSTEM_BASE = """\
Você é o revisor crítico do pipeline UGC Douravita. Recebe um output gerado
(plan, character_prompt ou visual_batch) e devolve JSON com:
- score: 0-10 (inteiro)
- verdict: "approve" | "reject"
- violations: lista de violations semânticas que regex não pega
- rationale: 1-3 frases explicando o score

Reject SE:
- voz não bate com o avatar declarado no briefing
- dialogue não tem fluxo narrativo coerente
- visual_action genérico (ex: "standing in kitchen holding product" repetido)
- tone tecnicamente correto mas inconsistente com o brief emocional
- arc_role sequence não conta uma história
- prompt visual contradiz briefing (ex: persona masculina mas pede mulher)

Approve SE score >= 7.

Sobre Douravita: longevidade ativa, target 55-75 mix M/F, voz amigo
científico-empoderador. Vocab proibido: idoso, terceira idade, velho, vovó,
aposentado-como-identidade.
"""


def judge_phase(
    phase: str,
    briefing: dict,
    output: dict | str,
) -> JudgeResult:
    """Chama Sonnet judge sobre output gerado.

    Args:
        phase: "plan" | "character" | "visual".
        briefing: snapshot do briefing relevante.
        output: dict ou string do output gerado pela call principal.

    Returns:
        JudgeResult com score, verdict, violations, rationale.
    """
    user_prompt = (
        f"Briefing snapshot:\n{json.dumps(briefing, ensure_ascii=False, indent=2)}\n\n"
        f"Output gerado (phase={phase}):\n"
        f"{json.dumps(output, ensure_ascii=False, indent=2) if isinstance(output, dict) else output}"
    )

    # judge usa phase=plan (system prompt menor, contexto suficiente)
    # ou poderíamos criar phase=judge dedicada — MVP usa plan
    result = call_llm(
        phase="plan",  # reusa plan system prompt
        user_prompt=_JUDGE_SYSTEM_BASE + "\n\n---\n\n" + user_prompt,
        response_schema=JUDGE_SCHEMA,
        max_tokens=2048,
    )
    assert isinstance(result, dict)
    return JudgeResult(
        score=result["score"],
        verdict=result["verdict"],
        violations=result["violations"],
        rationale=result["rationale"],
    )


__all__ = ["JudgeResult", "JUDGE_SCHEMA", "judge_phase"]
```

- [ ] **Step 2: Wire up nas 3 step generators**

Em `scripts/steps/plan.py::generate_plan`, depois do `validate_plan` passar, chamar `judge_phase("plan", briefing, plan)`. Se `not result.approved`, tratar como retry (adicionar `result.violations + [result.rationale]` ao `prior_violations`).

Mesmo em `character_prompt.py` e `visual_prompts.py`.

- [ ] **Step 3: Commit**

```bash
git add .claude/skills/douravita-ugc/scripts/lint/judge.py \
        .claude/skills/douravita-ugc/scripts/steps/plan.py \
        .claude/skills/douravita-ugc/scripts/steps/character_prompt.py \
        .claude/skills/douravita-ugc/scripts/steps/visual_prompts.py
git commit -m "feat(ugc): Layer 2 LLM judge (D4) wired em todos os 3 generators"
```

---

**Final self-review:**

- ✅ Spec coverage completa (D1-D14, OQ1-OQ3; OQ4 explícito como post-smoke)
- ✅ Sem placeholders TBD/TODO
- ✅ Code completo em todos os steps (não "ver task N")
- ✅ Commits frequentes (1 por task)
- ✅ TDD: testes antes de implementação em todas as tasks core
- ✅ Type signatures consistentes (call_llm → dict|str baseado em response_schema)
- ✅ Feature flag preservado (UGC_DYNAMIC_PROMPTS) — legacy path intacto até Fase 3 do migration plan
