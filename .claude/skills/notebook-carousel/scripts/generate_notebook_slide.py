#!/usr/bin/env python3
"""
Generate a notebook-style LinkedIn carousel slide using Nano Banana Pro.

Renders slides that look like pages from a spiral-bound dotted notebook —
hand-drawn text, colorful doodle icons, speech bubbles, highlighter accents,
and black spiral binding on the left edge.

Usage:
    # SVG blueprint mode (primary)
    python3 generate_notebook_slide.py \
        --svg workspace/slide-1-blueprint.svg \
        --output workspace/slide-1.png

    # With example slides for style matching
    python3 generate_notebook_slide.py \
        --svg workspace/slide-1-blueprint.svg \
        --examples examples/cover.png examples/comparison.png \
        --output workspace/slide-1.png

    # Text-only mode (quick)
    python3 generate_notebook_slide.py \
        --prompt "Hook slide: 'How to Set Up Claude Skills'" \
        --output workspace/slide-1.png

    # With additional reference images (logos, icons)
    python3 generate_notebook_slide.py \
        --svg workspace/slide-1-blueprint.svg \
        --reference workspace/refs/logo.png \
        --output workspace/slide-1.png

Environment variables (or .env file):
    GEMINI_API_KEY   - Required
    TAVILY_API_KEY   - Required for image placeholder resolution
"""

import argparse
import os
import re
import sys
import time
from io import BytesIO
from pathlib import Path

import requests
from google import genai
from google.genai import types
from PIL import Image


MODEL = "nano-banana-pro-preview"

NOTEBOOK_STYLE_PROMPT = """Generate a LinkedIn carousel slide that looks like a page from a spiral-bound dotted notebook.

FORMAT: 1:1 square (1080x1080) carousel slide.

NOTEBOOK STYLE — follow these rules precisely:

PAPER & BINDING:
- Background is warm cream/off-white dotted paper — evenly spaced small dots across the entire page
- LEFT EDGE: Black spiral coil binding running top to bottom — ~12-15 black oval/rounded coils evenly spaced, with a narrow margin strip to their right
- The spiral binding is a DEFINING feature — it must be present and clearly visible on the left side
- Paper should look slightly textured, like real notebook paper

TYPOGRAPHY:
- All text is hand-drawn / handwritten style — thick, casual, marker-weight lettering
- Headlines: Very bold, large, black handwritten text (like thick felt-tip marker)
- Body text: Medium-weight handwritten, slightly smaller, still very readable
- Key words can be in COLOR for emphasis (blue, green, purple, orange)
- Text should look naturally handwritten — slight imperfections, not perfectly aligned

COLOR PALETTE:
- Paper: Warm cream/off-white (#F5F0E8 or similar)
- Ink: Rich black for primary text
- Blue: For titles, speech bubble outlines, download icons (#3B82F6)
- Green: For checkmarks, success elements, highlight backgrounds (#22C55E)
- Red/Coral: For X marks, warning elements, "wrong way" boxes (#EF4444)
- Orange: For gear icons, settings elements (#F97316)
- Purple: For special titles, plugin icons (#8B5CF6)
- Yellow: For highlighter backgrounds on key takeaway text (#FDE047)
- Teal/Mint: For document/file icons (#2DD4BF)

VISUAL ELEMENTS (use these doodle-style icons):
- Gear icons (orange) — for settings, configuration
- Folder icons (yellow/green) — for files, organization
- Document/file icons (teal/green) — for files, docs
- Lightning bolt icons (blue) — for speed, power, automation
- Checkmark circles (green) — for success, completion
- X marks (red) — for wrong/bad approach
- Download arrows (blue) — for installation
- Plug/connector icons (purple) — for integrations
- Speech bubbles (light blue fill, dark outline) — for quotes, commands
- Highlighter strips (yellow or green) — behind key takeaway text
- Star/asterisk shapes (orange/gold) — for emphasis, central concepts

LAYOUT RULES:
- Content area starts AFTER the spiral binding — leave ~80px on left for the coils
- Generous whitespace — don't crowd the page
- Maximum ~30 words per slide — these are visual, not text-heavy
- One concept per slide
- Elements should feel casually placed, like someone drew them in a notebook
- Key takeaway text at bottom often has a colored highlighter strip behind it

CRITICAL:
- The spiral binding on the left edge is MANDATORY — this is what makes it a notebook
- Everything should look hand-drawn, not digital — wobbly lines, imperfect shapes
- Icons are simple, colorful doodles — not polished vector art
- The overall feel is: someone drew this in their notebook with markers and highlighters
"""


