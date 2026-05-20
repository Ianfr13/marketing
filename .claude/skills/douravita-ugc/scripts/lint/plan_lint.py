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
_MAX_WORDS: int = 24
_WPS_MIN: float = 1.3
_WPS_MAX: float = 2.8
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

    # Check 1: Schema defense-in-depth — top-level required fields
    if not isinstance(plan, dict):
        return False, ["plan não é dict"]
    for required in ("n_clips", "rationale", "chunks"):
        if required not in plan:
            violations.append(f"top-level field {required!r} ausente")
    if "rationale" in plan and not isinstance(plan["rationale"], str):
        violations.append(f"rationale deve ser string, got {type(plan['rationale']).__name__}")
    if "n_clips" in plan and not isinstance(plan["n_clips"], int):
        violations.append(f"n_clips deve ser int, got {type(plan['n_clips']).__name__}")

    chunks = plan.get("chunks")
    if not isinstance(chunks, list) or not chunks:
        return False, violations + ["chunks ausente ou vazio"]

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

        # Check 8: first-word 'Eu' cap
        if _first_word(dialogue).lower() == "eu":
            eu_count += 1

        # Check 14: visual_action menciona produto ou âncora visual do local
        va = chunk.get("visual_action", "")
        if isinstance(va, str) and va:
            va_lower = va.lower()
            produto_nome = (briefing.get("produto", {}).get("nome") or "").lower()
            local = briefing.get("local", {})
            ancoras = local.get("ancoras_visuais", []) if isinstance(local, dict) else []
            # Heurística: visual_action deve referenciar o produto ou pelo menos
            # 1 substantivo concreto das âncoras visuais (kitchen, marble, etc).
            mentions_product = bool(produto_nome) and produto_nome in va_lower
            mentions_anchor = any(
                isinstance(a, str) and any(
                    word.lower() in va_lower
                    for word in re.findall(r"[a-zA-ZÀ-ÿ]+", a)
                    if len(word) > 3  # evita stopwords curtas tipo "a", "do"
                )
                for a in ancoras
            )
            if not (mentions_product or mentions_anchor):
                violations.append(
                    f"chunks[{i}]: visual_action {va[:60]!r} não menciona "
                    f"produto.nome nem ancoras_visuais do briefing"
                )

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

    # Check 8: first-word 'Eu' cap (aggregate)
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
