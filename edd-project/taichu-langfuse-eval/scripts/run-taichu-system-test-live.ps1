param(
    [string]$BaseUrl = $env:TAICHU_SERVICE_BASE_URL,
    [string]$Token = $env:TAICHU_SERVICE_TOKEN,
    [string]$UserId = $env:TAICHU_SERVICE_USER_ID,
    [string]$RunDir,
    [string]$Name = "Langfuse Eval Service System Test",
    [string]$Prompt = "请用一句话回答：TaiChu system test 是否运行正常？",
    [int]$TimeoutSeconds = 180
)

$ErrorActionPreference = "Stop"

if ([string]::IsNullOrWhiteSpace($BaseUrl)) {
    $BaseUrl = "http://127.0.0.1:3000"
}
if ($BaseUrl.EndsWith("/v1/agent")) {
    $BaseUrl = $BaseUrl.Substring(0, $BaseUrl.Length - "/v1/agent".Length)
}
$BaseUrl = $BaseUrl.TrimEnd("/")
if ([string]::IsNullOrWhiteSpace($UserId)) {
    $UserId = "eval-user"
}
if ([string]::IsNullOrWhiteSpace($RunDir)) {
    throw "RunDir is required."
}

$ArtifactsDir = Join-Path $RunDir "artifacts"
New-Item -ItemType Directory -Path $ArtifactsDir -Force | Out-Null

$Headers = @{
    "Content-Type" = "application/json"
    "X-User-Id" = $UserId
}
if (-not [string]::IsNullOrWhiteSpace($Token)) {
    $Headers["Authorization"] = "Bearer $Token"
}

function Invoke-TaichuJson {
    param(
        [string]$Method,
        [string]$Path,
        [object]$Body = $null
    )
    $uri = "$BaseUrl$Path"
    if ($null -eq $Body) {
        return Invoke-RestMethod -Method $Method -Uri $uri -Headers $Headers -TimeoutSec 30
    }
    $json = $Body | ConvertTo-Json -Depth 20
    return Invoke-RestMethod -Method $Method -Uri $uri -Headers $Headers -Body $json -TimeoutSec 30
}

$caseBody = @{
    name = $Name
    targetKind = "service"
    timeoutSecs = $TimeoutSeconds
    steps = @(
        @{
            kind = "prompt"
            text = $Prompt
        }
    )
}

$createdCase = Invoke-TaichuJson -Method "Post" -Path "/tests/cases" -Body $caseBody
$caseId = $createdCase.caseId
if ([string]::IsNullOrWhiteSpace($caseId)) {
    throw "create case response did not include caseId"
}

$createdRun = Invoke-TaichuJson -Method "Post" -Path "/tests/runs" -Body @{ caseId = $caseId }
$runId = $createdRun.runId
if ([string]::IsNullOrWhiteSpace($runId)) {
    throw "create run response did not include runId"
}

$deadline = (Get-Date).AddSeconds($TimeoutSeconds)
$run = $createdRun
do {
    Start-Sleep -Seconds 2
    $run = Invoke-TaichuJson -Method "Get" -Path "/tests/run?run_id=$([uri]::EscapeDataString($runId))"
    $status = [string]$run.status
} while (($status -eq "queued" -or $status -eq "running") -and (Get-Date) -lt $deadline)

if ($status -eq "queued" -or $status -eq "running") {
    throw "system test run $runId timed out after $TimeoutSeconds seconds"
}

$records = Invoke-TaichuJson -Method "Get" -Path "/tests/run/records?run_id=$([uri]::EscapeDataString($runId))"
$downloaded = @()
foreach ($record in $records.items) {
    $recordId = [string]$record.recordId
    if ([string]::IsNullOrWhiteSpace($recordId)) {
        continue
    }
    $storagePath = [string]$record.storagePath
    if ([string]::IsNullOrWhiteSpace($storagePath)) {
        $storagePath = "$recordId.bin"
    }
    $safeRelative = $storagePath -replace '^[\\/]+', ''
    if ($safeRelative.Contains("..")) {
        $safeRelative = "$recordId.bin"
    }
    $destination = Join-Path $ArtifactsDir $safeRelative
    New-Item -ItemType Directory -Path (Split-Path -Parent $destination) -Force | Out-Null
    $uri = "$BaseUrl/tests/run/record?run_id=$([uri]::EscapeDataString($runId))&record_id=$([uri]::EscapeDataString($recordId))"
    Invoke-WebRequest -Uri $uri -Headers $Headers -OutFile $destination -TimeoutSec 60 | Out-Null
    $downloaded += [pscustomobject]@{
        recordId = $recordId
        recordType = $record.recordType
        storagePath = $storagePath
        localPath = $destination
        contentType = $record.contentType
    }
}

$summary = [pscustomobject]@{
    baseUrl = $BaseUrl
    caseId = $caseId
    runId = $runId
    status = $run.status
    verdict = $run.verdict
    sessionId = $run.sessionId
    records = $downloaded
}
$summaryPath = Join-Path $RunDir "system-test-summary.json"
$summary | ConvertTo-Json -Depth 20 | Set-Content -Path $summaryPath -Encoding UTF8
$summary | ConvertTo-Json -Depth 20

if ($run.status -ne "succeeded" -or $run.verdict -ne "pass") {
    exit 1
}
