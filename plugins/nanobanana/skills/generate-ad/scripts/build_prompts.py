#!/usr/bin/env python3
# plugins/nanobanana/skills/generate-ad/scripts/build_prompts.py
"""build_prompts: context.yaml + copy_bank.yaml + design_bank.yaml → prompts/<id>.txt

Pure deterministic merge. No LLM, no API calls. Output is byte-stable for
checksum-based drift detection in build_tasks.

Usage:
    python build_prompts.py --context CTX_PATH --workspace WS_PATH
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, ValidationError

# Allow `import lib.*` when invoked as a script
SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.atomic import atomic_write_text
from lib.format_loader import load_format
from lib.prompt_builder import (
    PromptBuildError,
    build_prompt,
    extract_reference_images,
)
# Phase 8.3 closure: trace_id propagation via lib.trace_id.resolve_default — WIRING_GAP-7.
from lib.trace_id import resolve_default
from lib.validation import (
    assert_contained as _assert_contained,
    validate_context_dict,
)


def _load_yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _validate(data: dict, schema_path: Path) -> None:
    schema = json.loads(schema_path.read_text())
    Draft202012Validator(schema).validate(data)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--context", type=Path, required=True)
    ap.add_argument("--workspace", type=Path, required=True)
    ap.add_argument(
        "--trace-id", default=None,
        help="trace_id propagated into jsonl events; defaults to "
             "<pipeline_state.trace_id_root>-build",
    )
    args = ap.parse_args()

    # Plan 08.3-02 (WIRING_GAP-7): resolve --trace-id default via the shared
    # lib.trace_id.resolve_default helper. build_prompts is a pure
    # deterministic merge — no log_event emission.
    if args.trace_id is None:
        args.trace_id = resolve_default(args.workspace, "build")

    schemas_dir = SKILL_DIR / "references" / "schemas"
    formats_dir = SKILL_DIR / "references" / "formats"

    try:
        ctx = _load_yaml(args.context)
    except FileNotFoundError:
        print(f"[error] context file not found: {args.context}", file=sys.stderr)
        return 2
    except yaml.YAMLError as e:
        print(f"[error] YAML parse error in {args.context}: {e}", file=sys.stderr)
        return 2

    try:
        validate_context_dict(ctx)
    except ValidationError as e:
        print(f"[error] context.yaml invalid: {e.message} (path={list(e.absolute_path)})",
              file=sys.stderr)
        return 2
    # Anchor to the LITERAL parent of args.context (not args.context.resolve()
    # .parent) so a symlinked context.yaml cannot shift the trust root.
    ctx_root = args.context.parent.resolve()
    try:
        _assert_contained(args.context.resolve(), ctx_root, "context.yaml")
    except ValueError as e:
        print(f"[error] {e}", file=sys.stderr)
        return 2
    copy_bank_path = (ctx_root / ctx["copy_bank_ref"]).resolve()
    design_bank_path = (ctx_root / ctx["design_bank_ref"]).resolve()
    try:
        _assert_contained(copy_bank_path, ctx_root, "copy_bank_ref")
        _assert_contained(design_bank_path, ctx_root, "design_bank_ref")
    except ValueError as e:
        print(f"[error] {e}", file=sys.stderr)
        return 2
    try:
        copy_bank = _load_yaml(copy_bank_path)
    except FileNotFoundError:
        print(f"[error] copy_bank not found: {copy_bank_path}", file=sys.stderr)
        return 2
    except yaml.YAMLError as e:
        print(f"[error] YAML parse error in {copy_bank_path}: {e}", file=sys.stderr)
        return 2
    try:
        design_bank = _load_yaml(design_bank_path)
    except FileNotFoundError:
        print(f"[error] design_bank not found: {design_bank_path}", file=sys.stderr)
        return 2
    except yaml.YAMLError as e:
        print(f"[error] YAML parse error in {design_bank_path}: {e}", file=sys.stderr)
        return 2

    try:
        _validate(copy_bank, schemas_dir / "copy_bank.schema.json")
    except ValidationError as e:
        print(f"[error] copy_bank.yaml invalid: {e.message} (path={list(e.absolute_path)})",
              file=sys.stderr)
        return 2
    try:
        _validate(design_bank, schemas_dir / "design_bank.schema.json")
    except ValidationError as e:
        print(f"[error] design_bank.yaml invalid: {e.message} (path={list(e.absolute_path)})",
              file=sys.stderr)
        return 2

    copy_by_id = {e["id"]: e for e in copy_bank["entries"]}
    design_by_id = {e["id"]: e for e in design_bank["entries"]}

    # Phase 8.7-02: load briefing.json so prompt_builder can substitute
    # PRODUCT_NAME / PRODUCT_HERO_VISUAL / oferta fields. Try canonical
    # workspace location first, then research/ subdir (Phase 8.5 pattern),
    # then fall back to {} — prompt_builder will surface MissingVariableError
    # with the exact unresolved vars listed (better than silent contamination).
    briefing_dict: dict = {}
    for candidate in (args.workspace / "briefing.json",
                      args.workspace / "research" / "briefing.json"):
        if candidate.exists():
            try:
                briefing_dict = json.loads(candidate.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as e:
                print(f"[warn] briefing at {candidate} unreadable: {e}", file=sys.stderr)
                briefing_dict = {}
            break

    out_dir = args.workspace / "prompts"
    out_dir.mkdir(parents=True, exist_ok=True)

    written = 0
    for criativo in ctx.get("criativos", []):
        cid = criativo["id"]
        copy_id = criativo["copy_id"]
        design_id = criativo["design_id"]
        if copy_id not in copy_by_id:
            print(f"[error] criativo {cid!r}: copy_id {copy_id!r} not in copy_bank",
                  file=sys.stderr)
            return 2
        if design_id not in design_by_id:
            print(f"[error] criativo {cid!r}: design_id {design_id!r} not in design_bank",
                  file=sys.stderr)
            return 2
        try:
            fmt = load_format(criativo["formato"], formats_dir=formats_dir)
        except FileNotFoundError as e:
            print(f"[error] criativo {cid!r}: {e}", file=sys.stderr)
            return 2
        try:
            text = build_prompt(
                criativo=criativo,
                copy_entry=copy_by_id[copy_id],
                design_entry=design_by_id[design_id],
                fmt=fmt,
                briefing=briefing_dict,
            )
        except PromptBuildError as e:
            print(f"[error] {e}", file=sys.stderr)
            return 2
        out_path = (out_dir / f"{cid}.txt").resolve()
        try:
            _assert_contained(out_path, out_dir.resolve(), f"criativo {cid!r} id")
        except ValueError as e:
            print(f"[error] {e}", file=sys.stderr)
            return 2
        atomic_write_text(out_path, text)

        # Phase 9.2: refs sidecar — always write, empty list when no refs.
        # project_root is the workspace itself (briefing.json paths are
        # relative to where the briefing lives).
        try:
            refs = extract_reference_images(
                briefing_dict, project_root=args.workspace
            )
        except PromptBuildError as e:
            print(f"[error] criativo {cid!r}: {e}", file=sys.stderr)
            return 2
        refs_payload = {
            "criativo_id": cid,
            "reference_images": [str(p) for p in refs],
        }
        refs_path = (out_dir / f"{cid}.refs.json").resolve()
        try:
            _assert_contained(refs_path, out_dir.resolve(),
                              f"refs sidecar for {cid!r}")
        except ValueError as e:
            print(f"[error] {e}", file=sys.stderr)
            return 2
        atomic_write_text(refs_path, json.dumps(refs_payload, indent=2) + "\n")

        written += 1

    print(f"[build_prompts] wrote {written} prompt(s) to {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
