"""Tests for deterministic seedance shotlist pipeline (pipeline-spec.md)."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

SCRIPTS = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPTS.parent
FIXTURE = SKILL_ROOT / "examples" / "project.yaml"
SHOTLIST = SCRIPTS / "shotlist.py"


def _run(*args: str, check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SHOTLIST), *args],
        capture_output=True,
        text=True,
        check=check,
    )


def _load_fixture() -> dict:
    with open(FIXTURE, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _write_yaml(path: Path, data: dict) -> None:
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, sort_keys=False, allow_unicode=True)


def _board_no_dialogue(data: dict, index: int = 1) -> dict:
    """Return the no-dialogue board (default 1B) — has explicit duration + beats."""
    return data["boards"][index]


def _ensure_derived_on_board(board: dict, board_id: str | None = None) -> dict:
    """Attach a classic frame_* derived asset for tests that exercise the opt-in path."""
    bid = board_id or str(board.get("id") or "1B")
    did = f"frame_{bid}_start"
    board = dict(board)
    board["reuse"] = "derived"
    board["derived"] = [
        {
            "id": did,
            "from": ["char_hero", "prod_creatine", "loc_kitchen"],
            "prompt": (
                "Place the woman from Figure 1 into the kitchen from Figure 3 beside "
                "the jar from Figure 2. Keep the face, hair, wardrobe, and jar logo "
                "completely unchanged. Morning light stage-right. Medium wide, 16:9."
            ),
        }
    ]
    uses = list(board.get("uses") or [])
    if did not in uses:
        uses.append(did)
    board["uses"] = uses
    # strip dialogue so SPEECH_RATE does not fight fixed duration
    board.pop("dialogue", None)
    board.pop("talking_head", None)
    board.pop("pace", None)
    board.pop("action", None)
    if "duration" not in board:
        board["duration"] = 25
    if "beats" not in board:
        board["beats"] = [
            {
                "t": "00-25",
                "shot": "medium, locked-off",
                "action": "Holds at island. End state: calm hold.",
            }
        ]
    return board


def _strip_dialogue_for_fixed_duration(board: dict) -> dict:
    """Mutate a copy so fixed-duration tests are not blocked by speech-rate bands."""
    b = dict(board)
    b.pop("dialogue", None)
    b.pop("talking_head", None)
    b.pop("pace", None)
    if "duration" not in b:
        b["duration"] = 25
    if "beats" not in b:
        b["beats"] = [
            {
                "t": f"00-{b['duration']:02d}",
                "shot": "medium, locked-off",
                "action": "Silent hold. End state: calm hold.",
            }
        ]
    b.pop("action", None)
    return b


# ---------------------------------------------------------------------------
# Module import surface
# ---------------------------------------------------------------------------


def test_shotlist_module_importable():
    sys.path.insert(0, str(SCRIPTS))
    import shotlist  # noqa: F401


# ---------------------------------------------------------------------------
# validate — FAIL rules
# ---------------------------------------------------------------------------


def test_validate_fixture_passes():
    r = _run("validate", str(FIXTURE))
    assert r.returncode == 0, r.stderr + r.stdout
    # no finding lines at FAIL level (summary may say "0 FAIL")
    fail_lines = [
        ln for ln in r.stdout.splitlines() if ln.startswith("FAIL\t")
    ]
    assert fail_lines == [], fail_lines


def test_validate_duration_over_25_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1]["duration"] = 30
    p = tmp_path / "bad.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "duration" in r.stdout.lower() or "25" in r.stdout
    # structured log on stderr for error branch
    assert '"svc": "shotlist"' in r.stderr or '"svc":"shotlist"' in r.stderr


def test_validate_cinema_studio_25s_ok(tmp_path: Path):
    """Field-verified: Cinema Studio runs Seedance 2.5 at 25s — no >12s FAIL."""
    data = _load_fixture()
    # use no-dialogue board so speech band does not interfere
    data["boards"][1]["surface"] = "cinema-studio"
    data["boards"][1]["duration"] = 25
    p = tmp_path / "cs.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0, r.stderr + r.stdout
    fail_lines = [ln for ln in r.stdout.splitlines() if ln.startswith("FAIL\t")]
    assert fail_lines == [], fail_lines
    assert "CINEMA_STUDIO_DURATION" not in r.stdout


def test_validate_beat_gap_fails(tmp_path: Path):
    data = _load_fixture()
    # 00-08 then 10-25 leaves gap 08-10
    data["boards"][1]["beats"] = [
        {"t": "00-08", "shot": "medium, locked-off", "action": "A. End state: A."},
        {"t": "10-25", "shot": "medium, locked-off", "action": "B. End state: B."},
    ]
    p = tmp_path / "gap.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "beat" in r.stdout.lower() or "gap" in r.stdout.lower()


def test_validate_beat_overlap_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1]["beats"] = [
        {"t": "00-12", "shot": "medium, locked-off", "action": "A. End state: A."},
        {"t": "10-25", "shot": "medium, locked-off", "action": "B. End state: B."},
    ]
    p = tmp_path / "overlap.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout


def test_validate_unknown_asset_in_uses_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["uses"].append("char_ghost")
    p = tmp_path / "unknown.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "char_ghost" in r.stdout or "unknown" in r.stdout.lower()


def test_validate_derived_from_missing_master_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1] = _ensure_derived_on_board(data["boards"][1], "1B")
    data["boards"][1]["derived"][0]["from"] = ["char_missing"]
    p = tmp_path / "from_miss.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout


# ---------------------------------------------------------------------------
# validate — WARN rules
# ---------------------------------------------------------------------------


def test_validate_slop_word_warns(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1]["beats"][0]["shot"] = "medium, cinematic dolly in"
    p = tmp_path / "slop.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0  # WARN only
    assert "WARN" in r.stdout
    assert "cinematic" in r.stdout.lower() or "slop" in r.stdout.lower()


def test_validate_multi_motion_warns(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1]["beats"][0]["shot"] = (
        "medium, slow dolly in and pan left with crane up"
    )
    p = tmp_path / "multi.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0
    assert "WARN" in r.stdout
    assert "motion" in r.stdout.lower() or "multi" in r.stdout.lower()


def test_validate_over_6_refs_warns(tmp_path: Path):
    data = _load_fixture()
    # add extra masters so a derived.from can list >6
    extras = []
    for i in range(5):
        extras.append(
            {
                "id": f"prop_extra_{i}",
                "type": "prop",
                "desc": f"prop {i}",
                "reference": None,
                "prompt": None,
            }
        )
    data["assets"].extend(extras)
    from_list = ["char_hero", "prod_creatine", "loc_kitchen"] + [
        f"prop_extra_{i}" for i in range(5)
    ]
    data["boards"][1] = _ensure_derived_on_board(data["boards"][1], "1B")
    data["boards"][1]["derived"][0]["from"] = from_list
    data["boards"][1]["uses"] = list(
        dict.fromkeys(data["boards"][1]["uses"] + from_list)
    )
    p = tmp_path / "refs.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0
    assert "WARN" in r.stdout
    assert "6" in r.stdout or "ref" in r.stdout.lower()


def test_validate_word_count_outside_150_300_warns_on_build(tmp_path: Path):
    """Board prompt word count WARN is emitted during validate after assembly context,
    or during build — either way stdout/stderr must surface WARN for short boards."""
    data = _load_fixture()
    # strip content so assembled board prompt is short
    data["boards"] = [
        {
            "id": "9Z",
            "duration": 5,
            "mode": "T2V",
            "uses": ["char_hero"],
            "derived": [],
            "characters": "one woman",
            "scene": "room",
            "locks": ["one woman"],
            "beats": [
                {
                    "t": "00-05",
                    "shot": "medium, locked-off",
                    "action": "Stands still. End state: still.",
                }
            ],
            "audio": "room tone",
            "override": None,
        }
    ]
    # keep only char for simplicity
    data["assets"] = [a for a in data["assets"] if a["id"] == "char_hero"]
    p = tmp_path / "short.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    combined = r.stdout + r.stderr
    assert "WARN" in combined
    assert "word" in combined.lower() or "150" in combined or "300" in combined


# ---------------------------------------------------------------------------
# build — golden / determinism
# ---------------------------------------------------------------------------


def test_build_twice_identical_bytes(tmp_path: Path):
    out1 = tmp_path / "out1"
    out2 = tmp_path / "out2"
    r1 = _run("build", str(FIXTURE), "-o", str(out1))
    r2 = _run("build", str(FIXTURE), "-o", str(out2))
    assert r1.returncode == 0, r1.stderr + r1.stdout
    assert r2.returncode == 0, r2.stderr + r2.stdout

    files1 = sorted(p.relative_to(out1) for p in out1.rglob("*") if p.is_file())
    files2 = sorted(p.relative_to(out2) for p in out2.rglob("*") if p.is_file())
    assert files1 == files2
    for rel in files1:
        b1 = (out1 / rel).read_bytes()
        b2 = (out2 / rel).read_bytes()
        assert b1 == b2, f"non-identical: {rel}"


def test_build_outputs_expected_files(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout

    assert (out / "prompts" / "1A.txt").is_file()
    assert (out / "prompts" / "1B.txt").is_file()
    assert (out / "prompts" / "assets" / "char_hero.txt").is_file()
    assert (out / "prompts" / "assets" / "prod_creatine.txt").is_file()
    assert (out / "prompts" / "assets" / "loc_kitchen.txt").is_file()
    # reuse:master fixture has no derived frames by default
    assert not (out / "prompts" / "assets" / "frame_1A_start.txt").is_file()
    assert (out / "shotlist.html").is_file()
    assert (out / "monitor.html").is_file()
    assert (out / "manifest.json").is_file()
    assert (out / "runbook.json").is_file()
    assert (out / "runbook.md").is_file()


def test_build_board_prompt_contains_prefix_beats_locks(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text_a = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    text_b = (out / "prompts" / "1B.txt").read_text(encoding="utf-8")
    # dialogue board: style + speech + locks
    assert "Style:" in text_a or "Photorealistic" in text_a
    assert "Dialogue language: Brazilian Portuguese." in text_a
    assert "one woman only" in text_a or "Continuity" in text_a
    assert "Single continuous take" in text_a or "Real-time motion" in text_a
    assert "@Image" in text_a
    # no-dialogue board: timed beats
    assert "0-9s" in text_b or "00-09" in text_b or "0-9" in text_b


def test_manifest_json_sorted_keys_no_timestamp(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    raw = (out / "manifest.json").read_text(encoding="utf-8")
    data = json.loads(raw)
    # re-dump with sorted keys must match (deterministic encoding; utf-8 preserved)
    assert raw == json.dumps(data, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    blob = raw.lower()
    assert "timestamp" not in blob
    assert "created_at" not in blob
    assert "generated_at" not in blob


# ---------------------------------------------------------------------------
# runbook
# ---------------------------------------------------------------------------


def test_runbook_topo_order_and_deps(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    steps = rb["steps"] if isinstance(rb, dict) else rb
    kinds = [s["kind"] for s in steps]

    # project → masters → derived → eligibility → board_video
    assert "project" in kinds
    assert "check_eligibility" in kinds
    i_proj = next(i for i, k in enumerate(kinds) if k == "project")
    last_master = max(i for i, k in enumerate(kinds) if k == "master")
    first_board = next(i for i, k in enumerate(kinds) if k == "board_video")
    i_elig = next(i for i, k in enumerate(kinds) if k == "check_eligibility")
    assert i_proj < last_master < i_elig < first_board
    if "derived" in kinds:
        first_derived = next(i for i, k in enumerate(kinds) if k == "derived")
        last_derived = max(i for i, k in enumerate(kinds) if k == "derived")
        assert last_master < first_derived
        assert last_derived < i_elig

    for s in steps:
        if s["kind"] == "board_video":
            assert s["params"]["duration"] <= 25
            assert s["params"].get("model") == "seedance-2.5" or "seedance" in str(
                s.get("surface", "")
            ).lower() or s.get("surface") in (
                "seedance-2.5",
                "cinema-studio",
            )
            sid = s["id"]
            deps = s.get("depends_on") or []
            assert deps, f"board step {sid} missing depends_on"
            # must pass eligibility; fixture boards with derived also depend on frames
            assert "check_eligibility" in deps, f"board {sid} missing eligibility dep"
            derived_steps = {x["id"]: x for x in steps if x["kind"] == "derived"}
            if derived_steps:
                assert any(d in derived_steps for d in deps) or any(
                    d.startswith("master_") for d in deps
                ), f"board {sid} deps {deps}"

        if s["kind"] == "derived":
            # attachments = from master files in order
            assert "attachments" in s
            assert len(s["attachments"]) >= 1

        if s["kind"] == "master":
            assert s["surface"] == "nano-banana-pro"

    # board prompt in runbook byte-equal to out/prompts/*.txt
    for s in steps:
        if s["kind"] == "board_video":
            # prompt should match board prompt file
            # extract board id from step
            bid = None
            for candidate in ("1A", "1B"):
                if candidate in s["id"] or candidate in s.get("save_as", ""):
                    bid = candidate
                    break
            assert bid is not None, s["id"]
            file_prompt = (out / "prompts" / f"{bid}.txt").read_text(encoding="utf-8")
            assert s["prompt"] == file_prompt


def test_runbook_md_exists_and_mentions_steps(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    md = (out / "runbook.md").read_text(encoding="utf-8")
    assert "nano-banana" in md.lower() or "Nano Banana" in md
    assert "1A" in md
    assert "seedance" in md.lower() or "Seedance" in md


def test_shotlist_html_self_contained_dark_copy_buttons(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    html = (out / "shotlist.html").read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in html or "<!doctype html>" in html.lower()
    assert "localStorage" in html
    assert "copy" in html.lower()
    assert "#0" in html or "background" in html  # dark theme markers
    assert "1A" in html
    assert "http://" not in html and "https://" not in html  # no external deps


def test_derived_asset_prompt_has_identity_lock(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1] = _ensure_derived_on_board(data["boards"][1], "1B")
    p = tmp_path / "der.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "assets" / "frame_1B_start.txt").read_text(encoding="utf-8")
    assert "unchanged" in text.lower()
    assert "Figure" in text or "figure" in text or "image" in text.lower()


def test_master_without_reference_is_t2i_template(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    text = (out / "prompts" / "assets" / "char_hero.txt").read_text(encoding="utf-8")
    # character sheet: multi-view
    assert "front" in text.lower() or "views" in text.lower() or "sheet" in text.lower()


def test_no_network_imports():
    """shotlist.py must not import network clients."""
    src = SHOTLIST.read_text(encoding="utf-8")
    banned = ["urllib", "requests", "http.client", "httpx", "aiohttp", "socket"]
    for b in banned:
        # allow comments mentioning them
        for line in src.splitlines():
            stripped = line.split("#")[0]
            if f"import {b}" in stripped or f"from {b}" in stripped:
                pytest.fail(f"network import found: {line}")


def test_run_higgsfield_sh_exists_and_is_dispatcher():
    sh = SKILL_ROOT / "scripts" / "run_higgsfield.sh"
    assert sh.is_file()
    text = sh.read_text(encoding="utf-8")
    # phase-2: patchright driver, not Codex
    assert "higgsfield_driver" in text
    assert "codex exec" not in text
    assert "runbook" in text.lower()
    # headful under Xvfb when DISPLAY is unset
    assert "xvfb-run" in text
    assert "DISPLAY" in text
    assert '"event":"complete"' in text.replace(" ", "") or '"event": "complete"' in text or (
        "event" in text and "complete" in text
    )
    assert "failure" in text or "failed" in text


def test_skill_md_step3_documents_patchright_driver():
    skill = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    assert "patchright" in skill.lower() or "higgsfield_driver" in skill
    assert "patchright-automation-spike" in skill
    assert "Codex executes the runbook" not in skill


# ---------------------------------------------------------------------------
# PART A — Codex review fixes
# ---------------------------------------------------------------------------


def test_duplicate_derived_id_across_boards_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0] = _ensure_derived_on_board(
        _strip_dialogue_for_fixed_duration(data["boards"][0]), "1A"
    )
    data["boards"][1] = _ensure_derived_on_board(data["boards"][1], "1B")
    # give board 1B the same derived id as 1A
    data["boards"][1]["derived"][0]["id"] = "frame_1A_start"
    data["boards"][1]["uses"] = [
        u if u != "frame_1B_start" else "frame_1A_start"
        for u in data["boards"][1]["uses"]
    ]
    p = tmp_path / "dup_derived.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "frame_1A_start" in r.stdout
    assert "DUP" in r.stdout.upper() or "duplicate" in r.stdout.lower()


def test_validation_total_no_traceback_on_string_duration(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["duration"] = "25"
    p = tmp_path / "str_dur.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "Traceback" not in r.stderr
    assert "Traceback" not in r.stdout
    assert "FAIL" in r.stdout
    assert "SCHEMA" in r.stdout or "duration" in r.stdout.lower()


def test_validation_total_non_mapping_asset_and_beat(tmp_path: Path):
    data = _load_fixture()
    data["assets"].append("not-a-mapping")
    data["boards"][1]["beats"].append("bad-beat")
    p = tmp_path / "bad_schema.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "Traceback" not in r.stderr
    assert "FAIL" in r.stdout


def test_build_skips_prompt_assembly_after_fatal_findings(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["duration"] = "25"
    p = tmp_path / "fatal.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 1
    assert "Traceback" not in r.stderr
    assert not (out / "prompts").exists() or not list((out / "prompts").rglob("*"))


def test_cinema_studio_runbook_surface_specific(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1]["surface"] = "cinema-studio"
    data["boards"][1]["duration"] = 12
    data["boards"][1]["beats"] = [
        {
            "t": "00-12",
            "shot": "medium, locked-off",
            "action": "Holds at island. End state: calm hold.",
        }
    ]
    p = tmp_path / "cs.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out), "--allow-unverified")
    # 12s cinema-studio is valid without allow, but allow is fine
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    board_steps = [s for s in rb["steps"] if s["kind"] == "board_video" and "1B" in s["id"]]
    assert board_steps, rb["steps"]
    s = board_steps[0]
    assert s["surface"] == "cinema-studio"
    # surface identifies the UI; model is what the operator verifies in the UI
    assert s["params"].get("model") == "Seedance 2.5"
    md = (out / "runbook.md").read_text(encoding="utf-8")
    # UI instructions must mention cinema studio path, not only Seedance 2.5 for that step
    assert "Cinema Studio" in md or "cinema-studio" in md or "cinema studio" in md.lower()


def test_acceptance_checks_match_declared_cast(tmp_path: Path):
    data = _load_fixture()
    data["assets"].append(
        {
            "id": "char_partner",
            "type": "character",
            "desc": "man mid-50s; short grey hair; navy knit",
            "reference": None,
            "prompt": None,
        }
    )
    data["boards"][0]["uses"].append("char_partner")
    data["boards"][0]["characters"] = "two people — woman and man"
    data["boards"][0]["locks"] = ["two people only", "one jar only"]
    p = tmp_path / "twochar.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    board_steps = [s for s in rb["steps"] if s["kind"] == "board_video" and "1A" in s["id"]]
    accept = " ".join(board_steps[0]["accept"]).lower()
    assert "one face only" not in accept
    assert "2" in accept or "two" in accept


def test_board_prompt_consistency_copies_master_desc(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1B.txt").read_text(encoding="utf-8")
    # canonical master desc anchors must appear
    assert "silver-streaked" in text or "soft square face" in text
    assert "DOURAVITA" in text or "matte white cylindrical" in text
    assert "subway tile" in text or "mid-century kitchen" in text


def test_derived_identity_lock_always_appended_despite_unchanged_word(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1] = _ensure_derived_on_board(data["boards"][1], "1B")
    # prompt mentions "unchanged" only for background — must still get face/logo lock
    data["boards"][1]["derived"][0]["prompt"] = (
        "Composite the person into the kitchen. Keep the background unchanged."
    )
    p = tmp_path / "unchanged.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "assets" / "frame_1B_start.txt").read_text(encoding="utf-8")
    low = text.lower()
    assert "face" in low or "logo" in low or "geometry" in low
    assert "preserve exactly" in low or "completely unchanged" in low


def test_runbook_attachments_match_prompt_image_order(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    prompt = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    board = next(s for s in rb["steps"] if s["kind"] == "board_video" and "1A" in s["id"])
    # Ledger lines: "@ImageN defines <role>." — order must match attachments
    ledger_slots = []
    for line in prompt.splitlines():
        m = re.match(r"(@Image\d+)\s+defines\s+", line.strip())
        if m:
            ledger_slots.append(m.group(1))
    assert ledger_slots, "no @Image ledger lines in prompt"
    atts = board["attachments"]
    assert len(atts) >= len(ledger_slots), f"fewer attachments {atts} than slots {ledger_slots}"
    # Image slots are 1-indexed in attachment order for image refs
    for i, slot in enumerate(ledger_slots):
        n = int(slot.replace("@Image", ""))
        assert n == i + 1, f"slot order {ledger_slots}"
        # each slot maps to the attachment at the same index
        assert n - 1 < len(atts), f"no attachment for {slot}"
        assert atts[n - 1], f"empty attachment for {slot}"
    # fixture 1A uses: char_hero, loc_kitchen → assets paths in that order
    assert "char_hero" in atts[0]
    assert "loc_kitchen" in atts[1]


def test_board_default_surface_is_cinema_studio(tmp_path: Path):
    """Boards that omit surface default to cinema-studio in ALL artifacts."""
    data = _load_fixture()
    for b in data["boards"]:
        b.pop("surface", None)
    p = tmp_path / "no_surface.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    boards = [s for s in rb["steps"] if s["kind"] == "board_video"]
    assert boards
    for s in boards:
        assert s["surface"] == "cinema-studio", s["id"]
        assert s["params"].get("model") == "Seedance 2.5"
    # manifest + html must use the same default (not seedance-2.5)
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    for bid, bmeta in (manifest.get("boards") or {}).items():
        assert bmeta.get("surface") == "cinema-studio", bid
    html = (out / "shotlist.html").read_text(encoding="utf-8")
    assert "cinema-studio" in html
    # when surface omitted, html must not label boards as seedance-2.5
    assert "seedance-2.5" not in html


def test_prompts_have_no_logical_asset_id_tags(tmp_path: Path):
    """ACTIVE REFERENCES / figure headers / char anchors must not leak @asset_id."""
    data = _load_fixture()
    data["boards"][1] = _ensure_derived_on_board(data["boards"][1], "1B")
    p = tmp_path / "no_at_id.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout

    board_prompt = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    # ACTIVE REFERENCES lines: slot + role only — no / @uid, no file path
    in_active = False
    for line in board_prompt.splitlines():
        if line.strip() == "ACTIVE REFERENCES":
            in_active = True
            continue
        if in_active:
            if not line.strip() or line.startswith("Do not inherit"):
                break
            assert " / @" not in line, line
            assert "assets/" not in line, line
            assert "defines" in line, line
            # no logical master id as @tag on the ledger line
            assert not re.search(r"/ @\w+", line), line

    # Character anchor lines keep meaning without @cid tag
    assert "100% matches the reference" in board_prompt
    assert not re.search(
        r"^@char_\w+:", board_prompt, re.M
    ), "character anchor must not start with @cid:"

    derived = (out / "prompts" / "assets" / "frame_1B_start.txt").read_text(
        encoding="utf-8"
    )
    # Figure headers: role + desc only, no @master_id
    assert re.search(r"Figure \d+", derived)
    assert not re.search(r"Figure \d+\s*=\s*@\w+", derived), derived


LOGICAL_ASSET_AT_RE = re.compile(r"@[a-z]+_[a-z0-9_]+")


def test_example_board_prompts_have_no_logical_asset_ids(tmp_path: Path):
    """Board prompts must not emit @char_x / @loc_x / @prod_x — only @ImageN slots."""
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    board_files = sorted((out / "prompts").glob("*.txt"))
    assert board_files, "expected board prompt files"
    for path in board_files:
        text = path.read_text(encoding="utf-8")
        hits = LOGICAL_ASSET_AT_RE.findall(text)
        assert hits == [], f"{path.name} still has logical @ids: {hits}"
        # slots stay
        assert "@Image" in text or "ACTIVE REFERENCES" in text


def test_character_refs_use_person_in_image_n(tmp_path: Path):
    """Acting / performance / voice / identity use 'the person in Image N'."""
    data = _load_fixture()
    data["boards"][0]["acting"] = (
        "@char_hero — calm curiosity; wants the jar label readable; micro half-smile."
    )
    p = tmp_path / "person_ref.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "the person in Image 1" in text
    assert "performance:" in text
    assert "voice (verbatim):" in text
    assert "(character):" in text
    assert "(location):" in text
    # non-character identity drops @uid only
    assert not re.search(r"@loc_\w+", text)
    assert not re.search(r"@char_\w+", text)
    assert not re.search(r"@prod_\w+", text)


def test_example_project_boards_use_cinema_studio():
    data = _load_fixture()
    for b in data["boards"]:
        assert b.get("surface") == "cinema-studio", b.get("id")


def test_acting_accepts_any_resolved_character_ref(tmp_path: Path):
    """With two characters, acting that already starts with the SECOND ref must not get Image 1 prepended."""
    data = _load_fixture()
    data["assets"].append(
        {
            "id": "char_guest",
            "type": "character",
            "desc": "man mid-50s; short grey hair; navy polo",
            "reference": None,
            "prompt": None,
            "voice": "low calm register",
        }
    )
    data["boards"][0]["uses"] = ["char_hero", "char_guest", "loc_kitchen"]
    data["boards"][0]["acting"] = (
        "the person in Image 2 — calm curiosity; glances at the guest."
    )
    data["boards"][0]["characters"] = "two people"
    p = tmp_path / "two_char.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    acting_line = next(
        ln for ln in text.splitlines() if ln.startswith("Acting: the person")
    )
    # must NOT double-prefix with Image 1
    assert acting_line.startswith("Acting: the person in Image 2")
    assert "the person in Image 1 — the person in Image 2" not in acting_line


def test_multi_character_speech_uses_person_in_image_n(tmp_path: Path):
    """Dialogue boards must bind speech/anchors to Image N, not bare 'hero says'."""
    data = _load_fixture()
    data["assets"].append(
        {
            "id": "char_guest",
            "type": "character",
            "desc": "man mid-50s; short grey hair; navy polo",
            "reference": None,
            "voice": "low calm",
        }
    )
    data["boards"][0]["uses"] = ["char_hero", "char_guest", "loc_kitchen"]
    data["boards"][0]["characters"] = "two people"
    data["boards"][0]["dialogue"] = [
        {
            "character": "char_guest",
            "line": "Oi.",
            "action": "nod",
            "reaction": "smile",
        }
    ]
    data["boards"][0].pop("duration", None)
    data["boards"][0]["action"] = "Guest speaks. End state: hold."
    data["boards"][0].pop("beats", None)
    p = tmp_path / "speech_img.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    # guest is Image 2 in uses order
    assert "the person in Image 2 says" in text
    assert "the person in Image 1" in text  # anchors for both
    assert "the person in Image 2" in text
    # no bare "guest says" / "hero says" without Image mapping
    assert not re.search(r"^(hero|guest) says", text, re.M)
    assert "100% matches the reference" in text


def test_logical_id_substitution_is_token_safe(tmp_path: Path):
    """@char_ann must not match inside @char_anna."""
    data = _load_fixture()
    data["assets"] = [
        {
            "id": "char_ann",
            "type": "character",
            "desc": "woman A short bob",
            "reference": None,
            "voice": "soft",
        },
        {
            "id": "char_anna",
            "type": "character",
            "desc": "woman B long hair",
            "reference": None,
            "voice": "warm",
        },
        data["assets"][2],  # loc_kitchen
    ]
    # only board 1A — drop 1B so unknown-asset FAILs do not block build
    data["boards"] = [data["boards"][0]]
    data["boards"][0]["uses"] = ["char_ann", "char_anna", "loc_kitchen"]
    data["boards"][0]["acting"] = "@char_anna — leads; @char_ann listens."
    data["boards"][0]["characters"] = "two women"
    data["boards"][0]["dialogue"] = [
        {"character": "char_anna", "line": "Oi.", "action": "nod", "reaction": "smile"}
    ]
    data["boards"][0].pop("duration", None)
    data["boards"][0]["action"] = "Speaks. End state: hold."
    data["boards"][0].pop("beats", None)
    p = tmp_path / "ann_anna.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    acting_line = next(
        ln for ln in text.splitlines() if ln.startswith("Acting: the person")
    )
    # Image 1 = char_ann, Image 2 = char_anna (uses order)
    assert "the person in Image 2 — leads" in acting_line
    assert "the person in Image 1 listens" in acting_line
    assert "@char_ann" not in text
    assert "@char_anna" not in text


def test_missing_beat_shot_or_action_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1]["beats"][0].pop("shot")
    data["boards"][1]["beats"][1]["action"] = "   "
    p = tmp_path / "empty_beat.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "SCHEMA" in r.stdout or "shot" in r.stdout.lower() or "action" in r.stdout.lower()


def test_output_dir_honored_in_runbook_paths(tmp_path: Path):
    """Paths are relative to the -o root (assets/, renders/) so operators
    resolve against the chosen directory; absolute -o parent is not embedded
    (keeps determinism). Files are written under the real -o tree.
    """
    out = tmp_path / "custom_out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    assert (out / "runbook.json").is_file()
    assert (out / "prompts" / "1A.txt").is_file()
    assert (out / "state.json").is_file()
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    for s in rb["steps"]:
        if s["kind"] in ("master", "derived"):
            assert s["save_as"].startswith("assets/")
            assert s["save_as"].endswith(".png")
        if s["kind"] == "board_video":
            assert s["save_as"].startswith("renders/")
            assert s["save_as"].endswith(".mp4")
        for att in s.get("attachments") or []:
            if att.endswith(".png") and "refs/" not in att:
                assert att.startswith("assets/")


def test_board_depends_on_used_masters(tmp_path: Path):
    data = _load_fixture()
    # board uses masters directly without covering all via derived-only path
    # fixture already uses char/prod/loc + derived; ensure master deps present
    p = tmp_path / "deps.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    board = next(s for s in rb["steps"] if s["kind"] == "board_video" and "1A" in s["id"])
    deps = board["depends_on"]
    # must depend on masters (reuse:master) and eligibility
    assert any("master_char_hero" in d or d.startswith("master_") for d in deps)
    assert "check_eligibility" in deps


def test_clipboard_fallback_in_html(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    html = (out / "shotlist.html").read_text(encoding="utf-8")
    assert "clipboard" in html.lower()
    # must handle missing clipboard API or rejection
    assert "catch" in html or "execCommand" in html or "fallback" in html.lower()


# ---------------------------------------------------------------------------
# PART B — template refinements
# ---------------------------------------------------------------------------


def test_prompt_has_no_generation_mode_or_duration_lines(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "Generation mode:" not in text
    assert not any(
        ln.strip().startswith("Duration:") for ln in text.splitlines()
    )
    # runbook still carries UI params
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    board = next(s for s in rb["steps"] if s["kind"] == "board_video" and "1B" in s["id"])
    assert board["params"].get("duration") == 25
    board_a = next(s for s in rb["steps"] if s["kind"] == "board_video" and "1A" in s["id"])
    assert 4 <= board_a["params"].get("duration") <= 25


def test_format_line_single_continuous_take(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "Single continuous take" in text
    assert "Real-time motion" in text


def test_multi_shot_without_cuts_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1]["format"] = "multi-shot"
    # beats lack cut type
    p = tmp_path / "multi.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "cut" in r.stdout.lower() or "multi" in r.stdout.lower()


def test_banned_context_phrases_fail(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1]["beats"][0]["action"] = (
        "Continues from previous shot. End state: still."
    )
    p = tmp_path / "banned.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout


def test_age_marker_warns_when_character_has_master(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["characters"] = "one woman — 55 years old; silver bob"
    p = tmp_path / "age.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0  # WARN only
    assert "WARN" in r.stdout
    assert "age" in r.stdout.lower() or "years" in r.stdout.lower()


def test_optics_mm_fstop_warns(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1]["beats"][0]["shot"] = "medium close-up, 85mm, f/1.4, locked-off"
    p = tmp_path / "optics.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0
    assert "WARN" in r.stdout
    assert "mm" in r.stdout.lower() or "optics" in r.stdout.lower() or "f/" in r.stdout.lower()


def test_style_prefix_drops_shutter_and_fps(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "180" not in text or "shutter" not in text.lower()
    # stronger: neither phrase present in default prefix region
    assert "180° shutter" not in text
    assert "24fps" not in text


def test_derived_change_preserve_blocks(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1] = _ensure_derived_on_board(data["boards"][1], "1B")
    p = tmp_path / "der.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "assets" / "frame_1B_start.txt").read_text(encoding="utf-8")
    assert "CHANGE:" in text
    assert "PRESERVE EXACTLY:" in text


def test_character_master_studio_photographs_phrasing(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    text = (out / "prompts" / "assets" / "char_hero.txt").read_text(encoding="utf-8")
    assert "studio photograph" in text.lower() or "same real person" in text.lower()
    # headless full-body panel guidance
    assert "headless" in text.lower() or "without face" in text.lower() or "face only" in text.lower()


def test_illustration_trigger_warns_on_asset_prompt(tmp_path: Path):
    data = _load_fixture()
    data["assets"][0]["prompt"] = (
        "A painterly illustration character reference sheet of a woman."
    )
    p = tmp_path / "illust.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0
    assert "WARN" in r.stdout


def test_asset_surface_and_voice_acting_fields(tmp_path: Path):
    data = _load_fixture()
    data["assets"][0]["surface"] = "soul-2.0"
    data["assets"][0]["voice"] = "warm mid register, slight southern Brazilian lilt"
    data["boards"][0]["acting"] = (
        "@char_hero — calm curiosity; wants the jar label readable; micro half-smile."
    )
    data["boards"][0]["audio"] = "dialogue: she says 'Pronto.' soft room tone"
    data["boards"][0]["dialogue"] = [
        {"character": "char_hero", "line": "Pronto.", "action": "small nod", "reaction": "eyes soften"}
    ]
    # short line → drop fixed 25s; speech drives duration (ITEM 16)
    data["boards"][0].pop("duration", None)
    data["boards"][0]["action"] = "Speaks once, small nod. End state: soft eyes."
    data["boards"][0].pop("beats", None)
    p = tmp_path / "voice.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    board = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "warm mid register" in board
    assert "Pronto." in board
    assert "the person in Image" in board
    assert not re.search(r"@char_\w+", board)
    assert "Dialogue language: Brazilian Portuguese." in board
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    master = next(s for s in rb["steps"] if s["id"] == "master_char_hero")
    assert master["surface"] == "soul-2.0"
    md = (out / "runbook.md").read_text(encoding="utf-8")
    assert "Soul" in md or "soul" in md


def test_dialogue_without_voice_warns(tmp_path: Path):
    data = _load_fixture()
    data["assets"][0]["voice"] = None  # fixture ships with voice; clear it
    data["boards"][0]["dialogue"] = [
        {"character": "char_hero", "line": "Olá.", "action": "nods", "reaction": "soft eyes"}
    ]
    data["boards"][0]["audio"] = "she says Olá"
    # short line cannot sit on fixed 25s — auto-duration path
    data["boards"][0].pop("duration", None)
    data["boards"][0]["action"] = "Nods while speaking. End state: soft eyes."
    data["boards"][0].pop("beats", None)
    p = tmp_path / "novoice.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0
    assert "WARN" in r.stdout
    assert "voice" in r.stdout.lower()


def test_asset_prompt_over_2000_chars_warns(tmp_path: Path):
    data = _load_fixture()
    data["assets"][0]["prompt"] = "x" * 2001
    p = tmp_path / "long.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0
    assert "WARN" in r.stdout
    assert "2000" in r.stdout or "length" in r.stdout.lower() or "chars" in r.stdout.lower()


def test_word_budget_from_meta(tmp_path: Path):
    data = _load_fixture()
    data["meta"]["word_budget"] = [10, 20]
    p = tmp_path / "budget.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    # fixture boards are long → WARN outside 10-20
    assert "WARN" in r.stdout
    assert "word" in r.stdout.lower() or "10" in r.stdout or "20" in r.stdout


def test_scene_context_exact_n_characters(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "EXACT" in text and "CHARACTER" in text.upper()
    assert "NO DUPLICATE" in text.upper()


def test_opener_wide_default_in_first_beat(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    text = (out / "prompts" / "1B.txt").read_text(encoding="utf-8")
    # non-talking-head first beat should mention ~1s wide / position fix
    assert "1s" in text or "~1" in text or "position" in text.lower() or "wide" in text.lower()


def test_audio_line_sfx_only_no_music_when_no_track(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "SFX only" in text
    assert "No music" in text


def test_state_json_has_takes_counter(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    state = json.loads((out / "state.json").read_text(encoding="utf-8"))
    assert state
    # per-step takes
    sample = next(v for v in state.values() if isinstance(v, dict) and "takes" in v)
    assert "takes" in sample
    assert sample["takes"] == 0


def test_runbook_retake_circuit_breaker_note(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    md = (out / "runbook.md").read_text(encoding="utf-8")
    assert "10-15" in md or "simplify" in md.lower()


# ---------------------------------------------------------------------------
# PART C — second Codex review fixes
# ---------------------------------------------------------------------------


def test_rebuild_preserves_state_for_unchanged_steps(tmp_path: Path):
    """Rebuild must keep status/takes/notes for steps whose prompt/params/attachments
    did not change; only reset changed step IDs (or all with --reset-state)."""
    out = tmp_path / "out"
    r1 = _run("build", str(FIXTURE), "-o", str(out))
    assert r1.returncode == 0, r1.stderr + r1.stdout
    state_path = out / "state.json"
    state = json.loads(state_path.read_text(encoding="utf-8"))
    # mark a master and a board as done with takes/notes
    master_id = next(k for k in state if k.startswith("master_"))
    board_id = next(k for k in state if k.startswith("board_"))
    state[master_id]["status"] = "done"
    state[master_id]["takes"] = 3
    state[master_id]["note"] = "accepted take"
    state[master_id]["output_file"] = "assets/char_hero.png"
    state[board_id]["status"] = "failed"
    state[board_id]["takes"] = 7
    state[board_id]["note"] = "identity drift"
    state_path.write_text(json.dumps(state, sort_keys=True, indent=2) + "\n", encoding="utf-8")

    r2 = _run("build", str(FIXTURE), "-o", str(out))
    assert r2.returncode == 0, r2.stderr + r2.stdout
    state2 = json.loads(state_path.read_text(encoding="utf-8"))
    assert state2[master_id]["status"] == "done"
    assert state2[master_id]["takes"] == 3
    assert state2[master_id]["note"] == "accepted take"
    assert state2[master_id]["output_file"] == "assets/char_hero.png"
    assert state2[board_id]["status"] == "failed"
    assert state2[board_id]["takes"] == 7
    assert state2[board_id]["note"] == "identity drift"


def test_rebuild_resets_changed_step_and_reset_state_flag(tmp_path: Path):
    out = tmp_path / "out"
    data = _load_fixture()
    data["boards"][1] = _ensure_derived_on_board(data["boards"][1], "1B")
    p = tmp_path / "proj.yaml"
    _write_yaml(p, data)
    r1 = _run("build", str(p), "-o", str(out))
    assert r1.returncode == 0, r1.stderr + r1.stdout
    state = json.loads((out / "state.json").read_text(encoding="utf-8"))
    derived_id = next(k for k in state if k.startswith("derived_frame_1B"))
    board_id = next(k for k in state if "board_1B" in k)
    for sid in (derived_id, board_id):
        state[sid]["status"] = "done"
        state[sid]["takes"] = 5
        state[sid]["note"] = "ok"
    (out / "state.json").write_text(
        json.dumps(state, sort_keys=True, indent=2) + "\n", encoding="utf-8"
    )

    # change only board 1B derived prompt → that derived + board should reset
    data["boards"][1]["derived"][0]["prompt"] = (
        data["boards"][1]["derived"][0]["prompt"] + " Slightly tighter framing."
    )
    _write_yaml(p, data)
    r2 = _run("build", str(p), "-o", str(out))
    assert r2.returncode == 0, r2.stderr + r2.stdout
    state2 = json.loads((out / "state.json").read_text(encoding="utf-8"))
    assert state2[derived_id]["status"] == "pending"
    assert state2[derived_id]["takes"] == 0
    assert state2[board_id]["status"] == "pending" or state2[derived_id]["status"] == "pending"
    # explicit --reset-state wipes everything
    state2[derived_id]["status"] = "done"
    state2[derived_id]["takes"] = 9
    (out / "state.json").write_text(
        json.dumps(state2, sort_keys=True, indent=2) + "\n", encoding="utf-8"
    )
    r3 = _run("build", str(p), "-o", str(out), "--reset-state")
    assert r3.returncode == 0, r3.stderr + r3.stdout
    state3 = json.loads((out / "state.json").read_text(encoding="utf-8"))
    step_entries = [v for v in state3.values() if isinstance(v, dict) and "status" in v]
    assert step_entries, state3
    assert all(v["status"] == "pending" for v in step_entries)
    assert all(v["takes"] == 0 for v in step_entries)
    assert "project_url" in state3


def test_cinema_studio_derived_uses_image_tab_not_elements(tmp_path: Path):
    """Field-verified: assets generate in project Image tab (1/4, 2K), not Save to Elements.

    Generation is the step UI path itself — post_actions are record/reuse only.
    """
    data = _load_fixture()
    data["boards"][1] = _ensure_derived_on_board(data["boards"][1], "1B")
    data["boards"][1]["surface"] = "cinema-studio"
    data["boards"][1]["duration"] = 12
    data["boards"][1]["beats"] = [
        {
            "t": "00-12",
            "shot": "medium, locked-off",
            "action": "Holds at island. End state: calm hold.",
        }
    ]
    p = tmp_path / "cs.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    md = (out / "runbook.md").read_text(encoding="utf-8")
    derived = next(s for s in rb["steps"] if s["id"] == "derived_frame_1B_start")
    post = derived.get("post_actions") or []
    # generation language belongs in UI path, not post-generation actions
    assert not any("Generate in project Image tab" in str(x) for x in post), derived
    assert not any(str(x).strip() == "Save to Elements" for x in post), derived
    assert "Image tab" in md or "Nano Banana" in md
    master = next(s for s in rb["steps"] if s["kind"] == "master")
    mpost = master.get("post_actions") or []
    assert not any("Generate in project Image tab" in str(x) for x in mpost), master
    assert not any(str(x).strip() == "Save to Elements" for x in mpost)


def test_edit_modes_require_source_video_not_motion(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1]["mode"] = "EXTEND"
    p = tmp_path / "extend_no_vid.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "video" in r.stdout.lower() or "EXTEND" in r.stdout or "source" in r.stdout.lower()

    # motion-only must still FAIL (camera guidance ≠ source video)
    data["assets"].append(
        {
            "id": "motion_cam",
            "type": "motion",
            "desc": "slow dolly reference",
            "reference": "refs/motion_cam.mp4",
            "prompt": None,
        }
    )
    data["boards"][1]["uses"] = list(data["boards"][1]["uses"]) + ["motion_cam"]
    p2 = tmp_path / "extend_motion.yaml"
    _write_yaml(p2, data)
    r2 = _run("validate", str(p2))
    assert r2.returncode == 1
    assert "FAIL" in r2.stdout

    # video_ source asset passes validation and is addressed as @Video1 in prompt
    data["assets"].append(
        {
            "id": "video_source",
            "type": "video",
            "desc": "prior take to extend",
            "reference": "refs/prior_take.mp4",
            "prompt": None,
        }
    )
    data["boards"][1]["uses"] = [
        "video_source",
        "char_hero",
        "prod_creatine",
        "loc_kitchen",
    ]
    p3 = tmp_path / "extend_ok.yaml"
    _write_yaml(p3, data)
    out = tmp_path / "out"
    r3 = _run("build", str(p3), "-o", str(out))
    assert r3.returncode == 0, r3.stderr + r3.stdout
    text = (out / "prompts" / "1B.txt").read_text(encoding="utf-8")
    assert "@Video1" in text
    assert "source video" in text.lower() or "video_source" in text


def test_zero_cast_emits_exact_0_faces(tmp_path: Path):
    data = _load_fixture()
    # product/location only — no character assets; no dialogue
    data["boards"][1]["uses"] = ["prod_creatine", "loc_kitchen"]
    data["boards"][1]["derived"] = []
    data["boards"][1]["characters"] = None
    data["boards"][1]["locks"] = ["one jar only", "empty kitchen"]
    p = tmp_path / "no_cast.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1B.txt").read_text(encoding="utf-8")
    assert "EXACT 0" in text
    assert "face" in text.lower() or "no people" in text.lower() or "CHARACTER" in text
    assert "EXACT 1 CHARACTER" not in text
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    board = next(s for s in rb["steps"] if s["kind"] == "board_video" and "1B" in s["id"])
    accept = " ".join(board["accept"]).lower()
    assert "0 face" in accept or "no people" in accept or "no person" in accept


def test_runbook_state_path_is_relative_not_hardcoded_out(tmp_path: Path):
    out = tmp_path / "custom_out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    md = (out / "runbook.md").read_text(encoding="utf-8")
    # must not hard-code out/state.json when the real root may differ
    assert "out/state.json" not in md
    assert "state.json" in md


def test_unknown_board_surface_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["surface"] = "seedance-typo"
    p = tmp_path / "bad_surface.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "surface" in r.stdout.lower()


def test_empty_derived_prompt_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][1] = _ensure_derived_on_board(data["boards"][1], "1B")
    data["boards"][1]["derived"][0]["prompt"] = "   "
    p = tmp_path / "empty_derived.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "prompt" in r.stdout.lower() or "derived" in r.stdout.lower()

    data["boards"][1]["derived"][0].pop("prompt", None)
    p2 = tmp_path / "missing_derived.yaml"
    _write_yaml(p2, data)
    r2 = _run("validate", str(p2))
    assert r2.returncode == 1
    assert "FAIL" in r2.stdout


def test_beats_out_of_chronological_order_fail(tmp_path: Path):
    data = _load_fixture()
    # cover full duration but swapped order
    data["boards"][1]["beats"] = [
        {
            "t": "17-25",
            "shot": "medium, locked-off",
            "action": "Later beat. End state: smile.",
        },
        {
            "t": "00-08",
            "shot": "medium wide, locked-off",
            "action": "First beat. End state: hand on counter.",
        },
        {
            "t": "08-17",
            "shot": "medium, locked-off",
            "action": "Middle. End state: jar held.",
        },
    ]
    p = tmp_path / "unordered_beats.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "order" in r.stdout.lower() or "chronolog" in r.stdout.lower() or "beat" in r.stdout.lower()


def test_board_order_numeric_then_suffix(tmp_path: Path):
    data = _load_fixture()
    # keep 1A, add 2A and 10A — lex sort would put 10A before 2A
    base = _strip_dialogue_for_fixed_duration(data["boards"][1])
    b2 = json.loads(json.dumps(base))
    b2["id"] = "2A"
    b2 = _ensure_derived_on_board(b2, "2A")
    b10 = json.loads(json.dumps(base))
    b10["id"] = "10A"
    b10 = _ensure_derived_on_board(b10, "10A")
    # drop 1B to simplify; order among 1A, 10A, 2A must be 1A, 2A, 10A
    data["boards"] = [data["boards"][0], b10, b2]
    p = tmp_path / "order.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    board_steps = [s["id"] for s in rb["steps"] if s["kind"] == "board_video"]
    assert board_steps == ["board_1A", "board_2A", "board_10A"], board_steps
    html = (out / "shotlist.html").read_text(encoding="utf-8")
    i1 = html.find('data-id="1A"')
    i2 = html.find('data-id="2A"')
    i10 = html.find('data-id="10A"')
    assert i1 != -1 and i2 != -1 and i10 != -1
    assert i1 < i2 < i10, (i1, i2, i10)


def test_derived_from_non_visual_master_fails(tmp_path: Path):
    data = _load_fixture()
    data["assets"].append(
        {
            "id": "audio_room",
            "type": "audio",
            "desc": "room tone bed",
            "reference": "refs/room.wav",
            "prompt": None,
        }
    )
    data["boards"][1] = _ensure_derived_on_board(data["boards"][1], "1B")
    data["boards"][1]["derived"][0]["from"] = ["char_hero", "audio_room"]
    p = tmp_path / "nonvis.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "audio_room" in r.stdout
    assert (
        "non-visual" in r.stdout.lower()
        or "audio" in r.stdout.lower()
        or "motion" in r.stdout.lower()
        or "visual" in r.stdout.lower()
    )


# ---------------------------------------------------------------------------
# Field-verified fix map (teste-forca-movimento-aprendizados.md)
# ---------------------------------------------------------------------------


def _minimal_masters() -> list:
    return [
        {
            "id": "char_paulo",
            "type": "character",
            "desc": "man mid-60s; short grey hair; navy polo; warm smile",
            "reference": None,
            "prompt": None,
            "voice": "warm mid register Brazilian Portuguese",
        },
        {
            "id": "loc_studio",
            "type": "location",
            "desc": "clean webinar studio; soft key light; blurred bookshelf",
            "reference": None,
            "prompt": None,
        },
    ]


def _dialogue_project(
    *,
    line: str,
    pace: str = "normal",
    duration=None,
    beats=None,
    action: str | None = None,
    talking_head: bool = True,
    surface: str = "cinema-studio",
    reuse: str = "master",
    speech_rate_wps=None,
) -> dict:
    board: dict = {
        "id": "1A",
        "mode": "R2V",
        "surface": surface,
        "reuse": reuse,
        "pace": pace,
        "uses": ["char_paulo", "loc_studio"],
        "characters": "one man — short grey hair; navy polo",
        "scene": "Webinar studio. Man speaks to camera.",
        "locks": ["one man only", "navy polo unchanged"],
        "dialogue": [
            {
                "character": "char_paulo",
                "line": line,
                "action": "holds eye contact",
                "reaction": "slight nod",
            }
        ],
        "audio": "spoken dialogue only",
    }
    if talking_head:
        board["talking_head"] = True
    if duration is not None:
        board["duration"] = duration
    if beats is not None:
        board["beats"] = beats
    if action is not None:
        board["action"] = action
    meta: dict = {
        "title": "Speech duration test",
        "aspect_ratio": "16:9",
        "platform": "higgsfield",
    }
    if speech_rate_wps is not None:
        meta["speech_rate_wps"] = speech_rate_wps
    return {"meta": meta, "style_prefix": null_style(), "assets": _minimal_masters(), "boards": [board]}


def null_style() -> None:
    return None


def test_reuse_master_default_no_derived_steps(tmp_path: Path):
    """Boards default to reuse:master — no derived step unless opt-in."""
    data = {
        "meta": {
            "title": "Reuse master",
            "aspect_ratio": "16:9",
            "platform": "higgsfield",
        },
        "style_prefix": None,
        "assets": _minimal_masters(),
        "boards": [
            {
                "id": "1A",
                "duration": 8,
                "mode": "R2V",
                "surface": "cinema-studio",
                "uses": ["char_paulo", "loc_studio"],
                "characters": "one man",
                "scene": "Studio hold.",
                "locks": ["one man only"],
                "beats": [
                    {
                        "t": "00-08",
                        "shot": "medium, locked-off",
                        "action": "Looks at camera. End state: calm hold.",
                    }
                ],
                "audio": "room tone; no dialogue",
            }
        ],
    }
    p = tmp_path / "reuse.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    assert not any(s["kind"] == "derived" for s in rb["steps"]), rb["steps"]
    board = next(s for s in rb["steps"] if s["kind"] == "board_video")
    # only two master attachments — no frame_*
    assert len(board["attachments"]) == 2
    assert all("frame_" not in a for a in board["attachments"])
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "frame_" not in text
    assert "@Image3" not in text
    assert "Image 3" not in text
    # ledger has Image1 and Image2 only
    assert "@Image1" in text and "@Image2" in text


def test_prompt_never_mentions_unattached_image(tmp_path: Path):
    data = _dialogue_project(
        line="Olá, bem-vindo ao protocolo de força e movimento.",
        action="Speaks to camera continuously. End state: calm hold.",
    )
    p = tmp_path / "attach.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "NEEDS_REFERENCE" not in text or text.count("@Image") <= 2
    # must not invent a third attachment slot
    assert "@Image3" not in text
    assert "frame_" not in text


def test_runbook_project_first_and_eligibility(tmp_path: Path):
    data = _dialogue_project(
        line="Hoje vamos treinar com segurança e consistência.",
        action="Speaks to camera. End state: calm hold.",
    )
    p = tmp_path / "rb.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    kinds = [s["kind"] for s in rb["steps"]]
    assert "project" in kinds
    assert "check_eligibility" in kinds
    # project-first before masters; eligibility after assets, before first board video
    i_proj = next(i for i, k in enumerate(kinds) if k == "project")
    i_master = next(i for i, k in enumerate(kinds) if k == "master")
    i_elig = next(i for i, k in enumerate(kinds) if k == "check_eligibility")
    i_board = next(i for i, k in enumerate(kinds) if k == "board_video")
    assert i_proj < i_master < i_elig < i_board
    # only one eligibility step
    assert kinds.count("check_eligibility") == 1
    masters = [s for s in rb["steps"] if s["kind"] == "master"]
    md = (out / "runbook.md").read_text(encoding="utf-8")
    for m in masters:
        post = m.get("post_actions") or []
        # Generation is the step itself (UI path); post_actions = record/reuse only
        assert not any("Generate in project Image tab" in str(x) for x in post), m
        assert not any(str(x).strip() == "Save to Elements" for x in post), m
    assert "Image tab" in md or "Nano Banana" in md
    assert "Unlimited" in md and ("1 job" in md.lower() or "one job" in md.lower() or "1 job" in md)
    assert "NSFW" in md or "benign" in md.lower()
    assert "textbox" in md.lower() or "role=\"textbox\"" in md or "second" in md.lower()
    assert "aria-checked" in md
    state = json.loads((out / "state.json").read_text(encoding="utf-8"))
    assert "project_url" in state
    # asset_name_in_ui on asset steps
    master_sid = next(s["id"] for s in rb["steps"] if s["kind"] == "master")
    assert "asset_name_in_ui" in state[master_sid]


def test_dialogue_emits_brazilian_portuguese_formula(tmp_path: Path):
    line = "Olá, bem-vindo. Hoje falamos de força e movimento com segurança."
    data = _dialogue_project(
        line=line,
        action="Speaks to camera. End state: calm hold.",
    )
    p = tmp_path / "speech.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "Dialogue language: Brazilian Portuguese." in text
    assert "says in natural, conversational Brazilian Portuguese:" in text
    assert "{" + line + "}" in text or f"{{{line}}}" in text
    assert "neutral Brazilian Portuguese accent" in text
    assert "NOT European Portuguese" in text
    assert "no foreign accent" in text.lower() or "NOT European" in text


def test_talking_head_speech_only_and_no_dead_air(tmp_path: Path):
    data = _dialogue_project(
        line="Treine com calma e mantenha a respiração estável durante o movimento.",
        action="Speaks continuously to camera. End state: calm hold.",
    )
    p = tmp_path / "th.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    low = text.lower()
    assert "no chat" in low or "without chat" in low
    assert "caption" in low
    assert "subtitle" in low
    assert "slide" in low or "on-screen text" in low
    assert "speaks continuously" in low
    assert "no dead air" in low


def test_pace_maps_to_delivery_descriptor(tmp_path: Path):
    for pace, needle in [
        ("slow", "calm, measured delivery"),
        ("normal", "natural, conversational rhythm"),
        ("fast", "brisk, energetic delivery, no long pauses"),
    ]:
        data = _dialogue_project(
            line="Um dois três quatro cinco seis sete oito nove dez.",
            pace=pace,
            action="Speaks. End state: hold.",
        )
        p = tmp_path / f"pace_{pace}.yaml"
        _write_yaml(p, data)
        out = tmp_path / f"out_{pace}"
        r = _run("build", str(p), "-o", str(out))
        assert r.returncode == 0, r.stderr + r.stdout
        text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
        assert needle in text, (pace, text)


def test_auto_duration_computed_from_dialogue(tmp_path: Path):
    # 12 words → normal mid 2.7 → round(12/2.7)+1 = round(4.44)+1 = 4+1 = 5
    line = "um dois três quatro cinco seis sete oito nove dez onze doze"
    data = _dialogue_project(
        line=line,
        pace="normal",
        action="Speaks. End state: hold.",
    )
    assert "duration" not in data["boards"][0]
    p = tmp_path / "auto.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    board = next(s for s in rb["steps"] if s["kind"] == "board_video")
    words = len(line.split())
    expected = max(4, min(25, round(words / 2.7) + 1))
    assert board["params"]["duration"] == expected
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert f"Duration {expected}s" in text or f"{expected}s" in text


def test_auto_duration_deterministic(tmp_path: Path):
    line = "Hoje vamos falar sobre o protocolo completo de força e movimento com atenção."
    data = _dialogue_project(
        line=line,
        pace="normal",
        action="Speaks. End state: hold.",
    )
    p = tmp_path / "det.yaml"
    _write_yaml(p, data)
    out1 = tmp_path / "o1"
    out2 = tmp_path / "o2"
    assert _run("build", str(p), "-o", str(out1)).returncode == 0
    assert _run("build", str(p), "-o", str(out2)).returncode == 0
    d1 = json.loads((out1 / "runbook.json").read_text())["steps"]
    d2 = json.loads((out2 / "runbook.json").read_text())["steps"]
    b1 = next(s for s in d1 if s["kind"] == "board_video")["params"]["duration"]
    b2 = next(s for s in d2 if s["kind"] == "board_video")["params"]["duration"]
    assert b1 == b2
    # full prompt byte-identical
    assert (out1 / "prompts" / "1A.txt").read_bytes() == (
        out2 / "prompts" / "1A.txt"
    ).read_bytes()


def test_dialogue_too_long_for_25s_fails_split(tmp_path: Path):
    # normal mid 2.7: need round(w/2.7)+1 > 25 → w/2.7 > 24 → w > 64.8 → 70 words
    words = " ".join(f"palavra{i}" for i in range(70))
    data = _dialogue_project(
        line=words,
        pace="normal",
        action="Speaks. End state: hold.",
    )
    p = tmp_path / "long.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "split" in r.stdout.lower() or "divida" in r.stdout.lower() or "25" in r.stdout


def test_explicit_duration_speech_band_fail(tmp_path: Path):
    # 25s normal band 60-75 words; 10 words is far below → FAIL
    data = _dialogue_project(
        line="um dois três quatro cinco seis sete oito nove dez",
        pace="normal",
        duration=25,
        beats=[
            {
                "t": "00-25",
                "shot": "medium, locked-off",
                "action": "Speaks. End state: hold.",
            }
        ],
    )
    p = tmp_path / "band.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "word" in r.stdout.lower() or "pace" in r.stdout.lower() or "speech" in r.stdout.lower()


def test_no_dialogue_requires_explicit_duration(tmp_path: Path):
    data = {
        "meta": {
            "title": "No dialogue",
            "aspect_ratio": "16:9",
            "platform": "higgsfield",
        },
        "style_prefix": None,
        "assets": _minimal_masters(),
        "boards": [
            {
                "id": "1A",
                "mode": "R2V",
                "uses": ["char_paulo", "loc_studio"],
                "characters": "one man",
                "scene": "Silent hold.",
                "locks": ["one man only"],
                "beats": [
                    {
                        "t": "00-08",
                        "shot": "medium, locked-off",
                        "action": "Silent. End state: hold.",
                    }
                ],
                "audio": "room tone; no dialogue",
            }
        ],
    }
    p = tmp_path / "nodur.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "duration" in r.stdout.lower()


def test_auto_duration_beats_optional_continuous_action(tmp_path: Path):
    data = _dialogue_project(
        line="um dois três quatro cinco seis sete oito nove dez onze doze",
        pace="normal",
        action="Speaks continuously to camera. End state: calm hold.",
    )
    # no beats key
    assert "beats" not in data["boards"][0]
    p = tmp_path / "action.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "Speaks continuously" in text or "continuous" in text.lower()


def test_beats_without_timestamps_distributed(tmp_path: Path):
    line = "um dois três quatro cinco seis sete oito nove dez onze doze"
    data = _dialogue_project(
        line=line,
        pace="normal",
        beats=[
            {"shot": "medium, locked-off", "action": "Opens. End state: ready."},
            {"shot": "medium close-up, locked-off", "action": "Closes. End state: hold."},
        ],
    )
    p = tmp_path / "dist.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    # duration = round(12/2.7)+1 = 5; two beats → 0-2s / 2-5s or similar proportional
    assert re.search(r"\d+-\d+s:", text)
    # deterministic second build
    out2 = tmp_path / "out2"
    assert _run("build", str(p), "-o", str(out2)).returncode == 0
    assert (out / "prompts" / "1A.txt").read_bytes() == (
        out2 / "prompts" / "1A.txt"
    ).read_bytes()


def test_beats_with_timestamps_require_explicit_duration(tmp_path: Path):
    data = _dialogue_project(
        line="um dois três quatro cinco seis sete oito nove dez",
        pace="normal",
        beats=[
            {
                "t": "00-10",
                "shot": "medium, locked-off",
                "action": "Speaks. End state: hold.",
            }
        ],
    )
    # no duration but beats have timestamps
    p = tmp_path / "ts.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "duration" in r.stdout.lower()


def test_speech_rate_wps_meta_override(tmp_path: Path):
    # Override normal to 1.0-1.0 mid=1.0 → 5 words → round(5/1)+1=6
    line = "um dois três quatro cinco"
    data = _dialogue_project(
        line=line,
        pace="normal",
        action="Speaks. End state: hold.",
        speech_rate_wps={"normal": [1.0, 1.0]},
    )
    p = tmp_path / "ovr.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    board = next(
        s
        for s in json.loads((out / "runbook.json").read_text())["steps"]
        if s["kind"] == "board_video"
    )
    assert board["params"]["duration"] == 6


def test_runbook_uses_computed_duration_per_board(tmp_path: Path):
    short = "um dois três quatro cinco seis sete oito"
    long = (
        "Hoje vamos revisar o protocolo completo de força e movimento com "
        "atenção plena na respiração e no controle do corpo."
    )
    data = {
        "meta": {
            "title": "Two boards",
            "aspect_ratio": "16:9",
            "platform": "higgsfield",
        },
        "style_prefix": None,
        "assets": _minimal_masters(),
        "boards": [
            {
                "id": "1A",
                "mode": "R2V",
                "reuse": "master",
                "pace": "normal",
                "talking_head": True,
                "uses": ["char_paulo", "loc_studio"],
                "characters": "one man",
                "scene": "Studio.",
                "locks": ["one man only"],
                "dialogue": [{"character": "char_paulo", "line": short}],
                "action": "Speaks. End state: hold.",
                "audio": "dialogue",
            },
            {
                "id": "1B",
                "mode": "R2V",
                "reuse": "master",
                "pace": "normal",
                "talking_head": True,
                "uses": ["char_paulo", "loc_studio"],
                "characters": "one man",
                "scene": "Studio.",
                "locks": ["one man only"],
                "dialogue": [{"character": "char_paulo", "line": long}],
                "action": "Speaks. End state: hold.",
                "audio": "dialogue",
            },
        ],
    }
    p = tmp_path / "two.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    durs = {
        s["id"]: s["params"]["duration"]
        for s in rb["steps"]
        if s["kind"] == "board_video"
    }
    assert durs["board_1A"] != durs["board_1B"]
    assert durs["board_1A"] < durs["board_1B"]
    md = (out / "runbook.md").read_text(encoding="utf-8")
    assert str(durs["board_1A"]) in md and str(durs["board_1B"]) in md


# ---------------------------------------------------------------------------
# Codex review #3 findings + monitor page
# ---------------------------------------------------------------------------


def test_nsfw_benign_retry_prompt_emitted_verbatim(tmp_path: Path):
    """Operator must paste the exact BENIGN_CONTENT_LOCK — never invent a modification."""
    data = _dialogue_project(
        line="Hoje falamos de força e movimento com segurança e consistência.",
        action="Speaks. End state: hold.",
    )
    p = tmp_path / "nsfw.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    md = (out / "runbook.md").read_text(encoding="utf-8")
    assert "Benign content lock: professional educational wellness content only;" in md
    assert "no sexual, violent, or prohibited imagery." in md
    # exact constant must appear so operator pastes it, not invents wording
    sys.path.insert(0, str(SCRIPTS))
    import shotlist as sl

    assert sl.BENIGN_CONTENT_LOCK in md


def test_untimed_beats_too_many_for_duration_fail(tmp_path: Path):
    """Six untimed beats in 4s cannot yield positive intervals → FAIL."""
    data = {
        "meta": {
            "title": "Too many beats",
            "aspect_ratio": "16:9",
            "platform": "higgsfield",
        },
        "style_prefix": None,
        "assets": _minimal_masters(),
        "boards": [
            {
                "id": "1A",
                "duration": 4,
                "mode": "R2V",
                "uses": ["char_paulo", "loc_studio"],
                "characters": "one man",
                "scene": "Studio.",
                "locks": ["one man only"],
                "beats": [
                    {
                        "shot": "medium, locked-off",
                        "action": f"Beat {i}. End state: hold.",
                    }
                    for i in range(6)
                ],
                "audio": "room tone",
            }
        ],
    }
    p = tmp_path / "too_many.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "beat" in r.stdout.lower() or "interval" in r.stdout.lower() or "duration" in r.stdout.lower()


def test_mixed_timed_untimed_beats_rejected_or_preserve_explicit(tmp_path: Path):
    """Mixed timed+untimed: either reject, or keep explicit ranges and fill gaps only."""
    data = {
        "meta": {
            "title": "Mixed beats",
            "aspect_ratio": "16:9",
            "platform": "higgsfield",
        },
        "style_prefix": None,
        "assets": _minimal_masters(),
        "boards": [
            {
                "id": "1A",
                "duration": 10,
                "mode": "R2V",
                "uses": ["char_paulo", "loc_studio"],
                "characters": "one man",
                "scene": "Studio.",
                "locks": ["one man only"],
                "beats": [
                    {
                        "t": "00-08",
                        "shot": "medium, locked-off",
                        "action": "Opens. End state: ready.",
                    },
                    {
                        "shot": "medium close-up, locked-off",
                        "action": "Closes. End state: hold.",
                    },
                ],
                "audio": "room tone",
            }
        ],
    }
    p = tmp_path / "mixed.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    if r.returncode != 0:
        assert "FAIL" in r.stdout
        assert (
            "mixed" in r.stdout.lower()
            or "timestamp" in r.stdout.lower()
            or "beat" in r.stdout.lower()
        )
        return
    # accepted path: preserve explicit 00-08, allocate untimed into remaining gap
    out = tmp_path / "out"
    br = _run("build", str(p), "-o", str(out))
    assert br.returncode == 0, br.stderr + br.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert re.search(r"0?0-0?8s:", text) or re.search(r"00-08", text)
    # must NOT redistribute the explicit beat to 00-05
    assert "00-05s:" not in text and "0-5s:" not in text


def test_untimed_beats_still_check_cuts_camera_optics(tmp_path: Path):
    """Non-timing checks (cut/camera/optics) run on untimed beats too."""
    data = _dialogue_project(
        line="um dois três quatro cinco seis sete oito nove dez onze doze",
        pace="normal",
        beats=[
            {
                "shot": "medium 50mm f/2.8, dolly and pan",
                "action": "Moves. End state: hold.",
                "cut": "hard cut",
            },
            {
                "shot": "close-up, locked-off",
                "action": "Holds. End state: calm.",
                "cut_type": "match cut",
            },
        ],
    )
    data["boards"][0]["format"] = "multi-shot"
    p = tmp_path / "untimed_checks.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    # multi-shot with cuts on untimed beats must not get MULTI_SHOT fail
    assert "MULTI_SHOT" not in r.stdout or r.returncode == 0
    # optics / multi-motion should still warn
    assert "OPTICS" in r.stdout or "MULTI_MOTION" in r.stdout or "mm" in r.stdout.lower()


def test_multi_shot_without_beats_fails_even_with_action(tmp_path: Path):
    """format: multi-shot requires authored beats+cuts — no continuous-take synthesis."""
    data = _dialogue_project(
        line="um dois três quatro cinco seis sete oito nove dez onze doze",
        pace="normal",
        action="Speaks continuously. End state: hold.",
    )
    data["boards"][0]["format"] = "multi-shot"
    assert "beats" not in data["boards"][0]
    p = tmp_path / "ms_action.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "multi-shot" in r.stdout.lower() or "beat" in r.stdout.lower()


def test_top_level_action_must_be_string_and_linted(tmp_path: Path):
    """Top-level action is a string; collect_text_fields includes it for context/age lints."""
    data = _dialogue_project(
        line="um dois três quatro cinco seis sete oito nove dez",
        pace="normal",
        action="same as before, man 55 years old speaks",
    )
    p = tmp_path / "action_lint.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "same as before" in r.stdout.lower() or "CONTEXT" in r.stdout

    # non-string action → SCHEMA fail
    data2 = _dialogue_project(
        line="um dois três quatro cinco seis sete oito nove dez onze doze",
        pace="normal",
        action="Speaks. End state: hold.",
    )
    data2["boards"][0]["action"] = ["not", "a", "string"]
    p2 = tmp_path / "action_type.yaml"
    _write_yaml(p2, data2)
    r2 = _run("validate", str(p2))
    assert r2.returncode == 1
    assert "FAIL" in r2.stdout
    assert "action" in r2.stdout.lower()


def test_reuse_master_with_derived_declared_fails(tmp_path: Path):
    """reuse: master → derived assets must neither be generated nor attached."""
    data = {
        "meta": {
            "title": "Reuse conflict",
            "aspect_ratio": "16:9",
            "platform": "higgsfield",
        },
        "style_prefix": None,
        "assets": _minimal_masters(),
        "boards": [
            {
                "id": "1A",
                "duration": 8,
                "mode": "R2V",
                "reuse": "master",
                "uses": ["char_paulo", "loc_studio", "frame_1A_start"],
                "characters": "one man",
                "scene": "Studio.",
                "locks": ["one man only"],
                "derived": [
                    {
                        "id": "frame_1A_start",
                        "from": ["char_paulo", "loc_studio"],
                        "prompt": (
                            "Place the man from Figure 1 into the studio from Figure 2. "
                            "Keep face and wardrobe completely unchanged. Medium, 16:9."
                        ),
                    }
                ],
                "beats": [
                    {
                        "t": "00-08",
                        "shot": "medium, locked-off",
                        "action": "Holds. End state: calm.",
                    }
                ],
                "audio": "room tone",
            }
        ],
    }
    p = tmp_path / "reuse_master_derived.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "reuse" in r.stdout.lower() or "derived" in r.stdout.lower()


def test_reuse_derived_requires_derived_entries(tmp_path: Path):
    data = {
        "meta": {
            "title": "Reuse derived empty",
            "aspect_ratio": "16:9",
            "platform": "higgsfield",
        },
        "style_prefix": None,
        "assets": _minimal_masters(),
        "boards": [
            {
                "id": "1A",
                "duration": 8,
                "mode": "R2V",
                "reuse": "derived",
                "uses": ["char_paulo", "loc_studio"],
                "characters": "one man",
                "scene": "Studio.",
                "locks": ["one man only"],
                "beats": [
                    {
                        "t": "00-08",
                        "shot": "medium, locked-off",
                        "action": "Holds. End state: calm.",
                    }
                ],
                "audio": "room tone",
            }
        ],
    }
    p = tmp_path / "reuse_empty.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "derived" in r.stdout.lower() or "reuse" in r.stdout.lower()


def test_talking_head_string_false_fails(tmp_path: Path):
    """YAML talking_head: 'false' must FAIL (strict bool), not coerce truthy."""
    data = _dialogue_project(
        line="um dois três quatro cinco seis sete oito nove dez onze doze",
        pace="normal",
        action="Speaks. End state: hold.",
        talking_head=True,
    )
    data["boards"][0]["talking_head"] = "false"
    p = tmp_path / "th_str.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "talking_head" in r.stdout.lower()


def test_repeated_dialogue_lines_keep_own_cues(tmp_path: Path):
    """Same line spoken twice with different actions keeps each occurrence's cue."""
    line = "Respire fundo e mantenha o foco no movimento."
    data = _dialogue_project(
        line=line,
        pace="normal",
        action="Speaks twice. End state: hold.",
    )
    # auto-duration from word count; two identical lines with distinct performance cues
    data["boards"][0]["dialogue"] = [
        {
            "character": "char_paulo",
            "line": line,
            "action": "first delivery, open palm",
            "reaction": "warm smile",
        },
        {
            "character": "char_paulo",
            "line": line,
            "action": "second delivery, points gently",
            "reaction": "slight nod",
        },
    ]
    p = tmp_path / "repeat_dlg.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "first delivery, open palm" in text
    assert "second delivery, points gently" in text
    assert "warm smile" in text
    assert "slight nod" in text


