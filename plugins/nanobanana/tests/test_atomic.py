import os
import sys
from pathlib import Path

import pytest

SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
sys.path.insert(0, str(SKILLS))

from lib.atomic import atomic_write_text  # noqa: E402


def test_atomic_write_creates_file_with_content(tmp_path: Path):
    target = tmp_path / "out.txt"
    atomic_write_text(target, "hello\nworld\n")
    assert target.read_text() == "hello\nworld\n"


def test_atomic_write_overwrites_existing_file(tmp_path: Path):
    target = tmp_path / "out.txt"
    target.write_text("old content")
    atomic_write_text(target, "new content")
    assert target.read_text() == "new content"


def test_atomic_write_no_tmp_files_remain_after_success(tmp_path: Path):
    target = tmp_path / "out.txt"
    atomic_write_text(target, "x")
    siblings = list(tmp_path.iterdir())
    assert siblings == [target], f"expected only {target.name}, found {[s.name for s in siblings]}"


def test_atomic_write_creates_parent_dirs(tmp_path: Path):
    target = tmp_path / "deep" / "nested" / "out.txt"
    atomic_write_text(target, "x")
    assert target.read_text() == "x"


def test_atomic_write_rejects_non_string_content(tmp_path: Path):
    target = tmp_path / "out.txt"
    with pytest.raises(TypeError):
        atomic_write_text(target, b"bytes-not-str")


def test_atomic_write_unlinks_tmp_on_write_failure(tmp_path: Path, monkeypatch):
    """If os.write raises mid-flight, the tmp file must be cleaned up."""
    import lib.atomic as atomic_mod
    real_write = os.write
    calls = {"n": 0}

    def boom_write(fd, data):
        calls["n"] += 1
        if calls["n"] >= 2:
            raise OSError(28, "No space left on device")
        return real_write(fd, data[:1])  # write 1 byte then fail

    monkeypatch.setattr(atomic_mod.os, "write", boom_write)
    target = tmp_path / "out.txt"
    with pytest.raises(OSError):
        atomic_mod.atomic_write_text(target, "abcdefghij")
    assert not target.exists(), "target must not exist when write failed"
    leftovers = [p.name for p in tmp_path.iterdir()]
    assert leftovers == [], f"tmp leftovers after failed write: {leftovers}"


def test_atomic_write_unlinks_tmp_on_fsync_failure(tmp_path: Path, monkeypatch):
    """If os.fsync raises, the tmp file must be cleaned up."""
    import lib.atomic as atomic_mod
    real_fsync = os.fsync

    def boom_fsync(fd):
        raise OSError(5, "I/O error")

    monkeypatch.setattr(atomic_mod.os, "fsync", boom_fsync)
    target = tmp_path / "out.txt"
    with pytest.raises(OSError):
        atomic_mod.atomic_write_text(target, "x")
    assert not target.exists()
    leftovers = [p.name for p in tmp_path.iterdir()]
    assert leftovers == [], f"tmp leftovers after fsync failure: {leftovers}"


def test_atomic_write_concurrent_does_not_collide(tmp_path: Path):
    """Two processes writing to the same target must not race on the same .tmp filename."""
    import threading
    target = tmp_path / "out.txt"
    errors: list[Exception] = []

    def writer(content: str):
        try:
            atomic_write_text(target, content)
        except Exception as e:
            errors.append(e)

    threads = [threading.Thread(target=writer, args=(f"content-{i}",)) for i in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert errors == []
    assert target.read_text().startswith("content-")
    siblings = sorted(p.name for p in tmp_path.iterdir())
    assert siblings == ["out.txt"]


def _mp_writer(target_str: str, content: str) -> None:
    import sys as _sys
    _sys.path.insert(0, str(SKILLS))
    from lib.atomic import atomic_write_text  # noqa: WPS433
    from pathlib import Path as _P
    atomic_write_text(_P(target_str), content)


def test_atomic_write_concurrent_processes_do_not_collide(tmp_path: Path):
    """Multi-process race: O_EXCL across actual fork()/exec() processes."""
    import multiprocessing as _mp
    target = tmp_path / "out.txt"
    procs = [
        _mp.Process(target=_mp_writer, args=(str(target), f"content-{i}"))
        for i in range(8)
    ]
    for p in procs:
        p.start()
    for p in procs:
        p.join(timeout=10)
        assert p.exitcode == 0, f"process {p.pid} exited {p.exitcode}"
    assert target.read_text().startswith("content-")
    siblings = sorted(p.name for p in tmp_path.iterdir())
    assert siblings == ["out.txt"], f"orphan files: {siblings}"
