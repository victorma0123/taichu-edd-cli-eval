param(
    [ValidateSet("all", "taichu", "openclaw", "hermes")]
    [string]$Subject = "all",
    [string]$RunId = "",
    [string]$AutoEddRoot = "D:\code\edd-project\taichu-auto-edd",
    [string]$LangfuseProject = "D:\code\edd-project\taichu-langfuse-eval",
    [string]$ServiceRunDir = "D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622",
    [string]$StartScript = "",
    [string]$BuildScript = "",
    [switch]$NoBuildIfMissing,
    [string]$ConfigDir = "",
    [string]$OutputRoot = "D:\code\test_result",
    [string]$Dataset = "datasets\agent_capability_cases.jsonl",
    [string]$Prompts = "datasets\shared_agent_prompts.jsonl",
    [string]$SkillsRoot = "D:\code\frames\TaiChu\skills\system",
    [string[]]$PromptId = @(),
    [string[]]$CaseId = @(),
    [ValidateSet("cloud", "simulated_phone", "real_device")]
    [string]$TaiChuDeviceProfile = $(if ([string]::IsNullOrWhiteSpace($env:TAICHU_EVAL_DEVICE_PROFILE)) { "cloud" } else { $env:TAICHU_EVAL_DEVICE_PROFILE }),
    [string]$ModelTag = "qwen37",
    [string]$RunMode = "live",
    [switch]$LlmJudge,
    [string[]]$LlmJudgeSubject = @("taichu", "openclaw", "hermes"),
    [int]$LlmJudgeTimeoutSeconds = 15,
    [int]$LlmJudgeLimit = 0,
    [switch]$SkipGenerate,
    [switch]$PromptSmoke,
    [switch]$SkipScore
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
    $modeSlug = ConvertTo-RunIdSlug -Value $Mode -Fallback "live"
    return "$timestamp`__$scopeSlug`__$suiteSlug`__$profileSlug`__$modelSlug`__$modeSlug"
}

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

function Get-JwtSecret {
    param([string]$SecretPath)
    if (-not (Test-Path -LiteralPath $SecretPath)) {
        throw "TaiChu secret file not found: $SecretPath"
    }
    $text = Get-Content -LiteralPath $SecretPath -Raw -Encoding UTF8
    $match = [regex]::Match($text, "(?m)^\s*jwt_secret\s*:\s*[""']?([^""'\r\n#]+)")
    if (-not $match.Success) {
        throw "auth.jwt_secret not found in $SecretPath"
    }
    $match.Groups[1].Value.Trim()
}

function Get-ASystemToken {
    param([string]$SecretPath)
    if (-not (Test-Path -LiteralPath $SecretPath)) {
        throw "TaiChu secret file not found: $SecretPath"
    }
    $text = Get-Content -LiteralPath $SecretPath -Raw -Encoding UTF8
    $match = [regex]::Match($text, "(?m)^\s*a_system_token\s*:\s*[""']?([^""'\r\n#]*)")
    if (-not $match.Success) {
        return ""
    }
    $match.Groups[1].Value.Trim()
}

