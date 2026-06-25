param(
    [string]$BaseUrl = $env:TAICHU_SERVICE_BASE_URL
)

$ErrorActionPreference = "Stop"

if ([string]::IsNullOrWhiteSpace($BaseUrl)) {
    $BaseUrl = "http://127.0.0.1:3000/v1/agent"
}

$base = $BaseUrl.TrimEnd("/")
$candidates = @("$base/health")
if ($base.EndsWith("/v1/agent")) {
    $root = $base.Substring(0, $base.Length - "/v1/agent".Length)
    $candidates += "$root/health"
}

$results = @()
$ok = $false
foreach ($url in $candidates) {
    try {
        $response = Invoke-WebRequest -Uri $url -UseBasicParsing -TimeoutSec 15
        $results += [pscustomobject]@{ url = $url; status = [int]$response.StatusCode; ok = ($response.StatusCode -ge 200 -and $response.StatusCode -lt 300) }
        if ($response.StatusCode -ge 200 -and $response.StatusCode -lt 300) {
            $ok = $true
        }
    } catch {
        $results += [pscustomobject]@{ url = $url; status = $null; ok = $false; error = $_.Exception.Message }
    }
}

$payload = [pscustomobject]@{
    base_url = $base
    results = $results
    passed = $ok
}
$payload | ConvertTo-Json -Depth 5

if (-not $ok) {
    exit 1
}
