"""Workspace bootstrap + context_hash. Spec §7 §10 §11."""
from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

import yaml

try:
    from .conventions import DAY_RE, assert_valid_slug
    from .errors import ConventionViolation
    from .pipeline_state import (
        atomic_write, compute_checksum, PIPELINE_STATE_FILENAME,
        cleanup_tmp_orphans, PIPELINE_VERSION_CURRENT,
    )
except ImportError:
    # Running as __main__ (python lib/workspace.py ...): fix sys.path first.
    import sys as _sys
    import os as _os
    _lib_dir = _os.path.dirname(_os.path.abspath(__file__))
    _skill_root = _os.path.dirname(_lib_dir)
    if _skill_root not in _sys.path:
        _sys.path.insert(0, _skill_root)
    from lib.conventions import DAY_RE, assert_valid_slug  # type: ignore[no-redef]
    from lib.errors import ConventionViolation  # type: ignore[no-redef]
    from lib.pipeline_state import (  # type: ignore[no-redef]
        atomic_write, compute_checksum, PIPELINE_STATE_FILENAME,
        cleanup_tmp_orphans, PIPELINE_VERSION_CURRENT,
    )


SUBDIRS = (".log", "research/raw", "research/classified",
           "copy_bank", "design_bank", "prompts", "output")

BLOCKED_FS_TYPES = {"nfs", "nfs4", "cifs", "smbfs", "smb3", "vboxsf", "9p"}


def _strip_frontmatter(text: str) -> str:
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    if end == -1:
        return ""
    return text[3:end].strip()


