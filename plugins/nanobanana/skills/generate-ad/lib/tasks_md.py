"""tasks.md state machine — parse + serialize the executor's durable state.

Format (one task per line):
    - [ ] <kind>:<criativo_id>
    - [x] <kind>:<criativo_id>
    - [!] <kind>:<criativo_id> — <error message>

`kind` is one of: build-prompt, generate, validate.
Comment lines (starting with #) and blank lines are tolerated and discarded on parse.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import re


class TaskStatus(str, Enum):
    PENDING = "pending"
    DONE = "done"
    FAILED = "failed"


_LINE_RE = re.compile(
    r"^- \[(?P<mark>[ x!])\] (?P<kind>[a-z\-]+):(?P<cid>\S+?)(?: — (?P<err>.+))?$"
)
_MARK_TO_STATUS = {" ": TaskStatus.PENDING, "x": TaskStatus.DONE, "!": TaskStatus.FAILED}
_STATUS_TO_MARK = {v: k for k, v in _MARK_TO_STATUS.items()}


@dataclass
class Task:
    kind: str
    criativo_id: str
    status: TaskStatus = TaskStatus.PENDING
    error: str | None = None


def parse_tasks_md(text: str) -> list[Task]:
    tasks: list[Task] = []
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        if not line or line.startswith("#"):
            continue
        m = _LINE_RE.match(line)
        if not m:
            raise ValueError(f"malformed tasks.md line: {raw_line!r}")
        tasks.append(Task(
            kind=m.group("kind"),
            criativo_id=m.group("cid"),
            status=_MARK_TO_STATUS[m.group("mark")],
            error=m.group("err"),
        ))
    return tasks


def write_tasks_md(tasks: list[Task]) -> str:
    lines: list[str] = []
    for t in tasks:
        mark = _STATUS_TO_MARK[t.status]
        suffix = f" — {t.error}" if t.error else ""
        lines.append(f"- [{mark}] {t.kind}:{t.criativo_id}{suffix}")
    return "\n".join(lines) + "\n"
