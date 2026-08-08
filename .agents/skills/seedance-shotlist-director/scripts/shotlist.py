#!/usr/bin/env python3
"""Deterministic Seedance 2.5 shotlist pipeline — validate + build (no network)."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any

import yaml

SVC = "shotlist"

# Field-verified direct Seedance 2.5 talking-head profile (not Cinema Studio boilerplate).
SEEDANCE_PROMPT_PROFILE_PTBR_TALKING_HEAD_V6 = "ptbr-talking-head-v6"
ALLOWED_SEEDANCE_PROMPT_PROFILES = frozenset(
    {SEEDANCE_PROMPT_PROFILE_PTBR_TALKING_HEAD_V6}
)
V6_REQUIRED_SURFACE = "seedance-2.5"

# Domain-scoped bare ASCII forms for Douravita/longevity talking-head copy.
# Pre-approval lint only — incomplete (e.g. começar/comecar is outside the list).
# REQUIRED post-human-approval invariant: dialogue.nfc_sha256 (64 hex chars) must
# match SHA-256 of the exact NFC UTF-8 dialogue line. Never auto-correct copy.
# Ambiguous stems such as forca→força are intentional for this domain.
PTBR_DIACRITIC_SUGGESTIONS: dict[str, str] = {
    "nao": "não",
    "voce": "você",
    "voces": "vocês",
    "forca": "força",
    "musculo": "músculo",
    "musculos": "músculos",
    "portugues": "português",
    "estetica": "estética",
    "aparencia": "aparência",
    "transmissao": "transmissão",
    "articulacao": "articulação",
    "articulacoes": "articulações",
    "seguranca": "segurança",
    "familia": "família",
    "tambem": "também",
    "apos": "após",
    "saude": "saúde",
}
PTBR_BARE_WORD_RE = re.compile(
    r"\b("
    + "|".join(
        re.escape(k)
        for k in sorted(PTBR_DIACRITIC_SUGGESTIONS, key=len, reverse=True)
    )
    + r")\b",
    re.IGNORECASE,
)

DEFAULT_STYLE_PREFIX = """\
Style: 8K IMAX commercial, aspect ratio {aspect_ratio}. Photorealistic — no 3D render, no game engine.
Lighting: Natural light only — soft, coherent daylight motivated by sky and windows; atmospheric haze.
Color: 60:30:10 — dominant / secondary / accent.
Camera: Physical cine lens. Motivated movement from frame one.
Skin: Pore-level realism — vellus hair, asymmetric moles, capillary flush.
Acting: Micro-pauses and reactions, precise eye-lines, living eyes with catch-lights, visible breathing. No idle mannequin posing.
Physics: Gravity and inertia respected — real weight, correct contact shadows. No floating props.
Composition: Rule of thirds. Preserve screen direction and spatial relationships.
Continuity: Named characters, wardrobe states, products, props, environment stay identical across every cut. No identity drift.
Technical: Smooth motion. No jitter. No subtitles.
Audio: Diegetic/environmental SFX only unless an attached music or voice track is specified."""

MASTER_ID_RE = re.compile(
    r"^(char|prod|loc|prop|audio|motion|map|video)_[a-z0-9_]+$"
)
DERIVED_ID_RE = re.compile(r"^(frame|state|ward|edit)_[a-zA-Z0-9_]+$")
BOARD_ID_RE = re.compile(r"^\d+[A-Z]$")
BEAT_T_RE = re.compile(r"^(\d{1,2})-(\d{1,2})$")
VIDEO_FILE_RE = re.compile(r"\.(mp4|mov|webm|m4v)$", re.IGNORECASE)

SLOP_WORDS = (
    "beautiful",
    "stunning",
    "cinematic",
    "dynamic",
    "epic",
    "gorgeous",
    "amazing",
    "incredible",
    "breathtaking",
    "wonderful",
    "vibrant",
    "magical",
)

BANNED_CONTEXT_PHRASES = (
    "same as before",
    "previous shot",
    "continues from",
    "as above",
)

AGE_MARKER_RE = re.compile(
    r"\b(\d{1,3}\s*yo\b|\d{1,3}\s*years?\s*old\b|in\s+h(?:er|is)\s+\d{2}s\b|mid-\d{2}s\b)",
    re.IGNORECASE,
)

OPTICS_RE = re.compile(
    r"\b(\d{2,3}\s*mm\b|f\/\d|ISO\b|Cooke\b|Helios\b|Zeiss\b|Panavision\b)",
    re.IGNORECASE,
)

ILLUSTRATION_TRIGGERS = (
    "character reference sheet",
    "painterly",
    "illustration",
)

# camera-motion keywords for multi-motion overload detection
MOTION_KEYWORDS = (
    "dolly",
    "truck",
    "pan",
    "tilt",
    "crane",
    "arc",
    "orbit",
    "tracking",
    "handheld",
    "rack focus",
    "push in",
    "pull back",
    "fpv",
    "whip pan",
    "zoom",
    "push-in",
    "pull-back",
)

ASSET_TYPES = frozenset(
    {
        "character",
        "product",
        "location",
        "prop",
        "audio",
        "motion",
        "map",
        "video",
    }
)
IMAGE_ASSET_TYPES = frozenset({"character", "product", "location", "prop", "map"})
NON_IMAGE_ASSET_TYPES = frozenset({"audio", "motion", "video"})
ASSET_SURFACES = frozenset({"soul-2.0", "soul-cinema", "nano-banana-pro"})
BOARD_SURFACES = frozenset({"seedance-2.5", "cinema-studio"})
# Default board surface for runbook/manifest/html when project.yaml omits it.
DEFAULT_BOARD_SURFACE = "cinema-studio"
MODES = frozenset(
    {
        "T2V",
        "I2V",
        "R2V",
        "EXTEND",
        "REGION_EDIT",
        "TIMESTAMP_EDIT",
        "CAMERA_EDIT",
        "GREEN_SCREEN",
    }
)
EDIT_MODES = frozenset(
    {"EXTEND", "REGION_EDIT", "TIMESTAMP_EDIT", "CAMERA_EDIT"}
)

# Speech rate bands (words/sec) — field-verified pt-BR heuristic; overridable via meta.speech_rate_wps
DEFAULT_SPEECH_RATE_WPS: dict[str, tuple[float, float]] = {
    "slow": (1.8, 2.4),
    "normal": (2.4, 3.0),
    "fast": (3.0, 3.6),
}
PACE_DELIVERY: dict[str, str] = {
    "slow": "calm, measured delivery",
    "normal": "natural, conversational rhythm",
    "fast": "brisk, energetic delivery, no long pauses",
}
VALID_PACES = frozenset(DEFAULT_SPEECH_RATE_WPS.keys())
MIN_BOARD_DURATION = 4
MAX_BOARD_DURATION = 25
SPEECH_BAND_MARGIN = 0.10  # WARN within 10% outside hard band

# Asset generation post-action (field-verified: Image tab of CS project, not Save to Elements)
ASSET_IMAGE_TAB_ACTION = (
    "Generate in project Image tab (Nano Banana Pro, 2K, quantity 1/4); "
    "reuse via project asset selector — do not Save to Elements unless uploading a local file"
)
NSFW_POLICY = (
    "NSFW false positive: one retry only with benign-content lock in prompt; "
    "if it repeats, mark failed and move on (credits refunded — do not re-send identical)"
)
BENIGN_CONTENT_LOCK = (
    "Benign content lock: professional educational wellness content only; "
    "no sexual, violent, or prohibited imagery."
)

DERIVED_IDENTITY_LOCK = (
    "Keep the face/logo/geometry completely unchanged for every identity reference. "
    "Change only the single axis described below."
)

PRESERVE_EXACTLY_BLOCK = (
    "PRESERVE EXACTLY:\n"
    "- face bone structure, skin tone, hair, and wardrobe of every character reference\n"
    "- logo text, label layout, proportions, materials of every product reference\n"
    "- geometry, palette, and lighting of every location/prop reference"
)


# ---------------------------------------------------------------------------
# logging
# ---------------------------------------------------------------------------


def log_event(event: str, err: str | None = None, **extra: Any) -> None:
    payload: dict[str, Any] = {"svc": SVC, "event": event}
    if err is not None:
        payload["err"] = err
    for k, v in sorted(extra.items()):
        payload[k] = v
    print(json.dumps(payload, sort_keys=True, ensure_ascii=False), file=sys.stderr)


# ---------------------------------------------------------------------------
# load / helpers
# ---------------------------------------------------------------------------


def load_project(path: Path) -> dict[str, Any]:
    try:
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except OSError as e:
        log_event("load_failed", err=str(e), path=str(path))
        raise
    except yaml.YAMLError as e:
        log_event("yaml_parse_failed", err=str(e), path=str(path))
        raise
    if not isinstance(data, dict):
        log_event("invalid_project", err="root must be a mapping", path=str(path))
        raise ValueError("project root must be a mapping")
    return data


def style_prefix(project: dict[str, Any]) -> str:
    ar = str(project.get("meta", {}).get("aspect_ratio") or "16:9")
    sp = project.get("style_prefix")
    if sp is None or (isinstance(sp, str) and not sp.strip()):
        return DEFAULT_STYLE_PREFIX.format(aspect_ratio=ar).rstrip()
    return str(sp).rstrip()


def word_budget(project: dict[str, Any]) -> tuple[int, int]:
    wb = project.get("meta", {}).get("word_budget")
    if isinstance(wb, (list, tuple)) and len(wb) == 2:
        try:
            return int(wb[0]), int(wb[1])
        except (TypeError, ValueError):
            pass
    return 150, 300


def master_assets(project: dict[str, Any]) -> list[dict[str, Any]]:
    raw = project.get("assets") or []
    if not isinstance(raw, list):
        return []
    return [a for a in raw if isinstance(a, dict)]


def master_by_id(project: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {a["id"]: a for a in master_assets(project) if a.get("id")}


def boards(project: dict[str, Any]) -> list[dict[str, Any]]:
    raw = project.get("boards") or []
    if not isinstance(raw, list):
        return []
    return [b for b in raw if isinstance(b, dict)]


def board_sort_key(board_or_id: Any) -> tuple[int, str]:
    """Numeric part then letter suffix so 2A sorts before 10A."""
    bid = (
        board_or_id.get("id")
        if isinstance(board_or_id, dict)
        else board_or_id
    )
    m = re.match(r"^(\d+)([A-Z]+)$", str(bid))
    if m:
        return (int(m.group(1)), m.group(2))
    return (10**9, str(bid))


def parse_beat_t(t: str) -> tuple[int, int]:
    s = str(t).strip().replace("–", "-").replace("—", "-")
    m = re.match(r"^0*(\d+)-0*(\d+)$", s)
    if not m:
        raise ValueError(f"invalid beat t: {t!r}")
    return int(m.group(1)), int(m.group(2))


def format_beat_range(start: int, end: int) -> str:
    return f"{start}-{end}s"


def out_asset_path(asset_id: str, out_dir: str = "out") -> str:
    """Path relative to the build output root (stable across -o parents).

    Always `assets/<id>.png` so prompts/runbooks stay byte-identical for the
    same project regardless of the absolute -o directory. Operators resolve
    paths against the chosen output root.
    """
    _ = out_dir  # kept for call-site compatibility / future absolute mode
    return f"assets/{asset_id}.png"


def out_render_path(board_id: str, out_dir: str = "out") -> str:
    _ = out_dir
    return f"renders/{board_id}.mp4"


def asset_file_path(
    asset_id: str,
    master: dict[str, Any] | None = None,
    *,
    out_dir: str = "out",
    prefer_generated: bool = True,
) -> str:
    """Planned path for an asset.

    Downstream derived/board steps consume the generated master sheet under
    assets/. User `reference` is only the master-step upload input.
    """
    if not prefer_generated and master and master.get("reference"):
        return str(master["reference"])
    if master and master.get("type") in NON_IMAGE_ASSET_TYPES:
        if master.get("reference"):
            return str(master["reference"])
        return f"assets/{asset_id}"
    return out_asset_path(asset_id, out_dir)


def count_motions(shot: str) -> list[str]:
    low = shot.lower()
    found: list[str] = []
    for kw in MOTION_KEYWORDS:
        if kw in low:
            found.append(kw)
    return found


def word_count(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text))


def board_character_ids(project: dict[str, Any], board: dict[str, Any]) -> list[str]:
    masters = master_by_id(project)
    ids: list[str] = []
    for uid in board.get("uses") or []:
        m = masters.get(uid)
        if m and m.get("type") == "character":
            ids.append(uid)
    return ids


def board_face_count(project: dict[str, Any], board: dict[str, Any]) -> int:
    """Derive person/face count from cast + locks.

    Zero cast (product/location only) → 0 faces / no-people lock.
    Never invent a default person when none is declared.
    """
    n = len(board_character_ids(project, board))
    if n > 0:
        return n
    blob = " ".join(
        [
            str(board.get("characters") or ""),
            " ".join(str(x) for x in (board.get("locks") or [])),
        ]
    ).lower()
    m = re.search(
        r"\b(one|two|three|four|five|\d+)\s+"
        r"(people|persons|faces|characters|women|men)\b",
        blob,
    )
    if m:
        word = m.group(1)
        words = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
        return words.get(word, int(word) if word.isdigit() else 1)
    if re.search(r"\bone\s+(woman|man|person)\b", blob):
        return 1
    # no cast, no count language → empty frame
    return 0


def is_source_video_asset(master: dict[str, Any] | None, asset_id: str = "") -> bool:
    """True for video_* / type video / non-motion file with video extension.

    motion_ assets are camera/motion guidance only — never source video.
    """
    if not master:
        return False
    t = master.get("type")
    if t == "motion":
        return False
    if t == "video":
        return True
    if str(asset_id).startswith("video_"):
        return True
    ref = str(master.get("reference") or "")
    if t in NON_IMAGE_ASSET_TYPES and VIDEO_FILE_RE.search(ref):
        return True
    return False


def board_has_source_video(project: dict[str, Any], board: dict[str, Any]) -> bool:
    masters = master_by_id(project)
    src = board.get("source")
    if src:
        if isinstance(src, str) and src.strip():
            # explicit source: asset id or path to a video file
            if src in masters and is_source_video_asset(masters[src], src):
                return True
            if VIDEO_FILE_RE.search(src):
                return True
    for uid in board.get("uses") or []:
        if is_source_video_asset(masters.get(uid), str(uid)):
            return True
    return False


def strip_age_from_desc(desc: str) -> str:
    """Age belongs in master t2i only; board anchors drop age markers for the tag line."""
    s = desc
    s = re.sub(r"\bin\s+h(?:er|is)\s+mid-\d{2}s;?\s*", "", s, flags=re.I)
    s = re.sub(r"\bin\s+h(?:er|is)\s+\d{2}s;?\s*", "", s, flags=re.I)
    s = re.sub(r"\bmid-\d{2}s;?\s*", "", s, flags=re.I)
    s = re.sub(r"\b\d{1,3}\s*years?\s*old;?\s*", "", s, flags=re.I)
    s = re.sub(r"\b\d{1,3}\s*yo;?\s*", "", s, flags=re.I)
    s = re.sub(r",\s*,", ",", s)
    s = re.sub(r"\s{2,}", " ", s).strip(" ;,")
    return s


def collect_text_fields(board: dict[str, Any]) -> list[tuple[str, str]]:
    fields: list[tuple[str, str]] = []
    for key in ("characters", "scene", "audio", "override", "acting", "action"):
        if board.get(key) is not None and board.get(key) != "":
            fields.append((key, str(board[key])))
    for lock in board.get("locks") or []:
        fields.append(("lock", str(lock)))
    for beat in board.get("beats") or []:
        if isinstance(beat, dict):
            if beat.get("shot"):
                fields.append(("shot", str(beat["shot"])))
            if beat.get("action"):
                fields.append(("beat.action", str(beat["action"])))
    for d in board.get("derived") or []:
        if isinstance(d, dict) and d.get("prompt"):
            fields.append(("derived", str(d["prompt"])))
    for dlg in board.get("dialogue") or []:
        if isinstance(dlg, dict):
            for k in ("line", "action", "reaction", "voice"):
                if dlg.get(k):
                    fields.append((f"dialogue.{k}", str(dlg[k])))
    return fields


# ---------------------------------------------------------------------------
# speech / duration / reuse helpers (field-verified dynamic duration)
# ---------------------------------------------------------------------------


def board_has_dialogue(board: dict[str, Any]) -> bool:
    dialogue = board.get("dialogue") or []
    if not isinstance(dialogue, list) or not dialogue:
        return False
    for dlg in dialogue:
        if isinstance(dlg, dict) and str(dlg.get("line") or "").strip():
            return True
    return False


def board_dialogue_lines(board: dict[str, Any]) -> list[tuple[str, str]]:
    """Return list of (character_id, line_text) for spoken dialogue."""
    out: list[tuple[str, str]] = []
    for dlg in board.get("dialogue") or []:
        if not isinstance(dlg, dict):
            continue
        line = str(dlg.get("line") or "").strip()
        if not line:
            continue
        out.append((str(dlg.get("character") or "speaker"), line))
    return out


def board_dialogue_word_count(board: dict[str, Any]) -> int:
    """Count words inside spoken lines (the text that lands in {...} braces)."""
    total = 0
    for _, line in board_dialogue_lines(board):
        total += word_count(line)
    return total


def board_pace(board: dict[str, Any]) -> str:
    pace = str(board.get("pace") or "normal").strip().lower()
    return pace if pace in VALID_PACES else "normal"


def seedance_prompt_profile(project: dict[str, Any]) -> str | None:
    """Return profile only when exact raw string matches allowed id.

    Strict: absent/null → None. Empty, whitespace, padded, or non-string → not
    accepted as V6 (validation FAILs separately). No strip/normalization.
    """
    raw = (project.get("meta") or {}).get("seedance_prompt_profile")
    if raw is None:
        return None
    if raw == SEEDANCE_PROMPT_PROFILE_PTBR_TALKING_HEAD_V6:
        return SEEDANCE_PROMPT_PROFILE_PTBR_TALKING_HEAD_V6
    return None


def uses_ptbr_talking_head_v6(project: dict[str, Any], board: dict[str, Any]) -> bool:
    """V6 Chinese wrapper only for talking-head boards with dialogue under the profile."""
    if seedance_prompt_profile(project) != SEEDANCE_PROMPT_PROFILE_PTBR_TALKING_HEAD_V6:
        return False
    if not board_has_dialogue(board):
        return False
    return is_talking_head(board)


def v6_image_attachments(
    project: dict[str, Any],
    board: dict[str, Any],
    *,
    out_dir: str = "out",
) -> tuple[list[tuple[int, str]], list[tuple[int, str]]]:
    """Return (characters, locations) as lists of (image_n, asset_id). No fallbacks."""
    masters = master_by_id(project)
    chars: list[tuple[int, str]] = []
    locs: list[tuple[int, str]] = []
    for slot, uid, _role, _file in board_attachment_rows(
        project, board, out_dir=out_dir
    ):
        if not str(slot).startswith("@Image"):
            continue
        label = slot_display_label(slot)
        m = re.match(r"Image\s+(\d+)$", label)
        if not m:
            continue
        n = int(m.group(1))
        atype = (masters.get(uid) or {}).get("type")
        if atype == "character":
            chars.append((n, str(uid)))
        elif atype == "location":
            locs.append((n, str(uid)))
    return chars, locs


def v6_character_and_location_image_ns(
    project: dict[str, Any],
    board: dict[str, Any],
    *,
    out_dir: str = "out",
) -> tuple[int, int, str]:
    """Return (char_image_n, loc_image_n, character_id). Raises if not exactly one each."""
    chars, locs = v6_image_attachments(project, board, out_dir=out_dir)
    if len(chars) != 1 or len(locs) != 1:
        raise ValueError(
            "V6 requires exactly one character and one location attachment"
        )
    char_n, char_id = chars[0]
    loc_n, _loc_id = locs[0]
    return char_n, loc_n, char_id


def v6_single_dialogue_line(board: dict[str, Any]) -> tuple[str, str]:
    """Return (character_id, line) for the single V6 dialogue entry — exact text."""
    raw = board.get("dialogue") or []
    if not isinstance(raw, list) or len(raw) != 1:
        raise ValueError("V6 requires exactly one dialogue entry")
    dlg = raw[0]
    if not isinstance(dlg, dict):
        raise ValueError("V6 dialogue entry must be a mapping")
    line = dlg.get("line")
    if line is None:
        raise ValueError("V6 dialogue line is required")
    # Preserve Unicode exactly — no strip; validation rejects whitespace/braces.
    return str(dlg.get("character") or "speaker"), str(line)


def build_ptbr_talking_head_v6_prompt(
    project: dict[str, Any],
    board: dict[str, Any],
    *,
    out_dir: str = "out",
) -> str:
    """Minimal Chinese V6 wrapper — field-verified on direct Seedance (not Cinema).

    Returns the *canonical prompt payload* with no trailing LF. V6 prompt files
    are written as exact oracle bytes (no terminal LF). Legacy write_text still
    appends LF for non-V6 artifacts.
    """
    char_n, loc_n, _char_id = v6_character_and_location_image_ns(
        project, board, out_dir=out_dir
    )
    if char_n != 1 or loc_n != 2:
        raise ValueError(
            "V6 requires character=Image1 and location=Image2 "
            f"(got character=Image{char_n}, location=Image{loc_n})"
        )
    _cid, dialogue = v6_single_dialogue_line(board)
    topic_zh = str(board.get("prompt_topic_zh") or "").strip()
    location_zh = str(board.get("prompt_location_zh") or "").strip()
    if not topic_zh or not location_zh:
        raise ValueError(
            "V6 requires non-empty prompt_topic_zh and prompt_location_zh"
        )
    parts = [
        f"使用图像{char_n}中的人物作为主持人，图像{loc_n}中的{location_zh}作为场景。"
        f"视频中只出现一个人。",
        "",
        f"生成一段简单的视频：主持人看向镜头，{topic_zh}。",
        "",
        "使用固定中景。摄像机从头到尾完全静止，焦距和构图保持不变。",
        "",
        "主持人用巴西葡萄牙语、轻微的里约热内卢口音，以自然的日常对话节奏说：",
        "",
        f"{{{dialogue}}}",
        "",
        "花括号内的台词保持葡萄牙语原文。人声清晰，环境音轻柔自然，无背景音乐。",
    ]
    return "\n".join(parts)


def dialogue_nfc_utf8_sha256(line: str) -> str:
    """SHA-256 of exact NFC UTF-8 dialogue bytes — post-human-approval invariant."""
    nfc = unicodedata.normalize("NFC", line)
    return hashlib.sha256(nfc.encode("utf-8")).hexdigest()


def find_ptbr_diacritic_issues(line: str) -> list[str]:
    """Return human messages for non-NFC text or known missing pt-BR diacritics.

    Domain pre-approval lint only (incomplete). Never mutates or auto-corrects.
    """
    issues: list[str] = []
    if line != unicodedata.normalize("NFC", line):
        issues.append(
            "dialogue is not Unicode NFC — normalize accents to NFC "
            "(do not auto-correct copy; re-save approved text as NFC)"
        )
    seen: set[str] = set()
    for m in PTBR_BARE_WORD_RE.finditer(line):
        bare = m.group(1)
        key = bare.casefold()
        if key in seen:
            continue
        seen.add(key)
        suggestion = PTBR_DIACRITIC_SUGGESTIONS.get(key)
        if suggestion:
            issues.append(f"missing diacritic: {bare!r} → use {suggestion!r}")
    return issues


def speech_rate_band(
    project: dict[str, Any], pace: str
) -> tuple[float, float]:
    """Return (lo, hi) words/sec for pace, honouring meta.speech_rate_wps overrides."""
    overrides = (project.get("meta") or {}).get("speech_rate_wps") or {}
    if isinstance(overrides, dict) and pace in overrides:
        raw = overrides[pace]
        if isinstance(raw, (list, tuple)) and len(raw) == 2:
            try:
                return float(raw[0]), float(raw[1])
            except (TypeError, ValueError):
                pass
    return DEFAULT_SPEECH_RATE_WPS.get(pace, DEFAULT_SPEECH_RATE_WPS["normal"])


def mid_rate(lo: float, hi: float) -> float:
    return (float(lo) + float(hi)) / 2.0


def is_talking_head(board: dict[str, Any]) -> bool:
    """Return talking-head mode. Only strict YAML bool True/False is accepted when set.

    Non-bool values are rejected at validate time; here they fall back to default
    so prompt assembly does not treat the string 'false' as truthy.
    """
    if "talking_head" in board:
        val = board.get("talking_head")
        if isinstance(val, bool):
            return val
        # invalid type — treat as default (dialogue → True) for assembly safety;
        # validate_project emits FAIL SCHEMA for non-bool
        return board_has_dialogue(board)
    # Default: dialogue boards are talking-head unless explicitly false
    return board_has_dialogue(board)


def board_reuse_mode(board: dict[str, Any]) -> str:
    """Return 'master' (default) or 'derived' when derived assets are declared."""
    explicit = board.get("reuse")
    if explicit is not None:
        return str(explicit).strip().lower()
    raw_derived = board.get("derived") or []
    if isinstance(raw_derived, list) and any(
        isinstance(d, dict) and d.get("id") for d in raw_derived
    ):
        return "derived"
    return "master"


def beats_have_explicit_timestamps(board: dict[str, Any]) -> bool:
    beats = board.get("beats") or []
    if not isinstance(beats, list):
        return False
    for beat in beats:
        if isinstance(beat, dict) and beat.get("t") is not None:
            return True
    return False


def compute_duration_from_speech(
    project: dict[str, Any], board: dict[str, Any]
) -> int:
    """duration = clamp(round(words / mid_rate) + 1s breathing, 4, 25).

    Deterministic for the same yaml. Caller must FAIL before clamp when the
    unclamped value exceeds 25 (never speed past the pace band).
    """
    words = board_dialogue_word_count(board)
    pace = board_pace(board)
    lo, hi = speech_rate_band(project, pace)
    mid = mid_rate(lo, hi)
    if mid <= 0:
        mid = mid_rate(*DEFAULT_SPEECH_RATE_WPS["normal"])
    raw = round(words / mid) + 1
    return max(MIN_BOARD_DURATION, min(MAX_BOARD_DURATION, raw))


def unclamped_speech_duration(
    project: dict[str, Any], board: dict[str, Any]
) -> int:
    words = board_dialogue_word_count(board)
    pace = board_pace(board)
    lo, hi = speech_rate_band(project, pace)
    mid = mid_rate(lo, hi)
    if mid <= 0:
        mid = mid_rate(*DEFAULT_SPEECH_RATE_WPS["normal"])
    return round(words / mid) + 1


def effective_duration(project: dict[str, Any], board: dict[str, Any]) -> int:
    """Explicit duration if set; else compute from dialogue; else 0 (invalid)."""
    d = board.get("duration")
    if isinstance(d, int) and not isinstance(d, bool) and d >= 1:
        return d
    if board_has_dialogue(board):
        return compute_duration_from_speech(project, board)
    return 0


def distribute_beats_proportionally(
    beats: list[dict[str, Any]], duration: int
) -> list[dict[str, Any]]:
    """Assign t ranges proportionally across duration — deterministic.

    Requires n <= duration so every beat gets a positive-length interval.
    Caller (validate) must FAIL when n > duration.
    """
    n = len(beats)
    if n == 0:
        return []
    if duration < 1:
        duration = MIN_BOARD_DURATION
    if n > duration:
        # Cannot produce positive integer-second intervals; leave as empty
        # so assembly fails loudly rather than emit 00-00 ranges.
        raise ValueError(
            f"cannot distribute {n} untimed beats over {duration}s "
            f"(need duration >= beat count for positive intervals)"
        )
    out: list[dict[str, Any]] = []
    for i, beat in enumerate(beats):
        start = int(round(i * duration / n))
        end = int(round((i + 1) * duration / n))
        if end <= start:
            end = min(duration, start + 1)
        if i == n - 1:
            end = duration
        if i == 0:
            start = 0
        b = dict(beat)
        b["t"] = f"{start:02d}-{end:02d}"
        out.append(b)
    # Fix any residual gaps/overlaps from rounding while staying deterministic
    fixed: list[dict[str, Any]] = []
    for i, b in enumerate(out):
        start, end = parse_beat_t(str(b["t"]))
        if i > 0:
            prev_end = parse_beat_t(str(fixed[-1]["t"]))[1]
            start = prev_end
        if i == len(out) - 1:
            end = duration
        if end <= start:
            end = min(duration, start + 1)
        b2 = dict(b)
        b2["t"] = f"{start:02d}-{end:02d}"
        fixed.append(b2)
    return fixed


def resolve_board_beats(
    project: dict[str, Any], board: dict[str, Any]
) -> list[dict[str, Any]]:
    """Return beats with timestamps for prompt assembly.

    - explicit timestamps kept as-is
    - all beats without t → proportional distribution over effective duration
    - mixed timed/untimed → rejected at validate; if reached, raise
    - no beats + action → single continuous take over full duration
    - no beats, no action → empty list
    """
    duration = effective_duration(project, board)
    raw = board.get("beats")
    if isinstance(raw, list) and raw:
        typed = [b for b in raw if isinstance(b, dict)]
        has_t = [b.get("t") is not None for b in typed]
        if all(has_t):
            return typed
        if any(has_t) and not all(has_t):
            raise ValueError(
                "mixed timed and untimed beats are not allowed "
                "(give every beat a t, or omit t on all)"
            )
        # all missing t → proportional
        return distribute_beats_proportionally(typed, duration)
    action = board.get("action")
    if action is not None and str(action).strip():
        return [
            {
                "t": f"00-{duration:02d}" if duration < 100 else f"0-{duration}",
                "shot": "medium, eye level, locked-off continuous take",
                "action": str(action).strip(),
            }
        ]
    return []


def speaker_display_name(
    project: dict[str, Any], character_id: str
) -> str:
    masters = master_by_id(project)
    m = masters.get(character_id)
    if m and m.get("desc"):
        # short tag: use id without char_ prefix for readability in formula
        pass
    if character_id.startswith("char_"):
        return character_id[len("char_") :].replace("_", " ")
    return character_id or "speaker"


# ---------------------------------------------------------------------------
# validate
# ---------------------------------------------------------------------------


def validate_project(
    project: dict[str, Any], *, allow_unverified: bool = False
) -> list[dict[str, str]]:
    """Return findings: {level, code, msg}. level in FAIL|WARN|INFO."""
    findings: list[dict[str, str]] = []

    def fail(code: str, msg: str) -> None:
        findings.append({"level": "FAIL", "code": code, "msg": msg})
        log_event("validate_fail", err=msg, code=code)

    def warn(code: str, msg: str) -> None:
        findings.append({"level": "WARN", "code": code, "msg": msg})
        log_event("validate_warn", err=msg, code=code)

    def info(code: str, msg: str) -> None:
        findings.append({"level": "INFO", "code": code, "msg": msg})

    meta = project.get("meta")
    if not isinstance(meta, dict):
        fail("SCHEMA", "meta must be a mapping")
        return findings
    if not meta.get("title"):
        fail("SCHEMA", "meta.title is required")
    ar = meta.get("aspect_ratio")
    if not ar:
        fail("SCHEMA", "meta.aspect_ratio is required")

    # Strict profile: absent/null or exact raw string ptbr-talking-head-v6
    # Reject empty, whitespace, padded, boolean — no strip/normalization.
    if "seedance_prompt_profile" in meta:
        raw_profile = meta.get("seedance_prompt_profile")
        if raw_profile is not None:
            if (
                not isinstance(raw_profile, str)
                or raw_profile not in ALLOWED_SEEDANCE_PROMPT_PROFILES
            ):
                fail(
                    "SCHEMA",
                    "meta.seedance_prompt_profile must be null or exact "
                    f"{SEEDANCE_PROMPT_PROFILE_PTBR_TALKING_HEAD_V6!r} "
                    f"(got {raw_profile!r})",
                )

    raw_assets = project.get("assets")
    if raw_assets is None:
        raw_assets = []
    if not isinstance(raw_assets, list):
        fail("SCHEMA", "assets must be a list")
        raw_assets = []

    seen_ids: set[str] = set()
    for i, a in enumerate(raw_assets):
        if not isinstance(a, dict):
            fail("SCHEMA", f"assets[{i}] must be a mapping")
            continue
        aid = a.get("id")
        if not aid:
            fail("SCHEMA", "asset missing id")
            continue
        if aid in seen_ids:
            fail("DUP_ID", f"duplicate asset id: {aid}")
        seen_ids.add(aid)
        if not MASTER_ID_RE.match(str(aid)):
            fail("ID_PATTERN", f"master id does not match pattern: {aid}")
        if a.get("type") not in ASSET_TYPES:
            fail("SCHEMA", f"asset {aid}: invalid type {a.get('type')!r}")
        surface = a.get("surface")
        if surface is not None and surface not in ASSET_SURFACES:
            fail("SCHEMA", f"asset {aid}: invalid surface {surface!r}")
        if a.get("type") in NON_IMAGE_ASSET_TYPES and not a.get("reference"):
            fail(
                "SCHEMA",
                f"asset {aid}: audio/motion requires a reference file (not Nano Banana)",
            )
        # illustration triggers / long prompt on explicit prompt
        if a.get("prompt"):
            ptxt = str(a["prompt"])
            if len(ptxt) > 2000:
                warn(
                    "PROMPT_LENGTH",
                    f"asset {aid}: prompt length {len(ptxt)} exceeds 2000 characters",
                )
            low = ptxt.lower()
            for trig in ILLUSTRATION_TRIGGERS:
                if trig in low and a.get("type") in ("character", "product", "location"):
                    warn(
                        "ILLUSTRATION",
                        f"asset {aid}: photoreal prompt contains illustration trigger '{trig}'",
                    )

    raw_boards = project.get("boards")
    if raw_boards is None:
        raw_boards = []
    if not isinstance(raw_boards, list):
        fail("SCHEMA", "boards must be a list")
        return findings

    board_ids: set[str] = set()
    global_derived_ids: set[str] = set()

    for bi, b in enumerate(raw_boards):
        if not isinstance(b, dict):
            fail("SCHEMA", f"boards[{bi}] must be a mapping")
            continue
        bid = b.get("id")
        if not bid:
            fail("SCHEMA", "board missing id")
            continue
        if bid in board_ids:
            fail("DUP_ID", f"duplicate board id: {bid}")
        board_ids.add(bid)
        if not BOARD_ID_RE.match(str(bid)):
            fail("ID_PATTERN", f"board id does not match ^\\d+[A-Z]$: {bid}")

        has_dialogue = board_has_dialogue(b)
        raw_duration = b.get("duration")
        duration: int | None
        auto_duration = False
        if raw_duration is None:
            if has_dialogue:
                # ITEM 16: speech drives duration — compute later; validate split first
                unclamped = unclamped_speech_duration(project, b)
                if unclamped > MAX_BOARD_DURATION:
                    fail(
                        "SPEECH_SPLIT",
                        f"board {bid}: dialogue needs ~{unclamped}s at pace "
                        f"{board_pace(b)} — exceeds {MAX_BOARD_DURATION}s; "
                        f"split this board (never speed past the pace band)",
                    )
                    duration = MAX_BOARD_DURATION
                else:
                    duration = compute_duration_from_speech(project, b)
                    auto_duration = True
            else:
                fail(
                    "SCHEMA",
                    f"board {bid}: duration is required when board has no dialogue "
                    f"(speech-driven duration only applies to dialogue boards)",
                )
                duration = None
        elif not isinstance(raw_duration, int) or isinstance(raw_duration, bool):
            fail("SCHEMA", f"board {bid}: duration must be int 1..25")
            duration = None
        elif raw_duration < 1:
            fail("SCHEMA", f"board {bid}: duration must be int 1..25")
            duration = None
        elif raw_duration > MAX_BOARD_DURATION:
            fail(
                "DURATION",
                f"board {bid}: duration {raw_duration} > {MAX_BOARD_DURATION}",
            )
            duration = raw_duration
        else:
            duration = raw_duration

        pace = b.get("pace")
        if pace is not None and str(pace).strip().lower() not in VALID_PACES:
            fail(
                "SCHEMA",
                f"board {bid}: invalid pace {pace!r} "
                f"(allowed: {', '.join(sorted(VALID_PACES))})",
            )

        # Speech band validation when dialogue + explicit duration
        if (
            has_dialogue
            and isinstance(duration, int)
            and not isinstance(duration, bool)
            and not auto_duration
        ):
            words = board_dialogue_word_count(b)
            lo_r, hi_r = speech_rate_band(project, board_pace(b))
            lo_w = duration * lo_r
            hi_w = duration * hi_r
            margin_lo = lo_w * (1.0 - SPEECH_BAND_MARGIN)
            margin_hi = hi_w * (1.0 + SPEECH_BAND_MARGIN)
            if words < margin_lo or words > margin_hi:
                fail(
                    "SPEECH_RATE",
                    f"board {bid}: {words} dialogue words outside pace band "
                    f"for {duration}s @ {board_pace(b)} "
                    f"(expected ~{int(round(lo_w))}–{int(round(hi_w))} words; "
                    f"margin {int(round(margin_lo))}–{int(round(margin_hi))})",
                )
            elif words < lo_w or words > hi_w:
                warn(
                    "SPEECH_RATE",
                    f"board {bid}: {words} dialogue words near edge of pace band "
                    f"for {duration}s @ {board_pace(b)} "
                    f"(expected ~{int(round(lo_w))}–{int(round(hi_w))} words)",
                )

        # Beats with explicit timestamps require explicit duration
        if (
            raw_duration is None
            and beats_have_explicit_timestamps(b)
        ):
            fail(
                "SCHEMA",
                f"board {bid}: beats with explicit timestamps require explicit "
                f"duration (auto-duration boards may omit beats or omit beat t)",
            )

        surface = b.get("surface") or DEFAULT_BOARD_SURFACE
        if surface not in BOARD_SURFACES:
            fail(
                "SCHEMA",
                f"board {bid}: invalid surface {surface!r} "
                f"(allowed: {', '.join(sorted(BOARD_SURFACES))})",
            )
        # Field-verified 2026-08-07: Cinema Studio runs Seedance 2.5 at 25s/720p/16:9.
        # The old CS 2.0 12s cap is legacy only — do NOT FAIL >12s on cinema-studio.
        _ = allow_unverified  # kept for CLI compatibility / future unverified gates

        mode = b.get("mode")
        if mode not in MODES:
            fail("SCHEMA", f"board {bid}: invalid mode {mode!r}")
        elif mode in EDIT_MODES and not board_has_source_video(project, b):
            fail(
                "SOURCE_VIDEO",
                f"board {bid}: mode {mode} requires a source video asset "
                f"(video_* or explicit video file) addressed as @Video1; "
                f"motion_ is camera/motion guidance only",
            )
        fmt = b.get("format") or "single-take"
        if fmt not in ("single-take", "multi-shot"):
            fail("SCHEMA", f"board {bid}: invalid format {fmt!r}")

        # talking_head: strict boolean when present (YAML string "false" must FAIL)
        if "talking_head" in b and not isinstance(b.get("talking_head"), bool):
            fail(
                "SCHEMA",
                f"board {bid}: talking_head must be a boolean "
                f"(got {type(b.get('talking_head')).__name__} {b.get('talking_head')!r})",
            )

        # V6 talking-head path — strict surface, attachments, zh fields, dialogue.
        if uses_ptbr_talking_head_v6(project, b):
            if surface != V6_REQUIRED_SURFACE:
                fail(
                    "SCHEMA",
                    f"board {bid}: ptbr-talking-head-v6 requires "
                    f"surface={V6_REQUIRED_SURFACE!r} (got {surface!r})",
                )
            topic_zh = b.get("prompt_topic_zh")
            loc_zh = b.get("prompt_location_zh")
            if not isinstance(topic_zh, str) or not topic_zh.strip():
                fail(
                    "SCHEMA",
                    f"board {bid}: prompt_topic_zh is required "
                    f"(non-empty string) for ptbr-talking-head-v6",
                )
            if not isinstance(loc_zh, str) or not loc_zh.strip():
                fail(
                    "SCHEMA",
                    f"board {bid}: prompt_location_zh is required "
                    f"(non-empty string) for ptbr-talking-head-v6",
                )
            chars, locs = v6_image_attachments(project, b)
            # Exactly two image rows total: one character + one location
            # (no product/prop/map extras). Character must be Image1, location Image2.
            image_rows = [
                row
                for row in board_attachment_rows(project, b)
                if str(row[0]).startswith("@Image")
            ]
            sole_char_id: str | None = None
            if len(image_rows) != 2 or len(chars) != 1 or len(locs) != 1:
                fail(
                    "SCHEMA",
                    f"board {bid}: ptbr-talking-head-v6 requires exactly two "
                    f"image attachments (one character + one location); "
                    f"got {len(image_rows)} image row(s), "
                    f"{len(chars)} character(s), {len(locs)} location(s)",
                )
            else:
                char_n, sole_char_id = chars[0]
                loc_n, _loc_id = locs[0]
                if char_n != 1 or loc_n != 2:
                    fail(
                        "SCHEMA",
                        f"board {bid}: ptbr-talking-head-v6 requires "
                        f"character=Image1 and location=Image2 "
                        f"(got character=Image{char_n}, location=Image{loc_n})",
                    )
            raw_dlg = b.get("dialogue") or []
            if not isinstance(raw_dlg, list) or len(raw_dlg) != 1:
                fail(
                    "SCHEMA",
                    f"board {bid}: ptbr-talking-head-v6 requires exactly one "
                    f"dialogue entry (got {len(raw_dlg) if isinstance(raw_dlg, list) else 0})",
                )
            elif isinstance(raw_dlg[0], dict):
                dlg0 = raw_dlg[0]
                dlg_cid = str(dlg0.get("character") or "")
                if sole_char_id is not None and dlg_cid != sole_char_id:
                    fail(
                        "SCHEMA",
                        f"board {bid}: dialogue.character must be the sole "
                        f"character attachment {sole_char_id!r} (got {dlg_cid!r})",
                    )
                raw_line = dlg0.get("line")
                if raw_line is None:
                    fail(
                        "SCHEMA",
                        f"board {bid}: dialogue.line is required for ptbr-talking-head-v6",
                    )
                else:
                    line = str(raw_line)
                    if line != line.strip():
                        fail(
                            "SCHEMA",
                            f"board {bid}: dialogue.line must not have "
                            f"leading/trailing whitespace",
                        )
                    if "{" in line or "}" in line:
                        fail(
                            "SCHEMA",
                            f"board {bid}: dialogue.line must not contain "
                            f"literal braces '{{' or '}}'",
                        )
                    # Domain pre-approval lint (incomplete) + required NFC hash.
                    for issue in find_ptbr_diacritic_issues(line):
                        fail(
                            "PTBR_DIACRITICS",
                            f"board {bid}: {issue}",
                        )
                    expected_hash = dlg0.get("nfc_sha256")
                    if expected_hash is None or (
                        isinstance(expected_hash, str) and not expected_hash.strip()
                    ):
                        fail(
                            "PTBR_DIACRITICS",
                            f"board {bid}: dialogue.nfc_sha256 is required "
                            f"(post-human-approval NFC UTF-8 SHA-256 invariant)",
                        )
                    elif not re.fullmatch(
                        r"[0-9a-fA-F]{64}", str(expected_hash).strip()
                    ):
                        fail(
                            "PTBR_DIACRITICS",
                            f"board {bid}: dialogue.nfc_sha256 must be 64 hex chars "
                            f"(got {expected_hash!r})",
                        )
                    else:
                        actual = dialogue_nfc_utf8_sha256(line)
                        if str(expected_hash).strip().lower() != actual:
                            fail(
                                "PTBR_DIACRITICS",
                                f"board {bid}: dialogue nfc_sha256 mismatch "
                                f"(approved invariant; got {actual[:16]}…)",
                            )

        # seedance-2.5 surface requires V6 profile (direct path only)
        if surface == "seedance-2.5" and not uses_ptbr_talking_head_v6(project, b):
            fail(
                "SCHEMA",
                f"board {bid}: surface seedance-2.5 requires "
                f"meta.seedance_prompt_profile={SEEDANCE_PROMPT_PROFILE_PTBR_TALKING_HEAD_V6!r} "
                f"with talking_head dialogue (got profile="
                f"{seedance_prompt_profile(project)!r})",
            )

        # top-level action: string when present
        if "action" in b and b.get("action") is not None:
            if not isinstance(b.get("action"), str):
                fail(
                    "SCHEMA",
                    f"board {bid}: action must be a string "
                    f"(got {type(b.get('action')).__name__})",
                )

        reuse = b.get("reuse")
        if reuse is not None and str(reuse).strip().lower() not in (
            "master",
            "derived",
        ):
            fail(
                "SCHEMA",
                f"board {bid}: invalid reuse {reuse!r} (allowed: master, derived)",
            )

        derived_ids: set[str] = set()
        raw_derived = b.get("derived") or []
        if not isinstance(raw_derived, list):
            fail("SCHEMA", f"board {bid}: derived must be a list")
            raw_derived = []
        for di, d in enumerate(raw_derived):
            if not isinstance(d, dict):
                fail("SCHEMA", f"board {bid}: derived[{di}] must be a mapping")
                continue
            did = d.get("id")
            if not did:
                fail("SCHEMA", f"board {bid}: derived asset missing id")
                continue
            if did in seen_ids or did in derived_ids or did in global_derived_ids:
                fail("DUP_ID", f"duplicate derived id: {did}")
            derived_ids.add(did)
            global_derived_ids.add(did)
            if not DERIVED_ID_RE.match(str(did)):
                fail("ID_PATTERN", f"derived id does not match pattern: {did}")
            from_list = d.get("from") or []
            if not isinstance(from_list, list) or not from_list:
                fail("DERIVED_FROM", f"derived {did}: from must list >=1 master")
                from_list = []
            dprompt = d.get("prompt")
            if not isinstance(dprompt, str) or not dprompt.strip():
                fail(
                    "DERIVED_PROMPT",
                    f"derived {did}: prompt is required non-empty string",
                )
            mby_early = master_by_id(project)
            for mid in from_list:
                if mid not in seen_ids:
                    fail(
                        "DERIVED_FROM",
                        f"derived {did}: from references missing master {mid}",
                    )
                elif mid in derived_ids:
                    fail(
                        "DERIVED_FROM",
                        f"derived {did}: from must point at masters, not derived",
                    )
                else:
                    mref = mby_early.get(mid)
                    if mref and mref.get("type") in NON_IMAGE_ASSET_TYPES:
                        fail(
                            "DERIVED_FROM",
                            f"derived {did}: from references non-visual master "
                            f"{mid} (type {mref.get('type')}) — only image masters "
                            f"(character/product/location/prop/map) are allowed",
                        )
            if len(from_list) > 14:
                fail(
                    "REF_BUDGET",
                    f"derived {did}: {len(from_list)} refs exceeds max 14",
                )
            elif len(from_list) > 6:
                warn(
                    "REF_SWEET_SPOT",
                    f"derived {did}: {len(from_list)} refs > 6 (identity sweet spot is 4–6)",
                )

        # Enforce reuse mode consistency
        reuse_mode = str(reuse).strip().lower() if reuse is not None else None
        has_derived_entries = bool(derived_ids)
        if reuse_mode == "master" and has_derived_entries:
            fail(
                "REUSE",
                f"board {bid}: reuse: master forbids derived assets "
                f"(remove derived or set reuse: derived)",
            )
        if reuse_mode == "derived" and not has_derived_entries:
            fail(
                "REUSE",
                f"board {bid}: reuse: derived requires derived entries",
            )

        board_local = seen_ids | derived_ids
        uses = b.get("uses") or []
        if not isinstance(uses, list):
            fail("SCHEMA", f"board {bid}: uses must be a list")
            uses = []
        for uid in uses:
            if uid not in board_local:
                fail(
                    "UNKNOWN_ASSET",
                    f"board {bid}: uses unknown asset {uid}",
                )

        mby = master_by_id(project)
        for uid in uses:
            m = mby.get(uid)
            if m and m.get("type") in ("character", "product") and not m.get("reference"):
                warn(
                    "NEEDS_REFERENCE",
                    f"board {bid}: {uid} has no reference (NEEDS_REFERENCE)",
                )

        # dialogue without voice
        dialogue = b.get("dialogue") or []
        if isinstance(dialogue, list):
            for dlg in dialogue:
                if not isinstance(dlg, dict):
                    fail("SCHEMA", f"board {bid}: dialogue entry must be a mapping")
                    continue
                cid = dlg.get("character")
                if cid and cid in mby:
                    if not mby[cid].get("voice"):
                        warn(
                            "VOICE",
                            f"board {bid}: dialogue for {cid} but character has no voice",
                        )

        # banned context phrases anywhere in board text
        for field_name, text in collect_text_fields(b):
            low = text.lower()
            for phrase in BANNED_CONTEXT_PHRASES:
                if phrase in low:
                    fail(
                        "CONTEXT_ISOLATION",
                        f"board {bid}: banned phrase '{phrase}' in {field_name}",
                    )

        # age markers in board-facing text when cast has character masters
        char_ids = board_character_ids(project, b)
        if char_ids:
            board_blob = " ".join(t for _, t in collect_text_fields(b) if _ != "derived")
            if AGE_MARKER_RE.search(board_blob):
                warn(
                    "AGE_MARKER",
                    f"board {bid}: age marker in board prompt text "
                    "(age belongs only in master t2i asset prompts)",
                )

        # beats — optional on auto-duration dialogue boards (action → continuous take)
        beats = b.get("beats")
        if beats is None:
            beats = []
        if not isinstance(beats, list):
            fail("SCHEMA", f"board {bid}: beats must be a list")
            continue

        has_action = isinstance(b.get("action"), str) and bool(
            str(b.get("action") or "").strip()
        )
        # multi-shot always requires authored beats + cuts (no continuous-take synthesis)
        if fmt == "multi-shot" and not beats:
            fail(
                "MULTI_SHOT",
                f"board {bid}: format multi-shot requires authored beats with "
                f"explicit cut/cut_type (continuous-take synthesis not allowed)",
            )
            continue
        if not beats and not (auto_duration and has_action) and not (
            has_dialogue and has_action and raw_duration is None
        ):
            # still allow dialogue+action without explicit auto flag path
            if not (has_dialogue and has_action):
                fail("BEATS", f"board {bid}: beats required")
                continue
        if not beats:
            # continuous-take path — nothing to tile-check
            continue

        multi_needs_cut = fmt == "multi-shot"
        has_cut = False
        try:
            ranges = []
            any_missing_t = False
            any_has_t = False
            untimed_count = 0
            for bi2, beat in enumerate(beats):
                if not isinstance(beat, dict):
                    fail("SCHEMA", f"board {bid}: beats[{bi2}] must be a mapping")
                    continue
                t = beat.get("t")
                shot = beat.get("shot")
                action = beat.get("action")
                label = f"beat[{bi2}]" if t is None else f"beat {t}"

                if t is None:
                    any_missing_t = True
                    untimed_count += 1
                else:
                    any_has_t = True
                    start, end = parse_beat_t(str(t))
                    ranges.append((start, end, beat))

                if not isinstance(shot, str) or not shot.strip():
                    fail(
                        "SCHEMA",
                        f"board {bid} {label}: shot is required non-empty string",
                    )
                    shot = ""
                if not isinstance(action, str) or not action.strip():
                    fail(
                        "SCHEMA",
                        f"board {bid} {label}: action is required non-empty string",
                    )
                    action = ""

                if beat.get("cut") or beat.get("cut_type"):
                    has_cut = True

                blob = f"{shot} {action}".lower()
                for w in SLOP_WORDS:
                    if re.search(rf"\b{re.escape(w)}\b", blob):
                        warn(
                            "SLOP",
                            f"board {bid} {label}: anti-slop word '{w}'",
                        )
                motions = count_motions(str(shot))
                if len(motions) > 1:
                    warn(
                        "MULTI_MOTION",
                        f"board {bid} {label}: multiple camera motions "
                        f"({', '.join(motions)})",
                    )
                if OPTICS_RE.search(str(shot)):
                    warn(
                        "OPTICS",
                        f"board {bid} {label}: mm/f-stop/ISO/lens-brand in shot — "
                        "prefer FOV-degrees language",
                    )

            if multi_needs_cut and not has_cut:
                fail(
                    "MULTI_SHOT",
                    f"board {bid}: format multi-shot requires explicit cut/cut_type on beats",
                )

            # Mixed timed + untimed lists are rejected (preserve explicit OR reject)
            if any_missing_t and any_has_t:
                fail(
                    "BEAT_TIMING",
                    f"board {bid}: mixed timed and untimed beats are not allowed "
                    f"(give every beat a t, or omit t on all beats)",
                )
                continue

            # Untimed beats need positive integer-second intervals → n <= duration
            if any_missing_t and not any_has_t:
                eff = duration if isinstance(duration, int) else 0
                if eff < 1:
                    eff = 0
                if untimed_count > eff:
                    fail(
                        "BEAT_TIMING",
                        f"board {bid}: {untimed_count} untimed beats cannot produce "
                        f"positive intervals in {eff}s (need duration >= beat count)",
                    )
                    continue
                # proportional distribution at build — skip tile checks
                continue

            # Beats must appear in chronological order in YAML — do not silently reorder.
            if ranges and any(
                ranges[i][0] > ranges[i + 1][0] for i in range(len(ranges) - 1)
            ):
                fail(
                    "BEAT_ORDER",
                    f"board {bid}: beats out of chronological order "
                    f"(starts: {', '.join(str(r[0]) for r in ranges)})",
                )
            elif ranges and isinstance(duration, int) and not isinstance(duration, bool):
                if ranges[0][0] != 0:
                    fail(
                        "BEAT_GAP",
                        f"board {bid}: beats must start at 0 (got {ranges[0][0]})",
                    )
                if ranges[-1][1] != duration:
                    fail(
                        "BEAT_GAP",
                        f"board {bid}: beats must end at duration {duration} "
                        f"(got {ranges[-1][1]})",
                    )
                for i in range(len(ranges) - 1):
                    _, end_i, _ = ranges[i]
                    start_j, _, _ = ranges[i + 1]
                    if start_j > end_i:
                        fail(
                            "BEAT_GAP",
                            f"board {bid}: gap between {end_i}s and {start_j}s",
                        )
                    elif start_j < end_i:
                        fail(
                            "BEAT_OVERLAP",
                            f"board {bid}: overlap between {end_i}s and {start_j}s",
                        )
                for start, end, _ in ranges:
                    if end <= start:
                        fail(
                            "BEATS",
                            f"board {bid}: beat end must be > start ({start}-{end})",
                        )

        except ValueError as e:
            fail("BEATS", f"board {bid}: {e}")
        except Exception as e:  # total validation — never traceback
            fail("SCHEMA", f"board {bid}: invalid schema ({e})")
            log_event("validate_schema_error", err=str(e), board=str(bid))

    return findings


def board_body_word_count(project: dict[str, Any], board: dict[str, Any]) -> int:
    """Word count of the board prompt excluding the global style prefix."""
    full = build_board_prompt(project, board)
    prefix = style_prefix(project)
    body = full
    if full.startswith(prefix):
        body = full[len(prefix) :]
    return word_count(body)


def validate_word_counts(
    project: dict[str, Any], findings: list[dict[str, str]]
) -> None:
    lo, hi = word_budget(project)
    for b in boards(project):
        try:
            wc = board_body_word_count(project, b)
        except Exception as e:
            msg = f"board {b.get('id')}: cannot assemble prompt for word count ({e})"
            findings.append({"level": "FAIL", "code": "SCHEMA", "msg": msg})
            log_event("validate_fail", err=msg, code="SCHEMA")
            continue
        duration = effective_duration(project, b)
        if not isinstance(duration, int) or duration < 1:
            continue
        if duration >= 20 and (wc < lo or wc > hi):
            msg = (
                f"board {b.get('id')}: word count {wc} outside {lo}–{hi} "
                f"for {duration}s board"
            )
            findings.append({"level": "WARN", "code": "WORD_COUNT", "msg": msg})
            log_event("validate_warn", err=msg, code="WORD_COUNT", words=wc)
        elif duration < 20 and wc < min(40, lo):
            msg = f"board {b.get('id')}: word count {wc} is very low for board prompt"
            findings.append({"level": "WARN", "code": "WORD_COUNT", "msg": msg})
            log_event("validate_warn", err=msg, code="WORD_COUNT", words=wc)


def validate_asset_prompt_lengths(
    project: dict[str, Any], findings: list[dict[str, str]]
) -> None:
    """WARN when assembled master/derived prompts exceed 2000 chars."""
    masters = master_by_id(project)
    for aid, a in masters.items():
        try:
            text = build_master_asset_prompt(project, a)
        except Exception:
            continue
        if len(text) > 2000:
            msg = f"asset {aid}: assembled prompt length {len(text)} exceeds 2000 characters"
            findings.append({"level": "WARN", "code": "PROMPT_LENGTH", "msg": msg})
            log_event("validate_warn", err=msg, code="PROMPT_LENGTH")
    for b in boards(project):
        for d in b.get("derived") or []:
            if not isinstance(d, dict) or not d.get("id"):
                continue
            try:
                text = build_derived_asset_prompt(project, d, masters)
            except Exception:
                continue
            if len(text) > 2000:
                msg = (
                    f"derived {d['id']}: assembled prompt length {len(text)} "
                    "exceeds 2000 characters"
                )
                findings.append({"level": "WARN", "code": "PROMPT_LENGTH", "msg": msg})
                log_event("validate_warn", err=msg, code="PROMPT_LENGTH")


def format_findings(findings: list[dict[str, str]]) -> str:
    if not findings:
        return "OK: no findings\n"
    lines = []
    for f in findings:
        lines.append(f"{f['level']}\t{f['code']}\t{f['msg']}")
    fails = sum(1 for f in findings if f["level"] == "FAIL")
    warns = sum(1 for f in findings if f["level"] == "WARN")
    lines.append(f"---\n{fails} FAIL, {warns} WARN")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# prompt assembly (deterministic templates)
# ---------------------------------------------------------------------------


def build_master_asset_prompt(project: dict[str, Any], asset: dict[str, Any]) -> str:
    if asset.get("prompt"):
        return str(asset["prompt"]).rstrip() + "\n"

    desc = str(asset.get("desc") or "").strip()
    atype = asset.get("type")
    ar = project.get("meta", {}).get("aspect_ratio") or "16:9"
    has_ref = bool(asset.get("reference"))

    if atype == "character":
        # Front full-body panel is HEADLESS so face is only invented in the close-up panel.
        if has_ref:
            body = (
                f"Using the provided reference photo of the person in Figure 1, create studio "
                f"photographs of the same real person in all three panels. Identity anchors "
                f"(verbatim): {desc}. Composition: three views in one row — (1) front full-body "
                f"HEADLESS (crop above shoulders; no face at small scale), (2) 45-degree "
                f"three-quarter face, (3) tight close-up face. The face appears only in panels "
                f"2 and 3. Identical lighting in all views. Flat, even studio lighting, "
                f"photorealistic portrait photography, plain light-grey background, no text "
                f"labels, one person only. Keep the face, bone structure, skin tone 100% "
                f"identical to Figure 1."
            )
        else:
            body = (
                f"Studio photographs of the same real person in all three panels: {desc}. "
                f"Neutral expression. Composition: three views in one row — (1) front full-body "
                f"HEADLESS (crop above shoulders; face must not appear in this panel), "
                f"(2) 45-degree three-quarter face, (3) tight close-up face only. Face appears "
                f"only in panels 2 and 3. Identical lighting in all views. Flat, even studio "
                f"lighting, photorealistic portrait photography, plain light-grey background, "
                f"no text labels, one person only."
            )
    elif atype == "product":
        if has_ref:
            body = (
                f"Using the provided product photo, create a product multi-view sheet "
                f"showing the exact same product from four angles: front, 3/4 left, "
                f"side, back. Product identity (verbatim): {desc}. Keep the logo text, "
                f"label layout, proportions, materials and colors completely unchanged "
                f"in every view. High-resolution studio packshot, three-point softbox "
                f"lighting, plain white background, no props, no added text, no hands."
            )
        else:
            body = (
                f"A high-resolution, studio-lit product photograph multi-view sheet of "
                f"{desc} on a plain white background. Four angles: front, 3/4 left, "
                f"side, back, same scale. Three-point softbox lighting. Ultra-realistic, "
                f"sharp focus on the label. No hands, no props, no added text."
            )
    elif atype == "location":
        body = (
            f"A photorealistic wide-angle establishing shot of {desc}, empty, no people. "
            f"Shot from a three-quarter angle with readable depth, consistent lighting. "
            f"Clearly readable layout with fixed landmarks. Aspect ratio {ar}."
        )
    elif atype == "prop":
        body = (
            f"Studio product-style still of prop: {desc}. Neutral light-grey background, "
            f"even lighting, sharp focus, no hands, single object only."
        )
    elif atype in NON_IMAGE_ASSET_TYPES:
        body = f"Non-image asset ({atype}): {desc}. Use reference file only; do not generate image."
    else:
        body = f"Reference asset ({atype}): {desc}."

    return body.rstrip() + "\n"


def build_derived_asset_prompt(
    project: dict[str, Any], derived: dict[str, Any], masters: dict[str, dict]
) -> str:
    base = str(derived.get("prompt") or "").strip()
    from_ids = list(derived.get("from") or [])
    lines = []
    for i, mid in enumerate(from_ids, start=1):
        m = masters.get(mid, {})
        role = m.get("type", "asset")
        desc = m.get("desc", mid)
        lines.append(f"Figure {i} ({role}): {desc}")
    header = "\n".join(lines)

    trait_bits = []
    for mid in from_ids:
        m = masters.get(mid, {})
        if m.get("type") in ("character", "product") and m.get("desc"):
            trait_bits.append(str(m["desc"]).strip())
    trait_block = ""
    if trait_bits:
        trait_block = "Trait lock (verbatim): " + " | ".join(trait_bits) + "\n"

    # Surgical edit template: CHANGE + PRESERVE EXACTLY (CAPS only here).
    # Identity lock is ALWAYS appended (never suppressed by the word 'unchanged').
    if "CHANGE:" in base and "PRESERVE EXACTLY:" in base:
        body = f"{base.rstrip()}\n{DERIVED_IDENTITY_LOCK}"
    else:
        body = (
            f"CHANGE:\n{base}\n\n"
            f"{PRESERVE_EXACTLY_BLOCK}\n"
            f"{DERIVED_IDENTITY_LOCK}"
        )

    return f"{header}\n{trait_block}{body}".rstrip() + "\n"


def slot_display_label(slot: str) -> str:
    """@Image1 → 'Image 1'; @Video2 → 'Video 2' (stable, deterministic)."""
    name = str(slot).lstrip("@")
    m = re.match(r"([A-Za-z]+)(\d+)$", name)
    if m:
        return f"{m.group(1)} {m.group(2)}"
    return name


def character_person_ref(
    project: dict[str, Any],
    board: dict[str, Any],
    character_id: str,
    *,
    out_dir: str = "out",
) -> str:
    """Resolve a character master to 'the person in Image N' via attachment order.

    Real faces are never named by logical asset id (SKILL.md).
    """
    for slot, uid, _role, _file in board_attachment_rows(
        project, board, out_dir=out_dir
    ):
        if uid == character_id:
            return f"the person in {slot_display_label(slot)}"
    return "the person"


def board_attachment_rows(
    project: dict[str, Any],
    board: dict[str, Any],
    *,
    out_dir: str = "out",
) -> list[tuple[str, str, str, str]]:
    """Return list of (slot, asset_id, role, file_or_needs) in uses order."""
    masters = master_by_id(project)
    derived_map = {
        d["id"]: d
        for d in (board.get("derived") or [])
        if isinstance(d, dict) and d.get("id")
    }
    rows: list[tuple[str, str, str, str]] = []
    img_n = 0
    vid_n = 0
    aud_n = 0
    for uid in board.get("uses") or []:
        if uid in masters:
            m = masters[uid]
            t = m.get("type")
            if t in ("audio",):
                aud_n += 1
                slot = f"@Audio{aud_n}"
                role = "audio timing"
                file_s = (
                    str(m["reference"])
                    if m.get("reference")
                    else "NEEDS_REFERENCE"
                )
            elif t == "video" or is_source_video_asset(m, str(uid)):
                vid_n += 1
                slot = f"@Video{vid_n}"
                role = "source video"
                file_s = (
                    str(m["reference"])
                    if m.get("reference")
                    else "NEEDS_REFERENCE"
                )
            elif t in ("motion",):
                vid_n += 1
                slot = f"@Video{vid_n}"
                role = (
                    "motion and camera only — do not inherit actor, clothing, "
                    "background, subtitles, or music"
                )
                file_s = (
                    str(m["reference"])
                    if m.get("reference")
                    else "NEEDS_REFERENCE"
                )
            else:
                img_n += 1
                slot = f"@Image{img_n}"
                role_map = {
                    "character": "face, hair, and wardrobe identity",
                    "product": "product geometry, logo, and materials",
                    "location": "interior layout and lighting",
                    "prop": "prop identity",
                    "map": "layout map",
                }
                role = role_map.get(t, "reference")
                # Prefer generated master sheet path; flag NEEDS_REFERENCE when no source yet
                gen = out_asset_path(uid, out_dir)
                if m.get("reference") or t in ("location", "prop", "map"):
                    file_s = gen
                else:
                    # character/product without reference still gets planned path
                    file_s = f"{gen}|NEEDS_REFERENCE"
            rows.append((slot, uid, role, file_s))
        elif uid in derived_map:
            img_n += 1
            slot = f"@Image{img_n}"
            rows.append(
                (
                    slot,
                    uid,
                    "board start frame / state",
                    out_asset_path(uid, out_dir),
                )
            )
        else:
            img_n += 1
            rows.append((f"@Image{img_n}", uid, "unknown", "NEEDS_REFERENCE"))
    return rows


def one_sentence_summary(board: dict[str, Any]) -> str:
    chars = (board.get("characters") or "Subject").split("—")[0].strip()
    scene = (board.get("scene") or "scene").strip()
    scene_short = scene.split(".")[0].strip()
    first_beat = ""
    beats = board.get("beats") or []
    if beats and isinstance(beats[0], dict):
        first_beat = str(beats[0].get("action") or "").split(".")[0].strip()
    elif board.get("action"):
        first_beat = str(board.get("action") or "").split(".")[0].strip()
    elif board_has_dialogue(board):
        lines = board_dialogue_lines(board)
        if lines:
            first_beat = f'says "{lines[0][1][:40]}"'
    return f"{chars} in {scene_short}: {first_beat}.".replace("..", ".")


def mode_instruction(mode: str) -> str | None:
    if mode == "EXTEND":
        return (
            "Mode EXTEND: continue directly from the attached source video @Video1. "
            "Preserve identity, wardrobe, lighting, and screen direction from the last frame; "
            "extend action forward without restarting the scene."
        )
    if mode == "REGION_EDIT":
        return (
            "Mode REGION_EDIT: edit only the specified region of the attached source video "
            "@Video1. Everything outside the edit region stays pixel-stable; change only "
            "the named region."
        )
    if mode == "TIMESTAMP_EDIT":
        return (
            "Mode TIMESTAMP_EDIT: rewrite only the specified timestamp range of the attached "
            "source video @Video1. Frames outside the range remain unchanged."
        )
    if mode == "CAMERA_EDIT":
        return (
            "Mode CAMERA_EDIT: re-camera the attached source video @Video1 only. "
            "Actors, wardrobe, props, and environment stay identical; change camera path only."
        )
    return None


def build_board_prompt(
    project: dict[str, Any],
    board: dict[str, Any],
    *,
    out_dir: str = "out",
) -> str:
    # Field-verified pt-BR talking-head V6: minimal Chinese wrapper, no legacy boilerplate.
    if uses_ptbr_talking_head_v6(project, board):
        return build_ptbr_talking_head_v6_prompt(
            project, board, out_dir=out_dir
        )

    prefix = style_prefix(project)
    parts: list[str] = [prefix, ""]

    override = board.get("override")
    if override:
        parts.append(f"Scene override: {str(override).strip()}")
        parts.append("")

    # Format line (prompt-level only — mode/duration live in runbook UI params)
    fmt = board.get("format") or "single-take"
    if fmt == "multi-shot":
        parts.append("Multi-shot sequence. Real-time motion. Explicit cuts as marked in beats.")
    else:
        parts.append("Single continuous take. Real-time motion.")
    parts.append("")

    mode = board.get("mode") or "R2V"
    mode_line = mode_instruction(str(mode))
    if mode_line:
        parts.append(mode_line)
        parts.append("")

    face_n = board_face_count(project, board)
    duration = effective_duration(project, board) or MAX_BOARD_DURATION
    parts.append("SCENE CONTEXT")
    if face_n == 0:
        parts.append(
            f"EXACT 0 faces — no people in frame. NO DUPLICATES: "
            f"{one_sentence_summary(board)} Duration {duration}s."
        )
    else:
        parts.append(
            f"EXACT {face_n} CHARACTER{'S' if face_n != 1 else ''} — NO DUPLICATES: "
            f"{one_sentence_summary(board)} Duration {duration}s."
        )
    parts.append("")

    # ACTIVE REFERENCES with named roles — only assets actually in uses
    parts.append("ACTIVE REFERENCES")
    rows = board_attachment_rows(project, board, out_dir=out_dir)
    for slot, _uid, role, _file_s in rows:
        # Slot + role only — never leak logical @asset_id or file paths into prompts
        # (executor attaches by asset_name_in_ui from the Projects panel).
        parts.append(f"{slot} defines {role}.")
    parts.append(
        "Do not inherit unrelated wardrobe, logos, backgrounds, subtitles, or music "
        "from any attachment beyond its stated role."
    )
    parts.append("")

    masters = master_by_id(project)

    # Character lines: person-in-Image-N + anchors + 100% matches reference
    char_ids = board_character_ids(project, board)
    for cid in char_ids:
        m = masters.get(cid, {})
        anchors = strip_age_from_desc(str(m.get("desc") or cid))
        if m.get("reference") or True:
            person = character_person_ref(project, board, cid, out_dir=out_dir)
            parts.append(
                f"{person}: {anchors} ... 100% matches the reference."
            )
    if char_ids:
        parts.append("")

    if board.get("characters"):
        parts.append(f"Characters: {board['characters']}")
    if board.get("scene"):
        parts.append(f"Scene: {board['scene']}")

    # Acting paragraph after Scene; open with person-in-Image-N (never @asset_id)
    acting = board.get("acting")
    if acting:
        acting_s = str(acting).strip()
        # Longest id first so @char_ann does not match inside @char_anna
        for cid in sorted(char_ids, key=len, reverse=True):
            ref = character_person_ref(project, board, cid, out_dir=out_dir)
            acting_s = re.sub(
                rf"@{re.escape(cid)}(?![A-Za-z0-9_])",
                ref,
                acting_s,
            )
        if char_ids:
            refs = [
                character_person_ref(project, board, cid, out_dir=out_dir)
                for cid in char_ids
            ]
            # Accept acting already starting with ANY resolved character ref
            if not any(acting_s.startswith(r) for r in refs):
                acting_s = f"{refs[0]} — {acting_s}"
        parts.append(f"Acting: {acting_s}")

    locks = board.get("locks") or []
    if locks:
        parts.append("Continuity locks: " + "; ".join(str(x) for x in locks))
    parts.append("")

    # SPEECH block — official BR-PT formula + talking-head guardrails
    if board_has_dialogue(board):
        pace = board_pace(board)
        delivery = PACE_DELIVERY.get(pace, PACE_DELIVERY["normal"])
        parts.append("SPEECH")
        parts.append("Dialogue language: Brazilian Portuguese.")
        parts.append(
            "Accent guardrail: neutral Brazilian Portuguese accent — "
            "NOT European Portuguese, no foreign accent."
        )
        parts.append(f"Delivery: {delivery}.")
        if is_talking_head(board):
            parts.append(
                "Speech-only: no chat UI, no captions, no subtitles, no slides, "
                "no on-screen text, no interface overlays."
            )
            parts.append("Speaker speaks continuously; no dead air.")
        # Iterate dialogue entries by index so repeated lines keep their own cues
        for dlg in board.get("dialogue") or []:
            if not isinstance(dlg, dict):
                continue
            line = str(dlg.get("line") or "").strip()
            if not line:
                continue
            cid = str(dlg.get("character") or "speaker")
            # Bind speech to attachment slot (Image N), never bare name (SKILL.md)
            if cid in masters and masters[cid].get("type") == "character":
                speaker = character_person_ref(
                    project, board, cid, out_dir=out_dir
                )
            else:
                speaker = speaker_display_name(project, cid)
            parts.append(
                f"{speaker} says in natural, conversational Brazilian Portuguese: {{{line}}}"
            )
            voice = ""
            if cid in masters and masters[cid].get("voice"):
                voice = str(masters[cid]["voice"]).strip()
            elif dlg.get("voice"):
                voice = str(dlg["voice"]).strip()
            act = str(dlg.get("action") or "").strip()
            reaction = str(dlg.get("reaction") or "").strip()
            bits = []
            if voice:
                bits.append(f"voice: {voice}")
            if act:
                bits.append(act)
            if reaction:
                bits.append(reaction)
            if bits:
                person = character_person_ref(
                    project, board, cid, out_dir=out_dir
                )
                parts.append(f"{person} performance: " + " → ".join(bits))
        parts.append("")

    # GEO SPATIAL LAYOUT from map_ assets (paste desc unchanged)
    map_ids = [
        uid
        for uid in (board.get("uses") or [])
        if uid in masters and masters[uid].get("type") == "map"
    ]
    if map_ids:
        parts.append("GEO SPATIAL LAYOUT")
        for mid in map_ids:
            parts.append(str(masters[mid].get("desc") or mid).strip())
        parts.append("")

    # FIRST FRAME BLOCKING + opener_wide
    opener = board.get("opener_wide")
    if opener is None:
        # talking-head: skip wide opener so speech starts immediately
        opener = not is_talking_head(board)
    parts.append("FIRST FRAME BLOCKING")
    if opener:
        parts.append(
            "Opener (~1s): wide position-fixing hold — who stands where, landmarks fixed, "
            "no dialogue action yet; then the authored first beat continues."
        )
    else:
        parts.append("First frame matches the authored first beat blocking.")
    parts.append("")

    resolved_beats = resolve_board_beats(project, board)
    for beat in resolved_beats:
        if not isinstance(beat, dict):
            continue
        start, end = parse_beat_t(str(beat["t"]))
        shot = str(beat.get("shot") or "").strip()
        action = str(beat.get("action") or "").strip()
        cut = beat.get("cut") or beat.get("cut_type")
        cut_bit = f" [{cut}]" if cut else ""
        if opener and start == 0 and action:
            action = (
                f"~1s wide position-fixing hold, then "
                f"{action[0].lower() + action[1:] if action else action}"
            )
        parts.append(f"{format_beat_range(start, end)}: {shot}{cut_bit}: {action}")
    parts.append("")

    # Audio section — diegetic SFX; dialogue already in SPEECH block
    dialogue = board.get("dialogue") or []
    audio = board.get("audio") or "diegetic environmental SFX only"
    audio_parts = [str(audio).rstrip(".")]
    if isinstance(dialogue, list) and dialogue and not board_has_dialogue(board):
        # defensive: empty lines only
        pass
    elif isinstance(dialogue, list) and dialogue:
        # keep voice tags in audio for operators who scan the Audio line
        for dlg in dialogue:
            if not isinstance(dlg, dict):
                continue
            cid = str(dlg.get("character") or "")
            voice = ""
            if cid in masters and masters[cid].get("voice"):
                voice = str(masters[cid]["voice"]).strip()
            elif dlg.get("voice"):
                voice = str(dlg["voice"]).strip()
            line = str(dlg.get("line") or "").strip()
            if voice and line:
                person = character_person_ref(
                    project, board, cid, out_dir=out_dir
                )
                audio_parts.append(f"{person} voice (verbatim): {voice}")
        for cid in char_ids:
            m = masters.get(cid, {})
            if m.get("voice") and str(m["voice"]) not in " ".join(audio_parts):
                if re.search(r"dialog|dialogue|says|speak|line", str(audio), re.I):
                    person = character_person_ref(
                        project, board, cid, out_dir=out_dir
                    )
                    audio_parts.append(f"{person} voice (verbatim): {m['voice']}")

    # has attached audio track?
    has_audio_track = any(
        uid in masters and masters[uid].get("type") == "audio"
        for uid in (board.get("uses") or [])
    )
    audio_line = ". ".join(audio_parts)
    if not has_audio_track:
        if "SFX only" not in audio_line:
            audio_line = audio_line.rstrip(".") + ". SFX only. No music."
        elif "No music" not in audio_line:
            audio_line = audio_line.rstrip(".") + ". No music."
    if "no subtitle" not in audio_line.lower():
        audio_line = audio_line.rstrip(".") + ". No subtitles."
    parts.append(f"Audio: {audio_line}")
    parts.append("")

    # Consistency block — canonical master desc of every master used by the board
    # Characters → person-in-Image-N; non-characters drop @uid, keep (type): desc
    master_descs = []
    for uid in board.get("uses") or []:
        if uid in masters:
            m = masters[uid]
            d = str(m.get("desc") or "").strip()
            if not d:
                continue
            atype = m.get("type")
            if atype == "character":
                person = character_person_ref(
                    project, board, uid, out_dir=out_dir
                )
                master_descs.append(f"{person} ({atype}): {d}")
            else:
                master_descs.append(f"({atype}): {d}")
    lock_bits = "; ".join(str(x) for x in locks) if locks else "exact counts as declared"
    parts.append("Maintain consistency:")
    if master_descs:
        parts.append("Canonical identity (verbatim from masters):")
        for md in master_descs:
            parts.append(f"- {md}")
    if face_n == 0:
        face_lock = "EXACT 0 faces — no people in frame."
    else:
        face_lock = (
            f"EXACT {face_n} face{'s' if face_n != 1 else ''} — no extras."
        )
    parts.append(
        f"Keep Characters and Continuity locks unchanged ({lock_bits}). "
        f"{face_lock} "
        f"Do not introduce extra people, duplicate props, text, or logos."
    )
    parts.append("")

    return "\n".join(parts)


# ---------------------------------------------------------------------------
# manifest / runbook / html
# ---------------------------------------------------------------------------


def build_manifest(project: dict[str, Any]) -> dict[str, Any]:
    masters = master_assets(project)
    board_list = boards(project)
    assets_out: dict[str, Any] = {}
    for a in sorted(masters, key=lambda x: x["id"]):
        used_by = sorted(
            (
                b["id"]
                for b in board_list
                if a["id"] in (b.get("uses") or [])
                or any(
                    a["id"] in (d.get("from") or [])
                    for d in (b.get("derived") or [])
                    if isinstance(d, dict)
                )
            ),
            key=board_sort_key,
        )
        status = "PROMPT_READY"
        if a.get("type") in ("character", "product") and not a.get("reference"):
            status = "NEEDS_REFERENCE"
        elif a.get("reference"):
            status = "HAS_REFERENCE"
        if a.get("type") in NON_IMAGE_ASSET_TYPES:
            status = "REFERENCE_ONLY" if a.get("reference") else "NEEDS_REFERENCE"
        assets_out[a["id"]] = {
            "boards": used_by,
            "desc": a.get("desc") or "",
            "reference": a.get("reference"),
            "status": status,
            "surface": a.get("surface") or (
                "nano-banana-pro" if a.get("type") in IMAGE_ASSET_TYPES else None
            ),
            "type": a.get("type"),
            "voice": a.get("voice"),
        }
    for b in board_list:
        for d in b.get("derived") or []:
            if not isinstance(d, dict):
                continue
            did = d["id"]
            assets_out[did] = {
                "boards": [b["id"]],
                "desc": d.get("prompt") or "",
                "from": list(d.get("from") or []),
                "reference": None,
                "status": "DERIVED",
                "type": "derived",
            }
    boards_out: dict[str, Any] = {}
    for b in sorted(board_list, key=board_sort_key):
        boards_out[b["id"]] = {
            "duration": effective_duration(project, b),
            "duration_source": (
                "explicit"
                if isinstance(b.get("duration"), int)
                and not isinstance(b.get("duration"), bool)
                else ("speech" if board_has_dialogue(b) else "missing")
            ),
            "mode": b.get("mode"),
            "pace": board_pace(b) if board_has_dialogue(b) else None,
            "reuse": board_reuse_mode(b),
            "surface": b.get("surface") or DEFAULT_BOARD_SURFACE,
            "uses": list(b.get("uses") or []),
        }
    return {
        "assets": assets_out,
        "boards": boards_out,
        "meta": {
            "aspect_ratio": project.get("meta", {}).get("aspect_ratio"),
            "platform": project.get("meta", {}).get("platform") or "higgsfield",
            "seedance_prompt_profile": seedance_prompt_profile(project),
            "title": project.get("meta", {}).get("title"),
            "word_budget": list(word_budget(project)),
        },
        "style_prefix": style_prefix(project),
    }


def board_accept_checks(project: dict[str, Any], board: dict[str, Any]) -> list[str]:
    face_n = board_face_count(project, board)
    locks = [str(x) for x in (board.get("locks") or [])]
    if face_n == 0:
        face_check = "0 faces only"
        people_check = "no people"
    elif face_n == 1:
        face_check = "one face only"
        people_check = None
    else:
        face_check = f"{face_n} faces only"
        people_check = None
    checks = [
        "wardrobe matches master",
        "logo unchanged",
        face_check,
        "no subtitles",
    ]
    if people_check:
        checks.append(people_check)
    # include lock-derived exact counts when present
    for lock in locks:
        low = lock.lower()
        if "only" in low and lock not in checks:
            checks.append(lock)
    return checks


def build_runbook(
    project: dict[str, Any],
    board_prompts: dict[str, str],
    asset_prompts: dict[str, str],
    *,
    out_dir: str = "out",
) -> dict[str, Any]:
    steps: list[dict[str, Any]] = []
    masters = master_by_id(project)
    ar = project.get("meta", {}).get("aspect_ratio") or "16:9"
    out_s = out_dir.rstrip("/")
    title = project.get("meta", {}).get("title") or "untitled"

    # 1) project-first — create/name Cinema Studio project before any generation
    steps.append(
        {
            "accept": [
                "project created and named",
                "project slug/URL recorded in state.json",
            ],
            "attachments": [],
            "depends_on": [],
            "id": "project_create",
            "kind": "project",
            "params": {
                "name": title,
                "record_fields": ["project_url", "project_slug"],
            },
            "prompt": (
                f"Create and name a Cinema Studio project: {title}. "
                "Enter Cinema Studio via the top menu item (not a direct /generate URL). "
                "Record project_url and project_slug into state.json before any generation."
            ),
            "retake_note": "Do not generate assets until the project exists and URL is saved.",
            "save_as": None,
            "surface": "cinema-studio",
        }
    )
    project_step_id = "project_create"

    master_step_ids: dict[str, str] = {}
    for aid in sorted(masters.keys()):
        a = masters[aid]
        atype = a.get("type")
        # audio/motion are reference-only — no Nano Banana step
        if atype in NON_IMAGE_ASSET_TYPES:
            continue
        sid = f"master_{aid}"
        master_step_ids[aid] = sid
        attachments: list[str] = []
        if a.get("reference"):
            attachments = [str(a["reference"])]
        accept = ["one identity only", "neutral background", "sharp readable detail"]
        if atype == "character":
            accept = ["one face only", "three views consistent", "neutral background"]
        elif atype == "product":
            accept = ["logo unchanged", "geometry unchanged", "no hands"]
        elif atype == "location":
            accept = ["empty no people", "readable landmarks"]
        surface = a.get("surface") or "nano-banana-pro"
        note = (
            "after 10-15 failed takes simplify the SHOT, not the words. " + NSFW_POLICY
        )
        # Generation is the step UI path itself — post_actions = record/reuse only
        post: list[str] = []
        if surface in ("soul-2.0", "soul-cinema"):
            post.append("Reuse the same Soul ID across related character generations.")
        post.append("Record asset_name_in_ui in state.json for this asset.")
        steps.append(
            {
                "accept": accept,
                "attachments": attachments,
                "depends_on": [project_step_id],
                "id": sid,
                "kind": "master",
                "params": {
                    "aspect_ratio": ar,
                    "quantity": "1/4",
                    "resolution": "2k",
                },
                "post_actions": post,
                "prompt": asset_prompts[aid],
                "retake_note": note,
                "save_as": out_asset_path(aid, out_s),
                "surface": surface,
            }
        )

    derived_step_ids: dict[str, str] = {}
    for b in sorted(boards(project), key=board_sort_key):
        # reuse: master → never generate/attach derived (validate also FAILs)
        if board_reuse_mode(b) != "derived":
            continue
        for d in b.get("derived") or []:
            if not isinstance(d, dict) or not d.get("id"):
                continue
            did = d["id"]
            sid = f"derived_{did}"
            derived_step_ids[did] = sid
            from_ids = list(d.get("from") or [])
            attachments = []
            depends = [project_step_id]
            for mid in from_ids:
                # always consume generated master sheet, not raw user reference
                attachments.append(out_asset_path(mid, out_s))
                if mid in master_step_ids:
                    depends.append(master_step_ids[mid])
            steps.append(
                {
                    "accept": [
                        "identity matches master",
                        "logo/face unchanged",
                        "single axis change only",
                    ],
                    "attachments": attachments,
                    "depends_on": depends,
                    "id": sid,
                    "kind": "derived",
                    "params": {
                        "aspect_ratio": ar,
                        "quantity": "1/4",
                        "resolution": "2k",
                    },
                    "post_actions": [
                        "Record asset_name_in_ui in state.json for this asset.",
                    ],
                    "prompt": asset_prompts[did],
                    "retake_note": (
                        "after 10-15 failed takes simplify the SHOT, not the words. "
                        + NSFW_POLICY
                    ),
                    "save_as": out_asset_path(did, out_s),
                    "surface": "nano-banana-pro",
                }
            )

    # Single check-eligibility step before the first board video
    asset_deps = list(master_step_ids.values()) + list(derived_step_ids.values())
    if not asset_deps:
        asset_deps = [project_step_id]
    steps.append(
        {
            "accept": [
                "masters eligible",
                "no IP error on Generate",
            ],
            "attachments": [],
            "depends_on": asset_deps,
            "id": "check_eligibility",
            "kind": "check_eligibility",
            "params": {"once_per_project": True},
            "prompt": (
                "Open Image Generations > Check eligibility. Validate project masters "
                "once before the first board video. Clicking Generate without eligibility "
                "produces an IP error and creates no job."
            ),
            "retake_note": "Run exactly once per project; do not skip.",
            "save_as": None,
            "surface": "cinema-studio",
        }
    )
    eligibility_id = "check_eligibility"

    for b in sorted(boards(project), key=board_sort_key):
        bid = b["id"]
        sid = f"board_{bid}"
        surface = b.get("surface") or DEFAULT_BOARD_SURFACE
        depends: list[str] = [eligibility_id]
        attachments: list[str] = []
        # Byte-match prompt Figure/@Image order via the same ordered rows
        for slot, uid, role, file_s in board_attachment_rows(
            project, b, out_dir=out_s
        ):
            path = file_s.split("|", 1)[0]
            if path and path != "NEEDS_REFERENCE":
                attachments.append(path)
            if uid in derived_step_ids:
                if derived_step_ids[uid] not in depends:
                    depends.append(derived_step_ids[uid])
            elif uid in master_step_ids:
                if master_step_ids[uid] not in depends:
                    depends.append(master_step_ids[uid])

        # COMPUTED per-board duration — never a global project value
        # surface identifies the UI; model is what the operator verifies in the UI
        dur = effective_duration(project, b)
        if surface == "cinema-studio":
            params: dict[str, Any] = {
                "duration": dur,
                "model": "Seedance 2.5",
                "resolution": "720p",
                "aspect_ratio": ar,
            }
        elif surface == "seedance-2.5":
            # Direct Seedance 2.5 (/ai/video?model=seedance_2_5) — field-verified V6 path
            params = {
                "aspect_ratio": ar,
                "audio": "native/on",  # fixed surface capability (not UI switch)
                "duration": dur,
                "model": "Seedance 2.5",
                "prompt_enhancer": "On",
                "resolution": "720p",
            }
        else:
            params = {
                "duration": dur,
                "model": "seedance-2.5",
            }
        mode = b.get("mode")
        if mode:
            params["mode"] = mode
        if board_has_dialogue(b):
            params["pace"] = board_pace(b)

        accept = board_accept_checks(project, b)
        accept.append(NSFW_POLICY)

        step_out: dict[str, Any] = {
            "accept": accept,
            "attachments": attachments,
            "depends_on": depends,
            "id": sid,
            "kind": "board_video",
            "params": params,
            "prompt": board_prompts[bid],
            "retake_note": (
                "after 10-15 failed takes simplify the SHOT, not the words. "
                + NSFW_POLICY
            ),
            "save_as": out_render_path(bid, out_s),
            "surface": surface,
        }
        if uses_ptbr_talking_head_v6(project, b):
            step_out["prompt_profile"] = SEEDANCE_PROMPT_PROFILE_PTBR_TALKING_HEAD_V6
        steps.append(step_out)

    return {
        "concurrency": {
            "credits": "N concurrent jobs with explicit cost authorization",
            "unlimited": "1 job at a time (plan rule — do not open parallel tabs)",
        },
        "operator_notes": [
            "Run scripts/run_higgsfield.sh; Patchright uses one persistent logged-in Chromium profile. "
            "If logged out: STOP and tell the human — never attempt login.",
            "Single persistent browser tab — do not open 8 tabs for concurrency.",
            'Prompt editor is the textbox tagged by the driver as [data-dsc="prompt"]; do not use ordinal textbox locators.',
            "Verify model text + aria-checked on duration/Unlimited switches immediately before each Generate.",
            "Before clicking Generate: write started_at (ISO-8601 UTC) on the step in state.json. "
            "On terminal status: write finished_at + status + note.",
            "Screenshots only on failure — prefer attribute checks (aria-checked, visible text).",
            "Set duration PER BOARD in the UI from step params.duration (never a global project value).",
            f"Assets: {ASSET_IMAGE_TAB_ACTION}. "
            "Generation is the step UI path itself; post_actions are record/reuse only.",
            NSFW_POLICY,
            f"NSFW retry prompt (paste verbatim on the one allowed retry): {BENIGN_CONTENT_LOCK}",
        ],
        "platform": "higgsfield",
        "steps": steps,
        "title": title,
    }


def render_runbook_md(runbook: dict[str, Any]) -> str:
    # state.json lives next to the runbook (same output root) — never hard-code out/
    lines = [
        f"# Higgsfield runbook — {runbook.get('title') or 'untitled'}",
        "",
        "Operator: Patchright `scripts/higgsfield_driver.py` via `scripts/run_higgsfield.sh`. Paste prompts **verbatim**. Do not invent content.",
        "Login to higgsfield.ai is assumed. Update `state.json` after each step "
        "(same directory as this runbook).",
        "",
        "## Surfaces",
        "",
        "- `nano-banana-pro` → project **Image** tab (Nano Banana Pro, 2K, quantity 1/4)",
        "- `soul-2.0` / `soul-cinema` → Higgsfield Soul character pages; reuse the same Soul ID",
        "- `seedance-2.5` → `/ai/video?model=seedance_2_5` (4–30s; house cap 25s)",
        "- `cinema-studio` → enter via top menu; Seedance 2.5 field-verified at 25s / 720p / 16:9",
        "",
        "## Operator rules (field-verified)",
        "",
    ]
    for note in runbook.get("operator_notes") or []:
        lines.append(f"- {note}")
    lines.append("")
    lines.append("## Concurrency")
    lines.append("")
    conc = runbook.get("concurrency") or {}
    lines.append(
        f"- **Unlimited:** {conc.get('unlimited', '1 job at a time')}"
    )
    lines.append(
        f"- **Credits:** {conc.get('credits', 'N concurrent with cost authorization')}"
    )
    lines.append("")
    lines.append("## NSFW policy")
    lines.append("")
    lines.append(f"- {NSFW_POLICY}")
    lines.append(
        f"- On the one allowed retry, append this exact lock to the prompt "
        f"(do not invent a modification):"
    )
    lines.append("")
    lines.append("```")
    lines.append(BENIGN_CONTENT_LOCK)
    lines.append("```")
    lines.append("")
    lines.append("## Operator loop (state.json timestamps)")
    lines.append("")
    lines.append(
        "- **Before Generate:** set step `status` to `generating` and write "
        "`started_at` (ISO-8601 UTC, e.g. `2026-08-07T12:00:00Z`)."
    )
    lines.append(
        "- **On terminal status:** write `finished_at` + `status` (`done`|`failed`) + `note`; "
        "increment `takes` each attempt."
    )
    lines.append(
        "- Live progress: open `monitor.html` via `shotlist.py serve <out_dir>` "
        "(polls state.json every 3s)."
    )
    lines.append("")
    lines.append("## Browser session")
    lines.append("")
    lines.append(
        "- Patchright launches one persistent logged-in Chromium profile (headful under Xvfb when needed)."
    )
    lines.append(
        "- If logged out: **STOP** and tell the human — never attempt login."
    )
    lines.append("")
    lines.append("## Retake circuit breaker")
    lines.append("")
    lines.append(
        "After 10-15 failed takes simplify the SHOT, not the words. Track `takes` in state.json."
    )
    lines.append("")
    lines.append("## Steps (ordered)")
    lines.append("")
    for i, s in enumerate(runbook["steps"], start=1):
        lines.append(f"### {i}. `{s['id']}` — {s['kind']} ({s['surface']})")
        lines.append("")
        if s.get("save_as"):
            lines.append(f"- **save_as:** `{s['save_as']}`")
        lines.append(f"- **depends_on:** {', '.join(s['depends_on']) or '(none)'}")
        lines.append(f"- **params:** `{json.dumps(s['params'], sort_keys=True)}`")
        if s.get("retake_note"):
            lines.append(f"- **retake:** {s['retake_note']}")
        if s.get("attachments"):
            lines.append("- **upload order:**")
            for j, att in enumerate(s["attachments"], start=1):
                lines.append(f"  {j}. `{att}`")
        if s.get("post_actions"):
            lines.append(
                f"- **after generate:** {', '.join(str(x) for x in s['post_actions'] if x)}"
            )
        lines.append(f"- **accept:** {'; '.join(s.get('accept') or [])}")
        lines.append("")
        lines.append("**Prompt (paste verbatim):**")
        lines.append("")
        lines.append("```")
        lines.append((s.get("prompt") or "").rstrip("\n"))
        lines.append("```")
        lines.append("")
        surface = s.get("surface") or ""
        kind = s.get("kind") or ""
        if kind == "project":
            lines.append(
                "UI path: top menu → Cinema Studio → create/name project → "
                "record project_url + project_slug in state.json. "
                "Do not use a bare /generate URL."
            )
        elif kind == "check_eligibility":
            lines.append(
                "UI path: Image Generations → Check eligibility (once per project) → "
                "confirm masters pass before first board Generate."
            )
        elif kind == "master":
            if surface in ("soul-2.0", "soul-cinema"):
                lines.append(
                    f"UI path: Soul ({surface}) → create/reuse Soul ID → paste prompt → "
                    "attach refs if any → set quantity 1/4 → verify model text + "
                    "aria-checked → Generate → download PNG. "
                    "Reuse the same Soul ID for this character. "
                    "Record asset_name_in_ui."
                )
            else:
                lines.append(
                    "UI path: project Image tab → model Nano Banana Pro → 2K → "
                    "quantity 1/4 → paste prompt → attach refs if any → "
                    "verify model text + aria-checked → Generate → download PNG. "
                    "Reuse via project asset selector (not Save to Elements). "
                    "Record asset_name_in_ui."
                )
        elif kind == "derived":
            lines.append(
                "UI path: project Image tab → Nano Banana Pro edit/compose with "
                "attachments in listed order (Figure 1 = first file) → quantity 1/4 → "
                "paste prompt → verify model + aria-checked → Generate → download. "
                "Record asset_name_in_ui."
            )
        elif kind == "board_video":
            dur = (s.get("params") or {}).get("duration")
            if surface == "cinema-studio":
                lines.append(
                    f"UI path: Cinema Studio project (Video mode) → attach project assets "
                    f"in listed order as Image 1..N → paste full prompt into the driver-tagged "
                    f'textbox ([data-dsc="prompt"]) → set duration={dur}s (this board only) → '
                    f"verify model text + aria-checked on Unlimited/duration → Generate → "
                    f"download MP4 to save_as. Unlimited = 1 job at a time."
                )
            else:
                lines.append(
                    f"UI path: Video → model Seedance 2.5 → attach assets in order → "
                    f"paste full prompt into the driver-tagged textbox → "
                    f"set duration={dur}s / mode in UI (not in paste block) → "
                    f"verify model + aria-checked → Generate → download MP4 to save_as."
                )
        lines.append("")
    lines.append("## Resume")
    lines.append("")
    lines.append(
        "Read `state.json` (same directory as this runbook). Skip steps with status `done`. "
        "On failed accept-check: set status `failed` with finished_at + note; do not rewrite the prompt. "
        "NSFW false positive: one retry appending the exact benign-content lock above, then mark failed. "
        "Write started_at before Generate; finished_at + status + note at terminal state. "
        "Increment `takes` each attempt; after 10-15 failures simplify the SHOT, not the words. "
        "Screenshots only on failure. Use the Patchright runner; never attempt login."
    )
    lines.append("")
    return "\n".join(lines)


def html_escape(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def build_shotlist_html(
    project: dict[str, Any],
    board_prompts: dict[str, str],
    asset_prompts: dict[str, str],
    manifest: dict[str, Any],
) -> str:
    title = html_escape(str(project.get("meta", {}).get("title") or "Shotlist"))
    prefix = style_prefix(project)
    asset_blocks = []
    for aid in sorted(asset_prompts.keys()):
        status = manifest["assets"].get(aid, {}).get("status", "")
        body = html_escape(asset_prompts[aid])
        asset_blocks.append(
            f"""<div class="asset-card" data-id="{html_escape(aid)}">
  <div class="asset-head">
    <label><input type="checkbox" data-key="asset-{html_escape(aid)}"> <code>{html_escape(aid)}</code></label>
    <span class="status">{html_escape(str(status))}</span>
    <button type="button" class="copy-btn" data-target="asset-pre-{html_escape(aid)}">Copy</button>
  </div>
  <pre id="asset-pre-{html_escape(aid)}" class="prompt">{body}</pre>