# ---------------------------------------------------------------------------
# Environment
# ---------------------------------------------------------------------------

def load_env(env_path=".env"):
    env = {}
    path = Path(env_path)
    if path.exists():
        for line in path.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip()
    return env


def get_key(name, env):
    return os.environ.get(name) or env.get(name)


# ---------------------------------------------------------------------------
# Style references
# ---------------------------------------------------------------------------

def load_style_refs(ref_dir="ref"):
    parts = []
    ref_path = Path(ref_dir)
    if not ref_path.exists():
        return parts
    for f in sorted(ref_path.iterdir()):
        if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            mime = "image/png" if f.suffix.lower() == ".png" else "image/jpeg"
            parts.append(types.Part.from_bytes(data=f.read_bytes(), mime_type=mime))
            print(f"  [style-ref] {f.name} ({f.stat().st_size // 1024}KB)")
    return parts


def load_example_images(paths):
    """Load example notebook carousel slides for style matching."""
    parts = []
    for p in paths:
        path = Path(p)
        if not path.exists():
            print(f"  [example] Warning: File not found: {p}")
            continue
        img = Image.open(path)
        w, h = img.size
        if max(w, h) > 2048:
            ratio = 2048 / max(w, h)
            img = img.resize((int(w * ratio), int(h * ratio)), Image.LANCZOS)
            buf = BytesIO()
            img.save(buf, format="PNG")
            data = buf.getvalue()
            mime = "image/png"
        else:
            data = path.read_bytes()
            mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
        parts.append(types.Part.from_bytes(data=data, mime_type=mime))
        print(f"  [example] Loaded: {path.name} ({len(data) // 1024}KB)")
    return parts


def load_reference_images(paths):
    """Load additional reference images (logos, icons, etc.)."""
    parts = []
    for p in paths:
        path = Path(p)
        if not path.exists():
            print(f"  [ref] Warning: File not found: {p}")
            continue
        with open(path, "rb") as f:
            header = f.read(256)
        if b"<!DOCTYPE" in header or b"<html" in header or b"<HTML" in header:
            print(f"  [ref] Warning: '{p}' is HTML, not an image. Skipping.")
            continue
        img = Image.open(path)
        w, h = img.size
        if max(w, h) > 2048:
            ratio = 2048 / max(w, h)
            img = img.resize((int(w * ratio), int(h * ratio)), Image.LANCZOS)
            buf = BytesIO()
            img.save(buf, format="PNG")
            data = buf.getvalue()
        else:
            data = path.read_bytes()
        mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
        parts.append(types.Part.from_bytes(data=data, mime_type=mime))
        print(f"  [ref] Loaded: {path.name} ({len(data) // 1024}KB)")
    return parts


# ---------------------------------------------------------------------------
# SVG placeholder parsing & Tavily
# ---------------------------------------------------------------------------

IMAGE_PLACEHOLDER_RE = re.compile(r"<!--\s*IMAGE:\s*(.+?)\s*-->", re.IGNORECASE)


def extract_image_placeholders(svg_content):
    matches = IMAGE_PLACEHOLDER_RE.findall(svg_content)
    seen = set()
    queries = []
    for m in matches:
        m = m.strip()
        if m and m.lower() not in seen:
            seen.add(m.lower())
            queries.append(m)
    return queries


def search_images_tavily(query, api_key, max_results=3):
    try:
        r = requests.post(
            "https://api.tavily.com/search",
            json={
                "api_key": api_key,
                "query": query,
                "search_depth": "basic",
                "include_images": True,
                "max_results": max_results,
            },
            timeout=15,
        )
        r.raise_for_status()
        data = r.json()
        return data.get("images", [])[:max_results]
    except Exception as e:
        print(f"  [tavily] Warning: search failed for '{query}': {e}")
        return []


