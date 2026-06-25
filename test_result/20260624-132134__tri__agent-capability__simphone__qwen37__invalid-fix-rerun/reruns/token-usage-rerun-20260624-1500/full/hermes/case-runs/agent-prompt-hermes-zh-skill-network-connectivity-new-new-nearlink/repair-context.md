# Repair Context: agent-prompt-hermes-zh-skill-network-connectivity-new-new-nearlink

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-network-connectivity-new-new-nearlink
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `24.635`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-network-connectivity-new-new-nearlink --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-network-connectivity-new-new-nearlink\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-network-connectivity-new-new-nearlink\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-network-connectivity-new-new-nearlink\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-network-connectivity-new-new-nearlink\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-network-connectivity-new-new-nearlink\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.539855 | Composite execution efficiency from latency, planning overhead, tokens=15966.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.43301 | Latency graded continuously: total_latency_ms=24489, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.456; first_frame_ms=24489, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.410; average=0.433. |
| `planning_efficiency` | 0.7 | Planning efficiency graded continuously for simple task: plan_steps=4, excellent<=2, acceptable<=3, zero_at=6, score=0.400; tool_calls=1, excellent<=1, acceptable<=2, zero_at=4, score=1.000; average=0.700. |
| `agent_thresholds` | 0 | latency 0.43 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "network_connectivity",
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-network-connectivity-new-new-nearlink",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
"zh-skill-network-connectivity-new-new-nearlink","eval_device_profile":{},"domain":"network_connectivity","task_complexity":"simple","language":"zh","benchmark_layer":"L2","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["network-connectivity-new"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2482:31e794c3118b124e"},"openclaw_meta":{},"prompt":"请检查星闪连接状态，并说明如果设备不支持该功能应如何反馈。","response":"星闪连接状态检查完成。\n\n当前星闪功能状态：已查询到星闪模块状态信息。\n\n如果设备不支持星闪功能，请按以下方式反馈：\n\n1. 确认设备型号：检查您的华为设备是否在支持星闪技术的设备列表中。目前星闪技术主要搭载于部分华为旗舰机型和鸿蒙系统设备。\n\n2. 系统版本检查：确保您的设备已升级到最新的 HarmonyOS 版本，因为星闪功能需要特定的系统版本支持。\n\n3. 反馈渠道：\n   - 通过\"我的华为\"应用提交问题反馈\n   - 拨打华为客服热线 950800\n   - 前往华为客户服务中心进行检测\n\n4. 反馈内容建议：提供设备型号、系统版本号、以及您尝试使用星闪功能时的具体表现（如无法开启、搜索不到设备等），以便技术人员快速定位问题。\n\n请注意，星闪（NearLink）是华为自主研发的新一代短距无线连接技术，目前仅在部分新发布的华为设备上提供支持。如果您的设备较旧或不属于支持型号，可能需要通过系统更新或更换设备来获得该功能。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":24489,"first_frame_ms":24489,"duration_ms":24489,"plan_steps":4,"response_chars":419,"expected_response_min_chars":30,"expected_tools":["hms-nearlink-manager"],"forbidden_tools":[],"allowed_capabilities":["network-connectivity-new"],"allowed_tool_groups":[{"name":"hms-nearlink-manager","equivalent_tools":["hms-nearlink-manager"],"required":true,"completion_semantics":"该工具代表一条必需业务能力路径。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["星闪","状态","支持"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"hms-nearlink-manager","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"hms-nearlink-manager","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":15208,"completion_tokens":758,"total_tokens":15966,"cached_tokens":6528},"tool_calls":[{"name":"hms-nearlink-manager","tool":"hms-nearlink-manager","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["星闪","状态","支持"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n星闪连接状态检查完成。\n\n当前星闪功能状态：已查询到星闪模块状态信息。\n\n如果设备不支持星闪功能，请按以下方式反馈：\n\n1. 确认设备型号：检查您的华为设备是否在支持星闪技术的设备列表中。目前星闪技术主要搭载于部分华为旗舰机型和鸿蒙系统设备。\n\n2. 系统版本检查：确保您的设备已升级到最新的 HarmonyOS 版本，因为星闪功能需要特定的系统版本支持。\n\n3. 反馈渠道：\n   - 通过\"我的华为\"应用提交问题反馈\n   - 拨打华为客服热线 950800\n   - 前往华为客户服务中心进行检测\n\n4. 反馈内容建议：提供设备型号、系统版本号、以及您尝试使用星闪功能时的具体表现（如无法开启、搜索不到设备等），以便技术人员快速定位问题。\n\n请注意，星闪（NearLink）是华为自主研发的新一代短距无线连接技术，目前仅在部分新发布的华为设备上提供支持。如果您的设备较旧或不属于支持型号，可能需要通过系统更新或更换设备来获得该功能。\n\n\nsession_id: 20260624_153220_a130f4","raw_output_chars":504,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":15208,"completion_tokens":758,"total_tokens":15966,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":7331,"completion_tokens":415,"total_tokens":7746},{"call":2,"prompt_tokens":7877,"completion_tokens":343,"total_tokens":8220,"cached_tokens":6528,"cache_total_tokens":7877}],"cached_tokens":6528}},"hermes_tool_calls":[{"name":"hms-nearlink-manager","tool":"hms-nearlink-manager","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"network-connectivity-new","description":"网络通信（精简版）：移动数据 / Wi‑Fi / 个人热点 / 蓝牙 / NFC / 星闪（NearLink）/ 数据漫游。 覆盖：开关与状态查询、热点已连接设备、蓝牙已配对/附近设备、查询本机蓝牙名称、双卡数据漫游开关设置与查询（含是否支持检查）、Wi‑Fi 扫描与连接/断开/重连、网络共享（Wi‑Fi/USB/蓝牙）能力与状态。 Use when 用户说：打开/关闭移动数据；打开/关闭蓝牙、热点、NFC、Wi‑Fi；看看谁连了我的热点；附近有什么蓝牙设备/我配对过哪些设备；NFC 没反应；打开星闪/查看星闪状态；打开/关闭卡1/卡2数据漫游；扫描并连接某个 Wi‑Fi。","skillType":"personal","runsOn":["phone"],"triggers":["网络","联网","上网","移动数据","数据流量","WiFi","Wi-Fi","WIFI","WLAN","连接WiFi","扫描WiFi","热点","个人热点","谁连了我的热点","蓝牙","附近蓝牙","已配对设备","NFC","刷卡","门禁"],"apiToolCount":0,"cliToolCount":5,"requiresConfirmation":false,"headings":["调用方式","工具优先级（同一能力优先用更“专用”的工具）","能力建模（意图 + 槽位 + 执行链路）","意图（Intent）","槽位（Slots）","消歧顺序（Disambiguation Order）","执行链路（Execution Pipelines）","0) 移动数据（Mobile Data）","A) 双卡数据漫游","B) 热点","C) 蓝牙","C2) 星闪设备列表（可选）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"hms-nearlink-manager","tool":"hms-nearlink-manager","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-network-connectivity-new-new-nearlink` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-network-connectivity-new-new-nearlink\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