def test_project_create_change_clears_project_identity(tmp_path: Path):
    """When project_create fingerprint changes, drop old project_url/slug progress."""
    data = _dialogue_project(
        line="um dois três quatro cinco seis sete oito nove dez onze doze",
        action="Speaks. End state: hold.",
    )
    p = tmp_path / "proj.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    assert _run("build", str(p), "-o", str(out)).returncode == 0
    state = json.loads((out / "state.json").read_text(encoding="utf-8"))
    state["project_url"] = "https://higgsfield.ai/old-project"
    state["project_slug"] = "old-slug"
    state["project_create"] = {
        "status": "done",
        "note": None,
        "output_file": None,
        "takes": 1,
        "iteration_log": [],
        "project_url": "https://higgsfield.ai/old-project",
        "project_slug": "old-slug",
    }
    # mark a master done so we can see dependents reset when identity changes
    master_id = next(k for k in state if k.startswith("master_"))
    state[master_id]["status"] = "done"
    state[master_id]["takes"] = 2
    (out / "state.json").write_text(
        json.dumps(state, sort_keys=True, indent=2) + "\n", encoding="utf-8"
    )
    # change title → project_create fingerprint changes
    data["meta"]["title"] = "Brand new project title"
    _write_yaml(p, data)
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    state2 = json.loads((out / "state.json").read_text(encoding="utf-8"))
    assert state2.get("project_url") in (None, "")
    assert state2.get("project_slug") in (None, "")
    assert state2["project_create"]["status"] == "pending"


