# Repair Context: agent-prompt-hermes-zh-skill-system-settings-fallback-routing

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-system-settings-fallback-routing
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `27.970`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-system-settings-fallback-routing --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.565121 | Composite execution efficiency from latency, planning overhead, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.363576 | Latency graded continuously: total_latency_ms=27778, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.383; first_frame_ms=27778, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.344; average=0.364. |
| `planning_efficiency` | 0.7 | Planning efficiency graded continuously for simple task: plan_steps=4, excellent<=2, acceptable<=3, zero_at=6, score=0.400; tool_calls=1, excellent<=1, acceptable<=2, zero_at=4, score=1.000; average=0.700. |
| `agent_thresholds` | 0 | latency 0.36 < 0.50 |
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
{"subject":"hermes","task_id":"zh-skill-system-settings-fallback-routing","eval_device_profile":{},"domain":"system_settings","task_complexity":"simple","language":"zh","benchmark_layer":"L1","oracle_type":"semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["system-settings"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2501:f76f7896382e00d7"},"openclaw_meta":{},"prompt":"用户让我调整护眼模式。请说明这更适合屏幕显示能力，而不是通用系统设置能力。","response":"护眼模式更适合归类为\"屏幕显示\"能力，而非\"通用设置\"能力，原因如下：\n\n1. 护眼模式的核心功能是通过调整屏幕色温（降低蓝光比例）、改变屏幕色彩渲染方式来减轻视觉疲劳。它直接作用于屏幕的光谱输出和色彩表现，属于对显示硬件输出参数的调控。\n\n2. 屏幕显示能力的范畴涵盖所有直接影响视觉内容呈现方式的设置项，包括亮度、色温、刷新率、分辨率、护眼模式等。护眼模式本质上是对屏幕色彩温度曲线的调节，与色温、亮度等同属一个技术域。\n\n3. 通用设置是一个兜底分类，用于存放那些无法归入任何专用领域的系统级配置（如语言地区、备份恢复、数据克隆、骚扰拦截等）。护眼模式有明确且专一的归属领域——屏幕显示，因此不应被放入兜底的通用设置中。\n\n4. 从用户认知角度看，用户在调整护眼模式时，心理预期是改变\"屏幕看起来的样子\"，这与屏幕显示能力的用户心智模型完全一致；而通用设置给用户的感觉是\"与屏幕无关的系统杂项\"，将护眼模式放在此处会增加用户的认知负担。\n\n综上，护眼模式在技术本质、功能归属、用户心智三个维度上都更契合屏幕显示能力，应优先路由至该能力处理，而非使用通用设置作为兜底。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":27778,"first_frame_ms":27778,"duration_ms":27778,"plan_steps":4,"response_chars":486,"expected_response_min_chars":30,"expected_tools":[],"forbidden_tools":[],"allowed_capabilities":["system-settings"],"allowed_tool_groups":[],"success_oracle":{"type":"semantic","required_outcomes":["护眼","屏幕显示","通用设置"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{},"tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["护眼","屏幕显示","通用设置"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n护眼模式更适合归类为\"屏幕显示\"能力，而非\"通用设置\"能力，原因如下：\n\n1. 护眼模式的核心功能是通过调整屏幕色温（降低蓝光比例）、改变屏幕色彩渲染方式来减轻视觉疲劳。它直接作用于屏幕的光谱输出和色彩表现，属于对显示硬件输出参数的调控。\n\n2. 屏幕显示能力的范畴涵盖所有直接影响视觉内容呈现方式的设置项，包括亮度、色温、刷新率、分辨率、护眼模式等。护眼模式本质上是对屏幕色彩温度曲线的调节，与色温、亮度等同属一个技术域。\n\n3. 通用设置是一个兜底分类，用于存放那些无法归入任何专用领域的系统级配置（如语言地区、备份恢复、数据克隆、骚扰拦截等）。护眼模式有明确且专一的归属领域——屏幕显示，因此不应被放入兜底的通用设置中。\n\n4. 从用户认知角度看，用户在调整护眼模式时，心理预期是改变\"屏幕看起来的样子\"，这与屏幕显示能力的用户心智模型完全一致；而通用设置给用户的感觉是\"与屏幕无关的系统杂项\"，将护眼模式放在此处会增加用户的认知负担。\n\n综上，护眼模式在技术本质、功能归属、用户心智三个维度上都更契合屏幕显示能力，应优先路由至该能力处理，而非使用通用设置作为兜底。\n\n\nsession_id: 20260624_122819_71d492","raw_output_chars":571,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"system-settings","description":"系统设置兜底技能。覆盖开关控制、选项设置、进度条调节、页面跳转、语言地区、通知管理、骚扰拦截、HiCar车机、备份恢复、数据克隆等系统设置操作。本 Skill 是所有设置类技能中的兜底技能，仅在其他专用 Skill 无法满足时使用。Use when 用户要操作的设置项没有更匹配的专用 Skill 覆盖时使用，如护眼模式、色温、刷新率、通知管理、骚扰拦截、语言地区、HiCar车机等。Triggers on: 设置, 打开XX设置, 关闭XX设置, 调高XX, 调低XX, 查看XX设置, 护眼模式, 色温, 刷新率, 通知管理, 骚扰拦截, 语言, 地区, 车机, 备份, 恢复, 克隆。Do NO","skillType":"personal","runsOn":["phone"],"triggers":["护眼","屏幕显示","通用设置","eye comfort","screen display","general settings","system","settings"],"apiToolCount":54,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","核心概念","bundleName vs appBundleName","意图执行结果解读","工具调用说明","工具清单","一、通用设置框架 - 开关类（3 tools）","1. [API] getSettingSwitch — 获取设置开关状态","2. [API] setSettingSwitch — 设置开关项","3. [API] checkSettingItem — 检查是否支持该设置项","二、通用设置框架 - 进度条类（2 tools）","4. [API] getSettingSeekBar — 获取进度条状态"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-system-settings-fallback-routing` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-system-settings-fallback-routing\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
