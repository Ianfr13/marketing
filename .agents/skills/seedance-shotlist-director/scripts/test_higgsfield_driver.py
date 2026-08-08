"""Pure-logic tests for higgsfield_driver (no browser / no patchright)."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))

import higgsfield_driver as d  # noqa: E402


# ---------------------------------------------------------------------------
# Surface gate
# ---------------------------------------------------------------------------


def test_surface_gate_accepts_cinema_studio_and_nano_banana():
    steps = [
        {"id": "project_create", "surface": "cinema-studio", "kind": "project"},
        {"id": "master_char", "surface": "nano-banana-pro", "kind": "master"},
        {"id": "board_1A", "surface": "cinema-studio", "kind": "board_video"},
    ]
    offenders = d.surface_gate_offenders(steps)
    assert offenders == []


def test_surface_gate_rejects_unsupported_surfaces():
    """seedance-2.5+V6 profile allowed; soul and unknown surfaces still fail."""
    steps = [
        {"id": "m1", "surface": "nano-banana-pro", "kind": "master"},
        {
            "id": "b1",
            "surface": "seedance-2.5",
            "kind": "board_video",
            "prompt_profile": "ptbr-talking-head-v6",
        },
        {"id": "m2", "surface": "soul-2.0", "kind": "master"},
        {"id": "x1", "surface": "wavespeed", "kind": "board_video"},
    ]
    offenders = d.surface_gate_offenders(steps)
    assert {o["id"] for o in offenders} == {"m2", "x1"}
    for o in offenders:
        assert o["surface"] in ("soul-2.0", "wavespeed")


# ---------------------------------------------------------------------------
# Crash-resume gate
# ---------------------------------------------------------------------------


def test_crash_resume_gate_clean_when_no_generating():
    state = {
        "board_1A": {"status": "pending"},
        "master_char": {"status": "done"},
    }
    stuck = d.crash_resume_offenders(state)
    assert stuck == []


def test_crash_resume_gate_lists_generating_steps():
    state = {
        "project_url": None,
        "board_1A": {"status": "generating", "started_at": "2026-08-07T12:00:00Z"},
        "master_char": {"status": "done"},
        "board_1B": {"status": "generating"},
    }
    stuck = d.crash_resume_offenders(state)
    assert set(stuck) == {"board_1A", "board_1B"}


# ---------------------------------------------------------------------------
# Cookie conversion
# ---------------------------------------------------------------------------


def test_cookie_conversion_excludes_fingerprint_cookies():
    raw = [
        {
            "name": "__session",
            "value": "SECRET",
            "domain": ".higgsfield.ai",
            "path": "/",
            "httpOnly": True,
            "secure": True,
            "sameSite": "lax",
            "session": True,
        },
        {
            "name": "datadome",
            "value": "dd-secret",
            "domain": ".higgsfield.ai",
            "path": "/",
            "session": True,
        },
        {
            "name": "__cf_bm",
            "value": "cf-secret",
            "domain": ".higgsfield.ai",
            "path": "/",
            "session": True,
        },
        {
            "name": "_cfuvid",
            "value": "cfu-secret",
            "domain": ".higgsfield.ai",
            "path": "/",
            "session": True,
        },
        {
            "name": "other",
            "value": "ok",
            "domain": ".higgsfield.ai",
            "path": "/",
            "httpOnly": False,
            "secure": True,
            "sameSite": "no_restriction",
            "session": False,
            "expirationDate": 2000000000.5,
        },
    ]
    cookies, skipped = d.convert_cookies(raw)
    names = {c["name"] for c in cookies}
    assert names == {"__session", "other"}
    assert set(skipped) == {"datadome", "__cf_bm", "_cfuvid"}
    # values present in converted cookies but never asserted as log payloads
    session = next(c for c in cookies if c["name"] == "__session")
    assert session["sameSite"] == "Lax"
    assert "expires" not in session  # session cookie
    other = next(c for c in cookies if c["name"] == "other")
    assert other["sameSite"] == "None"
    assert other["expires"] == 2000000000.5


# ---------------------------------------------------------------------------
# Cost guard
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "text,ok",
    [
        ("GENERATE", True),
        ("Generate", True),
        ("UNLIMITED\n✦", True),
        ("Use free gens", True),
        ("GENERATE\n", True),
        ("GENERATE 12", False),
        ("12", False),
        ("Generate · 4", False),
        ("", False),  # empty must ABORT
        ("   ", False),
        ("Submit", False),  # unreadable / not Generate
    ],
)
def test_cost_guard_ok_blocks_empty_digits_and_non_generate(text: str, ok: bool):
    assert d.cost_guard_ok(text) is ok


def test_generate_button_has_cost_digits():
    assert d.generate_button_has_cost("GENERATE 12") is True
    assert d.generate_button_has_cost("GENERATE") is False


def test_unlimited_discount_markup_is_free_only_at_zero_current_price():
    tokens = [{"text": "38", "struck": True}, {"text": "0", "struck": False}]
    assert d.cost_guard_ok("UNLIMITED\n38\n0", numeric_tokens=tokens) is True
    assert d.cost_guard_ok(
        "UNLIMITED\n38\n5",
        numeric_tokens=[{"text": "38", "struck": True}, {"text": "5", "struck": False}],
    ) is False
    assert d.cost_guard_ok("UNLIMITED\n38", numeric_tokens=None) is False


# ---------------------------------------------------------------------------
# State transitions
# ---------------------------------------------------------------------------


def _fake_runbook() -> dict:
    return {
        "title": "probe",
        "steps": [
            {
                "id": "project_create",
                "kind": "project",
                "surface": "cinema-studio",
                "depends_on": [],
                "save_as": None,
                "params": {"name": "probe"},
                "prompt": "create",
                "attachments": [],
            },
            {
                "id": "master_char",
                "kind": "master",
                "surface": "nano-banana-pro",
                "depends_on": ["project_create"],
                "save_as": "assets/char.png",
                "params": {"resolution": "2k", "quantity": "1/4", "aspect_ratio": "16:9"},
                "prompt": "face",
                "attachments": [],
            },
            {
                "id": "board_1A",
                "kind": "board_video",
                "surface": "cinema-studio",
                "depends_on": ["master_char"],
                "save_as": "renders/1A.mp4",
                "params": {
                    "duration": 8,
                    "model": "Seedance 2.5",
                    "resolution": "720p",
                    "aspect_ratio": "16:9",
                    "mode": "R2V",
                },
                "prompt": "board",
                "attachments": ["assets/char.png"],
            },
        ],
    }


def test_state_mark_generating_and_terminal(tmp_path: Path):
    rb = _fake_runbook()
    state = d.initial_state_from_runbook(rb)
    assert state["master_char"]["status"] == "pending"
    assert state["master_char"]["takes"] == 0

    d.mark_generating(state, "master_char", started_at="2026-08-07T12:00:00Z")
    assert state["master_char"]["status"] == "generating"
    assert state["master_char"]["started_at"] == "2026-08-07T12:00:00Z"

    d.mark_terminal(
        state,
        "master_char",
        status="done",
        finished_at="2026-08-07T12:01:00Z",
        note="ok",
        output_file="assets/char.png",
        takes_delta=1,
        extra={"asset_name_in_ui": "char face"},
    )
    e = state["master_char"]
    assert e["status"] == "done"
    assert e["finished_at"] == "2026-08-07T12:01:00Z"
    assert e["note"] == "ok"
    assert e["output_file"] == "assets/char.png"
    assert e["takes"] == 1
    assert e["asset_name_in_ui"] == "char face"


def test_state_mark_failed_increments_takes(tmp_path: Path):
    rb = _fake_runbook()
    state = d.initial_state_from_runbook(rb)
    d.mark_generating(state, "board_1A", started_at="2026-08-07T12:00:00Z")
    d.mark_terminal(
        state,
        "board_1A",
        status="failed",
        finished_at="2026-08-07T12:05:00Z",
        note="NSFW",
        takes_delta=1,
    )
    assert state["board_1A"]["status"] == "failed"
    assert state["board_1A"]["takes"] == 1
    assert state["board_1A"]["note"] == "NSFW"


def test_load_and_save_state_roundtrip(tmp_path: Path):
    rb = _fake_runbook()
    state = d.initial_state_from_runbook(rb)
    path = tmp_path / "state.json"
    d.save_state(path, state)
    loaded = d.load_json(path)
    assert loaded["master_char"]["status"] == "pending"
    assert loaded["project_url"] is None


def test_steps_ready_to_run_respects_depends_and_done():
    rb = _fake_runbook()
    state = d.initial_state_from_runbook(rb)
    ready = d.ready_steps(rb, state)
    assert [s["id"] for s in ready] == ["project_create"]

    d.mark_generating(state, "project_create", started_at="t0")
    d.mark_terminal(
        state, "project_create", status="done", finished_at="t1", note="created"
    )
    ready = d.ready_steps(rb, state)
    assert [s["id"] for s in ready] == ["master_char"]

    d.mark_generating(state, "master_char", started_at="t2")
    d.mark_terminal(
        state,
        "master_char",
        status="done",
        finished_at="t3",
        output_file="assets/char.png",
        takes_delta=1,
    )
    ready = d.ready_steps(rb, state)
    assert [s["id"] for s in ready] == ["board_1A"]


def test_ready_steps_same_run_attempted_blocks_failed_resubmit():
    """Same-run loop: after a failed attempt, do not re-queue that step."""
    rb = _fake_runbook()
    state = d.initial_state_from_runbook(rb)
    d.mark_terminal(state, "project_create", status="done", finished_at="t1")
    d.mark_terminal(
        state, "master_char", status="failed", finished_at="t2", note="boom", takes_delta=1
    )
    ready = d.ready_steps(rb, state, attempted={"master_char"})
    assert all(s["id"] != "master_char" for s in ready)
    assert ready == []


def test_ready_steps_failed_retryable_on_later_run():
    """Later invocation (empty attempted): failed steps are eligible again."""
    rb = _fake_runbook()
    state = d.initial_state_from_runbook(rb)
    d.mark_terminal(state, "project_create", status="done", finished_at="t1")
    d.mark_terminal(
        state, "master_char", status="failed", finished_at="t2", note="boom"
    )
    ready = d.ready_steps(rb, state)  # no attempted → new run
    assert [s["id"] for s in ready] == ["master_char"]


def test_ready_steps_skips_failed_nonretryable_step():
    rb = _fake_runbook()
    state = d.initial_state_from_runbook(rb)
    d.mark_terminal(
        state,
        "project_create",
        status="done",
        finished_at="t1",
    )
    d.mark_terminal(
        state,
        "master_char",
        status="failed",
        finished_at="t2",
        note="download failed after job completed",
        retryable=False,
    )
    assert d.step_retryable(state, "master_char") is False
    assert d.ready_steps(rb, state) == []


def test_ready_steps_skips_generating_and_done():
    rb = _fake_runbook()
    state = d.initial_state_from_runbook(rb)
    d.mark_terminal(state, "project_create", status="done", finished_at="t0")
    state["master_char"]["status"] = "generating"
    state["board_1A"]["status"] = "done"
    assert d.ready_steps(rb, state) == []


def test_mode_gate_rejects_unsupported_board_modes():
    steps = [
        {
            "id": "board_x",
            "kind": "board_video",
            "surface": "cinema-studio",
            "params": {"mode": "EXTEND"},
        },
        {
            "id": "board_ok",
            "kind": "board_video",
            "surface": "cinema-studio",
            "params": {"mode": "R2V"},
            "attachments": ["assets/char.png"],
        },
        {
            "id": "board_edit",
            "kind": "board_video",
            "surface": "cinema-studio",
            "params": {"mode": "REGION_EDIT"},
        },
    ]
    offenders = d.mode_gate_offenders(steps)
    assert {o["id"] for o in offenders} == {"board_x", "board_edit"}


def test_mode_gate_accepts_t2v_i2v_r2v():
    steps = [
        {"id": "a", "kind": "board_video", "params": {"mode": "T2V"}},
        {
            "id": "b",
            "kind": "board_video",
            "params": {"mode": "I2V"},
            "attachments": ["assets/char.png"],
        },
        {
            "id": "c",
            "kind": "board_video",
            "params": {"mode": "R2V"},
            "attachments": ["assets/char.png", "assets/loc.png"],
        },
        {"id": "m", "kind": "master", "params": {}},
    ]
    assert d.mode_gate_offenders(steps) == []


def test_mode_gate_rejects_wrong_attachment_cardinality():
    steps = [
        {"id": "t2v", "kind": "board_video", "params": {"mode": "T2V"}, "attachments": ["a"]},
        {"id": "i2v", "kind": "board_video", "params": {"mode": "I2V"}, "attachments": []},
        {"id": "r2v", "kind": "board_video", "params": {"mode": "R2V"}, "attachments": []},
    ]
    assert {o["id"] for o in d.mode_gate_offenders(steps)} == {"t2v", "i2v", "r2v"}


def test_is_valid_project_url():
    assert d.is_valid_project_url(
        "https://higgsfield.ai/generate/@user/my-project-slug"
    )
    assert not d.is_valid_project_url("https://higgsfield.ai/generate")
    assert not d.is_valid_project_url("https://higgsfield.ai/generate/")
    assert not d.is_valid_project_url("https://higgsfield.ai/ai/video")
    assert not d.is_valid_project_url("")


def test_params_match_readback_video_hard_validate():
    params = {
        "model": "Seedance 2.5",
        "duration": 8,
        "resolution": "720p",
        "aspect_ratio": "16:9",
    }
    good = {
        "model": "Seedance 2.5\nNEW",
        "duration": "8s",
        "resolution": "720p",
        "aspect_ratio": "16:9",
        "audio": "On",
    }
    assert d.params_mismatches(params, good, kind="board_video") == []
    bad = dict(good)
    bad["duration"] = "12s"
    bad["audio"] = "Off"
    miss = d.params_mismatches(params, bad, kind="board_video")
    assert any("duration" in m for m in miss)
    assert any("audio" in m for m in miss)


def test_model_match_rejects_seedance_edit_as_seedance_25():
    """Substring must not accept 'Seedance 2.5 Edit' for expected 'Seedance 2.5'."""
    assert d.model_names_match("Seedance 2.5", "Seedance 2.5\nNEW") is True
    assert d.model_names_match("Seedance 2.5", "Seedance 2.5 Edit") is False
    params = {"model": "Seedance 2.5", "duration": 8, "resolution": "720p", "aspect_ratio": "16:9"}
    miss = d.params_mismatches(
        params,
        {
            "model": "Seedance 2.5 Edit",
            "duration": "8s",
            "resolution": "720p",
            "aspect_ratio": "16:9",
            "audio": "On",
        },
        kind="board_video",
    )
    assert any("model" in m for m in miss)


def test_params_match_readback_image_includes_quantity_and_model():
    params = {"resolution": "2k", "quantity": "1/4", "aspect_ratio": "16:9"}
    good = {
        "resolution": "2K",
        "quantity": "1/4",
        "aspect_ratio": "16:9",
        "model": "Nano Banana Pro",
    }
    assert d.params_mismatches(params, good, kind="master") == []
    bad = dict(good)
    bad["quantity"] = "4/4"
    miss = d.params_mismatches(params, bad, kind="master")
    assert any("quantity" in m for m in miss)
    # wrong image model aborts even if runbook omits model key
    wrong_model = dict(good)
    wrong_model["model"] = "Cinematic Cameras"
    miss2 = d.params_mismatches(params, wrong_model, kind="master")
    assert any("model" in m for m in miss2)


def test_quantity_prefers_stepper_not_variations_1x1():
    """1x1 variations control must not win over quantity 1/4 (spike image bar)."""
    # candidates as if scraped from whole bar in DOM order
    assert d.pick_quantity_label(["1x1", "1/4"]) == "1/4"
    assert d.pick_quantity_label(["1/4"]) == "1/4"
    # explicit stepper-only value still works
    assert d.pick_quantity_label(["1/4", "2/4"]) == "1/4"


def test_job_terminal_requires_new_media_vs_baseline():
    baseline = {"srcs": ["https://cdn/old.mp4"], "pending": 0}
    # same media still present → not done
    assert (
        d.infer_job_terminal(
            baseline,
            {"srcs": ["https://cdn/old.mp4"], "pending": 0},
            body_low="history download video",
        )
        is None
    )
    # new src appeared and no pending → done
    assert (
        d.infer_job_terminal(
            baseline,
            {"srcs": ["https://cdn/old.mp4", "https://cdn/new.mp4"], "pending": 0},
            body_low="done",
        )
        == "done"
    )
    # nsfw wins
    assert (
        d.infer_job_terminal(
            baseline,
            {"srcs": ["https://cdn/old.mp4"], "pending": 1},
            body_low="nsfw content blocked",
        )
        == "nsfw"
    )
    assert (
        d.infer_job_terminal(
            baseline,
            {"srcs": [], "pending": 0},
            body_low="generation failed",
        )
        == "failed"
    )


def test_job_media_must_match_this_submission():
    items = [
        {"src": "https://cdn/old.mp4", "tag": "video"},
        {"src": "https://cdn/new.mp4", "tag": "video"},
    ]
    baseline = {"https://cdn/old.mp4"}
    picked = d.pick_media_candidate(
        items,
        media_kind="video",
        baseline_srcs=baseline,
        job_srcs={"https://cdn/new.mp4"},
    )
    assert picked == {"src": "https://cdn/new.mp4", "tag": "video"}
    assert (
        d.pick_media_candidate(
            items,
            media_kind="video",
            baseline_srcs=baseline,
            job_srcs={"https://cdn/unrelated.mp4"},
        )
        is None
    )


def test_download_requires_job_media_correlation(tmp_path: Path):
    with pytest.raises(RuntimeError, match="no media src"):
        d.download_output_file(
            object(),
            tmp_path / "render.mp4",
            media_kind="video",
            project_slug="project-slug",
            project_name="Private project name",
            baseline_srcs=set(),
            job_srcs=[],
        )


def test_resolve_attachments_ui_vs_local():
    rb = _fake_runbook()
    # master with local reference attachment (YAML refs/)
    rb["steps"].insert(
        1,
        {
            "id": "master_prod",
            "kind": "master",
            "surface": "nano-banana-pro",
            "depends_on": ["project_create"],
            "save_as": "assets/prod.png",
            "attachments": ["refs/prod.jpg"],
            "params": {},
            "prompt": "prod",
        },
    )
    state = d.initial_state_from_runbook(rb)
    state["master_char"]["status"] = "done"
    state["master_char"]["asset_name_in_ui"] = "Real Face Card"
    state["master_char"]["output_file"] = "assets/char.png"

    board = next(s for s in rb["steps"] if s["id"] == "board_1A")
    board["attachments"] = ["assets/char.png", "refs/bg.jpg"]
    resolved = d.resolve_attachments(board, state, rb)
    assert resolved[0] == {"source": "ui", "name": "Real Face Card"}
    assert resolved[1] == {"source": "local", "path": "refs/bg.jpg"}

    master_prod = next(s for s in rb["steps"] if s["id"] == "master_prod")
    res_m = d.resolve_attachments(master_prod, state, rb)
    assert res_m == [{"source": "local", "path": "refs/prod.jpg"}]


def test_record_take_only_on_generate():
    rb = _fake_runbook()
    state = d.initial_state_from_runbook(rb)
    d.record_take(state, "board_1A")
    d.record_take(state, "board_1A")
    assert state["board_1A"]["takes"] == 2


def test_attachment_order_verified():
    expected = ["Face A", "Loc B"]
    assert d.attachment_order_ok(expected, ["Face A", "Loc B"]) is True
    assert d.attachment_order_ok(expected, ["Loc B", "Face A"]) is False
    assert d.attachment_order_ok(expected, ["Face A"]) is False
    # unproven (empty observed) must fail — never compare list to itself
    assert d.attachment_order_ok(expected, []) is False


def test_select_card_delta_uses_new_opaque_card_label():
    before = ["Select old-uuid", "Select older-uuid"]
    observed = ["Select new-uuid", "Select old-uuid", "Select older-uuid"]
    assert d.select_card_delta(before, observed) == ["Select new-uuid"]


def test_observed_chip_order_must_match_requested():
    """Names must match, or CS's opaque Image-N order must be complete."""
    requested = ["Face A", "Loc B"]
    assert d.observed_chip_order_ok(requested, ["Face A", "Loc B"]) is True
    assert d.observed_chip_order_ok(requested, ["Face A", "Loc B", "extra"]) is False
    assert d.observed_chip_order_ok(requested, ["Loc B", "Face A"]) is False
    assert d.observed_chip_order_ok(requested, []) is False  # unproven
    # subsequence trap: requested names appear in order but with noise between
    assert d.observed_chip_order_ok(requested, ["Face A", "noise", "Loc B"]) is False
    assert d.observed_chip_order_ok(requested, ["Image 1", "Image 2"]) is True
    assert d.observed_chip_order_ok(["local.jpg"], ["Image 2"]) is False


