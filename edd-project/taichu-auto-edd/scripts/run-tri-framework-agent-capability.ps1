param(
    [string]$RunId = "",
    [string]$AutoEddRoot = "D:\code\edd-project\taichu-auto-edd",
    [string]$LangfuseProject = "D:\code\edd-project\taichu-langfuse-eval",
    [string]$ServiceRunDir = "D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622",
    [string]$ConfigDir = "",
    [string]$OutputRoot = "D:\code\test_result",
    [string]$SkillsRoot = "D:\code\frames\TaiChu\skills\system",
    [string]$Dataset = "datasets\agent_capability_cases.jsonl",
    [string]$Prompts = "datasets\shared_agent_prompts.jsonl",
    [string]$ScoringConfig = "",
    [ValidateSet("cloud", "simulated_phone", "real_device")]
    [string]$TaiChuDeviceProfile = "simulated_phone",
    [string]$ModelTag = "qwen37",
    [string]$RunMode = "full",
    [string[]]$PromptId = @(),
    [switch]$LlmJudge,
    [string[]]$LlmJudgeSubject = @("taichu", "openclaw", "hermes"),
    [int]$LlmJudgeTimeoutSeconds = 15,
    [int]$LlmJudgeLimit = 0,
    [switch]$FailOnSubjectFailure,
    [switch]$NoParallel
)

$ErrorActionPreference = "Stop"

function ConvertTo-RunIdSlug {
    param(
        [string]$Value,
        [string]$Fallback
    )
    $text = if ([string]::IsNullOrWhiteSpace($Value)) { $Fallback } else { $Value.Trim().ToLowerInvariant() }
    $text = $text -replace "qwen3\.7", "qwen37"
    $text = $text -replace "qwen3\.5", "qwen35"
    $text = $text -replace "simulated_phone", "simphone"
    $text = $text -replace "real_device", "realdevice"
    $text = $text -replace "[^a-z0-9]+", "-"
    $text = $text.Trim("-")
    if ([string]::IsNullOrWhiteSpace($text)) { return $Fallback }
    return $text
}

function New-StandardRunId {
    param(
        [string]$Scope,
        [string]$Suite,
        [string]$Profile,
        [string]$Model,
        [string]$Mode
    )
    $timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
    $scopeSlug = ConvertTo-RunIdSlug -Value $Scope -Fallback "run"
    $suiteSlug = ConvertTo-RunIdSlug -Value $Suite -Fallback "agent-capability"
    $profileSlug = ConvertTo-RunIdSlug -Value $Profile -Fallback "profile"
    $modelSlug = ConvertTo-RunIdSlug -Value $Model -Fallback "model"
    $modeSlug = ConvertTo-RunIdSlug -Value $Mode -Fallback "full"
    return "$timestamp`__$scopeSlug`__$suiteSlug`__$profileSlug`__$modelSlug`__$modeSlug"
}

if ([string]::IsNullOrWhiteSpace($RunId)) {
    $RunId = New-StandardRunId -Scope "tri" -Suite "agent-capability" -Profile $TaiChuDeviceProfile -Model $ModelTag -Mode $RunMode
}
if ([string]::IsNullOrWhiteSpace($ConfigDir)) {
    $ConfigDir = Join-Path $ServiceRunDir "service-config-win"
}

$OutputDir = Join-Path $OutputRoot $RunId
$MergedDir = Join-Path $OutputDir "merged"
$SubjectRoot = Join-Path $OutputDir "subjects"
$MergedOutputs = Join-Path $MergedDir "outputs"
$MergedCaseRuns = Join-Path $MergedDir "case-runs"
New-Item -ItemType Directory -Path $MergedOutputs -Force | Out-Null
New-Item -ItemType Directory -Path $MergedCaseRuns -Force | Out-Null
New-Item -ItemType Directory -Path $SubjectRoot -Force | Out-Null

