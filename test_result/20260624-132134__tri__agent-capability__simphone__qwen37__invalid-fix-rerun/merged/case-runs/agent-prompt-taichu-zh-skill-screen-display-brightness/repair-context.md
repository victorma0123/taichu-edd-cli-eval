# Repair Context: agent-prompt-taichu-zh-skill-screen-display-brightness

- Status: `FAIL`
- Case name: taichu shared prompt: zh-skill-screen-display-brightness
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `14.089`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-skill-screen-display-brightness --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `tool_accuracy` | 0.9 | Benchmark tool trace scoring: expected_groups=['setSettingSeekBar'], observed=['setSettingSeekBar', 'getSettingSeekBar'], matched=['setSettingSeekBar'], matched_groups=['setSettingSeekBar'], required_missing=[], optional_missing=[], unexpected=['getSettingSeekBar'], forbidden_hit=[], selection=1.000, args=1.000, success=1.000, unexpected_penalty=0.100, forbidden_penalty=0.000. |
| `engineering_efficiency` | 0.838312 | Composite execution efficiency from latency, planning overhead, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.676623 | Latency graded continuously: total_latency_ms=13945, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.720; first_frame_ms=13945, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.633; average=0.677. |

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
 Triggers on: 亮度, 深色模式, 护眼模式, 字体, 字重, 显示大小, 刷新率, 色温, 休眠, 手电筒, 屏幕朗读. Do NOT use for: 音量与播放控制(audio-media)、省电模式(power-battery)、网络开关(network-connectivity)、闹钟与日程(time-manager)。\\n\\n请把屏幕亮度调到 30%，并确认最终亮度。\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"用户要求将屏幕亮度调到30%，并确认最终亮度。这匹配 `screen-display` 技能。让我先加载这个技能。\",\"toolCalls\":[{\"args\":\"{\\\"name\\\":\\\"screen-display\\\"}\",\"id\":\"call_e09cb435bc05422d895b7561\",\"name\":\"load_skill\"}]},{\"callId\":\"call_e09cb435bc05422d895b7561\",\"details\":{},\"isError\":false,\"name\":\"load_skill\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"SkillLoad\\\", \\\"functionName\\\": \\\"\\\", \\\"params\\\": {\\\"skillName\\\": \\\"screen-display\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"name\\\": \\\"screen-display\\\", \\\"skillName\\\": \\\"screen-display\\\", \\\"skill\\\": {\\\"skillName\\\": \\\"screen-display\\\", \\\"name\\\": \\\"screen-display\\\", \\\"functions\\\": [\\\"setSettingSeekBar\\\", \\\"getSettingSeekBar\\\", \\\"setSettingSwitch\\\", \\\"getSettingStatus\\\"], \\\"availableExecutionTools\\\": [\\\"FunctionExec\\\", \\\"exec_cli\\\"], \\\"metadataOnly\\\": false, \\\"instruction\\\": \\\"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\\\"}}\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"技能已加载。用户要求将屏幕亮度调到30%。根据技能，我需要使用 `setSettingSeekBar` 来设置亮度，然后用 `getSettingSeekBar` 来确认最终亮度。\\n\\n先设置亮度到30%，然后再查询确认。\\n\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"setting\\\":\\\"brightness\\\",\\\"value\\\":30},\\\"functionName\\\":\\\"setSettingSeekBar\\\",\\\"skillName\\\":\\\"screen-display\\\"}\",\"id\":\"call_cfc8d67d26bc475eb71d4e7b\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_cfc8d67d26bc475eb71d4e7b\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"setSettingSeekBar\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"setting\\\": \\\"brightness\\\", \\\"value\\\": 30}, \\\"functionName\\\": \\\"setSettingSeekBar\\\", \\\"skillName\\\": \\\"screen-display\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"setting\\\": \\\"brightness\\\", \\\"valuePercent\\\": 30, \\\"status\\\": \\\"set\\\"}}\"},{\"role\":\"assistant\",\"text\":\"\",\"thinking\":\"亮度已设置为30%。现在查询确认最终亮度。\",\"toolCalls\":[{\"args\":\"{\\\"arguments\\\":{\\\"setting\\\":\\\"brightness\\\"},\\\"functionName\\\":\\\"getSettingSeekBar\\\",\\\"skillName\\\":\\\"screen-display\\\"}\",\"id\":\"call_31413824864d4c59befe7157\",\"name\":\"FunctionExec\"}]},{\"callId\":\"call_31413824864d4c59befe7157\",\"details\":{},\"isError\":false,\"name\":\"FunctionExec\",\"role\":\"toolResult\",\"text\":\"{\\\"evalProfile\\\": \\\"simulated_phone\\\", \\\"deviceId\\\": \\\"eval-phone-device\\\", \\\"deviceType\\\": \\\"phone\\\", \\\"os\\\": \\\"harmonyos\\\", \\\"tool\\\": \\\"FunctionExec\\\", \\\"functionName\\\": \\\"getSettingSeekBar\\\", \\\"params\\\": {\\\"arguments\\\": {\\\"setting\\\": \\\"brightness\\\"}, \\\"functionName\\\": \\\"getSettingSeekBar\\\", \\\"skillName\\\": \\\"screen-display\\\"}, \\\"ok\\\": true, \\\"note\\\": \\\"Deterministic benchmark stub. No physical phone was changed.\\\", \\\"result\\\": {\\\"setting\\\": \\\"brightness\\\", \\\"valuePercent\\\": 30, \\\"status\\\": \\\"queried\\\"}}\"},{\"role\":\"assistant\",\"text\":\"已完成！屏幕亮度已调到 **30%**，查询确认当前亮度确实是 **30%**。\",\"thinking\":\"已完成设置和确认。亮度已成功调到30%。\",\"toolCalls\":[]}],\"sessionId\":\"ad2e0eaf-8908-403f-82b9-2f08e5fe5b62\",\"total\":8}"},"sse":{"first_event_ms":3,"event_count":102,"event_types":{"RUN_STARTED":1,"TEXT_MESSAGE_START":4,"THINKING_START":4,"THINKING_TEXT_MESSAGE_CONTENT":35,"THINKING_TEXT_MESSAGE_END":4,"THINKING_END":4,"TOOL_CALL_START":3,"TOOL_CALL_ARGS":26,"TOOL_CALL_END":3,"TEXT_MESSAGE_END":4,"CUSTOM":3,"TOOL_CALL_RESULT":3,"TEXT_MESSAGE_CHUNK":7,"RUN_FINISHED":1},"assistant_text":"已完成！屏幕亮度已调到 **30%**，查询确认当前亮度确实是 **30%**。","last_event_age_ms":464,"active_tool_call":null,"local_tool_calls":[{"toolCallId":"call_e09cb435bc05422d895b7561","toolName":"load_skill","params":{"name":"screen-display"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"SkillLoad\", \"functionName\": \"\", \"params\": {\"skillName\": \"screen-display\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"name\": \"screen-display\", \"skillName\": \"screen-display\", \"skill\": {\"skillName\": \"screen-display\", \"name\": \"screen-display\", \"functions\": [\"setSettingSeekBar\", \"getSettingSeekBar\", \"setSettingSwitch\", \"getSettingStatus\"], \"availableExecutionTools\": [\"FunctionExec\", \"exec_cli\"], \"metadataOnly\": false, \"instruction\": \"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\"}}"},{"toolCallId":"call_cfc8d67d26bc475eb71d4e7b","toolName":"FunctionExec","params":{"arguments":{"setting":"brightness","value":30},"functionName":"setSettingSeekBar","skillName":"screen-display"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"setSettingSeekBar\", \"params\": {\"arguments\": {\"setting\": \"brightness\", \"value\": 30}, \"functionName\": \"setSettingSeekBar\", \"skillName\": \"screen-display\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"setting\": \"brightness\", \"valuePercent\": 30, \"status\": \"set\"}}"},{"toolCallId":"call_31413824864d4c59befe7157","toolName":"FunctionExec","params":{"arguments":{"setting":"brightness"},"functionName":"getSettingSeekBar","skillName":"screen-display"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"getSettingSeekBar\", \"params\": {\"arguments\": {\"setting\": \"brightness\"}, \"functionName\": \"getSettingSeekBar\", \"skillName\": \"screen-display\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"setting\": \"brightness\", \"valuePercent\": 30, \"status\": \"queried\"}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"screen-display"},"timeoutMs":300000,"toolCallId":"call_e09cb435bc05422d895b7561","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"setting":"brightness","value":30},"functionName":"setSettingSeekBar","skillName":"screen-display"},"timeoutMs":300000,"toolCallId":"call_cfc8d67d26bc475eb71d4e7b","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"setting":"brightness"},"functionName":"getSettingSeekBar","skillName":"screen-display"},"timeoutMs":300000,"toolCallId":"call_31413824864d4c59befe7157","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_e09cb435bc05422d895b7561","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_cfc8d67d26bc475eb71d4e7b","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_31413824864d4c59befe7157","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":true}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-skill-screen-display-brightness` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: tool_accuracy, engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-screen-display-brightness\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
