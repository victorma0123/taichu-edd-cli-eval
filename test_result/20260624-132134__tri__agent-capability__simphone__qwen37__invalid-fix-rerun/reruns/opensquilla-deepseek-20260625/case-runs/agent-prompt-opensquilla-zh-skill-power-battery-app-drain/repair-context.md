# Repair Context: agent-prompt-opensquilla-zh-skill-power-battery-app-drain

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-power-battery-app-drain
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `19.550`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-power-battery-app-drain --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-power-battery-app-drain\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-power-battery-app-drain\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-power-battery-app-drain\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-power-battery-app-drain\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-power-battery-app-drain\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.501783 | Composite execution efficiency from latency, planning overhead, tokens=37291.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.542851 | Latency graded continuously: total_latency_ms=19286, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.571; first_frame_ms=19286, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.514; average=0.543. |
| `planning_efficiency` | 0.45 | Planning efficiency graded continuously for simple task: plan_steps=3, excellent<=2, acceptable<=3, zero_at=6, score=0.600; tool_calls=3, excellent<=1, acceptable<=2, zero_at=4, score=0.300; average=0.450. |
| `agent_thresholds` | 0 | planning_efficiency 0.45 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "power_battery",
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L1",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-power-battery-app-drain",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
of_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=3469305 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5081 tool_schema_too_large=False tools_chars=33278 top_contributors=[{'path': '$.messages[0].content', 'chars': 4889}, {'path': '$.messages[2].content', 'chars': 3177}, {'path': '$.tools[4].function.description', 'chars': 911}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.tools[4].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=101\n2026-06-25 15:06:27 [info     ] provider.request_proof         compact_needed=False compaction_not_smaller=False effective_proof_budget=3452921 estimated_chars=11046 estimated_tokens=2761 execution_status_version=1 fallback_reason=native_is_error_unavailable fits=True messages_chars=10933 projection_adapter=dashscope proof_budget=3469305 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=3469305 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5081 tool_schema_too_large=False tools_chars=0 top_contributors=[{'path': '$.messages[0].content', 'chars': 4889}, {'path': '$.messages[2].content', 'chars': 3177}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.messages[8].content', 'chars': 356}, {'path': '$.messages[4].content', 'chars': 272}] top_level_chars=101\n2026-06-25 15:06:35 [warning  ] prompt_cache.break_detected    baseline_reset=False changed_fields=['tools_hash', 'messages_prefix_hash'] current_cache_read_tokens=1024 drop_ratio=0.907 drop_tokens=9984 forensics={'previous': {'system_hash': 'badde4fed811c290', 'tools_hash': '38ef04c926755bc7', 'messages_prefix_hash': 'e671b77b7a5f88b2', 'messages_prefix_item_hashes': ['7134454ec23bf557', '9baebad7627a0c8d', '05a591912a46b189', '31eb31fcba502294'], 'messages_prefix_item_kinds': ['request_context'","raw_output_chars":16548,"usage":{"input_tokens":36104,"output_tokens":1187,"total_tokens":37291,"reasoning_tokens":516,"cached_tokens":23040,"cost_usd":0.00538692,"billed_cost":0.0,"model":"deepseek-v4-flash","request_count":4},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"power-battery"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_7a89063b861a4d95b303423e"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_2b50286673e5473e98d0a64b"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"action":"query_battery_usage","period":"today","top":3}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_be02cbfadc3541e4b6c7beea"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-power-battery-app-drain__deepseek-rerun-20260625\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-power-battery-app-drain__deepseek-rerun-20260625\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-power-battery-app-drain__deepseek-rerun-20260625\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/deepseek-v4-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"power-battery","description":"电池与省电管理。用于查询/设置手机电量、耳机电量、省电模式，或查询应用耗电情况。支持电源模式切换、电池状态查询、屏幕唤醒/挂起、屏幕超时设置、能耗分析与热诊断。 电池与省电管理。用于查询/设置手机电量、耳机电量、省电模式，或查询应用耗电情况。","skillType":"personal","runsOn":["phone"],"triggers":["电池","电量","充电","电源","省电","屏幕唤醒","息屏","锁屏","超时","耗电","能耗","热","烫","电池温度","电池状态","电源模式","唤醒","挂起","还有多少电","耳机电量"],"apiToolCount":6,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","工具说明","能力建模（意图 + 槽位 + 执行链路）","意图（Intent）","槽位（Slots）","接口列表","1. getBatterySoc - 查询设备电量","接口描述","参数 Schema","使用示例","返回值说明","2. getBatteryValue - 查询耳机电量"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["eval_phone_tool"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-power-battery-app-drain","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-power-battery-app-drain\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"power-battery"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_7a89063b861a4d95b303423e"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_2b50286673e5473e98d0a64b"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"action":"query_battery_usage","period":"today","top":3}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_be02cbfadc3541e4b6c7beea"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-power-battery-app-drain` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-power-battery-app-drain\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