$python = Join-Path $LangfuseProject ".venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python)) {
    throw "Python venv not found: $python"
}
$scoreScript = Join-Path $LangfuseProject "scripts\run-agent-capability-score.ps1"
$wrapperScript = Join-Path $AutoEddRoot "scripts\run-langfuse-live-with-taichu-service.ps1"
$converter = "D:\code\edd-project\Convert-LangfuseScoresReport.ps1"

function ConvertTo-Base64Url {
    param([byte[]]$Bytes)
    [Convert]::ToBase64String($Bytes).TrimEnd("=").Replace("+", "-").Replace("/", "_")
}

function New-Hs256Jwt {
    param(
        [string]$UserId,
        [string]$Secret
    )
    $now = [DateTimeOffset]::UtcNow.ToUnixTimeSeconds()
    $header = [ordered]@{ alg = "HS256"; typ = "JWT" } | ConvertTo-Json -Compress
    $claims = [ordered]@{
        sub = $UserId
        iat = $now
        exp = $now + 86400
        deviceId = "eval-device"
        appName = "taichu-eval"
        hwUid = "hwuid-$UserId"
    } | ConvertTo-Json -Compress
    $headerPart = ConvertTo-Base64Url ([Text.Encoding]::UTF8.GetBytes($header))
    $claimsPart = ConvertTo-Base64Url ([Text.Encoding]::UTF8.GetBytes($claims))
    $toSign = "$headerPart.$claimsPart"
    $hmac = [System.Security.Cryptography.HMACSHA256]::new([Text.Encoding]::UTF8.GetBytes($Secret))
    $signature = ConvertTo-Base64Url ($hmac.ComputeHash([Text.Encoding]::ASCII.GetBytes($toSign)))
    "$toSign.$signature"
}

function Get-SecretValue {
    param(
        [string]$SecretPath,
        [string]$Name,
        [bool]$Required = $true
    )
    if (-not (Test-Path -LiteralPath $SecretPath)) {
        throw "TaiChu secret file not found: $SecretPath"
    }
    $text = Get-Content -LiteralPath $SecretPath -Raw -Encoding UTF8
    $match = [regex]::Match($text, "(?m)^\s*$([regex]::Escape($Name))\s*:\s*[""']?([^""'\r\n#]*)")
    if (-not $match.Success) {
        if ($Required) { throw "$Name not found in $SecretPath" }
        return ""
    }
    $match.Groups[1].Value.Trim()
}

