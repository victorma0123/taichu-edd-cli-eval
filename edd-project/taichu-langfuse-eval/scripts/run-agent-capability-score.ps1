param(
    [ValidateSet("all", "taichu", "openclaw", "hermes", "opensquilla")]
    [string]$Subject = "all",
    [string[]]$CaseId = @(),
    [string[]]$PromptId = @(),
    [string]$ProjectRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")),
    [string]$SkillsRoot = "D:\code\frames\TaiChu\skills\system",
    [string]$Dataset = "datasets\agent_capability_cases.jsonl",
    [string]$Prompts = "datasets\shared_agent_prompts.jsonl",
    [string]$Results = "outputs\eval-results.jsonl",
    [string]$Report = "outputs\agent-capability-report.md",
    [string]$ScoreCsv = "outputs\langfuse-scores.csv",
    [string]$ScoringConfig = "",
    [string]$LangfuseReportScript = "D:\code\edd-project\Convert-LangfuseScoresReport.ps1",
    [int]$MaxScenariosPerSkill = 0,
    [string]$TaiChuServiceToken = $env:TAICHU_SERVICE_TOKEN,
    [string]$TaiChuASystemToken = $env:TAICHU_A_SYSTEM_TOKEN,
    [string]$TaiChuUsername = $env:TAICHU_WEB_USERNAME,
    [string]$TaiChuPassword = $env:TAICHU_WEB_PASSWORD,
    [string]$TaiChuOauthBase = $env:TAICHU_WEB_OAUTH_BASE,
    [string]$TaiChuGatewayBase = $env:TAICHU_WEB_GATEWAY_BASE,
    [ValidateSet("cloud", "simulated_phone", "real_device")]
    [string]$TaiChuDeviceProfile = $(if ([string]::IsNullOrWhiteSpace($env:TAICHU_EVAL_DEVICE_PROFILE)) { "cloud" } else { $env:TAICHU_EVAL_DEVICE_PROFILE }),
    [switch]$LlmJudge,
    [string]$LlmJudgeConfig = $env:TAICHU_CONFIG,
    [string[]]$LlmJudgeSubject = @(),
    [int]$LlmJudgeTimeoutSeconds = 15,
    [int]$LlmJudgeLimit = 0,
    [switch]$SkipGenerate,
    [switch]$DryRun,
    [switch]$FailOnCaseFailure,
    [switch]$NoReport,
    [switch]$NoScoreCsv,
    [switch]$NoLangfuseChart
)

$ErrorActionPreference = "Stop"

Set-Location -Path $ProjectRoot

$python = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $python)) {
    throw "Python venv not found: $python"
}

$env:PYTHONPATH = "src"
$env:EVAL_LANGFUSE_TRANSPORT = if ([string]::IsNullOrWhiteSpace($env:EVAL_LANGFUSE_TRANSPORT)) { "api" } else { $env:EVAL_LANGFUSE_TRANSPORT }
$env:AGENT_EVAL_HERMES_PROVIDER = if ([string]::IsNullOrWhiteSpace($env:AGENT_EVAL_HERMES_PROVIDER)) { "custom" } else { $env:AGENT_EVAL_HERMES_PROVIDER }
$env:AGENT_EVAL_MAX_TURNS = if ([string]::IsNullOrWhiteSpace($env:AGENT_EVAL_MAX_TURNS)) { "3" } else { $env:AGENT_EVAL_MAX_TURNS }
$env:AGENT_EVAL_HERMES_TIMEOUT_SECONDS = if ([string]::IsNullOrWhiteSpace($env:AGENT_EVAL_HERMES_TIMEOUT_SECONDS)) { "90" } else { $env:AGENT_EVAL_HERMES_TIMEOUT_SECONDS }
if (-not [string]::IsNullOrWhiteSpace($TaiChuServiceToken)) {
    $env:TAICHU_SERVICE_TOKEN = $TaiChuServiceToken
}
if (-not [string]::IsNullOrWhiteSpace($TaiChuASystemToken)) {
    $env:TAICHU_A_SYSTEM_TOKEN = $TaiChuASystemToken
}
if (-not [string]::IsNullOrWhiteSpace($TaiChuUsername)) {
    $env:TAICHU_WEB_USERNAME = $TaiChuUsername
}
if (-not [string]::IsNullOrWhiteSpace($TaiChuPassword)) {
    $env:TAICHU_WEB_PASSWORD = $TaiChuPassword
}
if (-not [string]::IsNullOrWhiteSpace($TaiChuOauthBase)) {
    $env:TAICHU_WEB_OAUTH_BASE = $TaiChuOauthBase
}
if (-not [string]::IsNullOrWhiteSpace($TaiChuGatewayBase)) {
    $env:TAICHU_WEB_GATEWAY_BASE = $TaiChuGatewayBase
}
if (-not [string]::IsNullOrWhiteSpace($TaiChuDeviceProfile)) {
    $env:TAICHU_EVAL_DEVICE_PROFILE = $TaiChuDeviceProfile
}

