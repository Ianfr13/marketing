"""Workspace-level file locking to serialize run_tasks/build_tasks.

The lock prevents two run_tasks invocations from racing on `out_path.exists()`
(which would result in real-money double-charges) and prevents build_tasks from
silently clobbering live updates from a concurrent run_tasks.

Single lockfile per workspace: <workspace>/.run_tasks.lock
Acquired non-blocking by default — second invocation fails fast.
"""

from __future__ import annotations

import contextlib
import fcntl
from pathlib import Path
from typing import Iterator


class WorkspaceBusyError(RuntimeError):
    """Raised when the workspace lock is already held by another process."""


@contextlib.contextmanager
def workspace_lock(workspace: Path, *, blocking: bool = False) -> Iterator[None]:
    """Acquire an exclusive flock on <workspace>/.run_tasks.lock.

    `blocking=False` (default) raises WorkspaceBusyError if another process holds
    the lock. `blocking=True` waits indefinitely.
    """
    workspace = Path(workspace)
    workspace.mkdir(parents=True, exist_ok=True)
    lock_path = workspace / ".run_tasks.lock"
    f = lock_path.open("a+")
    try:
        flags = fcntl.LOCK_EX
        if not blocking:
            flags |= fcntl.LOCK_NB
        try:
            fcntl.flock(f.fileno(), flags)
        except BlockingIOError as e:
            raise WorkspaceBusyError(
                f"workspace {workspace} is locked by another process. "
                f"lockfile: {lock_path}. Wait for the running build_tasks/run_tasks "
                f"to finish. Identify the holder with `lsof {lock_path}` if needed; "
                f"do NOT delete the lockfile — fcntl locks live on the open fd, so "
                f"deleting the file lets a new process race in and break safety."
            ) from e
        try:
            yield
        finally:
            with contextlib.suppress(Exception):
                fcntl.flock(f.fileno(), fcntl.LOCK_UN)
    finally:
        f.close()