function Invoke-ScoreSubject {
    param(
        [string]$Subject,
        [string]$EvalJwt,
        [string]$ASystemToken
    )

    $subjectDir = Join-Path $SubjectRoot $Subject
    $subjectOutputs = Join-Path $subjectDir "outputs"
    $subjectCaseRuns = Join-Path $subjectDir "case-runs"
    New-Item -ItemType Directory -Path $subjectOutputs -Force | Out-Null
    New-Item -ItemType Directory -Path $subjectCaseRuns -Force | Out-Null

    $oldOutputDir = $env:EVAL_OUTPUT_DIR
    $oldRunRoot = $env:EVAL_RUN_ROOT
    $oldTransport = $env:EVAL_LANGFUSE_TRANSPORT
    $oldDeviceProfile = $env:TAICHU_EVAL_DEVICE_PROFILE
    $oldToken = $env:TAICHU_SERVICE_TOKEN
    $oldASystemToken = $env:TAICHU_A_SYSTEM_TOKEN
    $oldBaseUrl = $env:TAICHU_SERVICE_BASE_URL
    $oldConfig = $env:TAICHU_CONFIG
    $oldAutoLogin = $env:TAICHU_AUTO_LOGIN
    try {
        $env:EVAL_OUTPUT_DIR = $subjectOutputs
        $env:EVAL_RUN_ROOT = $subjectCaseRuns
        if ([string]::IsNullOrWhiteSpace($env:EVAL_LANGFUSE_TRANSPORT)) {
            $env:EVAL_LANGFUSE_TRANSPORT = "local"
        }
        $env:TAICHU_EVAL_DEVICE_PROFILE = $TaiChuDeviceProfile
        $env:TAICHU_SERVICE_TOKEN = $EvalJwt
        $env:TAICHU_A_SYSTEM_TOKEN = $ASystemToken
        $env:TAICHU_SERVICE_BASE_URL = "http://127.0.0.1:3000/v1/agent"
        $env:TAICHU_CONFIG = Join-Path $ConfigDir ".taichu.json"
        $env:TAICHU_AUTO_LOGIN = "0"

        $scoreArgs = @(
            "-NoProfile",
            "-ExecutionPolicy", "Bypass",
            "-File", $scoreScript,
            "-Subject", $Subject,
            "-ProjectRoot", $LangfuseProject,
            "-SkillsRoot", $SkillsRoot,
            "-Dataset", $Dataset,
            "-Prompts", $Prompts,
            "-Results", (Join-Path $subjectOutputs "eval-results.jsonl"),
            "-Report", (Join-Path $subjectDir "agent-capability-report.md"),
            "-ScoreCsv", (Join-Path $subjectDir "langfuse-scores.csv"),
            "-TaiChuDeviceProfile", $TaiChuDeviceProfile,
            "-SkipGenerate",
            "-DryRun",
            "-NoLangfuseChart"
        )

        powershell @scoreArgs
        return $LASTEXITCODE
    } finally {
        $env:EVAL_OUTPUT_DIR = $oldOutputDir
        $env:EVAL_RUN_ROOT = $oldRunRoot
        $env:EVAL_LANGFUSE_TRANSPORT = $oldTransport
        $env:TAICHU_EVAL_DEVICE_PROFILE = $oldDeviceProfile
        $env:TAICHU_SERVICE_TOKEN = $oldToken
        $env:TAICHU_A_SYSTEM_TOKEN = $oldASystemToken
        $env:TAICHU_SERVICE_BASE_URL = $oldBaseUrl
        $env:TAICHU_CONFIG = $oldConfig
        $env:TAICHU_AUTO_LOGIN = $oldAutoLogin
    }
}

Write-Output "Preparing TaiChu service and shared dataset: $OutputDir"
$readyArgs = @(
    "-NoProfile",
    "-ExecutionPolicy", "Bypass",
    "-File", $wrapperScript,
    "-RunId", $RunId,
    "-Subject", "taichu",
    "-TaiChuDeviceProfile", $TaiChuDeviceProfile,
    "-SkipScore",
    "-SkillsRoot", $SkillsRoot,
    "-OutputRoot", $OutputRoot
)
powershell @readyArgs
if ($LASTEXITCODE -ne 0) {
    throw "TaiChu readiness failed. Output directory: $OutputDir"
}
$secretPath = Join-Path $ConfigDir "secret.yaml"
$evalJwt = New-Hs256Jwt -UserId "eval-user" -Secret (Get-SecretValue -SecretPath $secretPath -Name "jwt_secret")
$aSystemToken = Get-SecretValue -SecretPath $secretPath -Name "a_system_token"

$generateArgs = @(
    "scripts\generate-skill-agent-prompts.py",
    "--skills-root", $SkillsRoot,
    "--output", $Prompts
)
Push-Location $LangfuseProject
try {
    & $python @generateArgs
    if ($LASTEXITCODE -ne 0) {
        throw "Prompt generation failed."
    }
} finally {
    Pop-Location
}

$datasetArgs = @(
    "scripts\generate-agent-capability-dataset.py",
    "--prompts", $Prompts,
    "--output", $Dataset,
    "--taichu-device-profile", $TaiChuDeviceProfile
)
foreach ($promptIdValue in $PromptId) {
    foreach ($id in ($promptIdValue -split ",")) {
        if (-not [string]::IsNullOrWhiteSpace($id)) {
            $datasetArgs += @("--prompt-id", $id.Trim())
        }
    }
}
Push-Location $LangfuseProject
try {
    & $python @datasetArgs
    if ($LASTEXITCODE -ne 0) {
        throw "Dataset generation failed."
    }
} finally {
    Pop-Location
}

