param(
    [Parameter(Mandatory = $true)]
    [string]$TaiChuRepo,
    [string]$RunDir = "",
    [switch]$Validate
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

    $script = @'
import json
import sys
from pathlib import Path
from taichu_langfuse_eval.testset_catalog import build_catalog, validate_catalog

repo = Path(sys.argv[1])
run_dir = Path(sys.argv[2]) if sys.argv[2] else None
validate = sys.argv[3] == "1"
catalog = build_catalog(repo)
failures = validate_catalog(catalog) if validate else []
payload = {"catalog": catalog, "validation_failures": failures, "passed": not failures}
text = json.dumps(payload, ensure_ascii=False, indent=2)
print(text)
if run_dir:
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "taichu-testset-catalog.json").write_text(text, encoding="utf-8")
if failures:
    sys.exit(1)
'@
    $tempScript = Join-Path ([System.IO.Path]::GetTempPath()) "taichu-testset-catalog.py"
    Set-Content -Path $tempScript -Value $script -Encoding UTF8
    & $Python $tempScript $TaiChuRepo $RunDir ($(if ($Validate) { "1" } else { "0" }))
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