if (-not $SkipGenerate) {
    $expandedPromptIds = @()
    foreach ($promptIdValue in $PromptId) {
        foreach ($id in ($promptIdValue -split ",")) {
            if (-not [string]::IsNullOrWhiteSpace($id)) {
                $expandedPromptIds += $id.Trim()
            }
        }
    }

    $generateArgs = @(
        "scripts\generate-skill-agent-prompts.py",
        "--skills-root", $SkillsRoot,
        "--output", $Prompts
    )
    if ($MaxScenariosPerSkill -gt 0) {
        $generateArgs += @("--max-scenarios-per-skill", "$MaxScenariosPerSkill")
    }
    & $python @generateArgs
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    $datasetArgs = @(
        "scripts\generate-agent-capability-dataset.py",
        "--prompts", $Prompts,
        "--output", $Dataset,
        "--taichu-device-profile", $TaiChuDeviceProfile
    )
    foreach ($id in $expandedPromptIds) {
        if (-not [string]::IsNullOrWhiteSpace($id)) {
            $datasetArgs += @("--prompt-id", $id)
        }
    }
    & $python @datasetArgs
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}

$caseArgs = @()
$expandedCaseIds = @()
foreach ($caseIdValue in $CaseId) {
    foreach ($id in ($caseIdValue -split ",")) {
        if (-not [string]::IsNullOrWhiteSpace($id)) {
            $expandedCaseIds += $id.Trim()
        }
    }
}
foreach ($id in $expandedCaseIds) {
    if (-not [string]::IsNullOrWhiteSpace($id)) {
        $caseArgs += @("--case-id", $id)
    }
}

if ($Subject -ne "all" -and $expandedCaseIds.Count -eq 0) {
    $caseIdsFromDataset = Get-Content -Path $Dataset | ForEach-Object {
        $case = $_ | ConvertFrom-Json
        if ($case.metadata.subject -eq $Subject) { $case.id }
    }
    foreach ($id in $caseIdsFromDataset) {
        $caseArgs += @("--case-id", $id)
    }
}

$runArgs = @(
    "-m", "taichu_langfuse_eval.cli",
    "run",
    "--dataset", $Dataset
)
$runArgs += $caseArgs
if ($DryRun) {
    $runArgs += "--dry-run"
}

& $python @runArgs
$runExit = $LASTEXITCODE
$caseRunExit = $runExit
if ($runExit -ne 0 -and -not $FailOnCaseFailure) {
    Write-Warning "Agent capability run finished with failing cases or partial failures (exit=$runExit). Continuing report generation; use -FailOnCaseFailure for CI gating."
    $runExit = 0
}

if (-not $NoReport) {
    & $python -m taichu_langfuse_eval.agent_report --results $Results --output $Report --dataset $Dataset
    if ($LASTEXITCODE -ne 0 -and $runExit -eq 0) {
        $runExit = $LASTEXITCODE
    }
    Write-Output "Report: $(Join-Path $ProjectRoot $Report)"
}

if (-not $NoScoreCsv) {
    $csvArgs = @(
        "-m", "taichu_langfuse_eval.langfuse_csv_export",
        "--results", $Results,
        "--output", $ScoreCsv,
        "--dataset", $Dataset
    )
    if (-not [string]::IsNullOrWhiteSpace($ScoringConfig)) {
        $csvArgs += @("--scoring-config", $ScoringConfig)
    }
    if ($LlmJudge) {
        $csvArgs += "--llm-judge"
        if (-not [string]::IsNullOrWhiteSpace($LlmJudgeConfig)) {
            $csvArgs += @("--llm-judge-config", $LlmJudgeConfig)
        }
        $csvArgs += @("--llm-judge-timeout-seconds", "$LlmJudgeTimeoutSeconds")
        $expandedJudgeSubjects = @()
        foreach ($judgeSubjectValue in $LlmJudgeSubject) {
            foreach ($judgeSubject in ($judgeSubjectValue -split ",")) {
                if (-not [string]::IsNullOrWhiteSpace($judgeSubject)) {
                    $expandedJudgeSubjects += $judgeSubject.Trim()
                }
            }
        }
        foreach ($judgeSubject in $expandedJudgeSubjects) {
            if (-not [string]::IsNullOrWhiteSpace($judgeSubject)) {
                $csvArgs += @("--llm-judge-subject", $judgeSubject)
            }
        }
        if ($LlmJudgeLimit -gt 0) {
            $csvArgs += @("--llm-judge-limit", "$LlmJudgeLimit")
        }
    }
    & $python @csvArgs
    if ($LASTEXITCODE -ne 0 -and $runExit -eq 0) {
        $runExit = $LASTEXITCODE
    } else {
        $scoreCsvPath = if ([IO.Path]::IsPathRooted($ScoreCsv)) { $ScoreCsv } else { Join-Path $ProjectRoot $ScoreCsv }
        Write-Output "Langfuse CSV: $scoreCsvPath"

        if (-not $NoLangfuseChart) {
            if (-not (Test-Path -LiteralPath $LangfuseReportScript)) {
                Write-Warning "Langfuse report script not found: $LangfuseReportScript"
                if ($runExit -eq 0) { $runExit = 1 }
            } else {
                & $LangfuseReportScript -InputPath $scoreCsvPath -OutputDirectory (Split-Path -Parent $scoreCsvPath)
                if ($LASTEXITCODE -ne 0 -and $runExit -eq 0) {
                    $runExit = $LASTEXITCODE
                }
            }
        }
    }
}

exit $runExit
