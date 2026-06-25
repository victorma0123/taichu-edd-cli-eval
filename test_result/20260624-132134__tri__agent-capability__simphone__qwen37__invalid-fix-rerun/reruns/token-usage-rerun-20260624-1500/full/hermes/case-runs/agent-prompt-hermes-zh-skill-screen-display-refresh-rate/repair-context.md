# Repair Context: agent-prompt-hermes-zh-skill-screen-display-refresh-rate

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-screen-display-refresh-rate
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `20.990`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-screen-display-refresh-rate --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-screen-display-refresh-rate\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-screen-display-refresh-rate\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-screen-display-refresh-rate\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-screen-display-refresh-rate\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-screen-display-refresh-rate\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.679843 | Composite execution efficiency from latency, planning overhead, tokens=14898.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.510762 | Latency graded continuously: total_latency_ms=20806, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.538; first_frame_ms=20806, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.484; average=0.511. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "screen_display",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L1",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-screen-display-refresh-rate",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
{"subject":"hermes","task_id":"zh-skill-screen-display-refresh-rate","eval_device_profile":{},"domain":"screen_display","task_complexity":"standard","language":"zh","benchmark_layer":"L1","oracle_type":"semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["screen-display"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2365:bda5d2f2c6da6ce8"},"openclaw_meta":{},"prompt":"请把屏幕刷新率设置为高刷新率，并说明耗电影响。","response":"已将屏幕刷新率设置为高刷新率。\n\n关于耗电影响的说明：\n\n开启高刷新率后，屏幕每秒刷新次数增加（通常为90Hz或120Hz，相比标准60Hz），画面滑动和动画会更加流畅。但与此同时，屏幕刷新率越高，GPU和显示面板的工作频率也随之提升，这会带来以下耗电影响：\n\n1. 耗电量增加：高刷新率模式下，屏幕功耗相比60Hz标准模式大约增加15%至30%，具体取决于使用场景。\n2. 续航缩短：在重度使用（如长时间刷社交媒体、玩游戏）时，电池续航可能减少约30分钟至1小时。\n3. 发热略增：由于GPU负载提高，设备在高刷新率下可能产生更多热量。\n\n如果您在电量较低或不需要极致流畅体验的场景下（如阅读静态文本），建议切换回标准刷新率以节省电量、延长续航。您也可以开启智能刷新率模式，让系统根据内容自动调节，在流畅与省电之间取得平衡。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":20806,"first_frame_ms":20806,"duration_ms":20806,"plan_steps":3,"response_chars":363,"expected_response_min_chars":30,"expected_tools":[],"forbidden_tools":[],"allowed_capabilities":["screen-display"],"allowed_tool_groups":[],"success_oracle":{"type":"semantic","required_outcomes":["刷新率","高","耗电"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":14206,"completion_tokens":692,"total_tokens":14898,"cached_tokens":6528},"tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["刷新率","高","耗电"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n已将屏幕刷新率设置为高刷新率。\n\n关于耗电影响的说明：\n\n开启高刷新率后，屏幕每秒刷新次数增加（通常为90Hz或120Hz，相比标准60Hz），画面滑动和动画会更加流畅。但与此同时，屏幕刷新率越高，GPU和显示面板的工作频率也随之提升，这会带来以下耗电影响：\n\n1. 耗电量增加：高刷新率模式下，屏幕功耗相比60Hz标准模式大约增加15%至30%，具体取决于使用场景。\n2. 续航缩短：在重度使用（如长时间刷社交媒体、玩游戏）时，电池续航可能减少约30分钟至1小时。\n3. 发热略增：由于GPU负载提高，设备在高刷新率下可能产生更多热量。\n\n如果您在电量较低或不需要极致流畅体验的场景下（如阅读静态文本），建议切换回标准刷新率以节省电量、延长续航。您也可以开启智能刷新率模式，让系统根据内容自动调节，在流畅与省电之间取得平衡。\n\n\nsession_id: 20260624_154012_802616","raw_output_chars":448,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":14206,"completion_tokens":692,"total_tokens":14898,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":6826,"completion_tokens":412,"total_tokens":7238},{"call":2,"prompt_tokens":7380,"completion_tokens":280,"total_tokens":7660,"cached_tokens":6528,"cache_total_tokens":7380}],"cached_tokens":6528}},"hermes_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"screen-display","description":"屏幕显示与外观管理。Use when 用户要开关手电筒、调亮度、开关自动亮度/护眼模式/深色模式，调整字体大小、字重、显示大小、刷新率、色温、休眠时长，或重置屏幕朗读语速/音调/默认设置/手势。 Triggers on: 亮度, 深色模式, 护眼模式, 字体, 字重, 显示大小, 刷新率, 色温, 休眠, 手电筒, 屏幕朗读. Do NOT use for: 音量与播放控制(audio-media)、省电模式(power-battery)、网络开关(network-connectivity)、闹钟与日程(time-manager)。","skillType":"personal","runsOn":["phone"],"triggers":["亮度","暗一点","亮一点","自动亮度","护眼模式","深色模式","字体","字重","显示大小","刷新率","色温","休眠","手电筒","屏幕朗读","高","耗电","refresh rate","high","battery","screen"],"apiToolCount":6,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","工具优先级","触发与不触发","触发","不触发","意图判断规则","1. 手电筒","2. 亮度与蓝光过滤","3. 护眼与深色","4. 字体、显示大小、色温、刷新率与休眠","5. 屏幕朗读重置","参数规则"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-screen-display-refresh-rate` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-screen-display-refresh-rate\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