</div>"""
        )

    board_blocks = []
    for bid in sorted(board_prompts.keys(), key=board_sort_key):
        b = next(x for x in boards(project) if x["id"] == bid)
        body = html_escape(board_prompts[bid])
        board_blocks.append(
            f"""<div class="board-card" data-id="{html_escape(bid)}">
  <div class="board-head">
    <label><input type="checkbox" data-key="board-{html_escape(bid)}"> <span class="board-id">{html_escape(bid)}</span></label>
    <span class="meta">{html_escape(str(b.get('mode')))} · {html_escape(str(effective_duration(project, b)))}s · {html_escape(str(b.get('surface') or DEFAULT_BOARD_SURFACE))}</span>
    <button type="button" class="copy-btn" data-target="board-pre-{html_escape(bid)}">Copy</button>
  </div>
  <p class="scene-line">{html_escape(str(b.get('scene') or ''))}</p>
  <pre id="board-pre-{html_escape(bid)}" class="prompt">{body}</pre>
</div>"""
        )

    manifest_json = html_escape(json.dumps(manifest, sort_keys=True, indent=2))

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{title} — Seedance Shotlist</title>
<style>
:root {{
  --bg: #0e0e10;
  --panel: #17171a;
  --panel-2: #1d1d21;
  --border: #2a2a30;
  --text: #e8e8ea;
  --text-dim: #9a9aa2;
  --accent: #d4a259;
  --done: #4ade80;
  --err: #f87171;
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, sans-serif;
  line-height: 1.5;
  padding: 32px 24px 80px;
}}
.container {{ max-width: 980px; margin: 0 auto; }}
h1 {{ font-size: 28px; font-weight: 600; margin: 0 0 4px; letter-spacing: -0.02em; }}
.subtitle {{ color: var(--text-dim); font-size: 14px; margin-bottom: 24px; }}
.howto, details.block {{
  background: var(--panel);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 14px 18px;
  margin-bottom: 20px;
  font-size: 13px;
  color: var(--text-dim);
}}
details.block summary {{ cursor: pointer; font-weight: 600; color: var(--accent); }}
details.block pre {{
  margin: 12px 0 0; padding: 12px; background: var(--panel-2); border-radius: 6px;
  font-family: "SF Mono", Menlo, Consolas, monospace; font-size: 12px;
  white-space: pre-wrap; color: var(--text);
}}
h2 {{ font-size: 16px; color: var(--accent); margin: 28px 0 12px; text-transform: uppercase; letter-spacing: 0.06em; }}
.asset-card, .board-card {{
  background: var(--panel);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 16px 18px;
  margin-bottom: 14px;
}}
.asset-head, .board-head {{
  display: flex; flex-wrap: wrap; align-items: center; gap: 10px; margin-bottom: 10px;
}}
.board-id {{ font-weight: 700; color: var(--accent); font-size: 18px; }}
.status, .meta {{ color: var(--text-dim); font-size: 12px; }}
.scene-line {{ color: var(--text-dim); font-size: 13px; margin: 0 0 10px; }}
.copy-btn {{
  margin-left: auto;
  background: transparent; color: var(--accent);
  border: 1px solid var(--border); border-radius: 4px;
  padding: 4px 10px; font-size: 11px; cursor: pointer;
  text-transform: uppercase; letter-spacing: 0.05em; font-family: inherit;
}}
.copy-btn:hover {{ border-color: var(--accent); }}
.copy-btn.copied {{ color: var(--done); border-color: var(--done); }}
.copy-btn.copy-error {{ color: var(--err); border-color: var(--err); }}
pre.prompt {{
  margin: 0; padding: 14px 16px; background: var(--panel-2); border-radius: 6px;
  font-family: "SF Mono", Menlo, Consolas, monospace; font-size: 12.5px;
  white-space: pre-wrap; color: var(--text); border: 1px solid var(--border);
}}
label {{ cursor: pointer; }}
input[type="checkbox"] {{ accent-color: var(--done); width: 16px; height: 16px; }}
.done .board-id, .done code {{ text-decoration: line-through; color: var(--text-dim); }}
</style>
</head>
<body>
<div class="container">
  <h1>{title}</h1>
  <div class="subtitle">Director's Shotlist · Seedance 2.5 · Higgsfield</div>
  <div class="howto">
    Tick boards/assets as you finish — progress saves in localStorage.
    Copy pastes the full standalone prompt. Re-run <code>shotlist.py build</code> to regenerate.
  </div>
  <details class="block" open>
    <summary>Global Style Prefix</summary>
    <pre>{html_escape(prefix)}</pre>
  </details>
  <details class="block">
    <summary>Manifest (JSON)</summary>
    <pre>{manifest_json}</pre>
  </details>
  <h2>Assets</h2>
  {"".join(asset_blocks)}
  <h2>Boards</h2>
  {"".join(board_blocks)}
</div>
<script>
(function () {{
  var PREFIX = "seedance-shotlist:";
  function logClient(event, err, extra) {{
    try {{
      var payload = {{ svc: "shotlist-html", event: event }};
      if (err) payload.err = String(err);
      if (extra) {{
        Object.keys(extra).forEach(function (k) {{ payload[k] = extra[k]; }});
      }}
      console.info(JSON.stringify(payload));
    }} catch (e) {{}}
  }}
  function fallbackCopy(text) {{
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try {{
      ok = document.execCommand("copy");
    }} catch (e) {{
      logClient("clipboard_fallback_failed", e && e.message);
      ok = false;
    }}
    document.body.removeChild(ta);
    return ok;
  }}
  function markCopied(btn, ok) {{
    var original = btn.getAttribute("data-label") || btn.textContent;
    btn.setAttribute("data-label", original);
    if (ok) {{
      btn.classList.remove("copy-error");
      btn.classList.add("copied");
      btn.textContent = "Copied";
    }} else {{
      btn.classList.remove("copied");
      btn.classList.add("copy-error");
      btn.textContent = "Copy failed";
    }}
    setTimeout(function () {{
      btn.classList.remove("copied");
      btn.classList.remove("copy-error");
      btn.textContent = original;
    }}, 1500);
  }}
  document.querySelectorAll("input[type=checkbox][data-key]").forEach(function (cb) {{
    var key = PREFIX + cb.getAttribute("data-key");
    if (localStorage.getItem(key) === "1") {{
      cb.checked = true;
      var card = cb.closest(".asset-card, .board-card");
      if (card) card.classList.add("done");
    }}
    cb.addEventListener("change", function () {{
      localStorage.setItem(key, cb.checked ? "1" : "0");
      var card = cb.closest(".asset-card, .board-card");
      if (card) card.classList.toggle("done", cb.checked);
    }});
  }});
  document.querySelectorAll(".copy-btn").forEach(function (btn) {{
    btn.addEventListener("click", function () {{
      var id = btn.getAttribute("data-target");
      var pre = document.getElementById(id);
      if (!pre) {{
        logClient("clipboard_missing_target", "pre not found", {{ target: id }});
        return;
      }}
      var text = pre.textContent || "";
      var canAsync = navigator.clipboard && typeof navigator.clipboard.writeText === "function";
      if (canAsync) {{
        navigator.clipboard.writeText(text).then(function () {{
          markCopied(btn, true);
          logClient("clipboard_ok", null, {{ target: id }});
        }}).catch(function (err) {{
          logClient("clipboard_async_failed", err && err.message, {{ target: id }});
          markCopied(btn, fallbackCopy(text));
        }});
      }} else {{
        logClient("clipboard_api_missing", "navigator.clipboard unavailable", {{ target: id }});
        markCopied(btn, fallbackCopy(text));
      }}
    }});
  }});
}})();
</script>
</body>
</html>
"""


