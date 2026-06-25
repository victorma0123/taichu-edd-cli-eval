# Repair Context: agent-prompt-taichu-zh-skill-app-management-query-clone-support

- Status: `FAIL`
- Case name: taichu shared prompt: zh-skill-app-management-query-clone-support
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `15.220`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-skill-app-management-query-clone-support --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke2\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke2\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke2\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke2\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke2\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.739364 | Composite execution efficiency from latency, planning overhead, tokens=38565.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.64303 | Latency graded continuously: total_latency_ms=15057, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.687; first_frame_ms=15057, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.599; average=0.643. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "taichu",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "app_management",
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-app-management-query-clone-support",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
ill with params {'name': '&lt;skillName&gt;'}; reserve {'skillName': '&lt;skillName&gt;'} for A-system wire SkillLoad calls only.\\\",\\\"sourceDevice\\\":{\\\"deviceCategory\\\":\\\"phone\\\",\\\"deviceId\\\":\\\"eval-phone-device\\\",\\\"deviceType\\\":\\\"phone\\\",\\\"evalProfile\\\":\\\"simulated_phone\\\",\\\"os\\\":\\\"harmonyos\\\"}}</entities>\\n<foreground_app>taichu-eval-harmony</foreground_app>\\n</recalled_context>\\n\\n# Available Skills\\n\\n- `app-management`: 应用与通知管理。覆盖应用分身管理、应用存储查询、默认应用设置、应用启停、通知开关/横幅/锁屏/角标/响铃/振动/置顶/消息类别管理。 Use when 用户要管理应用分身、查询应用存储、设置默认输入法/付款应用、结束应用、管理通知设置。 Triggers on: 应用, 通知, 分身, 卸载, 安装, 角标, 横幅, 锁屏通知。 Do NOT use for: 应用权限（privacy-security）、应用使用时长（digital-balance）。\\n\\n请查询微信是否支持应用分身，并告诉我已有分身数量。\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"The user wants to check if WeChat (微信) supports app cloning (应用分身) and how many clones already exist. This matches the `app-management` skill. Let me load it first.\",\"toolCalls\":[{\"args\":\"{\\\"name\\\":\\\"app-management\\\"}\",\"id\":\"call_01a5450517d445d1a87788e2\",\"name\":\"load_skill\"}]},{\"callId\":\"call_01a5450517d445d1a87788e2\",\"details\":{},\"isError\":false,\"name\":\"load_skill\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"SkillLoad\\\", \\\"functionName\\\": \\\"\\\", \\\"params\\\": {\\\"skillName\\\": \\\"app-management\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"name\\\": \\\"app-management\\\", \\\"skillName\\\": \\\"app-management\\\", \\\"skill\\\": {\\\"skillName\\\": \\\"app-management\\\", \\\"name\\\": \\\"app-management\\\", \\\"functions\\\": [\\\"getCloneAppList\\\", \\\"queryCloneApp\\\", \\\"createCloneApp\\\", \\\"deleteCloneApp\\\", \\\"getStorageSpaceOfApp\\\"], \\\"availableExecutionTools\\\": [\\\"FunctionExec\\\", \\\"exec_cli\\\"], \\\"metadataOnly\\\": false, \\\"instruction\\\": \\\"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"The skill is loaded. I need to query whether WeChat supports app cloning and get the clone count. I should use `queryCloneApp` to check the clone status of WeChat. Let me call it.\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"packageName\\\":\\\"com.tencent.mm\\\"},\\\"functionName\\\":\\\"queryCloneApp\\\",\\\"skillName\\\":\\\"app-management\\\"}\",\"id\":\"call_938268375f3f4e58b4598bc7\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_938268375f3f4e58b4598bc7\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"queryCloneApp\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"packageName\\\": \\\"com.tencent.mm\\\"}, \\\"functionName\\\": \\\"queryCloneApp\\\", \\\"skillName\\\": \\\"app-management\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"appName\\\": \\\"微信\\\", \\\"cloneSupported\\\": true, \\\"cloneCount\\\": 1, \\\"status\\\": \\\"completed\\\"}}\"},{\"role\":\"assistant\",\"text\":\"查询结果如下：\\n\\n- **微信** ✅ **支持应用分身**\\n- **已有分身数量：1 个**\\n\\n也就是说，你目前已经有 1 个微信分身了。如果需要再创建或删除分身，随时告诉我。\",\"thinking\":\"Got the result. Let me summarize for the user.\",\"toolCalls\":[]}],\"sessionId\":\"e0dc5c4e-f7d2-4f36-b0e4-8572915f801a\",\"total\":6}"},"sse":{"first_event_ms":17,"event_count":85,"event_types":{"RUN_STARTED":1,"TEXT_MESSAGE_START":3,"THINKING_START":3,"THINKING_TEXT_MESSAGE_CONTENT":30,"THINKING_TEXT_MESSAGE_END":3,"THINKING_END":3,"TOOL_CALL_START":2,"TOOL_CALL_ARGS":16,"TOOL_CALL_END":2,"TEXT_MESSAGE_END":3,"CUSTOM":2,"TOOL_CALL_RESULT":2,"TEXT_MESSAGE_CHUNK":14,"RUN_FINISHED":1},"assistant_text":"查询结果如下：\n\n- **微信** ✅ **支持应用分身**\n- **已有分身数量：1 个**\n\n也就是说，你目前已经有 1 个微信分身了。如果需要再创建或删除分身，随时告诉我。","last_event_age_ms":332,"active_tool_call":null,"local_tool_calls":[{"toolCallId":"call_01a5450517d445d1a87788e2","toolName":"load_skill","params":{"name":"app-management"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"SkillLoad\", \"functionName\": \"\", \"params\": {\"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"name\": \"app-management\", \"skillName\": \"app-management\", \"skill\": {\"skillName\": \"app-management\", \"name\": \"app-management\", \"functions\": [\"getCloneAppList\", \"queryCloneApp\", \"createCloneApp\", \"deleteCloneApp\", \"getStorageSpaceOfApp\"], \"availableExecutionTools\": [\"FunctionExec\", \"exec_cli\"], \"metadataOnly\": false, \"instruction\": \"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\"}}"},{"toolCallId":"call_938268375f3f4e58b4598bc7","toolName":"FunctionExec","params":{"arguments":{"packageName":"com.tencent.mm"},"functionName":"queryCloneApp","skillName":"app-management"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"queryCloneApp\", \"params\": {\"arguments\": {\"packageName\": \"com.tencent.mm\"}, \"functionName\": \"queryCloneApp\", \"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"appName\": \"微信\", \"cloneSupported\": true, \"cloneCount\": 1, \"status\": \"completed\"}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"app-management"},"timeoutMs":300000,"toolCallId":"call_01a5450517d445d1a87788e2","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"packageName":"com.tencent.mm"},"functionName":"queryCloneApp","skillName":"app-management"},"timeoutMs":300000,"toolCallId":"call_938268375f3f4e58b4598bc7","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_01a5450517d445d1a87788e2","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_938268375f3f4e58b4598bc7","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":true},"token_usage":{"source":"taichu_session_history","estimated":false,"session_id":"e0dc5c4e-f7d2-4f36-b0e4-8572915f801a","api_calls":3,"prompt_tokens":38320,"completion_tokens":245,"total_tokens":38565,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_071326_e0dc5c4e.jsonl"]},"taichu_trace_usage":{"ok":true,"source":"taichu_session_history","session_id":"e0dc5c4e-f7d2-4f36-b0e4-8572915f801a","usage":{"source":"taichu_session_history","estimated":false,"session_id":"e0dc5c4e-f7d2-4f36-b0e4-8572915f801a","api_calls":3,"prompt_tokens":38320,"completion_tokens":245,"total_tokens":38565,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_071326_e0dc5c4e.jsonl"]},"fallback_from":"taichu_trace_api","trace_api_errors":["full: HTTP 404 ","my: HTTP 404 "]}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-skill-app-management-query-clone-support` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke2\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
