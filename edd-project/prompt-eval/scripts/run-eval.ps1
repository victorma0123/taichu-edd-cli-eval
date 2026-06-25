param(
  [string]$ApiKey = $env:DASHSCOPE_API_KEY,
  [string]$Description = "prompt-eval",
  [switch]$NoCache
)

$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $PSScriptRoot
Set-Location $ProjectRoot

if (-not $ApiKey) {
  throw "DASHSCOPE_API_KEY is not set. Run: `$env:DASHSCOPE_API_KEY='sk-...' or pass -ApiKey 'sk-...'"
}

$env:DASHSCOPE_API_KEY = $ApiKey
$env:PROMPTFOO_CONFIG_DIR = ".promptfoo"

$ReportsDir = Join-Path $ProjectRoot "reports"
New-Item -ItemType Directory -Path $ReportsDir -Force | Out-Null

$Timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$JsonReport = Join-Path $ReportsDir "promptfoo-$Timestamp.json"
$HtmlReport = Join-Path $ReportsDir "promptfoo-$Timestamp.html"
$TxtReport = Join-Path $ReportsDir "promptfoo-$Timestamp.txt"

$Args = @(
  "promptfoo", "eval",
  "--description", $Description,
  "--output", $JsonReport, $HtmlReport, $TxtReport
)

if ($NoCache) {
  $Args += "--no-cache"
}

Write-Host "Running Promptfoo eval..."
Write-Host "Reports:"
Write-Host "  JSON: $JsonReport"
Write-Host "  HTML: $HtmlReport"
Write-Host "  TXT : $TxtReport"

& npx @Args

if ($LASTEXITCODE -ne 0) {
  exit $LASTEXITCODE
}

Write-Host ""
Write-Host "Eval finished."
Write-Host "Open the HTML report:"
Write-Host "  $HtmlReport"