def write_text(path: Path, text: str) -> None:
    """Legacy text outputs: ensure exactly one trailing LF."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if not text.endswith("\n"):
        text = text + "\n"
    path.write_text(text, encoding="utf-8", newline="\n")


def write_bytes_exact(path: Path, data: bytes) -> None:
    """Write exact bytes (used for V6 oracle prompt artifacts — no forced LF)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(data, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    path.write_text(raw, encoding="utf-8", newline="\n")


def build_monitor_html(runbook: dict[str, Any]) -> str:
    """Self-contained dark monitor page — deterministic bytes; live data from state.json.

    Polls state.json every 3s with cache: 'no-store'. Header totals, now-generating card,
    timeline table ordered like the runbook.
    """
    # Embed static step skeleton (ids/kinds/params) so the page can render before state
    # has every key; all live status still comes from state.json.
    steps_meta = []
    for s in runbook.get("steps") or []:
        if not isinstance(s, dict) or not s.get("id"):
            continue
        steps_meta.append(
            {
                "attachments": len(s.get("attachments") or []),
                "duration": (s.get("params") or {}).get("duration"),
                "id": s["id"],
                "kind": s.get("kind") or "",
                "save_as": s.get("save_as"),
            }
        )
    steps_json = json.dumps(steps_meta, sort_keys=True, ensure_ascii=False)
    title = html_escape(str(runbook.get("title") or "Shotlist monitor"))
    # Deterministic, no timestamps, no random IDs
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{title} — monitor</title>
<style>
:root {{
  --bg: #0f1115;
  --panel: #171a21;
  --text: #e6e8ee;
  --muted: #9aa3b2;
  --ok: #3dd68c;
  --bad: #ff6b6b;
  --gen: #6aa8ff;
  --pend: #6b7280;
  --line: #2a2f3a;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  --sans: ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0; background: var(--bg); color: var(--text);
  font: 14px/1.45 var(--sans);
}}
header {{
  padding: 16px 20px; border-bottom: 1px solid var(--line);
  background: var(--panel); position: sticky; top: 0; z-index: 2;
}}
h1 {{ margin: 0 0 8px; font-size: 16px; font-weight: 600; }}
.totals {{ display: flex; flex-wrap: wrap; gap: 12px 18px; color: var(--muted); }}
.totals strong {{ color: var(--text); font-family: var(--mono); }}
main {{ padding: 16px 20px 40px; display: grid; gap: 16px; }}
.card {{
  background: var(--panel); border: 1px solid var(--line);
  border-radius: 10px; padding: 14px 16px;
}}
.card h2 {{ margin: 0 0 10px; font-size: 13px; color: var(--muted);
  text-transform: uppercase; letter-spacing: .04em; }}
.now-id {{ font-family: var(--mono); font-size: 15px; }}
.meta {{ color: var(--muted); margin-top: 6px; }}
table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
th, td {{ text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--line); vertical-align: top; }}
th {{ color: var(--muted); font-weight: 500; }}
tr.failed {{ background: rgba(255,107,107,.08); }}
tr.generating {{ background: rgba(106,168,255,.06); }}
tr.done {{ opacity: .95; }}
.badge {{
  display: inline-block; padding: 2px 8px; border-radius: 999px;
  font-size: 11px; font-family: var(--mono); text-transform: uppercase;
}}
.badge.pending {{ background: #2a2f3a; color: var(--pend); }}
.badge.generating {{ background: #1a2a44; color: var(--gen); }}
.badge.done {{ background: #143528; color: var(--ok); }}
.badge.failed {{ background: #3a1717; color: var(--bad); }}
.note {{ color: var(--muted); max-width: 28ch; }}
.out {{ font-family: var(--mono); font-size: 12px; color: var(--muted); }}
#err {{ color: var(--bad); min-height: 1.2em; font-family: var(--mono); font-size: 12px; }}
</style>
</head>
<body>
<header>
  <h1>{title} — live monitor</h1>
  <div class="totals" id="totals">loading state.json…</div>
  <div id="err"></div>
</header>
<main>
  <section class="card" id="now-card">
    <h2>Now generating</h2>
    <div id="now">—</div>
  </section>
  <section class="card">
    <h2>Timeline</h2>
    <table>
      <thead>
        <tr>
          <th>id</th><th>kind</th><th>status</th><th>takes</th>
          <th>gen time</th><th>note</th><th>output</th>
        </tr>
      </thead>
      <tbody id="timeline"></tbody>
    </table>
  </section>
</main>
<script>
const STEPS = {steps_json};
const POLL_MS = 3000;

function parseTs(s) {{
  if (!s) return null;
  const t = Date.parse(s);
  return Number.isFinite(t) ? t : null;
}}
function fmtDur(ms) {{
  if (ms == null || !Number.isFinite(ms) || ms < 0) return "—";
  const s = Math.floor(ms / 1000);
  const m = Math.floor(s / 60);
  const r = s % 60;
  return m > 0 ? (m + "m " + r + "s") : (r + "s");
}}
function stepEntry(state, id) {{
  const e = state && state[id];
  return (e && typeof e === "object") ? e : {{}};
}}
function isBoard(meta) {{ return meta.kind === "board_video"; }}

function render(state) {{
  const now = Date.now();
  let done = 0, generating = 0, failed = 0, pending = 0;
  let boardTotal = 0, boardDone = 0, boardGen = 0, boardFail = 0, boardPend = 0;
  const finishedDurs = [];
  let firstStart = null;
  let current = null;

  for (const meta of STEPS) {{
    const e = stepEntry(state, meta.id);
    let st = e.status || "pending";
    if (st === "running") st = "generating";
    if (st === "generating") current = current || {{ meta, e }};
    if (st === "done") done++;
    else if (st === "generating") generating++;
    else if (st === "failed") failed++;
    else pending++;
    if (isBoard(meta)) {{
      boardTotal++;
      if (st === "done") boardDone++;
      else if (st === "generating") boardGen++;
      else if (st === "failed") boardFail++;
      else boardPend++;
    }}
    const sa = parseTs(e.started_at);
    const fa = parseTs(e.finished_at);
    if (sa != null) firstStart = firstStart == null ? sa : Math.min(firstStart, sa);
    if (st === "done" && sa != null && fa != null && fa >= sa) {{
      finishedDurs.push(fa - sa);
    }}
  }}

  const remaining = STEPS.length - done - failed;
  const avg = finishedDurs.length
    ? finishedDurs.reduce((a,b)=>a+b,0) / finishedDurs.length
    : null;
  const eta = (avg != null && remaining > 0) ? avg * remaining : null;
  const elapsed = firstStart != null ? (now - firstStart) : null;

  document.getElementById("totals").innerHTML =
    "<span>boards <strong>" + boardTotal + "</strong></span>" +
    "<span>done <strong>" + boardDone + "</strong></span>" +
    "<span>generating <strong>" + boardGen + "</strong></span>" +
    "<span>failed <strong>" + boardFail + "</strong></span>" +
    "<span>pending <strong>" + boardPend + "</strong></span>" +
    "<span>steps done/fail/pend <strong>" + done + "/" + failed + "/" + pending + "</strong></span>" +
    "<span>elapsed <strong>" + fmtDur(elapsed) + "</strong></span>" +
    "<span>ETA <strong>" + fmtDur(eta) + "</strong></span>";

  const nowEl = document.getElementById("now");
  if (current) {{
    const {{ meta, e }} = current;
    const sa = parseTs(e.started_at);
    const live = sa != null ? (now - sa) : null;
    nowEl.innerHTML =
      "<div class=\\"now-id\\">" + meta.id + "</div>" +
      "<div class=\\"meta\\">kind " + meta.kind +
      " · attachments " + meta.attachments +
      (meta.duration != null ? (" · duration " + meta.duration + "s") : "") +
      " · live elapsed " + fmtDur(live) + "</div>";
  }} else {{
    nowEl.textContent = "idle — no step generating";
  }}

  const tb = document.getElementById("timeline");
  tb.innerHTML = "";
  for (const meta of STEPS) {{
    const e = stepEntry(state, meta.id);
    let st = e.status || "pending";
    if (st === "running") st = "generating";
    const sa = parseTs(e.started_at);
    const fa = parseTs(e.finished_at);
    let gen = "—";
    if (sa != null && fa != null && fa >= sa) gen = fmtDur(fa - sa);
    else if (st === "generating" && sa != null) gen = fmtDur(now - sa) + "…";
    const tr = document.createElement("tr");
    tr.className = st;
    const out = e.output_file || (st === "done" ? (meta.save_as || "") : "");
    tr.innerHTML =
      "<td class=\\"out\\">" + meta.id + "</td>" +
      "<td>" + meta.kind + "</td>" +
      "<td><span class=\\"badge " + st + "\\">" + st + "</span></td>" +
      "<td>" + (e.takes != null ? e.takes : 0) + "</td>" +
      "<td>" + gen + "</td>" +
      "<td class=\\"note\\">" + (e.note ? String(e.note) : "—") + "</td>" +
      "<td class=\\"out\\">" + (out || "—") + "</td>";
    tb.appendChild(tr);
  }}
}}

async function tick() {{
  try {{
    const res = await fetch("state.json", {{ cache: "no-store" }});
    if (!res.ok) throw new Error("HTTP " + res.status);
    const state = await res.json();
    document.getElementById("err").textContent = "";
    render(state);
  }} catch (err) {{
    document.getElementById("err").textContent = "poll error: " + err;
  }}
}}
tick();
setInterval(tick, POLL_MS);
</script>
</body>
</html>
"""


def initial_state(runbook: dict[str, Any]) -> dict[str, Any]:
    state: dict[str, Any] = {
        "project_name": None,
        "project_slug": None,
        "project_url": None,
    }
    for s in runbook.get("steps") or []:
        entry: dict[str, Any] = {
            "finished_at": None,
            "iteration_log": [],
            "note": None,
            "output_file": None,
            "retryable": True,
            "started_at": None,
            "status": "pending",
            "takes": 0,
        }
        kind = s.get("kind")
        if kind in ("master", "derived"):
            entry["asset_name_in_ui"] = None
        if kind == "project":
            entry["project_name"] = None
            entry["project_slug"] = None
            entry["project_url"] = None
        state[s["id"]] = entry
    return state


def step_input_fingerprint(step: dict[str, Any]) -> str:
    """Hash of inputs that, when changed, invalidate a step's prior status."""
    payload = {
        "attachments": step.get("attachments"),
        "kind": step.get("kind"),
        "params": step.get("params"),
        "post_actions": step.get("post_actions"),
        "prompt": step.get("prompt"),
        "save_as": step.get("save_as"),
        "surface": step.get("surface"),
    }
    return json.dumps(payload, sort_keys=True, ensure_ascii=False)


def merge_state(
    runbook: dict[str, Any],
    *,
    existing_state: dict[str, Any] | None,
    previous_runbook: dict[str, Any] | None,
    reset: bool = False,
) -> dict[str, Any]:
    """Preserve status/takes/notes for step IDs whose inputs did not change.

    Reset a step when its prompt/params/attachments (fingerprint) differ from the
    previous runbook, when it is new, or when reset=True (--reset-state).

    When project_create fingerprint changes, drop top-level project identity and
    do not preserve dependent progress tied to the old project identity.
    """
    fresh = initial_state(runbook)
    if reset:
        log_event("state_reset", steps=len(fresh))
        return fresh
    if not existing_state or not isinstance(existing_state, dict):
        return fresh

    prev_steps = {
        s["id"]: s
        for s in (previous_runbook or {}).get("steps") or []
        if isinstance(s, dict) and s.get("id")
    }

    # Detect project identity change (title / project_create inputs)
    project_identity_changed = False
    new_proj = next(
        (
            s
            for s in (runbook.get("steps") or [])
            if isinstance(s, dict) and s.get("id") == "project_create"
        ),
        None,
    )
    old_proj = prev_steps.get("project_create")
    if new_proj and old_proj:
        if step_input_fingerprint(new_proj) != step_input_fingerprint(old_proj):
            project_identity_changed = True
            log_event("state_project_identity_changed")
    elif new_proj and not old_proj and (
        existing_state.get("project_url") or existing_state.get("project_slug")
    ):
        # prior state had project identity but no previous runbook step — treat as change
        project_identity_changed = True

    if not project_identity_changed:
        if existing_state.get("project_name"):
            fresh["project_name"] = existing_state.get("project_name")
        if existing_state.get("project_url"):
            fresh["project_url"] = existing_state.get("project_url")
        if existing_state.get("project_slug"):
            fresh["project_slug"] = existing_state.get("project_slug")
    else:
        # force project_create pending; leave dependents at fresh pending
        fresh["project_name"] = None
        fresh["project_url"] = None
        fresh["project_slug"] = None

    preserved = 0
    for sid, step in (
        (s["id"], s)
        for s in (runbook.get("steps") or [])
        if isinstance(s, dict) and s.get("id")
    ):
        if project_identity_changed:
            # identity change invalidates all prior progress
            continue
        old_entry = existing_state.get(sid)
        old_step = prev_steps.get(sid)
        if not isinstance(old_entry, dict) or not isinstance(old_step, dict):
            continue
        if step_input_fingerprint(step) != step_input_fingerprint(old_step):
            log_event("state_step_invalidated", step=sid)
            continue
        entry: dict[str, Any] = {
            "finished_at": old_entry.get("finished_at"),
            "iteration_log": list(old_entry.get("iteration_log") or []),
            "note": old_entry.get("note"),
            "output_file": old_entry.get("output_file"),
            "retryable": old_entry.get("retryable", True),
            "started_at": old_entry.get("started_at"),
            "status": old_entry.get("status") or "pending",
            "takes": int(old_entry.get("takes") or 0),
        }
        if "asset_name_in_ui" in old_entry or "asset_name_in_ui" in fresh.get(sid, {}):
            entry["asset_name_in_ui"] = old_entry.get("asset_name_in_ui")
        if "project_url" in old_entry:
            entry["project_url"] = old_entry.get("project_url")
        if "project_slug" in old_entry:
            entry["project_slug"] = old_entry.get("project_slug")
        if "project_name" in old_entry:
            entry["project_name"] = old_entry.get("project_name")
        fresh[sid] = entry
        preserved += 1
    log_event("state_merged", preserved=preserved, total=len(fresh))
    return fresh


def _load_json_if_exists(path: Path) -> dict[str, Any] | None:
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except Exception as e:
        log_event("json_load_error", err=str(e), path=str(path))
        return None


def build_all(
    project: dict[str, Any], out_dir: Path, *, reset_state: bool = False
) -> None:
    masters = master_by_id(project)
    out_s = str(out_dir)
    # Capture prior runbook/state BEFORE overwriting so rebuild can preserve progress
    previous_runbook = _load_json_if_exists(out_dir / "runbook.json")
    existing_state = _load_json_if_exists(out_dir / "state.json")

    asset_prompts: dict[str, str] = {}
    for aid in sorted(masters.keys()):
        a = masters[aid]
        if a.get("type") in NON_IMAGE_ASSET_TYPES:
            # still write a tiny reference note prompt for ledger completeness
            asset_prompts[aid] = build_master_asset_prompt(project, a)
            continue
        asset_prompts[aid] = build_master_asset_prompt(project, a)

    for b in boards(project):
        for d in b.get("derived") or []:
            if isinstance(d, dict) and d.get("id"):
                asset_prompts[d["id"]] = build_derived_asset_prompt(project, d, masters)

    board_prompts: dict[str, str] = {}
    for b in boards(project):
        board_prompts[b["id"]] = build_board_prompt(project, b, out_dir=out_s)

    findings: list[dict[str, str]] = []
    validate_word_counts(project, findings)
    validate_asset_prompt_lengths(project, findings)
    for f in findings:
        print(f"{f['level']}\t{f['code']}\t{f['msg']}")

    board_by_id = {b["id"]: b for b in boards(project) if b.get("id")}
    for bid, text in sorted(board_prompts.items(), key=lambda kv: board_sort_key(kv[0])):
        path = out_dir / "prompts" / f"{bid}.txt"
        b = board_by_id.get(bid) or {}
        if uses_ptbr_talking_head_v6(project, b):
            # Exact oracle bytes — no terminal LF
            write_bytes_exact(path, text.encode("utf-8"))
        else:
            write_text(path, text)

    for aid, text in sorted(asset_prompts.items()):
        write_text(out_dir / "prompts" / "assets" / f"{aid}.txt", text)

    manifest = build_manifest(project)
    write_json(out_dir / "manifest.json", manifest)

    runbook = build_runbook(project, board_prompts, asset_prompts, out_dir=out_s)
    write_json(out_dir / "runbook.json", runbook)
    write_text(out_dir / "runbook.md", render_runbook_md(runbook))
    write_json(
        out_dir / "state.json",
        merge_state(
            runbook,
            existing_state=existing_state,
            previous_runbook=previous_runbook,
            reset=reset_state,
        ),
    )

    html = build_shotlist_html(project, board_prompts, asset_prompts, manifest)
    write_text(out_dir / "shotlist.html", html)

    monitor = build_monitor_html(runbook)
    write_text(out_dir / "monitor.html", monitor)

    profile = seedance_prompt_profile(project)
    log_event(
        "build_ok",
        boards=len(board_prompts),
        assets=len(asset_prompts),
        out=str(out_dir),
        reset_state=reset_state,
        seedance_prompt_profile=profile if profile is not None else "null",
    )


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def cmd_validate(args: argparse.Namespace) -> int:
    path = Path(args.project)
    try:
        project = load_project(path)
    except Exception as e:
        log_event("validate_load_error", err=str(e), path=str(path))
        print(f"FAIL\tLOAD\t{e}", file=sys.stdout)
        return 1
    try:
        findings = validate_project(project, allow_unverified=args.allow_unverified)
    except Exception as e:
        log_event("validate_crashed", err=str(e), path=str(path))
        print(f"FAIL\tSCHEMA\tvalidation error: {e}", file=sys.stdout)
        return 1
    # Skip prompt assembly after fatal findings (total validation, no traceback)
    if not any(f["level"] == "FAIL" for f in findings):
        try:
            validate_word_counts(project, findings)
            validate_asset_prompt_lengths(project, findings)
        except Exception as e:
            log_event("validate_prompt_checks_failed", err=str(e))
            findings.append(
                {
                    "level": "FAIL",
                    "code": "SCHEMA",
                    "msg": f"prompt assembly failed: {e}",
                }
            )
    sys.stdout.write(format_findings(findings))
    if any(f["level"] == "FAIL" for f in findings):
        return 1
    return 0


def cmd_build(args: argparse.Namespace) -> int:
    path = Path(args.project)
    out = Path(args.output)
    try:
        project = load_project(path)
    except Exception as e:
        log_event("build_load_error", err=str(e), path=str(path))
        print(f"FAIL\tLOAD\t{e}", file=sys.stdout)
        return 1
    try:
        findings = validate_project(project, allow_unverified=args.allow_unverified)
    except Exception as e:
        log_event("build_validate_crashed", err=str(e))
        print(f"FAIL\tSCHEMA\t{e}", file=sys.stdout)
        return 1
    if any(f["level"] == "FAIL" for f in findings):
        sys.stdout.write(format_findings(findings))
        log_event("build_blocked", err="validation failed")
        return 1
    try:
        out.mkdir(parents=True, exist_ok=True)
        build_all(project, out, reset_state=bool(args.reset_state))
    except Exception as e:
        log_event("build_failed", err=str(e))
        print(f"FAIL\tBUILD\t{e}", file=sys.stdout)
        return 1
    warns = [f for f in findings if f["level"] == "WARN"]
    if warns:
        sys.stdout.write(format_findings(warns))
    print(f"OK\tbuilt → {out}")
    return 0


class _NoCacheRequestHandler:
    """Factory: stdlib SimpleHTTPRequestHandler with no-cache headers."""

    @staticmethod
    def make(directory: str):
        import http.server

        class Handler(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, directory=directory, **kwargs)

            def end_headers(self) -> None:
                self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
                self.send_header("Pragma", "no-cache")
                super().end_headers()

            def log_message(self, fmt: str, *args: Any) -> None:
                # quiet access log — lifecycle is structured on start/stop/error
                return

        return Handler


def cmd_serve(args: argparse.Namespace) -> int:
    """Serve OUT_DIR with no-cache headers for live monitor.html polling."""
    import http.server

    out = Path(args.out_dir).resolve()
    if not out.is_dir():
        log_event("serve_error", err=f"not a directory: {out}")
        print(f"FAIL\tSERVE\tnot a directory: {out}", file=sys.stdout)
        return 1
    port = int(args.port)
    handler_cls = _NoCacheRequestHandler.make(str(out))
    try:
        # Allow quick restarts in tests / operator loops
        http.server.HTTPServer.allow_reuse_address = True
        with http.server.HTTPServer(("127.0.0.1", port), handler_cls) as httpd:
            log_event(
                "serve_start",
                out=str(out),
                port=port,
                url=f"http://127.0.0.1:{port}/monitor.html",
            )
            print(
                f"OK\tserve → http://127.0.0.1:{port}/monitor.html (root {out})",
                flush=True,
            )
            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                log_event("serve_stop", port=port, reason="keyboard_interrupt")
                print("OK\tserve stopped", flush=True)
                return 0
    except OSError as e:
        log_event("serve_error", err=str(e), port=port, out=str(out))
        print(f"FAIL\tSERVE\t{e}", file=sys.stdout)
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="shotlist.py",
        description="Deterministic Seedance 2.5 shotlist builder (Higgsfield)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Validate project.yaml")
    p_val.add_argument("project", help="Path to project.yaml")
    p_val.add_argument(
        "--allow-unverified",
        action="store_true",
        help="Reserved for future unverified platform caps (no CS 12s gate — field-verified 25s)",
    )
    p_val.set_defaults(func=cmd_validate)

    p_build = sub.add_parser("build", help="Build prompts, HTML, runbook, monitor")
    p_build.add_argument("project", help="Path to project.yaml")
    p_build.add_argument("-o", "--output", default="out", help="Output directory")
    p_build.add_argument(
        "--allow-unverified",
        action="store_true",
        help="Reserved for future unverified platform caps (no CS 12s gate — field-verified 25s)",
    )
    p_build.add_argument(
        "--reset-state",
        action="store_true",
        help="Wipe state.json to pending (do not preserve prior takes/status)",
    )
    p_build.set_defaults(func=cmd_build)

    p_serve = sub.add_parser(
        "serve",
        help="Serve OUT_DIR with no-cache headers for live monitor.html",
    )
    p_serve.add_argument("out_dir", help="Build output directory (contains monitor.html)")
    p_serve.add_argument(
        "--port",
        type=int,
        default=8765,
        help="Port to bind (default 8765)",
    )
    p_serve.set_defaults(func=cmd_serve)

    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
