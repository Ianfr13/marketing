"""Loader interno de templates de prompt — carrega references/prompts/*.md no import.

Provider canônico v1 (2026-05-19): Wavespeed `openai/gpt-image-2` — `text-to-image`
para character keyframe e `edit` para boards (identidade + produto via refs).
Lumalabs `uni-1-max` foi removido — ver `boards.md` / `character.md` (seção
"Histórico") para o racional do switch (aging drift + identidade colapsada).

Templates ficam em `references/prompts/{character,boards,clips,monologue}.md`. Cada arquivo
contém um (ou mais) blocos fenced ```...``` com o template canônico. Este módulo extrai
o bloco apropriado uma única vez (no import) e expõe:

- Constantes módulo-level: `CHARACTER_TEMPLATE`, `BOARDS_TEMPLATE`, `CLIPS_TEMPLATE`,
  `MONOLOGUE_TEMPLATE` — strings prontas para `.format(**vars)`.
- `load_template(name)` — re-lê do disco, bypassa cache (útil em dev/hot-edit).
- `build_character_prompt(vars)`, `build_board_prompt(vars)`, `build_clip_prompt(vars)`,
  `build_monologue_user_prompt(vars)` — wrappers que aplicam defaults e fazem `.format()`.

Spec canônica: `references/specs/contracts.md` seções `_load_prompt_template`,
`build_character_prompt`, `build_board_prompt`, `build_clip_prompt`.

Decisão arquitetural: cache no import (não `lru_cache` por call) porque dentro de um
pipeline run o template não muda mid-flight; hot-edit em dev exige restart do script.
"""
from __future__ import annotations

import logging
import re
from pathlib import Path
from typing import Final, Literal

logger = logging.getLogger(__name__)

PromptKind = Literal["character", "boards", "clips", "monologue"]

# ---------------------------------------------------------------------------
# Path resolution — `scripts/steps/_prompts.py` → up 3 → skill root → references/prompts
# ---------------------------------------------------------------------------
_PROMPTS_DIR: Final[Path] = (
    Path(__file__).resolve().parent.parent.parent / "references" / "prompts"
)


class PromptLoadError(ValueError):
    """Falha ao extrair o bloco fenced canônico de um arquivo de prompt.

    Hereda ``ValueError`` (spec contracts.md) — caller pode capturar como
    ``ValueError`` em fluxos genéricos. Para arquivo ausente, ``load_template``
    levanta ``FileNotFoundError`` diretamente (não esta classe).
    """


# ---------------------------------------------------------------------------
# Fenced code-block extraction
# ---------------------------------------------------------------------------
#
# Padrão: ```[opt-language]\n<conteúdo>\n```
# - `(?:[^\n`]*)?` captura tag de linguagem opcional na linha de abertura (ex: ```python).
# - `re.DOTALL` faz `.` casar newline para o conteúdo multi-linha.
# - `*?` (non-greedy) garante que parar no primeiro fechamento ``` encontrado.
#
_FENCE_RE: Final[re.Pattern[str]] = re.compile(
    r"^```(?:[^\n`]*)?\n(.*?)\n```",
    re.DOTALL | re.MULTILINE,
)

# Para monologue.md: precisamos do bloco sob a H2 "User prompt" (segundo bloco fenced),
# já que o primeiro bloco é o "System prompt" (não usado por este módulo).
_USER_SECTION_RE: Final[re.Pattern[str]] = re.compile(
    r"^##\s+User prompt[^\n]*\n+(.*?)(?=^##\s|\Z)",
    re.DOTALL | re.MULTILINE,
)


def _extract_fenced_block(text: str, *, source: Path) -> str:
    """Encontra o primeiro bloco ```...``` no texto e retorna o conteúdo stripado."""
    m = _FENCE_RE.search(text)
    if not m:
        raise PromptLoadError(f"Nenhum bloco fenced ```...``` encontrado em {source}")
    return m.group(1).strip()


def _extract_monologue_user_block(text: str, *, source: Path) -> str:
    """Para monologue.md, prefere o bloco sob a seção H2 'User prompt'."""
    section_match = _USER_SECTION_RE.search(text)
    if section_match:
        section_text = section_match.group(1)
        block_match = _FENCE_RE.search(section_text)
        if block_match:
            return block_match.group(1).strip()
        # Seção encontrada mas sem bloco — cai pro fallback abaixo.
        logger.warning(
            "monologue.md: seção 'User prompt' sem bloco fenced — caindo no segundo bloco global"
        )
    # Fallback: pega o segundo bloco fenced global (System é o primeiro).
    blocks = _FENCE_RE.findall(text)
    if len(blocks) >= 2:
        return blocks[1].strip()
    if len(blocks) == 1:
        # Único bloco — provavelmente já é o user prompt.
        return blocks[0].strip()
    raise PromptLoadError(f"monologue.md sem blocos fenced extraíveis em {source}")


