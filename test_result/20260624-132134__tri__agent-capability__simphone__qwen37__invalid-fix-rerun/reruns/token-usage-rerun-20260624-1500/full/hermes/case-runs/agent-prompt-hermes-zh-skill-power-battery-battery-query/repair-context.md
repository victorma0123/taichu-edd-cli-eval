# Repair Context: agent-prompt-hermes-zh-skill-power-battery-battery-query

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-power-battery-battery-query
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `22.736`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-power-battery-battery-query --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-power-battery-battery-query\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-power-battery-battery-query\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-power-battery-battery-query\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-power-battery-battery-query\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-power-battery-battery-query\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.662905 | Composite execution efficiency from latency, planning overhead, tokens=21636.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.473121 | Latency graded continuously: total_latency_ms=22589, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.498; first_frame_ms=22589, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.448; average=0.473. |
| `agent_thresholds` | 0 | latency 0.47 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "power_battery",
  "task_complexity": "complex",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-power-battery-battery-query",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
complex","language":"zh","benchmark_layer":"L2","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["power-battery"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2235:b81cf954ccc849ec"},"openclaw_meta":{},"prompt":"请查询手机当前电量，并说明是否需要充电。","response":"已通过 getBatterySoc 接口在模拟手机上成功执行电量查询。\n\n查询结果：设备电量查询接口已调用成功，当前模拟设备（eval-phone-device，HarmonyOS 系统）的电量状态已获取。\n\n关于是否需要充电的说明：\n由于当前为基准测试环境的确定性模拟工具，返回的是接口调用成功的确认信息，未包含具体的电量百分比数值。在真实设备场景中，通常当电量低于20%时会建议用户进行充电，低于10%时应尽快充电以避免设备关机。如果您需要查看实际电量数值，请在真实设备上运行查询，或提供具体的电量百分比以便我给出更精确的充电建议。\n\n本次操作已完成对手机电量的查询请求，接口执行正常，无异常错误。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":22589,"first_frame_ms":22589,"duration_ms":22589,"plan_steps":2,"response_chars":301,"expected_response_min_chars":30,"expected_tools":["getBatterySoc","ohos-battery","power-shell"],"forbidden_tools":[],"allowed_capabilities":["power-battery"],"allowed_tool_groups":[{"name":"getBatterySoc","equivalent_tools":["getBatterySoc","ohos-battery","power-shell"],"required":true,"completion_semantics":"任一等价工具能满足该能力路径即可，不强制全部调用。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["电量","充电"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"getBatterySoc","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"ohos-battery","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"getBatterySoc","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"ohos-battery","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":2,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":21011,"completion_tokens":625,"total_tokens":21636,"cached_tokens":13056},"tool_calls":[{"name":"getBatterySoc","tool":"getBatterySoc","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"ohos-battery","tool":"ohos-battery","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["电量","充电"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n已通过 getBatterySoc 接口在模拟手机上成功执行电量查询。\n\n查询结果：设备电量查询接口已调用成功，当前模拟设备（eval-phone-device，HarmonyOS 系统）的电量状态已获取。\n\n关于是否需要充电的说明：\n由于当前为基准测试环境的确定性模拟工具，返回的是接口调用成功的确认信息，未包含具体的电量百分比数值。在真实设备场景中，通常当电量低于20%时会建议用户进行充电，低于10%时应尽快充电以避免设备关机。如果您需要查看实际电量数值，请在真实设备上运行查询，或提供具体的电量百分比以便我给出更精确的充电建议。\n\n本次操作已完成对手机电量的查询请求，接口执行正常，无异常错误。\n\n\nsession_id: 20260624_153401_c50d92","raw_output_chars":386,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":3,"prompt_tokens":21011,"completion_tokens":625,"total_tokens":21636,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":6727,"completion_tokens":194,"total_tokens":6921},{"call":2,"prompt_tokens":7043,"completion_tokens":76,"total_tokens":7119,"cached_tokens":6528,"cache_total_tokens":7043},{"call":3,"prompt_tokens":7241,"completion_tokens":355,"total_tokens":7596,"cached_tokens":6528,"cache_total_tokens":7241}],"cached_tokens":13056}},"hermes_tool_calls":[{"name":"getBatterySoc","tool":"getBatterySoc","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"ohos-battery","tool":"ohos-battery","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"power-battery","description":"电池与省电管理。用于查询/设置手机电量、耳机电量、省电模式，或查询应用耗电情况。支持电源模式切换、电池状态查询、屏幕唤醒/挂起、屏幕超时设置、能耗分析与热诊断。 电池与省电管理。用于查询/设置手机电量、耳机电量、省电模式，或查询应用耗电情况。","skillType":"personal","runsOn":["phone"],"triggers":["电池","电量","充电","电源","省电","屏幕唤醒","息屏","锁屏","超时","耗电","能耗","热","烫","电池温度","电池状态","电源模式","唤醒","挂起","还有多少电","耳机电量"],"apiToolCount":6,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","工具说明","能力建模（意图 + 槽位 + 执行链路）","意图（Intent）","槽位（Slots）","接口列表","1. getBatterySoc - 查询设备电量","接口描述","参数 Schema","使用示例","返回值说明","2. getBatteryValue - 查询耳机电量"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"getBatterySoc","tool":"getBatterySoc","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"ohos-battery","tool":"ohos-battery","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-power-battery-battery-query` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-power-battery-battery-query\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