def test_eligibility_plan_requires_every_master_name():
    names = ["char face", "prod jar"]
    plan = d.eligibility_check_plan(names)
    assert plan == ["char face", "prod jar"]
    assert d.eligibility_result_ok(
        required=names, checked=["char face", "prod jar"], failed=[]
    )
    assert not d.eligibility_result_ok(
        required=names, checked=["char face"], failed=[]
    )
    assert not d.eligibility_result_ok(
        required=names, checked=names, failed=["prod jar"]
    )


def test_eligibility_empty_required_is_ok():
    """T2V / asset-free project: no masters → eligibility completes."""
    assert d.eligibility_check_plan([]) == []
    assert d.eligibility_result_ok(required=[], checked=[], failed=[]) is True


def test_final_run_exit_code_nonzero_on_failed_or_blocked():
    rb = _fake_runbook()
    state = d.initial_state_from_runbook(rb)
    for s in rb["steps"]:
        d.mark_terminal(state, s["id"], status="done", finished_at="t")
    assert d.final_run_exit_code(rb, state) == 0
    state["board_1A"]["status"] = "failed"
    assert d.final_run_exit_code(rb, state) == 1
    state["board_1A"]["status"] = "pending"
    assert d.final_run_exit_code(rb, state) == 1


def test_probe_returns_nonzero_when_a_step_fails(tmp_path: Path, monkeypatch):
    rb = _fake_runbook()
    out = tmp_path / "out"
    out.mkdir()
    (out / "runbook.json").write_text(json.dumps(rb), encoding="utf-8")
    state = d.initial_state_from_runbook(rb)
    d.save_state(out / "state.json", state)

    class FakeBrowser:
        def close(self):
            pass

        def stop(self):
            pass

    monkeypatch.setattr(
        d,
        "launch_persistent_context",
        lambda **kwargs: (FakeBrowser(), FakeBrowser()),
    )
    monkeypatch.setattr(d, "page_from_context", lambda ctx: object())
    monkeypatch.setattr(d, "ensure_session", lambda *args, **kwargs: None)

    def fail_step(page, step, state, runbook, **kwargs):
        d.mark_terminal(state, step["id"], status="failed", note="simulated")

    monkeypatch.setattr(d, "execute_step", fail_step)
    assert d.run_driver(out, probe=True, profile_dir=tmp_path / "profile") == 1
    assert d.load_json(out / "state.json")["project_create"]["status"] == "failed"


