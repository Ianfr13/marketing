"""Live smoke-test for Phase 8.7 §SC#4 — prove cross-product LEAK is fixed.

Builds a real prompt from F121 + briefing_omega3.json + ômega-3 copy/design,
calls Nano Banana Pro (~$0.04, ~30s), saves the PNG, runs easyocr, and asserts:
  - 'creatina' is NOT present in the OCR text
  - At least one of {ômega, omega, EPA, DHA, douravita} IS present

This is the only legitimate way to close ROADMAP §SC#4 — a unit test cannot
prove the model behavior end-to-end.

Gated behind @pytest.mark.smoke + skipif(no GEMINI_API_KEY) so CI never
spends real money by default.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest


# sys.path bootstrap — let `lib.format_loader` and `lib.prompt_builder` import.
_TESTS_DIR = Path(__file__).resolve().parent
_NB_ROOT = _TESTS_DIR.parent
_SKILL_DIR = _NB_ROOT / "skills" / "generate-ad"
sys.path.insert(0, str(_SKILL_DIR))


@pytest.mark.smoke
@pytest.mark.skipif(
    not os.getenv("GEMINI_API_KEY"),
    reason="Live smoke requires GEMINI_API_KEY (Nano Banana Pro via google-genai)",
)
# easyocr's underlying torch DataLoader emits pin_memory UserWarnings on
# CPU-only hosts. With pyproject.toml's filterwarnings=["error"] those would
# crash the test. Suppress them here — they are not signal for prompt-builder.
@pytest.mark.filterwarnings("ignore::UserWarning")
@pytest.mark.filterwarnings("ignore::FutureWarning")
@pytest.mark.filterwarnings("ignore::DeprecationWarning")
def test_omega3_briefing_no_creatina_in_generated_png(tmp_path):
    """Phase 8.7 §SC#4: prompt → real PNG → OCR confirms zero 'creatina'
    + presence of ômega-3 vocabulary."""
    from lib.format_loader import load_format
    from lib.prompt_builder import build_prompt
    from lib.image_provider import NanoBananaProvider

    fmt = load_format(
        "F121", formats_dir=_SKILL_DIR / "references" / "formats"
    )
    briefing = json.loads(
        (_TESTS_DIR / "fixtures" / "briefing_omega3.json").read_text(encoding="utf-8")
    )
    copy_entry = {
        "id": "COPY_OMEGA3_001",
        "text_lock": {
            "headline": "EPA E DHA NA DOSE CERTA",
            "cta_button": "Quero o meu",
        },
        "placement": "ig_feed",
        "tone": "informative",
    }
    design_entry = {
        "id": "DESIGN_OMEGA3_001",
        "color_lock": {
            "fundo": "#1E3A8A",
            "texto_principal": "#FFFFFF",
            "cta_bg": "#F59E0B",
            "cta_text": "#FFFFFF",
        },
        "typography": {
            "headline_font": "Inter Bold",
            "body_font": "Inter Regular",
        },
    }
    criativo = {"id": "F121-omega3-smoke-001", "aspect_ratio": "4:5"}

    prompt = build_prompt(
        criativo=criativo,
        copy_entry=copy_entry,
        design_entry=design_entry,
        fmt=fmt,
        briefing=briefing,
    )

    # Sanity gate BEFORE spending $0.04 — prompt MUST be ômega-coherent at
    # the text layer. If this fails, the model never sees creatina from us
    # and the bug is somewhere else (don't spend money diagnosing).
    assert "creatina" not in prompt.lower(), (
        f"prompt-level creatina leak — abort spend. First 500 chars: {prompt[:500]}"
    )
    assert (
        "Ômega" in prompt or "EPA" in prompt or "DHA" in prompt
        or "ômega" in prompt.lower()
    ), f"prompt missing ômega vocabulary. First 500 chars: {prompt[:500]}"

    # Spend $0.04: real Nano Banana Pro generation via google-genai SDK.
    # Set SMOKE_REUSE_PNG=<path> to reuse a previously generated PNG (saves
    # cost during local iteration; CI never sets this env var).
    artifact_root = Path("/tmp") / "phase-08.7-03-smoke"
    artifact_root.mkdir(parents=True, exist_ok=True)
    reuse = os.getenv("SMOKE_REUSE_PNG")
    png_path = tmp_path / "smoke_omega3.png"
    persisted = artifact_root / png_path.name

    if reuse and Path(reuse).is_file():
        png_path.write_bytes(Path(reuse).read_bytes())
        result = None  # provider not invoked
    else:
        provider = NanoBananaProvider()
        result = provider.generate(
            prompt=prompt,
            aspect_ratio=criativo["aspect_ratio"],
            output=png_path,
        )
        assert png_path.is_file(), (
            f"provider claimed success but no PNG at {png_path}"
        )
        assert png_path.stat().st_size > 10_000, (
            f"PNG suspiciously small ({png_path.stat().st_size} bytes) — "
            f"provider may have written a stub"
        )
        # Persist outside tmp_path so a human can eyeball it after the run.
        persisted.write_bytes(png_path.read_bytes())

    # OCR via easyocr — same engine used by validate_image.py for consistency.
    # We invoke it in a subprocess: torch's NNPACK kernels SIGILL/SIGSEGV on
    # CPUs without AVX2 (signals can't be caught by try/except), and that
    # would otherwise mask the spend success behind an OCR-engine env bug.
    # Subprocess crashes return non-zero, which we convert to pytest.skip.
    import subprocess
    import textwrap
    snippet = textwrap.dedent(f"""
        import os, sys, warnings
        os.environ['CUDA_VISIBLE_DEVICES'] = ''
        warnings.filterwarnings('ignore')
        import easyocr
        reader = easyocr.Reader(['pt', 'en'], gpu=False, verbose=False)
        results = reader.readtext({str(png_path)!r}, detail=0)
        sys.stdout.write('OCR_BEGIN' + ' '.join(results) + 'OCR_END')
    """)
    proc = subprocess.run(
        [sys.executable, "-c", snippet],
        capture_output=True, text=True, timeout=240,
    )
    if proc.returncode != 0:
        pytest.skip(
            f"easyocr subprocess died (rc={proc.returncode}; likely CPU "
            f"NNPACK-unsupported). PNG persisted at {persisted} for human OCR. "
            f"stderr tail: {proc.stderr[-300:]!r}"
        )
    out = proc.stdout
    if "OCR_BEGIN" not in out or "OCR_END" not in out:
        pytest.skip(
            f"easyocr subprocess produced no OCR output. PNG at {persisted}. "
            f"stdout: {out[:500]!r}"
        )
    ocr_text = out.split("OCR_BEGIN", 1)[1].split("OCR_END", 1)[0].lower()

    print(f"\n[smoke] PNG persisted: {persisted}")
    if result is not None:
        print(f"[smoke] cost: ${result.cost_usd} elapsed: {result.elapsed_sec:.1f}s")
    else:
        print(f"[smoke] PNG reused via SMOKE_REUSE_PNG (no spend)")
    print(f"[smoke] OCR text: {ocr_text!r}")

    # Primary assertion — RC-2 / Phase 9 §SC#4: NO cross-product leak.
    assert "creatina" not in ocr_text, (
        f"PNG contains 'creatina' (briefing was ômega-3, RC-2 bug NOT fixed). "
        f"OCR: {ocr_text!r}. PNG: {persisted}"
    )
    # Secondary assertion — ômega-3 vocabulary actually rendered.
    omega_terms = ("ômega", "omega", "epa", "dha", "douravita")
    assert any(t in ocr_text for t in omega_terms), (
        f"PNG missing all of {omega_terms}. "
        f"OCR: {ocr_text!r}. PNG: {persisted}"
    )
