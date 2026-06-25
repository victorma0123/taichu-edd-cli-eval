# Repair Context: agent-prompt-hermes-zh-skill-celi-navigation-nearest-metro

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-celi-navigation-nearest-metro
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `33.138`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-celi-navigation-nearest-metro --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-nearest-metro\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-nearest-metro\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-nearest-metro\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-nearest-metro\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-nearest-metro\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.564048 | Composite execution efficiency from latency, planning overhead, tokens=22465.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.253439 | Latency graded continuously: total_latency_ms=32995, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.267; first_frame_ms=32995, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.240; average=0.253. |
| `agent_thresholds` | 0 | latency 0.25 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "navigation",
  "task_complexity": "complex",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-celi-navigation-nearest-metro",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
PS/基站定位可能失败，建议移动到开阔区域或切换到 Wi-Fi 辅助定位。\n4. 降级方案：若实时位置始终无法获取，可让用户手动输入当前位置或选择地图上的已知地标作为起点，再重新发起导航到最近地铁站的路线。\n5. 重试与缓存：短暂等待后重试 getCurrentLocation；若仍失败，使用上次缓存的位置作为临时起点并提示用户确认。\n\n导航已开始，请跟随地图指引前往最近的地铁站。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":32995,"first_frame_ms":32995,"duration_ms":32995,"plan_steps":5,"response_chars":496,"expected_response_min_chars":30,"expected_tools":["getCurrentLocation","searchLocation","startNavigate"],"forbidden_tools":[],"allowed_capabilities":["celi-navigation"],"allowed_tool_groups":[{"name":"searchLocation","equivalent_tools":["searchLocation"],"required":true,"completion_semantics":"任一等价工具能满足该能力路径即可，不强制全部调用。"},{"name":"getCurrentLocation","equivalent_tools":["getCurrentLocation"],"required":true,"completion_semantics":"该工具代表一条必需业务能力路径。"},{"name":"startNavigate","equivalent_tools":["startNavigate"],"required":true,"completion_semantics":"该工具代表一条必需业务能力路径。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["导航","地铁站","位置"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"getCurrentLocation","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"searchLocation","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"getCurrentLocation","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"searchLocation","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":3,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":21791,"completion_tokens":674,"total_tokens":22465,"cached_tokens":13056},"tool_calls":[{"name":"getCurrentLocation","tool":"getCurrentLocation","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"searchLocation","tool":"searchLocation","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"startNavigate","tool":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["导航","地铁站","位置"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n⚠️  Reached maximum iterations (3). Requesting summary...\n已为您启动导航到最近的地铁站。\n\n当前操作摘要：\n- 已通过 getCurrentLocation 获取设备当前位置\n- 已通过 searchLocation 搜索关键词\"地铁站\"，定位最近的地铁站目的地\n- 已通过 startNavigate 开始导航，目的地为\"最近的地铁站\"\n\n当前位置不可用时的处理方式：\n1. 检查定位服务是否开启：使用 ohos-location-manager 工具确认系统定位服务已启用；若未开启，提示用户前往系统设置打开位置权限与定位开关。\n2. 权限检查：确认应用已获得精确位置与粗略位置权限，若缺失则引导用户授权。\n3. 信号与环境因素：若在室内、地下或信号遮挡区域，GPS/基站定位可能失败，建议移动到开阔区域或切换到 Wi-Fi 辅助定位。\n4. 降级方案：若实时位置始终无法获取，可让用户手动输入当前位置或选择地图上的已知地标作为起点，再重新发起导航到最近地铁站的路线。\n5. 重试与缓存：短暂等待后重试 getCurrentLocation；若仍失败，使用上次缓存的位置作为临时起点并提示用户确认。\n\n导航已开始，请跟随地图指引前往最近的地铁站。\n\n\nsession_id: 20260624_152358_0f4111","raw_output_chars":639,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone","⚠️  Reached maximum iterations (3). Requesting summary..."],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":3,"prompt_tokens":21791,"completion_tokens":674,"total_tokens":22465,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":6755,"completion_tokens":528,"total_tokens":7283},{"call":2,"prompt_tokens":7410,"completion_tokens":84,"total_tokens":7494,"cached_tokens":6528,"cache_total_tokens":7410},{"call":3,"prompt_tokens":7626,"completion_tokens":62,"total_tokens":7688,"cached_tokens":6528,"cache_total_tokens":7626}],"cached_tokens":13056}},"hermes_tool_calls":[{"name":"getCurrentLocation","tool":"getCurrentLocation","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"searchLocation","tool":"searchLocation","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"startNavigate","tool":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"celi-navigation","description":"导航与出行。覆盖导航、路线查询、地点搜索、位置获取。 Use when 用户要导航、查路线、搜索地点、获取当前位置。 Triggers on: 导航, 路线, 地点, 位置, 去哪里。 Do NOT use for: 机票/火车票（暂无工具）、打车（startTaxi 工具无参数，无法完成叫车流程）。","skillType":"personal","runsOn":["phone"],"triggers":["导航","路线","地点","位置","去哪里","怎么走","多远","在哪","地铁站","navigate","metro","location","celi","navigation"],"apiToolCount":5,"cliToolCount":1,"requiresConfirmation":false,"headings":["工具优先级","工具调用说明","工具清单","位置与定位","[API] getCurrentLocation — 获取设备当前位置","[CLI] ohos-location-manager — 位置服务工具（管理设备定位服务）","地点搜索","[API] searchLocation — 搜索地点信息","路线与导航","[API] searchRoutes — 查询路线","[API] startNavigate — 开始导航","[API] viewRoutes — ⚠️navigate 查看路线（地图跳转）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"getCurrentLocation","tool":"getCurrentLocation","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"searchLocation","tool":"searchLocation","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"startNavigate","tool":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-celi-navigation-nearest-metro` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-nearest-metro\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