def context_hash(context_md_path: Path) -> str:
    """sha256 of frontmatter dict with `campanha.hash` removed. Spec §7."""
    raw = Path(context_md_path).read_text()
    fm_text = _strip_frontmatter(raw)
    if not fm_text:
        raise ConventionViolation("context.md", str(context_md_path), "missing or empty frontmatter")
    fm = yaml.safe_load(fm_text) or {}
    if isinstance(fm, dict) and isinstance(fm.get("campanha"), dict):
        fm["campanha"].pop("hash", None)
    canonical = json.dumps(fm, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _check_same_filesystem(workspace: Path) -> None:
    parent = workspace.parent
    if parent.stat().st_dev != workspace.stat().st_dev:
        raise ConventionViolation(
            "workspace-fs", str(workspace),
            f"workspace and parent on different filesystems — atomic rename unsafe",
        )


def _check_fs_type(workspace: Path, allow_fuse: bool = False) -> None:
    """Read /proc/self/mountinfo and reject network/FUSE FS unless --allow-fuse."""
    target = os.path.abspath(workspace)
    try:
        with open("/proc/self/mountinfo") as f:
            mounts = []
            for line in f:
                parts = line.split()
                # mountinfo: 36 35 98:0 /mnt1 /mnt1 rw,noatime master:1 - ext4 /dev/root rw
                # mount point at index 4 (0-indexed); fs type after the " - "
                try:
                    mp = parts[4]
                    sep = parts.index("-")
                    fstype = parts[sep + 1]
                    mounts.append((mp, fstype))
                except (IndexError, ValueError):
                    continue
    except FileNotFoundError:
        return  # non-Linux
    # Find the longest matching mount point
    mounts.sort(key=lambda x: len(x[0]), reverse=True)
    for mp, fstype in mounts:
        if target == mp or target.startswith(mp.rstrip("/") + "/"):
            if fstype in BLOCKED_FS_TYPES:
                raise ConventionViolation(
                    "workspace-fs-type", str(workspace),
                    f"filesystem {fstype!r} lacks reliable POSIX semantics for rename/flock",
                )
            if fstype.startswith("fuse") and not allow_fuse:
                raise ConventionViolation(
                    "workspace-fs-type", str(workspace),
                    f"filesystem {fstype!r} is FUSE — pass --allow-fuse if you accept the risks",
                )
            return


def bootstrap(workspace_root: Path, slug: str, *, day: str | None = None,
              allow_fuse: bool = False, strict: bool = False) -> Path:
    """Create workspace/<day>/<slug>/ with empty pipeline_state.json. Idempotent."""
    assert_valid_slug(slug)
    if day is None:
        day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if not DAY_RE.fullmatch(day):
        raise ConventionViolation("day", day, "must be YYYY-MM-DD UTC")

    ws = Path(workspace_root) / day / slug

    # Detect duplicate slug across days (scan before mkdir so strict can raise early)
    existing_other_days: list[str] = []
    _root = Path(workspace_root)
    if _root.exists():
        for entry in _root.iterdir():
            if not entry.is_dir() or not DAY_RE.fullmatch(entry.name):
                continue
            if entry.name == day:
                continue
            if (entry / slug).is_dir() and (entry / slug / PIPELINE_STATE_FILENAME).exists():
                existing_other_days.append(entry.name)
    if existing_other_days:
        if strict:
            raise ConventionViolation(
                "duplicate-slug", slug,
                f"workspace for slug {slug!r} already exists on day(s): {existing_other_days}",
            )

    ws.mkdir(parents=True, exist_ok=True)
    for sub in SUBDIRS:
        (ws / sub).mkdir(parents=True, exist_ok=True)

    _check_same_filesystem(ws)
    _check_fs_type(ws, allow_fuse=allow_fuse)

    cleanup_tmp_orphans(ws)

    state_path = ws / PIPELINE_STATE_FILENAME
    if state_path.exists():
        # Validate checksum + version of existing state before returning.
        try:
            from .pipeline_state import PipelineState  # local to avoid circular at import time
        except ImportError:
            from lib.pipeline_state import PipelineState  # type: ignore[no-redef]
        PipelineState.read(ws)  # raises PipelineStateCorrupted / VersionMismatch on issue
        return ws

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")[:-4] + "Z"
    state = {
        "_warning": "Mutate ONLY via lib/pipeline_state.py. Direct edits invalidate _checksum_sha256 and abort next read.",
        "_checksum_sha256": "",
        "campanha_slug": slug,
        "pipeline_version": PIPELINE_VERSION_CURRENT,
        "context_hash": None,
        "trace_id_root": f"{slug}-{now}",
        "created_at": now,
        "updated_at": now,
        "phases": {f"phase_{n}": {"status": "pending"} for n in [
            "1_research", "2_briefing", "3_matriz", "3a_copy", "3b_design", "4_validate", "5_generate",
        ]},
        "celulas": {},
        "alerts": [],
    }
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(state_path, state)

    # Emit workspace.bootstrap event via the logger.
    try:
        from .logger import log_event
    except ImportError:
        from lib.logger import log_event  # type: ignore[no-redef]
    log_event(ws, phase="foundation", event="workspace.bootstrap", campanha_slug=slug)

    if existing_other_days:
        log_event(ws, phase="foundation", event="workspace.bootstrap.duplicate_slug",
                  campanha_slug=slug, existing_day=existing_other_days[0],
                  all_existing_days=existing_other_days)

    return ws


import argparse


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="workspace.py")
    sub = parser.add_subparsers(dest="cmd", required=True)

    pb = sub.add_parser("bootstrap")
    pb.add_argument("--workspace-root", type=Path, required=True)
    pb.add_argument("--slug", required=True)
    pb.add_argument("--day", default=None)
    pb.add_argument("--allow-fuse", action="store_true")

    ph = sub.add_parser("context-hash")
    ph.add_argument("--context-md", type=Path, required=True)

    args = parser.parse_args(argv)
    if args.cmd == "bootstrap":
        ws = bootstrap(args.workspace_root, args.slug, day=args.day, allow_fuse=args.allow_fuse)
        print(ws)
    elif args.cmd == "context-hash":
        print(context_hash(args.context_md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