def test_monitor_html_deterministic_and_self_contained(tmp_path: Path):
    out1 = tmp_path / "o1"
    out2 = tmp_path / "o2"
    assert _run("build", str(FIXTURE), "-o", str(out1)).returncode == 0
    assert _run("build", str(FIXTURE), "-o", str(out2)).returncode == 0
    m1 = (out1 / "monitor.html").read_bytes()
    m2 = (out2 / "monitor.html").read_bytes()
    assert m1 == m2
    html = m1.decode("utf-8")
    assert "state.json" in html
    assert "3000" in html or "3s" in html or "3 * 1000" in html or "fetch" in html
    assert "no-store" in html or "no-cache" in html or "cache" in html.lower()
    assert "timeline" in html.lower() or "<table" in html
    assert "generating" in html.lower()
    assert "ETA" in html or "eta" in html
    # self-contained: no external script src / stylesheet href to CDN
    assert not re.search(r'<script[^>]+src=["\']https?://', html, re.I)
    assert not re.search(r'<link[^>]+href=["\']https?://', html, re.I)


def test_state_schema_started_finished_at_roundtrip(tmp_path: Path):
    out = tmp_path / "out"
    assert _run("build", str(FIXTURE), "-o", str(out)).returncode == 0
    state = json.loads((out / "state.json").read_text(encoding="utf-8"))
    # every step entry has started_at / finished_at keys (null until operator writes)
    step_ids = [
        s["id"]
        for s in json.loads((out / "runbook.json").read_text())["steps"]
    ]
    for sid in step_ids:
        entry = state[sid]
        assert "started_at" in entry, sid
        assert "finished_at" in entry, sid
        assert entry["started_at"] is None
        assert entry["finished_at"] is None
    # operator write roundtrip
    sid0 = step_ids[0]
    state[sid0]["started_at"] = "2026-08-07T12:00:00Z"
    state[sid0]["status"] = "generating"
    state[sid0]["finished_at"] = "2026-08-07T12:00:45Z"
    state[sid0]["status"] = "done"
    (out / "state.json").write_text(
        json.dumps(state, sort_keys=True, indent=2) + "\n", encoding="utf-8"
    )
    # rebuild without reset preserves timestamps for unchanged fingerprint
    assert _run("build", str(FIXTURE), "-o", str(out)).returncode == 0
    state2 = json.loads((out / "state.json").read_text(encoding="utf-8"))
    assert state2[sid0]["started_at"] == "2026-08-07T12:00:00Z"
    assert state2[sid0]["finished_at"] == "2026-08-07T12:00:45Z"