$subjects = @("taichu", "openclaw", "hermes")
$subjectStatus = @{}
if ($NoParallel) {
    foreach ($subject in $subjects) {
        Write-Output "Running subject: $subject"
        $subjectStatus[$subject] = Invoke-ScoreSubject -Subject $subject -EvalJwt $evalJwt -ASystemToken $aSystemToken
    }
} else {
    $jobs = @()
    $jobScript = {
        param(
            [string]$Subject,
            [string]$SubjectRoot,
            [string]$LangfuseProject,
            [string]$SkillsRoot,
            [string]$Dataset,
            [string]$Prompts,
            [string]$TaiChuDeviceProfile,
            [string]$ScoreScript,
            [string]$ConfigDir,
            [string]$EvalJwt,
            [string]$ASystemToken
        )
        $ErrorActionPreference = "Stop"
        $subjectDir = Join-Path $SubjectRoot $Subject
        $subjectOutputs = Join-Path $subjectDir "outputs"
        $subjectCaseRuns = Join-Path $subjectDir "case-runs"
        New-Item -ItemType Directory -Path $subjectOutputs -Force | Out-Null
        New-Item -ItemType Directory -Path $subjectCaseRuns -Force | Out-Null
        $stdoutLog = Join-Path $subjectDir "runner.stdout.log"
        $stderrLog = Join-Path $subjectDir "runner.stderr.log"
        $env:EVAL_OUTPUT_DIR = $subjectOutputs
        $env:EVAL_RUN_ROOT = $subjectCaseRuns
        $env:EVAL_LANGFUSE_TRANSPORT = if ([string]::IsNullOrWhiteSpace($env:EVAL_LANGFUSE_TRANSPORT)) { "local" } else { $env:EVAL_LANGFUSE_TRANSPORT }
        $env:TAICHU_EVAL_DEVICE_PROFILE = $TaiChuDeviceProfile
        $env:TAICHU_SERVICE_TOKEN = $EvalJwt
        $env:TAICHU_A_SYSTEM_TOKEN = $ASystemToken
        $env:TAICHU_SERVICE_BASE_URL = "http://127.0.0.1:3000/v1/agent"
        $env:TAICHU_CONFIG = Join-Path $ConfigDir ".taichu.json"
        $env:TAICHU_AUTO_LOGIN = "0"
        $env:LANGFUSE_PUBLIC_KEY = ""
        $env:LANGFUSE_SECRET_KEY = ""
        & powershell -NoProfile -ExecutionPolicy Bypass -File $ScoreScript `
            -Subject $Subject `
            -ProjectRoot $LangfuseProject `
            -SkillsRoot $SkillsRoot `
            -Dataset $Dataset `
            -Prompts $Prompts `
            -Results (Join-Path $subjectOutputs "eval-results.jsonl") `
            -Report (Join-Path $subjectDir "agent-capability-report.md") `
            -ScoreCsv (Join-Path $subjectDir "langfuse-scores.csv") `
            -TaiChuDeviceProfile $TaiChuDeviceProfile `
            -SkipGenerate `
            -DryRun `
            -NoLangfuseChart > $stdoutLog 2> $stderrLog
        $exitCode = $LASTEXITCODE
        [pscustomobject]@{
            Subject = $Subject
            ExitCode = $exitCode
            StdoutLog = $stdoutLog
            StderrLog = $stderrLog
        }
    }
    foreach ($subject in $subjects) {
        $jobs += Start-Job -Name "agent-capability-$subject" -ScriptBlock $jobScript -ArgumentList @(
            $subject,
            $SubjectRoot,
            $LangfuseProject,
            $SkillsRoot,
            $Dataset,
            $Prompts,
            $TaiChuDeviceProfile,
            $scoreScript,
            $ConfigDir,
            $evalJwt,
            $aSystemToken
        )
    }
    foreach ($job in $jobs) {
        $jobOutput = @(Receive-Job -Job $job -Wait -ErrorAction Continue 2>&1)
        $subject = $job.Name -replace "^agent-capability-", ""
        $statusRecord = @($jobOutput | Where-Object { $_ -is [pscustomobject] -and $_.PSObject.Properties.Name -contains "ExitCode" } | Select-Object -Last 1)
        if ($statusRecord.Count -gt 0) {
            $subjectStatus[$subject] = [int]$statusRecord[0].ExitCode
            Write-Output ("Subject {0} finished with exit={1}; stdout={2}; stderr={3}" -f $subject, $subjectStatus[$subject], $statusRecord[0].StdoutLog, $statusRecord[0].StderrLog)
        } else {
            $subjectStatus[$subject] = if ($job.State -eq "Completed") { 0 } else { 1 }
            Write-Warning "Subject $subject did not return a structured status record; job state=$($job.State)."
        }
        Remove-Job -Job $job
    }
}

