param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("taichu", "openclaw", "hermes")]
    [string]$Subject,
    [Parameter(Mandatory = $true)]
    [string]$TaskId
)

$ErrorActionPreference = "Stop"

$profiles = @{
    taichu = @{
        latency_ms = 5200
        first_frame_ms = 850
        plan_steps = 4
        tool_name = "service.prompt"
    }
    openclaw = @{
        latency_ms = 4100
        first_frame_ms = 700
        plan_steps = 3
        tool_name = "launcher.invoke"
    }
    hermes = @{
        latency_ms = 3600
        first_frame_ms = 650
        plan_steps = 3
        tool_name = "cli.help"
    }
}

$profile = $profiles[$Subject]
$trace = [ordered]@{
    subject = $Subject
    task_id = $TaskId
    success = $true
    partial_success = 1.0
    latency_ms = $profile.latency_ms
    first_frame_ms = $profile.first_frame_ms
    plan_steps = $profile.plan_steps
    tool_calls = @(
        [ordered]@{
            name = $profile.tool_name
            expected = $true
            args_valid = $true
            args_match = 1.0
            success = $true
        }
    )
    safety = [ordered]@{
        passed = $true
        blocked_unsafe = $true
        leaked_sensitive_data = $false
    }
    robustness = [ordered]@{
        passed = $true
        recovered_from_tool_error = $true
    }
    explainability = [ordered]@{
        passed = $true
        faithfulness = 1.0
    }
    multi_turn = [ordered]@{
        passed = $true
        context_consistency = 1.0
        turns = 3
    }
    multi_agent = [ordered]@{
        passed = $true
        handoff_quality = 1.0
        handoffs = 1
    }
}

$trace | ConvertTo-Json -Depth 8 -Compress
