"""ImageProvider abstraction.

Two implementations:
  - NanoBananaProvider: wraps scripts/generate.py (Google GenAI / Nano Banana Pro)
  - MockImageProvider: writes a placeholder PNG + returns a deterministic cost
                       for use in tests; supports simulated failures.

The interface is intentionally synchronous — run_tasks.py is single-process
batch and the existing generate.py is sync. async wrap can come later if needed.

Phase 9.6-04: ``resolution`` kwarg threads through to provide a deterministic
hook for higher-res rendering. Default is "2K" per GDELT empirical:

    "Increasing the rendering resolution from 1K to 2K or 4K appears to
    resolve all of the textual rendering issues we have encountered to
    date."
    — blog.gdeltproject.org

Mapping (aspect → resolution → (W, H)):
  1:1   1K=1024×1024  2K=1920×1920  4K=2560×2560
  9:16  1K=1080×1920  2K=1440×2560  4K=2160×3840
  4:5   1K=1080×1350  2K=1620×2025  4K=2160×2700
"""

from __future__ import annotations

import struct
import subprocess
import sys
import zlib
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path
from typing import Literal, Protocol


@dataclass(frozen=True)
class GenerationResult:
    output_path: Path
    cost_usd: Decimal
    provider: str
    elapsed_sec: float = 0.0


# Phase 9.6-04: canonical resolution → (W, H) mapping per supported aspect.
ResolutionCode = Literal["1K", "2K", "4K"]

_VALID_RESOLUTIONS: frozenset[str] = frozenset({"1K", "2K", "4K"})

_RESOLUTION_PIXELS: dict[str, dict[str, tuple[int, int]]] = {
    "1:1": {
        "1K": (1024, 1024),
        "2K": (1920, 1920),
        "4K": (2560, 2560),
    },
    "9:16": {
        "1K": (1080, 1920),
        "2K": (1440, 2560),
        "4K": (2160, 3840),
    },
    "4:5": {
        "1K": (1080, 1350),
        "2K": (1620, 2025),
        "4K": (2160, 2700),
    },
}


def pixels_for_resolution(aspect_ratio: str, resolution: str) -> tuple[int, int]:
    """Return (W, H) in pixels for the given aspect + resolution code.

    Raises:
        KeyError: aspect_ratio not in the canonical map (1:1, 9:16, 4:5).
        ValueError: resolution not in {"1K", "2K", "4K"}.
    """
    if resolution not in _VALID_RESOLUTIONS:
        raise ValueError(
            f"resolution {resolution!r} not in {sorted(_VALID_RESOLUTIONS)}"
        )
    aspect_map = _RESOLUTION_PIXELS[aspect_ratio]  # KeyError surfaces
    return aspect_map[resolution]


def _validate_resolution(resolution: str) -> str:
    if resolution not in _VALID_RESOLUTIONS:
        raise ValueError(
            f"resolution {resolution!r} not in {sorted(_VALID_RESOLUTIONS)}"
        )
    return resolution


class ImageProvider(Protocol):
    def generate(
        self,
        *,
        prompt: str,
        aspect_ratio: str,
        output: Path,
        reference_images: list[Path] | None = None,
        resolution: ResolutionCode = "2K",
    ) -> GenerationResult: ...


def _write_minimal_png(path: Path) -> None:
    """Write a 1x1 transparent PNG. Smallest valid PNG (~70 bytes)."""
    sig = b"\x89PNG\r\n\x1a\n"
    ihdr_data = struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0)
    ihdr = b"IHDR" + ihdr_data
    ihdr_chunk = struct.pack(">I", len(ihdr_data)) + ihdr + struct.pack(">I", zlib.crc32(ihdr))
    raw = b"\x00\x00\x00\x00\x00"
    idat_data = zlib.compress(raw)
    idat = b"IDAT" + idat_data
    idat_chunk = struct.pack(">I", len(idat_data)) + idat + struct.pack(">I", zlib.crc32(idat))
    iend = b"IEND"
    iend_chunk = struct.pack(">I", 0) + iend + struct.pack(">I", zlib.crc32(iend))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(sig + ihdr_chunk + idat_chunk + iend_chunk)


class MockImageProvider:
    """Test double that writes a placeholder PNG. No network."""

    def __init__(self, *, cost_per_call: Decimal = Decimal("0.0100"),
                 fail_next: bool = False) -> None:
        self.cost_per_call = cost_per_call
        self.fail_next = fail_next
        self.call_count = 0
        # Phase 9.2: record reference_images per call for test introspection.
        self.last_refs: list[Path] = []
        # Phase 9.6-04: record resolution per call for test introspection.
        self.last_resolution: str = ""

    def generate(
        self,
        *,
        prompt: str,
        aspect_ratio: str,
        output: Path,
        reference_images: list[Path] | None = None,
        resolution: ResolutionCode = "2K",
    ) -> GenerationResult:
        _validate_resolution(resolution)
        self.call_count += 1
        self.last_refs = list(reference_images) if reference_images else []
        self.last_resolution = resolution
        if self.fail_next:
            self.fail_next = False
            raise RuntimeError("simulated provider failure")
        _write_minimal_png(output)
        return GenerationResult(
            output_path=output, cost_usd=self.cost_per_call, provider="mock", elapsed_sec=0.0
        )


class NanoBananaProvider:
    """Production provider — invokes scripts/generate.py via subprocess."""

    GENERATE_SCRIPT = (
        Path(__file__).resolve().parent.parent / "scripts" / "generate.py"
    )
    DEFAULT_COST = Decimal("0.0400")  # ~Nano Banana Pro pricing as of 2026-04; tune via config

    def __init__(self, *, cost_per_call: Decimal | None = None,
                 env_file: str | None = None, temperature: float = 0.4) -> None:
        self.cost_per_call = cost_per_call or self.DEFAULT_COST
        self.env_file = env_file
        self.temperature = temperature

    def generate(
        self,
        *,
        prompt: str,
        aspect_ratio: str,
        output: Path,
        reference_images: list[Path] | None = None,
        resolution: ResolutionCode = "2K",
    ) -> GenerationResult:
        _validate_resolution(resolution)
        import time as _t
        t0 = _t.monotonic()
        cmd = [
            sys.executable, str(self.GENERATE_SCRIPT),
            "--prompt", prompt,
            "--aspect-ratio", aspect_ratio,
            "--output", str(output),
            "--temperature", str(self.temperature),
            "--resolution", resolution,
        ]
        # Phase 9.2: thread one --reference flag per supplied path so
        # generate.py can attach them to the SDK image_input contract.
        # Phase 9.5 hotfix: generate.py argparse uses --reference (singular,
        # no -image suffix) — earlier wiring used --reference-image which
        # silently failed argparse parsing.
        if reference_images:
            for ref in reference_images:
                cmd += ["--reference", str(ref)]
        if self.env_file:
            cmd += ["--env-file", self.env_file]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        if res.returncode != 0:
            raise RuntimeError(f"generate.py failed (rc={res.returncode}): {res.stderr}")
        return GenerationResult(
            output_path=output, cost_usd=self.cost_per_call,
            provider="nano-banana-pro", elapsed_sec=_t.monotonic() - t0,
        )
