"""Unit tests for scripts/run_research_agent.py (Plan 05-09 / Task 1).

Two-mode orchestrator (D5-08):
  --mode bootstrap → renders initial_briefing.md, exits 0
  --mode finalize  → runs validator, on pass saves cache, on fail with retries
                      remaining writes retry_briefing.md and exits 4 (signal
                      Skill to re-dispatch). After 1 retry already attempted,
                      second failure exits 3.

All tests inject a `validator_runner` callable (lambda ws: 0|3) so we don't
shell out to a real validator subprocess.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest
import yaml

# Make `scripts.<module>` importable.
SKILL_ROOT = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(SKILL_ROOT) not in sys.path:
    sys.path.insert(0, str(SKILL_ROOT))

from scripts import run_research_agent as rra  # noqa: E402


# ---------------------------------------------------------------------------
# Helpers — minimal valid voz_cliente.yaml on disk for finalize tests.
# ---------------------------------------------------------------------------


def _make_voz(cache_safe: bool = True) -> dict:
    return {
        "research_run_id": "VR-2026-04-29-creatina-test",
        "research_data": "2026-04-29",
        "pipeline_version": "1.0",
        "cache_safe": cache_safe,
        "cache_validade": "2026-07-29",
        "fontes_pesquisadas": [
            {
                "canal": "reddit", "apify_actor": "trudax/reddit-scraper",
                "n_brutos": 100, "n_aceitos": 100,
                "data": "2026-04-29T00:00:00Z", "cost_usd": 0.30,
            }
        ],
        "quotes_brutas": [],
        "vocabulario": {"in": ["a"]*10, "out": []},
        "metaforas_recorrentes": [],
        "objecoes_mapeadas": [],
        "competidores_atacaveis": [],
    }


def _populate_outputs(ws: Path, *, cache_safe: bool = True) -> None:
    """Write the 7 expected outputs so finalize doesn't fail on missing files."""
    research = ws / "research"
    research.mkdir(parents=True, exist_ok=True)
    voz = _make_voz(cache_safe=cache_safe)
    (research / "voz_cliente.yaml").write_text(
        yaml.safe_dump(voz, allow_unicode=True), encoding="utf-8"
    )
    (research / "objecoes-mapeadas.yaml").write_text("objecoes: []\n")
    (research / "concorrencia.yaml").write_text("competidores: []\n")
    (research / "vocabulario.yaml").write_text("in: []\nout: []\n")
    (research / "metaforas.txt").write_text("- exemplo\n")
    (research / "research-report.md").write_text("# report\n")
    (research / "briefing-suggestions.yaml").write_text("personas: []\n")


def _briefing_json(tmp_path: Path, slug: str = "creatina-test") -> Path:
    p = tmp_path / "briefing.json"
    p.write_text(json.dumps({
        "nicho": "creatina suplementacao 50+",
        "produto": {
            "nome": "Creatina DouraVita 300g",
            "categoria": "suplemento",
            "marca": "Douravita",
        },
        "publico_alvo": "homens 50+ ativos",
        "profundidade": "standard",
        "campanha_slug": slug,
    }))
    return p


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


def test_bootstrap_creates_partial_dir(tmp_path: Path):
    briefing = _briefing_json(tmp_path)
    ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    rc = rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
    ])
    assert rc == 0
    assert (ws / "research" / ".partial" / "initial_briefing.md").exists()


def test_initial_briefing_contains_required_sections(tmp_path: Path):
    briefing = _briefing_json(tmp_path)
    ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
    ])
    text = (ws / "research" / ".partial" / "initial_briefing.md").read_text()
    # Required sections / hints
    assert "creatina suplementacao 50+" in text
    assert "Creatina DouraVita 300g" in text
    assert "standard" in text
    assert "$25" in text or "25" in text
    # All 7 required output filenames must be referenced.
    for fname in rra.REQUIRED_OUTPUTS:
        assert fname in text, f"missing reference to {fname}"
    # Reference to spec
    assert "research-agent.spec.md" in text