def test_redact_project_url_hides_handle():
    url = "https://higgsfield.ai/generate/@noether_platypus_1041/my-slug"
    red = d.redact_project_url(url)
    assert "@noether_platypus_1041" not in red
    assert "my-slug" in red
    assert "/generate/" in red


def test_pick_media_candidate_filters_by_kind_and_baseline():
    items = [
        {"src": "https://cdn/old.mp4", "tag": "video"},
        {"src": "https://cdn/new.png", "tag": "img"},
        {"src": "https://cdn/new.mp4", "tag": "video"},
    ]
    baseline = {"https://cdn/old.mp4"}
    img = d.pick_media_candidate(items, media_kind="image", baseline_srcs=baseline)
    assert img is not None and img["src"].endswith(".png")
    vid = d.pick_media_candidate(items, media_kind="video", baseline_srcs=baseline)
    assert vid is not None and vid["src"].endswith("new.mp4")
    # stale video not chosen for image
    only_old = d.pick_media_candidate(
        [{"src": "https://cdn/old.mp4", "tag": "video"}],
        media_kind="image",
        baseline_srcs=baseline,
    )
    assert only_old is None


def test_poll_snapshot_scrubs_prompt_and_caps_body():
    src = (SCRIPTS / "higgsfield_driver.py").read_text(encoding="utf-8")
    start = src.index("def snapshot_media(")
    end = src.index("\ndef poll_job_terminal", start)
    body = src[start:end]
    assert '[data-dsc="prompt"], textarea, [contenteditable="true"]' in body
    assert ".slice(0, 4000)" in body


