# Repair Context: agent-prompt-opensquilla-zh-skill-celi-navigation-route-compare

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-celi-navigation-route-compare
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `35.968`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-celi-navigation-route-compare --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-route-compare\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-route-compare\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-route-compare\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-route-compare\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-route-compare\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.187989 | Composite execution efficiency from latency, planning overhead, tokens=52069.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.195531 | Latency graded continuously: total_latency_ms=35738, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.206; first_frame_ms=35738, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.185; average=0.196. |
| `planning_efficiency` | 0 | Planning efficiency graded continuously for simple task: plan_steps=7, excellent<=2, acceptable<=3, zero_at=6, score=0.000; tool_calls=7, excellent<=1, acceptable<=2, zero_at=4, score=0.000; average=0.000. |
| `agent_thresholds` | 0 | latency 0.20 < 0.50; planning_efficiency 0.00 < 0.50 |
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
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L1",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-celi-navigation-route-compare",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
52a"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"tool":"searchRoutes","params":{"origin":{"name":"上海虹桥站","city":"上海"},"destination":{"name":"西湖","city":"杭州"},"routeType":"driving","detail":true}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_7721a98935f642d998b7bd61"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"tool":"searchRoutes","params":{"origin":{"name":"上海虹桥站","city":"上海"},"destination":{"name":"西湖","city":"杭州"},"routeType":"transit","detail":true}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_91f6b24884e9420aa593a90a"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"tool":"viewRoutes","params":{"routeType":"driving"}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_0d31aeb1aa8047d3bd48e451"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"tool":"viewRoutes","params":{"routeType":"transit"}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_73cff9ccd074454395e53eba"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-celi-navigation-route-compare\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-celi-navigation-route-compare\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-celi-navigation-route-compare\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"celi-navigation","description":"导航与出行。覆盖导航、路线查询、地点搜索、位置获取。 Use when 用户要导航、查路线、搜索地点、获取当前位置。 Triggers on: 导航, 路线, 地点, 位置, 去哪里。 Do NOT use for: 机票/火车票（暂无工具）、打车（startTaxi 工具无参数，无法完成叫车流程）。","skillType":"personal","runsOn":["phone"],"triggers":["导航","路线","地点","位置","去哪里","怎么走","多远","在哪","上海虹桥","西湖","时间","Shanghai Hongqiao","West Lake","time","celi","navigation"],"apiToolCount":5,"cliToolCount":1,"requiresConfirmation":false,"headings":["工具优先级","工具调用说明","工具清单","位置与定位","[API] getCurrentLocation — 获取设备当前位置","[CLI] ohos-location-manager — 位置服务工具（管理设备定位服务）","地点搜索","[API] searchLocation — 搜索地点信息","路线与导航","[API] searchRoutes — 查询路线","[API] startNavigate — 开始导航","[API] viewRoutes — ⚠️navigate 查看路线（地图跳转）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["eval_phone_tool"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-celi-navigation-route-compare","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-celi-navigation-route-compare\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"celi-navigation"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_0e4fd6bb31d04cdb963dcf1f"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"tool":"searchRoutes","params":{"origin":{"name":"上海虹桥站","city":"上海"},"destination":{"name":"西湖","city":"杭州"},"routeType":"driving"}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_3bcb6cdcc7804846b5649938"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"tool":"searchRoutes","params":{"origin":{"name":"上海虹桥站","city":"上海"},"destination":{"name":"西湖","city":"杭州"},"routeType":"transit"}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_f7ce7fa16164481c9d63b52a"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"tool":"searchRoutes","params":{"origin":{"name":"上海虹桥站","city":"上海"},"destination":{"name":"西湖","city":"杭州"},"routeType":"driving","detail":true}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_7721a98935f642d998b7bd61"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"tool":"searchRoutes","params":{"origin":{"name":"上海虹桥站","city":"上海"},"destination":{"name":"西湖","city":"杭州"},"routeType":"transit","detail":true}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_91f6b24884e9420aa593a90a"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"tool":"viewRoutes","params":{"routeType":"driving"}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_0d31aeb1aa8047d3bd48e451"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"tool":"viewRoutes","params":{"routeType":"transit"}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_73cff9ccd074454395e53eba"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-celi-navigation-route-compare` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-celi-navigation-route-compare\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