def test_initial_briefing_pt_br(tmp_path: Path):
    briefing = _briefing_json(tmp_path)
    ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
    ])
    text = (ws / "research" / ".partial" / "initial_briefing.md").read_text().lower()
    # Heuristic: contains at least one PT-BR cue
    assert any(token in text for token in ("voz do cliente", "cache_safe",
                                           "reclame aqui", "cache",
                                           "constraints", "outputs"))
    # And NOT mostly English
    assert "you are" not in text


def test_finalize_missing_files_exits_2(tmp_path: Path):
    briefing = _briefing_json(tmp_path)
    ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
    ])
    # Don't populate outputs.
    rc = rra.main([
        "--mode", "finalize",
        "--workspace", str(ws),
    ])
    assert rc == rra.EXIT_MISSING


def test_finalize_runs_validator(tmp_path: Path):
    briefing = _briefing_json(tmp_path)
    ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
    ])
    _populate_outputs(ws, cache_safe=False)  # cache_safe=false so save skipped
    calls = []

    def runner(workspace):
        calls.append(workspace)
        return 0

    rc = rra.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=runner,
    )
    assert rc == 0
    assert len(calls) == 1


def test_finalize_validator_fail_first_attempt_writes_retry_briefing(
    tmp_path: Path,
):
    briefing = _briefing_json(tmp_path)
    ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
    ])
    _populate_outputs(ws)
    rc = rra.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 3,
    )
    assert rc == rra.EXIT_RETRY  # 4
    retry_path = ws / "research" / ".partial" / "retry_briefing.md"
    assert retry_path.exists()
    assert "RETRY" in retry_path.read_text()
    # Retry counter bumped to 1
    counter = (ws / "research" / ".partial" / "retry_count.txt").read_text().strip()
    assert counter == "1"


def test_finalize_validator_fail_second_attempt_exits_3(tmp_path: Path):
    briefing = _briefing_json(tmp_path)
    ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
    ])
    _populate_outputs(ws)
    # Simulate retry already attempted once.
    (ws / "research" / ".partial" / "retry_count.txt").write_text("1")
    rc = rra.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 3,
    )
    assert rc == rra.EXIT_FAIL  # 3


def test_finalize_passes_runs_cache_save(tmp_path: Path, monkeypatch):
    briefing = _briefing_json(tmp_path)
    ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
    ])
    _populate_outputs(ws, cache_safe=True)

    saved: list[tuple[str, dict]] = []

    def fake_save(slug: str, data: dict):
        saved.append((slug, data))
        return tmp_path / "fake.yaml"

    monkeypatch.setattr(rra, "cache_save", fake_save)

    rc = rra.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    assert rc == 0
    assert len(saved) == 1
    slug, data = saved[0]
    assert slug == "creatina-test"
    assert data["cache_safe"] is True


def test_finalize_cache_save_skipped_if_unsafe(tmp_path: Path, monkeypatch):
    briefing = _briefing_json(tmp_path)
    ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
    ])
    _populate_outputs(ws, cache_safe=False)

    called = []

    def fake_save(slug: str, data: dict):
        called.append(slug)
        # Mirror real lib.research_cache.save: would raise CacheUnsafe.
        from lib.research_cache import CacheUnsafe
        raise CacheUnsafe("cache_safe must be literal True")

    monkeypatch.setattr(rra, "cache_save", fake_save)

    rc = rra.main(
        ["--mode", "finalize", "--workspace", str(ws)],
        validator_runner=lambda _ws: 0,
    )
    # validator passed → exit 0 even though cache save was skipped.
    assert rc == 0
    # save was attempted exactly once (orchestrator delegates the gate).
    assert len(called) == 1


def test_resume_skips_existing_raw_files(tmp_path: Path):
    briefing = _briefing_json(tmp_path)
    ws_base = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    # Pre-populate raw/reddit.json BEFORE bootstrap.
    raw_dir = ws_base / "research" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    (raw_dir / "reddit.json").write_text(json.dumps({"items": []}))

    rc = rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws_base),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
    ])
    assert rc == 0
    text = (ws_base / "research" / ".partial" / "initial_briefing.md").read_text()
    # Resume hint must mention reddit.json so subagente knows not to re-run Apify.
    assert "reddit.json" in text


