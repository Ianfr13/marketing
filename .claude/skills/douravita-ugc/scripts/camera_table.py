"""camera_table.py — loader + API tipada para `references/specs/camera-table.yaml`.

Substitui `_ARC_ROLE_TABLE` hardcoded em `scripts/steps/boards.py:91-146` pela
fonte canônica YAML (camera-table v2). Expõe:

- `load_camera_table()` — cacheado module-level, raise no import se inválido.
- `get_slot(arc_role, slot_n)` — dict com 5 campos por slot.
- `get_camera_motion(pov)` / `get_camera_motion_for_slot(slot)` — string literal
  derivada deterministicamente de POV (SELFIE/TRIPOD).
- `get_band(distance)` — mapeia distância canônica → TIGHT|MID|WIDE.
- `validate_band_coverage(arc_roles, mode)` — Etapa 5 do pipeline; respeita
  modos `enforce` / `warn` / `off` definidos em
  `briefing.camera_strategy.band_coverage`.

Refs:
- references/specs/camera-table.yaml (v2)
- references/specs/pipeline-flow.md §5 (Band coverage check)
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any, Literal

import yaml

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Tipos canônicos
# ---------------------------------------------------------------------------

POV = Literal["SELFIE", "TRIPOD"]
Distance = Literal[
    "MACRO",
    "TIGHT_CLOSE_UP",
    "MEDIUM_CLOSE_UP",
    "MEDIUM",
    "MEDIUM_WIDE",
    "THREE_QUARTER",
    "FULL_BODY_WIDE",
]
Band = Literal["TIGHT", "MID", "WIDE"]
Mode = Literal["enforce", "warn", "off"]

# ---------------------------------------------------------------------------
# Constantes canônicas (espelham o `vocabulary` do YAML — usadas como
# expectativa durante a validação do load).
# ---------------------------------------------------------------------------

ARC_ROLE_NAMES: list[str] = [
    "FULL_ARC",
    "HOOK",
    "HOOK+SETUP",
    "SETUP",
    "MAIN",
    "REVEAL",
    "APPLY",
    "APPLY+CLOSER",
    "CLOSER",
]

POV_VALUES: tuple[str, ...] = ("SELFIE", "TRIPOD")

DISTANCES: tuple[str, ...] = (
    "MACRO",
    "TIGHT_CLOSE_UP",
    "MEDIUM_CLOSE_UP",
    "MEDIUM",
    "MEDIUM_WIDE",
    "THREE_QUARTER",
    "FULL_BODY_WIDE",
)

BANDS: dict[str, list[str]] = {
    "TIGHT": ["MACRO", "TIGHT_CLOSE_UP"],
    "MID": ["MEDIUM_CLOSE_UP", "MEDIUM"],
    "WIDE": ["MEDIUM_WIDE", "THREE_QUARTER", "FULL_BODY_WIDE"],
}

_SLOT_FIELDS: tuple[str, ...] = (
    "pov",
    "distance",
    "action",
    "hand_allocation",
    "emotional_beat",
)

_DISTANCE_TO_BAND: dict[str, str] = {
    dist: band for band, dists in BANDS.items() for dist in dists
}


# ---------------------------------------------------------------------------
# Exceções
# ---------------------------------------------------------------------------


class CameraTableError(Exception):
    """Erro carregando ou consultando camera-table.yaml."""


class BandCoverageError(Exception):
    """Validação band_coverage=enforce falhou. Mensagem segue [ABORT 5.X]."""


# ---------------------------------------------------------------------------
# Loader (cache module-level)
# ---------------------------------------------------------------------------

_DEFAULT_PATH: Path = (
    Path(__file__).resolve().parent.parent
    / "references"
    / "specs"
    / "camera-table.yaml"
)

_TABLE_CACHE: dict[str, Any] | None = None


def _validate_table(table: dict[str, Any]) -> None:
    """Valida schema mínimo do camera-table.yaml. Raises CameraTableError."""
    if not isinstance(table, dict):
        raise CameraTableError("camera-table.yaml: root não é mapping")

    if table.get("camera_table_version") != 3:
        raise CameraTableError(
            f"camera-table.yaml: versão esperada 3, obtida "
            f"{table.get('camera_table_version')!r}"
        )

    # camera_motion_by_pov
    motion_map = table.get("camera_motion_by_pov")
    if not isinstance(motion_map, dict):
        raise CameraTableError(
            "camera-table.yaml: `camera_motion_by_pov` ausente ou não-mapping"
        )
    for pov in POV_VALUES:
        if pov not in motion_map or not isinstance(motion_map[pov], str):
            raise CameraTableError(
                f"camera-table.yaml: camera_motion_by_pov.{pov} ausente ou não-string"
            )

    # vocabulary (sanity check — deve casar com as constantes do módulo)
    vocab = table.get("vocabulary")
    if not isinstance(vocab, dict):
        raise CameraTableError("camera-table.yaml: `vocabulary` ausente")
    if list(vocab.get("povs", [])) != list(POV_VALUES):
        raise CameraTableError(
            f"camera-table.yaml: vocabulary.povs divergente: {vocab.get('povs')!r}"
        )
    if list(vocab.get("distances", [])) != list(DISTANCES):
        raise CameraTableError(
            f"camera-table.yaml: vocabulary.distances divergente: "
            f"{vocab.get('distances')!r}"
        )
    yaml_bands = vocab.get("bands", {})
    for band, dists in BANDS.items():
        if list(yaml_bands.get(band, [])) != dists:
            raise CameraTableError(
                f"camera-table.yaml: vocabulary.bands.{band} divergente: "
                f"{yaml_bands.get(band)!r}"
            )

    # arc_roles
    arc_roles = table.get("arc_roles")
    if not isinstance(arc_roles, dict):
        raise CameraTableError("camera-table.yaml: `arc_roles` ausente")
    missing = [name for name in ARC_ROLE_NAMES if name not in arc_roles]
    if missing:
        raise CameraTableError(
            f"camera-table.yaml: arc_roles ausentes: {missing!r}"
        )
    extra = [name for name in arc_roles if name not in ARC_ROLE_NAMES]
    if extra:
        raise CameraTableError(
            f"camera-table.yaml: arc_roles desconhecidos (não canônicos): {extra!r}"
        )

    for name in ARC_ROLE_NAMES:
        entry = arc_roles[name]
        if not isinstance(entry, dict):
            raise CameraTableError(
                f"camera-table.yaml: arc_roles.{name} não é mapping"
            )
        for slot_n in (1, 2):
            key = f"slot{slot_n}"
            slot = entry.get(key)
            if not isinstance(slot, dict):
                raise CameraTableError(
                    f"camera-table.yaml: arc_roles.{name}.{key} ausente ou não-mapping"
                )
            for field in _SLOT_FIELDS:
                val = slot.get(field)
                if not isinstance(val, str) or not val.strip():
                    raise CameraTableError(
                        f"camera-table.yaml: arc_roles.{name}.{key}.{field} "
                        f"ausente/inválido"
                    )
            if slot["pov"] not in POV_VALUES:
                raise CameraTableError(
                    f"camera-table.yaml: arc_roles.{name}.{key}.pov "
                    f"não-canônico: {slot['pov']!r}"
                )
            if slot["distance"] not in DISTANCES:
                raise CameraTableError(
                    f"camera-table.yaml: arc_roles.{name}.{key}.distance "
                    f"não-canônica: {slot['distance']!r}"
                )


def load_camera_table(path: Path | None = None) -> dict[str, Any]:
    """Carrega e valida camera-table.yaml. Cacheado module-level.

    Args:
        path: override opcional. Default = `references/specs/camera-table.yaml`
              relativo ao skill root.

    Raises:
        CameraTableError: arquivo ausente, YAML inválido, ou schema fora do v2.
    """
    global _TABLE_CACHE
    if path is None and _TABLE_CACHE is not None:
        return _TABLE_CACHE

    target = path if path is not None else _DEFAULT_PATH
    if not target.exists():
        raise CameraTableError(f"camera-table.yaml não encontrado em {target!s}")
    try:
        with target.open("r", encoding="utf-8") as fh:
            data = yaml.safe_load(fh)
    except yaml.YAMLError as exc:
        raise CameraTableError(f"camera-table.yaml: YAML inválido — {exc}") from exc

    _validate_table(data)

    if path is None:
        _TABLE_CACHE = data
    return data


# Carrega+valida no import — falhas explodem cedo (princípio "zero default
# invisível" do pipeline-flow.md). Erros são re-emitidos como CameraTableError.
_TABLE_CACHE = load_camera_table()


# ---------------------------------------------------------------------------
# API pública
# ---------------------------------------------------------------------------


def get_slot(arc_role: str, slot_n: int) -> dict[str, str]:
    """Retorna dict com pov/distance/action/hand_allocation/emotional_beat
    para `arc_role` × slot ∈ {1, 2, 3}.

    Raises:
        CameraTableError: arc_role desconhecido ou slot fora de [1,2,3].
    """
    table = load_camera_table()
    if arc_role not in table["arc_roles"]:
        raise CameraTableError(
            f"arc_role desconhecido: {arc_role!r}. "
            f"Canônicos: {ARC_ROLE_NAMES!r}"
        )
    if slot_n not in (1, 2):
        raise CameraTableError(
            f"slot_n inválido: {slot_n!r}. Deve ser 1 ou 2 (v3, 2026-05-19)."
        )
    slot = table["arc_roles"][arc_role][f"slot{slot_n}"]
    # cópia rasa para evitar mutação acidental do cache
    return {field: slot[field] for field in _SLOT_FIELDS}


def get_camera_motion(pov: str) -> str:
    """Retorna string literal de motion para um POV (SELFIE/TRIPOD).

    Raises:
        CameraTableError: POV não-canônico.
    """
    if pov not in POV_VALUES:
        raise CameraTableError(
            f"POV não-canônico: {pov!r}. Esperado um de {POV_VALUES!r}"
        )
    table = load_camera_table()
    return table["camera_motion_by_pov"][pov]


def get_camera_motion_for_slot(slot: dict[str, Any]) -> str:
    """Helper: aplica `get_camera_motion(slot['pov'])`."""
    if "pov" not in slot:
        raise CameraTableError(
            f"slot sem campo 'pov': {slot!r}"
        )
    return get_camera_motion(slot["pov"])


def get_band(distance: str) -> str:
    """Mapeia distância canônica → band (TIGHT/MID/WIDE).

    Raises:
        CameraTableError: distância não-canônica.
    """
    band = _DISTANCE_TO_BAND.get(distance)
    if band is None:
        raise CameraTableError(
            f"distance não-canônica: {distance!r}. Esperado um de {DISTANCES!r}"
        )
    return band


def get_arc_role_names() -> list[str]:
    """Retorna cópia da lista canônica dos 9 arc_role names."""
    return list(ARC_ROLE_NAMES)


def validate_band_coverage(
    arc_roles: list[str],
    mode: str,
) -> dict[str, Any]:
    """Etapa 5 do pipeline — band coverage check.

    Regra v3 (2026-05-19): em sequência de N >= 2 boards, a distribuição de
    bands AGREGADA (slot1 + slot2 de cada arc_role) DEVE cobrir pelo menos
    1 TIGHT + 1 MID + 1 WIDE. A regra é sobre o VÍDEO COMPLETO (N*2 cuts),
    não só os keyframes. (v2 agregava sobre N*3 cuts.)

    Args:
        arc_roles: lista de arc_role names (output de assign_arc_roles).
        mode: 'enforce' | 'warn' | 'off'.

    Returns:
        {
          "distribution": {"TIGHT": N1, "MID": N2, "WIDE": N3},  # agregado N*3
          "missing_bands": [...],
          "ok": bool,
        }

    Raises:
        CameraTableError: arc_role desconhecido ou mode inválido.
        BandCoverageError: mode='enforce' e cobertura incompleta com N >= 2.
    """
    if mode not in ("enforce", "warn", "off"):
        raise CameraTableError(
            f"mode inválido: {mode!r}. Esperado 'enforce' | 'warn' | 'off'."
        )

    # Agregado de TODOS os slots (1, 2) de cada arc_role na sequência (v3).
    distribution: dict[str, int] = {"TIGHT": 0, "MID": 0, "WIDE": 0}
    for role in arc_roles:
        for slot_n in (1, 2):
            slot = get_slot(role, slot_n)  # raises se desconhecido
            band = get_band(slot["distance"])
            distribution[band] += 1

    missing_bands = [b for b, c in distribution.items() if c == 0]

    # N=1: vídeo curto (~8s, FULL_ARC) — regra não aplica.
    # FULL_ARC sozinho cobre TIGHT+WIDE (sem MID); ok por design.
    if len(arc_roles) < 2:
        return {
            "distribution": distribution,
            "missing_bands": missing_bands,
            "ok": True,
        }

    if mode == "off":
        return {
            "distribution": distribution,
            "missing_bands": missing_bands,
            "ok": True,
        }

    coverage_ok = not missing_bands

    if coverage_ok:
        return {
            "distribution": distribution,
            "missing_bands": [],
            "ok": True,
        }

    if mode == "enforce":
        raise BandCoverageError(
            f"[ABORT 5.1] band_coverage=enforce: sequência [{', '.join(arc_roles)}] "
            f"tem distribuição agregada de bands {distribution} (slot1+slot2 "
            f"de cada arc_role) — falta cobertura de {missing_bands}. Ajustar "
            f"assign_arc_roles, trocar para band_coverage=warn, ou ajustar "
            f"cadência em camera-table.yaml."
        )

    # mode == 'warn'
    logger.warning(
        "[WARN 5.1] band_coverage=warn: sequência [%s] tem distribuição "
        "%s — falta cobertura de %s. Seguindo mesmo assim.",
        ", ".join(arc_roles),
        distribution,
        missing_bands,
    )
    return {
        "distribution": distribution,
        "missing_bands": missing_bands,
        "ok": False,
    }


# ---------------------------------------------------------------------------
# Script block — quick smoke + diagnóstico do table.
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import sys

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s %(name)s: %(message)s",
    )

    try:
        tbl = load_camera_table()
    except CameraTableError as exc:
        print(f"FATAL: {exc}", file=sys.stderr)
        sys.exit(1)

    print(f"camera-table.yaml v{tbl.get('camera_table_version')} carregada OK")
    print(f"arc_roles canônicos ({len(ARC_ROLE_NAMES)}):")
    for name in ARC_ROLE_NAMES:
        slots = []
        for n in (1, 2):
            s = get_slot(name, n)
            slots.append(f"s{n}={s['pov']}/{s['distance']}({get_band(s['distance'])})")
        print(f"  {name:<14s}  {' | '.join(slots)}")

    print("\ncamera_motion_by_pov:")
    for pov in POV_VALUES:
        motion = get_camera_motion(pov)
        print(f"  {pov:<7s} → {motion[:80]}{'...' if len(motion) > 80 else ''}")

    print("\nband_coverage smoke tests:")

    def _run(label: str, roles: list[str], mode: str) -> None:
        try:
            result = validate_band_coverage(roles, mode)
            print(
                f"  [{label}] roles={roles} mode={mode!r} → "
                f"ok={result['ok']} dist={result['distribution']} "
                f"missing={result['missing_bands']}"
            )
        except BandCoverageError as exc:
            print(f"  [{label}] roles={roles} mode={mode!r} → ABORTED: {exc}")
        except CameraTableError as exc:
            print(f"  [{label}] roles={roles} mode={mode!r} → ERROR: {exc}")

    _run("N=1 single", ["FULL_ARC"], "enforce")
    _run("N=3 H/M/C enforce", ["HOOK", "MAIN", "CLOSER"], "enforce")
    _run("N=4 H/M/M/M warn", ["HOOK", "MAIN", "MAIN", "MAIN"], "warn")
    _run("N=4 H/M/M/M enforce", ["HOOK", "MAIN", "MAIN", "MAIN"], "enforce")
    _run("N=3 H/M/M off", ["HOOK", "MAIN", "MAIN"], "off")

    sys.exit(0)