def load_template(name: PromptKind) -> str:
    """Re-lê um template do disco, bypassando o cache módulo-level.

    Útil para hot-edit durante desenvolvimento. Em produção, prefira as constantes
    `CHARACTER_TEMPLATE`, `BOARDS_TEMPLATE`, etc.

    Raises:
        PromptLoadError: arquivo ausente ou bloco fenced não localizado.
    """
    path = _PROMPTS_DIR / f"{name}.md"
    if not path.exists():
        # FileNotFoundError direto — spec separa "arquivo ausente" (IO) de
        # "bloco fenced ausente" (formato inválido = PromptLoadError/ValueError).
        raise FileNotFoundError(f"Template ausente: {path}")
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise PromptLoadError(f"Falha ao ler {path}: {exc}") from exc

    if name == "monologue":
        return _extract_monologue_user_block(text, source=path)
    return _extract_fenced_block(text, source=path)


# ---------------------------------------------------------------------------
# Module-level cached templates (carregados uma vez na import)
# ---------------------------------------------------------------------------
try:
    CHARACTER_TEMPLATE: Final[str] = load_template("character")
    BOARDS_TEMPLATE: Final[str] = load_template("boards")
    CLIPS_TEMPLATE: Final[str] = load_template("clips")
    MONOLOGUE_TEMPLATE: Final[str] = load_template("monologue")
except (PromptLoadError, FileNotFoundError):
    # Re-raise no import — pipeline não tem como rodar sem os 4 templates.
    logger.exception("Falha crítica ao carregar templates de prompt no import")
    raise


# ---------------------------------------------------------------------------
# Character defaults — REMOVIDOS (Wave B / briefing-driven).
# Toda a derivação de age/ethnicity/hair/outfit/setting/style_anchor agora
# nasce do `briefing.yaml` (Etapa 0) e é montada por
# `steps/character.py::_build_template_vars_from_briefing`. Caller é a única
# fonte de verdade — KeyError em build_character_prompt sinaliza bug do caller.
# ---------------------------------------------------------------------------


def _format_or_raise(template: str, template_vars: dict, *, ctx: str) -> str:
    """`.format(**vars)` com mensagem de erro contextual em KeyError."""
    try:
        return template.format(**template_vars)
    except KeyError as exc:
        missing = exc.args[0] if exc.args else "<unknown>"
        raise KeyError(
            f"{ctx}: placeholder ausente em template_vars: '{{{missing}}}'. "
            f"Variáveis fornecidas: {sorted(template_vars.keys())}"
        ) from exc
    except IndexError as exc:
        # Acontece se o template tiver placeholders posicionais inesperados.
        raise KeyError(f"{ctx}: erro de substituição posicional: {exc}") from exc


# Padrão snake_case `{name}` — extrai placeholders nomeados do template, ignorando
# blocos JSON/dict literais (que contêm `{` seguido de aspas/whitespace/etc).
_PLACEHOLDER_RE: Final[re.Pattern[str]] = re.compile(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}")


def _safe_substitute(template: str, template_vars: dict, *, ctx: str) -> str:
    """Substituição segura: troca apenas `{snake_case}` por valores em `template_vars`.

    Diferente de `.format()`, ignora chaves literais (`{`, `}`) usadas em blocos JSON
    de exemplo dentro do template. Útil para `monologue.md` que tem schema JSON inline.

    Raises:
        KeyError: placeholder `{name}` no template não tem valor correspondente.
    """
    missing: list[str] = []

    def repl(match: re.Match[str]) -> str:
        name = match.group(1)
        if name in template_vars:
            return str(template_vars[name])
        missing.append(name)
        return match.group(0)

    rendered = _PLACEHOLDER_RE.sub(repl, template)
    if missing:
        unique = sorted(set(missing))
        raise KeyError(
            f"{ctx}: placeholders sem valor: {unique}. "
            f"Variáveis fornecidas: {sorted(template_vars.keys())}"
        )
    return rendered


# ---------------------------------------------------------------------------
# Public builders
# ---------------------------------------------------------------------------
def build_character_prompt(template_vars: dict) -> str:
    """Renderiza `CHARACTER_TEMPLATE` interpolando placeholders (age, ethnicity, hair,
    outfit, setting, style_anchor).

    Wave B: SEM defaults internos. Caller (steps/character.py) é a única
    fonte de verdade — deriva todos os placeholders do `briefing.yaml`
    via `_build_template_vars_from_briefing`. Faltar uma chave aqui é bug
    upstream, não fallback aceitável.

    Raises:
        KeyError: qualquer placeholder do template ausente em `template_vars`.
    """
    return _format_or_raise(CHARACTER_TEMPLATE, template_vars, ctx="build_character_prompt")


