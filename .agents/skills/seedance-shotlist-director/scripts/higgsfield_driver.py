#!/usr/bin/env python3
"""Deterministic Patchright executor for Cinema Studio runbooks.

Reads out/runbook.json + out/state.json, drives higgsfield.ai Cinema Studio.
patchright is imported lazily inside browser functions so this module imports
and pure-logic tests run without patchright installed.

Design contract: references/pipeline-spec.md
CS selectors: references/patchright-automation-spike.md
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

SVC = "higgsfield-driver"

ALLOWED_SURFACES = frozenset({"cinema-studio", "nano-banana-pro", "seedance-2.5"})
# CS bar has no T2V/I2V/R2V toggle — only these modes map to model + attachments.
SUPPORTED_BOARD_MODES = frozenset({"T2V", "I2V", "R2V"})
COOKIE_EXCLUDE = frozenset({"datadome", "__cf_bm", "_cfuvid"})
SAMESITE_MAP = {
    "lax": "Lax",
    "strict": "Strict",
    "no_restriction": "None",
    "none": "None",
}
PROJECT_URL_RE = re.compile(
    r"^https?://(?:[^/]+\.)?higgsfield\.ai/generate/@[^/]+/[^/?#]+",
    re.I,
)

DEFAULT_PROFILE_DIR = (
    Path.home() / ".local" / "share" / "seedance-shotlist-director" / "higgsfield-profile"
)
HIGGSFIELD_HOME = "https://higgsfield.ai/"
HIGGSFIELD_CS = "https://higgsfield.ai/generate"
# Field-verified direct Seedance 2.5 surface (V6 talking-head path — not Cinema Studio).
DIRECT_SEEDANCE_SURFACE = "seedance-2.5"
DIRECT_SEEDANCE_URL = "https://higgsfield.ai/ai/video?model=seedance_2_5"
V6_PROMPT_PROFILE = "ptbr-talking-head-v6"
# Paid-credit safety: default is zero spend; operator must opt in explicitly.
DEFAULT_ALLOW_PAID_CREDITS = False
DEFAULT_MAX_PAID_CREDITS = 0
# Live direct UI — from /root/teste-webinario/ptbr-ab/submit_v6_direct.py
PROMPT_ENHANCER_SELECTOR = 'input[name="enhancePrompt"]'
SELECT_UUID_RE = re.compile(
    r"^(?:Select\s+)?([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$",
    re.I,
)

# Runbook benign-content lock (must match shotlist.BENIGN_CONTENT_LOCK)
BENIGN_CONTENT_LOCK = (
    "Benign content lock: professional educational wellness content only; "
    "no sexual, violent, or prohibited imagery."
)

# Video-mode bar BUTTON indices only (locator is bar_buttons = [data-dsc=bar] button).
# Current CS bar: asset, reference, model, reference mode, aspect, resolution,
# duration, quantity steppers, quality, audio, Unlimited switch.
VIDEO_BAR_BUTTON_ROLES: dict[str, int] = {
    "asset": 0,
    "reference": 1,
    "model": 2,
    "references": 3,
    "aspect": 4,
    "resolution": 5,
    "duration": 6,
    "qty_dec": 7,
    "qty_inc": 8,
    "quality": 9,
    "audio": 10,
}
BAR_I_ASSET = VIDEO_BAR_BUTTON_ROLES["asset"]
BAR_I_MODEL = VIDEO_BAR_BUTTON_ROLES["model"]
BAR_I_ASPECT = VIDEO_BAR_BUTTON_ROLES["aspect"]
BAR_I_RESOLUTION = VIDEO_BAR_BUTTON_ROLES["resolution"]
BAR_I_DURATION = VIDEO_BAR_BUTTON_ROLES["duration"]
BAR_I_AUDIO = VIDEO_BAR_BUTTON_ROLES["audio"]

POLL_TIMEOUT_RESULT = "timeout"

TAG_BAR_JS = """() => {
    document.querySelectorAll('[data-dsc]').forEach(e => e.removeAttribute('data-dsc'));
    const tbs = [...document.querySelectorAll('[role="textbox"], textarea')]
        .filter(e => !!(e.offsetWidth || e.offsetHeight));
    for (const tb of tbs) {
        let el = tb;
        for (let i = 0; i < 12 && el; i++) {
            el = el.parentElement;
            if (el && /(?:GENERATE|UNLIMITED)/i.test(el.innerText || '')) {
                el.setAttribute('data-dsc', 'bar');
                tb.setAttribute('data-dsc', 'prompt');
                return {ok: true};
            }
        }
    }
    return {ok: false};
}"""


# ---------------------------------------------------------------------------
# logging — never cookie values / tokens / paths / project names
# ---------------------------------------------------------------------------


LOG_OPAQUE_KEYS = frozenset(
    {
        "asset_name",
        "asset_name_in_ui",
        "checked",
        "cookie_names_sample",
        "dest",
        "excluded",
        "failed",
        "name",
        "names",
        "observed",
        "out",
        "out_dir",
        "path",
        "profile",
        "project_name",
        "project_slug",
        "project_url",
        "readback",
        "required",
        "requested",
        "runbook",
        "save_as",
        "slug",
        "url",
    }
)


def opaque_ref(value: Any) -> str:
    """Stable short reference for values that must not enter logs."""
    return hashlib.sha256(str(value).encode("utf-8", "replace")).hexdigest()[:16]


def log_event(event: str, err: str | None = None, **extra: Any) -> None:
    payload: dict[str, Any] = {"svc": SVC, "event": event}
    if err is not None:
        payload["err"] = f"ref:{opaque_ref(err)}"
    for k, v in sorted(extra.items()):
        payload[k] = f"ref:{opaque_ref(v)}" if k in LOG_OPAQUE_KEYS else v
    print(json.dumps(payload, sort_keys=True, ensure_ascii=False), flush=True)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------------------
# pure logic — gates, cookies, cost, state
# ---------------------------------------------------------------------------


def surface_gate_offenders(steps: list[dict[str, Any]]) -> list[dict[str, str]]:
    """Return steps with unsupported surfaces or non-V6 seedance-2.5.

    seedance-2.5 is allowed only when kind is board_video AND prompt_profile is
    exactly ptbr-talking-head-v6. All other kinds/profiles on that surface fail.
    """
    offenders: list[dict[str, str]] = []
    for s in steps:
        if not isinstance(s, dict):
            continue
        surface = str(s.get("surface") or "")
        kind = str(s.get("kind") or "")
        if surface == DIRECT_SEEDANCE_SURFACE:
            profile = str(s.get("prompt_profile") or "")
            if kind != "board_video" or profile != V6_PROMPT_PROFILE:
                offenders.append(
                    {
                        "id": str(s.get("id") or "?"),
                        "surface": (
                            f"{surface} (requires kind=board_video and "
                            f"prompt_profile={V6_PROMPT_PROFILE})"
                        ),
                        "kind": kind,
                    }
                )
            continue
        if surface not in ALLOWED_SURFACES:
            offenders.append(
                {
                    "id": str(s.get("id") or "?"),
                    "surface": surface or "(missing)",
                    "kind": kind,
                }
            )
    return offenders


def is_direct_seedance_step(step: dict[str, Any]) -> bool:
    """Direct Seedance V6 only — requires surface + exact prompt_profile."""
    return (
        str(step.get("surface") or "") == DIRECT_SEEDANCE_SURFACE
        and str(step.get("kind") or "") == "board_video"
        and str(step.get("prompt_profile") or "") == V6_PROMPT_PROFILE
    )


def direct_seedance_fixed_capabilities() -> dict[str, str]:
    """Seedance 2.5 direct surface capabilities not read from UI controls."""
    return {"audio": "native/on"}


def direct_seedance_execution_plan(step: dict[str, Any]) -> dict[str, str]:
    """Pure plan for direct Seedance board execution (no browser)."""
    _ = step
    plan = {
        "url": DIRECT_SEEDANCE_URL,
        "attachment_source": "Image Generations",
        "attachment_order": "exact",
        "prompt_enhancer": "On",
        "param_readback": "aria-label",
    }
    plan.update(direct_seedance_fixed_capabilities())
    return plan


def paid_generate_cost(
    text: str,
    numeric_tokens: list[dict[str, Any]] | None,
) -> int | None:
    """Legacy/cinema helper: Free/Unlimited may be 0; bare Generate is unreadable.

    Prefer direct_paid_generate_cost for direct V6 paid path.
    """
    t = (text or "").strip()
    if not t:
        return None

    current: list[int] = []
    if numeric_tokens is not None:
        for token in numeric_tokens:
            if token.get("struck"):
                continue
            for n in re.findall(r"\d+", str(token.get("text") or "")):
                current.append(int(n))

    looks_generate = bool(
        re.search(r"(?:generate|unlimited|free\s+gens?)", t, re.I)
    )
    if current:
        return max(current) if looks_generate else None

    if re.search(r"\b(?:unlimited|free\s+gens?)\b", t, re.I):
        return 0
    return None


def direct_paid_generate_cost(
    text: str,
    numeric_tokens: list[dict[str, Any]] | None,
) -> int | None:
    """Direct V6 paid cost: strictly positive and DOM-token consistent.

    - None / [] tokens never free (even with Free/Unlimited text).
    - Text with digits but missing/empty/inconsistent tokens → unreadable.
    - Current cost = max non-struck token amount; must be > 0.
    """
    t = (text or "").strip()
    if not t:
        return None
    if not re.search(r"generate", t, re.I):
        return None
    text_has_digits = bool(re.search(r"\d", t))
    if numeric_tokens is None or len(numeric_tokens) == 0:
        # Free labels or bare Generate with no DOM tokens are unreadable for direct paid
        return None
    current: list[int] = []
    for token in numeric_tokens:
        if token.get("struck"):
            continue
        for n in re.findall(r"\d+", str(token.get("text") or "")):
            current.append(int(n))
    if not current:
        # Digits in label but no non-struck tokens → inconsistent / unreadable
        return None
    cost = max(current)
    if cost <= 0:
        return None
    if text_has_digits:
        # Require at least one token amount appear in the button text (consistency)
        token_nums = set()
        for token in numeric_tokens:
            for n in re.findall(r"\d+", str(token.get("text") or "")):
                token_nums.add(int(n))
        text_nums = {int(n) for n in re.findall(r"\d+", t)}
        if not token_nums.intersection(text_nums):
            return None
    return cost


def paid_credit_spend_allowed(
    *,
    generate_cost: int | None = None,
    allow_paid_credits: bool = DEFAULT_ALLOW_PAID_CREDITS,
    max_paid_credits: int = DEFAULT_MAX_PAID_CREDITS,
) -> bool:
    """Fail closed: None never allowed. Free (0) ok only for legacy paths. Positive needs opt-in+cap."""
    if generate_cost is None:
        return False
    if generate_cost == 0:
        return True
    if generate_cost < 0:
        return False
    if not allow_paid_credits:
        return False
    try:
        cap = int(max_paid_credits)
    except (TypeError, ValueError):
        return False
    return generate_cost <= cap


def parse_select_uuid(name: str) -> str | None:
    m = SELECT_UUID_RE.match(str(name or "").strip())
    if not m:
        return None
    return m.group(1).lower()


def select_label_for_ui_uuid(uuid: str) -> str:
    return f"Select {str(uuid).strip().lower()}"


def direct_attachment_order_ok(expected: list[str], observed: list[str]) -> bool:
    return [str(x).lower() for x in expected] == [str(x).lower() for x in observed]


def prompt_matches_exact(intended: str, observed: str) -> bool:
    """Exact Unicode/code-point equality (no strip/normalize)."""
    return intended == observed


def mark_submission_unknown(
    state: dict[str, Any],
    step_id: str,
    *,
    note: str,
    status: str = "failed",
) -> None:
    """Persist non-retryable reconciliation state (pre-click arm or post-click fail)."""
    entry = state.setdefault(step_id, {})
    if not isinstance(entry, dict):
        entry = {}
        state[step_id] = entry
    entry["status"] = status
    entry["retryable"] = False
    entry["dispatch_attempted"] = True
    entry["submission_unknown"] = True
    entry["note"] = str(note)[:300]
    if status == "failed":
        entry["finished_at"] = utc_now_iso()


def resolve_direct_attachment_uuids(
    step: dict[str, Any],
    state: dict[str, Any],
    runbook: dict[str, Any],
) -> list[str]:
    """Map board attachments to Select UUIDs via state asset_name_in_ui.

    Fails if any attachment is not a known UI Select UUID (never invent).
    """
    by_save: dict[str, str] = {}
    for s in runbook.get("steps") or []:
        if not isinstance(s, dict):
            continue
        save = s.get("save_as")
        sid = s.get("id")
        if not save or not sid:
            continue
        entry = state.get(sid) or {}
        name = entry.get("asset_name_in_ui") if isinstance(entry, dict) else None
        if name:
            by_save[str(save)] = str(name)
            by_save[Path(str(save)).name] = str(name)

    uuids: list[str] = []
    for att in step.get("attachments") or []:
        att_s = str(att)
        ui = by_save.get(att_s) or by_save.get(Path(att_s).name)
        if not ui:
            raise ValueError(
                f"direct V6 attachment has no asset_name_in_ui Select UUID: {att_s}"
            )
        uid = parse_select_uuid(ui)
        if not uid:
            raise ValueError(
                f"direct V6 attachment UI name is not a Select UUID: {ui!r}"
            )
        uuids.append(uid)
    return uuids


def direct_param_readback_from_labels(labels: dict[str, str]) -> dict[str, str]:
    """Map exact aria-label button inner_text values to params.

    Never invents missing values. Audio is a fixed surface capability.
    """
    # Accept either aria-label keys (Model/Duration/…) or normalized keys
    def _get(*keys: str) -> str:
        for k in keys:
            if k in labels and labels[k] is not None:
                return str(labels[k]).strip()
        return ""

    rb = {
        "model": _get("Model", "model"),
        "duration": _get("Duration", "duration"),
        "aspect_ratio": _get("Ratio", "aspect_ratio"),
        "resolution": _get("Resolution", "resolution"),
    }
    rb.update(direct_seedance_fixed_capabilities())
    return rb


def crash_resume_offenders(state: dict[str, Any]) -> list[str]:
    """Step ids still marked generating (previous process died mid-job)."""
    stuck: list[str] = []
    for key, entry in state.items():
        if not isinstance(entry, dict):
            continue
        if entry.get("status") == "generating":
            stuck.append(str(key))
    return sorted(stuck)


def convert_cookies(raw: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[str]]:
    """Cookie-Editor JSON → patchright cookies; exclude fingerprint-tied names."""
    out: list[dict[str, Any]] = []
    skipped: list[str] = []
    for c in raw:
        name = c.get("name")
        if not name:
            continue
        if name in COOKIE_EXCLUDE:
            skipped.append(str(name))
            continue
        pw: dict[str, Any] = {
            "name": name,
            "value": c.get("value", ""),
            "domain": c.get("domain") or ".higgsfield.ai",
            "path": c.get("path") or "/",
            "httpOnly": bool(c.get("httpOnly")),
            "secure": bool(c.get("secure")),
        }
        if not c.get("session") and c.get("expirationDate") is not None:
            pw["expires"] = c["expirationDate"]
        ss = SAMESITE_MAP.get(str(c.get("sameSite") or "").lower())
        if ss:
            pw["sameSite"] = ss
        out.append(pw)
    return out, skipped


def generate_button_has_cost(text: str) -> bool:
    """True when GENERATE button text contains a digit (credit cost) → abort."""
    return bool(re.search(r"\d", text or ""))


def unlimited_discount_is_free(
    text: str, numeric_tokens: list[dict[str, Any]] | None
) -> bool:
    """Accept only Unlimited markup whose current, non-struck price is zero."""
    if not re.search(r"\bunlimited\b", text or "", re.I):
        return False
    if numeric_tokens is None:
        return False
    if not numeric_tokens:
        return True
    current = [
        str(token.get("text") or "").strip()
        for token in numeric_tokens
        if not token.get("struck")
    ]
    return bool(current) and all(value == "0" for value in current)


def cost_guard_ok(
    text: str, *, numeric_tokens: list[dict[str, Any]] | None = None
) -> bool:
    """Allow submission only when the free-mode label is readable and has no digits.

    Empty / unreadable button text ABORTs — it is credit-spend protection.
    """
    t = (text or "").strip()
    if not t:
        return False
    if not re.search(r"(?:generate|unlimited|free\s+gens)", t, re.I):
        return False
    if generate_button_has_cost(t):
        return unlimited_discount_is_free(t, numeric_tokens)
    return True


def mode_gate_offenders(steps: list[dict[str, Any]]) -> list[dict[str, str]]:
    """Validate CS-supported modes and attachment cardinality before the browser."""
    offenders: list[dict[str, str]] = []
    for s in steps:
        if not isinstance(s, dict) or s.get("kind") != "board_video":
            continue
        mode = (s.get("params") or {}).get("mode")
        if mode is None or mode == "":
            continue
        normalized = str(mode).upper()
        if normalized not in SUPPORTED_BOARD_MODES:
            offenders.append(
                {
                    "id": str(s.get("id") or "?"),
                    "mode": str(mode),
                    "kind": "board_video",
                    "reason": "unsupported mode",
                }
            )
            continue
        count = len(s.get("attachments") or [])
        required = {
            "T2V": (0, "exactly 0 attachments"),
            "I2V": (1, "exactly 1 attachment"),
            "R2V": (None, "at least 1 attachment"),
        }[normalized]
        expected, reason = required
        invalid = count != expected if expected is not None else count < 1
        if invalid:
            offenders.append(
                {
                    "id": str(s.get("id") or "?"),
                    "mode": str(mode),
                    "kind": "board_video",
                    "reason": f"{reason}; got {count}",
                }
            )
    return offenders


def format_mode_gate_message(offenders: list[dict[str, str]]) -> str:
    lines = [
        "unsupported board mode(s) — driver accepts only T2V/I2V/R2V "
        "(CS bar has no edit/extend toggle):"
    ]
    for o in offenders:
        lines.append(
            f"  - {o['id']} mode={o['mode']}"
            + (f" — {o['reason']}" if o.get("reason") else "")
        )
    return "\n".join(lines)


def is_valid_project_url(url: str) -> bool:
    """True when URL identifies a named CS project (/generate/@user/slug)."""
    if not url:
        return False
    base = str(url).split("?", 1)[0].rstrip("/")
    # reject bare /generate
    if re.search(r"/generate/?$", base, re.I):
        return False
    return bool(PROJECT_URL_RE.match(str(url).split("?", 1)[0]))


def normalize_resolution(value: Any) -> str:
    s = str(value or "").strip()
    if re.fullmatch(r"\d+[kK]", s):
        return s[:-1] + "K"
    if re.fullmatch(r"\d+p", s, re.I):
        return s.lower()
    return s


def normalize_duration_label(value: Any) -> str:
    if value is None or value == "":
        return ""
    s = str(value).strip().lower().rstrip("s")
    try:
        return f"{int(float(s))}s"
    except ValueError:
        return str(value).strip().lower()


def normalize_audio_label(value: Any) -> str:
    s = str(value or "").strip().lower()
    if s in ("on", "true", "1", "yes"):
        return "on"
    if s in ("off", "false", "0", "no"):
        return "off"
    if "on" in s and "off" not in s:
        return "on"
    if "off" in s:
        return "off"
    return s


def normalize_quantity(value: Any) -> str:
    s = str(value or "").strip().lower().replace(" ", "")
    s = s.replace("x", "/")  # 1x1 → 1/1 sometimes; keep digits
    m = re.search(r"(\d+)\s*[\/x]\s*(\d+)", str(value or ""), re.I)
    if m:
        return f"{m.group(1)}/{m.group(2)}"
    return s


def pick_quantity_label(candidates: list[str]) -> str:
    """Prefer quantity stepper (N/4) over variations control (1x1 → 1/1).

    Image bar has both; whole-bar first-match wrongly picks 1x1 (spike doc).
    """
    norms = [(c, normalize_quantity(c)) for c in candidates if str(c).strip()]
    for _c, n in norms:
        if re.fullmatch(r"\d+/4", n):
            return n
    for _c, n in norms:
        # skip NxN variations (1/1, 2/2…) when something else exists
        if re.fullmatch(r"(\d+)/\1", n):
            continue
        if re.fullmatch(r"\d+/\d+", n):
            return n
    return norms[0][1] if norms else ""


def normalize_model_name(value: Any) -> str:
    """Strip badges (NEW/UNLIMITED) and collapse whitespace — keep Edit etc."""
    s = str(value or "")
    # first line only (UI often stacks badge on next line)
    s = s.split("\n", 1)[0]
    s = re.sub(r"\s+", " ", s.strip().lower())
    s = re.sub(r"\b(new|unlimited)\b", "", s)
    s = re.sub(r"\s+", " ", s).strip(" ·|-")
    return s


def model_names_match(expected: Any, got: Any) -> bool:
    """Exact model NAME match after badge strip — not substring.

    'Seedance 2.5' must NOT match 'Seedance 2.5 Edit'.
    """
    exp = normalize_model_name(expected)
    got_n = normalize_model_name(got)
    if not exp or not got_n:
        return False
    return exp == got_n


def params_mismatches(
    params: dict[str, Any],
    readback: dict[str, str],
    *,
    kind: str,
) -> list[str]:
    """Hard-validate runbook params vs UI readback. Empty list = ok."""
    miss: list[str] = []
    rb = {k: str(v or "") for k, v in (readback or {}).items()}

    def _need(label: str, exp: str, got: str, *, contain: bool = False) -> None:
        if not exp:
            return
        if not got:
            miss.append(f"{label}: expected {exp!r} got {got!r}")
            return
        if contain:
            if exp not in got and got not in exp:
                miss.append(f"{label}: expected {exp!r} got {got!r}")
        elif exp != got:
            miss.append(f"{label}: expected {exp!r} got {got!r}")

    if kind in ("board_video", "board_video_direct"):
        if params.get("model"):
            if not model_names_match(params["model"], rb.get("model")):
                miss.append(
                    f"model: expected {params['model']!r} got {rb.get('model')!r}"
                )
        if params.get("duration") is not None:
            _need(
                "duration",
                normalize_duration_label(params["duration"]),
                normalize_duration_label(rb.get("duration")),
            )
        if params.get("resolution"):
            _need(
                "resolution",
                normalize_resolution(params["resolution"]).lower(),
                normalize_resolution(rb.get("resolution")).lower(),
            )
        if params.get("aspect_ratio"):
            exp_a = str(params["aspect_ratio"]).strip()
            got_a = rb.get("aspect_ratio", "").strip()
            # Direct: exact normalized equality; Cinema: allow containment
            _need(
                "aspect_ratio",
                exp_a,
                got_a,
                contain=(kind != "board_video_direct"),
            )
        if kind == "board_video_direct":
            # Seedance 2.5 direct: audio is a fixed surface capability (native/on),
            # not a fabricated UI control readback.
            exp_audio = str(
                params.get("audio")
                or direct_seedance_fixed_capabilities()["audio"]
            ).strip().lower()
            got_audio = str(rb.get("audio") or "").strip().lower()
            _need("audio", exp_audio, got_audio, contain=False)
        else:
            # Cinema boards require audio ON — empty readback is a failure
            got_audio = normalize_audio_label(rb.get("audio"))
            _need("audio", "on", got_audio)
    else:
        # master / derived — always require Nano Banana Pro (runbook may omit model)
        if not model_names_match("Nano Banana Pro", rb.get("model")):
            miss.append(
                f"model: expected 'Nano Banana Pro' got {rb.get('model')!r}"
            )
        if params.get("resolution"):
            _need(
                "resolution",
                normalize_resolution(params["resolution"]).lower(),
                normalize_resolution(rb.get("resolution")).lower(),
            )
        if params.get("aspect_ratio"):
            exp_a = str(params["aspect_ratio"]).strip()
            got_a = rb.get("aspect_ratio", "").strip()
            _need("aspect_ratio", exp_a, got_a, contain=True)
        if params.get("quantity"):
            _need(
                "quantity",
                normalize_quantity(params["quantity"]),
                pick_quantity_label([rb.get("quantity") or ""])
                or normalize_quantity(rb.get("quantity")),
            )
    return miss


def infer_job_terminal(
    baseline: dict[str, Any],
    current: dict[str, Any],
    *,
    body_low: str,
) -> str | None:
    """Return done|failed|nsfw or None if still running.

    done only when THIS submission produced new media vs baseline — not when
    leftover video/download text from a previous board is on the page.
    """
    low = body_low or ""
    if any(k in low for k in ("nsfw", "sensitive", "safety", "prohibited content")):
        return "nsfw"
    if "generation failed" in low or re.search(r"\bfailed\b", low):
        if "could not" in low or "generation failed" in low or "failed to" in low:
            return "failed"
    base_srcs = set(baseline.get("srcs") or [])
    cur_srcs = set(current.get("srcs") or [])
    new_srcs = cur_srcs - base_srcs
    pending = int(current.get("pending") or 0)
    if new_srcs and pending == 0:
        return "done"
    return None


def record_take(state: dict[str, Any], step_id: str) -> None:
    """Increment takes when a Generate submission actually happens."""
    entry = state.setdefault(step_id, {})
    if not isinstance(entry, dict):
        entry = {}
        state[step_id] = entry
    entry["takes"] = int(entry.get("takes") or 0) + 1


def attachment_order_ok(expected: list[str], observed: list[str]) -> bool:
    """True only when the complete observed chip list matches the request."""
    return list(expected) == list(observed)


def select_card_delta(before: list[str], observed: list[str]) -> list[str]:
    """Return newly rendered asset-card labels, preserving UI order."""
    known = set(before)
    return [label for label in observed if label and label not in known]


def observed_chip_order_ok(requested: list[str], observed_labels: list[str]) -> bool:
    """Verify names when readable, otherwise the UI's opaque Image-N order."""
    if list(requested) == list(observed_labels):
        return True
    return list(observed_labels) == [f"Image {i}" for i in range(1, len(requested) + 1)]


