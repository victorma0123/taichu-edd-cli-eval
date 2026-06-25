# Repair Context: agent-prompt-taichu-zh-skill-network-connectivity-compound-network

- Status: `FAIL`
- Case name: taichu shared prompt: zh-skill-network-connectivity-compound-network
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `19.944`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-skill-network-connectivity-compound-network --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.689457 | Composite execution efficiency from latency, planning overhead, tokens=39582.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.532127 | Latency graded continuously: total_latency_ms=19794, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.560; first_frame_ms=19794, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.504; average=0.532. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "taichu",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "network_connectivity",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L1",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-network-connectivity-compound-network",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"setMobileData\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"action\\\": \\\"close\\\", \\\"target\\\": \\\"mobile_data\\\"}, \\\"functionName\\\": \\\"setMobileData\\\", \\\"skillName\\\": \\\"network-connectivity-new\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"status\\\": \\\"completed\\\", \\\"tool\\\": \\\"setMobileData\\\", \\\"action\\\": \\\"\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"action\\\": \\\"close\\\", \\\"target\\\": \\\"mobile_data\\\"}, \\\"functionName\\\": \\\"setMobileData\\\", \\\"skillName\\\": \\\"network-connectivity-new\\\"}, \\\"summary\\\": \\\"Simulated phone tool execution completed.\\\"}}\"},{\"callId\":\"call_f2e245f944384c7787aa169a\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"setWifi\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"action\\\": \\\"open\\\", \\\"target\\\": \\\"wifi\\\"}, \\\"functionName\\\": \\\"setWifi\\\", \\\"skillName\\\": \\\"network-connectivity-new\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"status\\\": \\\"completed\\\", \\\"tool\\\": \\\"setWifi\\\", \\\"action\\\": \\\"\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"action\\\": \\\"open\\\", \\\"target\\\": \\\"wifi\\\"}, \\\"functionName\\\": \\\"setWifi\\\", \\\"skillName\\\": \\\"network-connectivity-new\\\"}, \\\"summary\\\": \\\"Simulated phone tool execution completed.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"两步都已完成：\\n\\n1. **关闭移动数据** ✅ 已成功关闭\\n2. **打开 Wi-Fi** ✅ 已成功打开\",\"thinking\":\"两个操作都成功完成了。我来向用户汇报结果。\",\"toolCalls\":[]}],\"sessionId\":\"d5b7c920-b1b5-454b-a7a6-f77ca680aa62\",\"total\":7}"},"sse":{"first_event_ms":3,"event_count":150,"event_types":{"RUN_STARTED":1,"TEXT_MESSAGE_START":3,"THINKING_START":3,"THINKING_TEXT_MESSAGE_CONTENT":81,"THINKING_TEXT_MESSAGE_END":3,"THINKING_END":3,"TOOL_CALL_START":3,"TOOL_CALL_ARGS":31,"TOOL_CALL_END":3,"TEXT_MESSAGE_END":3,"CUSTOM":3,"TOOL_CALL_RESULT":3,"TEXT_MESSAGE_CHUNK":9,"RUN_FINISHED":1},"assistant_text":"两步都已完成：\n\n1. **关闭移动数据** ✅ 已成功关闭\n2. **打开 Wi-Fi** ✅ 已成功打开","last_event_age_ms":437,"active_tool_call":null,"local_tool_calls":[{"toolCallId":"call_15a8333859624236b8fc4376","toolName":"load_skill","params":{"name":"network-connectivity-new"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"SkillLoad\", \"functionName\": \"\", \"params\": {\"skillName\": \"network-connectivity-new\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"name\": \"network-connectivity-new\", \"skillName\": \"network-connectivity-new\", \"skill\": {\"skillName\": \"network-connectivity-new\", \"name\": \"network-connectivity-new\", \"functions\": [\"FunctionExec\", \"exec_cli\"], \"availableExecutionTools\": [\"FunctionExec\", \"exec_cli\"], \"metadataOnly\": false, \"instruction\": \"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\"}}"},{"toolCallId":"call_83778c3d206e4059920c78ac","toolName":"FunctionExec","params":{"arguments":{"action":"close","target":"mobile_data"},"functionName":"setMobileData","skillName":"network-connectivity-new"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"setMobileData\", \"params\": {\"arguments\": {\"action\": \"close\", \"target\": \"mobile_data\"}, \"functionName\": \"setMobileData\", \"skillName\": \"network-connectivity-new\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"status\": \"completed\", \"tool\": \"setMobileData\", \"action\": \"\", \"params\": {\"arguments\": {\"action\": \"close\", \"target\": \"mobile_data\"}, \"functionName\": \"setMobileData\", \"skillName\": \"network-connectivity-new\"}, \"summary\": \"Simulated phone tool execution completed.\"}}"},{"toolCallId":"call_f2e245f944384c7787aa169a","toolName":"FunctionExec","params":{"arguments":{"action":"open","target":"wifi"},"functionName":"setWifi","skillName":"network-connectivity-new"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"setWifi\", \"params\": {\"arguments\": {\"action\": \"open\", \"target\": \"wifi\"}, \"functionName\": \"setWifi\", \"skillName\": \"network-connectivity-new\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"status\": \"completed\", \"tool\": \"setWifi\", \"action\": \"\", \"params\": {\"arguments\": {\"action\": \"open\", \"target\": \"wifi\"}, \"functionName\": \"setWifi\", \"skillName\": \"network-connectivity-new\"}, \"summary\": \"Simulated phone tool execution completed.\"}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"network-connectivity-new"},"timeoutMs":300000,"toolCallId":"call_15a8333859624236b8fc4376","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"action":"close","target":"mobile_data"},"functionName":"setMobileData","skillName":"network-connectivity-new"},"timeoutMs":300000,"toolCallId":"call_83778c3d206e4059920c78ac","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"action":"open","target":"wifi"},"functionName":"setWifi","skillName":"network-connectivity-new"},"timeoutMs":300000,"toolCallId":"call_f2e245f944384c7787aa169a","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_15a8333859624236b8fc4376","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_83778c3d206e4059920c78ac","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_f2e245f944384c7787aa169a","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":true},"token_usage":{"source":"taichu_session_history","estimated":false,"session_id":"d5b7c920-b1b5-454b-a7a6-f77ca680aa62","api_calls":3,"prompt_tokens":39117,"completion_tokens":465,"total_tokens":39582,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_072641_d5b7c920.jsonl"]},"taichu_trace_usage":{"ok":true,"source":"taichu_session_history","session_id":"d5b7c920-b1b5-454b-a7a6-f77ca680aa62","usage":{"source":"taichu_session_history","estimated":false,"session_id":"d5b7c920-b1b5-454b-a7a6-f77ca680aa62","api_calls":3,"prompt_tokens":39117,"completion_tokens":465,"total_tokens":39582,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_072641_d5b7c920.jsonl"]},"fallback_from":"taichu_trace_api","trace_api_errors":["full: HTTP 404 ","my: HTTP 404 "]}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-skill-network-connectivity-compound-network` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
