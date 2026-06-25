param(
    [string[]]$Dataset = @(
        "datasets\taichu_capability_cases.jsonl",
        "datasets\command_cases.jsonl"
    ),
    [switch]$DryRun,
    [switch]$IncludeDisabled,
    [switch]$FailFast,
    [switch]$SkipLangfuseCheck
)

$ErrorActionPreference = "Stop"
$ProjectRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
$Python = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
$EnvPath = Join-Path $ProjectRoot ".env"
$CargoBin = Join-Path $env:USERPROFILE ".cargo\bin"

function Get-DotEnvValue {
    param(
        [string]$Path,
        [string]$Name
    )

    if (-not (Test-Path $Path)) {
        return $null
    }

    $pattern = "^\s*$([regex]::Escape($Name))\s*=\s*(.+?)\s*$"
    foreach ($line in Get-Content -Path $Path) {
        if ($line -match $pattern) {
            return $matches[1].Trim().Trim('"').Trim("'")
        }
    }
    return $null
}

if (-not (Test-Path $Python)) {
    throw "Python virtualenv not found: $Python. Run: python -m venv .venv; .\.venv\Scripts\python.exe -m pip install -r requirements.txt"
}
if ((Test-Path $CargoBin) -and ($env:Path -notlike "*$CargoBin*")) {
    $env:Path = "$CargoBin;$env:Path"
}

$LangfuseHost = Get-DotEnvValue -Path $EnvPath -Name "LANGFUSE_HOST"
if ([string]::IsNullOrWhiteSpace($LangfuseHost)) {
    $LangfuseHost = Get-DotEnvValue -Path $EnvPath -Name "LANGFUSE_BASE_URL"
}
if ([string]::IsNullOrWhiteSpace($LangfuseHost)) {
    $LangfuseHost = "http://localhost:3030"
}

$PublicKey = Get-DotEnvValue -Path $EnvPath -Name "LANGFUSE_PUBLIC_KEY"
$SecretKey = Get-DotEnvValue -Path $EnvPath -Name "LANGFUSE_SECRET_KEY"

if (-not $DryRun -and ([string]::IsNullOrWhiteSpace($PublicKey) -or [string]::IsNullOrWhiteSpace($SecretKey))) {
    throw "LANGFUSE_PUBLIC_KEY and LANGFUSE_SECRET_KEY are required in $EnvPath unless -DryRun is used."
}

if (-not $SkipLangfuseCheck) {
    try {
        $status = (Invoke-WebRequest -Uri $LangfuseHost -UseBasicParsing -TimeoutSec 20).StatusCode
        Write-Host "Langfuse is reachable at $LangfuseHost (HTTP $status)."
    } catch {
        throw "Langfuse is not reachable at $LangfuseHost. Start it first with: .\scripts\start-langfuse.ps1"
    }
} else {
    Write-Host "Skipping Langfuse reachability check."
}

Push-Location $ProjectRoot
try {
    $SrcPath = Join-Path $ProjectRoot "src"
    if ([string]::IsNullOrWhiteSpace($env:PYTHONPATH)) {
        $env:PYTHONPATH = $SrcPath
    } else {
        $env:PYTHONPATH = "$SrcPath;$env:PYTHONPATH"
    }

    $failedDatasets = @()
    foreach ($datasetPath in $Dataset) {
        if (-not (Test-Path $datasetPath)) {
            throw "Dataset not found: $datasetPath"
        }

        $args = @(
            "-m", "taichu_langfuse_eval.cli",
            "run",
            "--dataset", $datasetPath
        )
        if ($DryRun) {
            $args += "--dry-run"
        }
        if ($IncludeDisabled) {
            $args += "--include-disabled"
        }

        Write-Host "Running eval dataset: $datasetPath"
        & $Python @args
        if ($LASTEXITCODE -ne 0) {
            $failedDatasets += "$datasetPath (exit code $LASTEXITCODE)"
            Write-Warning "Eval dataset failed: $datasetPath (exit code $LASTEXITCODE)."
            if ($FailFast) {
                throw "Eval dataset failed: $datasetPath (exit code $LASTEXITCODE)."
            }
        }
    }

    if ($failedDatasets.Count -gt 0) {
        Write-Warning "One or more eval datasets failed:"
        foreach ($failed in $failedDatasets) {
            Write-Warning "  $failed"
        }
        exit 1
    }
} finally {
    Pop-Location
}

Write-Host "Eval completed. Open $LangfuseHost and check Traces / Scores for tags: taichu, local-eval."