$mergedResults = Join-Path $MergedOutputs "eval-results.jsonl"
if (Test-Path -LiteralPath $mergedResults) {
    Remove-Item -LiteralPath $mergedResults -Force
}
$utf8NoBom = [Text.UTF8Encoding]::new($false)
[IO.File]::WriteAllText($mergedResults, "", $utf8NoBom)
foreach ($subject in $subjects) {
    $subjectResults = Join-Path $SubjectRoot "$subject\outputs\eval-results.jsonl"
    if (Test-Path -LiteralPath $subjectResults) {
        $reader = [IO.StreamReader]::new($subjectResults, [Text.Encoding]::UTF8, $true)
        try {
            while (-not $reader.EndOfStream) {
                $line = $reader.ReadLine()
                if (-not [string]::IsNullOrWhiteSpace($line)) {
                    [IO.File]::AppendAllText($mergedResults, $line.TrimStart([char]0xFEFF) + "`n", $utf8NoBom)
                }
            }
        } finally {
            $reader.Close()
        }
    } else {
        Write-Warning "Subject results missing: $subjectResults"
        $subjectStatus[$subject] = 1
    }
    $subjectCaseRuns = Join-Path $SubjectRoot "$subject\case-runs"
    if (Test-Path -LiteralPath $subjectCaseRuns) {
        Get-ChildItem -LiteralPath $subjectCaseRuns -Directory | ForEach-Object {
            $target = Join-Path $MergedCaseRuns $_.Name
            if (Test-Path -LiteralPath $target) {
                Remove-Item -LiteralPath $target -Recurse -Force
            }
            Copy-Item -LiteralPath $_.FullName -Destination $target -Recurse
        }
    }
}

if (-not (Test-Path -LiteralPath $mergedResults)) {
    throw "No merged eval results were produced."
}

$manifestPath = Join-Path $MergedDir "manifest.json"
$manifest = [ordered]@{
    run_id_schema_version = 1
    run_id = $RunId
    scope = "tri"
    suite = "agent-capability"
    profile = (ConvertTo-RunIdSlug -Value $TaiChuDeviceProfile -Fallback "profile")
    model = (ConvertTo-RunIdSlug -Value $ModelTag -Fallback "model")
    mode = (ConvertTo-RunIdSlug -Value $RunMode -Fallback "full")
    generated_at = (Get-Date).ToString("o")
    run_dir = $OutputDir
    merged_dir = $MergedDir
    device_profile = $TaiChuDeviceProfile
    skills_root = $SkillsRoot
    dataset = (Join-Path $LangfuseProject $Dataset)
    prompts = (Join-Path $LangfuseProject $Prompts)
    subjects = $subjectStatus
    results = $mergedResults
    markdown_report = (Join-Path $MergedDir "agent-capability-report.md")
    csv = (Join-Path $MergedDir "langfuse-scores.csv")
    html_report = (Join-Path $MergedDir "langfuse-scores.report.html")
    sample_validity_audit_json = (Join-Path $MergedDir "sample-validity-audit.json")
    sample_validity_audit_md = (Join-Path $MergedDir "sample-validity-audit.md")
    readiness = (Join-Path $OutputDir "taichu-service-ready.json")
}
$manifest | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $manifestPath -Encoding UTF8