def download_image(url, timeout=10):
    try:
        r = requests.get(url, timeout=timeout, headers={
            "User-Agent": "Mozilla/5.0 (compatible; NotebookCarousel/1.0)"
        })
        r.raise_for_status()
        content_type = r.headers.get("content-type", "image/jpeg")
        if "png" in content_type:
            mime = "image/png"
        elif "webp" in content_type:
            mime = "image/webp"
        elif "gif" in content_type:
            mime = "image/gif"
        else:
            mime = "image/jpeg"
        return r.content, mime
    except Exception as e:
        print(f"  [download] Warning: failed to download {url[:80]}: {e}")
        return None, None


def resolve_image_placeholders(queries, tavily_key):
    results = []
    for query in queries:
        print(f"  [tavily] Searching: '{query}'")
        urls = search_images_tavily(query, tavily_key)
        found = False
        for url in urls:
            img_bytes, mime = download_image(url)
            if img_bytes and len(img_bytes) > 1000:
                results.append((query, img_bytes, mime))
                print(f"  [tavily] Found image for '{query}' ({len(img_bytes) // 1024}KB)")
                found = True
                break
        if not found:
            print(f"  [tavily] No usable image found for '{query}'")
    return results


# ---------------------------------------------------------------------------
# Generation
# ---------------------------------------------------------------------------