def build_board_prompt(template_vars: dict) -> str:
    """Renderiza `BOARDS_TEMPLATE` (gpt-image-2/edit, 15-25 palavras).

    Required keys (de `references/prompts/boards.md`, template v2 curto):
    - `slot1_action_short`: frase de ação física derivada de
      `camera-table.yaml.arc_roles[arc_role].slot1.action`, simplificada
      (sujeito implícito, menção a `IMAGE2` quando produto presente).
    - `slot1_distance_natural`: forma legível da distância
      (ex: `TIGHT_CLOSE_UP` → `"Tight close-up"`).
    - `slot1_pov_natural`: forma legível do POV
      (ex: `SELFIE` → `"phone-selfie"`).

    Identidade, cenário, outfit e produto vêm 100% das refs (`character_url`,
    `product_url`) — NÃO há placeholders de identidade/setting no texto.

    NÃO anexa role labels — isso é responsabilidade de `boards.py::build_board_prompt`
    (wrapper de alto nível que chama esta função + `role_labels_text(refs)`).

    Raises:
        KeyError: qualquer placeholder obrigatório ausente.
    """
    return _format_or_raise(BOARDS_TEMPLATE, template_vars, ctx="build_board_prompt")


def build_clip_prompt(template_vars: dict) -> str:
    """Renderiza `CLIPS_TEMPLATE`. Required keys (de `references/prompts/clips.md`):
    `visual_action`, `character_action`, `dialogue_pt_br`, `tone`, `ambient_audio`.

    `dialogue_pt_br` é interpolado bruto entre aspas duplas já presentes no template.
    Validação de comprimento (≤25 palavras) é responsabilidade do caller (steps/monologue.py).

    Raises:
        KeyError: qualquer placeholder obrigatório ausente.
    """
    return _format_or_raise(CLIPS_TEMPLATE, template_vars, ctx="build_clip_prompt")


def build_monologue_user_prompt(template_vars: dict) -> str:
    """Renderiza a parte 'User prompt' de `MONOLOGUE_TEMPLATE`. Required keys
    (de `references/prompts/monologue.md`):
    `brief`, `target`, `product_name`, `product_benefit`, `N_boards`, `arc_roles`.

    O System prompt vive em texto livre dentro do .md e é carregado separadamente
    por `steps/monologue.py` — este builder cobre apenas a parte que precisa de
    substituição de variáveis.

    Raises:
        KeyError: qualquer placeholder obrigatório ausente.
    """
    return _safe_substitute(
        MONOLOGUE_TEMPLATE, template_vars, ctx="build_monologue_user_prompt"
    )


# ---------------------------------------------------------------------------
# Canonical alias (contracts.md)
# ---------------------------------------------------------------------------
_load_prompt_template = load_template


# ---------------------------------------------------------------------------
# System prompts (LLM-as-orchestrator — D5) — NOVA API pós-2026-05-19
# ---------------------------------------------------------------------------
PhaseKind = Literal["plan", "character", "visual"]
PHASES: Final[tuple[str, ...]] = ("plan", "character", "visual")

_PROMPTS_SYSTEM_DIR: Final[Path] = (
    Path(__file__).resolve().parent.parent.parent
    / "references" / "prompts" / "system"
)


def load_system_prompt(phase: str) -> str:
    """Carrega e concatena ``_core_voice.md`` + ``<phase>.md``.

    Lê os arquivos do disco a cada chamada (sem cache) — adequado para
    uso em contextos onde os placeholders ainda podem ser editados entre
    execuções durante o desenvolvimento.

    Args:
        phase: "plan" | "character" | "visual".

    Returns:
        String do system prompt completo pronto pra mandar ao Sonnet.
        Formato: conteúdo de ``_core_voice.md`` + separador ``---`` +
        conteúdo de ``<phase>.md``.

    Raises:
        PromptLoadError: phase fora do enum, ou arquivo ausente/ilegível.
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


__all__ = [
    "CHARACTER_TEMPLATE",
    "BOARDS_TEMPLATE",
    "CLIPS_TEMPLATE",
    "MONOLOGUE_TEMPLATE",
    "PromptLoadError",
    "PromptKind",
    "PhaseKind",
    "PHASES",
    "load_template",
    "load_system_prompt",
    "_load_prompt_template",
    "build_character_prompt",
    "build_board_prompt",
    "build_clip_prompt",
    "build_monologue_user_prompt",
]
