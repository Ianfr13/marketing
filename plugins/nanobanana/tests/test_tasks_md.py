"""Test tasks.md parser and serializer (Task 7)."""
from pathlib import Path
import pytest
from lib.tasks_md import Task, TaskStatus, parse_tasks_md, write_tasks_md


def test_parse_pending_tasks():
    text = (
        "- [ ] build-prompt:F121-v1\n"
        "- [ ] generate:F121-v1\n"
        "- [ ] validate:F121-v1\n"
    )
    tasks = parse_tasks_md(text)
    assert len(tasks) == 3
    assert tasks[0].kind == "build-prompt"
    assert tasks[0].criativo_id == "F121-v1"
    assert tasks[0].status == TaskStatus.PENDING
    assert tasks[0].error is None


def test_parse_done_and_failed_tasks():
    text = (
        "- [x] build-prompt:F121-v1\n"
        "- [!] generate:F121-v1 — wavespeed timeout after 60s\n"
    )
    tasks = parse_tasks_md(text)
    assert tasks[0].status == TaskStatus.DONE
    assert tasks[1].status == TaskStatus.FAILED
    assert tasks[1].error == "wavespeed timeout after 60s"


def test_write_tasks_md_round_trips():
    tasks = [
        Task(kind="build-prompt", criativo_id="F121-v1", status=TaskStatus.DONE),
        Task(kind="generate", criativo_id="F121-v1", status=TaskStatus.FAILED, error="boom"),
        Task(kind="validate", criativo_id="F121-v1", status=TaskStatus.PENDING),
    ]
    text = write_tasks_md(tasks)
    parsed = parse_tasks_md(text)
    assert parsed == tasks


def test_parse_ignores_blank_lines_and_comments():
    text = (
        "# Tasks for campaign creatina-douravita\n"
        "\n"
        "- [ ] build-prompt:F121-v1\n"
        "\n"
    )
    tasks = parse_tasks_md(text)
    assert len(tasks) == 1


def test_parse_rejects_unknown_status_marker():
    with pytest.raises(ValueError, match="malformed"):
        parse_tasks_md("- [?] build-prompt:F121-v1\n")