def generate_slide(
    svg_content=None,
    prompt=None,
    output_path="output.png",
    gemini_key=None,
    tavily_key=None,
    style_refs=None,
    example_parts=None,
    reference_parts=None,
    skip_images=False,
):
    """Generate a single notebook-style carousel slide via Nano Banana Pro."""
    client = genai.Client(api_key=gemini_key)
    parts = []

    # 1. Style reference images (PaperBanana refs from ref/)
    if style_refs:
        parts.extend(style_refs)

    # 2. Example notebook slides (strongest style signal)
    if example_parts:
        parts.extend(example_parts)

    # 3. Additional reference images (logos, icons)
    if reference_parts:
        parts.extend(reference_parts)

    # Build prompt
    prompt_parts = [NOTEBOOK_STYLE_PROMPT]

    # Add example instruction if examples were provided
    if example_parts:
        prompt_parts.append(
            "\nSTYLE EXAMPLES:\n"
            "Some of the attached images are example slides from a notebook-style carousel. "
            "Study their spiral binding, dotted paper texture, hand-drawn text style, colorful "
            "doodle icons, speech bubbles, and highlighter accents — then create an ORIGINAL "
            "slide matching that exact visual style. Do NOT copy the content, only match the style."
        )

    if svg_content:
        # SVG blueprint mode
        placeholder_images = []
        if not skip_images and tavily_key:
            queries = extract_image_placeholders(svg_content)
            if queries:
                print(f"\n[placeholders] Found {len(queries)} image placeholder(s)")
                placeholder_images = resolve_image_placeholders(queries, tavily_key)

        for query, img_bytes, mime in placeholder_images:
            parts.append(types.Part.from_text(text=f"Reference image for '{query}':"))
            parts.append(types.Part.from_bytes(data=img_bytes, mime_type=mime))

        prompt_parts.append(
            f"""I have an SVG blueprint that defines the LAYOUT and CONTENT for this slide.
Redraw this as a notebook-style carousel slide with spiral binding, dotted paper, and hand-drawn elements.

IMPORTANT:
- Preserve the layout structure, text content, and spatial arrangement from the SVG
- Add the spiral coil binding on the left edge
- Use the dotted paper background
- Render all text in handwritten marker style
- Replace any geometric shapes with hand-drawn doodle versions
- Include ALL text labels from the SVG

SVG Blueprint:
```svg
{svg_content}
```"""
        )

        if placeholder_images:
            prompt_parts.append(
                "\nI've included reference images for the IMAGE placeholders. "
                "Incorporate visual elements inspired by these references."
            )

        if prompt:
            prompt_parts.append(f"\nAdditional instructions: {prompt}")

    elif prompt:
        prompt_parts.append(f"\nSlide content:\n{prompt}")
    else:
        print("[error] Provide --svg, --prompt, or both", file=sys.stderr)
        return False

    parts.append(types.Part.from_text(text="\n\n".join(prompt_parts)))

    # Generate
    mode = "SVG blueprint" if svg_content else "text-only"
    print(f"\n[gemini] Generating notebook slide with {MODEL} ({mode} mode)...")
    t0 = time.time()

    response = client.models.generate_content(
        model=MODEL,
        contents=types.Content(role="user", parts=parts),
        config=types.GenerateContentConfig(
            response_modalities=["image", "text"],
            temperature=1.0,
            image_config=types.ImageConfig(aspect_ratio="1:1"),
        ),
    )

    elapsed = time.time() - t0
    print(f"[gemini] Generation completed in {elapsed:.1f}s")

    # Save
    saved = False
    for part in response.candidates[0].content.parts:
        if part.inline_data:
            out = Path(output_path)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(part.inline_data.data)
            size_kb = len(part.inline_data.data) // 1024
            print(f"\n[output] Saved: {out} ({size_kb}KB, {part.inline_data.mime_type})")
            saved = True
        elif part.text:
            print(f"[gemini] Note: {part.text[:300]}")

    if not saved:
        print("[error] No image was generated in the response")
        return False

    return True


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Generate notebook-style LinkedIn carousel slides with Nano Banana Pro",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # SVG blueprint mode
  python3 generate_notebook_slide.py --svg slide-blueprint.svg -o slide-1.png

  # With example slides for style matching
  python3 generate_notebook_slide.py --svg slide-blueprint.svg \\
      --examples examples/cover.png examples/comparison.png -o slide-1.png

  # Text-only quick mode
  python3 generate_notebook_slide.py --prompt "Hook: '5 AI Tools You Need'" -o slide-1.png

  # With reference images
  python3 generate_notebook_slide.py --svg slide-blueprint.svg --reference logo.png -o slide-1.png
        """,
    )
    parser.add_argument("--svg", help="Path to SVG blueprint file")
    parser.add_argument("--prompt", help="Text prompt (alone = text-only, with --svg = extra instructions)")
    parser.add_argument("-o", "--output", required=True, help="Output image path (.png)")
    parser.add_argument(
        "--examples", nargs="*", default=[],
        help="Example notebook carousel slides for style matching"
    )
    parser.add_argument(
        "--reference", nargs="*", default=[],
        help="Additional reference images (logos, icons)"
    )
    parser.add_argument("--no-images", action="store_true", help="Skip Tavily image search")
    parser.add_argument("--ref-dir", default="ref", help="Style reference directory (default: ref/)")
    parser.add_argument("--env", default=".env", help="Path to .env file (default: .env)")

    args = parser.parse_args()

    if not args.svg and not args.prompt:
        parser.error("Provide --svg, --prompt, or both")

    # Load keys
    env = load_env(args.env)
    gemini_key = get_key("GEMINI_API_KEY", env)
    tavily_key = get_key("TAVILY_API_KEY", env)

    if not gemini_key:
        sys.exit("[error] GEMINI_API_KEY not found in environment or .env")

    # Load style refs
    print("[refs] Loading style references...")
    style_refs = load_style_refs(args.ref_dir)
    if not style_refs:
        print("[refs] Warning: No reference images found in ref/ directory")

    # Load example slides
    example_parts = []
    if args.examples:
        print("[examples] Loading example slides...")
        example_parts = load_example_images(args.examples)

    # Load additional references
    reference_parts = []
    if args.reference:
        print("[refs] Loading reference images...")
        reference_parts = load_reference_images(args.reference)

    # Load SVG
    svg_content = None
    if args.svg:
        svg_path = Path(args.svg)
        if not svg_path.exists():
            sys.exit(f"[error] SVG file not found: {svg_path}")
        svg_content = svg_path.read_text()
        print(f"[svg] Loaded {svg_path} ({len(svg_content)} chars)")

    # Generate
    success = generate_slide(
        svg_content=svg_content,
        prompt=args.prompt,
        output_path=args.output,
        gemini_key=gemini_key,
        tavily_key=tavily_key if not args.no_images else None,
        style_refs=style_refs,
        example_parts=example_parts,
        reference_parts=reference_parts,
        skip_images=args.no_images,
    )

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
