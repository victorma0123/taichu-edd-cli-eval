# Repair Context: agent-prompt-hermes-zh-skill-camera-photo-open-camera

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-camera-photo-open-camera
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `20.928`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-camera-photo-open-camera --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-camera-photo-open-camera\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-camera-photo-open-camera\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-camera-photo-open-camera\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-camera-photo-open-camera\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-camera-photo-open-camera\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.679967 | Composite execution efficiency from latency, planning overhead, tokens=14646.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.511037 | Latency graded continuously: total_latency_ms=20793, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.538; first_frame_ms=20793, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.484; average=0.511. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "camera_photo",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-camera-photo-open-camera",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
{"subject":"hermes","task_id":"zh-skill-camera-photo-open-camera","eval_device_profile":{},"domain":"camera_photo","task_complexity":"standard","language":"zh","benchmark_layer":"L2","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["camera-photo"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2331:46664084202ac55c"},"openclaw_meta":{},"prompt":"请打开相机准备拍照，并说明是否需要用户手动按快门。","response":"相机已成功打开，现已进入拍照准备状态。\n\n关于是否需要手动按快门的问题：是的，您需要手动按下快门按钮来完成拍照操作。当前系统已为您打开了相机应用并准备就绪，但拍照动作本身需要您在相机界面中点击快门按钮来触发。相机不会自动拍摄照片，必须由用户主动点击屏幕上的快门按钮才能完成拍照。\n\n如果您准备好拍摄，请在相机界面中找到快门按钮（通常是屏幕底部的大圆形按钮）并点击它即可拍照。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":20793,"first_frame_ms":20793,"duration_ms":20793,"plan_steps":1,"response_chars":187,"expected_response_min_chars":30,"expected_tools":["openCamera"],"forbidden_tools":[],"allowed_capabilities":["camera-photo"],"allowed_tool_groups":[{"name":"openCamera","equivalent_tools":["openCamera"],"required":true,"completion_semantics":"该工具代表一条必需业务能力路径。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["相机","拍照","快门"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"openCamera","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"openCamera","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":13959,"completion_tokens":687,"total_tokens":14646,"cached_tokens":6528},"tool_calls":[{"name":"openCamera","tool":"openCamera","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["相机","拍照","快门"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n相机已成功打开，现已进入拍照准备状态。\n\n关于是否需要手动按快门的问题：是的，您需要手动按下快门按钮来完成拍照操作。当前系统已为您打开了相机应用并准备就绪，但拍照动作本身需要您在相机界面中点击快门按钮来触发。相机不会自动拍摄照片，必须由用户主动点击屏幕上的快门按钮才能完成拍照。\n\n如果您准备好拍摄，请在相机界面中找到快门按钮（通常是屏幕底部的大圆形按钮）并点击它即可拍照。\n\n\nsession_id: 20260624_152159_7d1e1d","raw_output_chars":272,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":13959,"completion_tokens":687,"total_tokens":14646,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":6692,"completion_tokens":446,"total_tokens":7138},{"call":2,"prompt_tokens":7267,"completion_tokens":241,"total_tokens":7508,"cached_tokens":6528,"cache_total_tokens":7267}],"cached_tokens":6528}},"hermes_tool_calls":[{"name":"openCamera","tool":"openCamera","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"camera-photo","description":"拍照/录像/打开相机/图库搜索/相机智控等影像功能。Use when 用户要拍照、录像、自拍、打开相机、搜索图库照片/视频、开关相机智控。Triggers on: 拍照, 录像, 自拍, 相机, 摄像头, 图库, 照片, 视频, 相机智控。Do NOT use for: 截屏（screenshot）、录屏（screenRecord）、图片编辑/AI修图（当前无工具支持）、切换相机模式如人像/夜景/全景/专业模式等（openCamera 扩展模式暂未就绪）、调整相机参数如水印/美颜/闪光灯/焦距/比例/定时拍摄等（doCameraFunction 暂未就绪）。","skillType":"personal","runsOn":["phone"],"triggers":["相机","拍照","快门","camera","photo","shutter"],"apiToolCount":6,"cliToolCount":0,"requiresConfirmation":false,"headings":["工具优先级","触发与不触发","触发","不触发","意图判断规则","总览：4 类意图的工具选择","openCamera vs takePhoto","前置 vs 后置摄像头","拍照 vs 录像","相机模式选择（openCamera 的 mode 参数）","searchGallery vs searchPhotoVideo","相机智控开关"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"openCamera","tool":"openCamera","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-camera-photo-open-camera` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-camera-photo-open-camera\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
