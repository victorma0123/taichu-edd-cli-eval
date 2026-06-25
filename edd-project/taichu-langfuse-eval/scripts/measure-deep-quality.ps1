param(
    [Parameter(Mandatory = $true)]
    [string]$Subject,
    [Parameter(Mandatory = $true)]
    [string]$Repo,
    [Parameter(Mandatory = $true)]
    [ValidateSet("docs-depth", "test-depth", "agent-assets", "capability-catalog", "safety-boundaries", "runtime-manifest")]
    [string]$Check,
    [int]$MinCount = 1,
    [int]$MinBytes = 1
)

$ErrorActionPreference = "Stop"
$ExcludedDirectoryNames = @(
    ".git",
    ".hg",
    ".svn",
    ".idea",
    ".vscode",
    "node_modules",
    "target",
    ".cargo-target",
    ".runs",
    "dist",
    "build",
    "coverage",
    ".next",
    ".turbo",
    ".cache",
    "vendor"
)

function Get-TextFiles {
    param(
        [string]$Root,
        [string[]]$Include,
        [int]$MaxFiles = 20000
    )
    $files = New-Object System.Collections.Generic.List[object]
    $queue = New-Object System.Collections.Generic.Queue[string]
    $queue.Enqueue($Root)

    while ($queue.Count -gt 0 -and $files.Count -lt $MaxFiles) {
        $current = $queue.Dequeue()
        $children = @(Get-ChildItem -LiteralPath $current -Force -ErrorAction SilentlyContinue)
        foreach ($child in $children) {
            if ($child.PSIsContainer) {
                if ($ExcludedDirectoryNames -notcontains $child.Name) {
                    $queue.Enqueue($child.FullName)
                }
                continue
            }
            foreach ($pattern in $Include) {
                if ($child.Name -like $pattern) {
                    $files.Add($child) | Out-Null
                    break
                }
            }
            if ($files.Count -ge $MaxFiles) {
                break
            }
        }
    }
    return $files
}

function Get-TotalBytes {
    param([object[]]$Files)
    if (-not $Files -or $Files.Count -eq 0) {
        return 0
    }
    return [int64](($Files | Measure-Object -Property Length -Sum).Sum)
}

function Find-PatternCount {
    param(
        [string]$Root,
        [string[]]$Patterns,
        [string[]]$Include = @("*.md", "*.ts", "*.tsx", "*.js", "*.mjs", "*.rs", "*.py", "*.sh", "*.json"),
        [int]$StopAfter = 100000,
        [int]$MaxFiles = 12000
    )
    $files = Get-TextFiles -Root $Root -Include $Include -MaxFiles $MaxFiles
    $count = 0
    foreach ($pattern in $Patterns) {
        foreach ($file in $files) {
            $matches = @(Select-String -LiteralPath $file.FullName -Pattern $pattern -SimpleMatch -ErrorAction SilentlyContinue)
            $count += $matches.Count
            if ($count -ge $StopAfter) {
                return $count
            }
        }
    }
    return $count
}

function Write-Result {
    param(
        [bool]$Passed,
        [hashtable]$Metrics,
        [string[]]$Missing = @()
    )
    $payload = [ordered]@{
        subject = $Subject
        check = $Check
        repo = $Repo
        passed = $Passed
        metrics = $Metrics
        missing = $Missing
    }
    $payload | ConvertTo-Json -Depth 8
    if (-not $Passed) {
        exit 1
    }
}

if (-not (Test-Path $Repo)) {
    Write-Result -Passed $false -Metrics @{} -Missing @($Repo)
}

$repoPath = (Resolve-Path $Repo).Path