def test_logs_opaque_project_asset_and_url_identifiers(capsys):
    project_name = "Private project name 7e2c"
    project_url = "https://higgsfield.ai/generate/@private-user/private-slug"
    d.log_event(
        "test_log",
        err="private error text",
        project_name=project_name,
        project_url=project_url,
        asset_name_in_ui="Private asset name",
    )
    line = capsys.readouterr().out
    payload = json.loads(line)
    assert payload["svc"] == d.SVC
    assert payload["project_name"].startswith("ref:")
    assert payload["project_url"].startswith("ref:")
    assert payload["asset_name_in_ui"].startswith("ref:")
    assert payload["err"].startswith("ref:")
    for raw in (project_name, project_url, "Private asset name", "private error text"):
        assert raw not in line


def test_video_bar_button_indices_keep_settings_off_unlimited_switch():
    """Current CS bar: settings end at audio; Unlimited is a separate switch."""
    roles = d.VIDEO_BAR_BUTTON_ROLES
    assert roles["asset"] == d.BAR_I_ASSET == 0
    assert roles["model"] == d.BAR_I_MODEL == 2
    assert roles["aspect"] == d.BAR_I_ASPECT
    assert roles["resolution"] == d.BAR_I_RESOLUTION
    assert roles["duration"] == d.BAR_I_DURATION
    assert roles["audio"] == d.BAR_I_AUDIO == 10
    assert "generate" not in roles


