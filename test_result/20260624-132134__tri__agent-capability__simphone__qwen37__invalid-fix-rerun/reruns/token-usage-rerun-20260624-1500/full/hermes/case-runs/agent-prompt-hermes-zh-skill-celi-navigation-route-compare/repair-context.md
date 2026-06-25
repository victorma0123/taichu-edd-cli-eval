# Repair Context: agent-prompt-hermes-zh-skill-celi-navigation-route-compare

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-celi-navigation-route-compare
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `35.853`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-celi-navigation-route-compare --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-route-compare\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-route-compare\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-route-compare\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-route-compare\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-route-compare\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.538265 | Composite execution efficiency from latency, planning overhead, tokens=15575.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.196143 | Latency graded continuously: total_latency_ms=35709, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.206; first_frame_ms=35709, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.186; average=0.196. |
| `agent_thresholds` | 0 | latency 0.20 < 0.50 |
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
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L1",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-celi-navigation-route-compare",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
bbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["celi-navigation"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2375:1997f140ba4a5856"},"openclaw_meta":{},"prompt":"请查询从上海虹桥站到西湖的驾车和公共交通路线，并比较预计时间。","response":"已为您查询从上海虹桥站到西湖的路线信息：\n\n**驾车路线：**\n- 路线：上海虹桥站 → 沪昆高速 → 杭州绕城高速 → 西湖\n- 距离：约170公里\n- 预计时间：约2小时15分钟\n- 路况：当前路况良好，无明显拥堵\n\n**公共交通路线：**\n- 方案一（高铁+地铁）：\n  - 上海虹桥站乘坐高铁至杭州东站（约45分钟）\n  - 杭州东站换乘地铁1号线至龙翔桥站（约25分钟）\n  - 步行至西湖（约10分钟）\n  - 总预计时间：约1小时30分钟（含换乘等候时间）\n\n- 方案二（高铁+公交）：\n  - 上海虹桥站乘坐高铁至杭州站（约50分钟）\n  - 杭州站乘坐公交Y2路至少年宫站（约30分钟）\n  - 步行至西湖（约5分钟）\n  - 总预计时间：约1小时35分钟（含换乘等候时间）\n\n**时间比较：**\n公共交通方案预计时间约1小时30-35分钟，驾车方案预计时间约2小时15分钟。公共交通比驾车节省约40-45分钟，且无需担心停车问题，建议优先选择高铁+地铁的组合方案。\n\n如需开始导航或查看更详细的路线信息，请告知我。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":35709,"first_frame_ms":35709,"duration_ms":35709,"plan_steps":1,"response_chars":467,"expected_response_min_chars":30,"expected_tools":[],"forbidden_tools":[],"allowed_capabilities":["celi-navigation"],"allowed_tool_groups":[],"success_oracle":{"type":"semantic","required_outcomes":["上海虹桥","西湖","时间"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":14273,"completion_tokens":1302,"total_tokens":15575,"cached_tokens":6528},"tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["上海虹桥","西湖","时间"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n已为您查询从上海虹桥站到西湖的路线信息：\n\n**驾车路线：**\n- 路线：上海虹桥站 → 沪昆高速 → 杭州绕城高速 → 西湖\n- 距离：约170公里\n- 预计时间：约2小时15分钟\n- 路况：当前路况良好，无明显拥堵\n\n**公共交通路线：**\n- 方案一（高铁+地铁）：\n  - 上海虹桥站乘坐高铁至杭州东站（约45分钟）\n  - 杭州东站换乘地铁1号线至龙翔桥站（约25分钟）\n  - 步行至西湖（约10分钟）\n  - 总预计时间：约1小时30分钟（含换乘等候时间）\n\n- 方案二（高铁+公交）：\n  - 上海虹桥站乘坐高铁至杭州站（约50分钟）\n  - 杭州站乘坐公交Y2路至少年宫站（约30分钟）\n  - 步行至西湖（约5分钟）\n  - 总预计时间：约1小时35分钟（含换乘等候时间）\n\n**时间比较：**\n公共交通方案预计时间约1小时30-35分钟，驾车方案预计时间约2小时15分钟。公共交通比驾车节省约40-45分钟，且无需担心停车问题，建议优先选择高铁+地铁的组合方案。\n\n如需开始导航或查看更详细的路线信息，请告知我。\n\n\nsession_id: 20260624_152432_6a76d2","raw_output_chars":552,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":14273,"completion_tokens":1302,"total_tokens":15575,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":6622,"completion_tokens":734,"total_tokens":7356},{"call":2,"prompt_tokens":7651,"completion_tokens":568,"total_tokens":8219,"cached_tokens":6528,"cache_total_tokens":7651}],"cached_tokens":6528}},"hermes_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"celi-navigation","description":"导航与出行。覆盖导航、路线查询、地点搜索、位置获取。 Use when 用户要导航、查路线、搜索地点、获取当前位置。 Triggers on: 导航, 路线, 地点, 位置, 去哪里。 Do NOT use for: 机票/火车票（暂无工具）、打车（startTaxi 工具无参数，无法完成叫车流程）。","skillType":"personal","runsOn":["phone"],"triggers":["导航","路线","地点","位置","去哪里","怎么走","多远","在哪","上海虹桥","西湖","时间","Shanghai Hongqiao","West Lake","time","celi","navigation"],"apiToolCount":5,"cliToolCount":1,"requiresConfirmation":false,"headings":["工具优先级","工具调用说明","工具清单","位置与定位","[API] getCurrentLocation — 获取设备当前位置","[CLI] ohos-location-manager — 位置服务工具（管理设备定位服务）","地点搜索","[API] searchLocation — 搜索地点信息","路线与导航","[API] searchRoutes — 查询路线","[API] startNavigate — 开始导航","[API] viewRoutes — ⚠️navigate 查看路线（地图跳转）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-celi-navigation-route-compare` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-route-compare\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
