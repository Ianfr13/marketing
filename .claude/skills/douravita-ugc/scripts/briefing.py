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

    if violations:
        raise BriefingError("\n".join(violations))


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
    clip_mode = _get_path(briefing, "camera_strategy.clip_mode")
    if clip_mode != "cadenced":
        violations.append(
            f"[ABORT 0.4] briefing.camera_strategy.clip_mode={clip_mode!r} must be "
            f"'cadenced' (v1 only; 'simple' reserved v2)"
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
