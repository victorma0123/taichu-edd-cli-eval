param(
    [string[]]$Layer = @("L0", "L1", "L2", "L3", "L4", "L5", "L6", "L7"),
    [switch]$DryRun,
    [switch]$IncludeDisabled,
    [switch]$FailFast,
    [switch]$RequireLangfuse
)

$ErrorActionPreference = "Stop"

$ProjectRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
$LayerDatasets = @{
    "L0" = "datasets\L0_eval_platform_cases.jsonl"
    "L1" = "datasets\L1_source_entry_cases.jsonl"
    "L2" = "datasets\L2_cli_sdk_cases.jsonl"
    "L3" = "datasets\L3_taichu_service_cases.jsonl"
    "L4" = "datasets\L4_system_test_debug_cases.jsonl"
    "L5" = "datasets\L5_cloud_collab_cases.jsonl"
    "L6" = "datasets\L6_harmony_device_cases.jsonl"
    "L7" = "datasets\L7_taichu_native_testsets.jsonl"
}

$datasets = @()
foreach ($item in $Layer) {
    $key = $item.ToUpperInvariant()
    if (-not $LayerDatasets.ContainsKey($key)) {
        throw "Unsupported layer '$item'. Supported layers: $($LayerDatasets.Keys -join ', ')"
    }
    $datasets += $LayerDatasets[$key]
}

Push-Location $ProjectRoot
try {
    $failed = @()
    foreach ($dataset in $datasets) {
        $runnerParams = @{
            Dataset = @($dataset)
        }
        if ($DryRun) {
            $runnerParams["DryRun"] = $true
        }
        if ($IncludeDisabled) {
            $runnerParams["IncludeDisabled"] = $true
        }
        if ($FailFast) {
            $runnerParams["FailFast"] = $true
        }
        if (-not $RequireLangfuse) {
            $runnerParams["SkipLangfuseCheck"] = $true
        }

        & (Join-Path $PSScriptRoot "run-taichu-eval.ps1") @runnerParams
        if ($LASTEXITCODE -ne 0) {
            $failed += "$dataset (exit code $LASTEXITCODE)"
            if ($FailFast) {
                throw "Layer dataset failed: $dataset (exit code $LASTEXITCODE)"
            }
        }
    }

    if ($failed.Count -gt 0) {
        Write-Warning "One or more layer datasets failed:"
        foreach ($item in $failed) {
            Write-Warning "  $item"
        }
        exit 1
    }
    exit 0
} finally {
    Pop-Location
}
