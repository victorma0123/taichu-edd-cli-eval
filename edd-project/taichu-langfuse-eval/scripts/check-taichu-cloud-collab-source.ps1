param(
    [Parameter(Mandatory = $true)]
    [string]$TaiChuRepo
)

$ErrorActionPreference = "Stop"
$repo = Resolve-Path $TaiChuRepo

$required = @(
    "cloud-collab\taichu-sdk\src\runtime.rs",
    "cloud-collab\cloud-collab-subagent\src\install.rs",
    "cloud-collab\agent-collab\src\registry.rs",
    "cloud-collab\agent-presence\src",
    "cloud-collab\session-sync\src",
    "cloud-collab\file-transfer\src",
    "cloud-collab\llm-router\src",
    "docs\guides\cloud-sdk-developer-guide.md",
    "docs\architecture\cloud-collaboration.md"
)

$missing = @()
foreach ($relative in $required) {
    $path = Join-Path $repo $relative
    if (-not (Test-Path $path)) {
        $missing += $relative
    }
}

[pscustomobject]@{
    repo = [string]$repo
    checked = $required
    missing = $missing
    passed = ($missing.Count -eq 0)
} | ConvertTo-Json -Depth 5

if ($missing.Count -gt 0) {
    exit 1
}
