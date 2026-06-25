# Repair Context: agent-prompt-taichu-zh-skill-app-management-create-clone

- Status: `FAIL`
- Case name: taichu shared prompt: zh-skill-app-management-create-clone
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `13.072`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-skill-app-management-create-clone --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.853882 | Composite execution efficiency from latency, planning overhead, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.707765 | Latency graded continuously: total_latency_ms=12924, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.750; first_frame_ms=12924, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.665; average=0.708. |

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
e,"name":"FunctionExec","role":"toolResult","text":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"createCloneApp\", \"params\": {\"arguments\": {\"appName\": \"微信\"}, \"functionName\": \"createCloneApp\", \"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"appName\": \"微信\", \"cloneSupported\": true, \"cloneCount\": 1, \"status\": \"completed\"}}"},{"role":"assistant","text":"已成功为**微信**创建应用分身 ✅\n\n- **应用**: 微信\n- **分身状态**: 已创建完成\n- **当前分身数量**: 1 个\n\n你现在可以在桌面上找到微信的分身应用图标，两个微信可以同时登录不同的账号，互不干扰。","thinking":"操作已成功完成。微信应用分身已创建成功，返回结果显示 cloneSupported 为 true，cloneCount 为 1，status 为 completed。\n","toolCalls":[]}],"sessionId":"5bc3c920-83ce-47f7-beb8-5febf659c30f","total":6},"raw":"{\"before\":null,\"hasMore\":false,\"messages\":[{\"role\":\"user\",\"text\":\"<recalled_context>\\n<scene>phone_device_runtime</scene>\\n<intent>execute_on_current_source_phone</intent>\\n<entities>{\\\"evalProfile\\\":\\\"simulated_phone\\\",\\\"routingInstruction\\\":\\\"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '&lt;skillName&gt;'}; reserve {'skillName': '&lt;skillName&gt;'} for A-system wire SkillLoad calls only.\\\",\\\"sourceDevice\\\":{\\\"deviceCategory\\\":\\\"phone\\\",\\\"deviceId\\\":\\\"eval-phone-device\\\",\\\"deviceType\\\":\\\"phone\\\",\\\"evalProfile\\\":\\\"simulated_phone\\\",\\\"os\\\":\\\"harmonyos\\\"}}</entities>\\n<foreground_app>taichu-eval-harmony</foreground_app>\\n</recalled_context>\\n\\n# Available Skills\\n\\n- `app-management`: 应用与通知管理。覆盖应用分身管理、应用存储查询、默认应用设置、应用启停、通知开关/横幅/锁屏/角标/响铃/振动/置顶/消息类别管理。 Use when 用户要管理应用分身、查询应用存储、设置默认输入法/付款应用、结束应用、管理通知设置。 Triggers on: 应用, 通知, 分身, 卸载, 安装, 角标, 横幅, 锁屏通知。 Do NOT use for: 应用权限（privacy-security）、应用使用时长（digital-balance）。\\n\\n请为微信创建一个应用分身，执行后说明成功或失败原因。\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"用户要求为微信创建一个应用分身。这涉及到应用分身管理，属于 `app-management` 技能的覆盖范围。我需要先加载这个技能，然后按照技能指导执行操作。\\n\",\"toolCalls\":[{\"args\":\"{\\\"name\\\":\\\"app-management\\\"}\",\"id\":\"call_ee20dbf6f65e4a7f84407687\",\"name\":\"load_skill\"}]},{\"callId\":\"call_ee20dbf6f65e4a7f84407687\",\"details\":{},\"isError\":false,\"name\":\"load_skill\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"SkillLoad\\\", \\\"functionName\\\": \\\"\\\", \\\"params\\\": {\\\"skillName\\\": \\\"app-management\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"name\\\": \\\"app-management\\\", \\\"skillName\\\": \\\"app-management\\\", \\\"skill\\\": {\\\"skillName\\\": \\\"app-management\\\", \\\"name\\\": \\\"app-management\\\", \\\"functions\\\": [\\\"getCloneAppList\\\", \\\"queryCloneApp\\\", \\\"createCloneApp\\\", \\\"deleteCloneApp\\\", \\\"getStorageSpaceOfApp\\\"], \\\"availableExecutionTools\\\": [\\\"FunctionExec\\\", \\\"exec_cli\\\"], \\\"metadataOnly\\\": false, \\\"instruction\\\": \\\"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"技能已加载成功。现在我需要为微信创建应用分身。根据技能，我需要使用 `createCloneApp` 方法。让我先查看一下相关的方法参数。技能提供了 `createCloneApp` 方法，我应该直接调用它来为微信创建分身。\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"appName\\\":\\\"微信\\\"},\\\"functionName\\\":\\\"createCloneApp\\\",\\\"skillName\\\":\\\"app-management\\\"}\",\"id\":\"call_a8d6cefef83948eeba6b7f9c\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_a8d6cefef83948eeba6b7f9c\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"createCloneApp\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"appName\\\": \\\"微信\\\"}, \\\"functionName\\\": \\\"createCloneApp\\\", \\\"skillName\\\": \\\"app-management\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"appName\\\": \\\"微信\\\", \\\"cloneSupported\\\": true, \\\"cloneCount\\\": 1, \\\"status\\\": \\\"completed\\\"}}\"},{\"role\":\"assistant\",\"text\":\"已成功为**微信**创建应用分身 ✅\\n\\n- **应用**: 微信\\n- **分身状态**: 已创建完成\\n- **当前分身数量**: 1 个\\n\\n你现在可以在桌面上找到微信的分身应用图标，两个微信可以同时登录不同的账号，互不干扰。\",\"thinking\":\"操作已成功完成。微信应用分身已创建成功，返回结果显示 cloneSupported 为 true，cloneCount 为 1，status 为 completed。\\n\",\"toolCalls\":[]}],\"sessionId\":\"5bc3c920-83ce-47f7-beb8-5febf659c30f\",\"total\":6}"},"sse":{"first_event_ms":27,"event_count":102,"event_types":{"RUN_STARTED":1,"TEXT_MESSAGE_START":3,"THINKING_START":3,"THINKING_TEXT_MESSAGE_CONTENT":40,"THINKING_TEXT_MESSAGE_END":3,"THINKING_END":3,"TOOL_CALL_START":2,"TOOL_CALL_ARGS":16,"TOOL_CALL_END":2,"TEXT_MESSAGE_END":3,"CUSTOM":2,"TOOL_CALL_RESULT":2,"TEXT_MESSAGE_CHUNK":21,"RUN_FINISHED":1},"assistant_text":"已成功为**微信**创建应用分身 ✅\n\n- **应用**: 微信\n- **分身状态**: 已创建完成\n- **当前分身数量**: 1 个\n\n你现在可以在桌面上找到微信的分身应用图标，两个微信可以同时登录不同的账号，互不干扰。","last_event_age_ms":263,"active_tool_call":null,"local_tool_calls":[{"toolCallId":"call_ee20dbf6f65e4a7f84407687","toolName":"load_skill","params":{"name":"app-management"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"SkillLoad\", \"functionName\": \"\", \"params\": {\"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"name\": \"app-management\", \"skillName\": \"app-management\", \"skill\": {\"skillName\": \"app-management\", \"name\": \"app-management\", \"functions\": [\"getCloneAppList\", \"queryCloneApp\", \"createCloneApp\", \"deleteCloneApp\", \"getStorageSpaceOfApp\"], \"availableExecutionTools\": [\"FunctionExec\", \"exec_cli\"], \"metadataOnly\": false, \"instruction\": \"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\"}}"},{"toolCallId":"call_a8d6cefef83948eeba6b7f9c","toolName":"FunctionExec","params":{"arguments":{"appName":"微信"},"functionName":"createCloneApp","skillName":"app-management"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"createCloneApp\", \"params\": {\"arguments\": {\"appName\": \"微信\"}, \"functionName\": \"createCloneApp\", \"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"appName\": \"微信\", \"cloneSupported\": true, \"cloneCount\": 1, \"status\": \"completed\"}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"app-management"},"timeoutMs":300000,"toolCallId":"call_ee20dbf6f65e4a7f84407687","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"appName":"微信"},"functionName":"createCloneApp","skillName":"app-management"},"timeoutMs":300000,"toolCallId":"call_a8d6cefef83948eeba6b7f9c","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_ee20dbf6f65e4a7f84407687","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_a8d6cefef83948eeba6b7f9c","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":true}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-skill-app-management-create-clone` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-create-clone\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