# ---------------------------------------------------------------------------
# WR-08 regression: malformed research_run_id slug → cache_skip_invalid_slug
# ---------------------------------------------------------------------------


def test_wr08_malformed_rrid_emits_cache_skip_invalid_slug(tmp_path: Path, monkeypatch):
    """WR-08: a research_run_id with a trailing dash ('VR-2026-04-29-')
    yields an empty slug under the rrid-fallback. The orchestrator must
    emit a cache_skip_invalid_slug event AND must NOT call cache_save."""
    briefing = _briefing_json(tmp_path)
    ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
    ])
    # Force the rrid-fallback path by removing the saved briefing.json so
    # campanha_slug isn't read from there. Then write a voz_cliente.yaml
    # whose research_run_id has a malformed (uppercase) slug suffix.
    saved = ws / "research" / ".partial" / "briefing.json"
    if saved.exists():
        saved.unlink()
    voz = _make_voz(cache_safe=True)
    voz["research_run_id"] = "VR-2026-04-29-NotALowerSlug"  # uppercase = invalid
    research = ws / "research"
    research.mkdir(parents=True, exist_ok=True)
    (research / "voz_cliente.yaml").write_text(
        yaml.safe_dump(voz, allow_unicode=True), encoding="utf-8"
    )
    # Required side-files for finalize.
    (research / "objecoes-mapeadas.yaml").write_text("objecoes: []\n")
    (research / "concorrencia.yaml").write_text("competidores: []\n")
    (research / "vocabulario.yaml").write_text("in: []\nout: []\n")
    (research / "metaforas.txt").write_text("- exemplo\n")
    (research / "research-report.md").write_text("# report\n")
    (research / "briefing-suggestions.yaml").write_text("personas: []\n")

    saved_calls = []

    def fake_save(slug, data):
        saved_calls.append(slug)
        return tmp_path / "fake.yaml"

    monkeypatch.setattr(rra, "cache_save", fake_save)

    rc = rra.main(
        ["--mode", "finalize", "--workspace", str(ws), "--trace-id", "test-wr08"],
        validator_runner=lambda _ws: 0,
    )
    assert rc == 0
    assert saved_calls == [], (
        f"cache_save must NOT be called for invalid slug; got {saved_calls}"
    )
    from lib.logger import tail
    events = tail(ws, phase="research")
    invalid = [e for e in events if e["event"] == "cache_skip_invalid_slug"]
    assert invalid, f"expected cache_skip_invalid_slug in {[e['event'] for e in events]}"
    assert invalid[0]["attempted_slug"] == "NotALowerSlug"


# ---------------------------------------------------------------------------
# WR-07 regression: --day omitted with non-canonical path → exit 2
# ---------------------------------------------------------------------------


def test_wr07_missing_day_with_bad_path_shape_returns_exit_2(tmp_path: Path, capsys):
    """If --day is omitted AND the workspace path's parent isn't YYYY-MM-DD,
    bootstrap must NOT silently use the parent.name as a day label — it must
    fail with EXIT_MISSING (2) and a clear error pointing the operator at
    --day."""
    briefing = _briefing_json(tmp_path)
    # Path with non-date parent: <tmp>/random/creatina-test
    ws_bad = tmp_path / "random" / "creatina-test"

    rc = rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws_bad),
        "--briefing-json", str(briefing),
        # NO --day
    ])
    assert rc == rra.EXIT_MISSING
    err = capsys.readouterr().err
    assert "YYYY-MM-DD" in err
    assert "--day" in err


def test_wr07_inferred_day_yyyy_mm_dd_still_works(tmp_path: Path):
    """Sanity check: when the parent IS YYYY-MM-DD, the inferred fallback
    still works (regression guard against being too strict)."""
    briefing = _briefing_json(tmp_path)
    ws_ok = tmp_path / "ws" / "2026-04-29" / "creatina-test"

    rc = rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws_ok),
        "--briefing-json", str(briefing),
        # NO --day — fallback path
    ])
    assert rc == 0
    assert (ws_ok / "research" / ".partial" / "initial_briefing.md").exists()