def test_runbook_md_operator_loop_started_at_and_browser(tmp_path: Path):
    out = tmp_path / "out"
    assert _run("build", str(FIXTURE), "-o", str(out)).returncode == 0
    md = (out / "runbook.md").read_text(encoding="utf-8")
    assert "started_at" in md
    assert "finished_at" in md
    # Patchright runner; never attempt login
    low = md.lower()
    assert "patchright" in low
    assert "higgsfield_driver" in low
    assert "scripts/run_higgsfield.sh" in low
    assert "login" in low  # STOP if logged out / never attempt login
    assert "xvfb" in low or "headful" in low


def test_merge_state_preserves_project_name_and_retryable():
    sys.path.insert(0, str(SCRIPTS))
    import shotlist

    runbook = {
        "steps": [
            {"id": "project_create", "kind": "project"},
            {"id": "master_char", "kind": "master"},
        ]
    }
    existing = shotlist.initial_state(runbook)
    existing["project_name"] = "Private project name"
    existing["project_create"].update(
        {
            "project_name": "Private project name",
            "status": "done",
        }
    )
    existing["master_char"].update({"status": "failed", "retryable": False})

    merged = shotlist.merge_state(
        runbook,
        existing_state=existing,
        previous_runbook=runbook,
    )
    assert merged["project_name"] == "Private project name"
    assert merged["project_create"]["project_name"] == "Private project name"
    assert merged["master_char"]["retryable"] is False


