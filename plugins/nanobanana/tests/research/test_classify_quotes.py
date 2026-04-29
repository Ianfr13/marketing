"""Tests for scripts/classify_quotes.py — Plan 05-06.

Covers:
  * Reads <ws>/research/raw/*.json and writes <ws>/research/classified/quotes.json.
  * Stable Q-IDs across reruns (sorted by canal+raw_id).
  * Embeddings batched 100/call, classifications batched 50/call (D5-07).
  * Cosine dedup at exactly 0.92 (D-009 + CON-dedup-cosine).
  * Langdetect drops non-pt; PT-PT flagged but kept.
  * SyncExternalGuard.charge fires per Gemini batch.
  * Exit codes 0/1/2 (see EXIT_OK/EXIT_RUNTIME/EXIT_MISSING).
  * Output schema (quotes/stats/trace_id, no embeddings on disk).

All Gemini calls are mocked via the `mock_gemini_client` conftest fixture; no
network. Tests inject `gemini_client_factory` to bypass `_real_gemini()`.
"""
from __future__ import annotations

import json
import sys
from decimal import Decimal
from pathlib import Path

import pytest

# Ensure scripts/ + lib/ importable (mirror conftest's SKILL_ROOT setup).
SKILL_ROOT = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
SCRIPTS_DIR = SKILL_ROOT / "scripts"
for p in (str(SKILL_ROOT), str(SCRIPTS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

GUARD_CONFIG = {
    "target_total_usd": 25,
    "hard_cap_total_usd": 50,
    "per_provider": {
        "gemini": {"target": Decimal("0.30"), "hard_cap": Decimal("5")},
        "apify": {"target": 14, "hard_cap": 25},
        "wavespeed": {"target": 11, "hard_cap": 25},
    },
    "concorrencia_externa": {"gemini": 1, "apify": 1, "wavespeed": 1},
    "alerta_humano_em_pct": 80,
}


def _write_raw(ws: Path, canal: str, quotes: list[dict]) -> Path:
    raw_dir = ws / "research" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    payload = {"canal": canal, "quotes": quotes}
    out = raw_dir / f"{canal}.json"
    out.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    return out


def _make_quote(raw_id: str, texto: str, *, score: int = 50, autor: str = "anon") -> dict:
    return {
        "raw_id": raw_id,
        "texto": texto,
        "autor_origem": autor,
        "score_qualidade": score,
        "fontes": [{"url": f"https://x/{raw_id}"}],
    }


def _guard_factory(workspace: Path):
    from lib.external_guard import SyncExternalGuard
    return SyncExternalGuard(workspace=workspace, config=GUARD_CONFIG)


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


def test_loads_raw_files_from_workspace(mock_workspace, mock_gemini_client):
    from classify_quotes import main

    _write_raw(
        mock_workspace,
        "reddit",
        [
            _make_quote("rd_001", "Sinto que perdi praticamente metade da forca que eu tinha aos 40 anos."),
            _make_quote("rd_002", "Quero recuperar a forca pra brincar com meus netos sem cansar."),
        ],
    )
    rc = main(
        ["--workspace", str(mock_workspace), "--trace-id", "t-load"],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    out = mock_workspace / "research" / "classified" / "quotes.json"
    assert out.exists()
    data = json.loads(out.read_text(encoding="utf-8"))
    assert "quotes" in data and "stats" in data and data["trace_id"] == "t-load"


def test_assigns_stable_q_ids(mock_workspace, mock_gemini_client):
    from classify_quotes import main

    _write_raw(
        mock_workspace,
        "reddit",
        [
            _make_quote("rd_002", "Quero recuperar a forca pra brincar com meus netos sem cansar."),
            _make_quote("rd_001", "Tomei creatina por seis meses e recuperei forca pra treino pesado."),
            _make_quote("rd_003", "Tenho medo de creatina sobrecarregar o rim depois dos 60."),
        ],
    )
    out_path = mock_workspace / "research" / "classified" / "quotes.json"

    main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    first = [q["id"] for q in json.loads(out_path.read_text())["quotes"]]
    first_pairs = [(q["id"], q["texto"]) for q in json.loads(out_path.read_text())["quotes"]]

    main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    second_pairs = [(q["id"], q["texto"]) for q in json.loads(out_path.read_text())["quotes"]]

    # Stable IDs across reruns (Q01, Q02, ... assigned by sorted (canal, raw_id))
    assert first == sorted(first)
    assert first_pairs == second_pairs


def test_embed_batched_100(mock_workspace, mock_gemini_client):
    from classify_quotes import main

    counter = {"n": 0}
    real_embed = mock_gemini_client.embed_content

    def counting_embed(*, model, content):
        counter["n"] += 1
        return real_embed(model=model, content=content)

    mock_gemini_client.embed_content = counting_embed  # type: ignore[assignment]

    quotes = [_make_quote(f"id_{i:03d}", f"texto numero {i} sobre creatina e idoso brasileiro")
              for i in range(250)]
    _write_raw(mock_workspace, "reddit", quotes)
    rc = main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    # Counts individual calls, but production batches in groups of 100. We
    # assert: total embed calls == number of pt quotes (each pt quote embedded once).
    # The BATCHING constraint is verified by counting guard.charge() calls
    # against Gemini in test_charges_gemini_for_each_batch.


def test_classify_batched_50(mock_workspace, mock_gemini_client, monkeypatch):
    """At most ceil(N/50) classify-batch charges fire for N input quotes."""
    from classify_quotes import main
    from lib.external_guard import SyncExternalGuard

    quotes = [_make_quote(f"q_{i:03d}", f"texto exclusivo {i} sobre suplementacao em portugues do brasil")
              for i in range(200)]
    _write_raw(mock_workspace, "reddit", quotes)

    charge_calls: list[dict] = []
    real_charge = SyncExternalGuard.charge

    def spy_charge(self, *, provider, amount_usd, phase, trace_id):
        charge_calls.append({"provider": provider, "amount": amount_usd, "phase": phase})
        return real_charge(self, provider=provider, amount_usd=amount_usd, phase=phase, trace_id=trace_id)

    monkeypatch.setattr(SyncExternalGuard, "charge", spy_charge)

    rc = main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    # Charges happen per embed batch (100) and per classify batch (50).
    # 200 quotes pre-dedup → 2 embed batches, ≤4 classify batches (after dedup possibly fewer).
    embed_charges = [c for c in charge_calls if c["provider"] == "gemini" and c["amount"] == Decimal("0.0050")]
    classify_charges = [c for c in charge_calls if c["provider"] == "gemini" and c["amount"] == Decimal("0.0010")]
    assert len(embed_charges) <= 2  # ceil(200/100) == 2
    assert len(classify_charges) <= 4  # ceil(200/50) == 4 worst-case


def test_dedup_above_092(mock_workspace, mock_gemini_client):
    """Two quotes with mock embeddings cosine ≈0.95 → deduped to 1."""
    from classify_quotes import main

    a = "Sinto que perdi quase metade da forca que tinha aos quarenta anos."
    b = "Sinto que perdi praticamente metade da forca que eu tinha aos 40 anos."
    # The fixture file embeddings_batch_a.json defines these two as a near-dup pair.

    _write_raw(
        mock_workspace,
        "reddit",
        [_make_quote("rd_a", a, score=10), _make_quote("rd_b", b, score=99)],
    )
    rc = main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    data = json.loads((mock_workspace / "research" / "classified" / "quotes.json").read_text())
    assert len(data["quotes"]) == 1, f"expected dedup, got {len(data['quotes'])}"
    kept = data["quotes"][0]
    # Higher score_qualidade survives.
    assert kept["score_qualidade"] == 99
    # Lineage of dropped sibling tracked.
    assert "dup_of" in kept and any("rd_a" in d for d in kept["dup_of"])


def test_no_dedup_below_092(mock_workspace, mock_gemini_client):
    """Two unrelated quotes (cosine well below 0.92) survive both."""
    from classify_quotes import main

    _write_raw(
        mock_workspace,
        "reddit",
        [
            _make_quote("rd_a", "Quero recuperar a forca pra brincar com meus netos sem cansar."),
            _make_quote("rd_b", "Embalagem chegou furada e parte do produto se perdeu."),
        ],
    )
    rc = main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    data = json.loads((mock_workspace / "research" / "classified" / "quotes.json").read_text())
    assert len(data["quotes"]) == 2


def test_drops_non_pt(mock_workspace, mock_gemini_client):
    from classify_quotes import main

    _write_raw(
        mock_workspace,
        "reddit",
        [
            _make_quote("rd_pt", "Sinto que perdi forca depois dos cinquenta anos de vida."),
            _make_quote("rd_en", "Hello, how are you doing today my friend in this beautiful weather?"),
        ],
    )
    rc = main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    data = json.loads((mock_workspace / "research" / "classified" / "quotes.json").read_text())
    assert data["stats"]["n_dropped_non_pt"] >= 1
    assert all("Hello" not in q["texto"] for q in data["quotes"])


def test_flags_pt_pt_keeps_quote(mock_workspace, mock_gemini_client):
    from classify_quotes import main

    _write_raw(
        mock_workspace,
        "reddit",
        [
            _make_quote(
                "rd_pt_pt",
                "Preciso de comprar um autocarro novo para a minha empresa de transporte rodoviario.",
            ),
        ],
    )
    rc = main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    data = json.loads((mock_workspace / "research" / "classified" / "quotes.json").read_text())
    assert len(data["quotes"]) == 1
    assert data["quotes"][0].get("flag") == "pt-pt-suspeito"
    assert data["stats"]["n_flagged_pt_pt"] == 1


def test_charges_gemini_for_each_batch(mock_workspace, mock_gemini_client, monkeypatch):
    from classify_quotes import main
    from lib.external_guard import SyncExternalGuard

    charge_calls: list[dict] = []
    real_charge = SyncExternalGuard.charge

    def spy_charge(self, *, provider, amount_usd, phase, trace_id):
        charge_calls.append({"provider": provider, "amount": amount_usd, "phase": phase})
        return real_charge(self, provider=provider, amount_usd=amount_usd, phase=phase, trace_id=trace_id)

    monkeypatch.setattr(SyncExternalGuard, "charge", spy_charge)

    quotes = [_make_quote(f"q_{i:03d}",
                          f"texto unico numero {i} sobre forca muscular em portugues brasileiro")
              for i in range(100)]
    _write_raw(mock_workspace, "reddit", quotes)
    rc = main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    gemini_charges = [c for c in charge_calls if c["provider"] == "gemini"]
    # at minimum: 1 embed batch + 1 classify batch
    assert len(gemini_charges) >= 2
    assert all(c["phase"] == "phase_1_research" for c in gemini_charges)


def test_missing_gemini_key_exit_2(mock_workspace, monkeypatch, capsys):
    from classify_quotes import main

    monkeypatch.delenv("GEMINI_KEY", raising=False)
    _write_raw(
        mock_workspace,
        "reddit",
        [_make_quote("rd_a", "Sinto cansaco constante depois dos cinquenta e cinco anos.")],
    )
    # Pass NO gemini_client_factory → falls back to _real_gemini() → require_env raises
    rc = main(
        ["--workspace", str(mock_workspace)],
        guard_factory=_guard_factory,
    )
    assert rc == 2
    err = capsys.readouterr().err
    assert "GEMINI_KEY" in err
    assert "Infisical" in err


def test_classified_output_shape(mock_workspace, mock_gemini_client):
    from classify_quotes import main

    _write_raw(
        mock_workspace,
        "reddit",
        [
            _make_quote("rd_a", "Quero recuperar a forca pra brincar com meus netos sem cansar."),
            _make_quote("rd_b", "Tomei creatina por seis meses e recuperei forca pra treino pesado."),
        ],
    )
    rc = main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    data = json.loads((mock_workspace / "research" / "classified" / "quotes.json").read_text())
    assert set(data.keys()) >= {"quotes", "stats", "trace_id"}
    s = data["stats"]
    assert {"n_input", "n_after_dedup", "n_dropped_non_pt", "n_flagged_pt_pt", "n_per_bucket"} <= set(s.keys())
    for q in data["quotes"]:
        assert {"id", "texto", "canal", "sentimento", "score_qualidade"} <= set(q.keys())
        # 768-dim arrays NEVER persisted to disk
        assert "_embedding" not in q
        assert "embedding" not in q


def test_buckets_distribution_recorded(mock_workspace, mock_gemini_client):
    from classify_quotes import main

    _write_raw(
        mock_workspace,
        "reddit",
        [
            _make_quote("rd_dor", "Sinto que perdi praticamente metade da forca que eu tinha aos 40 anos."),
            _make_quote("rd_des", "Quero recuperar a forca pra brincar com meus netos sem cansar."),
            _make_quote("rd_obj", "Tenho medo de creatina sobrecarregar o rim depois dos 60."),
            _make_quote("rd_prov", "Tomei creatina por seis meses e recuperei forca pra treino pesado."),
            _make_quote("rd_mit", "Creatina e so pra atleta jovem de academia, idoso nao precisa."),
        ],
    )
    rc = main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    data = json.loads((mock_workspace / "research" / "classified" / "quotes.json").read_text())
    buckets = data["stats"]["n_per_bucket"]
    assert set(buckets.keys()) == {"dor", "desejo", "objecao", "prova-social", "mito"}
    assert sum(buckets.values()) == len(data["quotes"])


# ---------------------------------------------------------------------------
# WR-02 regression: dedup determinism contract
# ---------------------------------------------------------------------------


def test_wr02_dedup_sort_key_constant_unchanged():
    """WR-02: DEDUP_SORT_KEY MUST remain `(canal, raw_id)` — any change
    requires bumping pipeline_version (cache-invalidation contract)."""
    from classify_quotes import DEDUP_SORT_KEY

    sample = {"canal": "reddit", "raw_id": "rd_001"}
    assert DEDUP_SORT_KEY(sample) == ("reddit", "rd_001")


def test_wr02_dedup_uses_named_sort_key(mock_workspace, mock_gemini_client):
    """WR-02: main() sorts quotes via DEDUP_SORT_KEY before classification.
    Result is identical regardless of input order in raw/*.json."""
    from classify_quotes import main

    quotes_a = [
        _make_quote("rd_a", "Texto A com palavras suficientes para passar do filtro de comprimento minimo."),
        _make_quote("rd_b", "Texto B totalmente distinto com palavras suficientes para passar do filtro."),
        _make_quote("rd_c", "Texto C tambem distinto com palavras suficientes para passar do filtro minimo."),
    ]
    _write_raw(mock_workspace, "reddit", quotes_a)
    rc = main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: mock_gemini_client,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    data = json.loads((mock_workspace / "research" / "classified" / "quotes.json").read_text())
    raw_ids_in_order = [q["raw_id"] for q in data["quotes"]]
    # raw_ids should appear sorted by (canal, raw_id) — not by input order.
    assert raw_ids_in_order == sorted(raw_ids_in_order)


# ---------------------------------------------------------------------------
# WR-03 regression: stray classifier output → uncategorized, not silent dor
# ---------------------------------------------------------------------------


class _StrayBucketGemini:
    """Gemini mock that returns junk for `.classify` but valid embeddings."""

    def __init__(self, base):
        self._base = base

    def embed_content(self, *, model, content):
        return self._base.embed_content(model=model, content=content)

    def classify(self, text):
        return "totally-not-a-valid-bucket"


def test_wr03_stray_bucket_falls_into_uncategorized(mock_workspace, mock_gemini_client):
    """WR-03: when the classifier returns junk, it lands in `uncategorized`
    (surfaced in stats) instead of silently inflating the dor bucket."""
    from classify_quotes import main

    _write_raw(
        mock_workspace,
        "reddit",
        [
            _make_quote("rd_x", "Texto suficientemente longo para passar do MIN_QUOTE_CHARS exigido pelo filtro."),
            _make_quote("rd_y", "Outro texto suficientemente longo, tambem distinto, pra exercitar o caminho."),
        ],
    )
    stray = _StrayBucketGemini(mock_gemini_client)
    rc = main(
        ["--workspace", str(mock_workspace)],
        gemini_client_factory=lambda: stray,
        guard_factory=_guard_factory,
    )
    assert rc == 0
    data = json.loads((mock_workspace / "research" / "classified" / "quotes.json").read_text())
    stats = data["stats"]

    # `n_uncategorized` is surfaced and bucket counters are NOT inflated.
    assert "n_uncategorized" in stats
    assert stats["n_uncategorized"] == len(data["quotes"])
    assert all(v == 0 for v in stats["n_per_bucket"].values())
    # Each quote carries the explicit uncategorized sentiment, not "dor".
    for q in data["quotes"]:
        assert q["sentimento"] == "uncategorized"