Push-Location $LangfuseProject
try {
    $env:PYTHONPATH = "src"
    & $python -m taichu_langfuse_eval.agent_report `
        --results $mergedResults `
        --output (Join-Path $MergedDir "agent-capability-report.md") `
        --dataset $Dataset
    if ($LASTEXITCODE -ne 0) {
        throw "Merged markdown report generation failed."
    }
    $csvArgs = @(
        "-m", "taichu_langfuse_eval.langfuse_csv_export",
        "--results", $mergedResults,
        "--output", (Join-Path $MergedDir "langfuse-scores.csv"),
        "--dataset", $Dataset
    )
    if (-not [string]::IsNullOrWhiteSpace($ScoringConfig)) {
        $csvArgs += @("--scoring-config", $ScoringConfig)
    }
    if ($LlmJudge) {
        $csvArgs += "--llm-judge"
        $csvArgs += @("--llm-judge-config", (Join-Path $ConfigDir ".taichu.json"))
        $csvArgs += @("--llm-judge-timeout-seconds", "$LlmJudgeTimeoutSeconds")
        $judgeSubjects = @($LlmJudgeSubject | Where-Object { -not [string]::IsNullOrWhiteSpace($_) })
        foreach ($judgeSubject in $judgeSubjects) {
            $csvArgs += @("--llm-judge-subject", $judgeSubject)
        }
        if ($LlmJudgeLimit -gt 0) {
            $csvArgs += @("--llm-judge-limit", "$LlmJudgeLimit")
        }
    }
    & $python @csvArgs
    if ($LASTEXITCODE -ne 0) {
        throw "Merged score CSV generation failed."
    }
} finally {
    Pop-Location
}

if (-not (Test-Path -LiteralPath $converter)) {
    throw "Langfuse report converter not found: $converter"
}
& $converter `
    -InputPath (Join-Path $MergedDir "langfuse-scores.csv") `
    -OutputDirectory $MergedDir `
    -ManifestPath $manifestPath `
    -PreflightPath (Join-Path $OutputDir "taichu-service-ready.json")
if ($LASTEXITCODE -ne 0) {
    throw "HTML report generation failed."
}

$detailsPath = Join-Path $MergedDir "langfuse-scores.details.json"
$validityAuditJson = Join-Path $MergedDir "sample-validity-audit.json"
$validityAuditMd = Join-Path $MergedDir "sample-validity-audit.md"
if (Test-Path -LiteralPath $detailsPath) {
    Push-Location $LangfuseProject
    try {
        $env:PYTHONPATH = "src"
        & $python -m taichu_langfuse_eval.sample_validity_audit `
            --details $detailsPath `
            --output-json $validityAuditJson `
            --output-md $validityAuditMd `
            --fail-on-actionable
        if ($LASTEXITCODE -ne 0) {
            throw "Sample validity audit found actionable harness issues. Fix them and regenerate the report before using benchmark conclusions."
        }
    } finally {
        Pop-Location
    }
} else {
    Write-Warning "Sample validity details missing: $detailsPath"
}

$failedSubjects = @($subjects | Where-Object { [int]$subjectStatus[$_] -ne 0 })
Write-Output "Merged HTML report: $(Join-Path $MergedDir 'langfuse-scores.report.html')"
Write-Output "Merged results: $mergedResults"
Write-Output "Sample validity audit: $validityAuditJson"
if ($failedSubjects.Count -gt 0) {
    Write-Warning "One or more subject runners reported failures: $($failedSubjects -join ', '). The merged report was still generated."
    if ($FailOnSubjectFailure) {
        exit 1
    }
}
exit 0
