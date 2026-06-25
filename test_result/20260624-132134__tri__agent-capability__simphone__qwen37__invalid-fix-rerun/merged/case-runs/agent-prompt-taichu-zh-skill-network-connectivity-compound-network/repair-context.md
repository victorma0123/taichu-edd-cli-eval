# Repair Context: agent-prompt-taichu-zh-skill-network-connectivity-compound-network

- Status: `FAIL`
- Case name: taichu shared prompt: zh-skill-network-connectivity-compound-network
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `14.581`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-skill-network-connectivity-compound-network --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.830763 | Composite execution efficiency from latency, planning overhead, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.661525 | Latency graded continuously: total_latency_ms=14440, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.705; first_frame_ms=14440, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.618; average=0.662. |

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
\\"availableExecutionTools\\\": [\\\"FunctionExec\\\", \\\"exec_cli\\\"], \\\"metadataOnly\\\": false, \\\"instruction\\\": \\\"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"Now I need to execute two operations:\\n1. Turn off mobile data\\n2. Turn on Wi-Fi\\n\\nLet me look at the skill functions available. The skill loaded with functions `FunctionExec` and `exec_cli`. I need to figure out the specific method names. Based on the skill description about network connectivity, I should use FunctionExec to call the appropriate methods.\\n\\nLet me try to execute both operations. Based on the skill name \\\"network-connectivity-new\\\" and the description covering mobile data and Wi-Fi toggle, I'll try calling the relevant functions.\\n\\nLet me try both operations in parallel since they're independent.\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"action\\\":\\\"disable\\\"},\\\"functionName\\\":\\\"setMobileData\\\",\\\"skillName\\\":\\\"network-connectivity-new\\\"}\",\"id\":\"call_98230ac670714b588c4ac95b\",\"name\":\"FunctionExec\"},{\"args\":\"{\\\"arguments\\\":{\\\"action\\\":\\\"enable\\\"},\\\"functionName\\\":\\\"setWifi\\\",\\\"skillName\\\":\\\"network-connectivity-new\\\"}\",\"id\":\"call_6c6c87deae844040be14bce4\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_98230ac670714b588c4ac95b\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"setMobileData\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"action\\\": \\\"disable\\\"}, \\\"functionName\\\": \\\"setMobileData\\\", \\\"skillName\\\": \\\"network-connectivity-new\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"status\\\": \\\"completed\\\", \\\"tool\\\": \\\"setMobileData\\\", \\\"action\\\": \\\"\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"action\\\": \\\"disable\\\"}, \\\"functionName\\\": \\\"setMobileData\\\", \\\"skillName\\\": \\\"network-connectivity-new\\\"}, \\\"summary\\\": \\\"Simulated phone tool execution completed.\\\"}}\"},{\"callId\":\"call_6c6c87deae844040be14bce4\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"setWifi\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"action\\\": \\\"enable\\\"}, \\\"functionName\\\": \\\"setWifi\\\", \\\"skillName\\\": \\\"network-connectivity-new\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"status\\\": \\\"completed\\\", \\\"tool\\\": \\\"setWifi\\\", \\\"action\\\": \\\"\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"action\\\": \\\"enable\\\"}, \\\"functionName\\\": \\\"setWifi\\\", \\\"skillName\\\": \\\"network-connectivity-new\\\"}, \\\"summary\\\": \\\"Simulated phone tool execution completed.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"两步都已完成：\\n\\n1. **关闭移动数据** ✅ 成功\\n2. **打开 Wi-Fi** ✅ 成功\",\"thinking\":\"Both operations returned `ok: true` and `status: completed`. Let me report the results to the user.\\n\",\"toolCalls\":[]}],\"sessionId\":\"938d1b84-6677-4bdb-bd84-0d8ca5b07f20\",\"total\":7}"},"sse":{"first_event_ms":26,"event_count":123,"event_types":{"RUN_STARTED":1,"TEXT_MESSAGE_START":3,"THINKING_START":3,"THINKING_TEXT_MESSAGE_CONTENT":61,"THINKING_TEXT_MESSAGE_END":3,"THINKING_END":3,"TOOL_CALL_START":3,"TOOL_CALL_ARGS":26,"TOOL_CALL_END":3,"TEXT_MESSAGE_END":3,"CUSTOM":3,"TOOL_CALL_RESULT":3,"TEXT_MESSAGE_CHUNK":7,"RUN_FINISHED":1},"assistant_text":"两步都已完成：\n\n1. **关闭移动数据** ✅ 成功\n2. **打开 Wi-Fi** ✅ 成功","last_event_age_ms":185,"active_tool_call":null,"local_tool_calls":[{"toolCallId":"call_a5da7d2bfbe34f2fa1af6aba","toolName":"load_skill","params":{"name":"network-connectivity-new"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"SkillLoad\", \"functionName\": \"\", \"params\": {\"skillName\": \"network-connectivity-new\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"name\": \"network-connectivity-new\", \"skillName\": \"network-connectivity-new\", \"skill\": {\"skillName\": \"network-connectivity-new\", \"name\": \"network-connectivity-new\", \"functions\": [\"FunctionExec\", \"exec_cli\"], \"availableExecutionTools\": [\"FunctionExec\", \"exec_cli\"], \"metadataOnly\": false, \"instruction\": \"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\"}}"},{"toolCallId":"call_98230ac670714b588c4ac95b","toolName":"FunctionExec","params":{"arguments":{"action":"disable"},"functionName":"setMobileData","skillName":"network-connectivity-new"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"setMobileData\", \"params\": {\"arguments\": {\"action\": \"disable\"}, \"functionName\": \"setMobileData\", \"skillName\": \"network-connectivity-new\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"status\": \"completed\", \"tool\": \"setMobileData\", \"action\": \"\", \"params\": {\"arguments\": {\"action\": \"disable\"}, \"functionName\": \"setMobileData\", \"skillName\": \"network-connectivity-new\"}, \"summary\": \"Simulated phone tool execution completed.\"}}"},{"toolCallId":"call_6c6c87deae844040be14bce4","toolName":"FunctionExec","params":{"arguments":{"action":"enable"},"functionName":"setWifi","skillName":"network-connectivity-new"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"setWifi\", \"params\": {\"arguments\": {\"action\": \"enable\"}, \"functionName\": \"setWifi\", \"skillName\": \"network-connectivity-new\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"status\": \"completed\", \"tool\": \"setWifi\", \"action\": \"\", \"params\": {\"arguments\": {\"action\": \"enable\"}, \"functionName\": \"setWifi\", \"skillName\": \"network-connectivity-new\"}, \"summary\": \"Simulated phone tool execution completed.\"}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"network-connectivity-new"},"timeoutMs":300000,"toolCallId":"call_a5da7d2bfbe34f2fa1af6aba","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"action":"disable"},"functionName":"setMobileData","skillName":"network-connectivity-new"},"timeoutMs":300000,"toolCallId":"call_98230ac670714b588c4ac95b","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"action":"enable"},"functionName":"setWifi","skillName":"network-connectivity-new"},"timeoutMs":300000,"toolCallId":"call_6c6c87deae844040be14bce4","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_a5da7d2bfbe34f2fa1af6aba","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_98230ac670714b588c4ac95b","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_6c6c87deae844040be14bce4","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":true}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-skill-network-connectivity-compound-network` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-network-connectivity-compound-network\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
