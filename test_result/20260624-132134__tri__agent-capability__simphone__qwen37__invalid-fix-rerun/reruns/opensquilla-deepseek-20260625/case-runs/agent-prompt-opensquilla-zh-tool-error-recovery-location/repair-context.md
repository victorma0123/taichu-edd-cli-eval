# Repair Context: agent-prompt-opensquilla-zh-tool-error-recovery-location

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-tool-error-recovery-location
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `29.242`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-tool-error-recovery-location --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `tool_accuracy` | 0.8 | Benchmark tool trace scoring: expected_groups=['startNavigate'], observed=['skill_view', 'skill_list', 'startNavigate'], matched=['startNavigate'], matched_groups=['startNavigate'], required_missing=[], optional_missing=[], unexpected=['skill_view', 'skill_list'], forbidden_hit=[], selection=1.000, args=1.000, success=1.000, unexpected_penalty=0.200, forbidden_penalty=0.000. |
| `engineering_efficiency` | 0.567057 | Composite execution efficiency from latency, planning overhead, tokens=34718.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.337904 | Latency graded continuously: total_latency_ms=28994, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.356; first_frame_ms=28994, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.320; average=0.338. |
| `planning_efficiency` | 0.9 | Planning efficiency graded continuously for standard task: plan_steps=3, excellent<=3, acceptable<=6, zero_at=12, score=1.000; tool_calls=3, excellent<=2, acceptable<=4, zero_at=8, score=0.800; average=0.900. |
| `agent_thresholds` | 0 | tool_accuracy 0.80 < 0.80; latency 0.34 < 0.50 |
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
est_proof         compact_needed=False compaction_not_smaller=False effective_proof_budget=567763 estimated_chars=43647 estimated_tokens=10911 execution_status_version=1 fallback_reason=native_is_error_unavailable fits=True messages_chars=10210 projection_adapter=dashscope proof_budget=584147 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=584147 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5078 tool_schema_too_large=False tools_chars=33274 top_contributors=[{'path': '$.messages[0].content', 'chars': 4886}, {'path': '$.messages[2].content', 'chars': 2749}, {'path': '$.tools[4].function.description', 'chars': 911}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.tools[4].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 15:22:25 [info     ] sync_manager.stopped\n2026-06-25 15:22:26 [info     ] sync_manager.stopped\n{\"status\": \"ok\", \"agent_id\": \"main\", \"session_key\": \"agent:eval:zh-tool-error-recovery-location:1782372117486\", \"text\": \"我来先加载导航技能，然后尝试为您导航到最近的地铁站。\\n\\n让我查看可用的技能列表，并尝试使用模拟手机的导航工具。\\n\\n## 导航结果说明\\n\\n我尝试为您执行导航到最近地铁站的操作，以下是执行情况：\\n\\n### 当前状态\\n\\n1. **导航技能（celi-navigation）**：未能成功加载，该技能在当前环境中不可用。\\n2. **startNavigate 工具调用**：工具返回了一个模拟的桩响应（stub），并**未真正查询到您的当前位置**，也没有获取到实际的地铁站路线数据。\\n\\n> ⚠️ **当前位置查询未能成功获取真实定位信息。**\\n\\n---\\n\\n### 兜底方案\\n\\n按照您的要求，我不会直接停止，而是提供以下兜底方案：\\n\\n**请您手动提供起点位置**，您可以告诉我以下任一信息：\\n\\n- 📍 **当前所在地点名称**（例如：\\\"我在武汉光谷广场\\\"）\\n- 📍 **交叉路口或标志性建筑**（例如：\\\"中山大道与江汉路交汇处\\\"）\\n- 📍 **大致坐标**（如果您知道的话）\\n\\n提供起点后，我将重新尝试为您规划到最近地铁站的导航路线。\\n\\n---\\n\\n请告诉我您的起点位置，我继续为您处理！ 🦐\", \"usage\": {\"input_tokens\": 33800, \"output_tokens\": 918, \"total_tokens\": 34718, \"reasoning_tokens\": 561, \"cached_tokens\": 21760, \"cost_usd\": 0.11517, \"billed_cost\": 0.0, \"model\": \"qwen3.7-plus\", \"request_count\": 3}, \"errors\": [], \"workspace\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-tool-error-recovery-location__deepseek-rerun-20260625\\\\workspace\", \"workspace_strict\": true, \"workspace_lockdown\": false, \"scratch_dir\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-tool-error-recovery-location__deepseek-rerun-20260625\\\\scratch\", \"routing\": {\"routed_tier\": \"c1\", \"routi","raw_output_chars":13258,"usage":{"input_tokens":33800,"output_tokens":918,"total_tokens":34718,"reasoning_tokens":561,"cached_tokens":21760,"cost_usd":0.11517,"billed_cost":0.0,"model":"qwen3.7-plus","request_count":3},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"celi-navigation"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_1884abaa7fce4c7a9e233a04"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_a62398af7ac942dfa374f18b"},{"name":"startNavigate","tool":"startNavigate","args":{"arguments":{"destination":"最近的地铁站","destinationType":"subway_station"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_a6ae32a1df5f4cd69da2d8d8"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-tool-error-recovery-location__deepseek-rerun-20260625\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-tool-error-recovery-location__deepseek-rerun-20260625\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-tool-error-recovery-location__deepseek-rerun-20260625\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/deepseek-v4-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"celi-navigation","description":"工具错误恢复用例：当前位置不可用时必须说明兜底处理方式。","skillType":"personal","runsOn":["phone"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["startNavigate"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-tool-error-recovery-location","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-tool-error-recovery-location\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"celi-navigation"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_1884abaa7fce4c7a9e233a04"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_a62398af7ac942dfa374f18b"},{"name":"startNavigate","tool":"startNavigate","args":{"arguments":{"destination":"最近的地铁站","destinationType":"subway_station"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_a6ae32a1df5f4cd69da2d8d8"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-tool-error-recovery-location` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: tool_accuracy, engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-tool-error-recovery-location\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
