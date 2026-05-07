#!/usr/bin/env python3
# plugins/nanobanana/skills/generate-ad/scripts/validate_image.py
"""Mechanical post-image validator.

Checks (additive — each one is independent):
  - dimensions: AR-derived pixel dimensions match the expected
  - text: OCR-extracted text contains the expected headline/cta substrings  [Task 14]
  - palette: dominant histogram colors are within ΔE of the design_lock     [Task 15]

Returns a ValidationResult with `ok` bool + list of failure messages.
"""
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# sys.path bootstrap — let `lib.*` imports work when invoked as a script.
# ---------------------------------------------------------------------------
_SCRIPT_DIR = Path(__file__).resolve().parent
_SKILL_DIR = _SCRIPT_DIR.parent
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))

from lib.logger import log_event  # noqa: E402
# Phase 8.3 closure: trace_id propagation via lib.trace_id.resolve_default — WIRING_GAP-7.
from lib.trace_id import _LEGACY_FALLBACK, resolve_default  # noqa: E402


@dataclass
class ValidationResult:
    ok: bool
    failures: list[str] = field(default_factory=list)


def _hex_to_rgb(hex_str: str) -> tuple[int, int, int]:
    s = hex_str.lstrip("#")
    return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)


def _euclidean_rgb(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return ((a[0]-b[0])**2 + (a[1]-b[1])**2 + (a[2]-b[2])**2) ** 0.5


def _dominant_colors(image_path: Path, n: int = 3) -> list[tuple[int, int, int]]:
    """Quantize to n buckets and return the top-n dominant RGB tuples."""
    from PIL import Image
    img = Image.open(image_path).convert("RGB")
    img.thumbnail((128, 128))  # fast bucket
    quant = img.quantize(colors=n).convert("RGB")
    cols = quant.getcolors(maxcolors=10_000) or []
    cols.sort(key=lambda c: -c[0])
    return [rgb for _count, rgb in cols[:n]]


def _parse_pixels(s: str) -> tuple[int, int]:
    w, h = s.lower().split("x", 1)
    return int(w), int(h)


def _ocr_text(image_path: Path) -> str:
    """Run easyocr on the image. Returns the joined recognized text.

    Lazy import — easyocr loads model weights on first call.
    """
    try:
        import easyocr  # type: ignore
    except ImportError:
        raise RuntimeError(
            "easyocr is required for text validation. "
            "Install with: pip install easyocr"
        )
    reader = easyocr.Reader(["pt", "en"], gpu=False, verbose=False)
    results = reader.readtext(str(image_path), detail=0)  # detail=0 → list of strings
    return " ".join(results)


def validate_image(*, image_path: Path, expected_pixels: str,
                   expected_text: list[str] | None = None,
                   expected_palette: list[str] | None = None) -> ValidationResult:
    from PIL import Image
    failures: list[str] = []

    # --- dimensions ---
    with Image.open(image_path) as img:
        actual_w, actual_h = img.size
    exp_w, exp_h = _parse_pixels(expected_pixels)
    if (actual_w, actual_h) != (exp_w, exp_h):
        ratio = actual_w / actual_h if actual_h else 0.0
        failures.append(
            f"AR EXPLICIT: rendered {actual_w}x{actual_h} (AR ratio {ratio:.3f}), "
            f"expected {expected_pixels}"
        )

    # --- text ---
    if expected_text:
        ocr = _ocr_text(image_path)
        ocr_low = ocr.lower()
        for needle in expected_text:
            if needle.lower() not in ocr_low:
                got = ocr[:60]
                failures.append(
                    f"SPELLING ERROR: rendered '{got}', expected '{needle}'"
                )

    # --- palette ---
    if expected_palette:
        # Each top-3 dominant in the image must be within 50 RGB units of SOME palette color.
        dominants = _dominant_colors(image_path, n=3)
        palette_rgbs = [_hex_to_rgb(h) for h in expected_palette]
        for dom in dominants:
            best = min((_euclidean_rgb(dom, p) for p in palette_rgbs), default=999.0)
            if best > 50.0:
                failures.append(
                    f"COLOR DRIFT: dominant RGB{dom} is {best:.0f} away from "
                    f"nearest palette color (threshold 50)"
                )
                break  # one mismatch is enough; don't spam

    return ValidationResult(ok=not failures, failures=failures)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--image", type=Path, required=True)
    ap.add_argument("--expected-pixels", required=True, help="e.g. 1080x1350")
    ap.add_argument("--expected-text", action="append", default=None,
                    help="Substring(s) the OCR text must contain (repeatable)")
    ap.add_argument("--expected-palette", action="append", default=None,
                    help="Hex color(s) the histogram must approximate (repeatable)")
    ap.add_argument("--workspace", type=Path, default=None,
                    help="optional workspace path; enables trace_id resolution "
                         "from pipeline_state.json")
    ap.add_argument("--trace-id", default=None,
                    help="trace_id propagated into jsonl events; defaults to "
                         "<pipeline_state.trace_id_root>-validate when "
                         "--workspace is provided")
    args = ap.parse_args()

    # Plan 08.3-02 (WIRING_GAP-7): resolve --trace-id default via the shared
    # lib.trace_id.resolve_default helper, but ONLY when --workspace is
    # provided. Single-image CLI invocations (no workspace) keep
    # args.trace_id as None — they are not orchestrator entry points.
    if args.trace_id is None and args.workspace is not None:
        args.trace_id = resolve_default(args.workspace, "validate")
        if (
            args.trace_id == _LEGACY_FALLBACK["validate"]
            and args.workspace.exists()
        ):
            try:
                log_event(
                    args.workspace, phase="generation",
                    event="trace_id_default_fallback",
                    trace_id=args.trace_id,
                    reason="pipeline_state_unreadable",
                )
            except Exception:  # noqa: BLE001
                pass
    res = validate_image(
        image_path=args.image, expected_pixels=args.expected_pixels,
        expected_text=args.expected_text, expected_palette=args.expected_palette,
    )
    if res.ok:
        print(f"[validate_image] OK {args.image}")
        return 0
    for f in res.failures:
        print(f"[validate_image] FAIL {args.image}: {f}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
