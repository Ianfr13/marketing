from decimal import Decimal
from pathlib import Path
from lib.image_provider import MockImageProvider, GenerationResult


def test_mock_provider_writes_png_and_returns_cost(tmp_path: Path):
    p = MockImageProvider(cost_per_call=Decimal("0.01"))
    out = tmp_path / "test.png"
    res = p.generate(prompt="test prompt", aspect_ratio="4:5", output=out)
    assert isinstance(res, GenerationResult)
    assert out.exists()
    assert out.stat().st_size > 0
    assert res.cost_usd == Decimal("0.01")
    assert res.provider == "mock"


def test_mock_provider_can_simulate_failure(tmp_path: Path):
    p = MockImageProvider(cost_per_call=Decimal("0.01"), fail_next=True)
    out = tmp_path / "test.png"
    import pytest
    with pytest.raises(RuntimeError, match="simulated"):
        p.generate(prompt="test prompt", aspect_ratio="4:5", output=out)
    assert not out.exists()