# ---------------------------------------------------------------------------
# WR-05 regression: corrupt cache index entries emit cache_index_skip event
# ---------------------------------------------------------------------------


def test_wr05_cache_index_skip_event_on_corrupted_yaml(tmp_path, monkeypatch):
    """WR-05: a corrupt YAML in references/research_global/ MUST be skipped
    AND surface a `cache_index_skip` jsonl event so the operator notices the
    rot rather than silently proceeding with a smaller cache index."""
    fake_cache_dir = tmp_path / "research_global"
    fake_cache_dir.mkdir()
    (fake_cache_dir / "ok.yaml").write_text("cache_validade: 2026-12-31\n")
    # Deliberate YAML corruption: unbalanced bracket.
    (fake_cache_dir / "rotten.yaml").write_text("cache_validade: [unclosed\n")

    monkeypatch.setattr(rra, "RESEARCH_GLOBAL_DIR", fake_cache_dir)

    briefing = _briefing_json(tmp_path)
    ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
    rc = rra.main([
        "--mode", "bootstrap",
        "--workspace", str(ws),
        "--briefing-json", str(briefing),
        "--day", "2026-04-29",
        "--trace-id", "test-wr05",
    ])
    assert rc == 0

    # Event must be in the jsonl log.
    from lib.logger import tail
    events = tail(ws, phase="research")
    skip_events = [e for e in events if e["event"] == "cache_index_skip"]
    assert skip_events, f"expected cache_index_skip in {[e['event'] for e in events]}"
    assert "rotten.yaml" in skip_events[0]["file"]


# ---------------------------------------------------------------------------
# WR-05 regression: schema is loaded once, not per save()
# ---------------------------------------------------------------------------


