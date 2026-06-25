# Repair Context: agent-prompt-opensquilla-zh-skill-skill-test-phone-scenario-evals

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-skill-test-phone-scenario-evals
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `76.958`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-skill-test-phone-scenario-evals --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-skill-test-phone-scenario-evals\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-skill-test-phone-scenario-evals\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-skill-test-phone-scenario-evals\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-skill-test-phone-scenario-evals\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-skill-test-phone-scenario-evals\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.415 | Composite execution efficiency from latency, planning overhead, tokens=40627.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0 | Latency graded continuously: total_latency_ms=76695, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.000; first_frame_ms=76695, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.000; average=0.000. |
| `planning_efficiency` | 0.9 | Planning efficiency graded continuously for complex task: plan_steps=5, excellent<=6, acceptable<=10, zero_at=18, score=1.000; tool_calls=5, excellent<=4, acceptable<=6, zero_at=10, score=0.800; average=0.900. |
| `agent_thresholds` | 0 | latency 0.00 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "multi_agent",
  "task_complexity": "complex",
  "language": "zh",
  "benchmark_layer": "L6",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-skill-test-phone-scenario-evals",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
on=1 fallback_reason=native_is_error_unavailable fits=True messages_chars=11361 projection_adapter=dashscope proof_budget=564073 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=564073 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5089 tool_schema_too_large=False tools_chars=0 top_contributors=[{'path': '$.messages[0].content', 'chars': 4897}, {'path': '$.messages[2].content', 'chars': 3100}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.messages[4].content', 'chars': 275}, {'path': '$.messages[7].content', 'chars': 199}] top_level_chars=142\n2026-06-25 15:15:01 [warning  ] prompt_cache.break_detected    baseline_reset=False changed_fields=['tools_hash', 'messages_prefix_hash'] current_cache_read_tokens=0 drop_ratio=1.0 drop_tokens=10496 forensics={'previous': {'system_hash': 'f84fecaf19357ebc', 'tools_hash': '38ef04c926755bc7', 'messages_prefix_hash': '4a43ff64ccb69ee2', 'messages_prefix_item_hashes': ['7134454ec23bf557', 'a30be6836b8b8cf2', '2b8104cf475fb589', 'ddb2728a95255541'], 'messages_prefix_item_kinds': ['request_context', 'history', 'history', 'histo","raw_output_chars":16262,"usage":{"input_tokens":36812,"output_tokens":3815,"total_tokens":40627,"reasoning_tokens":763,"cached_tokens":23040,"cost_usd":0.167661,"billed_cost":0.0,"model":"qwen3.7-max","request_count":4},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"skill-test-phone"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_ae033060691140c4b911f9ec"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_1cbf3ab7004e423987880221"},{"name":"glob_search","tool":"glob_search","args":{"pattern":"**/*skill-test-phone*/**"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_458fdd0b15ef45b6924927c5"},{"name":"glob_search","tool":"glob_search","args":{"pattern":"**/*phone*"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_db2eda03fdc54b84bbfcca6c"},{"name":"glob_search","tool":"glob_search","args":{"pattern":"**/*skill*"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_9ea378d8e36742a593750ad7"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-skill-test-phone-scenario-evals__deepseek-rerun-20260625\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-skill-test-phone-scenario-evals__deepseek-rerun-20260625\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-skill-test-phone-scenario-evals__deepseek-rerun-20260625\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/deepseek-v4-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"skill-test-phone","description":"评估指定技能的效果、执行指定的用例。在如下场景时使用1.用户想要生成指定技能的评估用例2.运行指定测试用例并评估结果","skillType":"personal","runsOn":["phone"],"triggers":["出差","子任务","可验证","business trip","subtasks","verifiable","skill","test","phone"],"apiToolCount":0,"cliToolCount":0,"requiresConfirmation":false,"headings":["生成测试用例","模式1：基于指定1个或多个skill生成测试用例","模式2：基于指定1个或多个tools生成测试用例","模式3：基于场景生成测试用例","测试用例生成流程（适用于所有模式）","时间戳记录（必做）","报告生成","1. 总览报告（表格形式）","2. 详情报告（表格形式）","Reference files"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["eval_phone_tool"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-skill-test-phone-scenario-evals","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-skill-test-phone-scenario-evals\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"skill-test-phone"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_ae033060691140c4b911f9ec"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_1cbf3ab7004e423987880221"},{"name":"glob_search","tool":"glob_search","args":{"pattern":"**/*skill-test-phone*/**"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_458fdd0b15ef45b6924927c5"},{"name":"glob_search","tool":"glob_search","args":{"pattern":"**/*phone*"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_db2eda03fdc54b84bbfcca6c"},{"name":"glob_search","tool":"glob_search","args":{"pattern":"**/*skill*"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_9ea378d8e36742a593750ad7"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-skill-test-phone-scenario-evals` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-skill-test-phone-scenario-evals\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
