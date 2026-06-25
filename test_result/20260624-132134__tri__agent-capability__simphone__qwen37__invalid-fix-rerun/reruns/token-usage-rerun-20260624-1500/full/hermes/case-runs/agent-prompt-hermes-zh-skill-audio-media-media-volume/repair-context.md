# Repair Context: agent-prompt-hermes-zh-skill-audio-media-media-volume

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-audio-media-media-volume
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `29.904`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-audio-media-media-volume --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-audio-media-media-volume\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-audio-media-media-volume\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-audio-media-media-volume\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-audio-media-media-volume\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-audio-media-media-volume\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.594809 | Composite execution efficiency from latency, planning overhead, tokens=19476.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.321797 | Latency graded continuously: total_latency_ms=29757, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.339; first_frame_ms=29757, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.305; average=0.322. |
| `agent_thresholds` | 0 | latency 0.32 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "audio_media",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-audio-media-media-volume",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
{"subject":"hermes","task_id":"zh-skill-audio-media-media-volume","eval_device_profile":{},"domain":"audio_media","task_complexity":"standard","language":"zh","benchmark_layer":"L2","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["audio-media"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"1940:1ecd04ebb540d3d9"},"openclaw_meta":{},"prompt":"请把媒体音量调到 40%，并确认当前媒体音量。","response":"已成功将媒体音量调整至40%。当前媒体音量已确认为40%。您的设备媒体音量现在设定在40%的水平，这个音量设置适用于音乐、视频和其他媒体内容的播放。如果您需要进一步调整媒体音量，请随时告知。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":29757,"first_frame_ms":29757,"duration_ms":29757,"plan_steps":2,"response_chars":95,"expected_response_min_chars":30,"expected_tools":["setVolume","getVolume"],"forbidden_tools":[],"allowed_capabilities":["audio-media"],"allowed_tool_groups":[{"name":"setVolume","equivalent_tools":["setVolume"],"required":true,"completion_semantics":"任一等价工具能满足该能力路径即可，不强制全部调用。"},{"name":"getVolume","equivalent_tools":["getVolume"],"required":true,"completion_semantics":"任一等价工具能满足该能力路径即可，不强制全部调用。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["媒体音量","40"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"getVolume","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"setVolume","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"getVolume","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"getVolume","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"setVolume","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":2,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":18492,"completion_tokens":984,"total_tokens":19476,"cached_tokens":8704},"tool_calls":[{"name":"getVolume","tool":"getVolume","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"setVolume","tool":"setVolume","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"getVolume","tool":"getVolume","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["媒体音量","40"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n已成功将媒体音量调整至40%。当前媒体音量已确认为40%。您的设备媒体音量现在设定在40%的水平，这个音量设置适用于音乐、视频和其他媒体内容的播放。如果您需要进一步调整媒体音量，请随时告知。\n\n\nsession_id: 20260624_151924_3cd04c","raw_output_chars":180,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":3,"prompt_tokens":18492,"completion_tokens":984,"total_tokens":19476,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":5581,"completion_tokens":528,"total_tokens":6109},{"call":2,"prompt_tokens":6360,"completion_tokens":62,"total_tokens":6422,"cached_tokens":4352,"cache_total_tokens":6360},{"call":3,"prompt_tokens":6551,"completion_tokens":394,"total_tokens":6945,"cached_tokens":4352,"cache_total_tokens":6551}],"cached_tokens":8704}},"hermes_tool_calls":[{"name":"getVolume","tool":"getVolume","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"setVolume","tool":"setVolume","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"getVolume","tool":"getVolume","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"audio-media","description":"音量与媒体控制。用于查询或调节铃声/媒体/通话/闹钟音量，切换静音/振动/响铃模式，播放音乐、暂停、切歌，或管理降噪模式与空间音频。","skillType":"instruction","runsOn":["phone"],"triggers":["媒体音量","40","media volume","audio","media"],"apiToolCount":0,"cliToolCount":0,"requiresConfirmation":false,"headings":["audio-media"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"getVolume","tool":"getVolume","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"setVolume","tool":"setVolume","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"getVolume","tool":"getVolume","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-audio-media-media-volume` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-audio-media-media-volume\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
