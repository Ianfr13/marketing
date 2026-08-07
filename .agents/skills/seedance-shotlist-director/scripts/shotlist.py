#!/usr/bin/env python3
"""Deterministic Seedance 2.5 shotlist pipeline — validate + build (no network)."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

SVC = "shotlist"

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
    for key in ("characters", "scene", "audio", "override", "acting"):
        if board.get(key):
            fields.append((key, str(board[key])))
    for lock in board.get("locks") or []:
        fields.append(("lock", str(lock)))
    for beat in board.get("beats") or []:
        if isinstance(beat, dict):
            if beat.get("shot"):
                fields.append(("shot", str(beat["shot"])))
            if beat.get("action"):
                fields.append(("action", str(beat["action"])))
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

        duration = b.get("duration")
        if not isinstance(duration, int) or isinstance(duration, bool) or duration < 1:
            fail("SCHEMA", f"board {bid}: duration must be int 1..25")
        elif duration > 25:
            fail("DURATION", f"board {bid}: duration {duration} > 25")

        surface = b.get("surface") or "seedance-2.5"
        if surface not in BOARD_SURFACES:
            fail(
                "SCHEMA",
                f"board {bid}: invalid surface {surface!r} "
                f"(allowed: {', '.join(sorted(BOARD_SURFACES))})",
            )
        if surface == "cinema-studio" and isinstance(duration, int) and duration > 12:
            if not allow_unverified:
                fail(
                    "CINEMA_STUDIO_DURATION",
                    f"board {bid}: cinema-studio surface caps at 12s (got {duration}); "
                    "use --allow-unverified to override",
                )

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

        # beats
        beats = b.get("beats") or []
        if not isinstance(beats, list) or not beats:
            fail("BEATS", f"board {bid}: beats required")
            continue

        multi_needs_cut = fmt == "multi-shot"
        has_cut = False
        try:
            ranges = []
            for bi2, beat in enumerate(beats):
                if not isinstance(beat, dict):
                    fail("SCHEMA", f"board {bid}: beats[{bi2}] must be a mapping")
                    continue
                t = beat.get("t")
                if t is None:
                    fail("SCHEMA", f"board {bid}: beat missing t")
                    continue
                start, end = parse_beat_t(str(t))
                ranges.append((start, end, beat))

                shot = beat.get("shot")
                action = beat.get("action")
                if not isinstance(shot, str) or not shot.strip():
                    fail(
                        "SCHEMA",
                        f"board {bid} beat {t}: shot is required non-empty string",
                    )
                    shot = ""
                if not isinstance(action, str) or not action.strip():
                    fail(
                        "SCHEMA",
                        f"board {bid} beat {t}: action is required non-empty string",
                    )
                    action = ""

                if beat.get("cut") or beat.get("cut_type"):
                    has_cut = True

                blob = f"{shot} {action}".lower()
                for w in SLOP_WORDS:
                    if re.search(rf"\b{re.escape(w)}\b", blob):
                        warn(
                            "SLOP",
                            f"board {bid} beat {t}: anti-slop word '{w}'",
                        )
                motions = count_motions(str(shot))
                if len(motions) > 1:
                    warn(
                        "MULTI_MOTION",
                        f"board {bid} beat {t}: multiple camera motions "
                        f"({', '.join(motions)})",
                    )
                if OPTICS_RE.search(str(shot)):
                    warn(
                        "OPTICS",
                        f"board {bid} beat {t}: mm/f-stop/ISO/lens-brand in shot — "
                        "prefer FOV-degrees language",
                    )

            if multi_needs_cut and not has_cut:
                fail(
                    "MULTI_SHOT",
                    f"board {bid}: format multi-shot requires explicit cut/cut_type on beats",
                )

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
        duration = b.get("duration") or 0
        if not isinstance(duration, int):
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
        lines.append(f"Figure {i} = @{mid} ({role}): {desc}")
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
    duration = board.get("duration") or 25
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

    # ACTIVE REFERENCES with named roles
    parts.append("ACTIVE REFERENCES")
    rows = board_attachment_rows(project, board, out_dir=out_dir)
    for slot, uid, role, file_s in rows:
        parts.append(f"{slot} / @{uid} defines {role} — {file_s}.")
    parts.append(
        "Do not inherit unrelated wardrobe, logos, backgrounds, subtitles, or music "
        "from any attachment beyond its stated role."
    )
    parts.append("")

    masters = master_by_id(project)

    # Character lines: @tag + anchors + 100% matches reference when attached
    char_ids = board_character_ids(project, board)
    for cid in char_ids:
        m = masters.get(cid, {})
        anchors = strip_age_from_desc(str(m.get("desc") or cid))
        if m.get("reference") or True:
            # always emit match line when character master exists (reference or generated sheet)
            parts.append(
                f"@{cid}: {anchors} ... 100% matches the reference."
            )
    if char_ids:
        parts.append("")

    if board.get("characters"):
        parts.append(f"Characters: {board['characters']}")
    if board.get("scene"):
        parts.append(f"Scene: {board['scene']}")

    # Acting paragraph after Scene; must open with character tag
    acting = board.get("acting")
    if acting:
        acting_s = str(acting).strip()
        if char_ids and not any(acting_s.startswith(f"@{c}") for c in char_ids):
            acting_s = f"@{char_ids[0]} — {acting_s}"
        parts.append(f"Acting: {acting_s}")

    locks = board.get("locks") or []
    if locks:
        parts.append("Continuity locks: " + "; ".join(str(x) for x in locks))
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
        opener = True
    parts.append("FIRST FRAME BLOCKING")
    if opener:
        parts.append(
            "Opener (~1s): wide position-fixing hold — who stands where, landmarks fixed, "
            "no dialogue action yet; then the authored first beat continues."
        )
    else:
        parts.append("First frame matches the authored first beat blocking.")
    parts.append("")

    for beat in board.get("beats") or []:
        if not isinstance(beat, dict):
            continue
        start, end = parse_beat_t(str(beat["t"]))
        shot = str(beat.get("shot") or "").strip()
        action = str(beat.get("action") or "").strip()
        cut = beat.get("cut") or beat.get("cut_type")
        cut_bit = f" [{cut}]" if cut else ""
        if opener and start == 0:
            action = (
                f"~1s wide position-fixing hold, then {action[0].lower() + action[1:] if action else action}"
            )
        parts.append(f"{format_beat_range(start, end)}: {shot}{cut_bit}: {action}")
    parts.append("")

    # Audio section — voice verbatim when dialogue present; fixed dialogue order
    dialogue = board.get("dialogue") or []
    audio = board.get("audio") or "diegetic environmental SFX only"
    audio_parts = [str(audio).rstrip(".")]
    if isinstance(dialogue, list) and dialogue:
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
            act = str(dlg.get("action") or "").strip()
            reaction = str(dlg.get("reaction") or "").strip()
            # order: voice → quoted line → action → facial reaction
            bits = []
            if voice:
                bits.append(voice)
            if line:
                bits.append(f'"{line}"')
            if act:
                bits.append(act)
            if reaction:
                bits.append(reaction)
            if bits:
                tag = f"@{cid}" if cid else "speaker"
                audio_parts.append(f"{tag}: " + " → ".join(bits))
        # also emit voice if dialogue flag only in audio string and voice exists
        for cid in char_ids:
            m = masters.get(cid, {})
            if m.get("voice") and str(m["voice"]) not in " ".join(audio_parts):
                # include when board audio mentions dialogue-ish content
                if re.search(r"dialog|dialogue|says|speak|line", str(audio), re.I):
                    audio_parts.append(f"@{cid} voice (verbatim): {m['voice']}")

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
    master_descs = []
    for uid in board.get("uses") or []:
        if uid in masters:
            m = masters[uid]
            d = str(m.get("desc") or "").strip()
            if d:
                master_descs.append(f"@{uid} ({m.get('type')}): {d}")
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
            "duration": b.get("duration"),
            "mode": b.get("mode"),
            "surface": b.get("surface") or "seedance-2.5",
            "uses": list(b.get("uses") or []),
        }
    return {
        "assets": assets_out,
        "boards": boards_out,
        "meta": {
            "aspect_ratio": project.get("meta", {}).get("aspect_ratio"),
            "platform": project.get("meta", {}).get("platform") or "higgsfield",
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
            "after 10-15 failed takes simplify the SHOT, not the words"
        )
        soul_note = None
        if surface in ("soul-2.0", "soul-cinema"):
            soul_note = "Reuse the same Soul ID across related character generations."
        steps.append(
            {
                "accept": accept,
                "attachments": attachments,
                "depends_on": [],
                "id": sid,
                "kind": "master",
                "params": {"aspect_ratio": ar, "resolution": "2k"},
                "post_actions": ["Save to Elements"]
                + ([soul_note] if soul_note else []),
                "prompt": asset_prompts[aid],
                "retake_note": note,
                "save_as": out_asset_path(aid, out_s),
                "surface": surface,
            }
        )

    derived_step_ids: dict[str, str] = {}
    for b in sorted(boards(project), key=board_sort_key):
        is_cs = (b.get("surface") or "seedance-2.5") == "cinema-studio"
        for d in b.get("derived") or []:
            if not isinstance(d, dict):
                continue
            did = d["id"]
            sid = f"derived_{did}"
            derived_step_ids[did] = sid
            from_ids = list(d.get("from") or [])
            attachments = []
            depends = []
            for mid in from_ids:
                # always consume generated master sheet, not raw user reference
                attachments.append(out_asset_path(mid, out_s))
                if mid in master_step_ids:
                    depends.append(master_step_ids[mid])
            # CS 3.x Elements-only: derived start frames must be Save-to-Elements
            post_actions = ["Save to Elements"] if is_cs else []
            step: dict[str, Any] = {
                "accept": [
                    "identity matches master",
                    "logo/face unchanged",
                    "single axis change only",
                ],
                "attachments": attachments,
                "depends_on": depends,
                "id": sid,
                "kind": "derived",
                "params": {"aspect_ratio": ar, "resolution": "2k"},
                "prompt": asset_prompts[did],
                "retake_note": (
                    "after 10-15 failed takes simplify the SHOT, not the words"
                ),
                "save_as": out_asset_path(did, out_s),
                "surface": "nano-banana-pro",
            }
            if post_actions:
                step["post_actions"] = post_actions
            steps.append(step)

    for b in sorted(boards(project), key=board_sort_key):
        bid = b["id"]
        sid = f"board_{bid}"
        surface = b.get("surface") or "seedance-2.5"
        depends: list[str] = []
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

        if surface == "cinema-studio":
            model = "cinema-studio"
            params: dict[str, Any] = {
                "duration": b.get("duration"),
                "model": model,
                "elements_only": True,
            }
        else:
            params = {
                "duration": b.get("duration"),
                "model": "seedance-2.5",
            }
        mode = b.get("mode")
        if mode:
            params["mode"] = mode

        steps.append(
            {
                "accept": board_accept_checks(project, b),
                "attachments": attachments,
                "depends_on": depends,
                "id": sid,
                "kind": "board_video",
                "params": params,
                "prompt": board_prompts[bid],
                "retake_note": (
                    "after 10-15 failed takes simplify the SHOT, not the words"
                ),
                "save_as": out_render_path(bid, out_s),
                "surface": surface,
            }
        )

    return {
        "platform": "higgsfield",
        "steps": steps,
        "title": project.get("meta", {}).get("title"),
    }


def render_runbook_md(runbook: dict[str, Any]) -> str:
    # state.json lives next to the runbook (same output root) — never hard-code out/
    lines = [
        f"# Higgsfield runbook — {runbook.get('title') or 'untitled'}",
        "",
        "Operator: Codex with browser_use. Paste prompts **verbatim**. Do not invent content.",
        "Login to higgsfield.ai is assumed. Update `state.json` after each step "
        "(same directory as this runbook).",
        "",
        "## Surfaces",
        "",
        "- `nano-banana-pro` → https://higgsfield.ai/ai/image?model=nano-banana-pro",
        "- `soul-2.0` / `soul-cinema` → Higgsfield Soul character pages; reuse the same Soul ID",
        "- `seedance-2.5` → https://higgsfield.ai/ai/video?model=seedance_2_5",
        "- `cinema-studio` → https://higgsfield.ai/generate (Elements only; no external uploads on CS 3.x)",
        "",
        "## Retake circuit breaker",
        "",
        "After 10-15 failed takes simplify the SHOT, not the words. Track `takes` in state.json.",
        "",
        "## Steps (ordered)",
        "",
    ]
    for i, s in enumerate(runbook["steps"], start=1):
        lines.append(f"### {i}. `{s['id']}` — {s['kind']} ({s['surface']})")
        lines.append("")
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
            lines.append(f"- **after generate:** {', '.join(str(x) for x in s['post_actions'] if x)}")
        lines.append(f"- **accept:** {'; '.join(s.get('accept') or [])}")
        lines.append("")
        lines.append("**Prompt (paste verbatim):**")
        lines.append("")
        lines.append("```")
        lines.append(s["prompt"].rstrip("\n"))
        lines.append("```")
        lines.append("")
        surface = s.get("surface") or ""
        if s["kind"] == "master":
            if surface in ("soul-2.0", "soul-cinema"):
                lines.append(
                    f"UI path: Soul ({surface}) → create/reuse Soul ID → paste prompt → "
                    "attach refs if any → Generate → download PNG → Save to Elements. "
                    "Reuse the same Soul ID for this character."
                )
            else:
                lines.append(
                    "UI path: Image → model Nano Banana Pro → paste prompt → "
                    "attach refs if any → Generate → download PNG → Save to Elements."
                )
        elif s["kind"] == "derived":
            post = s.get("post_actions") or []
            save_el = (
                " → Save to Elements"
                if any("Save to Elements" in str(x) for x in post)
                else ""
            )
            lines.append(
                "UI path: Image → model Nano Banana Pro → edit/compose with attachments "
                "in listed order (Figure 1 = first file) → paste prompt → Generate → "
                f"download{save_el}."
            )
        else:
            if surface == "cinema-studio":
                lines.append(
                    "UI path: Cinema Studio → https://higgsfield.ai/generate → "
                    "attach Elements only (no external uploads on CS 3.x) in listed order → "
                    "paste full prompt → set duration (≤12s unless verified) → Generate → "
                    "download MP4 to save_as."
                )
            else:
                lines.append(
                    "UI path: Video → model Seedance 2.5 → attach Elements/files in order → "
                    "paste full prompt → set duration/mode in UI (not in paste block) → "
                    "Generate → download MP4 to save_as."
                )
        lines.append("")
    lines.append("## Resume")
    lines.append("")
    lines.append(
        "Read `state.json` (same directory as this runbook). Skip steps with status `done`. "
        "On failed accept-check: set status `failed` with note; do not rewrite the prompt. "
        "Increment `takes` each attempt; after 10-15 failures simplify the SHOT, not the words."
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
    <span class="meta">{html_escape(str(b.get('mode')))} · {html_escape(str(b.get('duration')))}s · {html_escape(str(b.get('surface') or 'seedance-2.5'))}</span>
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
    path.parent.mkdir(parents=True, exist_ok=True)
    if not text.endswith("\n"):
        text = text + "\n"
    path.write_text(text, encoding="utf-8", newline="\n")


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(data, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    path.write_text(raw, encoding="utf-8", newline="\n")


def initial_state(runbook: dict[str, Any]) -> dict[str, Any]:
    state: dict[str, Any] = {}
    for s in runbook.get("steps") or []:
        state[s["id"]] = {
            "iteration_log": [],
            "note": None,
            "output_file": None,
            "status": "pending",
            "takes": 0,
        }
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
    preserved = 0
    for sid, step in (
        (s["id"], s)
        for s in (runbook.get("steps") or [])
        if isinstance(s, dict) and s.get("id")
    ):
        old_entry = existing_state.get(sid)
        old_step = prev_steps.get(sid)
        if not isinstance(old_entry, dict) or not isinstance(old_step, dict):
            continue
        if step_input_fingerprint(step) != step_input_fingerprint(old_step):
            log_event("state_step_invalidated", step=sid)
            continue
        fresh[sid] = {
            "iteration_log": list(old_entry.get("iteration_log") or []),
            "note": old_entry.get("note"),
            "output_file": old_entry.get("output_file"),
            "status": old_entry.get("status") or "pending",
            "takes": int(old_entry.get("takes") or 0),
        }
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

    for bid, text in sorted(board_prompts.items(), key=lambda kv: board_sort_key(kv[0])):
        write_text(out_dir / "prompts" / f"{bid}.txt", text)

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

    log_event(
        "build_ok",
        boards=len(board_prompts),
        assets=len(asset_prompts),
        out=str(out_dir),
        reset_state=reset_state,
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
        help="Allow cinema-studio boards >12s",
    )
    p_val.set_defaults(func=cmd_validate)

    p_build = sub.add_parser("build", help="Build prompts, HTML, runbook")
    p_build.add_argument("project", help="Path to project.yaml")
    p_build.add_argument("-o", "--output", default="out", help="Output directory")
    p_build.add_argument(
        "--allow-unverified",
        action="store_true",
        help="Allow cinema-studio boards >12s",
    )
    p_build.add_argument(
        "--reset-state",
        action="store_true",
        help="Wipe state.json to pending (do not preserve prior takes/status)",
    )
    p_build.set_defaults(func=cmd_build)

    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
