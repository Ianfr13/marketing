"""Phase 9.2: extract_reference_images contract (Plan 09.2-01).

Reference-image injection breaks the label-hallucination observed across all
20 PNGs in workspace/2026-05-07/omega-3/output (Phase 9 evidence): without
an anchor image, Nano Banana Pro hallucinates the product label fresh each
render ('Profisssio rianon', 'Photoprealertium', etc.).

Contract:
- ``foto_referencia`` (str) is shorthand for one-element ``fotos_referencia``
- both fields together → PromptBuildError
- each path must pass ``assert_valid_relative_path`` (D-040)
- extension must be png/jpg/jpeg/webp (case-insensitive)
- file must exist on disk
- max 4 entries (Nano Banana cap)
- audit-event ``reference_images_extracted`` written when ws is supplied
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from lib.prompt_builder import PromptBuildError, extract_reference_images


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _put_png(root: Path, rel: str) -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    # Minimal PNG signature; size doesn't matter for path/ext validation
    p.write_bytes(b"\x89PNG\r\n\x1a\nfake")
    return p


# ---------------------------------------------------------------------------
# Task 1 — happy paths + validation
# ---------------------------------------------------------------------------


def test_empty_briefing_returns_empty_list(tmp_path: Path) -> None:
    assert extract_reference_images({}, project_root=tmp_path) == []


def test_briefing_without_produto_returns_empty_list(tmp_path: Path) -> None:
    assert extract_reference_images({"nicho": "x"}, project_root=tmp_path) == []


def test_foto_referencia_singular_resolves_to_single_path(tmp_path: Path) -> None:
    target = _put_png(tmp_path, "brand/omega-3/pote-frente.png")
    briefing = {"produto": {"foto_referencia": "brand/omega-3/pote-frente.png"}}
    out = extract_reference_images(briefing, project_root=tmp_path)
    assert out == [target.resolve()]


def test_fotos_referencia_list_resolves_multiple(tmp_path: Path) -> None:
    p1 = _put_png(tmp_path, "brand/omega-3/a.png")
    p2 = _put_png(tmp_path, "brand/omega-3/b.jpg")
    briefing = {"produto": {"fotos_referencia": [
        "brand/omega-3/a.png",
        "brand/omega-3/b.jpg",
    ]}}
    out = extract_reference_images(briefing, project_root=tmp_path)
    assert out == [p1.resolve(), p2.resolve()]


def test_both_singular_and_list_raises(tmp_path: Path) -> None:
    _put_png(tmp_path, "brand/x.png")
    briefing = {"produto": {
        "foto_referencia": "brand/x.png",
        "fotos_referencia": ["brand/x.png"],
    }}
    with pytest.raises(PromptBuildError, match="cannot coexist|both"):
        extract_reference_images(briefing, project_root=tmp_path)


def test_path_traversal_rejected(tmp_path: Path) -> None:
    briefing = {"produto": {"foto_referencia": "../../etc/passwd"}}
    with pytest.raises(Exception):  # ConventionViolation or PromptBuildError
        extract_reference_images(briefing, project_root=tmp_path)


def test_absolute_path_rejected(tmp_path: Path) -> None:
    briefing = {"produto": {"foto_referencia": "/etc/passwd"}}
    with pytest.raises(Exception):
        extract_reference_images(briefing, project_root=tmp_path)


def test_wrong_extension_rejected(tmp_path: Path) -> None:
    _put_png(tmp_path, "brand/x.txt")
    briefing = {"produto": {"foto_referencia": "brand/x.txt"}}
    with pytest.raises(PromptBuildError, match="extension|png|jpg"):
        extract_reference_images(briefing, project_root=tmp_path)


def test_missing_file_on_disk_rejected(tmp_path: Path) -> None:
    briefing = {"produto": {"foto_referencia": "brand/missing.png"}}
    with pytest.raises(PromptBuildError, match="not found|missing|exist"):
        extract_reference_images(briefing, project_root=tmp_path)


def test_more_than_four_entries_rejected(tmp_path: Path) -> None:
    paths = []
    for i in range(5):
        rel = f"brand/p{i}.png"
        _put_png(tmp_path, rel)
        paths.append(rel)
    briefing = {"produto": {"fotos_referencia": paths}}
    with pytest.raises(PromptBuildError, match="4|cap|max"):
        extract_reference_images(briefing, project_root=tmp_path)


def test_extensions_case_insensitive(tmp_path: Path) -> None:
    p = _put_png(tmp_path, "brand/UPPER.PNG")
    briefing = {"produto": {"foto_referencia": "brand/UPPER.PNG"}}
    out = extract_reference_images(briefing, project_root=tmp_path)
    assert out == [p.resolve()]


def test_webp_extension_accepted(tmp_path: Path) -> None:
    p = _put_png(tmp_path, "brand/x.webp")
    briefing = {"produto": {"foto_referencia": "brand/x.webp"}}
    out = extract_reference_images(briefing, project_root=tmp_path)
    assert out == [p.resolve()]


# ---------------------------------------------------------------------------
# Task 2 — audit event when ws supplied
# ---------------------------------------------------------------------------


def _read_foundation_log(ws: Path) -> list[dict]:
    from lib.logger import merge

    merge(ws, phase="foundation")
    log_path = ws / ".log" / "foundation.jsonl"
    if not log_path.exists():
        return []
    return [
        json.loads(line)
        for line in log_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def test_audit_event_emitted_when_ws_supplied(tmp_path: Path) -> None:
    ws = tmp_path / "ws"
    ws.mkdir()
    _put_png(tmp_path, "brand/x.png")
    briefing = {"produto": {"foto_referencia": "brand/x.png"}}
    out = extract_reference_images(
        briefing, project_root=tmp_path, ws=ws, trace_id="r1"
    )
    assert len(out) == 1
    events = [e for e in _read_foundation_log(ws)
              if e.get("event") == "reference_images_extracted"]
    assert len(events) == 1
    e = events[0]
    assert e["count"] == 1
    assert e["paths"] == [str(out[0])]


def test_no_audit_event_without_ws(tmp_path: Path) -> None:
    ws = tmp_path / "ws"
    ws.mkdir()
    extract_reference_images({}, project_root=tmp_path)  # ws=None default
    events = [e for e in _read_foundation_log(ws)
              if e.get("event") == "reference_images_extracted"]
    assert events == []