function Ensure-ASystemToken {
    param([string]$SecretPath)
    $existing = Get-ASystemToken -SecretPath $SecretPath
    if (-not [string]::IsNullOrWhiteSpace($existing)) {
        return @{ Token = $existing; Changed = $false }
    }
    $token = "eval-ast-" + ([Convert]::ToBase64String(([Guid]::NewGuid()).ToByteArray()).TrimEnd("=").Replace("+", "-").Replace("/", "_"))
    $text = Get-Content -LiteralPath $SecretPath -Raw -Encoding UTF8
    if ($text -match "(?m)^(\s*)a_system_token\s*:") {
        $text = [regex]::Replace($text, "(?m)^(\s*)a_system_token\s*:\s*.*$", "`$1a_system_token: `"$token`"", 1)
    } elseif ($text -match "(?m)^auth\s*:") {
        $text = [regex]::Replace($text, "(?m)^auth\s*:\s*$", "auth:`r`n  a_system_token: `"$token`"", 1)
    } else {
        $text = "auth:`r`n  a_system_token: `"$token`"`r`n" + $text
    }
    [IO.File]::WriteAllText($SecretPath, $text, [Text.UTF8Encoding]::new($false))
    return @{ Token = $token; Changed = $true }
}

function ConvertTo-WslPathLiteral {
    param([string]$WindowsPath)
    $resolved = [IO.Path]::GetFullPath($WindowsPath)
    if ($resolved -match "^([A-Za-z]):\\(.*)$") {
        $drive = $matches[1].ToLowerInvariant()
        $rest = $matches[2].Replace("\", "/")
        return "/mnt/$drive/$rest"
    }
    return $resolved.Replace("\", "/")
}

if ([string]::IsNullOrWhiteSpace($RunId)) {
    $RunId = New-StandardRunId -Scope "taichu" -Suite "agent-capability" -Profile $TaiChuDeviceProfile -Model $ModelTag -Mode $RunMode
}
if ([string]::IsNullOrWhiteSpace($StartScript)) {
    $StartScript = Join-Path $ServiceRunDir "start-taichu-service-win.ps1"
}
if ([string]::IsNullOrWhiteSpace($BuildScript)) {
    $BuildScript = Join-Path $ServiceRunDir "build-taichu-service-win.ps1"
}
if ([string]::IsNullOrWhiteSpace($ConfigDir)) {
    $ConfigDir = Join-Path $ServiceRunDir "service-config-win"
}

$OutputDir = Join-Path $OutputRoot $RunId
New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null

$oldPythonPath = $env:PYTHONPATH
$oldAutoLogin = $env:TAICHU_AUTO_LOGIN
$oldBaseUrl = $env:TAICHU_SERVICE_BASE_URL
$oldToken = $env:TAICHU_SERVICE_TOKEN
$oldASystemToken = $env:TAICHU_A_SYSTEM_TOKEN
$oldConfig = $env:TAICHU_CONFIG
$oldOutputDir = $env:EVAL_OUTPUT_DIR
$oldRunRoot = $env:EVAL_RUN_ROOT
$oldDeviceProfile = $env:TAICHU_EVAL_DEVICE_PROFILE

try {
    $secretPath = Join-Path $ConfigDir "secret.yaml"
    $aSystem = Ensure-ASystemToken -SecretPath $secretPath
    $env:TAICHU_A_SYSTEM_TOKEN = [string]$aSystem.Token

    $env:PYTHONPATH = Join-Path $AutoEddRoot "src"
    $pythonCommand = Get-Command python -ErrorAction Stop
    $pythonExe = $pythonCommand.Source
    if ([string]::IsNullOrWhiteSpace($pythonExe)) {
        $pythonExe = $pythonCommand.Path
    }
    $readyPath = Join-Path $OutputDir "taichu-service-ready.json"
    $readyArgs = @(
        "-m", "taichu_auto_edd.cli",
        "ensure-taichu-service",
        "--run-dir", $ServiceRunDir,
        "--output", $readyPath,
        "--start-script", $StartScript,
        "--build-script", $BuildScript,
        "--config-dir", $ConfigDir,
        "--skills-root", $SkillsRoot
    )
    if ($NoBuildIfMissing) {
        $readyArgs += "--no-build-if-missing"
    }
    if ($aSystem.Changed) {
        Write-Output "Configured local eval A-system token in run config; readiness will restart TaiChu service to load it."
        $readyArgs += "--force-restart"
    }
    $readyArgs += @("--taichu-device-profile", $TaiChuDeviceProfile)
    if ($PromptSmoke) {
        $readyArgs += "--prompt-smoke"
    }
    Push-Location $AutoEddRoot
    try {
        & $pythonExe @readyArgs
    } finally {
        Pop-Location
    }
    if ($LASTEXITCODE -ne 0) {
        throw "TaiChu service readiness failed. See $readyPath"
    }
    if ($SkipScore) {
        Write-Output "TaiChu service readiness passed: $readyPath"
        return
    }

    $secret = Get-JwtSecret $secretPath
    $aSystemToken = Get-ASystemToken -SecretPath $secretPath
    if ([string]::IsNullOrWhiteSpace($aSystemToken)) {
        throw "auth.a_system_token is required in $secretPath for TaiChu /tool-results callbacks."
    }
    $env:TAICHU_SERVICE_TOKEN = New-Hs256Jwt -UserId "eval-user" -Secret $secret
    $env:TAICHU_A_SYSTEM_TOKEN = $aSystemToken
    $env:TAICHU_AUTO_LOGIN = "0"
    $env:TAICHU_SERVICE_BASE_URL = "http://127.0.0.1:3000/v1/agent"
    $env:TAICHU_CONFIG = Join-Path $ConfigDir ".taichu.json"
    $env:TAICHU_EVAL_DEVICE_PROFILE = $TaiChuDeviceProfile
    $env:EVAL_OUTPUT_DIR = Join-Path $OutputDir "outputs"
    $env:EVAL_RUN_ROOT = Join-Path $OutputDir "case-runs"
    New-Item -ItemType Directory -Path $env:EVAL_OUTPUT_DIR -Force | Out-Null
    New-Item -ItemType Directory -Path $env:EVAL_RUN_ROOT -Force | Out-Null

    $scoreArgs = @(
        "-NoProfile",
        "-ExecutionPolicy", "Bypass",
        "-File", (Join-Path $LangfuseProject "scripts\run-agent-capability-score.ps1"),
        "-Subject", $Subject,
        "-ProjectRoot", $LangfuseProject,
        "-SkillsRoot", $SkillsRoot,
        "-Dataset", $Dataset,
        "-Prompts", $Prompts,
        "-Results", (Join-Path $OutputDir "outputs\eval-results.jsonl"),
        "-Report", (Join-Path $OutputDir "agent-capability-report.md"),
        "-ScoreCsv", (Join-Path $OutputDir "langfuse-scores.csv")
    )
    $scoreArgs += @("-TaiChuDeviceProfile", $TaiChuDeviceProfile)
    if ($LlmJudge) {
        $scoreArgs += @("-LlmJudge", "-LlmJudgeConfig", (Join-Path $ConfigDir ".taichu.json"))
        $scoreArgs += @("-LlmJudgeTimeoutSeconds", "$LlmJudgeTimeoutSeconds")
        $judgeSubjects = @($LlmJudgeSubject | Where-Object { -not [string]::IsNullOrWhiteSpace($_) })
        if ($judgeSubjects.Count -gt 0) {
            $scoreArgs += @("-LlmJudgeSubject", ($judgeSubjects -join ","))
        }
        if ($LlmJudgeLimit -gt 0) {
            $scoreArgs += @("-LlmJudgeLimit", "$LlmJudgeLimit")
        }
    }
    $promptIds = @($PromptId | Where-Object { -not [string]::IsNullOrWhiteSpace($_) })
    if ($promptIds.Count -gt 0) {
        $scoreArgs += @("-PromptId", ($promptIds -join ","))
    }
    $caseIds = @($CaseId | Where-Object { -not [string]::IsNullOrWhiteSpace($_) })
    if ($caseIds.Count -gt 0) {
        $scoreArgs += @("-CaseId", ($caseIds -join ","))
    }
    if ($SkipGenerate) {
        $scoreArgs += "-SkipGenerate"
    }

    powershell @scoreArgs
    if ($LASTEXITCODE -ne 0) {
        throw "Langfuse scoring failed. Output directory: $OutputDir"
    }
    Write-Output "Langfuse scoring completed: $OutputDir"
} finally {
    $env:PYTHONPATH = $oldPythonPath
    $env:TAICHU_AUTO_LOGIN = $oldAutoLogin
    $env:TAICHU_SERVICE_BASE_URL = $oldBaseUrl
    $env:TAICHU_SERVICE_TOKEN = $oldToken
    $env:TAICHU_A_SYSTEM_TOKEN = $oldASystemToken
    $env:TAICHU_CONFIG = $oldConfig
    $env:EVAL_OUTPUT_DIR = $oldOutputDir
    $env:EVAL_RUN_ROOT = $oldRunRoot
    $env:TAICHU_EVAL_DEVICE_PROFILE = $oldDeviceProfile
}
