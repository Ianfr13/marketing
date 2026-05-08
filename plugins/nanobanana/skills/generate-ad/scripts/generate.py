#!/usr/bin/env python3
"""Generate a cartoon-illustrated ad creative via Nano Banana Pro.

Usage:
    python3 generate_ad.py \
        --prompt "..." \
        --aspect-ratio "1:1" \
        --output "path/to/out.png" \
        [--reference path/to/ref.png ...]
"""

import argparse
import os
import sys
import time
from pathlib import Path

MODEL = os.environ.get("NANO_BANANA_MODEL", "nano-banana-pro-preview")


def load_genai():
    try:
        from google import genai
        from google.genai import types
    except ImportError:
        print(
            "[error] google-genai not installed. Install with: python3.11 -m pip install google-genai",
            file=sys.stderr,
        )
        sys.exit(1)
    return genai, types


def load_env(env_path):
    if not env_path or not Path(env_path).exists():
        return {}
    env = {}
    for line in Path(env_path).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip("'\"")
    return env


def load_reference(path, types):
    p = Path(path)
    if not p.exists():
        print(f"  [ref] Not found: {path}", file=sys.stderr)
        return None
    mime = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
    return types.Part.from_bytes(data=p.read_bytes(), mime_type=mime)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", default=None)
    ap.add_argument("--prompt-file", default=None)
    ap.add_argument("--output", required=True)
    ap.add_argument("--aspect-ratio", default="1:1")
    ap.add_argument("--reference", action="append", default=[])
    ap.add_argument("--env-file", default="")
    ap.add_argument("--temperature", type=float, default=0.4,
                    help="Generation temperature (default 0.4 = locked/literal). Use 1.0 for exploratory.")
    # Phase 9.6-04: advisory resolution flag — surfaces in stdout for
    # traceability. NB2 SDK doesn't accept resolution directly; the upstream
    # provider mapping (lib/image_provider.pixels_for_resolution) is the
    # binding source and the SDK image_config.aspect_ratio governs the actual
    # output dimensions today.
    ap.add_argument("--resolution", choices=["1K", "2K", "4K"], default="2K",
                    help="Render resolution code (Phase 9.6-04, advisory).")
    args = ap.parse_args()

    env = load_env(args.env_file) if args.env_file else {}
    api_key = os.environ.get("GEMINI_API_KEY") or env.get("GEMINI_API_KEY")
    if not api_key:
        print("[error] GEMINI_API_KEY not set", file=sys.stderr)
        sys.exit(1)

    prompt_text = args.prompt
    if args.prompt_file:
        prompt_text = Path(args.prompt_file).read_text()
    if not prompt_text:
        print("[error] Provide --prompt or --prompt-file", file=sys.stderr)
        sys.exit(1)

    genai, types = load_genai()

    parts = []
    for ref in args.reference:
        p = load_reference(ref, types)
        if p is not None:
            parts.append(p)
    parts.append(types.Part.from_text(text=prompt_text))

    client = genai.Client(api_key=api_key)
    print(f"[gemini] Generating with {MODEL} (aspect {args.aspect_ratio}, temp {args.temperature}, resolution {args.resolution})...")
    t0 = time.time()

    response = client.models.generate_content(
        model=MODEL,
        contents=types.Content(role="user", parts=parts),
        config=types.GenerateContentConfig(
            response_modalities=["image", "text"],
            temperature=args.temperature,
            image_config=types.ImageConfig(aspect_ratio=args.aspect_ratio),
        ),
    )

    elapsed = time.time() - t0
    print(f"[gemini] Done in {elapsed:.1f}s")

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    saved = False
    for part in response.candidates[0].content.parts:
        if part.inline_data:
            out.write_bytes(part.inline_data.data)
            kb = len(part.inline_data.data) // 1024
            print(f"[output] {out} ({kb}KB)")
            saved = True
        elif part.text:
            print(f"[gemini] note: {part.text[:300]}")

    if not saved:
        print("[error] No image in response", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
