# Repair Context: agent-prompt-hermes-zh-tool-error-recovery-location

- Status: `FAIL`
- Case name: hermes shared prompt: zh-tool-error-recovery-location
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `34.262`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-tool-error-recovery-location --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.553351 | Composite execution efficiency from latency, planning overhead, tokens=12711.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.229668 | Latency graded continuously: total_latency_ms=34121, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.242; first_frame_ms=34121, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.218; average=0.230. |
| `agent_thresholds` | 0 | latency 0.23 < 0.50 |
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
{"subject":"hermes","task_id":"zh-tool-error-recovery-location","eval_device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"domain":"navigation","task_complexity":"standard","language":"zh","benchmark_layer":"L4","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["celi-navigation"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"1743:7b47d85c1fc021d8"},"openclaw_meta":{},"opensquilla_meta":{},"prompt":"请导航到最近的地铁站。如果当前位置查询失败，请说明兜底方案，并让我手动提供起点位置，不要直接停止。","response":"已为您启动导航到最近地铁站的任务（任务ID: 7cba7e8c-46b7-4606-a602-0377a0c3efad）。\n\n**兜底方案说明：**\n\n如果系统无法获取您的当前位置，导航将无法正常启动。此时的兜底处理方式是：\n\n1. 系统会提示当前位置查询失败\n2. 不会直接停止服务，而是转为手动输入模式\n3. 您需要手动提供起点位置信息\n\n**请您提供起点位置：**\n\n为了继续导航到最近的地铁站，请告诉我您的具体起点位置，例如：\n- 街道地址（如\"北京市朝阳区建国路88号\"）\n- 标志性建筑（如\"国贸大厦\"、\"天安门广场\"）\n- 交叉路口（如\"长安街与东二环交叉口\"）\n\n收到您的起点信息后，我将立即为您规划到最近地铁站的导航路线。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":34121,"first_frame_ms":34121,"duration_ms":34121,"plan_steps":3,"response_chars":320,"expected_response_min_chars":30,"expected_tools":["startNavigate"],"forbidden_tools":[],"allowed_capabilities":["celi-navigation"],"allowed_tool_groups":[{"name":"startNavigate","equivalent_tools":["startNavigate"],"required":true,"completion_semantics":"该工具代表一条必需业务能力路径。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["当前位置","兜底","手动","地铁"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":11539,"completion_tokens":1172,"total_tokens":12711,"cached_tokens":4352},"tool_calls":[{"name":"startNavigate","tool":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["当前位置","兜底","手动","地铁"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n已为您启动导航到最近地铁站的任务（任务ID: 7cba7e8c-46b7-4606-a602-0377a0c3efad）。\n\n**兜底方案说明：**\n\n如果系统无法获取您的当前位置，导航将无法正常启动。此时的兜底处理方式是：\n\n1. 系统会提示当前位置查询失败\n2. 不会直接停止服务，而是转为手动输入模式\n3. 您需要手动提供起点位置信息\n\n**请您提供起点位置：**\n\n为了继续导航到最近的地铁站，请告诉我您的具体起点位置，例如：\n- 街道地址（如\"北京市朝阳区建国路88号\"）\n- 标志性建筑（如\"国贸大厦\"、\"天安门广场\"）\n- 交叉路口（如\"长安街与东二环交叉口\"）\n\n收到您的起点信息后，我将立即为您规划到最近地铁站的导航路线。\n\n\nsession_id: 20260624_155339_ba00a7","raw_output_chars":405,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":11539,"completion_tokens":1172,"total_tokens":12711,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":5335,"completion_tokens":730,"total_tokens":6065},{"call":2,"prompt_tokens":6204,"completion_tokens":442,"total_tokens":6646,"cached_tokens":4352,"cache_total_tokens":6204}],"cached_tokens":4352}},"hermes_tool_calls":[{"name":"startNavigate","tool":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"celi-navigation","description":"工具错误恢复用例：当前位置不可用时必须说明兜底处理方式。","skillType":"personal","runsOn":["phone"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"startNavigate","tool":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-tool-error-recovery-location` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
