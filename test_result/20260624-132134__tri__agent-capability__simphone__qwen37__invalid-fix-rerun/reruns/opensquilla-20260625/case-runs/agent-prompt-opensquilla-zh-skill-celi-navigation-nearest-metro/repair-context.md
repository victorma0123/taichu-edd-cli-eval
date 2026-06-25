# Repair Context: agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-celi-navigation-nearest-metro
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `24.524`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-celi-navigation-nearest-metro --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.646869 | Composite execution efficiency from latency, planning overhead, tokens=47659.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.437486 | Latency graded continuously: total_latency_ms=24277, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.461; first_frame_ms=24277, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.414; average=0.437. |
| `agent_thresholds` | 0 | latency 0.44 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "navigation",
  "task_complexity": "complex",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-celi-navigation-nearest-metro",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
rs': 4906}, {'path': '$.messages[2].content', 'chars': 3308}, {'path': '$.tools[4].function.description', 'chars': 911}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.tools[4].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 09:23:52 [info     ] provider.request_proof         compact_needed=False compaction_not_smaller=False effective_proof_budget=567763 estimated_chars=45585 estimated_tokens=11396 execution_status_version=1 fallback_reason=native_is_error_unavailable fits=True messages_chars=11384 projection_adapter=dashscope proof_budget=584147 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=584147 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5100 tool_schema_too_large=False tools_chars=34038 top_contributors=[{'path': '$.messages[0].content', 'chars': 4906}, {'path': '$.messages[2].content', 'chars': 3308}, {'path': '$.tools[4].function.description', 'chars': 911}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.tools[4].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 09:24:02 [info     ] sync_manager.stopped\n2026-06-25 09:24:02 [info     ] sync_manager.stopped\n{\"status\": \"ok\", \"agent_id\": \"main\", \"session_key\": \"agent:eval:zh-skill-celi-navigation-nearest-metro:1782350618502\", \"text\": \"我来帮你完成这个任务。首先获取当前位置，然后搜索最近的地铁站，最后启动导航。\\n\\n好的，已获取当前位置并搜索到附近的地铁站。现在启动导航到最近的地铁站：\\n\\n[[reply_to_current]]\\n\\n已完成导航流程，以下是执行结果和说明：\\n\\n## ✅ 导航到最近地铁站\\n\\n| 步骤 | 操作 | 状态 |\\n|------|------|------|\\n| 1️⃣ 获取当前位置 | `getCurrentLocation` | ✅ 已完成 |\\n| 2️⃣ 搜索附近地铁站 | `searchLocati","raw_output_chars":14513,"usage":{"input_tokens":46886,"output_tokens":773,"total_tokens":47659,"reasoning_tokens":222,"cached_tokens":32640,"cost_usd":0.152253,"billed_cost":0.0,"model":"qwen3.7-plus","request_count":4},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"getCurrentLocation","tool":"getCurrentLocation","args":{"arguments":{}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_b176824d58c645bf919ee405"},{"name":"searchLocation","tool":"searchLocation","args":{"arguments":{"query":"地铁站","nearCurrentLocation":true}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_82cd20b028df42a482c4b273"},{"name":"startNavigate","tool":"startNavigate","args":{"arguments":{"destination":"最近的地铁站","mode":"walking"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_723bf37401c94536a161a765"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-celi-navigation-nearest-metro\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-celi-navigation-nearest-metro\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-celi-navigation-nearest-metro\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"celi-navigation","description":"导航与出行。覆盖导航、路线查询、地点搜索、位置获取。 Use when 用户要导航、查路线、搜索地点、获取当前位置。 Triggers on: 导航, 路线, 地点, 位置, 去哪里。 Do NOT use for: 机票/火车票（暂无工具）、打车（startTaxi 工具无参数，无法完成叫车流程）。","skillType":"personal","runsOn":["phone"],"triggers":["导航","路线","地点","位置","去哪里","怎么走","多远","在哪","地铁站","navigate","metro","location","celi","navigation"],"apiToolCount":5,"cliToolCount":1,"requiresConfirmation":false,"headings":["工具优先级","工具调用说明","工具清单","位置与定位","[API] getCurrentLocation — 获取设备当前位置","[CLI] ohos-location-manager — 位置服务工具（管理设备定位服务）","地点搜索","[API] searchLocation — 搜索地点信息","路线与导航","[API] searchRoutes — 查询路线","[API] startNavigate — 开始导航","[API] viewRoutes — ⚠️navigate 查看路线（地图跳转）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["getCurrentLocation","searchLocation","startNavigate"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-celi-navigation-nearest-metro","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-celi-navigation-nearest-metro\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"getCurrentLocation","tool":"getCurrentLocation","args":{"arguments":{}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_b176824d58c645bf919ee405"},{"name":"searchLocation","tool":"searchLocation","args":{"arguments":{"query":"地铁站","nearCurrentLocation":true}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_82cd20b028df42a482c4b273"},{"name":"startNavigate","tool":"startNavigate","args":{"arguments":{"destination":"最近的地铁站","mode":"walking"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_723bf37401c94536a161a765"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
