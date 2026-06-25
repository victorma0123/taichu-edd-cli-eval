# Repair Context: agent-prompt-taichu-zh-skill-screen-display-brightness

- Status: `FAIL`
- Case name: taichu shared prompt: zh-skill-screen-display-brightness
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `13.744`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-skill-screen-display-brightness --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `tool_accuracy` | 0.9 | Benchmark tool trace scoring: expected_groups=['setSettingSeekBar'], observed=['setSettingSeekBar', 'getSettingSeekBar'], matched=['setSettingSeekBar'], matched_groups=['setSettingSeekBar'], required_missing=[], optional_missing=[], unexpected=['getSettingSeekBar'], forbidden_hit=[], selection=1.000, args=1.000, success=1.000, unexpected_penalty=0.100, forbidden_penalty=0.000. |
| `engineering_efficiency` | 0.759243 | Composite execution efficiency from latency, planning overhead, tokens=51933.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.687207 | Latency graded continuously: total_latency_ms=13598, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.730; first_frame_ms=13598, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.644; average=0.687. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "taichu",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "screen_display",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-screen-display-brightness",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
dataOnly\\\": false, \\\"instruction\\\": \\\"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"技能已加载。我需要：\\n1. 先用 `setSettingSeekBar` 将亮度设为 30%\\n2. 然后用 `getSettingSeekBar` 确认最终亮度\\n\\n让我先设置亮度。\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"settingName\\\":\\\"brightness\\\",\\\"value\\\":30},\\\"functionName\\\":\\\"setSettingSeekBar\\\",\\\"skillName\\\":\\\"screen-display\\\"}\",\"id\":\"call_4c22a28cc8384e83bebd1075\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_4c22a28cc8384e83bebd1075\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"setSettingSeekBar\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"settingName\\\": \\\"brightness\\\", \\\"value\\\": 30}, \\\"functionName\\\": \\\"setSettingSeekBar\\\", \\\"skillName\\\": \\\"screen-display\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"setting\\\": \\\"brightness\\\", \\\"valuePercent\\\": 30, \\\"status\\\": \\\"set\\\"}}\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"亮度已成功设置为30%。现在用 getSettingSeekBar 确认最终亮度。\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"settingName\\\":\\\"brightness\\\"},\\\"functionName\\\":\\\"getSettingSeekBar\\\",\\\"skillName\\\":\\\"screen-display\\\"}\",\"id\":\"call_f3c35eb789564c21ba526d23\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_f3c35eb789564c21ba526d23\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"getSettingSeekBar\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"settingName\\\": \\\"brightness\\\"}, \\\"functionName\\\": \\\"getSettingSeekBar\\\", \\\"skillName\\\": \\\"screen-display\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"setting\\\": \\\"brightness\\\", \\\"valuePercent\\\": 30, \\\"status\\\": \\\"queried\\\"}}\"},{\"role\":\"assistant\",\"text\":\"已完成！屏幕亮度已调到 **30%**，查询确认当前亮度值为 **30%**，设置生效。\",\"thinking\":\"亮度已成功设置为30%，并且查询确认当前亮度确实是30%。任务完成。\\n\",\"toolCalls\":[]}],\"sessionId\":\"b805472c-aa84-4f1c-ba04-5ea03c919d6e\",\"total\":8}"},"sse":{"first_event_ms":20,"event_count":107,"event_types":{"RUN_STARTED":1,"TEXT_MESSAGE_START":4,"THINKING_START":4,"THINKING_TEXT_MESSAGE_CONTENT":37,"THINKING_TEXT_MESSAGE_END":4,"THINKING_END":4,"TOOL_CALL_START":3,"TOOL_CALL_ARGS":29,"TOOL_CALL_END":3,"TEXT_MESSAGE_END":4,"CUSTOM":3,"TOOL_CALL_RESULT":3,"TEXT_MESSAGE_CHUNK":7,"RUN_FINISHED":1},"assistant_text":"已完成！屏幕亮度已调到 **30%**，查询确认当前亮度值为 **30%**，设置生效。","last_event_age_ms":58,"active_tool_call":null,"local_tool_calls":[{"toolCallId":"call_4ae2c57b66a04c1383724dfb","toolName":"load_skill","params":{"name":"screen-display"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"SkillLoad\", \"functionName\": \"\", \"params\": {\"skillName\": \"screen-display\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"name\": \"screen-display\", \"skillName\": \"screen-display\", \"skill\": {\"skillName\": \"screen-display\", \"name\": \"screen-display\", \"functions\": [\"setSettingSeekBar\", \"getSettingSeekBar\", \"setSettingSwitch\", \"getSettingStatus\"], \"availableExecutionTools\": [\"FunctionExec\", \"exec_cli\"], \"metadataOnly\": false, \"instruction\": \"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\"}}"},{"toolCallId":"call_4c22a28cc8384e83bebd1075","toolName":"FunctionExec","params":{"skillName":"screen-display","functionName":"setSettingSeekBar","arguments":{"settingName":"brightness","value":30}},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"setSettingSeekBar\", \"params\": {\"arguments\": {\"settingName\": \"brightness\", \"value\": 30}, \"functionName\": \"setSettingSeekBar\", \"skillName\": \"screen-display\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"setting\": \"brightness\", \"valuePercent\": 30, \"status\": \"set\"}}"},{"toolCallId":"call_f3c35eb789564c21ba526d23","toolName":"FunctionExec","params":{"arguments":{"settingName":"brightness"},"functionName":"getSettingSeekBar","skillName":"screen-display"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"getSettingSeekBar\", \"params\": {\"arguments\": {\"settingName\": \"brightness\"}, \"functionName\": \"getSettingSeekBar\", \"skillName\": \"screen-display\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"setting\": \"brightness\", \"valuePercent\": 30, \"status\": \"queried\"}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"screen-display"},"timeoutMs":300000,"toolCallId":"call_4ae2c57b66a04c1383724dfb","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"settingName":"brightness","value":30},"functionName":"setSettingSeekBar","skillName":"screen-display"},"timeoutMs":300000,"toolCallId":"call_4c22a28cc8384e83bebd1075","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"settingName":"brightness"},"functionName":"getSettingSeekBar","skillName":"screen-display"},"timeoutMs":300000,"toolCallId":"call_f3c35eb789564c21ba526d23","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_4ae2c57b66a04c1383724dfb","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_4c22a28cc8384e83bebd1075","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_f3c35eb789564c21ba526d23","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":true},"token_usage":{"source":"taichu_session_history","estimated":false,"session_id":"b805472c-aa84-4f1c-ba04-5ea03c919d6e","api_calls":4,"prompt_tokens":51627,"completion_tokens":306,"total_tokens":51933,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_073139_b805472c.jsonl"]},"taichu_trace_usage":{"ok":true,"source":"taichu_session_history","session_id":"b805472c-aa84-4f1c-ba04-5ea03c919d6e","usage":{"source":"taichu_session_history","estimated":false,"session_id":"b805472c-aa84-4f1c-ba04-5ea03c919d6e","api_calls":4,"prompt_tokens":51627,"completion_tokens":306,"total_tokens":51933,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_073139_b805472c.jsonl"]},"fallback_from":"taichu_trace_api","trace_api_errors":["full: HTTP 404 ","my: HTTP 404 "]}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-skill-screen-display-brightness` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: tool_accuracy, engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
