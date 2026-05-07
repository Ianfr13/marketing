"""Tests for bucket_floor_mode contract (Plan 08.5-05 / closes BUG-5 + ROADMAP §SC#6).

The opt-in `defaults.bucket_floor_mode` flips the volume_bucket check (§6.3 in
research-agent.spec.md) between three modes so small campaigns can validate
without disabling the check entirely:

  - strict       (default — back-compat): each bucket needs ≥ 60% × target.
  - proportional: floor scales with `min(volume_scraped/target_total, 1.0)` —
                  small campaigns under target_total (145) hit a smaller floor;
                  large campaigns ≥ target_total clamp to strict behaviour.
  - off:          skip the bucket check entirely (info-only Issue).

Tests pin the wiring on three layers:
  - validate_research_external._check_buckets — pure-Python check honors mode.
  - validate_research_external.main — CLI flag + voz/briefing precedence.
  - lib.iniciar.IniciarInput — defaults schema accepts the new key.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Make `lib` and the `scripts/` siblings importable.
_SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
_SCRIPTS_DIR = _SKILL_DIR / "scripts"
for _p in (_SKILL_DIR, _SCRIPTS_DIR):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import validate_research_external as vre  # noqa: E402


# ---------------------------------------------------------------------------
# Fixture builders
# ---------------------------------------------------------------------------


def _voz_with_counts(counts: dict[str, int]) -> dict:
    """Build a minimal voz dict with N quotes per sentimento bucket.

    Only the fields _check_buckets reads (`quotes_brutas[*].sentimento`) need
    to exist. We synthesise stable ids so the resulting dict is deterministic
    for snapshot-style assertions.
    """
    quotes: list[dict] = []
    counter = 1
    for bucket, n in counts.items():
        for _ in range(n):
            quotes.append({
                "id": f"Q{counter:03d}",
                "texto": f"sample quote for bucket {bucket}",
                "sentimento": bucket,
            })
            counter += 1
    return {"quotes_brutas": quotes}


def _voz_zero_quotes() -> dict:
    return {"quotes_brutas": []}


def _voz_small_campaign() -> dict:
    """Small-campaign fixture: 40 total quotes, far below target_total=145.

    With proportional mode the floor scales by 40/145 ≈ 0.276, so the per-
    bucket floors become approximately:
      dor: int(30 * 0.276)  = 8
      desejo: int(18 * 0.276) = 4
      objecao: int(18 * 0.276) = 4
      prova-social: int(12 * 0.276) = 3
      mito: int(9 * 0.276) = 2

    Counts here CLEAR each proportional floor (10/5/5/3/2 = 25 quotes, padded
    with 15 'extra' quotes outside the 5 buckets so total_quotes=40 hits the
    intended scale factor).
    """
    counts = {
        "dor":          10,
        "desejo":        5,
        "objecao":       5,
        "prova-social":  3,
        "mito":          2,
    }
    voz = _voz_with_counts(counts)
    # Pad to 40 total quotes with off-bucket sentimentos (mirrors real-world
    # mixed labels post-classify). The check only counts known buckets so
    # padding never inflates them.
    for i in range(15):
        voz["quotes_brutas"].append({
            "id": f"PAD{i:03d}",
            "texto": "off-bucket padding",
            "sentimento": "neutro",
        })
    return voz


def _voz_large_campaign() -> dict:
    """Large-campaign fixture: > target_total=145 quotes; proportional clamps to 1.0."""
    counts = {
        "dor":          50,  # ≥ strict floor 30
        "desejo":       30,  # ≥ strict floor 18
        "objecao":      30,  # ≥ strict floor 18
        "prova-social": 20,  # ≥ strict floor 12
        "mito":         15,  # ≥ strict floor 9
    }
    return _voz_with_counts(counts)


# ---------------------------------------------------------------------------
# B1: mode="off" — info issue, no fails
# ---------------------------------------------------------------------------


def test_b1_off_mode_skips_check_entirely() -> None:
    voz = _voz_zero_quotes()
    issues = vre._check_buckets(voz, mode="off")
    fails = [i for i in issues if i.severity == "fail"]
    infos = [i for i in issues if i.severity == "info"]
    assert fails == [], f"off mode must produce zero fails, got: {fails}"
    assert len(infos) == 1, f"expected exactly 1 info issue, got: {infos}"
    assert "off" in infos[0].message.lower()
    assert infos[0].check == "volume_bucket"


# ---------------------------------------------------------------------------
# B2: mode="strict" (default, back-compat) — same fails as legacy behaviour
# ---------------------------------------------------------------------------


def test_b2_strict_mode_fails_each_bucket_under_60pct_floor() -> None:
    voz = _voz_small_campaign()
    issues = vre._check_buckets(voz, mode="strict")
    fails = [i for i in issues if i.severity == "fail"]
    # All 5 buckets are under 60% of target (10<30, 5<18, 5<18, 3<12, 2<9).
    fail_buckets = sorted(
        msg.split("'")[1] for msg in (f.message for f in fails) if "'" in msg
    )
    assert fail_buckets == sorted(["dor", "desejo", "objecao", "prova-social", "mito"]), (
        f"strict mode must fail every under-floor bucket, got: {fail_buckets}"
    )


def test_b2b_strict_is_default_when_mode_kwarg_omitted() -> None:
    """Back-compat: callers that don't pass mode= get strict semantics."""
    voz = _voz_small_campaign()
    issues_default = vre._check_buckets(voz)
    issues_strict = vre._check_buckets(voz, mode="strict")
    # Same set of fail buckets (issue order + count must match).
    assert [i.message for i in issues_default] == [i.message for i in issues_strict]


