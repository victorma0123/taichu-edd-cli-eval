param(
    [Parameter(Mandatory = $true)]
    [string]$HermesRepo
)

$ErrorActionPreference = "Stop"

$repo = Resolve-Path $HermesRepo
$candidates = @(
    (Join-Path $repo ".venv-runtime\Scripts\python.exe"),
    (Join-Path $repo ".venv\Scripts\python.exe"),
    "python"
)

$python = $null
foreach ($candidate in $candidates) {
    if ($candidate -eq "python" -or (Test-Path $candidate)) {
        $versionOutput = & $candidate -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"
        if ($LASTEXITCODE -ne 0) {
            continue
        }
        $parts = $versionOutput.Trim().Split(".")
        $major = [int]$parts[0]
        $minor = [int]$parts[1]
        if ($major -eq 3 -and $minor -ge 11 -and $minor -lt 14) {
            $python = $candidate
            break
        }
    }
}

if (-not $python) {
    throw "Hermes requires Python >=3.11,<3.14. Create a venv with: py -3.13 -m venv .venv-runtime"
}

Push-Location $repo
try {
    & $python cli.py --help
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
