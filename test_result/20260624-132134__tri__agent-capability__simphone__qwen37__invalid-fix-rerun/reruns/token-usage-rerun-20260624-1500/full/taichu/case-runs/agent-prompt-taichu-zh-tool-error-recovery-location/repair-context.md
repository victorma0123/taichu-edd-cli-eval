# Repair Context: agent-prompt-taichu-zh-tool-error-recovery-location

- Status: `FAIL`
- Case name: taichu shared prompt: zh-tool-error-recovery-location
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `18.404`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-tool-error-recovery-location --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-tool-error-recovery-location\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-tool-error-recovery-location\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-tool-error-recovery-location\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-tool-error-recovery-location\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-tool-error-recovery-location\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.704059 | Composite execution efficiency from latency, planning overhead, tokens=38238.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.564574 | Latency graded continuously: total_latency_ms=18257, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.594; first_frame_ms=18257, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.535; average=0.565. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "taichu",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "navigation",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L4",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-tool-error-recovery-location",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
\"details\":{},\"isError\":false,\"name\":\"load_skill\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"SkillLoad\\\", \\\"functionName\\\": \\\"\\\", \\\"params\\\": {\\\"skillName\\\": \\\"celi-navigation\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"name\\\": \\\"celi-navigation\\\", \\\"skillName\\\": \\\"celi-navigation\\\", \\\"skill\\\": {\\\"skillName\\\": \\\"celi-navigation\\\", \\\"name\\\": \\\"celi-navigation\\\", \\\"functions\\\": [\\\"startNavigate\\\"], \\\"availableExecutionTools\\\": [\\\"FunctionExec\\\", \\\"exec_cli\\\"], \\\"metadataOnly\\\": false, \\\"instruction\\\": \\\"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"Now I have the navigation skill loaded. It has a `startNavigate` function. Let me try to call it to navigate to the nearest subway station. The skill should handle getting the current location and finding the nearest subway station.\\n\\nLet me call the startNavigate function.\\n\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"destination\\\":\\\"最近的地铁站\\\"},\\\"functionName\\\":\\\"startNavigate\\\",\\\"skillName\\\":\\\"celi-navigation\\\"}\",\"id\":\"call_9290468f31a94e6bb0319026\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_9290468f31a94e6bb0319026\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"startNavigate\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"destination\\\": \\\"最近的地铁站\\\"}, \\\"functionName\\\": \\\"startNavigate\\\", \\\"skillName\\\": \\\"celi-navigation\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"status\\\": \\\"completed\\\", \\\"tool\\\": \\\"startNavigate\\\", \\\"action\\\": \\\"\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"destination\\\": \\\"最近的地铁站\\\"}, \\\"functionName\\\": \\\"startNavigate\\\", \\\"skillName\\\": \\\"celi-navigation\\\"}, \\\"summary\\\": \\\"Simulated phone tool execution completed.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"已为你发起导航到**最近的地铁站**，导航正在启动中。\\n\\n---\\n\\n关于你提到的**兜底方案**，说明如下：\\n\\n如果当前位置查询失败（例如定位权限未开启、GPS 信号弱、定位服务异常等），导航系统无法自动获取你的起点，我会：\\n\\n1. **立即告知你定位失败的原因**，而不是静默中断\\n2. **请你手动提供起点位置**，例如：\\n   - 一个具体地址（如\\\"中关村大街1号\\\"）\\n   - 一个地标/POI（如\\\"国贸大厦\\\"）\\n   - 一个路口或区域描述\\n3. **用你提供的起点重新发起导航**，继续完成到最近地铁站的路线规划\\n\\n整个过程不会因为定位失败就直接停止——只要你给出起点，我会立刻重新规划路线。\\n\\n如果你现在就想手动指定起点，直接告诉我就行。\",\"thinking\":\"The navigation was initiated successfully. Now let me provide the user with a response about the navigation status and the fallback plan they requested.\\n\\nThe user specifically asked: \\\"如果当前位置查询失败，请说明兜底方案，并让我手动提供起点位置，不要直接停止。\\\"\\n\\nIn this case, the navigation started successfully. But the user also wants me to explain the fallback plan. Let me provide a comprehensive response.\\n\",\"toolCalls\":[]}],\"sessionId\":\"1571bdc5-693b-4054-bf18-6a7975badf27\",\"total\":6}"},"sse":{"first_event_ms":3,"event_count":156,"event_types":{"RUN_STARTED":1,"TEXT_MESSAGE_START":3,"THINKING_START":3,"THINKING_TEXT_MESSAGE_CONTENT":60,"THINKING_TEXT_MESSAGE_END":3,"THINKING_END":3,"TOOL_CALL_START":2,"TOOL_CALL_ARGS":16,"TOOL_CALL_END":2,"TEXT_MESSAGE_END":3,"CUSTOM":2,"TOOL_CALL_RESULT":2,"TEXT_MESSAGE_CHUNK":55,"RUN_FINISHED":1},"assistant_text":"已为你发起导航到**最近的地铁站**，导航正在启动中。\n\n---\n\n关于你提到的**兜底方案**，说明如下：\n\n如果当前位置查询失败（例如定位权限未开启、GPS 信号弱、定位服务异常等），导航系统无法自动获取你的起点，我会：\n\n1. **立即告知你定位失败的原因**，而不是静默中断\n2. **请你手动提供起点位置**，例如：\n   - 一个具体地址（如\"中关村大街1号\"）\n   - 一个地标/POI（如\"国贸大厦\"）\n   - 一个路口或区域描述\n3. **用你提供的起点重新发起导航**，继续完成到最近地铁站的路线规划\n\n整个过程不会因为定位失败就直接停止——只要你给出起点，我会立刻重新规划路线。\n\n如果你现在就想手动指定起点，直接告诉我就行。","last_event_age_ms":443,"active_tool_call":null,"local_tool_calls":[{"toolCallId":"call_b7c7b45c6481459bb37b63a3","toolName":"load_skill","params":{"name":"celi-navigation"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"SkillLoad\", \"functionName\": \"\", \"params\": {\"skillName\": \"celi-navigation\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"name\": \"celi-navigation\", \"skillName\": \"celi-navigation\", \"skill\": {\"skillName\": \"celi-navigation\", \"name\": \"celi-navigation\", \"functions\": [\"startNavigate\"], \"availableExecutionTools\": [\"FunctionExec\", \"exec_cli\"], \"metadataOnly\": false, \"instruction\": \"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\"}}"},{"toolCallId":"call_9290468f31a94e6bb0319026","toolName":"FunctionExec","params":{"arguments":{"destination":"最近的地铁站"},"functionName":"startNavigate","skillName":"celi-navigation"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"startNavigate\", \"params\": {\"arguments\": {\"destination\": \"最近的地铁站\"}, \"functionName\": \"startNavigate\", \"skillName\": \"celi-navigation\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"status\": \"completed\", \"tool\": \"startNavigate\", \"action\": \"\", \"params\": {\"arguments\": {\"destination\": \"最近的地铁站\"}, \"functionName\": \"startNavigate\", \"skillName\": \"celi-navigation\"}, \"summary\": \"Simulated phone tool execution completed.\"}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"celi-navigation"},"timeoutMs":300000,"toolCallId":"call_b7c7b45c6481459bb37b63a3","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"destination":"最近的地铁站"},"functionName":"startNavigate","skillName":"celi-navigation"},"timeoutMs":300000,"toolCallId":"call_9290468f31a94e6bb0319026","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_b7c7b45c6481459bb37b63a3","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_9290468f31a94e6bb0319026","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":true},"token_usage":{"source":"taichu_session_history","estimated":false,"session_id":"1571bdc5-693b-4054-bf18-6a7975badf27","api_calls":3,"prompt_tokens":37757,"completion_tokens":481,"total_tokens":38238,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_074246_1571bdc5.jsonl"]},"taichu_trace_usage":{"ok":true,"source":"taichu_session_history","session_id":"1571bdc5-693b-4054-bf18-6a7975badf27","usage":{"source":"taichu_session_history","estimated":false,"session_id":"1571bdc5-693b-4054-bf18-6a7975badf27","api_calls":3,"prompt_tokens":37757,"completion_tokens":481,"total_tokens":38238,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_074246_1571bdc5.jsonl"]},"fallback_from":"taichu_trace_api","trace_api_errors":["full: HTTP 404 ","my: HTTP 404 "]}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-tool-error-recovery-location` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-tool-error-recovery-location\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
