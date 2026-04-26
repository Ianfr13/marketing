"""Atomic text-file writes.

write_text on its own is not crash-atomic: open(mode='w') truncates the file
immediately, so a SIGKILL between truncation and close leaves the file empty
or partially written. atomic_write_text follows the standard tmp-file +
fsync + rename + dir-fsync pattern so the target either contains the full
new content or remains untouched.
"""

from __future__ import annotations

import contextlib
import os
import secrets
import socket
from pathlib import Path


def atomic_write_text(path: Path, content: str, *, encoding: str = "utf-8") -> None:
    """Atomically write `content` to `path`.

    On Linux, os.rename across the same filesystem is atomic, so readers either
    see the old file or the new one — never a partial write.
    """
    if not isinstance(content, str):
        raise TypeError(f"content must be str, got {type(content).__name__}")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    nonce = secrets.token_hex(4)
    host = socket.gethostname().replace("/", "_")
    tmp = path.parent / f".{path.name}.tmp.{host}.{os.getpid()}.{nonce}"
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    renamed = False
    try:
        try:
            data = content.encode(encoding)
            view = memoryview(data)
            while view:
                n = os.write(fd, view)
                if n <= 0:
                    raise OSError(f"os.write returned {n} writing to {tmp}")
                view = view[n:]
            os.fsync(fd)
        finally:
            os.close(fd)
        os.rename(tmp, path)
        renamed = True
    finally:
        if not renamed:
            with contextlib.suppress(OSError):
                os.unlink(tmp)
    dir_fd = os.open(str(path.parent), os.O_RDONLY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)