def test_serve_smoke_bind_get_no_cache(tmp_path: Path):
    """serve OUT_DIR: bind, GET monitor.html, no-cache headers."""
    import threading
    import time
    import urllib.error
    import urllib.request

    out = tmp_path / "out"
    assert _run("build", str(FIXTURE), "-o", str(out)).returncode == 0

    # pick a free port
    import socket

    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()

    proc = subprocess.Popen(
        [sys.executable, str(SHOTLIST), "serve", str(out), "--port", str(port)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        deadline = time.time() + 5
        last_err = None
        body = None
        headers = None
        while time.time() < deadline:
            try:
                req = urllib.request.Request(
                    f"http://127.0.0.1:{port}/monitor.html"
                )
                with urllib.request.urlopen(req, timeout=1) as resp:
                    headers = {k.lower(): v for k, v in resp.headers.items()}
                    body = resp.read()
                break
            except Exception as e:  # noqa: BLE001
                last_err = e
                time.sleep(0.05)
        assert body is not None, f"serve did not respond: {last_err}"
        assert b"<!DOCTYPE html>" in body or b"<html" in body.lower()
        cc = headers.get("cache-control", "")
        assert "no-store" in cc or "no-cache" in cc, headers
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=3)


# ---------------------------------------------------------------------------
# ptbr-talking-head-v6 profile (field-verified direct Seedance) + PTBR_DIACRITICS
# ---------------------------------------------------------------------------

V6_PROFILE = "ptbr-talking-head-v6"
V6_TOPIC_ZH = "谈论55岁以后保持力量的重要性"
V6_LOCATION_ZH = "演播室"

# Field-verified locked dialogue from v6-direct-minimal-locked-camera-no-music-1B.txt
V6_LOCKED_DIALOGUE = (
    "Vamos começar pela força. Depois dos cinquenta e cinco, força não é estética "
    "nem aparência; é reserva de liberdade. É a base para subir escadas com mais "
    "segurança, viajar, brincar com os netos e participar da vida da família. "
    "Músculo também é energia para viver. A pergunta não é se isso é coisa de "
    "academia, mas se seus músculos precisam de suporte para responder melhor."
)

# Canonical prompt payload AND artifact bytes (NO terminal LF) — field oracle SHA256.
V6_ORACLE_SHA256 = "66961a6959558fbbe78a10d340e07932f113b48d8993e5b5193142aeefaec430"
V6_DIALOGUE_NFC_SHA256 = "e5fdbec66eb8683dbc6dc53cc8edc2b9c1fad5bd091ad3e65dc7b4a996fca938"
V6_CANONICAL_PROMPT_CHAR1_LOC2 = (
    "使用图像1中的人物作为主持人，图像2中的演播室作为场景。视频中只出现一个人。\n"
    "\n"
    "生成一段简单的视频：主持人看向镜头，谈论55岁以后保持力量的重要性。\n"
    "\n"
    "使用固定中景。摄像机从头到尾完全静止，焦距和构图保持不变。\n"
    "\n"
    "主持人用巴西葡萄牙语、轻微的里约热内卢口音，以自然的日常对话节奏说：\n"
    "\n"
    "{" + V6_LOCKED_DIALOGUE + "}\n"
    "\n"
    "花括号内的台词保持葡萄牙语原文。人声清晰，环境音轻柔自然，无背景音乐。"
)


def _v6_dialogue_project(
    *,
    line: str = V6_LOCKED_DIALOGUE,
    profile: str | None = V6_PROFILE,
    talking_head: bool = True,
    uses: list[str] | None = None,
    surface: str = "seedance-2.5",
    prompt_topic_zh: str = V6_TOPIC_ZH,
    prompt_location_zh: str = V6_LOCATION_ZH,
) -> dict:
    data = _dialogue_project(
        line=line,
        action="Speaks to camera. End state: calm hold.",
        talking_head=talking_head,
        surface=surface,
    )
    if profile is not None:
        data["meta"]["seedance_prompt_profile"] = profile
    if uses is not None:
        data["boards"][0]["uses"] = uses
    data["boards"][0]["prompt_topic_zh"] = prompt_topic_zh
    data["boards"][0]["prompt_location_zh"] = prompt_location_zh
    # drop performance cues so V6 path stays one brace block of approved copy only
    for dlg in data["boards"][0]["dialogue"]:
        dlg.pop("action", None)
        dlg.pop("reaction", None)
        # required post-human-approval invariant (NFC UTF-8 SHA-256 of line)
        if "nfc_sha256" not in dlg:
            import hashlib, unicodedata
            line = str(dlg.get("line") or "")
            nfc = unicodedata.normalize("NFC", line)
            dlg["nfc_sha256"] = hashlib.sha256(nfc.encode("utf-8")).hexdigest()
    return data


def test_v6_profile_emits_exact_chinese_wrapper_with_locked_dialogue(tmp_path: Path):
    """Exact regression against field-verified V6 direct-minimal prompt structure."""
    data = _v6_dialogue_project()
    p = tmp_path / "v6.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    file_bytes = (out / "prompts" / "1A.txt").read_bytes()
    # V6 artifact = exact oracle bytes, no terminal LF
    assert file_bytes == V6_CANONICAL_PROMPT_CHAR1_LOC2.encode("utf-8")
    import hashlib
    assert hashlib.sha256(file_bytes).hexdigest() == V6_ORACLE_SHA256


def test_v6_canonical_prompt_equal_across_file_runbook_html(tmp_path: Path):
    data = _v6_dialogue_project()
    p = tmp_path / "v6_eq.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    file_bytes = (out / "prompts" / "1A.txt").read_bytes()
    assert file_bytes == V6_CANONICAL_PROMPT_CHAR1_LOC2.encode("utf-8")
    import hashlib
    assert hashlib.sha256(file_bytes).hexdigest() == V6_ORACLE_SHA256
    canonical = V6_CANONICAL_PROMPT_CHAR1_LOC2
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    step = next(s for s in rb["steps"] if s["kind"] == "board_video")
    assert step["prompt"] == canonical
    assert hashlib.sha256(step["prompt"].encode("utf-8")).hexdigest() == V6_ORACLE_SHA256
    assert step.get("prompt_profile") == V6_PROFILE
    html = (out / "shotlist.html").read_text(encoding="utf-8")
    from html import escape
    assert escape(canonical) in html


def test_v6_requires_character_image1_location_image2(tmp_path: Path):
    """V6 enforces character=Image1 and location=Image2; reverse order is rejected."""
    data = _v6_dialogue_project(uses=["loc_studio", "char_paulo"])
    p = tmp_path / "v6_order.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "Image" in r.stdout or "image" in r.stdout.lower() or "character" in r.stdout.lower()


def test_v6_profile_omits_legacy_style_speech_sfx_and_accent_boilerplate(tmp_path: Path):
    data = _v6_dialogue_project()
    p = tmp_path / "v6_no_legacy.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    low = text.lower()
    assert "Style:" not in text
    assert "Photorealistic" not in text
    assert "SPEECH" not in text
    assert "Dialogue language: Brazilian Portuguese." not in text
    assert "NOT European Portuguese" not in text
    assert "no foreign accent" not in low
    assert "sfx only" not in low
    assert "voice over" not in low
    assert "voice-over" not in low
    assert "says in natural, conversational brazilian portuguese" not in low
    assert "speaks continuously" not in low
    assert "no dead air" not in low
    assert "使用固定中景" in text
    assert "焦距和构图保持不变" in text
    assert "里约热内卢" in text
    assert "无背景音乐" in text
    assert "人声清晰" in text


def test_v6_profile_non_talking_head_stays_legacy(tmp_path: Path):
    """Profile only rewrites talking_head dialogue boards."""
    short = "Olá, bem-vindo ao protocolo de força e movimento com segurança."
    data = _v6_dialogue_project(line=short, talking_head=False, surface="cinema-studio")
    data["boards"][0]["talking_head"] = False
    data["boards"][0].pop("duration", None)
    data["boards"][0]["action"] = "Speaks off-camera. End state: hold."
    p = tmp_path / "v6_nontalk.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "使用图像" not in text
    assert "Dialogue language: Brazilian Portuguese." in text
    assert "SPEECH" in text


def test_without_v6_profile_prompt_stays_legacy(tmp_path: Path):
    data = _v6_dialogue_project(profile=None, surface="cinema-studio")
    assert "seedance_prompt_profile" not in data["meta"]
    p = tmp_path / "legacy.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "使用图像" not in text
    assert "Dialogue language: Brazilian Portuguese." in text


def test_v6_preserves_portuguese_dialogue_exactly_one_brace(tmp_path: Path):
    line = "Força não é estética nem aparência; é reserva de liberdade para você."
    data = _v6_dialogue_project(line=line)
    p = tmp_path / "v6_exact.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert text.count("{") == 1 and text.count("}") == 1
    assert "{" + line + "}" in text


def test_v6_requires_surface_seedance_2_5(tmp_path: Path):
    data = _v6_dialogue_project(surface="cinema-studio")
    p = tmp_path / "v6_surface.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "seedance-2.5" in r.stdout


def test_v6_runbook_surface_and_direct_params(tmp_path: Path):
    data = _v6_dialogue_project()
    p = tmp_path / "v6_rb.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    step = next(s for s in rb["steps"] if s["kind"] == "board_video")
    assert step["surface"] == "seedance-2.5"
    assert step.get("prompt_profile") == V6_PROFILE
    assert step["params"].get("prompt_enhancer") == "On"
    assert step["params"].get("model") in ("Seedance 2.5", "seedance-2.5", "seedance_2_5")
    md = (out / "runbook.md").read_text(encoding="utf-8")
    assert "/ai/video?model=seedance_2_5" in md
    assert "seedance-2.5" in md


def test_v6_requires_prompt_topic_and_location_zh(tmp_path: Path):
    data = _v6_dialogue_project()
    del data["boards"][0]["prompt_topic_zh"]
    p = tmp_path / "v6_no_topic.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "prompt_topic_zh" in r.stdout

    data = _v6_dialogue_project()
    del data["boards"][0]["prompt_location_zh"]
    p = tmp_path / "v6_no_loc.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "prompt_location_zh" in r.stdout


def test_v6_custom_zh_fields_appear_in_prompt(tmp_path: Path):
    data = _v6_dialogue_project(
        line="Força não é estética; é reserva de liberdade para você e a família.",
        prompt_topic_zh="谈论健康习惯",
        prompt_location_zh="客厅",
    )
    p = tmp_path / "v6_custom_zh.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "谈论健康习惯" in text
    assert "客厅" in text
    assert "谈论55岁以后保持力量的重要性" not in text
    assert "演播室" not in text


def test_v6_requires_exactly_one_character_and_one_location(tmp_path: Path):
    data = _v6_dialogue_project(uses=["char_paulo"])
    p = tmp_path / "v6_one_char.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "location" in r.stdout.lower() or "character" in r.stdout.lower()

    data = _v6_dialogue_project()
    data["assets"].append(
        {
            "id": "char_other",
            "type": "character",
            "desc": "other man",
            "reference": None,
            "prompt": None,
        }
    )
    data["boards"][0]["uses"] = ["char_paulo", "char_other", "loc_studio"]
    p = tmp_path / "v6_two_char.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "character" in r.stdout.lower()


def test_v6_dialogue_character_must_match_sole_character(tmp_path: Path):
    data = _v6_dialogue_project()
    data["boards"][0]["dialogue"][0]["character"] = "char_missing"
    p = tmp_path / "v6_wrong_char.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "character" in r.stdout.lower()


def test_v6_requires_exactly_one_dialogue_entry(tmp_path: Path):
    data = _v6_dialogue_project(line="Força não é estética; é reserva de liberdade para você.")
    data["boards"][0]["dialogue"].append(
        {
            "character": "char_paulo",
            "line": "Segunda linha com segurança e família.",
        }
    )
    p = tmp_path / "v6_two_dlg.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "dialogue" in r.stdout.lower()


def test_v6_rejects_dialogue_leading_trailing_whitespace(tmp_path: Path):
    data = _v6_dialogue_project(
        line="  Força não é estética; é reserva de liberdade para você.  "
    )
    p = tmp_path / "v6_ws.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "whitespace" in r.stdout.lower() or "PTBR" in r.stdout or "dialogue" in r.stdout.lower()


def test_v6_rejects_literal_braces_in_dialogue(tmp_path: Path):
    data = _v6_dialogue_project(
        line="Força {não} é estética; é reserva de liberdade para você."
    )
    p = tmp_path / "v6_brace.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "brace" in r.stdout.lower() or "{" in r.stdout or "dialogue" in r.stdout.lower()


def test_invalid_seedance_prompt_profile_fails(tmp_path: Path):
    data = _v6_dialogue_project(profile="ptbr-talking-head-v5")
    p = tmp_path / "bad_profile.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "seedance_prompt_profile" in r.stdout
    assert "FAIL" in r.stdout


def test_manifest_and_build_log_expose_seedance_prompt_profile(tmp_path: Path):
    data = _v6_dialogue_project()
    p = tmp_path / "v6_manifest.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["meta"].get("seedance_prompt_profile") == V6_PROFILE
    # structured build log on stderr or stdout JSON lines
    combined = r.stdout + r.stderr
    assert "seedance_prompt_profile" in combined
    assert V6_PROFILE in combined


@pytest.mark.parametrize(
    "bad,suggestion",
    [
        ("nao", "não"),
        ("voce", "você"),
        ("voces", "vocês"),
        ("forca", "força"),
        ("musculo", "músculo"),
        ("musculos", "músculos"),
        ("portugues", "português"),
        ("estetica", "estética"),
        ("aparencia", "aparência"),
        ("transmissao", "transmissão"),
        ("articulacao", "articulação"),
        ("articulacoes", "articulações"),
        ("seguranca", "segurança"),
        ("familia", "família"),
        ("tambem", "também"),
        ("apos", "após"),
        ("saude", "saúde"),
    ],
)
def test_ptbr_diacritics_fail_common_missing_accents(
    tmp_path: Path, bad: str, suggestion: str
):
    line = (
        f"Hoje falamos de {bad} com cuidado e atenção plena no treino diário "
        f"para manter o corpo ativo."
    )
    data = _v6_dialogue_project(line=line)
    p = tmp_path / f"diac_{bad}.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1, r.stdout
    assert "PTBR_DIACRITICS" in r.stdout
    assert "FAIL" in r.stdout
    assert suggestion in r.stdout
    assert bad in r.stdout.lower()


def test_ptbr_diacritics_only_when_v6_talking_head_path(tmp_path: Path):
    """PTBR_DIACRITICS is gated by uses_ptbr_talking_head_v6 — not bare profile alone."""
    line = (
        "Hoje falamos de forca com cuidado e atencao plena no treino diario "
        "para manter o corpo ativo."
    )
    # profile set but talking_head false → legacy path, no PTBR_DIACRITICS gate
    data = _v6_dialogue_project(
        line=line, talking_head=False, surface="cinema-studio"
    )
    data["boards"][0]["talking_head"] = False
    p = tmp_path / "diac_nongate.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    # may pass or fail for other reasons, but must NOT emit PTBR_DIACRITICS
    assert "PTBR_DIACRITICS" not in r.stdout


def test_ptbr_diacritics_fail_non_nfc_dialogue(tmp_path: Path):
    import unicodedata

    nfd = unicodedata.normalize("NFD", "não")
    assert nfd != unicodedata.normalize("NFC", nfd)
    line = (
        f"Hoje {nfd} vamos falar de força e movimento com atenção plena no treino."
    )
    data = _v6_dialogue_project(line=line)
    p = tmp_path / "nfd.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1, r.stdout
    assert "PTBR_DIACRITICS" in r.stdout
    assert "NFC" in r.stdout or "nfc" in r.stdout.lower()


def test_ptbr_diacritics_never_autocorrects_on_build(tmp_path: Path):
    """Builder must not silently fix copy — validation fails before build."""
    line = (
        "Hoje voce nao precisa de forca milagrosa, so de suporte e rotina clara "
        "para o corpo."
    )
    data = _v6_dialogue_project(line=line)
    p = tmp_path / "no_autocorrect.yaml"
    _write_yaml(p, data)
    r = _run("build", str(p), "-o", str(tmp_path / "out"))
    assert r.returncode == 1
    assert "PTBR_DIACRITICS" in r.stdout
    assert not (tmp_path / "out" / "prompts" / "1A.txt").exists()


def test_correct_diacritics_pass_validation(tmp_path: Path):
    line = (
        "Força não é estética nem aparência; é reserva de liberdade. "
        "Músculo e articulações pedem suporte, não só alívio. "
        "Você e vocês merecem transmissão clara em português. "
        "Saúde e segurança da família também vêm após o treino."
    )
    data = _v6_dialogue_project(line=line)
    p = tmp_path / "ok_diac.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0, r.stdout
    assert "PTBR_DIACRITICS" not in r.stdout


def test_seedance_prompt_profile_rejects_empty_whitespace_padded_bool(tmp_path: Path):
    for bad in ["", "   ", f"  {V6_PROFILE}  ", True, False]:
        data = _v6_dialogue_project()
        data["meta"]["seedance_prompt_profile"] = bad
        p = tmp_path / f"prof_{hash(str(bad))}.yaml"
        _write_yaml(p, data)
        r = _run("validate", str(p))
        assert r.returncode == 1, (bad, r.stdout)
        assert "seedance_prompt_profile" in r.stdout


def test_seedance_prompt_profile_null_ok(tmp_path: Path):
    data = _v6_dialogue_project(profile=None, surface="cinema-studio")
    data["meta"]["seedance_prompt_profile"] = None
    p = tmp_path / "prof_null.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0, r.stdout


def test_v6_rejects_extra_image_attachments(tmp_path: Path):
    """Exactly two image rows: one character + one location — no product/prop extras."""
    data = _v6_dialogue_project()
    data["assets"].append(
        {
            "id": "prod_pot",
            "type": "product",
            "desc": "jar",
            "reference": None,
            "prompt": None,
        }
    )
    data["boards"][0]["uses"] = ["char_paulo", "loc_studio", "prod_pot"]
    p = tmp_path / "v6_extra.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    low = r.stdout.lower()
    assert "two" in low or "exactly" in low or "attachment" in low or "image" in low


def test_v6_oracle_sha256_artifact_and_runbook(tmp_path: Path):
    data = _v6_dialogue_project()
    p = tmp_path / "v6_sha.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    import hashlib
    art = (out / "prompts" / "1A.txt").read_bytes()
    assert hashlib.sha256(art).hexdigest() == V6_ORACLE_SHA256
    assert not art.endswith(b"\n")
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    step = next(s for s in rb["steps"] if s["kind"] == "board_video")
    assert hashlib.sha256(step["prompt"].encode("utf-8")).hexdigest() == V6_ORACLE_SHA256


def test_dialogue_nfc_sha256_changes_when_accents_removed():
    import hashlib
    import unicodedata
    import shotlist as sl

    good = V6_LOCKED_DIALOGUE
    assert good == unicodedata.normalize("NFC", good)
    h_good = sl.dialogue_nfc_utf8_sha256(good)
    assert h_good == V6_DIALOGUE_NFC_SHA256
    # remove common accents — includes words outside domain lexicon (começar→comecar)
    bad = (
        good.replace("ç", "c")
        .replace("ã", "a")
        .replace("á", "a")
        .replace("é", "e")
        .replace("ó", "o")
        .replace("ú", "u")
        .replace("ê", "e")
        .replace("í", "i")
        .replace("õ", "o")
    )
    assert "começar" not in bad  # outside domain bare-form lexicon
    assert sl.dialogue_nfc_utf8_sha256(bad) != h_good


def test_v6_dialogue_approved_hash_mismatch_fails(tmp_path: Path):
    """Post-human-approval NFC hash invariant — accent strip fails even outside lexicon."""
    data = _v6_dialogue_project()
    # approved hash of correct dialogue
    data["boards"][0]["dialogue"][0]["nfc_sha256"] = V6_DIALOGUE_NFC_SHA256
    # strip accents from a word outside the 17-word domain list
    line = V6_LOCKED_DIALOGUE.replace("começar", "comecar")
    data["boards"][0]["dialogue"][0]["line"] = line
    p = tmp_path / "v6_hash.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "PTBR_DIACRITICS" in r.stdout or "nfc_sha256" in r.stdout.lower() or "hash" in r.stdout.lower()


def test_non_v6_seedance_surface_rejected_without_profile(tmp_path: Path):
    data = _v6_dialogue_project(profile=None, surface="seedance-2.5")
    # ensure no profile
    data["meta"].pop("seedance_prompt_profile", None)
    # not talking-head v6 — still seedance surface without profile should fail
    data["boards"][0]["talking_head"] = False
    data["boards"][0].pop("prompt_topic_zh", None)
    data["boards"][0].pop("prompt_location_zh", None)
    p = tmp_path / "seedance_no_profile.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "seedance" in r.stdout.lower() or "profile" in r.stdout.lower()


def test_v6_requires_nfc_sha256_missing_fails(tmp_path: Path):
    data = _v6_dialogue_project()
    data["boards"][0]["dialogue"][0].pop("nfc_sha256", None)
    p = tmp_path / "no_hash.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "nfc_sha256" in r.stdout.lower()


def test_v6_nfc_sha256_malformed_fails(tmp_path: Path):
    data = _v6_dialogue_project()
    data["boards"][0]["dialogue"][0]["nfc_sha256"] = "not-a-hash"
    p = tmp_path / "bad_hash.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "nfc_sha256" in r.stdout.lower() or "hash" in r.stdout.lower()


def test_v6_comecar_out_of_lexicon_fails_via_required_hash(tmp_path: Path):
    """Accent loss outside domain lexicon still fails via required nfc_sha256."""
    data = _v6_dialogue_project()
    good_hash = data["boards"][0]["dialogue"][0]["nfc_sha256"]
    line = V6_LOCKED_DIALOGUE.replace("começar", "comecar")
    data["boards"][0]["dialogue"][0]["line"] = line
    data["boards"][0]["dialogue"][0]["nfc_sha256"] = good_hash  # approved hash of correct line
    p = tmp_path / "comecar.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "PTBR_DIACRITICS" in r.stdout or "nfc_sha256" in r.stdout.lower()
