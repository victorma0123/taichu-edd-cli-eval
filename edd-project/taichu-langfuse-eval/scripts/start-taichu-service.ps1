param(
    [string]$TaiChuRepo = "D:\code\frames\TaiChu",
    [string]$ServiceStorageRoot = "/home/liutao/storage/",
    [string]$AdminToken = "Test1234",
    [switch]$WithHeavyAgent
)

$ErrorActionPreference = "Stop"

$repo = Resolve-Path $TaiChuRepo
$windowsPathForWsl = $repo.Path -replace '\\', '/'
$wslRepo = (& wsl bash -lc "wslpath -a '$windowsPathForWsl'").Trim()
if (-not $wslRepo) {
    throw "Failed to convert Windows path to WSL path: $($repo.Path)"
}
$heavyAgent = if ($WithHeavyAgent) { "1" } else { "0" }
$command = "cd '$wslRepo/ops' && SERVICE_STORAGE_ROOT='$ServiceStorageRoot' ADMIN_TOKEN='$AdminToken' BUILD_HEAVY_AGENT='$heavyAgent' ./deploy-backend.sh"

wsl bash -lc $command
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}
