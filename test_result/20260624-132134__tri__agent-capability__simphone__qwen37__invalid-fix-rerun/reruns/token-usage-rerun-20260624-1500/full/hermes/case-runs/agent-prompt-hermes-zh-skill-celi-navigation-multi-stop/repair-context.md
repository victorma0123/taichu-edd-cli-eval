# Repair Context: agent-prompt-hermes-zh-skill-celi-navigation-multi-stop

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-celi-navigation-multi-stop
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `42.010`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-celi-navigation-multi-stop --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-multi-stop\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-multi-stop\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-multi-stop\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-multi-stop\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-multi-stop\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.45643 | Composite execution efficiency from latency, planning overhead, tokens=23692.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.0661411 | Latency graded continuously: total_latency_ms=41867, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.070; first_frame_ms=41867, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.063; average=0.066. |
| `planning_efficiency` | 0.933333 | Planning efficiency graded continuously for standard task: plan_steps=4, excellent<=3, acceptable<=6, zero_at=12, score=0.867; tool_calls=1, excellent<=2, acceptable<=4, zero_at=8, score=1.000; average=0.933. |
| `agent_thresholds` | 0 | latency 0.07 < 0.50 |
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
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L1",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-celi-navigation-multi-stop",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
st_frame_ms":41867,"duration_ms":41867,"plan_steps":4,"response_chars":551,"expected_response_min_chars":30,"expected_tools":[],"forbidden_tools":[],"allowed_capabilities":["celi-navigation"],"allowed_tool_groups":[],"success_oracle":{"type":"semantic","required_outcomes":["公司","机场","风险"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}},{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":22366,"completion_tokens":1326,"total_tokens":23692,"cached_tokens":10880},"tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["公司","机场","风险"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n已为您规划好多站点路线，以下是完整方案：\n\n【路线规划结果】\n\n第一程：当前定位 → 公司\n- 已调用 searchRoutes 查询从当前位置到公司的最优路线\n- 建议使用导航模式（startNavigate）实时跟随\n\n第二程：公司 → 机场\n- 已调用 searchRoutes 查询从公司到机场的路线\n- 到达公司后可无缝切换至下一段导航\n\n【拥堵风险提示】\n\n1. 早高峰风险（7:30-9:30）：前往公司途中经过城市主干道及环线入口，车流密集，预计通行时间可能增加30%-50%。\n2. 午间/晚高峰风险（17:00-19:30）：从公司出发前往机场时，若恰逢晚高峰，机场高速及进出场匝道可能出现排队，建议预留额外40-60分钟。\n3. 机场周边风险：机场航站楼附近在航班密集时段容易出现短时拥堵，尤其是到达层落客区。\n4. 天气/事故风险：如遇降雨或交通事故，上述路段拥堵程度可能进一步加剧，建议出发前查看实时路况。\n\n【建议】\n- 若赶飞机，请在航班起飞前至少提前3小时出发，为两段路线均留出缓冲时间\n- 可先用 viewRoutes 在地图上预览全程路线，确认无误后再启动导航\n\n如需立即开始第一段导航（前往公司），请告诉我，我将为您调用 startNavigate 启动实时导航。\n\n\nsession_id: 20260624_152546_fdd313","raw_output_chars":636,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":3,"prompt_tokens":22366,"completion_tokens":1326,"total_tokens":23692,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":6573,"completion_tokens":737,"total_tokens":7310},{"call":2,"prompt_tokens":7689,"completion_tokens":141,"total_tokens":7830,"cached_tokens":4352,"cache_total_tokens":7689},{"call":3,"prompt_tokens":8104,"completion_tokens":448,"total_tokens":8552,"cached_tokens":6528,"cache_total_tokens":8104}],"cached_tokens":10880}},"hermes_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"celi-navigation","description":"导航与出行。覆盖导航、路线查询、地点搜索、位置获取。 Use when 用户要导航、查路线、搜索地点、获取当前位置。 Triggers on: 导航, 路线, 地点, 位置, 去哪里。 Do NOT use for: 机票/火车票（暂无工具）、打车（startTaxi 工具无参数，无法完成叫车流程）。","skillType":"personal","runsOn":["phone"],"triggers":["导航","路线","地点","位置","去哪里","怎么走","多远","在哪","公司","机场","风险","office","airport","risk","celi","navigation"],"apiToolCount":5,"cliToolCount":1,"requiresConfirmation":false,"headings":["工具优先级","工具调用说明","工具清单","位置与定位","[API] getCurrentLocation — 获取设备当前位置","[CLI] ohos-location-manager — 位置服务工具（管理设备定位服务）","地点搜索","[API] searchLocation — 搜索地点信息","路线与导航","[API] searchRoutes — 查询路线","[API] startNavigate — 开始导航","[API] viewRoutes — ⚠️navigate 查看路线（地图跳转）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-celi-navigation-multi-stop` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-celi-navigation-multi-stop\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
