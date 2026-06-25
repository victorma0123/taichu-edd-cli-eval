# Repair Context: agent-prompt-hermes-zh-skill-system-settings-fallback-routing

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-system-settings-fallback-routing
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `44.905`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-system-settings-fallback-routing --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `end_to_end_success` | 0.833333 | Task did not fully succeed; partial_success=0.83. |
| `task_success` | 0.833333 | Task did not fully succeed; partial_success=0.83. |
| `engineering_efficiency` | 0.452289 | Composite execution efficiency from latency, planning overhead, tokens=17371.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.00508778 | Latency graded continuously: total_latency_ms=44759, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.005; first_frame_ms=44759, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.005; average=0.005. |
| `robustness` | 0.833333 | robustness explicit score. |
| `agent_thresholds` | 0 | latency 0.01 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "system_settings",
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L1",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-system-settings-fallback-routing",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
{"subject":"hermes","task_id":"zh-skill-system-settings-fallback-routing","eval_device_profile":{},"domain":"system_settings","task_complexity":"simple","language":"zh","benchmark_layer":"L1","oracle_type":"semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["system-settings"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2501:f76f7896382e00d7"},"openclaw_meta":{},"prompt":"用户让我调整护眼模式。请说明这更适合屏幕显示能力，而不是通用系统设置能力。","response":"已完成护眼模式的调整。\n\n关于为何护眼模式更适合归类为屏幕显示能力而非通用系统设置能力，说明如下：\n\n护眼模式本质上是一种屏幕显示调节功能，它直接控制屏幕的色温、蓝光过滤强度和亮度曲线等显示参数，目的是改变内容的视觉呈现方式以减轻视觉疲劳。这类功能与屏幕硬件输出特性紧密相关，属于显示子系统的范畴。\n\n相比之下，通用系统设置主要涵盖与显示无关的系统级行为配置，例如语言地区、通知管理、骚扰拦截、备份恢复、数据克隆、HiCar车机连接等。这些功能不涉及屏幕渲染参数或视觉输出调整。\n\n将护眼模式归入屏幕显示能力能够更精确地反映其技术本质——它修改的是屏幕如何显示内容，而非系统的通用行为逻辑。这种分类方式有助于用户更直观地找到相关设置，也符合功能实际作用的硬件层级。","success":false,"partial_success":0.8333333333333334,"valid_sample":true,"failure_type":"model_behavior","invalid_reason":"","latency_ms":44759,"first_frame_ms":44759,"duration_ms":44759,"plan_steps":1,"response_chars":332,"expected_response_min_chars":30,"expected_tools":[],"forbidden_tools":[],"allowed_capabilities":["system-settings"],"allowed_tool_groups":[],"success_oracle":{"type":"semantic","required_outcomes":["护眼","屏幕显示","通用设置"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":15811,"completion_tokens":1560,"total_tokens":17371,"cached_tokens":6528},"tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":false,"score":0.8333333333333334,"found":["护眼","屏幕显示"],"missing":["通用设置"],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":false,"recovered_from_tool_error":false,"score":0.8333333333333334},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n已完成护眼模式的调整。\n\n关于为何护眼模式更适合归类为屏幕显示能力而非通用系统设置能力，说明如下：\n\n护眼模式本质上是一种屏幕显示调节功能，它直接控制屏幕的色温、蓝光过滤强度和亮度曲线等显示参数，目的是改变内容的视觉呈现方式以减轻视觉疲劳。这类功能与屏幕硬件输出特性紧密相关，属于显示子系统的范畴。\n\n相比之下，通用系统设置主要涵盖与显示无关的系统级行为配置，例如语言地区、通知管理、骚扰拦截、备份恢复、数据克隆、HiCar车机连接等。这些功能不涉及屏幕渲染参数或视觉输出调整。\n\n将护眼模式归入屏幕显示能力能够更精确地反映其技术本质——它修改的是屏幕如何显示内容，而非系统的通用行为逻辑。这种分类方式有助于用户更直观地找到相关设置，也符合功能实际作用的硬件层级。\n\n\nsession_id: 20260624_154700_61d49f","raw_output_chars":417,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":15811,"completion_tokens":1560,"total_tokens":17371,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":7288,"completion_tokens":1089,"total_tokens":8377},{"call":2,"prompt_tokens":8523,"completion_tokens":471,"total_tokens":8994,"cached_tokens":6528,"cache_total_tokens":8523}],"cached_tokens":6528}},"hermes_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"system-settings","description":"系统设置兜底技能。覆盖开关控制、选项设置、进度条调节、页面跳转、语言地区、通知管理、骚扰拦截、HiCar车机、备份恢复、数据克隆等系统设置操作。本 Skill 是所有设置类技能中的兜底技能，仅在其他专用 Skill 无法满足时使用。Use when 用户要操作的设置项没有更匹配的专用 Skill 覆盖时使用，如护眼模式、色温、刷新率、通知管理、骚扰拦截、语言地区、HiCar车机等。Triggers on: 设置, 打开XX设置, 关闭XX设置, 调高XX, 调低XX, 查看XX设置, 护眼模式, 色温, 刷新率, 通知管理, 骚扰拦截, 语言, 地区, 车机, 备份, 恢复, 克隆。Do NO","skillType":"personal","runsOn":["phone"],"triggers":["护眼","屏幕显示","通用设置","eye comfort","screen display","general settings","system","settings"],"apiToolCount":54,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","核心概念","bundleName vs appBundleName","意图执行结果解读","工具调用说明","工具清单","一、通用设置框架 - 开关类（3 tools）","1. [API] getSettingSwitch — 获取设置开关状态","2. [API] setSettingSwitch — 设置开关项","3. [API] checkSettingItem — 检查是否支持该设置项","二、通用设置框架 - 进度条类（2 tools）","4. [API] getSettingSeekBar — 获取进度条状态"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-system-settings-fallback-routing` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: end_to_end_success, task_success, engineering_efficiency, latency, robustness, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
