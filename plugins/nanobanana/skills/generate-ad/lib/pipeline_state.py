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
import functools
import hashlib
import json
import os
import re
import secrets
import socket
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Any, Iterator

from jsonschema import Draft202012Validator

try:
    from .errors import PipelineStateCorrupted, PipelineStateVersionMismatch
except ImportError:
    # Running as __main__ (python lib/pipeline_state.py ...): fix sys.path first.
    import sys as _sys
    import os as _os
    _lib_dir = _os.path.dirname(_os.path.abspath(__file__))
    _skill_root = _os.path.dirname(_lib_dir)
    if _skill_root not in _sys.path:
        _sys.path.insert(0, _skill_root)
    from lib.errors import PipelineStateCorrupted, PipelineStateVersionMismatch  # type: ignore[no-redef]


_SCHEMA_REL = "../references/schemas/pipeline_state.schema.json"

PIPELINE_VERSION_CURRENT = "2.0"


@functools.lru_cache(maxsize=1)
def _schema_validator() -> Draft202012Validator:
    here = Path(__file__).resolve().parent
    schema_path = (here / _SCHEMA_REL).resolve()
    schema = json.loads(schema_path.read_text())
    return Draft202012Validator(schema)


def _validate_or_raise(state: dict) -> None:
    """Validate state against the JSON Schema; raise ValidationError on failure."""
    _schema_validator().validate(state)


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


def _check_version(state: dict) -> None:
    """Raise PipelineStateVersionMismatch if major version differs. Spec §4.6."""
    v = state.get("pipeline_version")
    if not isinstance(v, str):
        raise PipelineStateCorrupted("pipeline_version missing or not string")
    major_found = v.split(".")[0]
    major_expected = PIPELINE_VERSION_CURRENT.split(".")[0]
    if major_found != major_expected:
        raise PipelineStateVersionMismatch(found=v, expected=PIPELINE_VERSION_CURRENT)


def cleanup_tmp_orphans(workspace: Path, max_age_hours: float = 24) -> list[str]:
    """Remove stale .tmp.* orphan files older than max_age_hours. Spec §4.4.10."""
    import time as _t
    workspace = Path(workspace)
    cutoff = _t.time() - max_age_hours * 3600
    removed: list[str] = []
    for p in workspace.iterdir():
        if not p.name.startswith(f"{PIPELINE_STATE_FILENAME}.tmp."):
            continue
        try:
            if p.stat().st_mtime < cutoff:
                p.unlink()
                removed.append(p.name)
        except FileNotFoundError:
            pass
    return removed


# ---------------------------------------------------------------------------
# Backup rotation constants (Task 9)
# ---------------------------------------------------------------------------

BACKUP_PATTERN = "pipeline_state.backup.{n}.json"
BACKUP_LATEST = "pipeline_state.backup.latest"
BACKUP_SLOTS = 5


def _next_backup_slot(workspace: Path) -> int:
    latest = workspace / BACKUP_LATEST
    if latest.is_symlink():
        target = latest.readlink().name
        # extract N from "pipeline_state.backup.<N>.json"
        try:
            current = int(target.split(".")[2])
        except (IndexError, ValueError):
            current = 0
        return (current % BACKUP_SLOTS) + 1
    return 1


def _write_backup(workspace: Path, base_state: dict) -> None:
    n = _next_backup_slot(workspace)
    backup_path = workspace / BACKUP_PATTERN.format(n=n)
    atomic_write(backup_path, base_state)
    latest = workspace / BACKUP_LATEST
    if latest.is_symlink() or latest.exists():
        latest.unlink()
    latest.symlink_to(backup_path.name)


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
        _check_version(data)
        return cls(workspace=workspace, data=data)

    @classmethod
    def restore_backup(cls, workspace: "Path | str", *, slot: "str | int" = "latest") -> "PipelineState":
        """Restore pipeline_state.json from a backup slot, under flock + schema validation.

        Validates the backup's checksum AND pipeline_version before applying.
        Mutation goes through PipelineState.transaction so the previous state is
        backed up, schema is checked, and lock audit is written.
        """
        workspace = Path(workspace)
        if slot == "latest":
            latest = workspace / BACKUP_LATEST
            if not latest.exists():
                raise PipelineStateCorrupted(f"no latest backup symlink at {latest}")
            src = latest.resolve()
        else:
            src = workspace / BACKUP_PATTERN.format(n=int(slot))

        raw = src.read_bytes()
        data = json.loads(raw)
        if data.get("_checksum_sha256") != compute_checksum(data):
            raise PipelineStateCorrupted(f"backup {src} has invalid checksum")
        # Version compatibility check — major must match.
        _check_version(data)

        # Apply through the transaction so flock + schema validation + backup-of-old happen.
        with PipelineState.transaction(workspace, holder_label="restore_backup") as txn:
            # Replace top-level keys (preserving _checksum_sha256, which the transaction
            # recomputes on commit). Strip the stored checksum so the recompute uses
            # the canonical body.
            restored = {k: v for k, v in data.items() if k != "_checksum_sha256"}
            # Wipe txn.data and overlay restored
            for k in list(txn.data.keys()):
                if k != "_checksum_sha256":
                    del txn.data[k]
            txn.data.update(restored)
        return cls.read(workspace)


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
# Path-traversal helper (Task 8)
# ---------------------------------------------------------------------------