def is_poll_timeout(result: str) -> bool:
    return result == POLL_TIMEOUT_RESULT


def eligibility_card_result_ok(status_text: str) -> bool:
    """True only when the card reports a positive eligible outcome."""
    low = (status_text or "").strip().lower()
    if not low:
        return False
    if any(
        k in low
        for k in (
            "ineligible",
            "not eligible",
            "failed",
            "pending",
            "error",
            "denied",
            "rejected",
        )
    ):
        return False
    if re.search(r"\b(eligible|passed|approved|ok|success)\b", low):
        return True
    return False


def download_folder_required(project_slug: str | None) -> bool:
    """Project folder selection on /asset/all is always mandatory before download."""
    return True


def folder_selection_ok(*, selected: bool) -> bool:
    return bool(selected)


class PollTimeoutStop(Exception):
    """Poll timed out after Generate — leave step generating and stop the run."""

    def __init__(self, step_id: str):
        self.step_id = step_id
        super().__init__(f"poll timeout for {step_id} — left generating for human reconcile")


def eligibility_check_plan(master_ui_names: list[str]) -> list[str]:
    return list(master_ui_names)


def eligibility_result_ok(
    *,
    required: list[str],
    checked: list[str],
    failed: list[str],
) -> bool:
    if failed:
        return False
    if not required:
        return True  # asset-free / T2V: nothing to check
    return set(required).issubset(set(checked))


def redact_project_url(url: str) -> str:
    """Redact @handle from CS project URLs for logs (state.json keeps full URL)."""
    if not url:
        return ""
    return re.sub(r"/@[^/]+/", "/@…/", str(url))


def pick_media_candidate(
    items: list[dict[str, str]],
    *,
    media_kind: str,
    baseline_srcs: set[str] | list[str],
    job_srcs: set[str] | list[str] | None = None,
) -> dict[str, str] | None:
    """Pick THIS job's media by type, excluding baseline and unrelated srcs."""
    base = set(baseline_srcs or [])
    job = set(job_srcs) if job_srcs is not None else None
    want = "video" if media_kind == "video" else "img"
    for it in items:
        if not isinstance(it, dict):
            continue
        src = str(it.get("src") or "")
        tag = str(it.get("tag") or "")
        if not src or src in base:
            continue
        if job is not None and src not in job:
            continue
        if tag == want:
            return it
    return None


def final_run_exit_code(runbook: dict[str, Any], state: dict[str, Any]) -> int:
    """0 only when every step is done; failed/pending/generating → nonzero."""
    for s in runbook.get("steps") or []:
        if not isinstance(s, dict) or not s.get("id"):
            continue
        if step_status(state, s["id"]) != "done":
            return 1
    return 0


def is_local_attachment_path(path: str) -> bool:
    """Local YAML reference (refs/...) or non-generated absolute/relative file path."""
    p = str(path or "").strip()
    if not p:
        return False
    if p.startswith("assets/") or p.startswith("renders/"):
        return False
    if p.startswith("refs/") or p.startswith("./refs/"):
        return True
    # bare filename with image/video extension outside out tree
    if re.search(r"\.(jpe?g|png|webp|gif|mp4|mov|webm)$", p, re.I):
        if "://" not in p:
            return True
    return False


def is_http_attachment_ref(value: str) -> bool:
    return bool(re.match(r"^https?://", str(value or ""), re.I))


MAX_REMOTE_ATTACHMENT_BYTES = 100 * 1024 * 1024


def download_http_attachment(url: str) -> Path:
    """Download a declared HTTP(S) reference to a temporary local file."""
    if not is_http_attachment_ref(url):
        raise ValueError("attachment URL must use HTTP(S)")
    parsed = urllib.parse.urlparse(url)
    suffix = Path(parsed.path).suffix
    fd, raw_path = tempfile.mkstemp(prefix="seedance-ref-", suffix=suffix)
    path = Path(raw_path)
    log_event("remote_attachment_download_start", url=url)
    total = 0
    try:
        with os.fdopen(fd, "wb") as out:
            with urllib.request.urlopen(url, timeout=60) as response:
                length = response.headers.get("Content-Length")
                if length and int(length) > MAX_REMOTE_ATTACHMENT_BYTES:
                    raise RuntimeError("remote attachment exceeds size limit")
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > MAX_REMOTE_ATTACHMENT_BYTES:
                        raise RuntimeError("remote attachment exceeds size limit")
                    out.write(chunk)
        log_event("remote_attachment_downloaded", url=url, bytes=total)
        return path
    except Exception as e:  # noqa: BLE001
        try:
            path.unlink()
        except OSError as cleanup_error:
            log_event(
                "remote_attachment_cleanup_failed",
                err=str(cleanup_error),
                path=str(path),
            )
        log_event("remote_attachment_download_failed", err=str(e), url=url)
        raise RuntimeError("remote attachment download failed") from e


