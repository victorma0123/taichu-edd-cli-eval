param(
    [Parameter(Mandatory = $true)]
    [string]$TaiChuRepo
)

$ErrorActionPreference = "Stop"
$repo = Resolve-Path $TaiChuRepo

$required = @(
    "libs\system-test\src",
    "libs\taichu-debug\src",
    "services\rust\taichu-service\src\system_test\api.rs",
    "services\rust\taichu-service\src\system_test\service_bridge.rs",
    "services\rust\taichu-service\src\system_test\storage.rs",
    "docs\capabilities\system-test-and-debug.md"
)

$missing = @()
foreach ($relative in $required) {
    $path = Join-Path $repo $relative
    if (-not (Test-Path $path)) {
        $missing += $relative
    }
}

$apiPath = Join-Path $repo "services\rust\taichu-service\src\system_test\api.rs"
$apiText = if (Test-Path $apiPath) { Get-Content -Path $apiPath -Raw -Encoding UTF8 } else { "" }
$routeMarkers = @("/tests/case", "/tests/run", "/tests/run/records", "/tests/run/record")
$missingMarkers = @()
foreach ($marker in $routeMarkers) {
    if ($apiText -notlike "*$marker*") {
        $missingMarkers += $marker
    }
}

[pscustomobject]@{
    repo = [string]$repo
    checked = $required
    missing = $missing
    route_markers = $routeMarkers
    missing_route_markers = $missingMarkers
    passed = ($missing.Count -eq 0 -and $missingMarkers.Count -eq 0)
} | ConvertTo-Json -Depth 5

if ($missing.Count -gt 0 -or $missingMarkers.Count -gt 0) {
    exit 1
}
