# lib/pipeline_state.py
"""pipeline_state.json — single source of truth for cell lifecycle.

This module is the ONLY legitimate path to mutate pipeline_state.json.
See spec §4.4.1.

Initial responsibilities (this task): canonical JSON, checksum, atomic write.
Subsequent tasks extend with: read+validate, transaction context, patch ops,
backup rotation, schema validation, reconcile, CLI.
"""
from __future__ import annotations

import hashlib
import json
import os
import secrets
import socket
from pathlib import Path
from typing import Any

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
