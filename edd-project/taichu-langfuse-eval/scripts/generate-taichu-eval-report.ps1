param(
    [string]$Results = "outputs\eval-results.jsonl",
    [string]$Output = "outputs\eval-report.md",
    [switch]$AllRecords
)

$ErrorActionPreference = "Stop"
$ProjectRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
$Python = Join-Path $ProjectRoot ".venv\Scripts\python.exe"

if (-not (Test-Path $Python)) {
    throw "Python virtualenv not found: $Python"
}

Push-Location $ProjectRoot
try {
    $SrcPath = Join-Path $ProjectRoot "src"
    if ([string]::IsNullOrWhiteSpace($env:PYTHONPATH)) {
        $env:PYTHONPATH = $SrcPath
    } else {
        $env:PYTHONPATH = "$SrcPath;$env:PYTHONPATH"
    }

    $args = @(
        "-m", "taichu_langfuse_eval.cli",
        "report",
        "--results", $Results,
        "--output", $Output
    )
    if ($AllRecords) {
        $args += "--all-records"
    }

    & $Python @args
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
