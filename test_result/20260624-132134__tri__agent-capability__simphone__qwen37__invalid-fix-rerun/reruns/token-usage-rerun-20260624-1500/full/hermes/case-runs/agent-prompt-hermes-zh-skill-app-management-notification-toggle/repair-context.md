# Repair Context: agent-prompt-hermes-zh-skill-app-management-notification-toggle

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-app-management-notification-toggle
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `30.386`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-app-management-notification-toggle --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-notification-toggle\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-notification-toggle\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-notification-toggle\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-notification-toggle\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-notification-toggle\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.590172 | Composite execution efficiency from latency, planning overhead, tokens=16225.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.311494 | Latency graded continuously: total_latency_ms=30245, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.328; first_frame_ms=30245, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.295; average=0.311. |
| `agent_thresholds` | 0 | latency 0.31 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "app_management",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-app-management-notification-toggle",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
{"subject":"hermes","task_id":"zh-skill-app-management-notification-toggle","eval_device_profile":{},"domain":"app_management","task_complexity":"standard","language":"zh","benchmark_layer":"L2","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["app-management"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2496:deb9881875c10057"},"openclaw_meta":{},"prompt":"请关闭抖音横幅通知，但保留锁屏通知，并说明最终通知状态。","response":"已完成操作。以下是最终通知状态说明：\n\n针对抖音应用的通知设置调整如下：\n\n- 横幅通知：已关闭。抖音的横幅通知已被禁用，后续抖音产生的新消息将不再以横幅形式弹出在屏幕顶部。\n- 锁屏通知：保留开启。抖音的锁屏通知未做修改，仍然处于启用状态，当设备锁屏时，抖音的新消息仍会显示在锁屏界面上。\n\n最终通知状态总结：抖音的横幅通知已关闭，锁屏通知保持开启。这样您在亮屏使用手机时不会被抖音横幅打扰，但在锁屏状态下仍能查看抖音推送的消息提醒。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":30245,"first_frame_ms":30245,"duration_ms":30245,"plan_steps":1,"response_chars":218,"expected_response_min_chars":30,"expected_tools":["setAppNotifyDisplayOnBanner"],"forbidden_tools":[],"allowed_capabilities":["app-management"],"allowed_tool_groups":[{"name":"setAppNotifyDisplayOnBanner","equivalent_tools":["setAppNotifyDisplayOnBanner"],"required":true,"completion_semantics":"该工具代表一条必需业务能力路径。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["抖音","横幅","锁屏"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"setAppNotifyDisplayOnBanner","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"setAppNotifyDisplayOnBanner","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":15114,"completion_tokens":1111,"total_tokens":16225,"cached_tokens":6528},"tool_calls":[{"name":"setAppNotifyDisplayOnBanner","tool":"setAppNotifyDisplayOnBanner","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["抖音","横幅","锁屏"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n已完成操作。以下是最终通知状态说明：\n\n针对抖音应用的通知设置调整如下：\n\n- 横幅通知：已关闭。抖音的横幅通知已被禁用，后续抖音产生的新消息将不再以横幅形式弹出在屏幕顶部。\n- 锁屏通知：保留开启。抖音的锁屏通知未做修改，仍然处于启用状态，当设备锁屏时，抖音的新消息仍会显示在锁屏界面上。\n\n最终通知状态总结：抖音的横幅通知已关闭，锁屏通知保持开启。这样您在亮屏使用手机时不会被抖音横幅打扰，但在锁屏状态下仍能查看抖音推送的消息提醒。\n\n\nsession_id: 20260624_151728_5e788e","raw_output_chars":303,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":15114,"completion_tokens":1111,"total_tokens":16225,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":7045,"completion_tokens":886,"total_tokens":7931},{"call":2,"prompt_tokens":8069,"completion_tokens":225,"total_tokens":8294,"cached_tokens":6528,"cache_total_tokens":8069}],"cached_tokens":6528}},"hermes_tool_calls":[{"name":"setAppNotifyDisplayOnBanner","tool":"setAppNotifyDisplayOnBanner","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"app-management","description":"应用与通知管理。覆盖应用分身管理、应用存储查询、默认应用设置、应用启停、通知开关/横幅/锁屏/角标/响铃/振动/置顶/消息类别管理。 Use when 用户要管理应用分身、查询应用存储、设置默认输入法/付款应用、结束应用、管理通知设置。 Triggers on: 应用, 通知, 分身, 卸载, 安装, 角标, 横幅, 锁屏通知。 Do NOT use for: 应用权限（privacy-security）、应用使用时长（digital-balance）。","skillType":"personal","runsOn":["phone"],"triggers":["应用","通知","分身","卸载","安装","默认应用","输入法","付款","角标","横幅","锁屏通知","通知管理","抖音","锁屏","Douyin","banner","lock-screen","app","management"],"apiToolCount":27,"cliToolCount":2,"requiresConfirmation":false,"headings":["工具优先级","工具调用说明","工具清单","应用分身","[API] createCloneApp — 创建指定应用分身","[API] deleteCloneApp — 删除指定应用的分身","[API] queryCloneApp — 查询指定应用的分身信息","[API] getCloneAppList — 查询支持应用分身的应用","应用管理","[API] endRunningApp — 结束运行某个应用","[API] getStorageSpaceOfApp — 查询指定 app 的存储数据","[API] getDefaultPayApp — 查询默认付款应用"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"setAppNotifyDisplayOnBanner","tool":"setAppNotifyDisplayOnBanner","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-app-management-notification-toggle` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-notification-toggle\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
