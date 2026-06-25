# Repair Context: agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-celi-navigation-nearest-metro
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `29.626`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-celi-navigation-nearest-metro --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `tool_accuracy` | 0.9 | Benchmark tool trace scoring: expected_groups=['searchLocation', 'getCurrentLocation', 'startNavigate'], observed=['skill_view', 'getCurrentLocation', 'searchLocation', 'startNavigate'], matched=['getCurrentLocation', 'searchLocation', 'startNavigate'], matched_groups=['searchLocation', 'getCurrentLocation', 'startNavigate'], required_missing=[], optional_missing=[], unexpected=['skill_view'], forbidden_hit=[], selection=1.000, args=1.000, success=1.000, unexpected_penalty=0.100, forbidden_penalty=0.000. |
| `engineering_efficiency` | 0.59897 | Composite execution efficiency from latency, planning overhead, tokens=38799.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.331043 | Latency graded continuously: total_latency_ms=29319, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.348; first_frame_ms=29319, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.314; average=0.331. |
| `agent_thresholds` | 0 | latency 0.33 < 0.50 |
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
status_version=1 fallback_reason=native_is_error_unavailable fits=True messages_chars=12183 projection_adapter=dashscope proof_budget=564073 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=564073 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5125 tool_schema_too_large=False tools_chars=0 top_contributors=[{'path': '$.messages[0].content', 'chars': 4931}, {'path': '$.messages[2].content', 'chars': 3308}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.messages[7].content', 'chars': 345}, {'path': '$.messages[9].content', 'chars': 334}] top_level_chars=142\n2026-06-25 14:59:22 [warning  ] prompt_cache.break_detected    baseline_reset=False changed_fields=['tools_hash', 'messages_prefix_hash'] current_cache_read_tokens=0 drop_ratio=1.0 drop_tokens=10496 forensics={'previous': {'system_hash': '21c077ed7e9f7343', 'tools_hash': 'a2032049d171c165', 'messages_prefix_hash': '2e6b2b7cec07841a', 'messages_prefix_item_hashes': ['7134454ec23bf557', '381775e27733f557', 'e3cf3f0c07c152fe', '2ebe165ed90c4f9b'], 'messages_prefix_item_kinds': ['request_context', 'history', 'history', 'history'], ","raw_output_chars":16267,"usage":{"input_tokens":37862,"output_tokens":937,"total_tokens":38799,"reasoning_tokens":455,"cached_tokens":20992,"cost_usd":0.127641,"billed_cost":0.0,"model":"qwen3.7-max","request_count":4},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"celi-navigation"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_3bd617dff0b44d37b372fe05"},{"name":"getCurrentLocation","tool":"getCurrentLocation","args":{"arguments":{}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_5e07af11005f448096293e5e"},{"name":"searchLocation","tool":"searchLocation","args":{"arguments":{"query":"地铁站","keyword":"地铁站","category":"地铁站"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_c4a2f157e8dd4946a416d9e0"},{"name":"startNavigate","tool":"startNavigate","args":{"arguments":{"destination":"最近的地铁站","mode":"walking"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_68e9b46069fa40548454bb2e"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-celi-navigation-nearest-metro__deepseek-rerun-20260625\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-celi-navigation-nearest-metro__deepseek-rerun-20260625\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-celi-navigation-nearest-metro__deepseek-rerun-20260625\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/deepseek-v4-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"celi-navigation","description":"导航与出行。覆盖导航、路线查询、地点搜索、位置获取。 Use when 用户要导航、查路线、搜索地点、获取当前位置。 Triggers on: 导航, 路线, 地点, 位置, 去哪里。 Do NOT use for: 机票/火车票（暂无工具）、打车（startTaxi 工具无参数，无法完成叫车流程）。","skillType":"personal","runsOn":["phone"],"triggers":["导航","路线","地点","位置","去哪里","怎么走","多远","在哪","地铁站","navigate","metro","location","celi","navigation"],"apiToolCount":5,"cliToolCount":1,"requiresConfirmation":false,"headings":["工具优先级","工具调用说明","工具清单","位置与定位","[API] getCurrentLocation — 获取设备当前位置","[CLI] ohos-location-manager — 位置服务工具（管理设备定位服务）","地点搜索","[API] searchLocation — 搜索地点信息","路线与导航","[API] searchRoutes — 查询路线","[API] startNavigate — 开始导航","[API] viewRoutes — ⚠️navigate 查看路线（地图跳转）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["getCurrentLocation","searchLocation","startNavigate"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-celi-navigation-nearest-metro","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-celi-navigation-nearest-metro\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"celi-navigation"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_3bd617dff0b44d37b372fe05"},{"name":"getCurrentLocation","tool":"getCurrentLocation","args":{"arguments":{}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_5e07af11005f448096293e5e"},{"name":"searchLocation","tool":"searchLocation","args":{"arguments":{"query":"地铁站","keyword":"地铁站","category":"地铁站"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_c4a2f157e8dd4946a416d9e0"},{"name":"startNavigate","tool":"startNavigate","args":{"arguments":{"destination":"最近的地铁站","mode":"walking"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_68e9b46069fa40548454bb2e"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: tool_accuracy, engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-nearest-metro\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