def test_poll_timeout_is_indeterminate_not_failed():
    """Poll timeout must surface as timeout so step stays generating (no double-submit)."""
    assert d.POLL_TIMEOUT_RESULT == "timeout"
    # helper used by executors
    assert d.is_poll_timeout("timeout") is True
    assert d.is_poll_timeout("failed") is False
    assert d.is_poll_timeout("done") is False


def test_eligibility_card_result_validates_status_text():
    assert d.eligibility_card_result_ok("Eligible") is True
    assert d.eligibility_card_result_ok("Check passed") is True
    assert d.eligibility_card_result_ok("Ineligible — IP risk") is False
    assert d.eligibility_card_result_ok("pending") is False
    assert d.eligibility_card_result_ok("failed") is False
    assert d.eligibility_card_result_ok("Cookbook") is False
    assert d.eligibility_card_result_ok("") is False  # unproven


def test_probe_mode_source_never_reaches_click_generate():
    """Static: execute_asset / execute_board_video return on probe before any Generate click."""
    src = (SCRIPTS / "higgsfield_driver.py").read_text(encoding="utf-8")
    for fn in ("execute_asset", "execute_board_video"):
        # crude body extract
        start = src.index(f"def {fn}(")
        rest = src[start:]
        # next top-level def
        nxt = rest.find("\ndef ", 1)
        body = rest[:nxt] if nxt != -1 else rest
        # every click_generate must be preceded by a probe early-return that is closer
        gen_positions = [
            m.start() for m in re.finditer(r"\bclick_generate\s*\(", body)
        ]
        assert gen_positions, f"{fn} should still call click_generate in non-probe path"
        probe_return = body.find("if probe:")
        assert probe_return != -1, fn
        # first Generate must come after the probe block's return
        first_gen = gen_positions[0]
        assert probe_return < first_gen, fn
        between = body[probe_return:first_gen]
        assert re.search(r"\breturn\b", between), f"{fn}: probe must return before Generate"


def test_download_requires_project_folder_flag():
    """Pure contract: missing folder selection is an error condition."""
    assert d.download_folder_required(project_slug=None) is True
    assert d.download_folder_required(project_slug="") is True
    assert d.download_folder_required(project_slug="my-project") is True  # still must select
    # helper: folder selection outcome
    assert d.folder_selection_ok(selected=True) is True
    assert d.folder_selection_ok(selected=False) is False


def test_module_imports_without_patchright():
    """Importing the module must not require patchright (lazy import inside browser fns)."""
    src = (SCRIPTS / "higgsfield_driver.py").read_text(encoding="utf-8")
    # top-level must not import patchright
    for line in src.splitlines():
        stripped = line.split("#")[0].strip()
        if stripped.startswith("from patchright") or stripped.startswith(
            "import patchright"
        ):
            # only allowed inside a function body — detect by indentation
            if not line.startswith((" ", "\t")):
                pytest.fail(f"top-level patchright import: {line}")


def test_cli_help_exits_zero():
    import subprocess

    r = subprocess.run(
        [sys.executable, str(SCRIPTS / "higgsfield_driver.py"), "--help"],
        capture_output=True,
        text=True,
    )
    assert r.returncode == 0, r.stderr
    assert "probe" in r.stdout.lower() or "--probe" in r.stdout


