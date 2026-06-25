param(
    [Parameter(Mandatory = $true)]
    [string]$TaiChuRepo
)

$ErrorActionPreference = "Continue"
$repo = Resolve-Path $TaiChuRepo

function Test-CommandAvailable {
    param([string]$Name)
    return [bool](Get-Command $Name -ErrorAction SilentlyContinue)
}

$checks = [ordered]@{}
$checks["hdc"] = Test-CommandAvailable "hdc"
$checks["flutter"] = Test-CommandAvailable "flutter"
$checks["node"] = Test-CommandAvailable "node"
$checks["ohpm"] = Test-CommandAvailable "ohpm"
$checks["hvigorw"] = Test-CommandAvailable "hvigorw"
$checks["OHOS_SDK_ROOT"] = -not [string]::IsNullOrWhiteSpace($env:OHOS_SDK_ROOT)
$checks["run_taichu_app_smoke_tests"] = Test-Path (Join-Path $repo "run_taichu_app_smoke_tests.sh")
$checks["flutteragui_run_device_smoke"] = Test-Path (Join-Path $repo "clients\flutteragui\run_device_smoke_tests.sh")
$checks["ffi_v2_source"] = Test-Path (Join-Path $repo "libs\mobile\taichu-ffi-v2\src\lib.rs")

$hdcTargets = ""
if ($checks["hdc"]) {
    try {
        $hdcTargets = (& hdc list targets 2>&1 | Out-String).Trim()
    } catch {
        $hdcTargets = $_.Exception.Message
    }
}

$missing = @()
foreach ($key in $checks.Keys) {
    if (-not $checks[$key]) {
        $missing += $key
    }
}

[pscustomobject]@{
    repo = [string]$repo
    checks = $checks
    hdc_targets = $hdcTargets
    missing = $missing
    passed = ($missing.Count -eq 0)
} | ConvertTo-Json -Depth 6

if ($missing.Count -gt 0) {
    exit 1
}
