param(
    [string]$HermesRepo = $env:HERMES_REPO,
    [string]$PythonVersion = "3.13",
    [switch]$FullInstall
)

$ErrorActionPreference = "Stop"

if ([string]::IsNullOrWhiteSpace($HermesRepo)) {
    $HermesRepo = "D:\code\frames\hermes-agent"
}

$repo = Resolve-Path $HermesRepo
$venvPython = Join-Path $repo ".venv-runtime\Scripts\python.exe"
if (-not (Test-Path $venvPython)) {
    Push-Location $repo
    try {
        & py "-$PythonVersion" -m venv .venv-runtime
    } finally {
        Pop-Location
    }
}

Push-Location $repo
try {
    & $venvPython -m pip install --upgrade pip
    if ($FullInstall) {
        & $venvPython -m pip install -e .
    } else {
        & $venvPython -m pip install `
            pyyaml==6.0.3 `
            prompt_toolkit==3.0.52 `
            rich==14.3.3 `
            fire==0.7.1 `
            python-dotenv==1.2.2 `
            requests==2.33.0 `
            jinja2==3.1.6 `
            packaging==26.0 `
            tenacity==9.1.4
    }
} finally {
    Pop-Location
}
