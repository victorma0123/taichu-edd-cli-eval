param(
    [Parameter(Mandatory=$true)][string]$Dataset,
    [string]$OutputDir = "D:\code",
    [string]$RunId,
    [switch]$SkipPreflight,
    [switch]$ContinueOnPreflightFailure
)

$ErrorActionPreference = "Stop"

$ProjectRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
Set-Location -Path $ProjectRoot

$python = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python)) {
    throw "Python venv not found: $python"
}

if (-not $RunId) {
    $RunId = Get-Date -Format "yyyyMMdd-HHmmss"
}

$outputRoot = Resolve-Path -Path $OutputDir -ErrorAction SilentlyContinue
if (-not $outputRoot) {
    New-Item -ItemType Directory -Path $OutputDir | Out-Null
    $outputRoot = Resolve-Path -Path $OutputDir
}

$outputLeaf = Split-Path -Leaf $outputRoot
if ($outputLeaf -eq $RunId) {
    $runDir = $outputRoot.Path
} else {
    $runDir = Join-Path $outputRoot $RunId
}
$runOutputDir = Join-Path $runDir "outputs"
$runCaseDir = Join-Path $runDir "case-runs"
New-Item -ItemType Directory -Path $runOutputDir -Force | Out-Null
New-Item -ItemType Directory -Path $runCaseDir -Force | Out-Null

$env:PYTHONPATH = "src"
$env:EVAL_OUTPUT_DIR = $runOutputDir
$env:EVAL_RUN_ROOT = $runCaseDir

$preflightPath = Join-Path $runDir "preflight.json"
if (-not $SkipPreflight) {
    & $python -m taichu_langfuse_eval.preflight --output $preflightPath
    $preflightExit = $LASTEXITCODE
    if ($preflightExit -ne 0 -and -not $ContinueOnPreflightFailure) {
        Write-Warning "Preflight failed. Report generation stopped before scoring. See $preflightPath"
        exit $preflightExit
    }
}

$resultsPath = Join-Path $runOutputDir "eval-results.jsonl"
$reportPath = Join-Path $outputRoot "agent-capability-subset-report.md"
$scoreCsvPath = Join-Path $outputRoot "langfuse-scores.csv"
$manifestPath = Join-Path $runDir "manifest.json"

& $python -m taichu_langfuse_eval.cli run --dataset $Dataset
$runExit = $LASTEXITCODE

& $python -m taichu_langfuse_eval.agent_report --results $resultsPath --output $reportPath --dataset $Dataset
if ($LASTEXITCODE -ne 0 -and $runExit -eq 0) { $runExit = $LASTEXITCODE }

& $python -m taichu_langfuse_eval.langfuse_csv_export --results $resultsPath --output $scoreCsvPath --dataset $Dataset
if ($LASTEXITCODE -ne 0 -and $runExit -eq 0) { $runExit = $LASTEXITCODE }

$manifest = [ordered]@{
    run_id = $RunId
    run_dir = $runDir
    dataset = (Resolve-Path -Path $Dataset).Path
    results = $resultsPath
    preflight = $preflightPath
    markdown_report = $reportPath
    csv = $scoreCsvPath
    html_report = (Join-Path $outputRoot "langfuse-scores.report.html")
    exit_code = $runExit
}
$manifest | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $manifestPath -Encoding UTF8

$converter = "D:\code\edd-project\Convert-LangfuseScoresReport.ps1"
if (Test-Path -LiteralPath $converter) {
    & $converter -InputPath $scoreCsvPath -OutputDirectory $outputRoot -ManifestPath $manifestPath -PreflightPath $preflightPath
    if ($LASTEXITCODE -ne 0 -and $runExit -eq 0) { $runExit = $LASTEXITCODE }
} else {
    Write-Warning "Converter not found: $converter"
    if ($runExit -eq 0) { $runExit = 1 }
}

Write-Output "Run manifest: $manifestPath"
Write-Output "Markdown report: $reportPath"
Write-Output "HTML report: $(Join-Path $outputRoot 'langfuse-scores.report.html')"
exit $runExit