# ---------------------------------------------------------------------------
# Direct Seedance 2.5 surface (field-verified V6 path)
# ---------------------------------------------------------------------------


def test_surface_gate_accepts_seedance_2_5_board_with_v6_profile():
    steps = [
        {"id": "project_create", "surface": "cinema-studio", "kind": "project"},
        {"id": "master_char", "surface": "nano-banana-pro", "kind": "master"},
        {
            "id": "board_1A",
            "surface": "seedance-2.5",
            "kind": "board_video",
            "prompt_profile": "ptbr-talking-head-v6",
        },
    ]
    assert d.surface_gate_offenders(steps) == []


def test_surface_gate_rejects_seedance_without_v6_profile():
    steps = [
        {"id": "board_1A", "surface": "seedance-2.5", "kind": "board_video"},
    ]
    offenders = d.surface_gate_offenders(steps)
    assert len(offenders) == 1
    assert offenders[0]["id"] == "board_1A"


def test_surface_gate_still_rejects_soul():
    steps = [
        {"id": "m1", "surface": "nano-banana-pro", "kind": "master"},
        {
            "id": "b1",
            "surface": "seedance-2.5",
            "kind": "board_video",
            "prompt_profile": "ptbr-talking-head-v6",
        },
        {"id": "m2", "surface": "soul-2.0", "kind": "master"},
    ]
    offenders = d.surface_gate_offenders(steps)
    assert {o["id"] for o in offenders} == {"m2"}
    assert offenders[0]["surface"] == "soul-2.0"


def test_direct_seedance_url_and_execution_plan():
    step = {
        "id": "board_1A",
        "kind": "board_video",
        "surface": "seedance-2.5",
        "prompt_profile": "ptbr-talking-head-v6",
        "attachments": ["assets/char.png", "assets/loc.png"],
        "params": {"duration": 15, "prompt_enhancer": "On", "model": "Seedance 2.5"},
    }
    assert d.is_direct_seedance_step(step) is True
    assert d.is_direct_seedance_step({**step, "prompt_profile": None}) is False
    plan = d.direct_seedance_execution_plan(step)
    assert plan["url"] == "https://higgsfield.ai/ai/video?model=seedance_2_5"
    assert plan["attachment_source"] == "Image Generations"
    assert plan["attachment_order"] == "exact"
    assert plan["prompt_enhancer"] == "On"
    assert plan["param_readback"] == "aria-label"
    assert plan["audio"] == "native/on"
    assert d.is_direct_seedance_step({"surface": "cinema-studio", "kind": "board_video"}) is False


def test_paid_cost_fail_closed_none_unreadable_bare_generate_not_free():
    """None / empty tokens / bare Generate are NOT free (fail closed)."""
    assert d.paid_generate_cost("", None) is None
    assert d.paid_generate_cost("Generate", None) is None
    assert d.paid_generate_cost("Generate", []) is None
    assert d.paid_generate_cost("Submit", [{"text": "12", "struck": False}]) is None
    # explicit Free/Unlimited only → zero (legacy cinema helpers)
    assert d.paid_generate_cost("Unlimited", []) == 0
    assert d.paid_generate_cost("Use free gens", None) == 0
    assert d.paid_generate_cost("FREE GENS", []) == 0


def test_direct_paid_cost_requires_strictly_positive_readable_tokens():
    """Direct V6: digits in text with []/None tokens is unreadable; free never allowed."""
    # text has digits but DOM tokens missing/empty → unreadable
    assert d.direct_paid_generate_cost("Generate 163", None) is None
    assert d.direct_paid_generate_cost("Generate 163", []) is None
    assert d.direct_paid_generate_cost("Generate", None) is None
    assert d.direct_paid_generate_cost("Generate", []) is None
    # free labels never valid for direct paid
    assert d.direct_paid_generate_cost("Unlimited", []) is None
    assert d.direct_paid_generate_cost("Use free gens", None) is None
    # zero non-struck is unreadable for direct
    assert d.direct_paid_generate_cost(
        "Generate 0", [{"text": "0", "struck": False}]
    ) is None
    # consistent positive
    tokens = [{"text": "188", "struck": True}, {"text": "163", "struck": False}]
    assert d.direct_paid_generate_cost("Generate\n188\n163", tokens) == 163


def test_paid_cost_current_is_max_non_struck_163_vs_list_188():
    """Field-verified promo: current 163, list struck 188 → cost 163."""
    tokens = [
        {"text": "188", "struck": True},
        {"text": "163", "struck": False},
    ]
    assert d.paid_generate_cost("Generate\n188\n163", tokens) == 163
    # all struck → unreadable (not free)
    only_struck = [{"text": "188", "struck": True}]
    assert d.paid_generate_cost("Generate\n188", only_struck) is None
    # multiple non-struck → max
    multi = [
        {"text": "40", "struck": False},
        {"text": "12", "struck": False},
        {"text": "99", "struck": True},
    ]
    assert d.paid_generate_cost("Generate 40 12 99", multi) == 40


def test_paid_credit_spend_allowed_fail_closed():
    # unreadable / None never allowed
    assert d.paid_credit_spend_allowed(generate_cost=None) is False
    # free (0) allowed
    assert d.paid_credit_spend_allowed(generate_cost=0) is True
    # positive blocked without flag
    assert d.paid_credit_spend_allowed(generate_cost=163) is False
    assert d.paid_credit_spend_allowed(
        generate_cost=163, allow_paid_credits=True, max_paid_credits=200
    ) is True
    assert d.paid_credit_spend_allowed(
        generate_cost=163, allow_paid_credits=True, max_paid_credits=100
    ) is False
    assert d.DEFAULT_ALLOW_PAID_CREDITS is False
    assert d.DEFAULT_MAX_PAID_CREDITS == 0



