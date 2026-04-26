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
