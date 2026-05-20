"""briefing.py — Etapa 0 do pipeline UGC Douravita.

Carrega `briefing.yaml` (schema canônico em references/specs/briefing-schema.yaml)
e valida TODOS os campos antes do pipeline rodar. Zero default invisível.

Mensagens de abort seguem o formato `[ABORT 0.X] ...` definido em
references/specs/pipeline-flow.md §"Mensagens de abort canônicas".
Códigos são grepáveis — não mude o texto sem atualizar pipeline-flow.md.

API pública:
    BriefingError       — exceção de validação (mensagens [ABORT 0.X] grepáveis)
    load_briefing(path) — carrega YAML + valida + retorna dict (imagem absoluta)
    validate_briefing(briefing, briefing_path) — valida dict já carregado
"""

from __future__ import annotations

import logging
import re
import sys
from pathlib import Path
from typing import Any, List

import yaml

logger = logging.getLogger(__name__)


# --- Constantes do schema canônico -------------------------------------------

_REQUIRED_PATHS = (
    "briefing_version",
    "slug",
    "personagem.age",
    "personagem.ethnicity",
    "personagem.hair",
    "personagem.outfit",
    "personagem.distinctive_features",
    "personagem.vibe",
    "local.tipo",
    "local.paleta",
    "local.ancoras_visuais",
    "local.hora_do_dia",
    "produto.nome",
    "produto.formato",
    "produto.imagem",
    "video.duration_s",
    "video.brief",
    "video.language",
    "camera_strategy.clip_mode",
    "camera_strategy.band_coverage",
    "camera_strategy.prev_board_ref",
)

_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")  # pure kebab-case (no underscore)
_BAND_COVERAGE_ALLOWED = {"enforce", "warn", "off"}
_IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp"}
VALID_SEEDANCE_MODELS: tuple[str, ...] = ("standard", "fast")
# Decisão 13: enum oficial. 'continuous' é alias de 'cadenced' (legacy).
VALID_CLIP_MODES: tuple[str, ...] = ("cadenced", "continuous", "tracking_shot")
# Decisão 14: roles aceitos por boards_overrides[K].extra_refs[i].role.
VALID_REF_ROLES: tuple[str, ...] = ("object", "style", "environment")
# gpt-image-2/edit accepts 1-4 refs. Char + product = 2; extras = 2.
MAX_EXTRA_REFS_PER_BOARD: int = 2


# --- Helpers públicos v2 additive --------------------------------------------