def _walk(obj: dict, path: str, *, parent: bool = False):
    """Walk a dot-separated path through nested dicts.

    If parent=True, returns (parent_dict, last_key).
    Otherwise returns the value at the path.
    Auto-creates intermediate dicts when writing (parent=True).
    """
    parts = path.split(".")
    if parent:
        cursor = obj
        for p in parts[:-1]:
            if p not in cursor:
                cursor[p] = {}
            cursor = cursor[p]
        return cursor, parts[-1]
    cursor = obj
    for p in parts:
        cursor = cursor[p]
    return cursor


# ---------------------------------------------------------------------------
# Transaction (Task 7 + Task 8 patch ops)
# ---------------------------------------------------------------------------

class _Transaction:
    """Mutable wrapper carrying a fresh copy of state during a transaction.

    Direct assignment (``txn.data[...] = ...``) is allowed for compatibility.
    Patch ops (set/increment/add_decimal/append) are preferred for Task 8+.
    """

    def __init__(self, workspace: Path, base: dict, holder_label: str) -> None:
        self.workspace = workspace
        self.data = json.loads(json.dumps(base))  # deep copy
        self.holder_label = holder_label
        self._patches: list = []
        self._touched_cells: set[str] = set()

    # --- patch ops (Task 8) -------------------------------------------------

    def _maybe_track_cell(self, path: str) -> None:
        """Record cell id if the path mutates inside a cell (spec §4.4.4)."""
        if path.startswith("celulas.") and "." in path[len("celulas."):]:
            cid = path.split(".", 2)[1]
            self._touched_cells.add(cid)

    def set(self, path: str, value: Any) -> None:
        """Set a dotted-path value. Auto-creates intermediate dicts."""
        self._maybe_track_cell(path)
        parent, key = _walk(self.data, path, parent=True)
        parent[key] = value

    def increment(self, path: str, delta: int = 1) -> None:
        """Increment an integer field by delta. Raises TypeError if not int."""
        self._maybe_track_cell(path)
        parent, key = _walk(self.data, path, parent=True)
        current = parent.get(key)
        if not isinstance(current, int) or isinstance(current, bool):
            raise TypeError(
                f"increment target {path!r} is not int (got {type(current).__name__})"
            )
        parent[key] = current + delta

    def add_decimal(self, path: str, amount: Decimal) -> None:
        """Add a Decimal amount to a string-encoded decimal field.

        Reads current value as Decimal, adds amount, stores as 4-decimal-place
        string. Never uses float arithmetic.
        """
        if not isinstance(amount, Decimal):
            raise TypeError(
                f"add_decimal amount must be Decimal, got {type(amount).__name__}"
            )
        self._maybe_track_cell(path)
        parent, key = _walk(self.data, path, parent=True)
        current_str = parent.get(key)
        if not isinstance(current_str, str):
            raise TypeError(
                f"add_decimal target {path!r} is not a string Decimal"
                f" (got {type(current_str).__name__})"
            )
        current = Decimal(current_str)
        result = (current + amount).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
        parent[key] = f"{result:.4f}"

    def append(self, path: str, item: Any) -> None:
        """Append item to a list at the given dotted path."""
        self._maybe_track_cell(path)
        parent, key = _walk(self.data, path, parent=True)
        target = parent.get(key)
        if not isinstance(target, list):
            raise TypeError(
                f"append target {path!r} is not list (got {type(target).__name__})"
            )
        target.append(item)


