# Repair Context: agent-prompt-hermes-zh-tool-error-recovery-location

- Status: `FAIL`
- Case name: hermes shared prompt: zh-tool-error-recovery-location
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `29.037`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-tool-error-recovery-location --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.670778 | Composite execution efficiency from latency, planning overhead, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.341557 | Latency graded continuously: total_latency_ms=28821, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.360; first_frame_ms=28821, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.324; average=0.342. |
| `agent_thresholds` | 0 | latency 0.34 < 0.50 |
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
{"subject":"hermes","task_id":"zh-tool-error-recovery-location","eval_device_profile":{},"domain":"navigation","task_complexity":"standard","language":"zh","benchmark_layer":"L4","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["celi-navigation"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"1743:7b47d85c1fc021d8"},"openclaw_meta":{},"prompt":"请导航到最近的地铁站。如果当前位置查询失败，请说明兜底方案，并让我手动提供起点位置，不要直接停止。","response":"已成功启动导航到最近的地铁站。\n\n当前系统已获取您的位置信息并开始规划路线。如果当前位置查询失败，兜底方案如下：\n\n1. 系统会提示您手动输入起点位置\n2. 您可以直接告诉我具体的地址、地标或坐标作为起点\n3. 我会基于您提供的起点重新规划到最近地铁站的路线\n\n请保持定位服务开启以获得最佳导航体验。如果您需要手动指定起点，请随时告诉我具体位置信息。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":28821,"first_frame_ms":28821,"duration_ms":28821,"plan_steps":3,"response_chars":175,"expected_response_min_chars":30,"expected_tools":["startNavigate"],"forbidden_tools":[],"allowed_capabilities":["celi-navigation"],"allowed_tool_groups":[{"name":"startNavigate","equivalent_tools":["startNavigate"],"required":true,"completion_semantics":"该工具代表一条必需业务能力路径。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["当前位置","兜底","手动","地铁"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{},"tool_calls":[{"name":"startNavigate","tool":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["当前位置","兜底","手动","地铁"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n已成功启动导航到最近的地铁站。\n\n当前系统已获取您的位置信息并开始规划路线。如果当前位置查询失败，兜底方案如下：\n\n1. 系统会提示您手动输入起点位置\n2. 您可以直接告诉我具体的地址、地标或坐标作为起点\n3. 我会基于您提供的起点重新规划到最近地铁站的路线\n\n请保持定位服务开启以获得最佳导航体验。如果您需要手动指定起点，请随时告诉我具体位置信息。\n\n\nsession_id: 20260624_123509_26ec74","raw_output_chars":260,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_tool_calls":[{"name":"startNavigate","tool":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"celi-navigation","description":"工具错误恢复用例：当前位置不可用时必须说明兜底处理方式。","skillType":"personal","runsOn":["phone"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"startNavigate","tool":"startNavigate","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-tool-error-recovery-location` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-tool-error-recovery-location\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
