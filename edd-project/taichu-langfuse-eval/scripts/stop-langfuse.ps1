param(
    [string]$VendorDir = ".vendor",
    [string]$ComposeFile = ""
)

$ErrorActionPreference = "Stop"
$ProjectRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
$LangfuseRoot = Join-Path (Join-Path $ProjectRoot $VendorDir) "langfuse"
$Docker = (Get-Command docker -ErrorAction SilentlyContinue).Source
if ([string]::IsNullOrWhiteSpace($Docker)) {
    $Docker = "C:\Program Files\Docker\Docker\resources\bin\docker.exe"
}
if (-not (Test-Path $Docker)) {
    throw "docker.exe not found. Install and start Docker Desktop first."
}
$DockerBin = Split-Path $Docker -Parent
if ($env:Path -notlike "*$DockerBin*") {
    $env:Path = "$DockerBin;$env:Path"
}

if (-not (Test-Path $LangfuseRoot)) {
    throw "Langfuse repository not found: $LangfuseRoot"
}

if ([string]::IsNullOrWhiteSpace($ComposeFile)) {
    $candidates = @(
        "docker-compose.yml",
        "docker-compose.yaml",
        "docker-compose.dev.yml",
        "docker-compose.dev.yaml"
    )
    foreach ($candidate in $candidates) {
        $path = Join-Path $LangfuseRoot $candidate
        if (Test-Path $path) {
            $ComposeFile = $path
            break
        }
    }
}

if ([string]::IsNullOrWhiteSpace($ComposeFile)) {
    throw "No docker compose file found in $LangfuseRoot. Pass -ComposeFile explicitly."
}

& $Docker compose -f $ComposeFile down
