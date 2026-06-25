@echo off
setlocal

for %%I in ("%~dp0..") do set "CODE_ROOT=%%~fI"
set "PROJECT_ROOT=%CODE_ROOT%\edd-project\taichu-langfuse-eval"

for /f %%i in ('powershell -NoProfile -Command "Get-Date -Format yyyyMMdd-HHmmss"') do set "TS=%%i"
set "RUN_ID=%TS%__taichu__agent-capability__simphone__qwen37__full"
set "RESULT_ROOT=%CODE_ROOT%\test_result\%RUN_ID%"

set "TAICHU_EVAL_DEVICE_PROFILE=simulated_phone"
set "EVAL_OUTPUT_DIR=%RESULT_ROOT%\outputs"
set "EVAL_RUN_ROOT=%RESULT_ROOT%\case-runs"

if not exist "%PROJECT_ROOT%" (
  echo Project not found: %PROJECT_ROOT%
  pause
  exit /b 1
)

mkdir "%RESULT_ROOT%\outputs" 2>nul
mkdir "%RESULT_ROOT%\case-runs" 2>nul
mkdir "%RESULT_ROOT%\merged" 2>nul

cd /d "%PROJECT_ROOT%" || (
  echo Failed to enter %PROJECT_ROOT%
  pause
  exit /b 1
)

echo Running TaiChu-only agent capability eval...
echo RunId: %RUN_ID%

powershell -NoProfile -ExecutionPolicy Bypass -File ".\scripts\run-agent-capability-score.ps1" ^
  -Subject taichu ^
  -TaiChuDeviceProfile simulated_phone ^
  -ScoringConfig ".\configs\agent-scoring.default.json" ^
  -LlmJudge ^
  -LlmJudgeConfig ".\configs\taichu.local.json" ^
  -LlmJudgeTimeoutSeconds 15 ^
  -Results "%RESULT_ROOT%\outputs\eval-results.jsonl" ^
  -Report "%RESULT_ROOT%\merged\agent-capability-report.md" ^
  -ScoreCsv "%RESULT_ROOT%\merged\langfuse-scores.csv"

set "EXIT_CODE=%ERRORLEVEL%"
echo.
echo Output: %RESULT_ROOT%
echo Exit code: %EXIT_CODE%
pause
exit /b %EXIT_CODE%
