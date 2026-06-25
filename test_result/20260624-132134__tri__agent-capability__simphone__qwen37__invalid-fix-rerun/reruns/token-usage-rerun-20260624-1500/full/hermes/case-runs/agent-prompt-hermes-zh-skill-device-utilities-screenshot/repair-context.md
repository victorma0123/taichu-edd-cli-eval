# Repair Context: agent-prompt-hermes-zh-skill-device-utilities-screenshot

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-device-utilities-screenshot
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `18.958`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-device-utilities-screenshot --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-device-utilities-screenshot\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-device-utilities-screenshot\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-device-utilities-screenshot\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-device-utilities-screenshot\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-device-utilities-screenshot\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.698824 | Composite execution efficiency from latency, planning overhead, tokens=12821.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.552942 | Latency graded continuously: total_latency_ms=18808, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.582; first_frame_ms=18808, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.524; average=0.553. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "device_utilities",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-device-utilities-screenshot",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
{"subject":"hermes","task_id":"zh-skill-device-utilities-screenshot","eval_device_profile":{},"domain":"device_utilities","task_complexity":"standard","language":"zh","benchmark_layer":"L2","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["device-utilities"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2188:32208ba8da61ce12"},"openclaw_meta":{},"prompt":"请截屏并告诉我图片保存位置。","response":"截屏已完成。图片保存位置为：/sdcard/Pictures/Screenshots/Screenshot_20260624_152911.png\n\n截屏操作已成功执行，当前屏幕内容已捕获并保存为PNG格式图片。保存位置位于设备的Pictures/Screenshots目录下，文件名为Screenshot_20260624_152911.png。您可以通过文件管理器访问该位置查看截屏图片。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":18808,"first_frame_ms":18808,"duration_ms":18808,"plan_steps":1,"response_chars":196,"expected_response_min_chars":30,"expected_tools":["takeScreenshot"],"forbidden_tools":[],"allowed_capabilities":["device-utilities"],"allowed_tool_groups":[{"name":"takeScreenshot","equivalent_tools":["takeScreenshot"],"required":true,"completion_semantics":"该工具代表一条必需业务能力路径。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["截屏","保存","位置"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"takeScreenshot","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"takeScreenshot","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":12385,"completion_tokens":436,"total_tokens":12821,"cached_tokens":4352},"tool_calls":[{"name":"takeScreenshot","tool":"takeScreenshot","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["截屏","保存","位置"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n截屏已完成。图片保存位置为：/sdcard/Pictures/Screenshots/Screenshot_20260624_152911.png\n\n截屏操作已成功执行，当前屏幕内容已捕获并保存为PNG格式图片。保存位置位于设备的Pictures/Screenshots目录下，文件名为Screenshot_20260624_152911.png。您可以通过文件管理器访问该位置查看截屏图片。\n\n\nsession_id: 20260624_152911_b38f6c","raw_output_chars":281,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":12385,"completion_tokens":436,"total_tokens":12821,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":5996,"completion_tokens":266,"total_tokens":6262},{"call":2,"prompt_tokens":6389,"completion_tokens":170,"total_tokens":6559,"cached_tokens":4352,"cache_total_tokens":6389}],"cached_tokens":4352}},"hermes_tool_calls":[{"name":"takeScreenshot","tool":"takeScreenshot","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"device-utilities","description":"设备快捷操作。Use when 用户要截屏、锁屏、灭屏、重启、关机或读取剪贴板内容。 Triggers on: 截屏, 锁屏, 灭屏, 重启, 关机, 剪贴板. Do NOT use for: 屏幕显示设置(screen-display)、应用管理(app-management)、真实健康数据。","skillType":"personal","runsOn":["phone"],"triggers":["截屏","截图","锁屏","灭屏","关掉屏幕","重启","关机","剪贴板","复制的内容","保存","位置","screenshot","saved","location","device","utilities"],"apiToolCount":1,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","意图判断规则","1. 截屏","2. 锁屏与灭屏","3. 电源动作","4. 剪贴板","执行约束","工具清单","[API] powerAction"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"takeScreenshot","tool":"takeScreenshot","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-device-utilities-screenshot` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-device-utilities-screenshot\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
