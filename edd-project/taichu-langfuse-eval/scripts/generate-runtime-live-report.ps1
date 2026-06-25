param(
    [string]$Results = "outputs\eval-results.jsonl",
    [string]$Output = "outputs\runtime-live-report.md"
)

$ErrorActionPreference = "Stop"
$ProjectRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
$Python = Join-Path $ProjectRoot ".venv\Scripts\python.exe"

Push-Location $ProjectRoot
try {
    $env:PYTHONPATH = "src;$env:PYTHONPATH"
    & $Python -m taichu_langfuse_eval.deep_report `
        --results $Results `
        --output $Output `
        --dataset datasets\runtime_live_taichu_openclaw_cases.jsonl `
        --suite runtime-live
    if ($LASTEXITCODE -ne 0) {
        exit $LASTEXITCODE
    }
} finally {
    Pop-Location
}
