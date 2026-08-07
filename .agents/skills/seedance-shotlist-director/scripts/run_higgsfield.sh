#!/usr/bin/env bash
# Thin dispatcher: hand the built runbook to Codex as operator instructions.
# Codex drives higgsfield.ai via browser_use (must already be enabled).
# Runs codex as a child (never shell-replaces via `exec`) so lifecycle is logged.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT_DIR="${1:-out}"
RUNBOOK_MD="${OUT_DIR}/runbook.md"
RUNBOOK_JSON="${OUT_DIR}/runbook.json"

if [[ ! -f "${RUNBOOK_MD}" ]]; then
  echo "{\"svc\":\"run_higgsfield\",\"event\":\"missing_runbook\",\"err\":\"${RUNBOOK_MD} not found — run shotlist.py build first\"}" >&2
  echo "error: ${RUNBOOK_MD} not found. Run: python3 \"${SCRIPT_DIR}/shotlist.py\" build <project.yaml> -o ${OUT_DIR}" >&2
  exit 1
fi

if [[ ! -f "${RUNBOOK_JSON}" ]]; then
  echo "{\"svc\":\"run_higgsfield\",\"event\":\"missing_runbook_json\",\"err\":\"${RUNBOOK_JSON} not found\"}" >&2
  exit 1
fi

PROMPT=$(cat <<EOF
You are the Higgsfield browser operator for a Seedance 2.5 / Cinema Studio production.

Follow the operator instructions in ${RUNBOOK_MD} exactly.
Machine-readable steps: ${RUNBOOK_JSON}.
Output root: ${OUT_DIR}/ (save_as and attachment paths are relative to this root).

Rules:
- Paste every prompt VERBATIM from the runbook. Never invent or rewrite prompts.
- Execute steps in order. A step may run only when its depends_on outputs exist.
- Upload attachments in the EXACT order listed (must match @ImageN / Figure N in the prompt).
- After each step: download to ${OUT_DIR}/<save_as> and update ${OUT_DIR}/state.json
  with {status: pending|done|failed, output_file, note, takes, iteration_log}.
- Increment takes on every generation attempt. After 10-15 failed takes simplify the SHOT, not the words.
- On failed accept-check: mark failed with a note and continue. Do not retry with a modified prompt.
- Surfaces:
  - nano-banana-pro → /ai/image?model=nano-banana-pro
  - soul-2.0 / soul-cinema → Soul pages; reuse the same Soul ID
  - seedance-2.5 → /ai/video?model=seedance_2_5
  - cinema-studio → /generate (Elements only; no external uploads on CS 3.x)
- Mode/duration/model are UI params in the runbook — do not expect them in the paste block.
- After each master asset: Save to Elements when the UI offers it.
- Login is assumed. Use browser_use tools already enabled in this session.
EOF
)

echo "{\"svc\":\"run_higgsfield\",\"event\":\"start\",\"runbook\":\"${RUNBOOK_MD}\",\"out\":\"${OUT_DIR}\"}" >&2

set +e
codex exec "${PROMPT}"
code=$?
set -e

if [[ "${code}" -eq 0 ]]; then
  echo "{\"svc\":\"run_higgsfield\",\"event\":\"complete\",\"exit_code\":0,\"runbook\":\"${RUNBOOK_MD}\"}" >&2
else
  echo "{\"svc\":\"run_higgsfield\",\"event\":\"failure\",\"exit_code\":${code},\"err\":\"codex exited non-zero\",\"runbook\":\"${RUNBOOK_MD}\"}" >&2
fi

exit "${code}"
