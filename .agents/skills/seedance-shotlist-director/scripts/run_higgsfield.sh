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
- Execute steps in runbook order. A step may run only when every depends_on step has
  status "done" in ${OUT_DIR}/state.json (dependency is status, not file existence).
- State-only steps (save_as is null — project_create, check_eligibility): complete by
  updating state.json only. No download. Do not block dependents waiting for a file
  that will never appear.
- Upload attachments in the EXACT order listed (must match @ImageN / Figure N in the prompt).
- When save_as is non-null: after the step, download to ${OUT_DIR}/<save_as>.
- Always update ${OUT_DIR}/state.json:
  - BEFORE Generate: status=generating, started_at (ISO-8601 UTC)
  - On terminal status: finished_at + status done|failed + note + takes + output_file when applicable
- Increment takes on every generation attempt. After 10-15 failed takes simplify the SHOT, not the words.
- On failed accept-check: mark failed with a note and continue. Do not retry with a modified prompt
  except the single NSFW false-positive retry using the exact benign-content lock from the runbook.
- Surfaces:
  - nano-banana-pro → project Image tab (Nano Banana Pro, 2K, quantity 1/4); reuse via project asset selector
  - soul-2.0 / soul-cinema → Soul pages; reuse the same Soul ID (do not switch to Image tab after)
  - seedance-2.5 → /ai/video?model=seedance_2_5
  - cinema-studio → enter via top menu (not a bare /generate URL); model to verify is Seedance 2.5
- Mode/duration/model are UI params in the runbook — do not expect them in the paste block.
- Do not Save to Elements unless uploading a local file. Masters are generated in the project Image tab.
- Browser: use Codex in-app browser by default (session persists). External CDP only as explicit fallback.
  If logged out: STOP and tell the human — never attempt login.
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