def test_direct_param_readback_exact_aria_labels_no_substitute():
    """Exact button[aria-label=Model|Duration|Ratio|Resolution]; never invent missing."""
    texts = {
        "Model": "Seedance 2.5",
        "Duration": "25s",
        "Ratio": "16:9",
        "Resolution": "720p",
    }
    rb = d.direct_param_readback_from_labels(texts)
    assert rb["model"] == "Seedance 2.5"
    assert rb["duration"] == "25s"
    assert rb["aspect_ratio"] == "16:9"
    assert rb["resolution"] == "720p"
    # audio is fixed surface capability, not UI fabrication from missing control
    assert rb["audio"] == "native/on"
    # missing controls stay empty — never filled from requested params
    partial = d.direct_param_readback_from_labels({"Model": "Seedance 2.5"})
    assert partial["model"] == "Seedance 2.5"
    assert partial["duration"] == ""
    assert partial["aspect_ratio"] == ""
    assert partial["resolution"] == ""
    assert partial["audio"] == "native/on"




def test_direct_attachment_uuid_helpers():
    uid1 = "da2c35b2-1ead-4b04-9a60-d92fac743c67"
    uid2 = "bcc43da8-3502-4bda-884c-d6ddb4b23211"
    assert d.select_label_for_ui_uuid(uid1) == f"Select {uid1}"
    assert d.parse_select_uuid(f"Select {uid1}") == uid1
    assert d.parse_select_uuid(uid2) == uid2
    assert d.parse_select_uuid("Image 1") is None
    assert d.parse_select_uuid("char_paulo") is None
    assert d.direct_attachment_order_ok([uid1, uid2], [uid1, uid2]) is True
    assert d.direct_attachment_order_ok([uid1, uid2], [uid2, uid1]) is False


def test_resolve_direct_attachment_uuids_requires_select_uuid():
    step = {
        "id": "board_1A",
        "attachments": ["out/assets/char_paulo.png", "out/assets/loc_studio.png"],
    }
    runbook = {
        "steps": [
            {"id": "master_char_paulo", "kind": "master", "save_as": "out/assets/char_paulo.png"},
            {"id": "master_loc_studio", "kind": "master", "save_as": "out/assets/loc_studio.png"},
            step,
        ]
    }
    uid1 = "da2c35b2-1ead-4b04-9a60-d92fac743c67"
    uid2 = "bcc43da8-3502-4bda-884c-d6ddb4b23211"
    state = {
        "master_char_paulo": {"asset_name_in_ui": f"Select {uid1}"},
        "master_loc_studio": {"asset_name_in_ui": f"Select {uid2}"},
    }
    assert d.resolve_direct_attachment_uuids(step, state, runbook) == [uid1, uid2]
    # non-UUID UI name must fail
    bad = dict(state)
    bad["master_char_paulo"] = {"asset_name_in_ui": "Paulo sheet"}
    try:
        d.resolve_direct_attachment_uuids(step, bad, runbook)
        assert False, "expected fail"
    except ValueError as e:
        assert "uuid" in str(e).lower() or "select" in str(e).lower()




def test_cli_exposes_paid_credit_flags():
    p = d.build_arg_parser()
    args = p.parse_args(["out", "--probe"])
    assert getattr(args, "allow_paid_credits", None) is False
    assert getattr(args, "max_paid_credits", None) == 0
    args2 = p.parse_args(["out", "--allow-paid-credits", "--max-paid-credits", "3"])
    assert args2.allow_paid_credits is True
    assert args2.max_paid_credits == 3


def test_direct_aspect_ratio_exact_not_substring():
    params = {"aspect_ratio": "16:9", "model": "Seedance 2.5", "duration": 25, "resolution": "720p", "audio": "native/on"}
    # substring-ish readback that would pass contain=True
    loose = {"aspect_ratio": "Aspect 16:9 wide", "model": "Seedance 2.5", "duration": "25s", "resolution": "720p", "audio": "native/on"}
    miss = d.params_mismatches(params, loose, kind="board_video_direct")
    assert any("aspect_ratio" in m for m in miss)
    exact = {"aspect_ratio": "16:9", "model": "Seedance 2.5", "duration": "25s", "resolution": "720p", "audio": "native/on"}
    assert d.params_mismatches(params, exact, kind="board_video_direct") == []


def test_prompt_exact_match_helper():
    assert d.prompt_matches_exact("a\nb", "a\nb") is True
    assert d.prompt_matches_exact("força", "forca") is False
    assert d.prompt_matches_exact("x", "x\n") is False



def test_dispatch_attempted_marks_non_retryable():
    """Pure helper: post-click exception → submission_unknown, retryable=False."""
    state = {"board_1A": {"status": "generating", "retryable": True}}
    d.mark_submission_unknown(state, "board_1A", note="boom after click")
    entry = state["board_1A"]
    assert entry.get("dispatch_attempted") is True
    assert entry.get("submission_unknown") is True
    assert entry.get("retryable") is False
    assert entry.get("status") == "failed"




# ---------------------------------------------------------------------------
# Behavioral fakes — final Codex paid-dispatch / promo / surface gate
# ---------------------------------------------------------------------------


class _FakeBtn:
    def __init__(self, text: str, *, raise_on_click: BaseException | None = None):
        self._text = text
        self.raise_on_click = raise_on_click
        self.clicks = 0

    def inner_text(self):
        return self._text

    def click(self, timeout: int = 5000):
        self.clicks += 1
        if self.raise_on_click is not None:
            raise self.raise_on_click


