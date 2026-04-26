# lib/pipeline_state.py
"""pipeline_state.json — single source of truth for cell lifecycle.

This module is the ONLY legitimate path to mutate pipeline_state.json.
See spec §4.4.1.

Initial responsibilities (this task): canonical JSON, checksum, atomic write.
Subsequent tasks extend with: read+validate, transaction context, patch ops,
backup rotation, schema validation, reconcile, CLI.
"""
from __future__ import annotations

import contextlib
import fcntl
import hashlib
import json
import os
import secrets
import socket
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator

from .errors import PipelineStateCorrupted


def canonical_json_bytes(state: dict) -> bytes:
    """Spec §4.4.8: sort_keys, UTF-8, no whitespace, no float coercion."""
    return json.dumps(
        state,
        sort_keys=True,
        ensure_ascii=False,
        indent=None,
        separators=(",", ":"),
    ).encode("utf-8")


def compute_checksum(state: dict) -> str:
    """sha256 of canonical JSON without the _checksum_sha256 field."""
    body = {k: v for k, v in state.items() if k != "_checksum_sha256"}
    return hashlib.sha256(canonical_json_bytes(body)).hexdigest()


def _hostname() -> str:
    return socket.gethostname()


def _new_nonce() -> str:
    return secrets.token_hex(4)


def atomic_write(path: Path, state: dict) -> None:
    """Atomic write: tmp + fsync + rename + dir fsync. Spec §4.4.6.

    Caller must ensure state['_checksum_sha256'] is set correctly before calling.
    """
    path = Path(path)
    parent = path.parent
    parent.mkdir(parents=True, exist_ok=True)
    tmp_name = f"{path.name}.tmp.{_hostname()}.{_new_nonce()}"
    tmp = parent / tmp_name
    payload = canonical_json_bytes(state) + b"\n"
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    try:
        os.write(fd, payload)
        os.fsync(fd)
    finally:
        os.close(fd)
    os.rename(tmp, path)
    # fsync the directory so the rename is durable
    dir_fd = os.open(parent, os.O_RDONLY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)


PIPELINE_STATE_FILENAME = "pipeline_state.json"


@dataclass
class PipelineState:
    workspace: Path
    data: dict

    @classmethod
    def read(cls, workspace: Path | str) -> "PipelineState":
        workspace = Path(workspace)
        path = workspace / PIPELINE_STATE_FILENAME
        raw = path.read_bytes()
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise PipelineStateCorrupted(f"top-level not an object in {path}")
        stored = data.get("_checksum_sha256")
        recomputed = compute_checksum(data)
        if stored != recomputed:
            raise PipelineStateCorrupted(
                f"checksum mismatch in {path}: stored={stored}, recomputed={recomputed}"
            )
        return cls(workspace=workspace, data=data)


# ---------------------------------------------------------------------------
# Lock constants (Task 7)
# ---------------------------------------------------------------------------

LOCK_FILENAME = "pipeline_state.json.lock"
DEFAULT_LOCK_TIMEOUT = float(os.environ.get("PIPELINE_LOCK_TIMEOUT", "30"))


class _LockTimeout(PipelineStateCorrupted):
    pass


def _acquire_flock(lock_path: Path, timeout: float) -> int:
    """Acquire exclusive flock on lock_path. Return open fd."""
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(lock_path, os.O_RDWR | os.O_CREAT, 0o644)
    deadline = time.monotonic() + timeout
    while True:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return fd
        except BlockingIOError:
            if time.monotonic() >= deadline:
                os.close(fd)
                raise _LockTimeout(
                    f"failed to acquire {lock_path} within {timeout}s"
                    " — another process holds the lock"
                )
            time.sleep(0.05)


@contextlib.contextmanager
def _flock(workspace: Path, timeout: float) -> Iterator[None]:
    fd = _acquire_flock(workspace / LOCK_FILENAME, timeout)
    try:
        yield
    finally:
        try:
            fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)


# ---------------------------------------------------------------------------
# Transaction (Task 7)
# ---------------------------------------------------------------------------

class _Transaction:
    """Mutable wrapper carrying a fresh copy of state during a transaction.

    Direct assignment (``txn.data[...] = ...``) is allowed for now (Task 7).
    Task 8 introduces patch ops (set/increment/…) and discourages direct mutation.
    """

    def __init__(self, workspace: Path, base: dict, holder_label: str) -> None:
        self.workspace = workspace
        self.data = json.loads(json.dumps(base))  # deep copy
        self.holder_label = holder_label
        # Task 8 will record patch ops here.
        self._patches: list = []


@contextlib.contextmanager
def _transaction_cm(
    workspace: Path, holder_label: str, timeout: float
) -> Iterator[_Transaction]:
    with _flock(workspace, timeout):
        # Re-read base state under lock so we always start from latest on-disk.
        base = PipelineState.read(workspace).data
        txn = _Transaction(workspace, base, holder_label)
        try:
            yield txn
        except BaseException:
            # Exception path — release lock, do NOT write.
            raise
        # Clean exit — recompute checksum and persist atomically.
        new_state = txn.data
        new_state["_checksum_sha256"] = compute_checksum(new_state)
        atomic_write(workspace / PIPELINE_STATE_FILENAME, new_state)


def _attach_transaction_to_class() -> None:
    @classmethod  # type: ignore[misc]
    def transaction(  # noqa: D401
        cls,
        workspace: "Path | str",
        holder_label: str = "unknown",
        timeout: float = DEFAULT_LOCK_TIMEOUT,
    ):
        """Context manager: acquire flock, re-read, write on clean exit."""
        return _transaction_cm(Path(workspace), holder_label, timeout)

    PipelineState.transaction = transaction  # type: ignore[attr-defined]


_attach_transaction_to_class()