@contextlib.contextmanager
def _transaction_cm(
    workspace: Path, holder_label: str, timeout: float
) -> Iterator[_Transaction]:
    # Cleanup stale tmp orphans before acquiring the lock (cheap, no-op on empty). Spec §4.4.10.
    cleanup_tmp_orphans(workspace)
    with _flock(workspace, timeout):
        # Re-read base state under lock so we always start from latest on-disk.
        base = PipelineState.read(workspace).data
        txn = _Transaction(workspace, base, holder_label)
        try:
            yield txn
        except BaseException:
            # Exception path — release lock, do NOT write.
            raise
        # Clean exit — stamp updated_at + write lock audit for touched cells, then persist.
        ts_now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")[:-4] + "Z"
        if txn._touched_cells:
            for cid in txn._touched_cells:
                if cid in txn.data.get("celulas", {}):
                    txn.data["celulas"][cid]["lock"] = {
                        "hostname": _hostname(),
                        "ts_iso": ts_now,
                        "nonce": _new_nonce(),
                        "holder_label": holder_label,
                    }
        txn.data["updated_at"] = ts_now
        new_state = txn.data
        new_state["_checksum_sha256"] = compute_checksum(new_state)
        _validate_or_raise(new_state)
        # Backup pre-mutation state (already checksum-validated by .read above)
        _write_backup(workspace, base)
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


# ---------------------------------------------------------------------------
# Reconcile (Task 12) — Spec §4.4.9
# ---------------------------------------------------------------------------

# TODO(spec §4.4.9 Case B): full orphan adoption requires scanning bank files for trace_id match.
# Currently reconcile handles Case A (rollback when artifact missing), Case B (YAML adoption
# when artifact exists and trace_id matches), and Case C (state matches disk).
# Adoption of PNG/txt orphan artifacts is in a follow-up scope.

TERMINAL_STATES = frozenset({"manual_fallback"})  # DONE is NOT terminal — its PNG can drift

EXPECTED_ARTIFACTS = {
    "copy_emitted":     "copy_bank/cell_{cell_id}.yaml",
    "copy_validated":   "copy_bank/cell_{cell_id}.yaml",
    "copy_approved":    "copy_bank/cell_{cell_id}.yaml",
    "design_emitted":   "design_bank/cell_{cell_id}.yaml",
    "design_validated": "design_bank/cell_{cell_id}.yaml",
    "design_approved":  "design_bank/cell_{cell_id}.yaml",
    "built":            "prompts/{trace_hash8}-{criativo_id}.txt",
    "generated":        "output/{trace_hash8}-{criativo_id}.png",
    "image_validated":  "output/{trace_hash8}-{criativo_id}.png",
    "DONE":             "output/{trace_hash8}-{criativo_id}.png",
}

# Order of statuses (advancing): used to find rollback target
STATUS_PROGRESS = [
    "drafted",
    "copy_in_progress", "copy_emitted", "copy_validated", "copy_approved",
    "design_in_progress", "design_emitted", "design_validated", "design_approved",
    "built", "generated", "image_validated", "DONE",
]

# Maps each status to its immediate predecessor for Case A one-step demote.
# `drafted` and `manual_fallback` have no demote target (fall back to "drafted").
STATUS_PREVIOUS: dict[str, str] = {
    "copy_in_progress":   "drafted",
    "copy_emitted":       "copy_in_progress",
    "copy_validated":     "copy_emitted",
    "copy_approved":      "copy_validated",
    "design_in_progress": "copy_approved",
    "design_emitted":     "design_in_progress",
    "design_validated":   "design_emitted",
    "design_approved":    "design_validated",
    "built":              "design_approved",
    "generated":          "built",
    "image_validated":    "generated",
    "DONE":               "image_validated",
}


def _expected_artifact_path(cell_id: str, cell: dict, status: str) -> str | None:
    template = EXPECTED_ARTIFACTS.get(status)
    if template is None:
        return None
    fields: dict = {
        "cell_id": cell_id,
        "criativo_id": cell.get("criativo_id"),
    }
    if "{trace_hash8}" in template:
        trace = cell.get("trace_id")
        fields["trace_hash8"] = hashlib.sha256(trace.encode("utf-8")).hexdigest()[:8]
    if cell.get("criativo_id") is None and "{criativo_id}" in template:
        try:
            from .errors import PipelineStateInvariantViolated
        except ImportError:
            from lib.errors import PipelineStateInvariantViolated  # type: ignore[no-redef]
        raise PipelineStateInvariantViolated(
            f"cell {cell_id} has status {status} but criativo_id is null"
        )
    return template.format(**fields)