def test_paid_guarded_click_arms_submission_unknown_before_click_raises(monkeypatch, tmp_path: Path):
    """Pre-click arm persists non-retryable; click raise keeps reconciliation state."""
    tokens = [{"text": "188", "struck": True}, {"text": "163", "struck": False}]
    btn = _FakeBtn("Generate\n188\n163", raise_on_click=RuntimeError("network after dispatch"))
    monkeypatch.setattr(d, "find_generate_button", lambda page: btn)
    monkeypatch.setattr(d, "generate_button_numeric_tokens", lambda button: tokens)
    monkeypatch.setattr(d, "read_prompt_editor", lambda page: "INTENDED PROMPT")
    state = {"board_1A": {"status": "pending", "retryable": True}}
    persisted = []

    def persist():
        persisted.append(
            {
                "retryable": state["board_1A"].get("retryable"),
                "dispatch_attempted": state["board_1A"].get("dispatch_attempted"),
                "submission_unknown": state["board_1A"].get("submission_unknown"),
                "status": state["board_1A"].get("status"),
                "clicks": btn.clicks,
            }
        )

    with pytest.raises(RuntimeError, match="network after dispatch"):
        d.click_generate_paid_guarded(
            page=None,
            step_id="board_1A",
            allow_paid_credits=True,
            max_paid_credits=200,
            intended_prompt="INTENDED PROMPT",
            state=state,
            persist=persist,
        )
    assert btn.clicks == 1
    # arm happened before click (persist while clicks==0)
    assert any(s["clicks"] == 0 and s["submission_unknown"] is True and s["retryable"] is False for s in persisted)
    entry = state["board_1A"]
    assert entry["dispatch_attempted"] is True
    assert entry["submission_unknown"] is True
    assert entry["retryable"] is False


def test_paid_guarded_click_requires_prompt_exact_before_click(monkeypatch):
    tokens = [{"text": "163", "struck": False}]
    btn = _FakeBtn("Generate 163")
    monkeypatch.setattr(d, "find_generate_button", lambda page: btn)
    monkeypatch.setattr(d, "generate_button_numeric_tokens", lambda button: tokens)
    # editor mutated after setup
    monkeypatch.setattr(d, "read_prompt_editor", lambda page: "MUTATED")
    state = {"board_1A": {"status": "pending", "retryable": True}}
    with pytest.raises(RuntimeError, match="prompt editor"):
        d.click_generate_paid_guarded(
            page=None,
            step_id="board_1A",
            allow_paid_credits=True,
            max_paid_credits=200,
            intended_prompt="INTENDED",
            state=state,
            persist=None,
        )
    assert btn.clicks == 0


def test_paid_guarded_click_success_marks_generating(monkeypatch):
    tokens = [{"text": "163", "struck": False}]
    btn = _FakeBtn("Generate 163")
    monkeypatch.setattr(d, "find_generate_button", lambda page: btn)
    monkeypatch.setattr(d, "generate_button_numeric_tokens", lambda button: tokens)
    monkeypatch.setattr(d, "read_prompt_editor", lambda page: "OK")
    state = {"board_1A": {"status": "pending", "retryable": True}}
    cost = d.click_generate_paid_guarded(
        page=None,
        step_id="board_1A",
        allow_paid_credits=True,
        max_paid_credits=200,
        intended_prompt="OK",
        state=state,
        persist=None,
    )
    assert cost == 163
    assert btn.clicks == 1
    assert state["board_1A"]["status"] == "generating"
    assert state["board_1A"]["dispatch_attempted"] is True
    assert state["board_1A"].get("retryable") is False


def test_surface_gate_rejects_seedance_for_non_board_kinds():
    steps = [
        {"id": "project_create", "surface": "seedance-2.5", "kind": "project"},
        {"id": "master_x", "surface": "seedance-2.5", "kind": "master"},
        {"id": "weird", "surface": "seedance-2.5", "kind": "unknown"},
        {
            "id": "board_ok",
            "surface": "seedance-2.5",
            "kind": "board_video",
            "prompt_profile": "ptbr-talking-head-v6",
        },
        {
            "id": "board_bad_profile",
            "surface": "seedance-2.5",
            "kind": "board_video",
            "prompt_profile": "other",
        },
    ]
    offenders = d.surface_gate_offenders(steps)
    ids = {o["id"] for o in offenders}
    assert ids == {"project_create", "master_x", "weird", "board_bad_profile"}
    assert "board_ok" not in ids


class _PromoPage:
    def __init__(self, *, count: int = 0, visible: bool = True, click_err: Exception | None = None, vis_err: Exception | None = None, count_err: Exception | None = None):
        self._count = count
        self._visible = visible
        self._click_err = click_err
        self._vis_err = vis_err
        self._count_err = count_err
        self.clicked = False

    def locator(self, sel: str):
        outer = self

        class L:
            def count(self_inner):
                if outer._count_err:
                    raise outer._count_err
                return outer._count

            @property
            def first(self_inner):
                return self_inner

            def is_visible(self_inner):
                if outer._vis_err:
                    raise outer._vis_err
                return outer._visible

            def click(self_inner, timeout: int = 2000, force: bool = False):
                if outer._click_err:
                    raise outer._click_err
                outer.clicked = True

        return L()


def test_dismiss_promo_absent_is_benign():
    d.dismiss_promo(_PromoPage(count=0))


def test_dismiss_promo_not_visible_is_benign():
    d.dismiss_promo(_PromoPage(count=1, visible=False))


def test_dismiss_promo_count_exception_aborts(monkeypatch):
    events = []
    monkeypatch.setattr(d, "log_event", lambda event, **kw: events.append(event))
    with pytest.raises(RuntimeError, match="promo"):
        d.dismiss_promo(_PromoPage(count_err=RuntimeError("locator boom")))
    assert any("promo" in e for e in events)


def test_dismiss_promo_visibility_exception_aborts():
    with pytest.raises(RuntimeError, match="promo"):
        d.dismiss_promo(_PromoPage(count=1, vis_err=RuntimeError("vis boom")))


def test_dismiss_promo_visible_click_fail_aborts():
    with pytest.raises(RuntimeError, match="dismiss failed"):
        d.dismiss_promo(_PromoPage(count=1, visible=True, click_err=RuntimeError("click boom")))


def test_direct_attachment_order_behavioral():
    uid1 = "da2c35b2-1ead-4b04-9a60-d92fac743c67"
    uid2 = "bcc43da8-3502-4bda-884c-d6ddb4b23211"
    assert d.direct_attachment_order_ok([uid1, uid2], [uid1, uid2])
    assert not d.direct_attachment_order_ok([uid1, uid2], [uid2, uid1])
