"""ImageProvider abstraction.

Two implementations:
  - NanoBananaProvider: wraps scripts/generate.py (Google GenAI / Nano Banana Pro)
  - MockImageProvider: writes a placeholder PNG + returns a deterministic cost
                       for use in tests; supports simulated failures.

The interface is intentionally synchronous — run_tasks.py is single-process
batch and the existing generate.py is sync. async wrap can come later if needed.
"""

from __future__ import annotations

import struct
import subprocess
import sys
import zlib
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path
from typing import Protocol


@dataclass(frozen=True)
class GenerationResult:
    output_path: Path
    cost_usd: Decimal
    provider: str
    elapsed_sec: float = 0.0


class ImageProvider(Protocol):
    def generate(
        self,
        *,
        prompt: str,
        aspect_ratio: str,
        output: Path,
        reference_images: list[Path] | None = None,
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

    def generate(
        self,
        *,
        prompt: str,
        aspect_ratio: str,
        output: Path,
        reference_images: list[Path] | None = None,
    ) -> GenerationResult:
        self.call_count += 1
        self.last_refs = list(reference_images) if reference_images else []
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
    ) -> GenerationResult:
        import time as _t
        t0 = _t.monotonic()
        cmd = [
            sys.executable, str(self.GENERATE_SCRIPT),
            "--prompt", prompt,
            "--aspect-ratio", aspect_ratio,
            "--output", str(output),
            "--temperature", str(self.temperature),
        ]
        # Phase 9.2: thread one --reference-image flag per supplied path so
        # generate.py can attach them to the SDK image_input contract.
        if reference_images:
            for ref in reference_images:
                cmd += ["--reference-image", str(ref)]
        if self.env_file:
            cmd += ["--env-file", self.env_file]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        if res.returncode != 0:
            raise RuntimeError(f"generate.py failed (rc={res.returncode}): {res.stderr}")
        return GenerationResult(
            output_path=output, cost_usd=self.cost_per_call,
            provider="nano-banana-pro", elapsed_sec=_t.monotonic() - t0,
        )
