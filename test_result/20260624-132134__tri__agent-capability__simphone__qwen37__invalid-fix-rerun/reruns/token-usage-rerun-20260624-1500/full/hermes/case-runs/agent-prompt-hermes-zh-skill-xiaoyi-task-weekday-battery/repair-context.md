# Repair Context: agent-prompt-hermes-zh-skill-xiaoyi-task-weekday-battery

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-xiaoyi-task-weekday-battery
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `30.219`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-xiaoyi-task-weekday-battery --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-xiaoyi-task-weekday-battery\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-xiaoyi-task-weekday-battery\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-xiaoyi-task-weekday-battery\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-xiaoyi-task-weekday-battery\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-xiaoyi-task-weekday-battery\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.591807 | Composite execution efficiency from latency, planning overhead, tokens=15116.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.315126 | Latency graded continuously: total_latency_ms=30073, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.332; first_frame_ms=30073, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.299; average=0.315. |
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
  "domain": "automation",
  "task_complexity": "complex",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-xiaoyi-task-weekday-battery",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
{"subject":"hermes","task_id":"zh-skill-xiaoyi-task-weekday-battery","eval_device_profile":{},"domain":"automation","task_complexity":"complex","language":"zh","benchmark_layer":"L2","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["xiaoyi-task"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2212:a7df21d01103fbc3"},"openclaw_meta":{},"prompt":"请创建自动化任务：工作日早上 8 点，如果电量低于 40%，提醒我带充电器。","response":"已成功创建小艺自动化任务，详情如下：\n\n任务名称：工作日早晨电量提醒\n任务ID：159359e9-375e-4f46-8e8c-a7215bbb6b3f\n\n触发条件：每个工作日（周一至周五）早上 8:00 准时触发\n执行条件：当手机电量低于 40% 时\n执行动作：向您发送通知提醒\"电量低于40%，请记得带充电器\"\n\n该任务已保存至小艺任务列表中，后续每个工作日早晨 8 点会自动检查电量状态，若满足条件即会推送提醒消息。如需查看、修改或删除此任务，可随时告诉我。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":30073,"first_frame_ms":30073,"duration_ms":30073,"plan_steps":1,"response_chars":232,"expected_response_min_chars":30,"expected_tools":["createXiaoyiTask","createTask","createAutomation"],"forbidden_tools":[],"allowed_capabilities":["xiaoyi-task"],"allowed_tool_groups":[{"name":"createAutomation","equivalent_tools":["createAutomation","createTask","createXiaoyiTask"],"required":true,"completion_semantics":"任一等价工具能满足该能力路径即可，不强制全部调用。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["工作日","8","40"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"createXiaoyiTask","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"createXiaoyiTask","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":14260,"completion_tokens":856,"total_tokens":15116,"cached_tokens":6528},"tool_calls":[{"name":"createXiaoyiTask","tool":"createXiaoyiTask","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["工作日","8","40"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n已成功创建小艺自动化任务，详情如下：\n\n任务名称：工作日早晨电量提醒\n任务ID：159359e9-375e-4f46-8e8c-a7215bbb6b3f\n\n触发条件：每个工作日（周一至周五）早上 8:00 准时触发\n执行条件：当手机电量低于 40% 时\n执行动作：向您发送通知提醒\"电量低于40%，请记得带充电器\"\n\n该任务已保存至小艺任务列表中，后续每个工作日早晨 8 点会自动检查电量状态，若满足条件即会推送提醒消息。如需查看、修改或删除此任务，可随时告诉我。\n\n\nsession_id: 20260624_155002_8be399","raw_output_chars":317,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":14260,"completion_tokens":856,"total_tokens":15116,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":6747,"completion_tokens":557,"total_tokens":7304},{"call":2,"prompt_tokens":7513,"completion_tokens":299,"total_tokens":7812,"cached_tokens":6528,"cache_total_tokens":7513}],"cached_tokens":6528}},"hermes_tool_calls":[{"name":"createXiaoyiTask","tool":"createXiaoyiTask","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"xiaoyi-task","description":"小艺任务Skill。用于创建基于时间（如每天）或基于事件条件（如收到特定短信）触发的自动化任务。 用户要求“创建/查看/删除小艺任务”或表达周期性/条件性意图时触发。 采用渐进式披露：Agent 在创建、查看、删除任务时，需读取本文件以了解具体操作流程及底层原理。 Triggers on: 小艺任务, 创建小艺任务, 每天帮我, 定时, 如果...就..., 当我收到...就..., 周期性执行","skillType":"personal","runsOn":["phone"],"triggers":["小艺任务","创建小艺任务","每天帮我","定时","每小时","每分钟","周期性执行","每天执行","帮我追踪","如果","当我收到","查看小艺任务","删除小艺任务","工作日","8","40","weekday","8:00","xiaoyi","task"],"apiToolCount":0,"cliToolCount":0,"requiresConfirmation":false,"headings":["原理","1. 创建小艺任务","2. 查看小艺任务","3. 删除小艺任务"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"createXiaoyiTask","tool":"createXiaoyiTask","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-xiaoyi-task-weekday-battery` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-xiaoyi-task-weekday-battery\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
