"""JSONL logger with fragment-per-process + merge under flock.

Spec §6.2: avoid PIPE_BUF race by writing to a process-private fragment file,
then merging on demand.
"""
from __future__ import annotations

import contextlib
import fcntl
import json
import os
import secrets
import socket
import time as _t
from datetime import datetime, timezone
from pathlib import Path

from .conventions import assert_valid_log_phase

# One unique ID per process — all log_event calls from this process share a fragment file.
_PROC_ID: str = f"{socket.gethostname()}.{os.getpid()}.{secrets.token_hex(4)}"
# Monotonic sequence counter for stable intra-process ordering.
_seq: int = 0


def _now_iso() -> str:
    """ISO 8601 UTC with millisecond precision."""
    now = datetime.now(timezone.utc)
    return now.strftime("%Y-%m-%dT%H:%M:%S.") + f"{now.microsecond // 1000:03d}Z"


def _phase_filename(phase: str) -> str:
    return phase.replace("_", "-") + ".jsonl"


def _fragment_filename(phase: str) -> str:
    return f"{_phase_filename(phase)}.{_PROC_ID}"


def _merge_lock_path(workspace: Path, phase: str) -> Path:
    return workspace / ".log" / f".{_phase_filename(phase)}.merge.lock"


@contextlib.contextmanager
def _merge_lock(workspace: Path, phase: str, *, exclusive: bool):
    """Hold a flock on the per-phase merge lock file. Used by writers (SH) and merge (EX)."""
    lock_path = _merge_lock_path(workspace, phase)
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(lock_path, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX if exclusive else fcntl.LOCK_SH)
        try:
            yield
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)


def log_event(workspace: Path, *, phase: str, event: str,
              trace_id: str | None = None, **payload) -> None:
    assert_valid_log_phase(phase)
    global _seq
    workspace = Path(workspace)
    log_dir = workspace / ".log"
    log_dir.mkdir(parents=True, exist_ok=True)
    _seq += 1
    rec = {"ts": _now_iso(), "seq": _seq, "phase": phase, "event": event}
    if trace_id is not None:
        rec["trace_id"] = trace_id
    rec.update(payload)
    line = (json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8")
    frag = log_dir / _fragment_filename(phase)

    # Hold a SHARED lock while writing. merge() takes EX, blocking writers briefly.
    with _merge_lock(workspace, phase, exclusive=False):
        fd = os.open(frag, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
        try:
            view = memoryview(line)
            while view:
                n = os.write(fd, view)
                if n <= 0:
                    raise OSError(f"os.write returned {n} writing to {frag}")
                view = view[n:]
        finally:
            os.close(fd)


def merge(workspace: Path, *, phase: str) -> Path:
    assert_valid_log_phase(phase)
    workspace = Path(workspace)
    log_dir = workspace / ".log"
    consolidated = log_dir / _phase_filename(phase)
    fragment_glob = f"{_phase_filename(phase)}.*"
    log_dir.mkdir(parents=True, exist_ok=True)

    with _merge_lock(workspace, phase, exclusive=True):
        all_rows: list[dict] = []
        if consolidated.exists():
            for line in consolidated.read_text().splitlines():
                if line.strip():
                    all_rows.append(json.loads(line))
        fragments = sorted(
            f for f in log_dir.glob(fragment_glob) if not f.name.endswith(".merge.tmp")
        )
        for frag in fragments:
            try:
                content = frag.read_text()
            except FileNotFoundError:
                continue
            for line in content.splitlines():
                if line.strip():
                    all_rows.append(json.loads(line))
        all_rows.sort(key=lambda r: (r.get("ts", ""), r.get("seq", 0)))
        tmp = consolidated.with_suffix(consolidated.suffix + ".merge.tmp")
        with open(tmp, "wb") as f:
            for r in all_rows:
                f.write((json.dumps(r, ensure_ascii=False) + "\n").encode("utf-8"))
            f.flush()
            os.fsync(f.fileno())
        os.rename(tmp, consolidated)
        for frag in fragments:
            try:
                frag.unlink()
            except FileNotFoundError:
                continue
    return consolidated


def tail(workspace: Path, *, phase: str) -> list[dict]:
    """In-memory merge of fragments + consolidated (no mutation)."""
    assert_valid_log_phase(phase)
    workspace = Path(workspace)
    log_dir = workspace / ".log"
    consolidated = log_dir / _phase_filename(phase)
    rows: list[dict] = []

    with _merge_lock(workspace, phase, exclusive=False):
        if consolidated.exists():
            try:
                for line in consolidated.read_text().splitlines():
                    if line.strip():
                        rows.append(json.loads(line))
            except FileNotFoundError:
                pass
        fragment_glob = f"{_phase_filename(phase)}.*"
        for frag in log_dir.glob(fragment_glob):
            if frag.name.endswith(".merge.tmp"):
                continue  # in-progress merge; will be visible in consolidated after rename
            try:
                content = frag.read_text()
            except FileNotFoundError:
                continue
            for line in content.splitlines():
                if line.strip():
                    rows.append(json.loads(line))
    rows.sort(key=lambda r: (r.get("ts", ""), r.get("seq", 0)))
    return rows


def main(argv=None) -> int:
    import argparse
    parser = argparse.ArgumentParser(prog="logger.py")
    parser.add_argument("--workspace", type=Path, required=True)
    sub = parser.add_subparsers(dest="cmd", required=True)

    e = sub.add_parser("emit")
    e.add_argument("--phase", required=True)
    e.add_argument("--event", required=True)
    e.add_argument("--trace-id", default=None)
    e.add_argument("--payload", default="{}", help="JSON object")

    m = sub.add_parser("merge")
    m.add_argument("--phase", required=True)

    t = sub.add_parser("tail")
    t.add_argument("--phase", required=True)

    args = parser.parse_args(argv)
    if args.cmd == "emit":
        log_event(args.workspace, phase=args.phase, event=args.event,
                  trace_id=args.trace_id, **json.loads(args.payload))
    elif args.cmd == "merge":
        out = merge(args.workspace, phase=args.phase)
        print(out)
    elif args.cmd == "tail":
        for r in tail(args.workspace, phase=args.phase):
            print(json.dumps(r, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
