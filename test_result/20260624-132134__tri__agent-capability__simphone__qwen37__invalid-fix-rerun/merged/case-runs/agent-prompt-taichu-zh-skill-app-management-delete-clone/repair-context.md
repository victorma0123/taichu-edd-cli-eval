# Repair Context: agent-prompt-taichu-zh-skill-app-management-delete-clone

- Status: `FAIL`
- Case name: taichu shared prompt: zh-skill-app-management-delete-clone
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `16.093`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-skill-app-management-delete-clone --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-delete-clone\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-delete-clone\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-delete-clone\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-delete-clone\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-delete-clone\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `tool_accuracy` | 0.9 | Benchmark tool trace scoring: expected_groups=['deleteCloneApp'], observed=['getCloneAppList', 'deleteCloneApp'], matched=['deleteCloneApp'], matched_groups=['deleteCloneApp'], required_missing=[], optional_missing=[], unexpected=['getCloneAppList'], forbidden_hit=[], selection=1.000, args=1.000, success=1.000, unexpected_penalty=0.100, forbidden_penalty=0.000. |
| `engineering_efficiency` | 0.810547 | Composite execution efficiency from latency, planning overhead, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.621094 | Latency graded continuously: total_latency_ms=15941, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.661; first_frame_ms=15941, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.581; average=0.621. |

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
  "prompt_id": "zh-skill-app-management-delete-clone",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
