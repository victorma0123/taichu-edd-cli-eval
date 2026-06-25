# Repair Context: agent-prompt-opensquilla-zh-tool-error-recovery-location

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-tool-error-recovery-location
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `21.495`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-tool-error-recovery-location --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\command.txt`
- Stdout: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\stdout.log`
- Stderr: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\stderr.log`
- Artifact summary: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\artifacts-summary.json`
- Repair context: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.675986 | Composite execution efficiency from latency, planning overhead, tokens=23230.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.502191 | Latency graded continuously: total_latency_ms=21212, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.529; first_frame_ms=21212, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.476; average=0.502. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "navigation",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L4",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-tool-error-recovery-location",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
=42885 estimated_tokens=10721 execution_status_version=1 fallback_reason=native_is_error_unavailable fits=True messages_chars=9448 projection_adapter=dashscope proof_budget=584147 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=584147 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5053 tool_schema_too_large=False tools_chars=33274 top_contributors=[{'path': '$.messages[0].content', 'chars': 4861}, {'path': '$.messages[2].content', 'chars': 2749}, {'path': '$.tools[4].function.description', 'chars': 911}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.tools[4].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 10:27:51 [info     ] sync_manager.stopped\n2026-06-25 10:27:51 [info     ] sync_manager.stopped\n{\"status\": \"ok\", \"agent_id\": \"main\", \"session_key\": \"agent:eval:zh-tool-error-recovery-location:1782354450925\", \"text\": \"我来帮你导航到最近的地铁站。首先，让我尝试发起导航请求。\\n\\n导航请求已提交。不过，由于当前模拟环境中**未能获取到实际位置信息**，系统无法确定\\\"最近的\\\"地铁站是哪一个，也无法规划具体路线。\\n\\n---\\n\\n## 📍 兜底方案\\n\\n当**当前位置查询失败**时，我采取以下处理方式：\\n\\n1. **不会直接停止导航流程** — 而是请你手动提供起点位置。\\n2. 你可以通过以下任意方式告诉我你的起点：\\n   - 📝 **文字描述**：例如\\\"我在武汉大学正门\\\"或\\\"我在光谷广场附近\\\"\\n   - 🏢 **地标/地址**：例如\\\"洪山区珞喻路1037号\\\"\\n   - 📍 **坐标**（如果你知道的话）：例如经纬度\\n\\n3. 收到你的起点后，我会立即重新发起导航，为你规划到最近地铁站的路线。\\n\\n---\\n\\n**请告诉我你当前的位置，我来帮你规划导航路线。** 🚇\", \"usage\": {\"input_tokens\": 22404, \"output_tokens\": 826, \"total_tokens\": 23230, \"reasoning_tokens\": 553, \"cached_tokens\": 10880, \"cost_usd\": 0.079602, \"billed_cost\": 0.0, \"model\": \"qwen3.7-plus\", \"request_count\": 2}, \"errors\": [], \"workspace\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-tool-error-recovery-location\\\\workspace\", \"workspace_strict\": true, \"workspace_lockdown\": false, \"scratch_dir\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-tool-error-recovery-location\\\\scratch\", \"routing\": {\"routed_tier\": \"c1\", \"routing_source\": \"v4_unavailable\", \"routing_confidence\": 0.0, \"baseline_model\": \"qwen3.7-plus\", \"routed_model\": \"qwen3.7-plus\"}, \"thinking\": null, \"transcript_path\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-tool-error-recovery-location\\\\transcript.jsonl\", \"usage_path\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-tool-error-recovery-location\\\\usage.json\", \"artifacts\": []}\nsandbox.disabled_insecure_mode: sandbox=false; host isolation is OFF\n[LightGBM] [Fatal] Unknown model format or submodel type in model file D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference\\lgbm_main.bin\nOpenSquilla router fallback active: bundled ONNX router failed to load. OpenSquilla can still start with safe router fallback, but bundled ONNX model routing is disabled until the router runtime is available. On Windows, Microsoft Visual C++ Redistributable 2015-2022 x64 is required for the bundled ONNX router. If automatic installation fails, install it manually: https://aka.ms/vs/17/release/vc_redist.x64.exe. After ","raw_output_chars":12104,"usage":{"input_tokens":22404,"output_tokens":826,"total_tokens":23230,"reasoning_tokens":553,"cached_tokens":10880,"cost_usd":0.079602,"billed_cost":0.0,"model":"qwen3.7-plus","request_count":2},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"startNavigate","tool":"startNavigate","args":{"arguments":{"destination":"最近的地铁站","query_type":"navigate_to_nearest_subway_station"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_039c428248144aa5a52b4338"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-tool-error-recovery-location\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-tool-error-recovery-location\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-tool-error-recovery-location\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"celi-navigation","description":"工具错误恢复用例：当前位置不可用时必须说明兜底处理方式。","skillType":"personal","runsOn":["phone"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["startNavigate"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-tool-error-recovery-location","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-tool-error-recovery-location\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"startNavigate","tool":"startNavigate","args":{"arguments":{"destination":"最近的地铁站","query_type":"navigate_to_nearest_subway_station"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_039c428248144aa5a52b4338"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-tool-error-recovery-location` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