# ---------------------------------------------------------------------------
# B3: mode="proportional" + small-campaign counts at scaled floors → no fails
# ---------------------------------------------------------------------------


def test_b3_proportional_passes_when_scaled_floors_are_met() -> None:
    voz = _voz_small_campaign()
    issues = vre._check_buckets(voz, mode="proportional")
    fails = [i for i in issues if i.severity == "fail"]
    assert fails == [], (
        f"proportional mode with counts above scaled floors must produce zero fails, "
        f"got: {[(f.check, f.message) for f in fails]}"
    )


# ---------------------------------------------------------------------------
# B4: mode="proportional" still fails for under-scaled-floor buckets
# ---------------------------------------------------------------------------


def test_b4_proportional_fails_when_count_below_scaled_floor() -> None:
    """Counts so low that even the scaled floor is unreachable still fail."""
    # 40 total → scale ≈ 0.276 → dor floor = int(30 * 0.276) = 8.
    # Set dor = 2 (below 8) but other buckets still meet their scaled floors.
    counts = {
        "dor":          2,   # below scaled floor 8
        "desejo":       5,   # ≥ scaled floor 4
        "objecao":      5,   # ≥ scaled floor 4
        "prova-social": 3,   # ≥ scaled floor 3
        "mito":         2,   # ≥ scaled floor 2
    }
    voz = _voz_with_counts(counts)
    # Pad to 40 total so the scale factor matches the small-campaign math.
    for i in range(23):
        voz["quotes_brutas"].append({
            "id": f"PAD{i:03d}",
            "texto": "padding",
            "sentimento": "neutro",
        })
    issues = vre._check_buckets(voz, mode="proportional")
    fails = [i for i in issues if i.severity == "fail"]
    assert len(fails) == 1, f"expected exactly one bucket fail, got: {fails}"
    assert "dor" in fails[0].message
    assert "proportional" in fails[0].message


# ---------------------------------------------------------------------------
# B5: large-campaign + proportional → clamps to strict (scale=1.0)
# ---------------------------------------------------------------------------


