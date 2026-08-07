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
    data["boards"][0]["duration"] = 30
    p = tmp_path / "bad.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "duration" in r.stdout.lower() or "25" in r.stdout
    # structured log on stderr for error branch
    assert '"svc": "shotlist"' in r.stderr or '"svc":"shotlist"' in r.stderr


def test_validate_cinema_studio_over_12s_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["surface"] = "cinema-studio"
    data["boards"][0]["duration"] = 25
    p = tmp_path / "cs.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "cinema" in r.stdout.lower() or "12" in r.stdout


def test_validate_beat_gap_fails(tmp_path: Path):
    data = _load_fixture()
    # 00-08 then 10-25 leaves gap 08-10
    data["boards"][0]["beats"] = [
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
    data["boards"][0]["beats"] = [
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
    data["boards"][0]["derived"][0]["from"] = ["char_missing"]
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
    data["boards"][0]["beats"][0]["shot"] = "medium, cinematic dolly in"
    p = tmp_path / "slop.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 0  # WARN only
    assert "WARN" in r.stdout
    assert "cinematic" in r.stdout.lower() or "slop" in r.stdout.lower()


def test_validate_multi_motion_warns(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["beats"][0]["shot"] = (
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
    data["boards"][0]["derived"][0]["from"] = from_list
    data["boards"][0]["uses"] = list(
        dict.fromkeys(data["boards"][0]["uses"] + from_list)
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
    assert (out / "prompts" / "assets" / "frame_1A_start.txt").is_file()
    assert (out / "prompts" / "assets" / "frame_1B_start.txt").is_file()
    assert (out / "shotlist.html").is_file()
    assert (out / "manifest.json").is_file()
    assert (out / "runbook.json").is_file()
    assert (out / "runbook.md").is_file()


def test_build_board_prompt_contains_prefix_beats_locks(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    # default style prefix markers
    assert "Style:" in text or "Photorealistic" in text
    assert "0-8s" in text or "00-08" in text or "0-8" in text
    assert "one woman only" in text or "Continuity" in text or "locks" in text.lower()
    assert "Single continuous take" in text or "Real-time motion" in text
    assert "@Image" in text or "@image" in text.lower()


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

    # masters before derived before board_video
    first_derived = next(i for i, k in enumerate(kinds) if k == "derived")
    last_master = max(i for i, k in enumerate(kinds) if k == "master")
    first_board = next(i for i, k in enumerate(kinds) if k == "board_video")
    last_derived = max(i for i, k in enumerate(kinds) if k == "derived")
    assert last_master < first_derived
    assert last_derived < first_board

    for s in steps:
        if s["kind"] == "board_video":
            assert s["params"]["duration"] <= 25
            assert s["params"].get("model") == "seedance-2.5" or "seedance" in str(
                s.get("surface", "")
            ).lower() or s.get("surface") in (
                "seedance-2.5",
                "cinema-studio",
            )
            # depends on this board's derived frames
            board_id = s["id"].replace("board_", "").replace("video_", "")
            # find board id from save_as or id field
            sid = s["id"]
            # must depend on at least one derived step
            deps = s.get("depends_on") or []
            assert deps, f"board step {sid} missing depends_on"
            derived_steps = {x["id"]: x for x in steps if x["kind"] == "derived"}
            assert any(d in derived_steps for d in deps), (
                f"board {sid} deps {deps} not among derived"
            )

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
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    text = (out / "prompts" / "assets" / "frame_1A_start.txt").read_text(encoding="utf-8")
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
    assert "codex exec" in text
    assert "runbook" in text.lower()
    # must run codex as a child (not shell-replace via bare `exec`) so lifecycle is logged
    assert not re.search(r"^\s*exec\s+codex\b", text, re.M), text
    assert '"event":"complete"' in text.replace(" ", "") or '"event": "complete"' in text or "event" in text and "complete" in text
    assert "failure" in text or "failed" in text


# ---------------------------------------------------------------------------
# PART A — Codex review fixes
# ---------------------------------------------------------------------------


def test_duplicate_derived_id_across_boards_fails(tmp_path: Path):
    data = _load_fixture()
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
    data["boards"][0]["beats"].append("bad-beat")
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
    data["boards"][0]["surface"] = "cinema-studio"
    data["boards"][0]["duration"] = 12
    data["boards"][0]["beats"] = [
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
    board_steps = [s for s in rb["steps"] if s["kind"] == "board_video" and "1A" in s["id"]]
    assert board_steps, rb["steps"]
    s = board_steps[0]
    assert s["surface"] == "cinema-studio"
    assert s["params"].get("model") != "seedance-2.5"
    assert "cinema" in str(s["params"].get("model", "")).lower() or s["params"].get(
        "model"
    ) == "cinema-studio"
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
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    # canonical master desc anchors must appear
    assert "silver-streaked" in text or "soft square face" in text
    assert "DOURAVITA" in text or "matte white cylindrical" in text
    assert "subway tile" in text or "mid-century kitchen" in text


def test_derived_identity_lock_always_appended_despite_unchanged_word(tmp_path: Path):
    data = _load_fixture()
    # prompt mentions "unchanged" only for background — must still get face/logo lock
    data["boards"][0]["derived"][0]["prompt"] = (
        "Composite the person into the kitchen. Keep the background unchanged."
    )
    p = tmp_path / "unchanged.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "assets" / "frame_1A_start.txt").read_text(encoding="utf-8")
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
    # Parse @ImageN / @id order from prompt ledger lines
    image_ids = []
    for line in prompt.splitlines():
        if "@Image" in line and "/ @" in line:
            # e.g. @Image1 / @char_hero defines ...
            parts = line.split("/ @")
            if len(parts) >= 2:
                aid = parts[1].split()[0].strip()
                image_ids.append(aid)
    assert image_ids, "no @Image ledger lines in prompt"
    # attachment basenames / paths must follow same order for image slots
    atts = board["attachments"]
    # each image_id should map to a path containing that id, in order
    matched_paths = []
    for aid in image_ids:
        hit = next((a for a in atts if aid in a), None)
        assert hit is not None, f"missing attachment for {aid} in {atts}"
        matched_paths.append(hit)
    # relative order among image attachments must match ledger
    indices = [atts.index(p) for p in matched_paths]
    assert indices == sorted(indices), f"attachment order {atts} vs ledger {image_ids}"


def test_missing_beat_shot_or_action_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["beats"][0].pop("shot")
    data["boards"][0]["beats"][1]["action"] = "   "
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
    # must depend on masters that appear as board attachments (generated sheets)
    assert any("master_char_hero" in d or d.startswith("master_") for d in deps)
    assert any("derived_" in d for d in deps)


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
    board = next(s for s in rb["steps"] if s["kind"] == "board_video" and "1A" in s["id"])
    assert board["params"].get("duration") == 25


def test_format_line_single_continuous_take(tmp_path: Path):
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "Single continuous take" in text
    assert "Real-time motion" in text


def test_multi_shot_without_cuts_fails(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["format"] = "multi-shot"
    # beats lack cut type
    p = tmp_path / "multi.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "cut" in r.stdout.lower() or "multi" in r.stdout.lower()


def test_banned_context_phrases_fail(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["beats"][0]["action"] = (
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
    data["boards"][0]["beats"][0]["shot"] = "medium close-up, 85mm, f/1.4, locked-off"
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
    out = tmp_path / "out"
    r = _run("build", str(FIXTURE), "-o", str(out))
    assert r.returncode == 0
    text = (out / "prompts" / "assets" / "frame_1A_start.txt").read_text(encoding="utf-8")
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
    p = tmp_path / "voice.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    board = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "warm mid register" in board
    assert "Pronto." in board
    assert "@char_hero" in board or "char_hero" in board
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    master = next(s for s in rb["steps"] if s["id"] == "master_char_hero")
    assert master["surface"] == "soul-2.0"
    md = (out / "runbook.md").read_text(encoding="utf-8")
    assert "Soul" in md or "soul" in md


def test_dialogue_without_voice_warns(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["dialogue"] = [
        {"character": "char_hero", "line": "Olá.", "action": "nods", "reaction": "soft eyes"}
    ]
    data["boards"][0]["audio"] = "she says Olá"
    # no voice on char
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
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    # first beat should mention ~1s wide / position fix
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
    sample = next(iter(state.values()))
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
    p = tmp_path / "proj.yaml"
    _write_yaml(p, data)
    r1 = _run("build", str(p), "-o", str(out))
    assert r1.returncode == 0, r1.stderr + r1.stdout
    state = json.loads((out / "state.json").read_text(encoding="utf-8"))
    derived_id = next(k for k in state if k.startswith("derived_frame_1A"))
    board_id = next(k for k in state if "board_1A" in k)
    for sid in (derived_id, board_id):
        state[sid]["status"] = "done"
        state[sid]["takes"] = 5
        state[sid]["note"] = "ok"
    (out / "state.json").write_text(
        json.dumps(state, sort_keys=True, indent=2) + "\n", encoding="utf-8"
    )

    # change only board 1A derived prompt → that derived + board should reset
    data["boards"][0]["derived"][0]["prompt"] = (
        data["boards"][0]["derived"][0]["prompt"] + " Slightly tighter framing."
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
    assert all(v["status"] == "pending" for v in state3.values())
    assert all(v["takes"] == 0 for v in state3.values())


def test_cinema_studio_derived_save_to_elements(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["surface"] = "cinema-studio"
    data["boards"][0]["duration"] = 12
    data["boards"][0]["beats"] = [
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
    derived = next(s for s in rb["steps"] if s["id"] == "derived_frame_1A_start")
    post = derived.get("post_actions") or []
    assert any("Save to Elements" in str(x) for x in post), derived
    # non-CS derived (1B still seedance) should not require Save to Elements
    derived_b = next(s for s in rb["steps"] if s["id"] == "derived_frame_1B_start")
    post_b = derived_b.get("post_actions") or []
    assert not any("Save to Elements" in str(x) for x in post_b), derived_b


def test_edit_modes_require_source_video_not_motion(tmp_path: Path):
    data = _load_fixture()
    data["boards"][0]["mode"] = "EXTEND"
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
    data["boards"][0]["uses"] = list(data["boards"][0]["uses"]) + ["motion_cam"]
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
    data["boards"][0]["uses"] = [
        "video_source",
        "char_hero",
        "prod_creatine",
        "loc_kitchen",
        "frame_1A_start",
    ]
    p3 = tmp_path / "extend_ok.yaml"
    _write_yaml(p3, data)
    out = tmp_path / "out"
    r3 = _run("build", str(p3), "-o", str(out))
    assert r3.returncode == 0, r3.stderr + r3.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "@Video1" in text
    assert "source video" in text.lower() or "video_source" in text


def test_zero_cast_emits_exact_0_faces(tmp_path: Path):
    data = _load_fixture()
    # product/location only — no character assets
    data["boards"][0]["uses"] = ["prod_creatine", "loc_kitchen"]
    data["boards"][0]["derived"] = []
    data["boards"][0]["characters"] = None
    data["boards"][0]["locks"] = ["one jar only", "empty kitchen"]
    p = tmp_path / "no_cast.yaml"
    _write_yaml(p, data)
    out = tmp_path / "out"
    r = _run("build", str(p), "-o", str(out))
    assert r.returncode == 0, r.stderr + r.stdout
    text = (out / "prompts" / "1A.txt").read_text(encoding="utf-8")
    assert "EXACT 0" in text
    assert "face" in text.lower() or "no people" in text.lower() or "CHARACTER" in text
    assert "EXACT 1 CHARACTER" not in text
    rb = json.loads((out / "runbook.json").read_text(encoding="utf-8"))
    board = next(s for s in rb["steps"] if s["kind"] == "board_video" and "1A" in s["id"])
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
    data["boards"][0]["derived"][0]["prompt"] = "   "
    p = tmp_path / "empty_derived.yaml"
    _write_yaml(p, data)
    r = _run("validate", str(p))
    assert r.returncode == 1
    assert "FAIL" in r.stdout
    assert "prompt" in r.stdout.lower() or "derived" in r.stdout.lower()

    data["boards"][0]["derived"][0].pop("prompt", None)
    p2 = tmp_path / "missing_derived.yaml"
    _write_yaml(p2, data)
    r2 = _run("validate", str(p2))
    assert r2.returncode == 1
    assert "FAIL" in r2.stdout


def test_beats_out_of_chronological_order_fail(tmp_path: Path):
    data = _load_fixture()
    # cover full duration but swapped order
    data["boards"][0]["beats"] = [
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
    b2 = json.loads(json.dumps(data["boards"][0]))
    b2["id"] = "2A"
    b2["derived"] = [
        {
            "id": "frame_2A_start",
            "from": ["char_hero", "prod_creatine", "loc_kitchen"],
            "prompt": "Start frame for 2A. Keep face and logo unchanged.",
        }
    ]
    b2["uses"] = ["char_hero", "prod_creatine", "loc_kitchen", "frame_2A_start"]
    b10 = json.loads(json.dumps(data["boards"][0]))
    b10["id"] = "10A"
    b10["derived"] = [
        {
            "id": "frame_10A_start",
            "from": ["char_hero", "prod_creatine", "loc_kitchen"],
            "prompt": "Start frame for 10A. Keep face and logo unchanged.",
        }
    ]
    b10["uses"] = ["char_hero", "prod_creatine", "loc_kitchen", "frame_10A_start"]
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
    data["boards"][0]["derived"][0]["from"] = ["char_hero", "audio_room"]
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