def resolve_attachments(
    step: dict[str, Any],
    state: dict[str, Any],
    runbook: dict[str, Any],
) -> list[dict[str, str]]:
    """Map step.attachments to ui names or local file uploads (never invent @ids)."""
    by_save: dict[str, str] = {}
    for s in runbook.get("steps") or []:
        if not isinstance(s, dict):
            continue
        save = s.get("save_as")
        sid = s.get("id")
        if not save or not sid:
            continue
        entry = state.get(sid) or {}
        name = entry.get("asset_name_in_ui") if isinstance(entry, dict) else None
        if name:
            by_save[str(save)] = str(name)
            by_save[Path(str(save)).name] = str(name)

    out: list[dict[str, str]] = []
    for att in step.get("attachments") or []:
        att_s = str(att)
        ui = by_save.get(att_s) or by_save.get(Path(att_s).name)
        if ui:
            out.append({"source": "ui", "name": ui})
        elif is_http_attachment_ref(att_s):
            out.append({"source": "url", "url": att_s})
        elif is_local_attachment_path(att_s):
            out.append({"source": "local", "path": att_s})
        else:
            out.append({"source": "unknown", "ref": att_s})
    return out


def load_json(path: Path) -> dict[str, Any]:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError(f"{path} root must be an object")
    return data


def save_state(path: Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False, sort_keys=True)
        f.write("\n")
    tmp.replace(path)


def initial_state_from_runbook(runbook: dict[str, Any]) -> dict[str, Any]:
    """Mirror shotlist.initial_state for tests / empty state files."""
    state: dict[str, Any] = {
        "project_name": None,
        "project_slug": None,
        "project_url": None,
    }
    for s in runbook.get("steps") or []:
        if not isinstance(s, dict) or not s.get("id"):
            continue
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


def mark_generating(
    state: dict[str, Any],
    step_id: str,
    *,
    started_at: str | None = None,
) -> None:
    entry = state.setdefault(step_id, {})
    if not isinstance(entry, dict):
        entry = {}
        state[step_id] = entry
    entry["status"] = "generating"
    entry["started_at"] = started_at or utc_now_iso()
    entry["finished_at"] = None


def mark_terminal(
    state: dict[str, Any],
    step_id: str,
    *,
    status: str,
    finished_at: str | None = None,
    note: str | None = None,
    output_file: str | None = None,
    retryable: bool | None = None,
    takes_delta: int = 0,
    extra: dict[str, Any] | None = None,
) -> None:
    entry = state.setdefault(step_id, {})
    if not isinstance(entry, dict):
        entry = {}
        state[step_id] = entry
    entry["status"] = status
    entry["finished_at"] = finished_at or utc_now_iso()
    if note is not None:
        entry["note"] = note
    if output_file is not None:
        entry["output_file"] = output_file
    if retryable is not None:
        entry["retryable"] = retryable
    if takes_delta:
        entry["takes"] = int(entry.get("takes") or 0) + takes_delta
    if extra:
        for k, v in extra.items():
            entry[k] = v


def step_status(state: dict[str, Any], step_id: str) -> str:
    entry = state.get(step_id)
    if isinstance(entry, dict):
        return str(entry.get("status") or "pending")
    return "pending"


def step_retryable(state: dict[str, Any], step_id: str) -> bool:
    entry = state.get(step_id)
    return not isinstance(entry, dict) or entry.get("retryable", True) is not False


def ready_steps(
    runbook: dict[str, Any],
    state: dict[str, Any],
    attempted: set[str] | None = None,
) -> list[dict[str, Any]]:
    """Steps runnable now: pending, or failed not yet attempted this run.

    Same-run loop prevention uses `attempted` (add after each try) so a failed
    step is not infinitely resubmitted. A LATER run passes attempted=None/empty
    and may retry failed steps (SKILL.md revision loop). generating/done never.
    """
    tried = attempted or set()
    ready: list[dict[str, Any]] = []
    for s in runbook.get("steps") or []:
        if not isinstance(s, dict) or not s.get("id"):
            continue
        sid = s["id"]
        st = step_status(state, sid)
        if st == "done" or st == "generating":
            continue
        if st == "failed" and not step_retryable(state, sid):
            continue
        if st == "failed" and sid in tried:
            continue
        if st not in ("pending", "failed"):
            continue
        deps = s.get("depends_on") or []
        if all(step_status(state, d) == "done" for d in deps):
            ready.append(s)
    return ready


def format_surface_gate_message(offenders: list[dict[str, str]]) -> str:
    lines = [
        "unsupported surface(s) — driver accepts cinema-studio, nano-banana-pro, "
        "seedance-2.5:"
    ]
    for o in offenders:
        lines.append(f"  - {o['id']} surface={o['surface']} kind={o.get('kind')}")
    return "\n".join(lines)