def test_b5_proportional_clamps_to_strict_for_large_campaigns() -> None:
    voz = _voz_large_campaign()
    issues_strict = vre._check_buckets(voz, mode="strict")
    issues_prop = vre._check_buckets(voz, mode="proportional")
    fails_strict = [i.message for i in issues_strict if i.severity == "fail"]
    fails_prop = [i.message for i in issues_prop if i.severity == "fail"]
    # Large fixture is at-or-above strict floor for every bucket → both modes
    # must produce identical results (zero fails).
    assert fails_strict == [], f"strict on large fixture should pass: {fails_strict}"
    assert fails_prop == [], f"proportional on large fixture should pass: {fails_prop}"


# ---------------------------------------------------------------------------
# B6: invalid mode → main() returns EXIT_MISSING (config-validation time)
# ---------------------------------------------------------------------------


def test_b6_invalid_mode_via_cli_returns_exit_missing(tmp_path: Path) -> None:
    """Bad --bucket-floor-mode value short-circuits before any validation work."""
    ws = tmp_path / "ws"
    (ws / "research").mkdir(parents=True)
    # Validator never reaches this file — the mode flag is rejected first.
    (ws / "research" / "voz_cliente.yaml").write_text("research_run_id: test\n")
    code = vre.main([
        "--workspace", str(ws),
        "--trace-id", "t-bad-mode",
        "--bucket-floor-mode", "strict-ish",
        "--skip-topic-drift",
    ])
    assert code == vre.EXIT_MISSING


# ---------------------------------------------------------------------------
# B7: invalid bucket_floor_mode in IniciarInput.defaults → ValueError at validation time
# ---------------------------------------------------------------------------


def test_b7_iniciar_input_rejects_unknown_bucket_floor_mode() -> None:
    from lib.iniciar import IniciarInput, render_context_md

    payload = IniciarInput(
        slug="omega-3",
        funnel="bofu",
        persona="ana-55",
        oferta="trial",
        placements=["ig-feed-square"],
        hooks=["dor"],
        frameworks=["AIDA"],
        formatos_familia=["F121"],
        big_idea="energia que volta",
        mecanismo_unico={"nome": "EPA+DHA"},
        defaults={"severidade_validacao": "warn", "bucket_floor_mode": "strict-ish"},
    )
    with pytest.raises(ValueError, match=r"bucket_floor_mode"):
        render_context_md(payload)


# ---------------------------------------------------------------------------
# B8: valid bucket_floor_mode in IniciarInput.defaults → renders, body has line
# ---------------------------------------------------------------------------


def test_b8_iniciar_input_renders_proportional_into_defaults_body() -> None:
    from lib.iniciar import IniciarInput, render_context_md

    payload = IniciarInput(
        slug="omega-3",
        funnel="bofu",
        persona="ana-55",
        oferta="trial",
        placements=["ig-feed-square"],
        hooks=["dor"],
        frameworks=["AIDA"],
        formatos_familia=["F121"],
        big_idea="energia que volta",
        mecanismo_unico={"nome": "EPA+DHA"},
        defaults={"severidade_validacao": "warn", "bucket_floor_mode": "proportional"},
    )
    rendered = render_context_md(payload)
    assert "bucket_floor_mode" in rendered
    assert "proportional" in rendered
    # Section is under '## Defaults' alongside severidade_validacao.
    _, _, body = rendered.partition("\n---\n")
    defaults_block = body.split("## Defaults", 1)[1]
    assert "bucket_floor_mode" in defaults_block
    assert "proportional" in defaults_block


# ---------------------------------------------------------------------------
# B9: default IniciarInput.defaults includes bucket_floor_mode=strict (back-compat)
# ---------------------------------------------------------------------------


def test_b9_iniciar_input_default_defaults_include_strict_bucket_floor_mode() -> None:
    from lib.iniciar import IniciarInput

    payload = IniciarInput(
        slug="omega-3",
        funnel="bofu",
        persona="ana-55",
        oferta="trial",
        placements=["ig-feed-square"],
        hooks=["dor"],
        frameworks=["AIDA"],
        formatos_familia=["F121"],
        big_idea="energia que volta",
        mecanismo_unico={"nome": "EPA+DHA"},
    )
    assert payload.defaults.get("bucket_floor_mode") == "strict"
    assert payload.defaults.get("severidade_validacao") == "warn"