def n_clips_for(duration_s: int) -> int:
    """Quantos clips/boards pra cobrir duration_s.

    Espelha `skill.py::calculate_pipeline`:
      n_boards = max(1, (duration + 4) // 8)

    Ex: 146s → max(1, 150//8) = 18. 30s → max(1, 34//8) = 4. 15s → max(1, 19//8) = 2.
    """
    return max(1, (int(duration_s) + 4) // 8)


def resolve_clip_mode(briefing: dict) -> str:
    """Normaliza clip_mode pro caminho de template canônico.

    'continuous' é alias de 'cadenced' (mesmo template v3.2 atual).
    Retorna 'cadenced' (legacy) ou 'tracking_shot' (novo). Use em todo
    step que selecionar template (clips.py, _prompts.py).
    """
    raw = briefing.get("camera_strategy", {}).get("clip_mode", "cadenced")
    return "cadenced" if raw == "continuous" else raw


def _legacy_local_as_dict(briefing: dict) -> dict:
    """Converte briefing.local (legacy single) pro shape de locais[i]."""
    local = briefing.get("local") or {}
    return {
        "slug": "default",
        "tipo": local.get("tipo", ""),
        "paleta": local.get("paleta", ""),
        "ancoras_visuais": local.get("ancoras_visuais", []),
        "hora_do_dia": local.get("hora_do_dia", ""),
        "boards": [],  # implícito: todos os boards
    }


def local_for_board(briefing: dict, board_idx: int) -> dict:
    """Retorna o local (dict) ao qual o board K pertence.

    Se `briefing.locais[]` presente, varre e retorna o local cujo `boards[]`
    contém K. Se ausente, retorna o `briefing.local` legacy com `slug="default"`.

    Raises:
        ValueError: K não encontrado em nenhum local (cobertura quebrada).
    """
    locais = briefing.get("locais")
    if not locais:
        return _legacy_local_as_dict(briefing)
    for local in locais:
        if not isinstance(local, dict):
            continue
        boards = local.get("boards") or []
        if board_idx in boards:
            return local
    raise ValueError(
        f"local_for_board: board {board_idx} não encontrado em nenhum "
        f"locais[].boards (verifique cobertura disjunta)"
    )


def is_transition_board(briefing: dict, board_idx: int) -> bool:
    """True se board K é último do local A E K+1 está em local B != A.

    Útil pra prompt do board: adicionar linha sobre transição visual em direção
    ao próximo ambiente. Legacy (sem locais[]) sempre retorna False.
    """
    locais = briefing.get("locais")
    if not locais:
        return False
    try:
        local_k = local_for_board(briefing, board_idx)
        local_next = local_for_board(briefing, board_idx + 1)
    except ValueError:
        return False
    return local_k.get("slug") != local_next.get("slug")


def next_local_for_board(briefing: dict, board_idx: int) -> dict | None:
    """Retorna o local de board K+1, ou None se K é o último ou legacy."""
    locais = briefing.get("locais")
    if not locais:
        return None
    try:
        return local_for_board(briefing, board_idx + 1)
    except ValueError:
        return None


class BriefingError(Exception):
    """Erro de validação de briefing. Mensagem segue formato [ABORT 0.X] ..."""


# --- Helpers internos --------------------------------------------------------


def _get_path(d: dict, dotted: str) -> Any:
    """Resolve 'a.b.c' em dict aninhado. Retorna sentinel `_MISSING` se faltar."""
    cur: Any = d
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return _MISSING
        cur = cur[part]
    return cur


_MISSING = object()


def _is_nonempty_str(v: Any) -> bool:
    return isinstance(v, str) and len(v.strip()) > 0


# --- API pública -------------------------------------------------------------


def load_briefing(path: Path, *, mock_mode: bool = False) -> dict:
    """Carrega briefing.yaml de `path`, valida schema completo e retorna dict.

    Resolve `produto.imagem` para path absoluto (relativo ao briefing.yaml).

    Args:
        path: caminho do `briefing.yaml`.
        mock_mode: quando True, pula o check 0.2 (`produto.imagem` existe em
            disco) — útil em MOCK_MODE para rodar smoke tests sem precisar
            de asset real no disco. Demais validações (schema, ranges,
            enums) continuam aplicadas.

    Raises:
        FileNotFoundError: briefing.yaml não existe.
        BriefingError: schema inválido — mensagem inclui código [ABORT 0.X].
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"briefing.yaml não encontrado em: {path}")

    logger.debug("load_briefing: lendo %s (mock_mode=%s)", path, mock_mode)
    with path.open("r", encoding="utf-8") as f:
        try:
            briefing = yaml.safe_load(f)
        except yaml.YAMLError as e:
            raise BriefingError(
                f"[ABORT 0.0] briefing YAML parse error em {path}: {e}"
            ) from e

    if not isinstance(briefing, dict):
        raise BriefingError(
            f"[ABORT 0.0] briefing YAML inválido em {path}: esperado mapping no topo, "
            f"recebido {type(briefing).__name__}"
        )

    validate_briefing(briefing, path, mock_mode=mock_mode)

    # Resolver produto.imagem para path absoluto (depois da validação OK).
    raw_img = briefing["produto"]["imagem"]
    briefing["produto"]["imagem"] = (path.parent / raw_img).resolve()
    logger.debug("load_briefing: produto.imagem resolvido para %s",
                 briefing["produto"]["imagem"])

    # Resolver boards_overrides[K].extra_refs[i].path → absoluto (Decisão 14)
    overrides = briefing.get("boards_overrides")
    if isinstance(overrides, dict):
        for ov in overrides.values():
            if not isinstance(ov, dict):
                continue
            for ref in ov.get("extra_refs") or []:
                if isinstance(ref, dict) and "path" in ref:
                    raw_p = ref["path"]
                    ref["path"] = str((path.parent / raw_p).resolve())

    return briefing


def _validate_v2_optional_fields(briefing: dict) -> None:
    """Valida campos opcionais v2. Cada um aceita None/ausente.

    Raises:
        BriefingError: campo presente mas com tipo/estrutura inválida.
    """
    violations: List[str] = []

    # persona_descricao: string se presente
    pd = briefing.get("persona_descricao")
    if pd is not None and not isinstance(pd, str):
        violations.append(
            f"[ABORT 0.8] persona_descricao deve ser string, got {type(pd).__name__}"
        )

    # angulo_emocional: string se presente
    ae = briefing.get("angulo_emocional")
    if ae is not None and not isinstance(ae, str):
        violations.append(
            f"[ABORT 0.8] angulo_emocional deve ser string, got {type(ae).__name__}"
        )

    # historia_real: string se presente
    hr = briefing.get("historia_real")
    if hr is not None and not isinstance(hr, str):
        violations.append(
            f"[ABORT 0.8] historia_real deve ser string, got {type(hr).__name__}"
        )

    # objecoes: lista de strings
    objs = briefing.get("objecoes")
    if objs is not None:
        if not isinstance(objs, list) or not all(isinstance(x, str) for x in objs):
            violations.append(
                "[ABORT 0.8] objecoes deve ser lista de strings"
            )

    # voz_notes: lista de strings
    vn = briefing.get("voz_notes")
    if vn is not None:
        if not isinstance(vn, list) or not all(isinstance(x, str) for x in vn):
            violations.append(
                "[ABORT 0.8] voz_notes deve ser lista de strings"
            )

    # produto.diferenciais: lista de strings
    produto = briefing.get("produto")
    if isinstance(produto, dict):
        diffs = produto.get("diferenciais")
        if diffs is not None:
            if not isinstance(diffs, list) or not all(isinstance(x, str) for x in diffs):
                violations.append(
                    "[ABORT 0.8] produto.diferenciais deve ser lista de strings"
                )

    # cenas_chave: lista de dicts com momento/antes/depois
    cenas = briefing.get("cenas_chave")
    if cenas is not None:
        if not isinstance(cenas, list):
            violations.append(
                "[ABORT 0.8] cenas_chave deve ser lista de objetos"
            )
        else:
            for i, cena in enumerate(cenas):
                if not isinstance(cena, dict):
                    violations.append(
                        f"[ABORT 0.8] cenas_chave[{i}] não é dict"
                    )
                else:
                    for required in ("momento", "antes", "depois"):
                        if required not in cena or not isinstance(cena[required], str):
                            violations.append(
                                f"[ABORT 0.8] cenas_chave[{i}].{required} ausente ou não-string"
                            )

    # camera_strategy.seedance_model: enum (default "standard" se ausente)
    cs = briefing.get("camera_strategy", {})
    sm = cs.get("seedance_model", "standard") if isinstance(cs, dict) else "standard"
    if sm not in VALID_SEEDANCE_MODELS:
        violations.append(
            f"[ABORT 0.8] camera_strategy.seedance_model={sm!r} inválido. "
            f"Esperado um de: {VALID_SEEDANCE_MODELS}"
        )

    # camera_strategy.clip_mode: enum {cadenced, continuous, tracking_shot}
    # (Decisão 13 — 'continuous' é alias de 'cadenced', mesmo template v3.2)
    cm = cs.get("clip_mode") if isinstance(cs, dict) else None
    if isinstance(cm, str) and cm not in VALID_CLIP_MODES:
        violations.append(
            f"[ABORT 0.4] camera_strategy.clip_mode={cm!r} inválido. "
            f"Esperado um de: {VALID_CLIP_MODES}"
        )

    # locais[] (opcional, Decisão 12) — additive: se ausente, usa local single
    _validate_locais_optional(briefing, violations)

    # boards_overrides{K} (opcional, Decisão 14) — extras refs por board
    _validate_boards_overrides_optional(briefing, violations)

    if violations:
        raise BriefingError("\n".join(violations))


def _validate_locais_optional(briefing: dict, violations: List[str]) -> None:
    """Valida `locais[]` quando presente. Aceita ausência (legacy single local).

    Regras (Decisão 12):
    - Lista não-vazia de N locais.
    - Cada local: slug (kebab), tipo, paleta, ancoras_visuais (lista 3-5 strings),
      hora_do_dia, boards (lista de ints).
    - Cobertura: união dos boards == {1..N_clips}, sem overlap (disjunto).
    """
    locais = briefing.get("locais")
    if locais is None:
        return  # legacy path — `local` single já validado em validate_briefing

    if not isinstance(locais, list) or len(locais) == 0:
        violations.append(
            f"[ABORT 0.12] locais inválido: esperado lista não-vazia, "
            f"recebido {type(locais).__name__}"
        )
        return

    duration_s = _get_path(briefing, "video.duration_s")
    if not isinstance(duration_s, int):
        # video.duration_s já é validado em validate_briefing; aqui apenas guarda.
        return
    n_clips = n_clips_for(duration_s)

    all_boards: list[int] = []
    for i, local in enumerate(locais):
        if not isinstance(local, dict):
            violations.append(f"[ABORT 0.12] locais[{i}] não é dict")
            continue
        # campos obrigatórios per local
        for field in ("slug", "tipo", "paleta", "hora_do_dia"):
            v = local.get(field)
            if not _is_nonempty_str(v):
                violations.append(
                    f"[ABORT 0.12] locais[{i}].{field} inválido: "
                    f"esperado string não-vazia, recebido {v!r}"
                )
        slug = local.get("slug")
        if isinstance(slug, str) and not _SLUG_RE.match(slug):
            violations.append(
                f"[ABORT 0.12] locais[{i}].slug={slug!r} não é kebab-case"
            )
        # ancoras_visuais: lista 3-5 strings
        anc = local.get("ancoras_visuais")
        if not isinstance(anc, list) or not (3 <= len(anc) <= 5):
            violations.append(
                f"[ABORT 0.12] locais[{i}].ancoras_visuais inválido: "
                f"esperado lista 3..5 strings, recebido {anc!r}"
            )
        elif not all(_is_nonempty_str(x) for x in anc):
            violations.append(
                f"[ABORT 0.12] locais[{i}].ancoras_visuais: todos os itens devem ser strings não-vazias"
            )
        # boards: lista de ints em [1..n_clips]
        boards = local.get("boards")
        if not isinstance(boards, list) or len(boards) == 0:
            violations.append(
                f"[ABORT 0.13] locais[{i}].boards inválido: esperado lista não-vazia de ints"
            )
            continue
        for b in boards:
            if not isinstance(b, int) or isinstance(b, bool) or not (1 <= b <= n_clips):
                violations.append(
                    f"[ABORT 0.13] locais[{i}].boards: valor {b!r} fora de [1, {n_clips}]"
                )
            else:
                all_boards.append(b)

    # cobertura disjunta + completa
    if all_boards:
        seen: set[int] = set()
        duplicates: list[int] = []
        for b in all_boards:
            if b in seen:
                duplicates.append(b)
            seen.add(b)
        if duplicates:
            violations.append(
                f"[ABORT 0.13] locais: boards {sorted(set(duplicates))} aparecem em mais "
                f"de um local (overlap proibido)"
            )
        expected = set(range(1, n_clips + 1))
        missing = sorted(expected - seen)
        if missing:
            violations.append(
                f"[ABORT 0.13] locais: cobertura incompleta — boards {missing} "
                f"não estão em nenhum local (esperado 1..{n_clips})"
            )


def _validate_boards_overrides_optional(briefing: dict, violations: List[str]) -> None:
    """Valida `boards_overrides{K}` quando presente. Aceita ausência.

    Regras (Decisão 14):
    - Dict com chaves int (K em [1..N]) ou string-int ("1", "2"...).
    - Cada override pode ter `extra_refs[]` (cap MAX_EXTRA_REFS_PER_BOARD=2).
    - Cada extra_ref: `path` (str), `role` ∈ VALID_REF_ROLES, `name` (slug).
    """
    overrides = briefing.get("boards_overrides")
    if overrides is None:
        return

    if not isinstance(overrides, dict):
        violations.append(
            f"[ABORT 0.15] boards_overrides inválido: esperado dict, "
            f"recebido {type(overrides).__name__}"
        )
        return

    duration_s = _get_path(briefing, "video.duration_s")
    n_clips = n_clips_for(duration_s) if isinstance(duration_s, int) else 99

    for key, override in overrides.items():
        # normalize chave (aceita int ou string-int)
        try:
            k = int(key)
        except (TypeError, ValueError):
            violations.append(
                f"[ABORT 0.15] boards_overrides chave {key!r} inválida (esperado int)"
            )
            continue
        if not (1 <= k <= n_clips):
            violations.append(
                f"[ABORT 0.15] boards_overrides[{k}] fora de [1, {n_clips}]"
            )
            continue
        if not isinstance(override, dict):
            violations.append(
                f"[ABORT 0.15] boards_overrides[{k}] não é dict"
            )
            continue

        extras = override.get("extra_refs")
        if extras is None:
            continue
        if not isinstance(extras, list):
            violations.append(
                f"[ABORT 0.15] boards_overrides[{k}].extra_refs deve ser lista"
            )
            continue
        if len(extras) > MAX_EXTRA_REFS_PER_BOARD:
            violations.append(
                f"[ABORT 0.15] boards_overrides[{k}].extra_refs: "
                f"{len(extras)} excede cap {MAX_EXTRA_REFS_PER_BOARD}"
            )
        for j, ref in enumerate(extras):
            if not isinstance(ref, dict):
                violations.append(
                    f"[ABORT 0.16] boards_overrides[{k}].extra_refs[{j}] não é dict"
                )
                continue
            path_v = ref.get("path")
            role_v = ref.get("role")
            name_v = ref.get("name")
            if not _is_nonempty_str(path_v):
                violations.append(
                    f"[ABORT 0.16] boards_overrides[{k}].extra_refs[{j}].path inválido"
                )
            if role_v not in VALID_REF_ROLES:
                violations.append(
                    f"[ABORT 0.16] boards_overrides[{k}].extra_refs[{j}].role={role_v!r} "
                    f"inválido. Esperado um de: {VALID_REF_ROLES}"
                )
            if not _is_nonempty_str(name_v) or not _SLUG_RE.match(name_v):
                violations.append(
                    f"[ABORT 0.16] boards_overrides[{k}].extra_refs[{j}].name={name_v!r} "
                    f"inválido (esperado kebab-case)"
                )


def validate_briefing(
    briefing: dict,
    briefing_path: "Path | None" = None,
    *,
    mock_mode: bool = False,
) -> None:
    """Valida dict carregado contra o schema canônico.

    Aplica todas as validation rules. Acumula TODAS as violations e levanta
    uma única BriefingError com a lista completa (não para no primeiro erro).

    Args:
        briefing: dict carregado do YAML.
        briefing_path: path de origem (usado para resolver paths relativos).
            Pode ser None em testes (pula check de existência em disco).
        mock_mode: quando True, pula check 0.2 (`produto.imagem` em disco).
            Schema e ranges continuam validados.

    Raises:
        BriefingError: qualquer regra violada.
    """
    violations: List[str] = []

    # --- (a) Presença de campos obrigatórios --------------------------------
    # NOTA: NÃO abortamos cedo se faltar campo. Acumulamos a violation de
    # presença e seguimos validando o que existe — `_get_path` retorna
    # `_MISSING` para paths ausentes e os helpers `_is_nonempty_str` /
    # checks de tipo abaixo já lidam com isso sem levantar KeyError.
    missing = [p for p in _REQUIRED_PATHS if _get_path(briefing, p) is _MISSING]
    if missing:
        violations.append(
            f"[ABORT 0.1] briefing schema invalid: missing required fields: "
            f"{', '.join(missing)}"
        )
    logger.debug("validate_briefing: presença check feito (missing=%d)", len(missing))

    # --- briefing_version ---------------------------------------------------
    bv = briefing.get("briefing_version")
    if bv not in (1, 2):
        violations.append(
            f"[ABORT 0.1] briefing_version inválido: esperado 1 ou 2, recebido {bv!r}"
        )

    # --- slug ---------------------------------------------------------------
    slug = briefing.get("slug")
    if not isinstance(slug, str) or not _SLUG_RE.match(slug) or not (3 <= len(slug) <= 60):
        violations.append(
            f"[ABORT 0.1] slug inválido: esperado kebab-case strict "
            f"(^[a-z0-9][a-z0-9-]*$, 3..60 chars, sem underscore), recebido {slug!r}"
        )

    # --- (b) Tipos básicos das strings obrigatórias -------------------------
    str_fields = (
        "personagem.ethnicity", "personagem.hair", "personagem.outfit",
        "personagem.distinctive_features", "personagem.vibe",
        "local.tipo", "local.paleta", "local.hora_do_dia",
        "produto.nome", "produto.formato", "produto.imagem",
        "video.brief", "video.language",
        "camera_strategy.clip_mode", "camera_strategy.band_coverage",
        "camera_strategy.prev_board_ref",
    )
    for fp in str_fields:
        v = _get_path(briefing, fp)
        if not _is_nonempty_str(v):
            violations.append(
                f"[ABORT 0.1] {fp} inválido: esperado string não-vazia, "
                f"recebido {v!r}"
            )
    logger.debug("validate_briefing: tipos OK")

    # --- (c) Ranges / enums -------------------------------------------------
    age = _get_path(briefing, "personagem.age")
    if not isinstance(age, int) or isinstance(age, bool) or not (18 <= age <= 99):
        violations.append(
            f"[ABORT 0.3] personagem.age={age!r} fora do range [18, 99]"
        )

    dur = _get_path(briefing, "video.duration_s")
    if not isinstance(dur, int) or isinstance(dur, bool) or not (8 <= dur <= 220):
        violations.append(
            f"[ABORT 0.3b] video.duration_s={dur!r} fora do range [8, 220]"
        )

    # ancoras_visuais: lista 3..5 strings (5..100 chars)
    anc = _get_path(briefing, "local.ancoras_visuais")
    if not isinstance(anc, list) or not (3 <= len(anc) <= 5):
        violations.append(
            f"[ABORT 0.1] local.ancoras_visuais inválido: esperado lista de 3..5 "
            f"strings, recebido {anc!r}"
        )
    else:
        for i, item in enumerate(anc):
            if not _is_nonempty_str(item) or not (5 <= len(item) <= 100):
                violations.append(
                    f"[ABORT 0.1] local.ancoras_visuais[{i}] inválido: "
                    f"esperado string 5..100 chars, recebido {item!r}"
                )

    # language
    lang = _get_path(briefing, "video.language")
    if lang != "pt-BR":
        violations.append(
            f"[ABORT 0.1] video.language={lang!r} inválido: 'pt-BR' é o único "
            f"valor suportado v1"
        )

    # camera_strategy enums
    # clip_mode aceita enum {cadenced, continuous, tracking_shot} via
    # _validate_v2_optional_fields. Validação detalhada lá; aqui apenas
    # confirmamos presença + string.
    clip_mode = _get_path(briefing, "camera_strategy.clip_mode")
    if not _is_nonempty_str(clip_mode):
        violations.append(
            f"[ABORT 0.4] briefing.camera_strategy.clip_mode={clip_mode!r} "
            f"inválido: esperado string não-vazia"
        )

    band_cov = _get_path(briefing, "camera_strategy.band_coverage")
    if band_cov not in _BAND_COVERAGE_ALLOWED:
        violations.append(
            f"[ABORT 0.5] briefing.camera_strategy.band_coverage={band_cov!r} "
            f"not in {{enforce, warn, off}}"
        )

    prev_ref = _get_path(briefing, "camera_strategy.prev_board_ref")
    if prev_ref != "off":
        violations.append(
            f"[ABORT 0.6] briefing.camera_strategy.prev_board_ref={prev_ref!r} must be "
            f"'off' (v1 only; 'on' reserved v2)"
        )
    logger.debug("validate_briefing: ranges/enums OK")

    # --- (d) produto.imagem existe no disco ---------------------------------
    # mock_mode ou briefing_path=None pulam o check de existência em disco
    # (asset não precisa existir em smoke tests / unit tests sem path real).
    # Extensão ainda é verificada quando briefing_path está disponível.
    raw_img = _get_path(briefing, "produto.imagem")
    if _is_nonempty_str(raw_img) and briefing_path is not None:
        resolved = (Path(briefing_path).parent / raw_img).resolve()
        if not mock_mode and not resolved.is_file():
            violations.append(
                f"[ABORT 0.2] briefing.produto.imagem={raw_img!r} not found "
                f"(looked at: {resolved})"
            )
        elif resolved.suffix.lower() not in _IMAGE_EXTS:
            violations.append(
                f"[ABORT 0.2] produto.imagem={raw_img!r} extensão inválida: "
                f"esperado uma de {sorted(_IMAGE_EXTS)}, recebido {resolved.suffix!r}"
            )
    logger.debug("validate_briefing: produto.imagem disk-check OK (mock_mode=%s)", mock_mode)

    if violations:
        raise BriefingError("\n".join(violations))

    # --- (e) Campos opcionais v2 (aceita v1 e v2 igualmente) ----------------
    _validate_v2_optional_fields(briefing)


# --- CLI de smoke-test -------------------------------------------------------


def _main(argv: List[str]) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    if len(argv) != 2:
        print("usage: python -m scripts.briefing <briefing.yaml>", file=sys.stderr)
        return 2
    path = Path(argv[1])
    try:
        b = load_briefing(path)
    except FileNotFoundError as e:
        print(f"FileNotFoundError: {e}", file=sys.stderr)
        return 1
    except BriefingError as e:
        print(str(e), file=sys.stderr)
        return 1
    print("OK")
    print(f"  slug={b['slug']}  duration_s={b['video']['duration_s']}  "
          f"imagem={b['produto']['imagem']}")
    return 0


if __name__ == "__main__":
    sys.exit(_main(sys.argv))
