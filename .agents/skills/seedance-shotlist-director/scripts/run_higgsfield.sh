#!/usr/bin/env bash
# Thin dispatcher: hand the built runbook to higgsfield_driver.py (patchright).
# Headful Chromium under Xvfb when DISPLAY is unset (clean servers have none).
# Never shell-replaces via bare `exec` so lifecycle is logged.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT_DIR="${1:-out}"
# drop the out_dir positional so remaining args pass to the driver (--probe, --cookies, …)
if [[ $# -ge 1 ]]; then
  shift
fi
RUNBOOK_MD="${OUT_DIR}/runbook.md"
RUNBOOK_JSON="${OUT_DIR}/runbook.json"
DRIVER="${SCRIPT_DIR}/higgsfield_driver.py"

if [[ ! -f "${RUNBOOK_MD}" ]]; then
  echo "{\"svc\":\"run_higgsfield\",\"event\":\"missing_runbook\",\"err\":\"${RUNBOOK_MD} not found — run shotlist.py build first\"}" >&2
  echo "error: ${RUNBOOK_MD} not found. Run: python3 \"${SCRIPT_DIR}/shotlist.py\" build <project.yaml> -o ${OUT_DIR}" >&2
  exit 1
fi

if [[ ! -f "${RUNBOOK_JSON}" ]]; then
  echo "{\"svc\":\"run_higgsfield\",\"event\":\"missing_runbook_json\",\"err\":\"${RUNBOOK_JSON} not found\"}" >&2
  exit 1
fi

if [[ ! -f "${DRIVER}" ]]; then
  echo "{\"svc\":\"run_higgsfield\",\"event\":\"missing_driver\",\"err\":\"${DRIVER} not found\"}" >&2
  exit 1
fi

# Prefer local venv if present (scripts/.venv or skill-root .venv)
PYTHON=""
for cand in \
  "${SCRIPT_DIR}/.venv/bin/python" \
  "${SCRIPT_DIR}/../.venv/bin/python" \
  ; do
  if [[ -x "${cand}" ]]; then
    PYTHON="${cand}"
    break
  fi
done
if [[ -z "${PYTHON}" ]]; then
  PYTHON="$(command -v python3 || command -v python)"
fi

echo "{\"svc\":\"run_higgsfield\",\"event\":\"start\",\"runbook\":\"${RUNBOOK_MD}\",\"out\":\"${OUT_DIR}\",\"driver\":\"higgsfield_driver\"}" >&2

# Headful Chromium needs a display; use xvfb-run when DISPLAY is unset.
set +e
if [[ -z "${DISPLAY:-}" ]] && command -v xvfb-run >/dev/null 2>&1; then
  xvfb-run -a "${PYTHON}" "${DRIVER}" "${OUT_DIR}" "$@"
  code=$?
elif [[ -z "${DISPLAY:-}" ]]; then
  echo "{\"svc\":\"run_higgsfield\",\"event\":\"failure\",\"exit_code\":1,\"err\":\"DISPLAY unset and xvfb-run not found\"}" >&2
  exit 1
else
  "${PYTHON}" "${DRIVER}" "${OUT_DIR}" "$@"
  code=$?
fi
set -e

if [[ "${code}" -eq 0 ]]; then
  echo "{\"svc\":\"run_higgsfield\",\"event\":\"complete\",\"exit_code\":0,\"runbook\":\"${RUNBOOK_MD}\"}" >&2
else
  echo "{\"svc\":\"run_higgsfield\",\"event\":\"failure\",\"exit_code\":${code},\"err\":\"higgsfield_driver exited non-zero\",\"runbook\":\"${RUNBOOK_MD}\"}" >&2
fi

exit "${code}"
