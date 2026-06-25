#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${CODE_ROOT:-}" ]]; then
  if [[ -d /mnt/d/code ]]; then
    CODE_ROOT=/mnt/d/code
  elif [[ -d /d/code ]]; then
    CODE_ROOT=/d/code
  else
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    CODE_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
  fi
fi

if ! command -v wslpath >/dev/null 2>&1; then
  echo "This script targets the D:\\code Windows workspace from WSL and requires wslpath."
  exit 1
fi

if ! command -v powershell.exe >/dev/null 2>&1; then
  echo "This script targets the D:\\code Windows workspace from WSL and requires powershell.exe."
  exit 1
fi

RUN_ID="$(date +%Y%m%d-%H%M%S)__taichu__agent-capability__simphone__qwen37__full"
RESULT_ROOT="${CODE_ROOT}/test_result/${RUN_ID}"
mkdir -p "${RESULT_ROOT}/outputs" "${RESULT_ROOT}/case-runs" "${RESULT_ROOT}/merged"

WIN_CODE_ROOT="$(wslpath -w "${CODE_ROOT}")"
WIN_RESULT_ROOT="$(wslpath -w "${RESULT_ROOT}")"
WIN_PROJECT_ROOT="${WIN_CODE_ROOT}\\edd-project\\taichu-langfuse-eval"

echo "Running TaiChu-only agent capability eval..."
echo "RunId: ${RUN_ID}"

powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "\
  \$ErrorActionPreference = 'Stop'; \
  \$env:TAICHU_EVAL_DEVICE_PROFILE = 'simulated_phone'; \
  \$env:EVAL_OUTPUT_DIR = '${WIN_RESULT_ROOT}\\outputs'; \
  \$env:EVAL_RUN_ROOT = '${WIN_RESULT_ROOT}\\case-runs'; \
  Set-Location '${WIN_PROJECT_ROOT}'; \
  & '.\\scripts\\run-agent-capability-score.ps1' \
    -Subject taichu \
    -TaiChuDeviceProfile simulated_phone \
    -ScoringConfig '.\\configs\\agent-scoring.default.json' \
    -LlmJudge \
    -LlmJudgeConfig '.\\configs\\taichu.local.json' \
    -LlmJudgeTimeoutSeconds 15 \
    -Results '${WIN_RESULT_ROOT}\\outputs\\eval-results.jsonl' \
    -Report '${WIN_RESULT_ROOT}\\merged\\agent-capability-report.md' \
    -ScoreCsv '${WIN_RESULT_ROOT}\\merged\\langfuse-scores.csv'; \
  exit \$LASTEXITCODE"

echo "Output: ${RESULT_ROOT}"
