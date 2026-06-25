param(
    [Parameter(Mandatory = $true)]
    [string]$TaiChuRepo,
    [Parameter(Mandatory = $true)]
    [string]$RunDir,
    [Parameter(Mandatory = $true)]
    [string]$CargoArgs
)

$ErrorActionPreference = "Stop"

$CargoBin = Join-Path $env:USERPROFILE ".cargo\bin"
if ((Test-Path $CargoBin) -and ($env:Path -notlike "*$CargoBin*")) {
    $env:Path = "$CargoBin;$env:Path"
}

$RepoRoot = Resolve-Path $TaiChuRepo
$WorkspaceRoot = Join-Path $RunDir "taichu-cargo-workspace"
New-Item -ItemType Directory -Path $WorkspaceRoot -Force | Out-Null

$TargetRoot = $env:TAICHU_LANGFUSE_CARGO_TARGET_ROOT
if ([string]::IsNullOrWhiteSpace($TargetRoot)) {
    $TargetRoot = Join-Path ([System.IO.Path]::GetTempPath()) "taichu-langfuse-eval-cargo-target"
}
$SafeTargetName = ($CargoArgs -replace '[^A-Za-z0-9_.-]', '-').Trim('-')
if ([string]::IsNullOrWhiteSpace($SafeTargetName)) {
    $SafeTargetName = "cargo"
}
$TargetDir = Join-Path $TargetRoot $SafeTargetName
New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null

$SourceManifest = Join-Path $RepoRoot "Cargo.cloud.toml"
if (-not (Test-Path $SourceManifest)) {
    throw "Cargo.cloud.toml not found in $RepoRoot"
}
Copy-Item -Path $SourceManifest -Destination (Join-Path $WorkspaceRoot "Cargo.toml") -Force

$SourceLock = Join-Path $RepoRoot "Cargo.cloud.lock"
if (Test-Path $SourceLock) {
    Copy-Item -Path $SourceLock -Destination (Join-Path $WorkspaceRoot "Cargo.lock") -Force
}

$CargoConfigDir = Join-Path $WorkspaceRoot ".cargo"
New-Item -ItemType Directory -Path $CargoConfigDir -Force | Out-Null
$Proxy = $env:HTTPS_PROXY
if ([string]::IsNullOrWhiteSpace($Proxy)) {
    $Proxy = $env:HTTP_PROXY
}
$ProxyLine = ""
if (-not [string]::IsNullOrWhiteSpace($Proxy)) {
    $ProxyLine = "proxy = `"$Proxy`""
}
@"
[source.crates-io]
replace-with = "rsproxy"

[source.rsproxy]
registry = "sparse+https://rsproxy.cn/index/"

[net]
retry = 10

[http]
multiplexing = false
timeout = 120
$ProxyLine
"@ | Set-Content -Path (Join-Path $CargoConfigDir "config.toml") -Encoding UTF8

$TopLevelDirs = @("apps", "cloud-collab", "core", "libs", "ops", "plugins", "services")
foreach ($name in $TopLevelDirs) {
    $source = Join-Path $RepoRoot $name
    $destination = Join-Path $WorkspaceRoot $name
    if ((Test-Path $source) -and -not (Test-Path $destination)) {
        Copy-Item -Path $source -Destination $destination -Recurse -Force
    }
}

Write-Host "workspace=$WorkspaceRoot"
Write-Host "target_dir=$TargetDir"
Write-Host "cargo_args=$CargoArgs"

Push-Location $WorkspaceRoot
try {
    $VsDevCmd = Join-Path ${env:ProgramFiles(x86)} "Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat"
    $WindowsSdkVersion = "10.0.26100.0"
    $WindowsSdkRoot = Join-Path ${env:ProgramFiles(x86)} "Windows Kits\10"
    $SdkUmLib = Join-Path $WindowsSdkRoot "Lib\$WindowsSdkVersion\um\x64"
    $SdkUcrtLib = Join-Path $WindowsSdkRoot "Lib\$WindowsSdkVersion\ucrt\x64"
    $SdkUmInclude = Join-Path $WindowsSdkRoot "Include\$WindowsSdkVersion\um"
    $SdkSharedInclude = Join-Path $WindowsSdkRoot "Include\$WindowsSdkVersion\shared"
    $SdkUcrtInclude = Join-Path $WindowsSdkRoot "Include\$WindowsSdkVersion\ucrt"
    $SdkWinrtInclude = Join-Path $WindowsSdkRoot "Include\$WindowsSdkVersion\winrt"

    if (Test-Path $VsDevCmd) {
        $cmdFile = Join-Path $RunDir "run-taichu-cargo.cmd"
        $cmdLines = @(
            "@echo off",
            "call `"$VsDevCmd`" -winsdk=$WindowsSdkVersion >nul"
        )
        if ((Test-Path $SdkUmLib) -and (Test-Path $SdkUcrtLib)) {
            $cmdLines += "set `"LIB=$SdkUmLib;$SdkUcrtLib;%LIB%`""
        }
        if ((Test-Path $SdkUmInclude) -and (Test-Path $SdkSharedInclude) -and (Test-Path $SdkUcrtInclude)) {
            $cmdLines += "set `"INCLUDE=$SdkUmInclude;$SdkSharedInclude;$SdkUcrtInclude;$SdkWinrtInclude;%INCLUDE%`""
        }
        $cmdLines += "set `"CARGO_TARGET_DIR=$TargetDir`""
        $cmdLines += "set `"CARGO_BUILD_JOBS=1`""
        $cmdLines += "set `"CARGO_INCREMENTAL=0`""
        $cmdLines += "cargo $CargoArgs"
        $cmdLines += "exit /b %ERRORLEVEL%"
        $cmdLines | Set-Content -Path $cmdFile -Encoding ASCII
        $process = Start-Process -FilePath "cmd.exe" -ArgumentList @("/d", "/c", "`"$cmdFile`"") -NoNewWindow -Wait -PassThru
        exit $process.ExitCode
    }

    $env:CARGO_TARGET_DIR = $TargetDir
    $env:CARGO_BUILD_JOBS = "1"
    $env:CARGO_INCREMENTAL = "0"
    cmd.exe /d /c "cargo $CargoArgs"
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