def format_crash_gate_message(stuck: list[str]) -> str:
    lines = [
        "crash-resume gate: step(s) still 'generating' — check CS history, "
        "then set done/failed or pending by hand:",
    ]
    for sid in stuck:
        lines.append(f"  - {sid}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# browser helpers (lazy patchright)
# ---------------------------------------------------------------------------


def _require_patchright():
    try:
        from patchright.sync_api import sync_playwright  # type: ignore
    except ImportError as e:
        log_event("patchright_missing", err=str(e))
        raise SystemExit(
            "patchright not installed — pip install -r scripts/requirements.txt "
            "&& patchright install chromium"
        ) from e
    return sync_playwright


def launch_persistent_context(
    *,
    profile_dir: Path,
    headless: bool = False,
):
    """Launch headful Chromium persistent context (call under xvfb when no DISPLAY)."""
    sync_playwright = _require_patchright()
    profile_dir.mkdir(parents=True, exist_ok=True)
    pw = sync_playwright().start()
    ctx = pw.chromium.launch_persistent_context(
        user_data_dir=str(profile_dir),
        headless=headless,
        viewport={"width": 1440, "height": 900},
        locale="pt-BR",
        timezone_id="America/Sao_Paulo",
        args=["--disable-blink-features=AutomationControlled"],
    )
    return pw, ctx


def page_from_context(ctx):
    return ctx.pages[0] if ctx.pages else ctx.new_page()


def session_is_alive(page, ctx) -> bool:
    """__session cookie present AND no visible Log in / Sign in button."""
    try:
        names = [c["name"] for c in ctx.cookies("https://higgsfield.ai")]
    except Exception as e:  # noqa: BLE001
        log_event("session_cookie_read_failed", err=str(e))
        names = []
    has_session = "__session" in names
    try:
        has_login = page.evaluate(
            """() => {
                const links = [...document.querySelectorAll('a,button')]
                    .map(e => (e.innerText||'').trim());
                return links.some(t => /^(log ?in|sign ?in)$/i.test(t));
            }"""
        )
    except Exception as e:  # noqa: BLE001
        log_event("session_ui_check_failed", err=str(e))
        has_login = True
    log_event(
        "session_check",
        has_session=has_session,
        has_login_button=bool(has_login),
        cookie_names_sample=[n for n in names if not n.startswith("__")][:8],
    )
    return bool(has_session) and not bool(has_login)


def import_cookies_file(ctx, cookies_path: Path) -> None:
    """Import Cookie-Editor JSON; delete file after successful import. Never log values."""
    raw = json.loads(cookies_path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError("cookies.json must be a JSON array")
    cookies, skipped = convert_cookies(raw)
    log_event(
        "cookies_import",
        imported=len(cookies),
        excluded=skipped,
        names=[c["name"] for c in cookies],
    )
    ctx.add_cookies(cookies)
    try:
        cookies_path.unlink()
        log_event("cookies_file_deleted", path=str(cookies_path))
    except OSError as e:
        log_event("cookies_file_delete_failed", err=str(e), path=str(cookies_path))


def ensure_session(page, ctx, *, cookies_path: Path | None) -> None:
    page.goto(HIGGSFIELD_HOME, wait_until="domcontentloaded", timeout=60000)
    time.sleep(10)  # Clerk background refresh
    if session_is_alive(page, ctx):
        log_event("session_ok")
        return
    if cookies_path and cookies_path.is_file():
        log_event("session_dead_importing_cookies")
        import_cookies_file(ctx, cookies_path)
        page.goto(HIGGSFIELD_HOME, wait_until="domcontentloaded", timeout=60000)
        time.sleep(10)
        if session_is_alive(page, ctx):
            log_event("session_ok_after_import")
            return
    log_event("session_dead", err="need fresh cookies.json")
    raise SystemExit(2)


def dismiss_promo(page) -> None:
    """Dismiss visible promo if present.

    Confirmed absent / non-visible is benign. Presence/visibility locator
    exceptions structured-log and abort. Visible dismiss failure aborts.
    """
    try:
        promo = page.locator('div:has-text("Win credits")')
        count = promo.count()
    except Exception as e:  # noqa: BLE001
        log_event("promo_presence_check_failed", err=str(e))
        raise RuntimeError("promo presence check failed — aborting") from e
    if count == 0:
        return
    try:
        visible = bool(promo.first.is_visible())
    except Exception as e:  # noqa: BLE001
        log_event("promo_visibility_check_failed", err=str(e))
        raise RuntimeError("promo visibility check failed — aborting") from e
    if not visible:
        return
    try:
        page.locator('div:has-text("Win credits") >> xpath=.. >> button').first.click(
            timeout=2000
        )
        log_event("promo_dismissed", ok=True)
    except Exception as e:  # noqa: BLE001
        log_event("promo_dismiss_failed", err=str(e))
        raise RuntimeError("visible promo dismiss failed — aborting") from e


def tag_bar(page) -> bool:
    result = page.evaluate(TAG_BAR_JS)
    return bool(result and result.get("ok"))


def wait_for_generator_bar(page, *, timeout: float = 30.0) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if tag_bar(page):
            log_event("generator_bar_ready")
            return
        time.sleep(0.5)
    log_event("generator_bar_timeout", err="Cinema Studio generator bar did not load")
    raise RuntimeError("Cinema Studio generator bar did not load")


def bar_buttons(page):
    return page.locator(
        'xpath=//*[@data-dsc="bar"]//button['
        'not(ancestor::*[@data-lexical-decorator="true"] '
        'or ancestor::*[@data-reorder-item])'
        ']'
    )


def bar_generate_index(page) -> int | None:
    btns = bar_buttons(page)
    for i in range(btns.count() - 1, -1, -1):
        button = btns.nth(i)
        if button.get_attribute("role") == "switch":
            continue
        label = (button.inner_text() or "").strip()
        if not label:
            label = (
                button.get_attribute("aria-label")
                or button.get_attribute("title")
                or ""
            ).strip()
        if re.search(r"(?:generate|unlimited|free\s+gens)", label, re.I):
            return i
    return None


def find_generate_button(page):
    """Find the visible Generate/Unlimited action outside the settings bar."""
    buttons = page.locator("button")
    for i in range(buttons.count()):
        button = buttons.nth(i)
        try:
            if not button.is_visible():
                continue
            label = (button.inner_text() or "").strip()
            if button.get_attribute("role") == "switch":
                continue
            if re.match(r"^(?:generate|unlimited|free\s+gens?)\b", label, re.I):
                return button
        except Exception:  # noqa: BLE001
            continue
    return None


def generate_button_numeric_tokens(button) -> list[dict[str, Any]] | None:
    """Read visible numeric leaf nodes and whether their price is struck through."""
    if button is None:
        return None
    try:
        tokens = button.evaluate(
            """button => {
                const visible = e => !!e && (!!e.offsetWidth || !!e.offsetHeight);
                return [...button.querySelectorAll('*')]
                    .filter(visible)
                    .filter(e => [...e.children].filter(visible).length === 0)
                    .map(e => {
                        const text = (e.innerText || e.textContent || '')
                            .trim().replace(/\\s+/g, ' ');
                        if (!/\\d/.test(text)) return null;
                        const style = getComputedStyle(e);
                        return {
                            text: text.slice(0, 24),
                            struck: style.textDecorationLine.includes('line-through')
                                || /\\bline-through\\b/i.test(String(e.className || '')),
                        };
                    })
                    .filter(Boolean);
            }"""
        )
        return list(tokens or [])
    except Exception as e:  # noqa: BLE001
        log_event("generate_button_inspect_failed", err=str(e))
        return None


def bar_generate_text(page) -> str:
    tag_bar(page)
    button = find_generate_button(page)
    if button is not None:
        return (button.inner_text() or "").strip()
    btns = bar_buttons(page)
    n = btns.count()
    if n == 0:
        # fallback global
        try:
            return page.locator('button:has-text("Generate")').first.inner_text(
                timeout=2000
            )
        except Exception:  # noqa: BLE001
            return ""
    i = bar_generate_index(page)
    if i is None:
        return ""
    button = btns.nth(i)
    text = (button.inner_text() or "").strip()
    return text or (
        button.get_attribute("aria-label")
        or button.get_attribute("title")
        or ""
    ).strip()


def cost_guard_or_abort(page, step_id: str) -> None:
    button = find_generate_button(page)
    text = (
        (button.inner_text() or "").strip()
        if button is not None
        else bar_generate_text(page)
    )
    tokens = generate_button_numeric_tokens(button)
    ok = cost_guard_ok(text, numeric_tokens=tokens)
    log_event(
        "cost_guard",
        step_id=step_id,
        button_text_len=len(text or ""),
        has_digit=generate_button_has_cost(text),
        numeric_tokens_read=len(tokens) if tokens is not None else None,
        unlimited_zero=unlimited_discount_is_free(text, tokens),
        ok=ok,
    )
    if not ok:
        reason = (
            "empty/unreadable GENERATE button"
            if not (text or "").strip()
            or not re.search(r"(?:generate|unlimited)", text or "", re.I)
            else (
                "UNLIMITED button has a non-zero current price or unreadable price markup"
                if re.search(r"\bunlimited\b", text or "", re.I)
                else "GENERATE shows credit cost — Unlimited not active"
            )
        )
        log_event("cost_guard_abort", err=reason, step_id=step_id)
        raise RuntimeError(f"cost guard: {reason} for {step_id}")


def fill_prompt(page, prompt: str) -> None:
    tag_bar(page)
    tb = page.locator('[data-dsc="prompt"]').first
    tb.click(timeout=5000)
    try:
        tag = tb.evaluate("e => e.tagName")
    except Exception:  # noqa: BLE001
        tag = ""
    if tag == "TEXTAREA":
        tb.fill(prompt)
    else:
        # Lexical contenteditable — fill is exact and avoids per-key timeouts.
        tb.fill(prompt)


def read_prompt_editor(page) -> str:
    """Read tagged prompt editor contents (never log the returned text)."""
    tag_bar(page)
    box = page.locator('[data-dsc="prompt"]').first
    try:
        tag = box.evaluate("e => e.tagName")
    except Exception:  # noqa: BLE001
        tag = ""
    if tag == "TEXTAREA":
        return box.input_value()
    return box.inner_text()


def require_prompt_exact(page, intended: str) -> None:
    """Require exact Unicode equality after fill. Never logs prompt body."""
    observed = read_prompt_editor(page)
    if not prompt_matches_exact(intended, observed):
        log_event(
            "prompt_readback_mismatch",
            err="editor bytes differ from intended",
            intended_len=len(intended),
            observed_len=len(observed),
        )
        raise RuntimeError("prompt editor does not match intended payload exactly")


def click_visible_exact(page, text: str, *, timeout: int = 2000) -> None:
    """Click the first visible exact-text match; popovers duplicate hidden options."""
    matches = page.get_by_text(str(text), exact=True)
    for i in range(matches.count()):
        candidate = matches.nth(i)
        if candidate.is_visible():
            button = candidate.locator("xpath=ancestor-or-self::button[1]")
            if button.count() and button.first.is_visible():
                button.first.click(timeout=timeout)
                return
            option = candidate.locator(
                "xpath=ancestor-or-self::*[@role='option' or @role='menuitem'][1]"
            )
            if option.count() and option.first.is_visible():
                option.first.click(timeout=timeout)
                return
            candidate.click(timeout=timeout)
            return
    raise RuntimeError(f"visible option not found: {text!r}")


def ensure_unlimited(page) -> bool:
    """Enable the Cinema Studio model's explicit Unlimited mode switch."""
    tag_bar(page)
    switches = page.locator('[data-dsc="bar"] [role="switch"]')
    for i in range(switches.count()):
        switch = switches.nth(i)
        label = (
            switch.get_attribute("aria-label")
            or switch.locator("xpath=..").inner_text()
            or ""
        )
        if "unlimited" not in label.lower():
            continue
        if switch.get_attribute("aria-checked") == "true":
            log_event("unlimited_check", ok=True)
            return True
        try:
            switch.click(timeout=2000)
            time.sleep(0.5)
        except Exception as e:  # noqa: BLE001
            log_event("unlimited_click_failed", err=str(e))
            return False
        ok = switch.get_attribute("aria-checked") == "true"
        log_event("unlimited_check", ok=ok)
        return ok
    log_event("unlimited_not_found")
    return False


def switch_mode(page, mode: str) -> None:
    """mode: 'Image' or 'Video' — Y-proximity to bar, exact text (not top nav)."""
    tag_bar(page)
    found = page.evaluate(
        """(mode) => {
            const bar = document.querySelector('[data-dsc="bar"]');
            if (!bar) return false;
            const br = bar.getBoundingClientRect();
            const midY = br.top + br.height / 2;
            const cands = [...document.querySelectorAll('button, a, div, span')]
                .filter(e => (e.innerText || '').trim() === mode)
                .filter(e => !!(e.offsetWidth || e.offsetHeight))
                .map(e => {
                    const r = e.getBoundingClientRect();
                    return {e, dy: Math.abs((r.top + r.height/2) - midY)};
                })
                .filter(c => c.dy < 200)
                .sort((a,b) => a.dy - b.dy);
            if (cands[0]) {
                cands[0].e.setAttribute('data-dsc', 'mode-btn');
                return true;
            }
            return false;
        }""",
        mode,
    )
    if not found:
        log_event("mode_switch_failed", err="mode control not found", mode=mode)
        raise RuntimeError(f"could not find {mode} mode control")
    try:
        page.locator('[data-dsc="mode-btn"]').first.click(timeout=3000)
        time.sleep(1.5)
    except Exception as e:  # noqa: BLE001
        log_event("mode_switch_failed", err=str(e), mode=mode)
        raise RuntimeError(f"could not switch to {mode} mode") from e


def set_video_params(page, params: dict[str, Any]) -> dict[str, str]:
    """Apply duration/resolution/aspect/model/audio; return read-back strings."""
    tag_bar(page)
    btns = bar_buttons(page)
    readback: dict[str, str] = {}

    def click_bar(i: int) -> None:
        tag_bar(page)
        current = bar_buttons(page)
        if current.count() <= i:
            log_event("bar_button_missing", err="settings button index unavailable", index=i)
            raise RuntimeError(f"settings button index unavailable: {i}")
        current.nth(i).click(timeout=3000)
        time.sleep(0.8)

    model = params.get("model") or "Seedance 2.5"
    click_bar(BAR_I_MODEL)
    try:
        # Prefer exact visible name; avoid matching longer siblings (… Edit)
        click_visible_exact(page, str(model), timeout=3000)
        time.sleep(0.5)
    except Exception:
        try:
            page.get_by_role("option", name=re.compile(rf"^{re.escape(str(model))}$")).first.click(
                timeout=2000
            )
        except Exception as e:  # noqa: BLE001
            log_event("model_pick_failed", err=str(e), model=str(model))
            raise RuntimeError(f"could not select model {model!r}") from e
    page.keyboard.press("Escape")
    time.sleep(0.3)

    # Model changes rehydrate the whole bar (CS 3.5 and Seedance 2.5 have
    # different button layouts). Re-tag and reacquire before using indices.
    tag_bar(page)
    btns = bar_buttons(page)

    if params.get("aspect_ratio"):
        click_bar(BAR_I_ASPECT)
        try:
            click_visible_exact(page, str(params["aspect_ratio"]), timeout=2000)
        except Exception as e:  # noqa: BLE001
            log_event("aspect_pick_failed", err=str(e))
        page.keyboard.press("Escape")

    if params.get("resolution"):
        click_bar(BAR_I_RESOLUTION)
        try:
            click_visible_exact(page, str(params["resolution"]), timeout=2000)
        except Exception as e:  # noqa: BLE001
            log_event("resolution_pick_failed", err=str(e))
        page.keyboard.press("Escape")

    if params.get("duration") is not None:
        click_bar(BAR_I_DURATION)
        # duration popup is a slider/stepper (spike) — drive it, not log-only
        dur = int(params["duration"])
        set_duration_seconds(page, dur)
        page.keyboard.press("Escape")

    # audio ON for boards
    tag_bar(page)
    btns = bar_buttons(page)
    try:
        audio_txt = (btns.nth(BAR_I_AUDIO).inner_text() or "").strip().lower()
        if "off" in audio_txt:
            btns.nth(BAR_I_AUDIO).click(timeout=2000)
            time.sleep(0.3)
    except Exception as e:  # noqa: BLE001
        log_event("audio_toggle_failed", err=str(e))

    # Field-verified: enabling Unlimited rehydrates the bar and resets duration.
    # Set it before the final duration write so the readback matches the board.
    if not ensure_unlimited(page):
        raise RuntimeError("Unlimited not confirmed on — aborting before Generate")

    if params.get("duration") is not None:
        click_bar(BAR_I_DURATION)
        set_duration_seconds(page, int(params["duration"]))
        page.keyboard.press("Escape")

    tag_bar(page)
    btns = bar_buttons(page)
    for key, idx in (
        ("model", BAR_I_MODEL),
        ("aspect_ratio", BAR_I_ASPECT),
        ("resolution", BAR_I_RESOLUTION),
        ("duration", BAR_I_DURATION),
        ("audio", BAR_I_AUDIO),
    ):
        try:
            if btns.count() > idx:
                readback[key] = (btns.nth(idx).inner_text() or "").strip()
        except Exception:  # noqa: BLE001
            readback[key] = ""
    return readback


def ensure_prompt_enhancer_on(page) -> bool:
    """Target input[name=enhancePrompt], check if needed, prove is_checked()."""
    try:
        enhancer = page.locator(PROMPT_ENHANCER_SELECTOR).first
        if not enhancer.count():
            log_event("prompt_enhancer_missing", err="input[name=enhancePrompt] missing")
            return False
        if not enhancer.is_checked():
            enhancer.check(force=True)
            time.sleep(0.2)
        ok = bool(enhancer.is_checked())
        log_event("prompt_enhancer_check", ok=ok)
        return ok
    except Exception as e:  # noqa: BLE001
        log_event("prompt_enhancer_failed", err=str(e))
        return False


def read_direct_seedance_params(page) -> dict[str, str]:
    """Exact button[aria-label=Model|Duration|Ratio|Resolution] inner_text readback.

    Never substitutes requested values for missing controls.
    """
    labels: dict[str, str] = {}
    for aria in ("Model", "Duration", "Ratio", "Resolution"):
        try:
            b = page.locator(f'button[aria-label="{aria}"]').first
            if b.count():
                labels[aria] = (b.inner_text() or "").strip()
            else:
                labels[aria] = ""
        except Exception as e:  # noqa: BLE001
            log_event(
                "direct_param_readback_failed",
                err=str(e),
                control=aria,
            )
            labels[aria] = ""
    return direct_param_readback_from_labels(labels)


def set_direct_seedance_params(page, params: dict[str, Any]) -> dict[str, str]:
    """Apply duration on direct surface; enhancer On; exact aria-label readback."""
    if params.get("duration") is not None:
        try:
            page.locator('button[aria-label="Duration"]').first.click(timeout=3000)
            set_duration_seconds(page, int(params["duration"]))
            page.keyboard.press("Escape")
        except Exception as e:  # noqa: BLE001
            log_event("direct_duration_set_failed", err=str(e))
    if not ensure_prompt_enhancer_on(page):
        raise RuntimeError("Prompt enhancer not On — aborting before Generate")
    # Exact labels only — never fill missing keys from requested params
    return read_direct_seedance_params(page)


def direct_reference_ids(page) -> list[str]:
    """Ordered thumbnail UUIDs on direct Seedance (field-verified geometry)."""
    try:
        ids = page.evaluate(
            """() => [...document.querySelectorAll('img')]
            .filter(e => {
                const r = e.getBoundingClientRect();
                return r.x < 320 && r.y > 330 && r.y < 500 && r.width >= 32 && r.width <= 80;
            })
            .map(e => (e.currentSrc || e.src || '').match(
                /([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})_min\\.webp/i
            ))
            .filter(Boolean).map(m => m[1].toLowerCase())"""
        )
        return [str(x).lower() for x in (ids or [])]
    except Exception as e:  # noqa: BLE001
        log_event("direct_reference_ids_failed", err=str(e))
        return []


def clear_direct_references(page) -> None:
    """Clear stale direct refs via field-verified thumbnail close buttons."""
    for _ in range(10):
        try:
            removed = page.evaluate(
                """() => {
                    const imgs = [...document.querySelectorAll('img')].filter(e => {
                        const r = e.getBoundingClientRect();
                        return r.x < 320 && r.y > 330 && r.y < 500
                            && r.width >= 32 && r.width <= 80;
                    });
                    if (!imgs.length) return false;
                    const r = imgs[0].getBoundingClientRect();
                    const b = [...document.querySelectorAll('button')].find(e => {
                        const q = e.getBoundingClientRect();
                        return q.width >= 14 && q.width <= 20 && q.height >= 14
                            && q.height <= 20
                            && q.x >= r.right - 12 && q.x <= r.right + 12
                            && q.y >= r.top - 12 && q.y <= r.top + 4;
                    });
                    if (!b) return false;
                    b.click();
                    return true;
                }"""
            )
        except Exception as e:  # noqa: BLE001
            log_event("clear_direct_ref_failed", err=str(e))
            break
        if not removed:
            break
        time.sleep(0.5)
    left = direct_reference_ids(page)
    if left:
        raise RuntimeError(f"could not clear direct references: {left}")


def open_direct_picker(page) -> None:
    """Open direct Add references / plus control (field-verified)."""
    add = page.locator("button").filter(has_text="Add references")
    if add.count() and add.first.is_visible():
        add.first.click(timeout=5000)
        return
    tagged = page.evaluate(
        """() => {
            document.querySelectorAll('[data-direct-add-ref]')
                .forEach(e => e.removeAttribute('data-direct-add-ref'));
            const b = [...document.querySelectorAll('button')].find(e => {
                const r = e.getBoundingClientRect();
                return r.x < 150 && r.y > 330 && r.y < 500
                    && Math.round(r.width) === 48 && Math.round(r.height) === 48;
            });
            if (!b) return false;
            b.setAttribute('data-direct-add-ref', '1');
            return true;
        }"""
    )
    if not tagged:
        raise RuntimeError("direct add-reference control missing")
    page.locator('[data-direct-add-ref="1"]').click(timeout=5000)


def close_direct_picker(page) -> None:
    close = page.locator('button[aria-label="Close assets picker"]')
    if close.count() and close.first.is_visible():
        close.first.click(force=True)
        time.sleep(0.4)


def attach_direct_select_uuid(page, uuid: str) -> None:
    """Open direct picker → Image Generations → Select {uuid}."""
    selector = select_label_for_ui_uuid(uuid)
    open_direct_picker(page)
    root = page.locator("[data-assets-picker]")
    root.wait_for(state="visible", timeout=5000)
    root.get_by_text("Image Generations", exact=True).first.click(force=True)
    target = root.get_by_role("button", name=selector, exact=True)
    target.wait_for(state="visible", timeout=10000)
    target.first.click(force=True)
    time.sleep(0.8)
    close_direct_picker(page)


def apply_direct_attachments_in_order(page, uuids: list[str]) -> list[str]:
    """Clear stale, attach Select UUIDs in order, verify complete ordered list."""
    expected = [str(u).lower() for u in uuids]
    current = direct_reference_ids(page)
    if current != expected[: len(current)]:
        log_event(
            "clearing_stale_direct_references",
            observed=current[:10],
            expected_prefix=expected[: len(current)],
        )
        clear_direct_references(page)
        current = []
    for uid in expected[len(current) :]:
        attach_direct_select_uuid(page, uid)
    observed = direct_reference_ids(page)
    if not direct_attachment_order_ok(expected, observed):
        log_event(
            "direct_attach_order_failed",
            err="uuid order mismatch",
            requested=expected,
            observed=observed[:20],
        )
        raise RuntimeError(
            f"direct attachment order mismatch: requested={expected} observed={observed}"
        )
    log_event("direct_attachments_applied", names=expected, observed=observed[:20])
    return observed


def click_generate_paid_guarded(
    page,
    *,
    step_id: str,
    allow_paid_credits: bool,
    max_paid_credits: int,
    intended_prompt: str,
    state: dict[str, Any] | None = None,
    persist: Callable[[], None] | None = None,
) -> int:
    """Atomic direct paid click with fail-closed pre-dispatch arm.

    After final cost validation and exact prompt readback, persist
    submission_unknown + non-retryable *before* button.click. If click then
    raises, state already requires reconciliation. On confirmed return, mark
    generating (dispatch_attempted stays True, retryable stays False).
    Never logs prompt body.
    """
    button = find_generate_button(page)
    if button is None:
        log_event("paid_guard_abort", err="Generate button missing", step_id=step_id)
        raise RuntimeError("Generate button missing")
    text = (button.inner_text() or "").strip()
    tokens = generate_button_numeric_tokens(button)
    cost = direct_paid_generate_cost(text, tokens)
    allowed = (
        cost is not None
        and cost > 0
        and paid_credit_spend_allowed(
            generate_cost=cost,
            allow_paid_credits=allow_paid_credits,
            max_paid_credits=max_paid_credits,
        )
    )
    log_event(
        "paid_credit_guard",
        step_id=step_id,
        generate_cost=cost,
        allow_paid_credits=allow_paid_credits,
        max_paid_credits=max_paid_credits,
        allowed=allowed,
        numeric_tokens_read=len(tokens) if tokens is not None else None,
    )
    if not allowed:
        raise RuntimeError(
            "paid credit spend blocked — require readable positive cost, "
            f"--allow-paid-credits and --max-paid-credits >= cost "
            f"(cost={cost}, max={max_paid_credits})"
        )
    # Re-read the same button (atomic cost) before arming dispatch
    check_text = (button.inner_text() or "").strip()
    check_tokens = generate_button_numeric_tokens(button)
    check_cost = direct_paid_generate_cost(check_text, check_tokens)
    if check_cost is None or check_cost <= 0 or check_cost != cost:
        raise RuntimeError(
            f"credit price unreadable/changed before click: {cost} -> {check_cost}"
        )
    if not paid_credit_spend_allowed(
        generate_cost=check_cost,
        allow_paid_credits=allow_paid_credits,
        max_paid_credits=max_paid_credits,
    ):
        raise RuntimeError("paid credit spend blocked on re-read")

    # Exact editor equality after params/cost, immediately before click
    require_prompt_exact(page, intended_prompt)

    # Persist non-retryable submission_unknown BEFORE click (not after return)
    if state is not None:
        mark_submission_unknown(
            state,
            step_id,
            note="paid_click_armed — reconcile if interrupted",
            status="generating",
        )
        # keep finished_at clear while still live
        entry = state.get(step_id) or {}
        if isinstance(entry, dict):
            entry["finished_at"] = None
        if persist is not None:
            persist()

    button.click(timeout=5000)

    # Confirmed return from click — transition to generating (dispatch known)
    if state is not None:
        mark_generating(state, step_id)
        entry = state.setdefault(step_id, {})
        if isinstance(entry, dict):
            entry["dispatch_attempted"] = True
            entry["retryable"] = False
            entry["submission_unknown"] = False
            entry["note"] = "paid click returned — polling"
        if persist is not None:
            persist()
    return int(check_cost)


def tag_duration_popup(page) -> None:
    found = page.evaluate(
        r"""() => {
            document.querySelectorAll('[data-dsc="duration-popup"]').forEach(e =>
                e.removeAttribute('data-dsc'));
            const visible = e => !!(e.offsetWidth || e.offsetHeight);
            const controls = '[aria-label="Decrement"], [aria-label="Increment"], '
                + '[role="slider"], input[type="range"]';
            const candidates = [...document.querySelectorAll(
                '[role="dialog"], [role="menu"], '
                + '[data-radix-popper-content-wrapper], [data-state="open"], '
                + '[class*="popover" i], [class*="popup" i]'
            )].filter(e => visible(e)
                && /\d+\s*s/i.test(e.innerText || '')
                && e.querySelector(controls));
            candidates.sort((a, b) =>
                (a.innerText || '').length - (b.innerText || '').length);
            if (!candidates[0]) return false;
            candidates[0].setAttribute('data-dsc', 'duration-popup');
            return true;
        }"""
    )
    if not found:
        log_event("duration_popup_missing", err="duration popup not found")
        raise RuntimeError("duration popup not found")


def set_duration_seconds(page, dur: int) -> None:
    """Drive CS duration slider/stepper to `dur` seconds (field-verified popup)."""
    tag_duration_popup(page)
    popup = page.locator('[data-dsc="duration-popup"]').first
    target = f"{dur}s"
    try:
        popup.get_by_text(target, exact=True).first.click(timeout=1500)
        return
    except Exception:  # noqa: BLE001
        # A labeled duration option is optional; the stepper/slider is the fallback.
        pass
    # Stepper / slider between Decrement and Increment inside open popup
    for _ in range(40):
        try:
            cur = popup.evaluate(
                r"""root => {
                    const dec = root.querySelector('[aria-label="Decrement"]');
                    const inc = root.querySelector('[aria-label="Increment"]');
                    if (dec && inc) {
                        let n = dec.nextElementSibling;
                        while (n && n !== inc) {
                            const t = (n.innerText || '').trim();
                            const m = t.match(/(\d+)\s*s/i);
                            if (m) return parseInt(m[1], 10);
                            n = n.nextElementSibling;
                        }
                    }
                    const slider = root.querySelector('[role="slider"], input[type="range"]');
                    if (slider) {
                        const v = slider.getAttribute('aria-valuenow') || slider.value;
                        return parseInt(v, 10) || null;
                    }
                    const body = root.innerText || '';
                    const m = body.match(/(\d+)\s*s/);
                    return m ? parseInt(m[1], 10) : null;
                }""",
            )
            if cur is not None and int(cur) == int(dur):
                return
            slider = popup.locator('[role="slider"], input[type="range"]').first
            if slider.count():
                slider.focus()
                slider.press("Home")
                time.sleep(0.15)
                for _ in range(40):
                    current = slider.get_attribute("aria-valuenow")
                    if current is None or int(current) == int(dur):
                        break
                    slider.focus()
                    slider.press("ArrowRight" if int(current) < int(dur) else "ArrowLeft")
                    time.sleep(0.1)
            elif cur is not None and int(cur) > int(dur):
                popup.locator('[aria-label="Decrement"]').first.click(timeout=1500)
            else:
                popup.locator('[aria-label="Increment"]').first.click(timeout=1500)
            time.sleep(0.15)
        except Exception as e:  # noqa: BLE001
            log_event("duration_step_failed", err=str(e), target=dur)
            break
    # final verify left to params_mismatches readback


def read_quantity_between_steppers(page) -> str:
    """Read the N/4 quantity control, never the 1x1 variations preset."""
    try:
        val = page.evaluate(
            r"""() => {
                const bar = document.querySelector('[data-dsc="bar"]') || document;
                const roots = [...bar.querySelectorAll('div[tabindex]')];
                for (const root of roots) {
                    const text = (root.innerText || '').trim();
                    const m = text.match(/^(\d+)\s*[\/]\s*(\d+)$/);
                    if (m && root.querySelectorAll('button').length >= 2) {
                        return m[1] + '/' + m[2];
                    }
                }
                return '';
            }"""
        )
        return pick_quantity_label([str(val or "")]) or str(val or "")
    except Exception as e:  # noqa: BLE001
        log_event("quantity_read_failed", err=str(e))
        return ""


def click_quantity_stepper(page, direction: str) -> None:
    """Click quantity decrement/increment; CS exposes no aria labels here."""
    if direction not in {"decrement", "increment"}:
        raise ValueError(f"invalid quantity direction: {direction}")
    button_index = 0 if direction == "decrement" else 1
    found = page.evaluate(
        r"""() => {
            const bar = document.querySelector('[data-dsc="bar"]');
            if (!bar) return false;
            bar.querySelectorAll('[data-dsc="quantity-stepper"]').forEach(e =>
                e.removeAttribute('data-dsc'));
            for (const root of bar.querySelectorAll('div[tabindex]')) {
                const text = (root.innerText || '').trim();
                if (/^\d+\s*\/\s*\d+$/.test(text)
                    && root.querySelectorAll('button').length >= 2) {
                    root.setAttribute('data-dsc', 'quantity-stepper');
                    return true;
                }
            }
            return false;
        }"""
    )
    if not found:
        raise RuntimeError("quantity stepper not found")
    page.locator('[data-dsc="quantity-stepper"] button').nth(button_index).click(
        timeout=1500
    )


def set_image_params(page, params: dict[str, Any]) -> dict[str, str]:
    tag_bar(page)
    # Image bar: must select Nano Banana Pro and hard-fail otherwise
    try:
        page.locator('[data-dsc="bar"] button').filter(
            has_text=re.compile(r"Banana|Cinematic|Model|Preset", re.I)
        ).first.click(timeout=3000)
        click_visible_exact(page, "Nano Banana Pro", timeout=3000)
        time.sleep(0.5)
    except Exception as e:  # noqa: BLE001
        log_event("image_model_pick_failed", err=str(e))
        raise RuntimeError("could not select Nano Banana Pro") from e
    page.keyboard.press("Escape")

    readback: dict[str, str] = {}
    if params.get("aspect_ratio"):
        try:
            page.locator('[data-dsc="bar"] button').filter(
                has_text=re.compile(r"\d+:\d+|Auto")
            ).first.click(timeout=2000)
            click_visible_exact(page, str(params["aspect_ratio"]), timeout=2000)
        except Exception as e:  # noqa: BLE001
            log_event("image_aspect_failed", err=str(e))
        page.keyboard.press("Escape")

    if params.get("resolution"):
        res_ui = normalize_resolution(params["resolution"])
        try:
            page.locator('[data-dsc="bar"] button').filter(
                has_text=re.compile(r"\dK", re.I)
            ).first.click(timeout=2000)
            click_visible_exact(page, res_ui, timeout=2000)
        except Exception as e:  # noqa: BLE001
            log_event("image_resolution_failed", err=str(e))
        page.keyboard.press("Escape")

    # quantity stepper (1/4) — only between Decrement/Increment (not 1x1 variations)
    qty = params.get("quantity")
    if qty:
        target = normalize_quantity(qty)
        try:
            for _ in range(8):
                tag_bar(page)
                cur = read_quantity_between_steppers(page)
                if normalize_quantity(cur) == target:
                    break
                try:
                    cur_n = int(str(cur).split("/")[0] or "1")
                    want_n = int(target.split("/")[0])
                    if cur_n > want_n:
                        click_quantity_stepper(page, "decrement")
                    else:
                        click_quantity_stepper(page, "increment")
                    time.sleep(0.3)
                except Exception:  # noqa: BLE001
                    break
        except Exception as e:  # noqa: BLE001
            log_event("image_quantity_failed", err=str(e))

    tag_bar(page)
    try:
        rb = page.evaluate(
            r"""() => {
                const bar = document.querySelector('[data-dsc="bar"]');
                if (!bar) return {};
                const t = bar.innerText || '';
                const res = (t.match(/\b(\d+K)\b/i) || [])[1] || '';
                const ar = (t.match(/\b(\d+:\d+)\b/) || [])[1] || '';
                // model button text: first non-aspect line-ish
                const modelBtn = [...bar.querySelectorAll('button')]
                    .map(b => (b.innerText||'').trim())
                    .find(x => /banana|cinematic|seedream|model|camera/i.test(x)) || '';
                return {
                    resolution: res,
                    aspect_ratio: ar,
                    model: modelBtn || t.slice(0, 80),
                };
            }"""
        ) or {}
        readback = {k: str(v or "") for k, v in rb.items()}
        readback["quantity"] = read_quantity_between_steppers(page)
    except Exception as e:  # noqa: BLE001
        log_event("image_readback_failed", err=str(e))
        readback = {"quantity": read_quantity_between_steppers(page)}
    return {k: str(v or "") for k, v in readback.items()}


def find_asset_picker(page):
    for selector in ('[data-assets-picker]:visible', '[role="dialog"]:visible'):
        picker = page.locator(selector).first
        try:
            if picker.count() and picker.is_visible():
                return picker
        except Exception as e:  # noqa: BLE001
            log_event("asset_picker_read_failed", err=str(e))
    return None


def open_asset_panel(page):
    picker = find_asset_picker(page)
    if picker is not None:
        return picker
    tag_bar(page)
    buttons = bar_buttons(page)
    if buttons.count() <= BAR_I_ASSET:
        log_event("asset_picker_open_failed", err="asset selector unavailable")
        raise RuntimeError("asset selector unavailable")
    buttons.nth(BAR_I_ASSET).click(timeout=3000)
    deadline = time.time() + 8
    while time.time() < deadline:
        picker = find_asset_picker(page)
        if picker is not None:
            return picker
        time.sleep(0.25)
    log_event("asset_picker_open_failed", err="asset picker did not open")
    raise RuntimeError("asset picker did not open")


def tag_eligibility_card(page, name: str) -> bool:
    return bool(
        page.evaluate(
            """(name) => {
                const d = document.querySelector('[data-assets-picker]')
                    || document.querySelector('[role="dialog"]');
                if (!d) return false;
                d.querySelectorAll('[data-dsc="elig-card"]').forEach(e =>
                    e.removeAttribute('data-dsc'));
                const labels = [...d.querySelectorAll('*')].filter(e =>
                    (e.getAttribute('aria-label') || '').trim() === name
                    || (e.innerText || '').trim() === name
                );
                for (const label of labels) {
                    let card = label;
                    while (card && card !== d) {
                        const hasCheck = [...card.querySelectorAll('button')].some(b =>
                            /check eligibility/i.test(
                                (b.innerText || b.getAttribute('aria-label') || '').trim()
                            )
                        );
                        if (hasCheck) {
                            card.setAttribute('data-dsc', 'elig-card');
                            return true;
                        }
                        card = card.parentElement;
                    }
                }
                return false;
            }""",
            name,
        )
    )


def close_asset_panel(page) -> None:
    try:
        page.keyboard.press("Escape")
        time.sleep(0.4)
    except Exception:  # noqa: BLE001
        pass


def list_prompt_attachment_labels(page) -> list[str]:
    """Read applied references; CS renders them as opaque Image-N items."""
    tag_bar(page)
    try:
        labels = page.evaluate(
            """() => {
                const visible = e => {
                    if (typeof e.checkVisibility === 'function' && !e.checkVisibility({
                        checkOpacity: true,
                        checkVisibilityCSS: true,
                    })) {
                        return false;
                    }
                    const r = e.getBoundingClientRect();
                    const style = getComputedStyle(e);
                    return !!(
                        r.width && r.height
                        && style.display !== 'none'
                        && style.visibility !== 'hidden'
                        && style.opacity !== '0'
                    );
                };
                const items = [...document.querySelectorAll('[data-reorder-item] img[alt]')]
                    .filter(visible)
                    .map(e => (e.getAttribute('alt') || '').trim())
                    .filter(x => /^Image \\d+$/i.test(x));
                if (items.length) return items;
                const bar = document.querySelector('[data-dsc="bar"]');
                if (!bar) return [];
                const nodes = [...bar.querySelectorAll(
                    '[contenteditable="false"], [class*="chip" i], [class*="tag" i], [class*="attach" i], img[alt]'
                )].filter(visible);
                return nodes.map(e => {
                    const alt = e.getAttribute && e.getAttribute('alt');
                    const t = (e.innerText || alt || '').trim().replace(/\\s+/g, ' ');
                    return t.slice(0, 80);
                }).filter(Boolean);
            }"""
        )
        return list(labels or [])
    except Exception as e:  # noqa: BLE001
        log_event("attach_chip_read_failed", err=str(e))
        return []


def upload_local_attachment(page, local_path: str, *, project_root: Path | None) -> str:
    """Upload a local file via the asset panel Uploads section. Returns UI name.

    Probe hook name: probe_upload_local
    """
    log_event("probe_upload_local", path=local_path)
    path = Path(local_path)
    if project_root and not path.is_file():
        cand = project_root / local_path
        if cand.is_file():
            path = cand
    if not path.is_file():
        raise RuntimeError(f"local attachment missing on disk: {local_path}")

    picker = open_asset_panel(page)
    try:
        picker.get_by_text("Uploads", exact=True).first.click(timeout=4000)
        time.sleep(0.8)
    except Exception as e:  # noqa: BLE001
        log_event("uploads_tab_failed", err=str(e))
    def select_labels() -> list[str]:
        try:
            return list(
                page.evaluate(
                    """() => {
                        const d = document.querySelector('[data-assets-picker]')
                            || document.querySelector('[role=\"dialog\"]');
                        if (!d) return [];
                        return [...d.querySelectorAll('button[aria-label^=\"Select \"]')]
                            .filter(e => !!(e.offsetWidth || e.offsetHeight))
                            .map(e => e.getAttribute('aria-label') || '')
                            .filter(Boolean);
                    }"""
                )
                or []
            )
        except Exception as e:  # noqa: BLE001
            log_event("upload_cards_read_failed", err=str(e))
            return []

    # Upload cards have no filename text; they expose only a fresh Select UUID.
    before = select_labels()
    # Prefer the image input inside the picker; it is hidden by design.
    try:
        inp = picker.locator('input[type="file"]').first
        if not inp.count():
            inp = page.locator('input[type="file"][accept*="image" i]').first
        if not inp.count():
            raise RuntimeError("asset upload input not found")
        inp.set_input_files(str(path.resolve()))
    except Exception as e:  # noqa: BLE001
        log_event("upload_input_failed", err=str(e))
        raise RuntimeError(f"upload failed for {local_path}: {e}") from e

    fresh: list[str] = []
    deadline = time.time() + 15
    while time.time() < deadline:
        fresh = select_card_delta(before, select_labels())
        if fresh:
            break
        time.sleep(0.5)
    if not fresh:
        close_asset_panel(page)
        log_event("upload_card_missing", err="no new Select card after upload")
        raise RuntimeError(f"uploaded but no selectable card appeared: {local_path}")

    try:
        picker.get_by_role("button", name=fresh[0], exact=True).first.click(timeout=5000)
        time.sleep(1)
    except Exception as e:  # noqa: BLE001
        close_asset_panel(page)
        log_event("upload_card_select_failed", err=str(e))
        raise RuntimeError(f"uploaded but could not select card: {local_path}") from e
    close_asset_panel(page)
    log_event("upload_attached", name=path.name, before_n=len(before), fresh_n=len(fresh))
    return path.name


def attach_by_asset_name(page, asset_name: str) -> bool:
    """Attach via Image Generations by exact asset_name_in_ui; verify chip."""
    picker = open_asset_panel(page)
    try:
        # In the live CS picker, project-generated masters are listed directly
        # under Image Generations; there is no Projects tab in Video mode.
        picker.get_by_text("Image Generations", exact=True).first.click(timeout=3000)
        time.sleep(1)
    except Exception as e:  # noqa: BLE001
        log_event("image_generations_section_failed", err=str(e))
    before = list_prompt_attachment_labels(page)
    try:
        # Project cards expose only button[aria-label="Select <uuid>"]; retain
        # the text fallback for older state files with a readable card name.
        card = picker.get_by_role("button", name=asset_name, exact=True).first
        if not card.count():
            card = picker.get_by_text(asset_name, exact=True).first
        card.click(timeout=4000)
        time.sleep(1.2)
        log_event("attach_clicked", asset_name=asset_name)
    except Exception as e:  # noqa: BLE001
        log_event("attach_failed", err=str(e), asset_name=asset_name)
        close_asset_panel(page)
        return False
    close_asset_panel(page)
    after = list_prompt_attachment_labels(page)
    deadline = time.time() + 5
    while len(after) <= len(before) and time.time() < deadline:
        time.sleep(0.25)
        after = list_prompt_attachment_labels(page)
    # chip validation: new label appeared OR exact name visible in bar labels
    ok = (
        asset_name in after
        or any(asset_name in x for x in after)
        or len(after) > len(before)
    )
    if not ok:
        log_event(
            "attach_chip_missing",
            err="no chip/label after attach",
            asset_name=asset_name,
            before_n=len(before),
            after_n=len(after),
        )
        return False
    return True


def clear_attachment_chips(page) -> None:
    """Remove stale chips from a previous board/retry/probe before attaching."""
    tag_bar(page)
    removed_n = 0
    try:
        # CS reference thumbnails live outside [data-dsc="bar"] as reorder items.
        for _ in range(32):
            removed = page.evaluate(
                """() => {
                    const bar = document.querySelector('[data-dsc="bar"]');
                    const visible = b => {
                        if (typeof b.checkVisibility === 'function' && !b.checkVisibility({
                            checkVisibilityCSS: true,
                        })) {
                            return false;
                        }
                        const r = b.getBoundingClientRect();
                        const style = getComputedStyle(b);
                        return !!(
                            r.width && r.height
                            && style.display !== 'none'
                            && style.visibility !== 'hidden'
                        );
                    };
                    const barBtns = bar ? [...bar.querySelectorAll('button')].filter(b => {
                        const a = (b.getAttribute('aria-label') || '').toLowerCase();
                        const t = (b.innerText || '').trim();
                        return /close|remove|clear|detach/.test(a) || t === '×' || t === 'x';
                    }) : [];
                    const mentionBtns = bar
                        ? [...bar.querySelectorAll('[data-lexical-decorator="true"] button')]
                        : [];
                    const refBtns = [...document.querySelectorAll(
                        '[data-reorder-item] button[draggable="false"]'
                    )];
                    const btns = [...new Set([...barBtns, ...mentionBtns, ...refBtns])].filter(visible);
                    if (btns[0]) { btns[0].click(); return 1; }
                    return 0;
                }"""
            )
            if not removed:
                break
            removed_n += 1
            time.sleep(0.25)
        log_event("chips_cleared", removed_n=removed_n)
    except Exception as e:  # noqa: BLE001
        log_event("chips_clear_failed", err=str(e))


def apply_attachments_in_order(
    page,
    refs: list[dict[str, str]],
    *,
    project_root: Path | None = None,
) -> list[str]:
    """Clear stale refs, attach each ref in order, and verify the complete strip."""
    clear_attachment_chips(page)
    baseline = list_prompt_attachment_labels(page)
    if baseline:
        log_event(
            "stale_attachment_refs",
            err="reference strip not empty after clear",
            observed=baseline[:20],
        )
        raise RuntimeError("could not clear stale prompt attachments")
    applied: list[str] = []
    for ref in refs:
        if ref.get("source") == "ui":
            name = ref["name"]
            if not attach_by_asset_name(page, name):
                raise RuntimeError(f"attachment not applied: {name}")
            applied.append(name)
        elif ref.get("source") == "local":
            name = upload_local_attachment(
                page, ref["path"], project_root=project_root
            )
            applied.append(name)
        elif ref.get("source") == "url":
            temp_path = download_http_attachment(ref["url"])
            try:
                name = upload_local_attachment(
                    page, str(temp_path), project_root=project_root
                )
                applied.append(name)
            finally:
                try:
                    temp_path.unlink()
                except OSError as e:
                    log_event("remote_attachment_temp_cleanup_failed", err=str(e))
        else:
            raise RuntimeError(f"unknown attachment ref: {ref}")
    labels = list_prompt_attachment_labels(page)
    if not observed_chip_order_ok(applied, labels):
        log_event(
            "attach_order_failed",
            err="observed chip order unproven or mismatched",
            requested=applied,
            observed=labels[:20],
        )
        raise RuntimeError(
            f"attachment order unproven/mismatched: requested={applied} observed={labels[:20]}"
        )
    log_event("attachments_applied", names=applied, observed=labels[:20])
    return applied


def click_generate(page) -> None:
    tag_bar(page)
    button = find_generate_button(page)
    text = (
        (button.inner_text() or "").strip()
        if button is not None
        else bar_generate_text(page)
    )
    tokens = generate_button_numeric_tokens(button)
    if not cost_guard_ok(text, numeric_tokens=tokens):
        log_event("cost_guard_abort", err="cost guard before click", phase="click_generate")
        raise RuntimeError("cost guard before click")
    if button is None:
        log_event("generate_button_missing", err="visible Generate button not found")
        raise RuntimeError("visible Generate button not found")
    button.click(timeout=5000)


def snapshot_media(page) -> dict[str, Any]:
    """Media fingerprint for THIS-job polling (srcs + pending job count)."""
    try:
        snap = page.evaluate(
            """() => {
                const vis = el => !!(el.offsetWidth || el.offsetHeight);
                const srcs = [
                    ...[...document.querySelectorAll('video')].filter(vis).map(v => v.currentSrc || v.src || ''),
                    ...[...document.querySelectorAll('img')].filter(vis)
                        .filter(i => (i.naturalWidth||0) > 40)
                        .map(i => i.currentSrc || i.src || ''),
                ].filter(s => s && !s.startsWith('data:'));
                const clean = document.body.cloneNode(true);
                clean.querySelectorAll(
                    '[data-dsc="prompt"], textarea, [contenteditable="true"]'
                ).forEach(e => e.remove());
                const body = (clean.innerText || '').slice(0, 4000).toLowerCase();
                let pending = 0;
                if (/generat(ing|e in progress)|queued|processing/.test(body)) pending = 1;
                return {srcs, pending, body};
            }"""
        )
        return {
            "srcs": list((snap or {}).get("srcs") or []),
            "pending": int((snap or {}).get("pending") or 0),
            "body": str((snap or {}).get("body") or ""),
        }
    except Exception as e:  # noqa: BLE001
        log_event("media_snapshot_failed", err=str(e))
        return {"srcs": [], "pending": 0, "body": ""}


def poll_job_terminal(
    page,
    *,
    baseline: dict[str, Any],
    timeout_s: int = 600,
) -> str:
    """Watch the job created by THIS submission until terminal state."""
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        current = snapshot_media(page)
        result = infer_job_terminal(
            baseline,
            current,
            body_low=str(current.get("body") or ""),
        )
        if result:
            log_event("job_terminal", result=result, new_srcs=len(set(current.get("srcs") or []) - set(baseline.get("srcs") or [])))
            return result
        time.sleep(5)
    log_event("job_poll_timeout", err="timeout waiting for this submission")
    return POLL_TIMEOUT_RESULT


def capture_latest_asset_name_in_ui(page, *, baseline_srcs: set[str]) -> str | None:
    """Read the newest Image Generations card name after a successful image job.

    Probe hook: probe_capture_asset_name
    """
    log_event("probe_capture_asset_name")
    picker = open_asset_panel(page)
    try:
        picker.get_by_text("Image Generations", exact=True).first.click(timeout=4000)
        time.sleep(1.5)
    except Exception as e:  # noqa: BLE001
        log_event("capture_name_tab_failed", err=str(e))
    try:
        info = page.evaluate(
            """(baseline) => {
                const d = document.querySelector('[data-assets-picker]')
                    || document.querySelector('[role="dialog"]');
                if (!d) return null;
                const vis = el => !!(el.offsetWidth || el.offsetHeight);
                const cards = [...d.querySelectorAll('button[aria-label^="Select "]')]
                    .filter(vis)
                    .map(button => {
                        let node = button;
                        let image = button.querySelector('img');
                        for (let i = 0; !image && i < 8 && node && node !== d; i++) {
                            node = node.parentElement;
                            image = node && node.querySelector('img');
                        }
                        return {
                            src: image ? (image.currentSrc || image.src || '') : '',
                            label: (button.getAttribute('aria-label') || '').trim(),
                        };
                    })
                    .filter(c => c.src && !c.src.startsWith('data:'));
                const fresh = cards.filter(c => !baseline.includes(c.src));
                const pick = fresh[0];
                return pick ? pick.label : null;
            }""",
            list(baseline_srcs),
        )
        close_asset_panel(page)
        name = (info or "").strip() or None
        log_event("asset_name_captured", name=name)
        return name
    except Exception as e:  # noqa: BLE001
        log_event("capture_name_failed", err=str(e))
        close_asset_panel(page)
        return None


def download_output_file(
    page,
    dest: Path,
    *,
    media_kind: str,
    project_slug: str | None,
    project_name: str | None = None,
    baseline_srcs: set[str],
    job_srcs: set[str] | list[str] | None = None,
) -> Path:
    """Download the file produced by THIS job to dest. Fails if file not written.

    Field-verified approach (spike): /asset/all → project folder → card →
    hover/lightbox download or direct <video>/<img> src.
    Probe hook: probe_download
    """
    log_event(
        "probe_download",
        media_kind=media_kind,
        dest=str(dest),
        project_slug=project_slug,
        project_name=project_name,
        job_media_count=len(job_srcs or []),
    )
    if download_folder_required(project_slug) and not project_name:
        raise RuntimeError("project_name required for /asset/all folder selection")
    if job_srcs is not None and not job_srcs:
        raise RuntimeError("no media src recorded for this completed job")
    dest.parent.mkdir(parents=True, exist_ok=True)
    page.goto("https://higgsfield.ai/asset/all", wait_until="domcontentloaded", timeout=60000)
    time.sleep(5)
    # Project folder selection is mandatory — never scan the global mixed library
    folder_selected = False
    try:
        page.get_by_text(str(project_name), exact=True).first.click(timeout=5000)
        time.sleep(2)
        folder_selected = True
    except Exception as e:  # noqa: BLE001
        log_event(
            "asset_folder_click_failed",
            err=str(e),
            project_name=project_name,
        )
        folder_selected = False
    if not folder_selection_ok(selected=folder_selected):
        raise RuntimeError(
            "project folder selection mandatory on /asset/all"
        )

    # Tag newest media card of the REQUESTED kind, not in baseline (mixed folders)
    want_tag = "video" if media_kind == "video" else "img"
    try:
        items = page.evaluate(
            """() => {
                const vis = el => !!(el.offsetWidth || el.offsetHeight);
                const out = [];
                for (const v of document.querySelectorAll('video')) {
                    if (!vis(v)) continue;
                    const s = v.currentSrc || v.src || '';
                    if (s && !s.startsWith('data:')) out.push({src: s, tag: 'video'});
                }
                for (const i of document.querySelectorAll('img')) {
                    if (!vis(i) || (i.naturalWidth||0) < 40) continue;
                    const s = i.currentSrc || i.src || '';
                    if (s && !s.startsWith('data:')) out.push({src: s, tag: 'img'});
                }
                return out;
            }"""
        ) or []
        pick = pick_media_candidate(
            items,
            media_kind=media_kind,
            baseline_srcs=baseline_srcs,
            job_srcs=job_srcs,
        )
        if not pick:
            raise RuntimeError(
                f"no fresh {media_kind} media vs baseline on /asset/all"
            )
        page.evaluate(
            """(src) => {
                document.querySelectorAll('[data-dsc="dlcard"]').forEach(e => e.removeAttribute('data-dsc'));
                const vis = el => !!(el.offsetWidth || el.offsetHeight);
                const all = [...document.querySelectorAll('video, img')].filter(vis);
                const m = all.find(el => (el.currentSrc || el.src) === src);
                if (m) (m.closest('[class]') || m).setAttribute('data-dsc', 'dlcard');
                return !!m;
            }""",
            pick["src"],
        )
        log_event("dlcard_picked", media_kind=media_kind, tag=want_tag)
    except Exception as e:  # noqa: BLE001
        log_event("dlcard_tag_failed", err=str(e), media_kind=media_kind)
        raise RuntimeError(f"download pick failed: {e}") from e

    # Try direct src download first
    try:
        src = page.evaluate(
            """() => {
                const c = document.querySelector('[data-dsc="dlcard"]');
                if (!c) return null;
                const m = c.querySelector('video, img') || (c.matches('video,img') ? c : null);
                return m ? (m.currentSrc || m.src || null) : null;
            }"""
        )
        if src and src.startswith("http"):
            # page.request may need auth cookies from context
            # Use evaluate fetch as blob fallback via Playwright download
            try:
                with page.expect_download(timeout=15000) as dl_info:
                    page.evaluate(
                        """(url) => {
                            const a = document.createElement('a');
                            a.href = url;
                            a.download = '';
                            a.click();
                        }""",
                        src,
                    )
                download = dl_info.value
                download.save_as(str(dest))
                if dest.is_file() and dest.stat().st_size > 0:
                    log_event("download_ok", path=str(dest), bytes=dest.stat().st_size)
                    return dest
            except Exception as e:  # noqa: BLE001
                log_event("download_src_failed", err=str(e))
    except Exception as e:  # noqa: BLE001
        log_event("download_src_read_failed", err=str(e))

    # Hover card → Download button / lightbox
    try:
        card = page.locator('[data-dsc="dlcard"]').first
        card.hover(timeout=3000)
        time.sleep(0.5)
        card.click(timeout=3000)
        time.sleep(1.5)
        with page.expect_download(timeout=20000) as dl_info:
            page.get_by_text(re.compile(r"download", re.I)).first.click(timeout=5000)
        download = dl_info.value
        download.save_as(str(dest))
        if dest.is_file() and dest.stat().st_size > 0:
            log_event("download_ok", path=str(dest), bytes=dest.stat().st_size)
            return dest
    except Exception as e:  # noqa: BLE001
        log_event("download_ui_failed", err=str(e))

    raise RuntimeError(f"download failed — no file at {dest}")


def screenshot_failure(page, out_dir: Path, step_id: str) -> None:
    shots = out_dir / "shots"
    shots.mkdir(parents=True, exist_ok=True)
    path = shots / f"{step_id}-fail.png"
    try:
        page.screenshot(path=str(path))
        log_event("screenshot", step_id=step_id, path=str(path))
    except Exception as e:  # noqa: BLE001
        log_event("screenshot_failed", err=str(e), step_id=step_id)


# ---------------------------------------------------------------------------
# step executors
# ---------------------------------------------------------------------------


def master_ui_names_from_state(
    state: dict[str, Any], runbook: dict[str, Any]
) -> list[str]:
    names: list[str] = []
    for s in runbook.get("steps") or []:
        if not isinstance(s, dict) or s.get("kind") != "master":
            continue
        entry = state.get(s["id"]) or {}
        if isinstance(entry, dict) and entry.get("asset_name_in_ui"):
            names.append(str(entry["asset_name_in_ui"]))
    return names


def execute_project(
    page,
    step: dict[str, Any],
    state: dict[str, Any],
    *,
    out_dir: Path,
    probe: bool,
) -> None:
    sid = step["id"]
    name = str((step.get("params") or {}).get("name") or "project")
    log_event("step_start", step_id=sid, kind="project", probe=probe)
    # project create has no Generate — do not mark generating early
    try:
        # Enter CS via top menu text, not bare /generate (banner-safe)
        try:
            page.get_by_text("Cinema Studio", exact=True).first.click(timeout=5000)
        except Exception:  # noqa: BLE001
            page.goto(HIGGSFIELD_CS, wait_until="domcontentloaded", timeout=60000)
        time.sleep(3)
        dismiss_promo(page)
        def open_named_project() -> str | None:
            matches = page.get_by_text(name, exact=True)
            for i in range(matches.count()):
                candidate = matches.nth(i)
                if not candidate.is_visible():
                    continue
                try:
                    candidate.click(timeout=5000)
                    time.sleep(4)
                except Exception as e:  # noqa: BLE001
                    log_event("project_open_failed", err=str(e), step_id=sid)
                    continue
                if is_valid_project_url(page.url):
                    return page.url
            return None

        # A prior interrupted probe may have created the project before routing failed.
        url = open_named_project() or ""
        if not url:
            page.get_by_text("Create new project", exact=False).first.click(timeout=5000)
            time.sleep(1)
            page.locator('input[placeholder*="project" i], input').first.fill(str(name))
            page.get_by_text("Create", exact=True).first.click(timeout=5000)
            time.sleep(4)
            url = page.url
        if not is_valid_project_url(url):
            log_event("project_route_fallback", step_id=sid)
            page.goto(HIGGSFIELD_CS, wait_until="domcontentloaded", timeout=60000)
            time.sleep(2)
            url = open_named_project() or page.url
        if not is_valid_project_url(url):
            raise RuntimeError(
                "project URL not valid after open/create "
                f"(got {redact_project_url(url)!r}) — need /generate/@user/slug"
            )
        slug = url.rstrip("/").split("/")[-1]
        state["project_name"] = name
        state["project_url"] = url
        state["project_slug"] = slug
        mark_terminal(
            state,
            sid,
            status="done",
            note="project ready",
            extra={
                "project_name": name,
                "project_url": url,
                "project_slug": slug,
            },
        )
        log_event(
            "step_done",
            step_id=sid,
            project_url=redact_project_url(url),
            project_slug=slug,
        )
    except Exception as e:  # noqa: BLE001
        log_event("step_failed", err=str(e), step_id=sid)
        screenshot_failure(page, out_dir, sid)
        mark_terminal(state, sid, status="failed", note=str(e)[:300])
    save_state(out_dir / "state.json", state)


def execute_asset(
    page,
    step: dict[str, Any],
    state: dict[str, Any],
    runbook: dict[str, Any],
    *,
    out_dir: Path,
    probe: bool,
    project_root: Path | None = None,
) -> None:
    sid = step["id"]
    kind = step.get("kind")
    job_confirmed = False
    log_event("step_start", step_id=sid, kind=kind, probe=probe)
    try:
        project_url = state.get("project_url") or (
            (state.get("project_create") or {}).get("project_url")
        )
        if project_url:
            page.goto(str(project_url), wait_until="domcontentloaded", timeout=60000)
            wait_for_generator_bar(page)
        dismiss_promo(page)
        switch_mode(page, "Image")
        tag_bar(page)
        fill_prompt(page, str(step.get("prompt") or ""))
        refs = resolve_attachments(step, state, runbook)
        apply_attachments_in_order(page, refs, project_root=project_root)
        readback = set_image_params(page, step.get("params") or {})
        mismatches = params_mismatches(
            step.get("params") or {}, readback, kind=str(kind or "master")
        )
        if mismatches:
            raise RuntimeError("params mismatch before Generate: " + "; ".join(mismatches))
        if not ensure_unlimited(page):
            raise RuntimeError("Unlimited not confirmed on — aborting before Generate")
        cost_guard_or_abort(page, sid)
        if probe:
            log_event("probe_stop", step_id=sid, phase="before_generate")
            state[sid]["status"] = "pending"
            state[sid]["started_at"] = None
            save_state(out_dir / "state.json", state)
            return
        baseline = snapshot_media(page)
        mark_generating(state, sid)
        save_state(out_dir / "state.json", state)
        click_generate(page)
        record_take(state, sid)
        save_state(out_dir / "state.json", state)
        result = poll_job_terminal(page, baseline=baseline)
        if is_poll_timeout(result):
            raise PollTimeoutStop(sid)
        if result == "nsfw":
            log_event("nsfw_retry", step_id=sid)
            # Full re-apply before every Generate (UI rehydrates)
            fill_prompt(
                page,
                str(step.get("prompt") or "") + "\n" + BENIGN_CONTENT_LOCK,
            )
            refs = resolve_attachments(step, state, runbook)
            apply_attachments_in_order(page, refs, project_root=project_root)
            readback = set_image_params(page, step.get("params") or {})
            mismatches = params_mismatches(
                step.get("params") or {}, readback, kind=str(kind or "master")
            )
            if mismatches:
                raise RuntimeError(
                    "params mismatch on NSFW retry: " + "; ".join(mismatches)
                )
            if not ensure_unlimited(page):
                raise RuntimeError("Unlimited off on NSFW retry")
            cost_guard_or_abort(page, sid)
            baseline = snapshot_media(page)
            mark_generating(state, sid)
            save_state(out_dir / "state.json", state)
            click_generate(page)
            record_take(state, sid)
            save_state(out_dir / "state.json", state)
            result = poll_job_terminal(page, baseline=baseline)
            if is_poll_timeout(result):
                raise PollTimeoutStop(sid)
            if result == "nsfw":
                mark_terminal(
                    state,
                    sid,
                    status="failed",
                    note="NSFW false positive after one benign retry",
                    retryable=True,
                )
                save_state(out_dir / "state.json", state)
                return
        if result != "done":
            mark_terminal(
                state,
                sid,
                status="failed",
                note=f"job terminal={result}",
                retryable=True,
            )
            save_state(out_dir / "state.json", state)
            return
        job_confirmed = True
        job_srcs = set(snapshot_media(page).get("srcs") or []) - set(
            baseline.get("srcs") or []
        )
        save_as = step.get("save_as")
        if not save_as:
            raise RuntimeError("asset step missing save_as")
        # Capture UI name while still on CS project (before /asset/all download)
        ui_name = capture_latest_asset_name_in_ui(
            page, baseline_srcs=set(baseline.get("srcs") or [])
        )
        if not ui_name:
            raise RuntimeError(
                "could not capture asset_name_in_ui from Image Generations card"
            )
        dest = out_dir / save_as
        download_output_file(
            page,
            dest,
            media_kind="image",
            project_slug=state.get("project_slug"),
            project_name=state.get("project_name")
            or (state.get("project_create") or {}).get("project_name"),
            baseline_srcs=set(baseline.get("srcs") or []),
            job_srcs=job_srcs,
        )
        if not dest.is_file() or dest.stat().st_size == 0:
            raise RuntimeError(f"download missing or empty: {save_as}")
        mark_terminal(
            state,
            sid,
            status="done",
            note="generated",
            output_file=save_as,
            extra={"asset_name_in_ui": ui_name},
        )
        log_event("step_done", step_id=sid, save_as=save_as, asset_name_in_ui=ui_name)
    except PollTimeoutStop:
        log_event(
            "poll_timeout_stop",
            err="left generating for human reconcile",
            step_id=sid,
        )
        save_state(out_dir / "state.json", state)
        raise
    except Exception as e:  # noqa: BLE001
        log_event("step_failed", err=str(e), step_id=sid)
        screenshot_failure(page, out_dir, sid)
        mark_terminal(
            state,
            sid,
            status="failed",
            note=str(e)[:300],
            retryable=not job_confirmed,
        )
    save_state(out_dir / "state.json", state)


def execute_check_eligibility(
    page,
    step: dict[str, Any],
    state: dict[str, Any],
    runbook: dict[str, Any],
    *,
    out_dir: Path,
    probe: bool,
) -> None:
    sid = step["id"]
    log_event("step_start", step_id=sid, kind="check_eligibility", probe=probe)
    try:
        required = eligibility_check_plan(master_ui_names_from_state(state, runbook))
        if not required:
            # T2V / asset-free: nothing to check — complete successfully
            mark_terminal(
                state,
                sid,
                status="done",
                note="eligibility skipped — no masters",
            )
            log_event("step_done", step_id=sid, checked=[], empty=True)
            save_state(out_dir / "state.json", state)
            return
        project_url = state.get("project_url")
        if project_url:
            page.goto(str(project_url), wait_until="domcontentloaded", timeout=60000)
            wait_for_generator_bar(page)
        dismiss_promo(page)
        switch_mode(page, "Video")
        picker = open_asset_panel(page)
        try:
            picker.get_by_text("Image Generations", exact=True).first.click(timeout=4000)
            time.sleep(1.5)
        except Exception as e:  # noqa: BLE001
            log_event("elig_tab_failed", err=str(e))
            raise RuntimeError(f"Image Generations tab failed: {e}") from e
        if probe:
            log_event("probe_stop", step_id=sid, phase="eligibility_panel_open", required=required)
            state[sid]["status"] = "pending"
            state[sid]["started_at"] = None
            save_state(out_dir / "state.json", state)
            return
        checked: list[str] = []
        failed: list[str] = []
        for name in required:
            try:
                # Project cards expose only button[aria-label="Select <uuid>"].
                card = picker.get_by_role("button", name=name, exact=True).first
                if not card.count():
                    card = picker.get_by_text(name, exact=True).first
                if not card.count():
                    raise RuntimeError(f"eligibility card missing for {name!r}")
                # The Select button is inside the media tile; the eligibility
                # action is rendered by the card wrapper one level above it.
                media_card = card.locator("xpath=../..")
                check = media_card.get_by_role(
                    "button", name=re.compile(r"^check eligibility$", re.I)
                ).first
                if not check.count():
                    status_txt = (media_card.inner_text() or "").strip()
                    if any(
                        k in status_txt.lower()
                        for k in ("ineligible", "not eligible", "failed", "denied", "rejected")
                    ):
                        raise RuntimeError(
                            f"eligibility result not ok for {name!r}: {status_txt[:80]!r}"
                        )
                    checked.append(name)
                    log_event("elig_cached", name=name)
                    continue
                card.hover(timeout=4000)
                time.sleep(0.4)
                try:
                    check.click(timeout=3000)
                except Exception:
                    # do NOT fall back to first eligibility (wrong card) — fail this name
                    raise RuntimeError(
                        f"Check eligibility control missing for card {name!r}"
                    )
                # Wait for and validate THIS card's actual result
                status_txt = ""
                for _ in range(20):
                    time.sleep(0.5)
                    status_txt = (media_card.inner_text() or "")[:200]
                    if eligibility_card_result_ok(status_txt):
                        break
                    if any(
                        k in status_txt.lower()
                        for k in ("ineligible", "not eligible", "failed", "denied")
                    ):
                        break
                if not eligibility_card_result_ok(status_txt):
                    raise RuntimeError(
                        f"eligibility result not ok for {name!r}: {status_txt[:80]!r}"
                    )
                checked.append(name)
                log_event("elig_checked", name=name)
            except Exception as e:  # noqa: BLE001
                log_event("elig_one_failed", err=str(e), name=name)
                failed.append(name)
        close_asset_panel(page)
        if not eligibility_result_ok(required=required, checked=checked, failed=failed):
            raise RuntimeError(
                f"eligibility incomplete: checked={checked} failed={failed} required={required}"
            )
        mark_terminal(state, sid, status="done", note="eligibility checked (state-only)")
        log_event("step_done", step_id=sid, checked=checked)
    except Exception as e:  # noqa: BLE001
        log_event("step_failed", err=str(e), step_id=sid)
        screenshot_failure(page, out_dir, sid)
        mark_terminal(state, sid, status="failed", note=str(e)[:300])
    save_state(out_dir / "state.json", state)


def execute_board_video(
    page,
    step: dict[str, Any],
    state: dict[str, Any],
    runbook: dict[str, Any],
    *,
    out_dir: Path,
    probe: bool,
    project_root: Path | None = None,
    allow_paid_credits: bool = DEFAULT_ALLOW_PAID_CREDITS,
    max_paid_credits: int = DEFAULT_MAX_PAID_CREDITS,
) -> None:
    sid = step["id"]
    params = step.get("params") or {}
    job_confirmed = False
    dispatch_attempted = False
    direct = is_direct_seedance_step(step)
    intended_prompt = str(step.get("prompt") or "")
    log_event(
        "step_start",
        step_id=sid,
        kind="board_video",
        probe=probe,
        surface=str(step.get("surface") or ""),
        direct_seedance=direct,
        prompt_profile=str(step.get("prompt_profile") or ""),
    )
    try:
        if direct:
            plan = direct_seedance_execution_plan(step)
            log_event(
                "direct_seedance_plan",
                step_id=sid,
                url=plan["url"],
                attachment_source=plan["attachment_source"],
                prompt_enhancer=plan["prompt_enhancer"],
            )
            page.goto(plan["url"], wait_until="domcontentloaded", timeout=60000)
            # Field-verified: dismiss promo immediately after navigation,
            # before any generator interaction.
            dismiss_promo(page)
            wait_for_generator_bar(page)
        else:
            project_url = state.get("project_url")
            if project_url:
                page.goto(
                    str(project_url), wait_until="domcontentloaded", timeout=60000
                )
                wait_for_generator_bar(page)
            dismiss_promo(page)
            switch_mode(page, "Video")
        tag_bar(page)

        def board_refs() -> list[dict[str, str]]:
            refs = resolve_attachments(step, state, runbook)
            if probe and any(ref.get("source") == "unknown" for ref in refs):
                log_event(
                    "probe_unresolved_attachments_skipped",
                    step_id=sid,
                    unknown_n=sum(ref.get("source") == "unknown" for ref in refs),
                )
                return []
            return refs

        if direct:
            # Direct path: Select UUIDs only — never Cinema open_asset_panel path.
            if probe:
                try:
                    uuids = resolve_direct_attachment_uuids(step, state, runbook)
                except ValueError as e:
                    log_event(
                        "probe_unresolved_direct_uuids_skipped",
                        step_id=sid,
                        err=str(e)[:120],
                    )
                    uuids = []
            else:
                uuids = resolve_direct_attachment_uuids(step, state, runbook)
            if uuids:
                apply_direct_attachments_in_order(page, uuids)
        else:
            refs = board_refs()
            apply_attachments_in_order(page, refs, project_root=project_root)

        fill_prompt(page, intended_prompt)
        if direct:
            # Params first; exact prompt re-check happens at paid click boundary
            readback = set_direct_seedance_params(page, params)
            mismatch_kind = "board_video_direct"
        else:
            readback = set_video_params(page, params)
            mismatch_kind = "board_video"
        log_event(
            "params_readback",
            step_id=sid,
            **{k: str(v)[:40] for k, v in readback.items()},
        )
        mismatches = params_mismatches(params, readback, kind=mismatch_kind)
        if mismatches:
            raise RuntimeError(
                "params mismatch before Generate: " + "; ".join(mismatches)
            )

        if not direct:
            if not ensure_unlimited(page):
                raise RuntimeError(
                    "Unlimited not confirmed on — aborting before Generate"
                )
            cost_guard_or_abort(page, sid)
        if probe:
            if direct:
                button = find_generate_button(page)
                text = (
                    (button.inner_text() or "").strip()
                    if button is not None
                    else ""
                )
                tokens = generate_button_numeric_tokens(button)
                cost = direct_paid_generate_cost(text, tokens)
                if (
                    cost is None
                    or cost <= 0
                    or not paid_credit_spend_allowed(
                        generate_cost=cost,
                        allow_paid_credits=allow_paid_credits,
                        max_paid_credits=max_paid_credits,
                    )
                ):
                    log_event(
                        "probe_paid_cost_blocked",
                        step_id=sid,
                        generate_cost=cost,
                    )
                    raise RuntimeError(
                        f"probe: direct paid cost unreadable/unauthorized (cost={cost})"
                    )
                # probe still verifies editor equality without clicking
                require_prompt_exact(page, intended_prompt)
            log_event("probe_stop", step_id=sid, phase="before_generate", readback=readback)
            state[sid]["status"] = "pending"
            state[sid]["started_at"] = None
            save_state(out_dir / "state.json", state)
            return

        baseline = snapshot_media(page)
        if direct:
            # mark_generating happens inside click_generate_paid_guarded after click returns
            def _persist() -> None:
                save_state(out_dir / "state.json", state)

            click_generate_paid_guarded(
                page,
                step_id=sid,
                allow_paid_credits=allow_paid_credits,
                max_paid_credits=max_paid_credits,
                intended_prompt=intended_prompt,
                state=state,
                persist=_persist,
            )
            dispatch_attempted = True
        else:
            mark_generating(state, sid)
            save_state(out_dir / "state.json", state)
            click_generate(page)
        record_take(state, sid)
        save_state(out_dir / "state.json", state)
        result = poll_job_terminal(page, baseline=baseline)
        if is_poll_timeout(result):
            raise PollTimeoutStop(sid)
        if result == "nsfw":
            if direct:
                # Direct paid V6: never auto-resubmit paid after NSFW.
                # Stop for human reconciliation (dispatch may already be spent).
                log_event("direct_nsfw_stop", step_id=sid, err="nsfw — human reconcile")
                mark_terminal(
                    state,
                    sid,
                    status="failed",
                    note="direct NSFW — stop for human reconciliation (no auto-resubmit)",
                    retryable=False,
                )
                save_state(out_dir / "state.json", state)
                return
            log_event("nsfw_retry", step_id=sid)
            # Cinema only: re-apply params + chips before second Generate
            fill_prompt(
                page,
                intended_prompt + "\n" + BENIGN_CONTENT_LOCK,
            )
            refs = board_refs()
            apply_attachments_in_order(page, refs, project_root=project_root)
            readback = set_video_params(page, params)
            mismatches = params_mismatches(params, readback, kind="board_video")
            if mismatches:
                raise RuntimeError(
                    "params mismatch on NSFW retry: " + "; ".join(mismatches)
                )
            if not ensure_unlimited(page):
                raise RuntimeError("Unlimited off on NSFW retry")
            cost_guard_or_abort(page, sid)
            baseline = snapshot_media(page)
            mark_generating(state, sid)
            save_state(out_dir / "state.json", state)
            click_generate(page)
            record_take(state, sid)
            save_state(out_dir / "state.json", state)
            result = poll_job_terminal(page, baseline=baseline)
            if is_poll_timeout(result):
                raise PollTimeoutStop(sid)
            if result == "nsfw":
                mark_terminal(
                    state,
                    sid,
                    status="failed",
                    note="NSFW false positive after one benign retry",
                    retryable=True,
                )
                save_state(out_dir / "state.json", state)
                return
        if result != "done":
            mark_terminal(
                state,
                sid,
                status="failed",
                note=f"job terminal={result}",
                retryable=not dispatch_attempted,
            )
            save_state(out_dir / "state.json", state)
            return
        job_confirmed = True
        job_srcs = set(snapshot_media(page).get("srcs") or []) - set(
            baseline.get("srcs") or []
        )
        save_as = step.get("save_as")
        if not save_as:
            raise RuntimeError("board step missing save_as")
        dest = out_dir / save_as
        download_output_file(
            page,
            dest,
            media_kind="video",
            project_slug=state.get("project_slug"),
            project_name=state.get("project_name")
            or (state.get("project_create") or {}).get("project_name"),
            baseline_srcs=set(baseline.get("srcs") or []),
            job_srcs=job_srcs,
        )
        if not dest.is_file() or dest.stat().st_size == 0:
            raise RuntimeError(f"download missing or empty: {save_as}")
        mark_terminal(
            state,
            sid,
            status="done",
            note="generated",
            output_file=save_as,
        )
        log_event("step_done", step_id=sid, save_as=save_as)
    except PollTimeoutStop:
        log_event(
            "poll_timeout_stop",
            err="left generating for human reconcile",
            step_id=sid,
        )
        save_state(out_dir / "state.json", state)
        raise
    except Exception as e:  # noqa: BLE001
        log_event("step_failed", err=str(e), step_id=sid)
        screenshot_failure(page, out_dir, sid)
        entry = state.get(sid) if isinstance(state.get(sid), dict) else {}
        # Pre-click arm may already have set dispatch_attempted before raise
        if dispatch_attempted or entry.get("dispatch_attempted"):
            mark_submission_unknown(
                state,
                sid,
                note=f"submission_unknown after paid click: {e}",
            )
        else:
            mark_terminal(
                state,
                sid,
                status="failed",
                note=str(e)[:300],
                retryable=not job_confirmed,
            )
    save_state(out_dir / "state.json", state)


def execute_step(
    page,
    step: dict[str, Any],
    state: dict[str, Any],
    runbook: dict[str, Any],
    *,
    out_dir: Path,
    probe: bool,
    project_root: Path | None = None,
    allow_paid_credits: bool = DEFAULT_ALLOW_PAID_CREDITS,
    max_paid_credits: int = DEFAULT_MAX_PAID_CREDITS,
) -> None:
    kind = step.get("kind")
    if kind == "project":
        execute_project(page, step, state, out_dir=out_dir, probe=probe)
    elif kind in ("master", "derived"):
        execute_asset(
            page,
            step,
            state,
            runbook,
            out_dir=out_dir,
            probe=probe,
            project_root=project_root,
        )
    elif kind == "check_eligibility":
        execute_check_eligibility(
            page, step, state, runbook, out_dir=out_dir, probe=probe
        )
    elif kind == "board_video":
        execute_board_video(
            page,
            step,
            state,
            runbook,
            out_dir=out_dir,
            probe=probe,
            project_root=project_root,
            allow_paid_credits=allow_paid_credits,
            max_paid_credits=max_paid_credits,
        )
    else:
        log_event("unknown_kind", step_id=step.get("id"), kind=kind)
        mark_terminal(
            state,
            step["id"],
            status="failed",
            note=f"unknown kind {kind}",
        )
        save_state(out_dir / "state.json", state)


# ---------------------------------------------------------------------------
# main run loop
# ---------------------------------------------------------------------------


def run_driver(
    out_dir: Path,
    *,
    cookies: Path | None = None,
    profile_dir: Path | None = None,
    probe: bool = False,
    headless: bool = False,
    allow_paid_credits: bool = DEFAULT_ALLOW_PAID_CREDITS,
    max_paid_credits: int = DEFAULT_MAX_PAID_CREDITS,
) -> int:
    out_dir = out_dir.resolve()
    runbook_path = out_dir / "runbook.json"
    state_path = out_dir / "state.json"
    if not runbook_path.is_file():
        log_event("missing_runbook", err="runbook.json not found", path=str(runbook_path))
        return 1
    if not state_path.is_file():
        log_event("missing_state", err="state.json not found", path=str(state_path))
        return 1

    try:
        runbook = load_json(runbook_path)
        state = load_json(state_path)
    except (OSError, ValueError, json.JSONDecodeError) as e:
        log_event("load_failed", err=str(e))
        return 1

    log_event(
        "driver_safety",
        allow_paid_credits=bool(allow_paid_credits),
        max_paid_credits=int(max_paid_credits),
        probe=bool(probe),
    )

    steps = [s for s in (runbook.get("steps") or []) if isinstance(s, dict)]
    offenders = surface_gate_offenders(steps)
    if offenders:
        msg = format_surface_gate_message(offenders)
        log_event(
            "surface_gate_failed",
            err=msg,
            offenders=[o["id"] for o in offenders],
        )
        print(msg, file=sys.stderr)
        return 1

    mode_off = mode_gate_offenders(steps)
    if mode_off:
        msg = format_mode_gate_message(mode_off)
        log_event(
            "mode_gate_failed",
            err=msg,
            offenders=[o["id"] for o in mode_off],
        )
        print(msg, file=sys.stderr)
        return 1

    stuck = crash_resume_offenders(state)
    if stuck:
        msg = format_crash_gate_message(stuck)
        log_event("crash_resume_gate", err=msg, stuck=stuck)
        print(msg, file=sys.stderr)
        return 1

    profile = profile_dir or DEFAULT_PROFILE_DIR
    # project yaml root is typically parent of out/ — used for refs/ uploads
    project_root = out_dir.parent if (out_dir.parent / "refs").is_dir() else out_dir
    log_event(
        "driver_start",
        out_dir=str(out_dir),
        probe=probe,
        profile=str(profile),
        steps=len(steps),
    )

    pw = None
    ctx = None
    try:
        pw, ctx = launch_persistent_context(profile_dir=profile, headless=headless)
        page = page_from_context(ctx)
        ensure_session(page, ctx, cookies_path=cookies)

        # Sequential loop — Unlimited = 1 job at a time.
        # attempted: same-run prevention for failed steps; empty on next process start.
        probe_satisfied: set[str] = set()
        attempted: set[str] = set()

        def _status(sid: str) -> str:
            if sid in probe_satisfied:
                return "done"
            return step_status(state, sid)

        def _ready() -> list[dict[str, Any]]:
            if not probe:
                return ready_steps(runbook, state, attempted=attempted)
            out: list[dict[str, Any]] = []
            for s in steps:
                sid = s["id"]
                st = step_status(state, sid)
                if sid in probe_satisfied or sid in attempted:
                    continue
                if st == "failed" and not step_retryable(state, sid):
                    continue
                if st not in ("pending", "failed"):
                    continue
                deps = s.get("depends_on") or []
                if all(_status(d) == "done" for d in deps):
                    out.append(s)
            return out

        while True:
            ready = _ready()
            if not ready:
                still = [
                    s["id"]
                    for s in steps
                    if step_status(state, s["id"]) not in ("done",)
                    and s["id"] not in probe_satisfied
                ]
                if still and not probe:
                    log_event("blocked_or_complete", pending=still)
                break
            step = ready[0]
            attempted.add(step["id"])
            try:
                execute_step(
                    page,
                    step,
                    state,
                    runbook,
                    out_dir=out_dir,
                    probe=probe,
                    project_root=project_root,
                    allow_paid_credits=allow_paid_credits,
                    max_paid_credits=max_paid_credits,
                )
            except PollTimeoutStop as e:
                # Leave step generating; stop run so human reconciles (crash-resume gate)
                log_event(
                    "run_stopped_poll_timeout",
                    err=str(e),
                    step_id=e.step_id,
                )
                save_state(state_path, state)
                return 1
            if probe:
                if step_status(state, step["id"]) == "failed":
                    log_event("probe_step_failed", err="probe step failed", step_id=step["id"])
                    save_state(state_path, state)
                    return 1
                probe_satisfied.add(step["id"])

        save_state(state_path, state)
        code = 0 if probe else final_run_exit_code(runbook, state)
        log_event("driver_complete", probe=probe, exit_code=code)
        return code
    except SystemExit:
        raise
    except PollTimeoutStop as e:
        log_event("run_stopped_poll_timeout", err=str(e), step_id=e.step_id)
        return 1
    except Exception as e:  # noqa: BLE001
        log_event("driver_crash", err=str(e))
        return 1
    finally:
        if ctx is not None:
            try:
                ctx.close()
            except Exception as e:  # noqa: BLE001
                log_event("context_close_failed", err=str(e))
        if pw is not None:
            try:
                pw.stop()
            except Exception as e:  # noqa: BLE001
                log_event("playwright_stop_failed", err=str(e))


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description=(
            "Patchright driver for Seedance shotlist runbooks "
            "(Cinema Studio + Nano Banana Pro Image tab)."
        )
    )
    p.add_argument(
        "out_dir",
        nargs="?",
        default=None,
        help="Output directory containing runbook.json and state.json",
    )
    p.add_argument(
        "--cookies",
        type=Path,
        default=None,
        help="Cookie-Editor JSON to import once (deleted after successful import)",
    )
    p.add_argument(
        "--profile",
        type=Path,
        default=None,
        help=f"Persistent profile dir (default: {DEFAULT_PROFILE_DIR})",
    )
    p.add_argument(
        "--probe",
        action="store_true",
        help="Drive UI up to Generate/download but never click them (zero credits)",
    )
    p.add_argument(
        "--headless",
        action="store_true",
        help="Force headless (not recommended — spike uses headful under Xvfb)",
    )
    p.add_argument(
        "--allow-paid-credits",
        action="store_true",
        default=DEFAULT_ALLOW_PAID_CREDITS,
        help=(
            "Allow paid-credit Generate clicks on direct Seedance "
            f"(default: {DEFAULT_ALLOW_PAID_CREDITS} — no spend)"
        ),
    )
    p.add_argument(
        "--max-paid-credits",
        type=int,
        default=DEFAULT_MAX_PAID_CREDITS,
        help=(
            "Max credits per Generate when --allow-paid-credits is set "
            f"(default: {DEFAULT_MAX_PAID_CREDITS})"
        ),
    )
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    if args.out_dir is None:
        parser.error("out_dir is required (path with runbook.json + state.json)")
    return run_driver(
        Path(args.out_dir),
        cookies=args.cookies,
        profile_dir=args.profile,
        probe=args.probe,
        headless=args.headless,
        allow_paid_credits=bool(args.allow_paid_credits),
        max_paid_credits=int(args.max_paid_credits),
    )


if __name__ == "__main__":
    raise SystemExit(main())
