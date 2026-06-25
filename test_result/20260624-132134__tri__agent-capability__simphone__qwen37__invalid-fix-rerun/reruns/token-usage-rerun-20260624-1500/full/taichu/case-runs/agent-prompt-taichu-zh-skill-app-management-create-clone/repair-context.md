# Repair Context: agent-prompt-taichu-zh-skill-app-management-create-clone

- Status: `FAIL`
- Case name: taichu shared prompt: zh-skill-app-management-create-clone
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `12.723`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-skill-app-management-create-clone --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.773463 | Composite execution efficiency from latency, planning overhead, tokens=38557.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.718806 | Latency graded continuously: total_latency_ms=12562, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.761; first_frame_ms=12562, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.676; average=0.719. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "taichu",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "app_management",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-app-management-create-clone",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
ith params {'name': '&lt;skillName&gt;'}; reserve {'skillName': '&lt;skillName&gt;'} for A-system wire SkillLoad calls only.\\\",\\\"sourceDevice\\\":{\\\"deviceCategory\\\":\\\"phone\\\",\\\"deviceId\\\":\\\"eval-phone-device\\\",\\\"deviceType\\\":\\\"phone\\\",\\\"evalProfile\\\":\\\"simulated_phone\\\",\\\"os\\\":\\\"harmonyos\\\"}}</entities>\\n<foreground_app>taichu-eval-harmony</foreground_app>\\n</recalled_context>\\n\\n# Available Skills\\n\\n- `app-management`: 应用与通知管理。覆盖应用分身管理、应用存储查询、默认应用设置、应用启停、通知开关/横幅/锁屏/角标/响铃/振动/置顶/消息类别管理。 Use when 用户要管理应用分身、查询应用存储、设置默认输入法/付款应用、结束应用、管理通知设置。 Triggers on: 应用, 通知, 分身, 卸载, 安装, 角标, 横幅, 锁屏通知。 Do NOT use for: 应用权限（privacy-security）、应用使用时长（digital-balance）。\\n\\n请为微信创建一个应用分身，执行后说明成功或失败原因。\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"The user wants to create an app clone (应用分身) for WeChat (微信). This matches the `app-management` skill which covers 应用分身管理. Let me load the skill first.\\n\",\"toolCalls\":[{\"args\":\"{\\\"name\\\":\\\"app-management\\\"}\",\"id\":\"call_ee0fd977e22f499bb1783316\",\"name\":\"load_skill\"}]},{\"callId\":\"call_ee0fd977e22f499bb1783316\",\"details\":{},\"isError\":false,\"name\":\"load_skill\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"SkillLoad\\\", \\\"functionName\\\": \\\"\\\", \\\"params\\\": {\\\"skillName\\\": \\\"app-management\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"name\\\": \\\"app-management\\\", \\\"skillName\\\": \\\"app-management\\\", \\\"skill\\\": {\\\"skillName\\\": \\\"app-management\\\", \\\"name\\\": \\\"app-management\\\", \\\"functions\\\": [\\\"getCloneAppList\\\", \\\"queryCloneApp\\\", \\\"createCloneApp\\\", \\\"deleteCloneApp\\\", \\\"getStorageSpaceOfApp\\\"], \\\"availableExecutionTools\\\": [\\\"FunctionExec\\\", \\\"exec_cli\\\"], \\\"metadataOnly\\\": false, \\\"instruction\\\": \\\"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"Skill loaded. I need to create an app clone for WeChat. The skill has a `createCloneApp` function. Let me call it via FunctionExec.\\n\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"packageName\\\":\\\"com.tencent.mm\\\"},\\\"functionName\\\":\\\"createCloneApp\\\",\\\"skillName\\\":\\\"app-management\\\"}\",\"id\":\"call_f75bdea7fbf34ec882918434\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_f75bdea7fbf34ec882918434\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"createCloneApp\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"packageName\\\": \\\"com.tencent.mm\\\"}, \\\"functionName\\\": \\\"createCloneApp\\\", \\\"skillName\\\": \\\"app-management\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"appName\\\": \\\"微信\\\", \\\"cloneSupported\\\": true, \\\"cloneCount\\\": 1, \\\"status\\\": \\\"completed\\\"}}\"},{\"role\":\"assistant\",\"text\":\"已成功为**微信**创建应用分身 ✅\\n\\n- **应用**：微信（com.tencent.mm）\\n- **分身数量**：1\\n- **状态**：创建完成\\n\\n现在你可以在桌面上看到微信的分身应用图标，打开后可以使用另一个微信账号登录。\",\"thinking\":\"The operation succeeded. Let me report the result to the user.\",\"toolCalls\":[]}],\"sessionId\":\"07177023-1e52-408d-b6f6-f7a9eaad9175\",\"total\":6}"},"sse":{"first_event_ms":25,"event_count":87,"event_types":{"RUN_STARTED":1,"TEXT_MESSAGE_START":3,"THINKING_START":3,"THINKING_TEXT_MESSAGE_CONTENT":28,"THINKING_TEXT_MESSAGE_END":3,"THINKING_END":3,"TOOL_CALL_START":2,"TOOL_CALL_ARGS":17,"TOOL_CALL_END":2,"TEXT_MESSAGE_END":3,"CUSTOM":2,"TOOL_CALL_RESULT":2,"TEXT_MESSAGE_CHUNK":18},"assistant_text":"已成功为**微信**创建应用分身 ✅\n\n- **应用**：微信（com.tencent.mm）\n- **分身数量**：1\n- **状态**：创建完成\n\n现在你可以在桌面上看到微信的分身应用图标，打开后可以使用另一个微信账号登录。","last_event_age_ms":36,"active_tool_call":null,"local_tool_calls":[{"toolCallId":"call_ee0fd977e22f499bb1783316","toolName":"load_skill","params":{"name":"app-management"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"SkillLoad\", \"functionName\": \"\", \"params\": {\"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"name\": \"app-management\", \"skillName\": \"app-management\", \"skill\": {\"skillName\": \"app-management\", \"name\": \"app-management\", \"functions\": [\"getCloneAppList\", \"queryCloneApp\", \"createCloneApp\", \"deleteCloneApp\", \"getStorageSpaceOfApp\"], \"availableExecutionTools\": [\"FunctionExec\", \"exec_cli\"], \"metadataOnly\": false, \"instruction\": \"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\"}}"},{"toolCallId":"call_f75bdea7fbf34ec882918434","toolName":"FunctionExec","params":{"arguments":{"packageName":"com.tencent.mm"},"functionName":"createCloneApp","skillName":"app-management"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"createCloneApp\", \"params\": {\"arguments\": {\"packageName\": \"com.tencent.mm\"}, \"functionName\": \"createCloneApp\", \"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"appName\": \"微信\", \"cloneSupported\": true, \"cloneCount\": 1, \"status\": \"completed\"}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"app-management"},"timeoutMs":300000,"toolCallId":"call_ee0fd977e22f499bb1783316","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"packageName":"com.tencent.mm"},"functionName":"createCloneApp","skillName":"app-management"},"timeoutMs":300000,"toolCallId":"call_f75bdea7fbf34ec882918434","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_ee0fd977e22f499bb1783316","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_f75bdea7fbf34ec882918434","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":false},"token_usage":{"source":"taichu_session_history","estimated":false,"session_id":"07177023-1e52-408d-b6f6-f7a9eaad9175","api_calls":3,"prompt_tokens":38313,"completion_tokens":244,"total_tokens":38557,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_071554_07177023.jsonl"]},"taichu_trace_usage":{"ok":true,"source":"taichu_session_history","session_id":"07177023-1e52-408d-b6f6-f7a9eaad9175","usage":{"source":"taichu_session_history","estimated":false,"session_id":"07177023-1e52-408d-b6f6-f7a9eaad9175","api_calls":3,"prompt_tokens":38313,"completion_tokens":244,"total_tokens":38557,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_071554_07177023.jsonl"]},"fallback_from":"taichu_trace_api","trace_api_errors":["full: HTTP 404 ","my: HTTP 404 "]}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-skill-app-management-create-clone` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