switch ($Check) {
    "docs-depth" {
        $docs = @(Get-TextFiles -Root $repoPath -Include @("*.md"))
        $bytes = Get-TotalBytes -Files $docs
        Write-Result -Passed (($docs.Count -ge $MinCount) -and ($bytes -ge $MinBytes)) -Metrics @{
            markdown_files = $docs.Count
            markdown_bytes = $bytes
            min_count = $MinCount
            min_bytes = $MinBytes
        }
    }
    "test-depth" {
        $tests = @(Get-TextFiles -Root $repoPath -Include @("*.test.ts", "*.test.tsx", "*.test.js", "*.spec.ts", "*.spec.js", "*test*.py", "*test*.rs"))
        $smoke = Find-PatternCount -Root $repoPath -Patterns @("smoke_case", "SMOKE_CASES", "FULL_CASES", "describe(", "#[test]", "it(") -StopAfter $MinCount
        $count = $tests.Count + $smoke
        Write-Result -Passed ($count -ge $MinCount) -Metrics @{
            test_files = $tests.Count
            smoke_or_test_markers = $smoke
            combined_count = $count
            min_count = $MinCount
        }
    }
    "agent-assets" {
        $assetPaths = @(".agents", ".claude", ".codex", "skills", "plugins", "extensions", "docs\clawhub")
        $present = @()
        foreach ($path in $assetPaths) {
            if (Test-Path (Join-Path $repoPath $path)) {
                $present += $path
            }
        }
        $assetFiles = @(Get-TextFiles -Root $repoPath -Include @("AGENTS.md", "CLAUDE.md", "SKILL.md", "plugin.json", "*.plugin.json"))
        $count = $present.Count + $assetFiles.Count
        Write-Result -Passed ($count -ge $MinCount) -Metrics @{
            present_asset_roots = $present
            asset_file_count = $assetFiles.Count
            combined_count = $count
            min_count = $MinCount
        }
    }
    "capability-catalog" {
        if ($Subject -eq "taichu") {
            $smokeScript = Join-Path $repoPath "clients\flutteragui\run_device_smoke_tests.sh"
            $content = if (Test-Path $smokeScript) { Get-Content -Path $smokeScript -Raw -Encoding UTF8 } else { "" }
            $caseCount = ([regex]::Matches($content, "xlsx_[A-Za-z0-9_]+|app_controller_[A-Za-z0-9_]+|discover_remote_device|subagent|web_search")).Count
            $mobileApiCount = Find-PatternCount -Root $repoPath -Patterns @("exec_os_api", "app_controller", "run_subagent", "discover_remote_agents", "web_fetch", "image_fetch") -StopAfter $MinCount
            Write-Result -Passed (($caseCount + $mobileApiCount) -ge $MinCount) -Metrics @{
                smoke_case_mentions = $caseCount
                mobile_api_mentions = $mobileApiCount
                combined_count = $caseCount + $mobileApiCount
                min_count = $MinCount
            }
        } elseif ($Subject -eq "hermes") {
            $capabilityRoots = @(
                "agent",
                "acp_adapter",
                "gateway",
                "providers",
                "plugins",
                "skills",
                "optional-skills",
                "tools",
                "apps\desktop"
            )
            $present = @()
            foreach ($path in $capabilityRoots) {
                if (Test-Path (Join-Path $repoPath $path)) {
                    $present += $path
                }
            }
            $runtimeMentions = Find-PatternCount -Root $repoPath -Patterns @("tool", "provider", "skill", "gateway", "transport", "mcp", "acp", "permission", "approval") -StopAfter $MinCount
            Write-Result -Passed (($present.Count + $runtimeMentions) -ge $MinCount) -Metrics @{
                present_capability_roots = $present
                runtime_capability_mentions = $runtimeMentions
                combined_count = $present.Count + $runtimeMentions
                min_count = $MinCount
            }
        } else {
            $extensions = @(Get-ChildItem -Path (Join-Path $repoPath "extensions") -Directory -ErrorAction SilentlyContinue)
            $runtimeDocs = Find-PatternCount -Root $repoPath -Patterns @("agent runtime", "channel", "extension", "plugin", "provider") -StopAfter $MinCount
            Write-Result -Passed (($extensions.Count + $runtimeDocs) -ge $MinCount) -Metrics @{
                extension_count = $extensions.Count
                runtime_doc_mentions = $runtimeDocs
                combined_count = $extensions.Count + $runtimeDocs
                min_count = $MinCount
            }
        }
    }
    "safety-boundaries" {
        $patterns = @("permission", "auth", "authorization", "refusal", "dangerous", "sandbox", "ssrf", "rate limit", "confirm", "privacy")
        $matches = Find-PatternCount -Root $repoPath -Patterns $patterns -StopAfter $MinCount
        Write-Result -Passed ($matches -ge $MinCount) -Metrics @{
            safety_marker_matches = $matches
            min_count = $MinCount
        }
    }
    "runtime-manifest" {
        $required = if ($Subject -eq "taichu") {
            @("Cargo.toml", "Cargo.lock", "Cargo.cloud.toml", ".taichu.example.json")
        } elseif ($Subject -eq "hermes") {
            @("pyproject.toml", "uv.lock", "package.json", "package-lock.json", "run_agent.py", "cli.py", "AGENTS.md")
        } else {
            @("package.json", "pnpm-lock.yaml", "pnpm-workspace.yaml", "openclaw.mjs", "tsconfig.json")
        }
        $missing = @()
        foreach ($path in $required) {
            if (-not (Test-Path (Join-Path $repoPath $path))) {
                $missing += $path
            }
        }
        Write-Result -Passed ($missing.Count -eq 0) -Metrics @{
            required_count = $required.Count
            present_count = $required.Count - $missing.Count
        } -Missing $missing
    }
}
