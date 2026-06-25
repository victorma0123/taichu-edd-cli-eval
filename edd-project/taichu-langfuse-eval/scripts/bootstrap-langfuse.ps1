param(
    [string]$VendorDir = ".vendor",
    [string]$RepoUrl = "https://github.com/langfuse/langfuse.git"
)

$ErrorActionPreference = "Stop"
$ProjectRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
$VendorRoot = Join-Path $ProjectRoot $VendorDir
$LangfuseRoot = Join-Path $VendorRoot "langfuse"

New-Item -ItemType Directory -Path $VendorRoot -Force | Out-Null

if (Test-Path $LangfuseRoot) {
    Write-Host "Langfuse repository already exists: $LangfuseRoot"
    git -C $LangfuseRoot pull --ff-only
} else {
    git clone $RepoUrl $LangfuseRoot
}

Write-Host "Langfuse source is ready: $LangfuseRoot"
Write-Host "Next: .\scripts\start-langfuse.ps1"