def test_wr05_schema_load_is_memoised(tmp_path, monkeypatch):
    """WR-05: _load_schema is now memoised by (path, mtime). Saving the
    same cache twice must NOT trigger two filesystem reads of the schema."""
    from lib import research_cache as rc
    # Force a fresh cache (clear any prior test run's entries).
    rc._load_schema_for.cache_clear()

    real_read_text = Path.read_text
    schema_reads = {"count": 0}

    def _spy_read_text(self, *args, **kwargs):
        if str(self).endswith("research_global.schema.json"):
            schema_reads["count"] += 1
        return real_read_text(self, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", _spy_read_text)

    # Two _load_schema invocations on the same file → exactly one disk read.
    rc._load_schema()
    rc._load_schema()
    assert schema_reads["count"] == 1, (
        f"expected single schema read; got {schema_reads['count']}"
    )


# ---------------------------------------------------------------------------
# Phase 5.1 closure: WIRING_GAP-1 (research finalize status) +
# WIRING_GAP-7 (trace_id_root-derived --trace-id default).
# ---------------------------------------------------------------------------


class TestPhase51StatusTransition:
    """Plan 05.1-03: finalize must mutate phases.phase_1_research.status
    inside PipelineState.transaction (mirror of build_copy.py:553-582)."""

    def test_finalize_marks_phase_1_research_completed_on_validator_pass(
        self, tmp_path: Path, monkeypatch
    ):
        briefing = _briefing_json(tmp_path)
        ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
        rra.main([
            "--mode", "bootstrap",
            "--workspace", str(ws),
            "--briefing-json", str(briefing),
            "--day", "2026-04-29",
        ])
        _populate_outputs(ws, cache_safe=False)  # cache_safe=false → save skipped harmlessly

        # Stub cache_save to no-op (we're testing status transition, not cache).
        monkeypatch.setattr(rra, "cache_save",
                            lambda slug, data: tmp_path / "fake.yaml")

        rc = rra.main(
            ["--mode", "finalize", "--workspace", str(ws)],
            validator_runner=lambda _ws: 0,
        )
        assert rc == rra.EXIT_OK

        from lib.pipeline_state import PipelineState
        state = PipelineState.read(ws).data
        phase = state["phases"]["phase_1_research"]
        assert phase["status"] == "completed", (
            f"expected status=completed; got {phase!r}"
        )
        assert isinstance(phase.get("ended"), str) and "T" in phase["ended"], (
            f"expected ISO-8601 ended timestamp; got {phase.get('ended')!r}"
        )

    def test_finalize_marks_phase_1_research_failed_on_retry_exhausted(
        self, tmp_path: Path
    ):
        briefing = _briefing_json(tmp_path)
        ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
        rra.main([
            "--mode", "bootstrap",
            "--workspace", str(ws),
            "--briefing-json", str(briefing),
            "--day", "2026-04-29",
        ])
        _populate_outputs(ws)

        # First finalize: validator fails, retry counter bumps to 1, exit 4.
        rc1 = rra.main(
            ["--mode", "finalize", "--workspace", str(ws)],
            validator_runner=lambda _ws: 3,
        )
        assert rc1 == rra.EXIT_RETRY

        # After retry-in-flight, status must NOT yet be "failed" — a retry is
        # still pending. It should remain "pending" or "in_progress".
        from lib.pipeline_state import PipelineState
        mid_state = PipelineState.read(ws).data
        mid_status = mid_state["phases"]["phase_1_research"]["status"]
        assert mid_status != "failed", (
            f"retry-in-flight must not be failed; got {mid_status!r}"
        )
        assert mid_status != "completed", (
            f"retry-in-flight must not be completed; got {mid_status!r}"
        )

        # Second finalize: validator fails again, retry exhausted, exit 3,
        # status MUST become "failed".
        rc2 = rra.main(
            ["--mode", "finalize", "--workspace", str(ws)],
            validator_runner=lambda _ws: 3,
        )
        assert rc2 == rra.EXIT_FAIL

        final_state = PipelineState.read(ws).data
        phase = final_state["phases"]["phase_1_research"]
        assert phase["status"] == "failed", (
            f"expected status=failed after retry exhausted; got {phase!r}"
        )

    def test_finalize_status_mutation_is_atomic(
        self, tmp_path: Path, monkeypatch
    ):
        """The mutation must go through PipelineState.transaction so the
        new state passes checksum verification on subsequent .read."""
        briefing = _briefing_json(tmp_path)
        ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
        rra.main([
            "--mode", "bootstrap",
            "--workspace", str(ws),
            "--briefing-json", str(briefing),
            "--day", "2026-04-29",
        ])
        _populate_outputs(ws, cache_safe=False)
        monkeypatch.setattr(rra, "cache_save",
                            lambda slug, data: tmp_path / "fake.yaml")

        # Pre-set status to "in_progress" via a transaction so we can assert
        # the finalize transition lands on "completed" with valid checksum.
        from lib.pipeline_state import PipelineState
        with PipelineState.transaction(ws, holder_label="test-seed") as txn:
            phases = txn.data.setdefault("phases", {})
            phases.setdefault("phase_1_research", {"status": "pending"})
            phases["phase_1_research"]["status"] = "in_progress"

        rc = rra.main(
            ["--mode", "finalize", "--workspace", str(ws)],
            validator_runner=lambda _ws: 0,
        )
        assert rc == rra.EXIT_OK

        # PipelineState.read raises on checksum mismatch — this confirms
        # atomic write path was used.
        state = PipelineState.read(ws).data
        assert state["phases"]["phase_1_research"]["status"] == "completed"


class TestPhase51TraceIdDefault:
    """Plan 05.1-03: --trace-id default derives from pipeline_state.trace_id_root
    with a `-research` suffix; explicit --trace-id always wins; missing
    pipeline_state falls back to the legacy literal."""

    def test_default_trace_id_derives_from_pipeline_state_trace_id_root(
        self, tmp_path: Path, monkeypatch
    ):
        briefing = _briefing_json(tmp_path)
        ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
        rra.main([
            "--mode", "bootstrap",
            "--workspace", str(ws),
            "--briefing-json", str(briefing),
            "--day", "2026-04-29",
        ])
        _populate_outputs(ws, cache_safe=False)
        monkeypatch.setattr(rra, "cache_save",
                            lambda slug, data: tmp_path / "fake.yaml")

        from lib.pipeline_state import PipelineState
        trace_root = PipelineState.read(ws).data["trace_id_root"]
        assert trace_root, "bootstrap must populate trace_id_root"

        rc = rra.main(
            ["--mode", "finalize", "--workspace", str(ws)],
            validator_runner=lambda _ws: 0,
        )
        assert rc == rra.EXIT_OK

        from lib.logger import tail
        events = tail(ws, phase="research")
        expected = f"{trace_root}-research"
        matching = [e for e in events if e.get("trace_id") == expected]
        assert matching, (
            f"expected at least one event with trace_id={expected!r}; "
            f"got trace_ids={sorted({e.get('trace_id') for e in events})}"
        )

    def test_explicit_trace_id_overrides_pipeline_state(
        self, tmp_path: Path, monkeypatch
    ):
        briefing = _briefing_json(tmp_path)
        ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"
        rra.main([
            "--mode", "bootstrap",
            "--workspace", str(ws),
            "--briefing-json", str(briefing),
            "--day", "2026-04-29",
        ])
        _populate_outputs(ws, cache_safe=False)
        monkeypatch.setattr(rra, "cache_save",
                            lambda slug, data: tmp_path / "fake.yaml")

        from lib.pipeline_state import PipelineState
        trace_root = PipelineState.read(ws).data["trace_id_root"]

        rc = rra.main(
            ["--mode", "finalize", "--workspace", str(ws),
             "--trace-id", "custom-trace-id"],
            validator_runner=lambda _ws: 0,
        )
        assert rc == rra.EXIT_OK

        from lib.logger import tail
        events = tail(ws, phase="research")
        # The explicit value must appear; the default-derived form must NOT.
        custom_hits = [e for e in events if e.get("trace_id") == "custom-trace-id"]
        derived = f"{trace_root}-research"
        derived_hits = [e for e in events if e.get("trace_id") == derived]
        assert custom_hits, (
            f"expected explicit trace_id=custom-trace-id; got "
            f"{sorted({e.get('trace_id') for e in events})}"
        )
        assert not derived_hits, (
            f"explicit override must suppress derived default; "
            f"unexpected events with {derived!r}: {derived_hits}"
        )

    def test_trace_id_falls_back_when_pipeline_state_missing(
        self, tmp_path: Path
    ):
        """Pre-bootstrap workspace path with no pipeline_state.json — the
        --trace-id default resolution must NOT crash. We exercise the
        bootstrap path (which writes its own bootstrap_complete event)
        and confirm the trace_id used is the legacy literal."""
        briefing = _briefing_json(tmp_path)
        # Use a workspace path whose canonical layout would normally bootstrap;
        # but we will NOT pre-create pipeline_state.json — bootstrap itself
        # writes it. The scenario we want is the args.workspace dir not
        # containing pipeline_state.json at the moment --trace-id resolves,
        # which is exactly what happens during bootstrap mode.
        ws = tmp_path / "ws" / "2026-04-29" / "creatina-test"

        rc = rra.main([
            "--mode", "bootstrap",
            "--workspace", str(ws),
            "--briefing-json", str(briefing),
            "--day", "2026-04-29",
        ])
        assert rc == rra.EXIT_OK

        from lib.logger import tail
        events = tail(ws, phase="research")
        # The bootstrap_complete event was emitted before pipeline_state
        # could be read for trace_id resolution.
        boot = [e for e in events if e["event"] == "bootstrap_complete"]
        assert boot, f"expected bootstrap_complete in {[e['event'] for e in events]}"
        # Legacy literal fallback (workspace dir didn't yet exist when default
        # resolved at args-parse time).
        assert boot[0]["trace_id"] == "research-orchestrator", (
            f"expected legacy fallback trace_id; got {boot[0]['trace_id']!r}"
        )