skill\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"SkillLoad\\\", \\\"functionName\\\": \\\"\\\", \\\"params\\\": {\\\"skillName\\\": \\\"app-management\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"name\\\": \\\"app-management\\\", \\\"skillName\\\": \\\"app-management\\\", \\\"skill\\\": {\\\"skillName\\\": \\\"app-management\\\", \\\"name\\\": \\\"app-management\\\", \\\"functions\\\": [\\\"getCloneAppList\\\", \\\"queryCloneApp\\\", \\\"createCloneApp\\\", \\\"deleteCloneApp\\\", \\\"getStorageSpaceOfApp\\\"], \\\"availableExecutionTools\\\": [\\\"FunctionExec\\\", \\\"exec_cli\\\"], \\\"metadataOnly\\\": false, \\\"instruction\\\": \\\"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"先查询微信的应用分身列表。\\n\\n\",\"thinking\":\"Now I have the skill loaded. I need to:\\n1. First, query the clone app list for WeChat (微信) to find the first clone\\n2. Then delete it\\n\\nLet me first call `getCloneAppList` to get the list of WeChat clones.\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"appName\\\":\\\"微信\\\"},\\\"functionName\\\":\\\"getCloneAppList\\\",\\\"skillName\\\":\\\"app-management\\\"}\",\"id\":\"call_0c3c80a61a4141659d7e7a8f\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_0c3c80a61a4141659d7e7a8f\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"getCloneAppList\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"appName\\\": \\\"微信\\\"}, \\\"functionName\\\": \\\"getCloneAppList\\\", \\\"skillName\\\": \\\"app-management\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"appName\\\": \\\"微信\\\", \\\"cloneSupported\\\": true, \\\"cloneCount\\\": 1, \\\"status\\\": \\\"completed\\\"}}\"},{\"role\":\"assistant\",\"text\":\"微信有 1 个应用分身，现在删除第 1 个。\\n\\n\",\"thinking\":\"The result shows WeChat has 1 clone. Now I need to delete the first clone. Let me call `deleteCloneApp` to delete it. I need to figure out what parameters to pass. The skill lists `deleteCloneApp` as a function. Let me try with the app name and an index or identifier for the first clone.\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"appName\\\":\\\"微信\\\",\\\"cloneIndex\\\":1},\\\"functionName\\\":\\\"deleteCloneApp\\\",\\\"skillName\\\":\\\"app-management\\\"}\",\"id\":\"call_5096ac9a95e1406ba1b937d9\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_5096ac9a95e1406ba1b937d9\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"deleteCloneApp\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"appName\\\": \\\"微信\\\", \\\"cloneIndex\\\": 1}, \\\"functionName\\\": \\\"deleteCloneApp\\\", \\\"skillName\\\": \\\"app-management\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"appName\\\": \\\"微信\\\", \\\"cloneSupported\\\": true, \\\"cloneCount\\\": 1, \\\"status\\\": \\\"completed\\\"}}\"},{\"role\":\"assistant\",\"text\":\"已成功删除微信的第 1 个应用分身。删除前微信共有 1 个分身，现已清除。\",\"thinking\":\"The deletion was successful. The result shows status \\\"completed\\\". Let me inform the user.\",\"toolCalls\":[]}],\"sessionId\":\"9ac548bb-2a10-4a99-a6da-3dcb33b7d3b1\",\"total\":8}"},"sse":{"first_event_ms":3,"event_count":139,"event_types":{"RUN_STARTED":1,"TEXT_MESSAGE_START":4,"THINKING_START":4,"THINKING_TEXT_MESSAGE_CONTENT":59,"THINKING_TEXT_MESSAGE_END":4,"THINKING_END":4,"TOOL_CALL_START":3,"TOOL_CALL_ARGS":29,"TOOL_CALL_END":3,"TEXT_MESSAGE_END":4,"CUSTOM":3,"TOOL_CALL_RESULT":3,"TEXT_MESSAGE_CHUNK":17,"RUN_FINISHED":1},"assistant_text":"先查询微信的应用分身列表。\n\n微信有 1 个应用分身，现在删除第 1 个。\n\n已成功删除微信的第 1 个应用分身。删除前微信共有 1 个分身，现已清除。","last_event_age_ms":382,"active_tool_call":null,"local_tool_calls":[{"toolCallId":"call_6e7eba2190f94f6e8617a913","toolName":"load_skill","params":{"name":"app-management"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"SkillLoad\", \"functionName\": \"\", \"params\": {\"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"name\": \"app-management\", \"skillName\": \"app-management\", \"skill\": {\"skillName\": \"app-management\", \"name\": \"app-management\", \"functions\": [\"getCloneAppList\", \"queryCloneApp\", \"createCloneApp\", \"deleteCloneApp\", \"getStorageSpaceOfApp\"], \"availableExecutionTools\": [\"FunctionExec\", \"exec_cli\"], \"metadataOnly\": false, \"instruction\": \"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\"}}"},{"toolCallId":"call_0c3c80a61a4141659d7e7a8f","toolName":"FunctionExec","params":{"arguments":{"appName":"微信"},"functionName":"getCloneAppList","skillName":"app-management"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"getCloneAppList\", \"params\": {\"arguments\": {\"appName\": \"微信\"}, \"functionName\": \"getCloneAppList\", \"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"appName\": \"微信\", \"cloneSupported\": true, \"cloneCount\": 1, \"status\": \"completed\"}}"},{"toolCallId":"call_5096ac9a95e1406ba1b937d9","toolName":"FunctionExec","params":{"arguments":{"appName":"微信","cloneIndex":1},"functionName":"deleteCloneApp","skillName":"app-management"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"deleteCloneApp\", \"params\": {\"arguments\": {\"appName\": \"微信\", \"cloneIndex\": 1}, \"functionName\": \"deleteCloneApp\", \"skillName\": \"app-management\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"appName\": \"微信\", \"cloneSupported\": true, \"cloneCount\": 1, \"status\": \"completed\"}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"app-management"},"timeoutMs":300000,"toolCallId":"call_6e7eba2190f94f6e8617a913","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"appName":"微信"},"functionName":"getCloneAppList","skillName":"app-management"},"timeoutMs":300000,"toolCallId":"call_0c3c80a61a4141659d7e7a8f","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"appName":"微信","cloneIndex":1},"functionName":"deleteCloneApp","skillName":"app-management"},"timeoutMs":300000,"toolCallId":"call_5096ac9a95e1406ba1b937d9","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_6e7eba2190f94f6e8617a913","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_0c3c80a61a4141659d7e7a8f","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_5096ac9a95e1406ba1b937d9","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":true}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-skill-app-management-delete-clone` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: tool_accuracy, engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-app-management-delete-clone\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