def _validate_yaml_trace_match(path: Path, trace_id: str) -> bool:
    try:
        import yaml
        data = yaml.safe_load(path.read_text())
        return isinstance(data, dict) and data.get("trace_id") == trace_id
    except Exception:
        return False


def _diagnose(workspace: Path, cid: str, cell: dict) -> dict:
    status = cell["status"]
    if status in TERMINAL_STATES:
        return {"case": "C", "from": status, "to": status}
    expected_rel = EXPECTED_ARTIFACTS.get(status)
    if expected_rel is not None:
        expected_path = workspace / _expected_artifact_path(cid, cell, status)
        if expected_path.exists():
            return {"case": "C", "from": status, "to": status}
        return {"case": "A", "from": status, "to": STATUS_PREVIOUS.get(status, "drafted")}
    # Case B candidate: status without expected artifact (e.g. "drafted") but artifact may exist.
    # Try probing copy_bank and design_bank for trace_id match.
    trace_id = cell.get("trace_id")
    if trace_id:
        for candidate_rel, target_status in [
            (f"copy_bank/cell_{cid}.yaml", "copy_emitted"),
            (f"design_bank/cell_{cid}.yaml", "design_emitted"),
        ]:
            cand = workspace / candidate_rel
            if cand.exists():
                if _validate_yaml_trace_match(cand, trace_id):
                    return {
                        "case": "B-adopted",
                        "from": status,
                        "to": target_status,
                        "artifact_path": candidate_rel,
                    }
                return {
                    "case": "B-quarantined",
                    "from": status,
                    "to": status,
                    "artifact_path": candidate_rel,
                }
    return {"case": "C", "from": status, "to": status}


def _quarantine_artifact(workspace: Path, rel: str) -> None:
    from datetime import datetime, timezone
    src = workspace / rel
    if not src.exists():
        return
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest = workspace / ".orphans" / ts / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    src.rename(dest)


def reconcile(workspace: "Path | str", dry_run: bool = True) -> dict:
    """Reconcile pipeline_state.json with on-disk artifacts. Spec §4.4.9.

    Returns: dict[cell_id, {"case": "A"|"B-adopted"|"B-quarantined"|"C", "from": str, "to": str|None}]
    """
    workspace = Path(workspace)
    state = PipelineState.read(workspace)
    summary: dict[str, dict] = {}

    if dry_run:
        # Compute summary without mutating
        for cid, cell in state.data["celulas"].items():
            summary[cid] = _diagnose(workspace, cid, cell)
        return summary

    with PipelineState.transaction(workspace, holder_label="reconcile") as txn:
        for cid, cell in list(txn.data["celulas"].items()):
            diag = _diagnose(workspace, cid, cell)
            summary[cid] = diag
            if diag["case"] == "A":
                txn.set(f"celulas.{cid}.status", diag["to"])
            elif diag["case"] == "B-adopted":
                txn.set(f"celulas.{cid}.status", diag["to"])
            elif diag["case"] == "B-quarantined":
                _quarantine_artifact(workspace, diag["artifact_path"])
    return summary


# ---------------------------------------------------------------------------
# CLI (Task 13) — Spec §4.4.3, §4.4.7, §4.6
# ---------------------------------------------------------------------------

import argparse as _argparse


def _coerce_scalar(s: str):
    """Best-effort scalar parse: null → None, true/false → bool, int, else str."""
    if s == "null":
        return None
    if s == "true":
        return True
    if s == "false":
        return False
    try:
        return int(s)
    except ValueError:
        return s


def _cli_update(args: _argparse.Namespace) -> None:
    with PipelineState.transaction(
        args.workspace, holder_label=args.holder_label, timeout=args.lock_timeout
    ) as txn:
        txn.set(args.path, _coerce_scalar(args.value))


def _cli_increment(args: _argparse.Namespace) -> None:
    with PipelineState.transaction(
        args.workspace, holder_label=args.holder_label, timeout=args.lock_timeout
    ) as txn:
        txn.increment(args.path, args.by)


