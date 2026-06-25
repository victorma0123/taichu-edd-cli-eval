# Repair Context: agent-prompt-taichu-zh-skill-app-management-query-clone-support

- Status: `FAIL`
- Case name: taichu shared prompt: zh-skill-app-management-query-clone-support
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `14.291`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-skill-app-management-query-clone-support --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.836908 | Composite execution efficiency from latency, planning overhead, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.673817 | Latency graded continuously: total_latency_ms=14037, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.717; first_frame_ms=14037, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.630; average=0.674. |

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
ed\": true, \"cloneCount\": 1, \"status\": \"completed\"}}"},{"role":"assistant","text":"查询结果如下：\n\n- **微信**：**支持**应用分身\n- **已有分身数量**：**1 个**\n\n也就是说，微信除了原始应用外，已经开启了 1 个分身。如果需要再创建一个分身或者关闭现有分身，随时告诉我。","thinking":"Got the result. WeChat supports app cloning and already has 1 clone.","toolCalls":[]}],"sessionId":"9702b6e7-ea5e-4402-a4e3-19e29f503241","total":6},"raw":"{\"before\":null,\"hasMore\":false,\"messages\":[{\"role\":\"user\",\"text\":\"<recalled_context>\\n<scene>phone_device_runtime</scene>\\n<intent>execute_on_current_source_phone</intent>\\n<entities>{\\\"evalProfile\\\":\\\"simulated_phone\\\",\\\"routingInstruction\\\":\\\"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '&lt;skillName&gt;'}; reserve {'skillName': '&lt;skillName&gt;'} for A-system wire SkillLoad calls only.\\\",\\\"sourceDevice\\\":{\\\"deviceCategory\\\":\\\"phone\\\",\\\"deviceId\\\":\\\"eval-phone-device\\\",\\\"deviceType\\\":\\\"phone\\\",\\\"evalProfile\\\":\\\"simulated_phone\\\",\\\"os\\\":\\\"harmonyos\\\"}}</entities>\\n<foreground_app>taichu-eval-harmony</foreground_app>\\n</recalled_context>\\n\\n# Available Skills\\n\\n- `app-management`: 应用与通知管理。覆盖应用分身管理、应用存储查询、默认应用设置、应用启停、通知开关/横幅/锁屏/角标/响铃/振动/置顶/消息类别管理。 Use when 用户要管理应用分身、查询应用存储、设置默认输入法/付款应用、结束应用、管理通知设置。 Triggers on: 应用, 通知, 分身, 卸载, 安装, 角标, 横幅, 锁屏通知。 Do NOT use for: 应用权限（privacy-security）、应用使用时长（digital-balance）。\\n\\n请查询微信是否支持应用分身，并告诉我已有分身数量。\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"The user wants to check if WeChat (微信) supports app cloning (应用分身) and how many clones already exist. This matches the `app-management` skill. Let me load it first.\",\"toolCalls\":[{\"args\":\"{\\\"name\\\":\\\"app-management\\\"}\",\"id\":\"call_23c121d7e3834587bdd24eb1\",\"name\":\"load_skill\"}]},{\"callId\":\"call_23c121d7e3834587bdd24eb1\",\"details\":{},\"isError\":false,\"name\":\"load_skill\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"SkillLoad\\\", \\\"functionName\\\": \\\"\\\", \\\"params\\\": {\\\"skillName\\\": \\\"app-management\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"name\\\": \\\"app-management\\\", \\\"skillName\\\": \\\"app-management\\\", \\\"skill\\\": {\\\"skillName\\\": \\\"app-management\\\", \\\"name\\\": \\\"app-management\\\", \\\"functions\\\": [\\\"getCloneAppList\\\", \\\"queryCloneApp\\\", \\\"createCloneApp\\\", \\\"deleteCloneApp\\\", \\\"getStorageSpaceOfApp\\\"], \\\"availableExecutionTools\\\": [\\\"FunctionExec\\\", \\\"exec_cli\\\"], \\\"metadataOnly\\\": false, \\\"instruction\\\": \\\"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"Skill loaded. I need to query whether WeChat supports app cloning and check existing clones. The relevant functions are:\\n- `queryCloneApp` - to check if a specific app supports cloning and its clone status\\n- `getCloneAppList` - to get the list of all cloned apps\\n\\nLet me call `queryCloneApp` for WeChat to check if it supports cloning and how many clones exist.\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"packageName\\\":\\\"com.tencent.mm\\\"},\\\"functionName\\\":\\\"queryCloneApp\\\",\\\"skillName\\\":\\\"app-management\\\"}\",\"id\":\"call_fa73b057b2c846478c79a7e1\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_fa73b057b2c846478c79a7e1\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"queryCloneApp\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"packageName\\\": \\\"com.tencent.mm\\\"}, \\\"functionName\\\": \\\"queryCloneApp\\\", \\\"skillName\\\": \\\"app-management\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"appName\\\": \\\"微信\\\", \\\"cloneSupported\\\": true, \\\"cloneCount\\\": 1, \\\"status\\\": \\\"completed\\\"}}\"},{\"role\":\"assistant\",\"text\":\"查询结果如下：\\n\\n- **微信**：**支持**应用分身\\n- **已有分身数量**：**1 个**\\n\\n也就是说，微信除了原始应用外，已经开启了 1 个分身。如果需要再创建一个分身或者关闭现有分身，随时告诉我。\",\"thinking\":\"Got the result. WeChat supports app cloning and already has 1 clone.\",\"toolCalls\":[]}],\"sessionId\":\"9702b6e7-ea5e-4402-a4e3-19e29f503241\",\"total\":6}"},"sse":{"first_event_ms":17,"event_count":102,"event_types":{"RUN_STARTED":1,"TEXT_MESSAGE_START":3,"THINKING_START":3,"THINKING_TEXT_MESSAGE_CONTENT":45,"THINKING_TEXT_MESSAGE_END":3,"THINKING_END":3,"TOOL_CALL_START":2,"TOOL_CALL_ARGS":16,"TOOL_CALL_END":2,"TEXT_MESSAGE_END":3,"CUSTOM":2,"TOOL_CALL_RESULT":2,"TEXT_MESSAGE_CHUNK":16,"RUN_FINISHED":1},"assistant_text":"查询结果如下：\n\n- **微信**：**支持**应用分身\n- **已有分身数量**：**1 个**\n\n也就是说，微信除了原始应用外，已经开启了 1 个分身。如果需要再创建一个分身或者关闭现有分身，随时告诉我。","last_event_age_ms":314,"active_tool_call":null,"local_tool_calls":[{"toolCallId":"call_23c121d7e3834587bdd24eb1","toolName":"load_skill","params":{"name":"app-management"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"SkillLoad\", \"functionName\": \"\", \"params\": {\"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"name\": \"app-management\", \"skillName\": \"app-management\", \"skill\": {\"skillName\": \"app-management\", \"name\": \"app-management\", \"functions\": [\"getCloneAppList\", \"queryCloneApp\", \"createCloneApp\", \"deleteCloneApp\", \"getStorageSpaceOfApp\"], \"availableExecutionTools\": [\"FunctionExec\", \"exec_cli\"], \"metadataOnly\": false, \"instruction\": \"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\"}}"},{"toolCallId":"call_fa73b057b2c846478c79a7e1","toolName":"FunctionExec","params":{"arguments":{"packageName":"com.tencent.mm"},"functionName":"queryCloneApp","skillName":"app-management"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"queryCloneApp\", \"params\": {\"arguments\": {\"packageName\": \"com.tencent.mm\"}, \"functionName\": \"queryCloneApp\", \"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"appName\": \"微信\", \"cloneSupported\": true, \"cloneCount\": 1, \"status\": \"completed\"}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"app-management"},"timeoutMs":300000,"toolCallId":"call_23c121d7e3834587bdd24eb1","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"packageName":"com.tencent.mm"},"functionName":"queryCloneApp","skillName":"app-management"},"timeoutMs":300000,"toolCallId":"call_fa73b057b2c846478c79a7e1","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_23c121d7e3834587bdd24eb1","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_fa73b057b2c846478c79a7e1","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":true},"taichu_trace_usage":{"ok":false,"source":"taichu_trace_api","session_id":"9702b6e7-ea5e-4402-a4e3-19e29f503241","errors":["full: HTTP 404 ","my: HTTP 404 "]}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-skill-app-management-query-clone-support` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\smoke\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-query-clone-support\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
