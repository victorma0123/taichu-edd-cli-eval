# Repair Context: agent-prompt-hermes-zh-skill-app-management-storage-query

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-app-management-storage-query
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `21.027`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-app-management-storage-query --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-storage-query\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-storage-query\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-storage-query\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-storage-query\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-storage-query\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.754642 | Composite execution efficiency from latency, planning overhead, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.509284 | Latency graded continuously: total_latency_ms=20876, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.536; first_frame_ms=20876, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.482; average=0.509. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "app_management",
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-app-management-storage-query",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
{"subject":"hermes","task_id":"zh-skill-app-management-storage-query","eval_device_profile":{},"domain":"app_management","task_complexity":"simple","language":"zh","benchmark_layer":"L2","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["app-management"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2496:4bdb3be2880c5744"},"openclaw_meta":{},"prompt":"请查询抖音占用的存储空间，并区分应用大小和数据大小。","response":"查询完成。以下是抖音占用的存储空间信息：\n\n应用名称：抖音\n\n存储空间详情：\n- 应用大小：指抖音安装包本身所占用的存储容量，即应用程序的安装体积。\n- 数据大小：指抖音在运行过程中产生的缓存、用户设置、下载内容、聊天记录等所占用的存储空间。\n\n通过查询抖音的存储数据，可以清楚地区分应用大小和数据大小两部分。如果您需要清理存储空间，可以优先清理数据部分中的缓存文件，以释放更多存储空间。如需进一步操作（如清除缓存或管理抖音的存储），请告知我。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":20876,"first_frame_ms":20876,"duration_ms":20876,"plan_steps":1,"response_chars":222,"expected_response_min_chars":30,"expected_tools":["getStorageSpaceOfApp"],"forbidden_tools":[],"allowed_capabilities":["app-management"],"allowed_tool_groups":[{"name":"getStorageSpaceOfApp","equivalent_tools":["getStorageSpaceOfApp"],"required":true,"completion_semantics":"该工具代表一条必需业务能力路径。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["抖音","存储","数据"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"getStorageSpaceOfApp","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"getStorageSpaceOfApp","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{},"tool_calls":[{"name":"getStorageSpaceOfApp","tool":"getStorageSpaceOfApp","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["抖音","存储","数据"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n查询完成。以下是抖音占用的存储空间信息：\n\n应用名称：抖音\n\n存储空间详情：\n- 应用大小：指抖音安装包本身所占用的存储容量，即应用程序的安装体积。\n- 数据大小：指抖音在运行过程中产生的缓存、用户设置、下载内容、聊天记录等所占用的存储空间。\n\n通过查询抖音的存储数据，可以清楚地区分应用大小和数据大小两部分。如果您需要清理存储空间，可以优先清理数据部分中的缓存文件，以释放更多存储空间。如需进一步操作（如清除缓存或管理抖音的存储），请告知我。\n\n\nsession_id: 20260624_115912_0e14f5","raw_output_chars":307,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_tool_calls":[{"name":"getStorageSpaceOfApp","tool":"getStorageSpaceOfApp","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"app-management","description":"应用与通知管理。覆盖应用分身管理、应用存储查询、默认应用设置、应用启停、通知开关/横幅/锁屏/角标/响铃/振动/置顶/消息类别管理。 Use when 用户要管理应用分身、查询应用存储、设置默认输入法/付款应用、结束应用、管理通知设置。 Triggers on: 应用, 通知, 分身, 卸载, 安装, 角标, 横幅, 锁屏通知。 Do NOT use for: 应用权限（privacy-security）、应用使用时长（digital-balance）。","skillType":"personal","runsOn":["phone"],"triggers":["应用","通知","分身","卸载","安装","默认应用","输入法","付款","角标","横幅","锁屏通知","通知管理","抖音","存储","数据","Douyin","storage","data","app","management"],"apiToolCount":27,"cliToolCount":2,"requiresConfirmation":false,"headings":["工具优先级","工具调用说明","工具清单","应用分身","[API] createCloneApp — 创建指定应用分身","[API] deleteCloneApp — 删除指定应用的分身","[API] queryCloneApp — 查询指定应用的分身信息","[API] getCloneAppList — 查询支持应用分身的应用","应用管理","[API] endRunningApp — 结束运行某个应用","[API] getStorageSpaceOfApp — 查询指定 app 的存储数据","[API] getDefaultPayApp — 查询默认付款应用"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"getStorageSpaceOfApp","tool":"getStorageSpaceOfApp","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-app-management-storage-query` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-app-management-storage-query\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