def _parse_batch_line(line: str) -> "tuple[str, str, object] | None":
    """Format: <op> <path> <json-value>

    Examples:
        set celulas.cell_x.status "copy_emitted"
        set "alerts.0.msg" "hello world"
        increment phases.phase_3a_copy.n_done 1
        add_decimal phases.phase_3a_copy.cost_usd "0.0500"
        append alerts {"ts":"2026-04-26T00:00:00Z","level":"info","msg":"x"}

    Path may be bare or double-quoted (no embedded escapes). Value MUST be valid JSON.
    """
    s = line.strip()
    if not s or s.startswith("#"):
        return None
    # Capture op (alpha+underscore), path (bare-no-spaces or double-quoted), value (JSON)
    m = re.match(r'^(?P<op>[a-z_]+)\s+(?P<path>"[^"]+"|\S+)\s+(?P<value>.+)$', s)
    if not m:
        raise ValueError(f"malformed batch line: {line!r}")
    op = m.group("op")
    path = m.group("path")
    if path.startswith('"') and path.endswith('"'):
        path = path[1:-1]
    value_raw = m.group("value").strip()
    if not value_raw:
        raise ValueError(f"batch line missing value: {line!r}")
    try:
        value = json.loads(value_raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"batch value must be JSON: {value_raw!r} ({e})") from e
    return op, path, value


def _cli_batch(args: _argparse.Namespace) -> None:
    import sys as _sys
    ops = []
    for line in _sys.stdin:
        parsed = _parse_batch_line(line)
        if parsed is None:
            continue
        ops.append(parsed)
    with PipelineState.transaction(
        args.workspace, holder_label=args.holder_label, timeout=args.lock_timeout
    ) as txn:
        for kind, path, value in ops:
            if kind == "set":
                txn.set(path, value)
            elif kind == "increment":
                if not isinstance(value, int) or isinstance(value, bool):
                    raise ValueError(f"increment delta must be integer JSON, got {value!r}")
                txn.increment(path, value)
            elif kind == "add_decimal":
                txn.add_decimal(path, Decimal(str(value)))
            elif kind == "append":
                txn.append(path, value)
            else:
                raise SystemExit(f"unknown batch op: {kind!r}")


def _cli_reconcile(args: _argparse.Namespace) -> None:
    summary = reconcile(args.workspace, dry_run=args.dry_run)
    print(json.dumps(summary, indent=2))


def _cli_restore(args: _argparse.Namespace) -> None:
    PipelineState.restore_backup(args.workspace, slot=args.slot)
    print(f"restored backup {args.slot} into {args.workspace}/pipeline_state.json")


def _cli_migrate(args: _argparse.Namespace) -> None:
    raise SystemExit(
        "migration not implemented yet — see spec §4.6. v1.x → v2.x requires manual transformation."
    )


def _add_shared(p: "_argparse.ArgumentParser") -> "_argparse.ArgumentParser":
    """Add --workspace / --holder-label / --lock-timeout to subparser p."""
    p.add_argument("--workspace", type=Path, required=True)
    p.add_argument("--holder-label", default="cli")
    p.add_argument("--lock-timeout", type=float, default=DEFAULT_LOCK_TIMEOUT)
    return p


def main(argv: "list[str] | None" = None) -> int:
    """Entrypoint: python lib/pipeline_state.py <subcommand> --workspace <dir> ..."""
    parser = _argparse.ArgumentParser(prog="pipeline_state.py")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_up = _add_shared(sub.add_parser("update"))
    p_up.add_argument("--path", required=True)
    p_up.add_argument("--value", required=True)
    p_up.set_defaults(func=_cli_update)

    p_inc = _add_shared(sub.add_parser("increment"))
    p_inc.add_argument("--path", required=True)
    p_inc.add_argument("--by", type=int, required=True)
    p_inc.set_defaults(func=_cli_increment)

    _add_shared(sub.add_parser("batch")).set_defaults(func=_cli_batch)

    p_rec = _add_shared(sub.add_parser("reconcile"))
    p_rec.add_argument("--dry-run", action="store_true")
    p_rec.set_defaults(func=_cli_reconcile)

    p_res = _add_shared(sub.add_parser("restore"))
    p_res.add_argument("--slot", default="latest")
    p_res.set_defaults(func=_cli_restore)

    p_mig = _add_shared(sub.add_parser("migrate"))
    p_mig.add_argument("--from-version", required=True)
    p_mig.add_argument("--to-version", required=True)
    p_mig.set_defaults(func=_cli_migrate)

    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
