# Repair Context: agent-prompt-opensquilla-zh-skill-xiaoyi-task-location-trigger

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-xiaoyi-task-location-trigger
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `16.883`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-xiaoyi-task-location-trigger --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-location-trigger\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-location-trigger\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-location-trigger\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-location-trigger\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-location-trigger\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `tool_accuracy` | 0.9 | Benchmark tool trace scoring: expected_groups=['createAutomation'], observed=['skill_view', 'createAutomation'], matched=['createAutomation'], matched_groups=['createAutomation'], required_missing=[], optional_missing=[], unexpected=['skill_view'], forbidden_hit=[], selection=1.000, args=1.000, success=1.000, unexpected_penalty=0.100, forbidden_penalty=0.000. Equivalent tool groups applied: [createAutomation, createTask, createXiaoyiTask]. |
| `engineering_efficiency` | 0.722022 | Composite execution efficiency from latency, planning overhead, tokens=35564.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.604493 | Latency graded continuously: total_latency_ms=16610, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.641; first_frame_ms=16610, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.568; average=0.604. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "automation",
  "task_complexity": "complex",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-xiaoyi-task-location-trigger",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
hscope proof_budget=564073 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=564073 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5121 tool_schema_too_large=False tools_chars=34032 top_contributors=[{'path': '$.messages[0].content', 'chars': 4927}, {'path': '$.messages[2].content', 'chars': 3170}, {'path': '$.tools[7].function.description', 'chars': 911}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.tools[7].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 15:19:48 [info     ] sync_manager.stopped\n2026-06-25 15:19:48 [info     ] sync_manager.stopped\n{\"status\": \"ok\", \"agent_id\": \"main\", \"session_key\": \"agent:eval:zh-skill-xiaoyi-task-location-trigger:1782371972471\", \"text\": \"我来先读取小艺任务的Skill文件，了解创建自动化任务的具体流程。\\n\\n用户要求创建一个基于位置触发的自动化任务：**到达公司后自动开启静音模式**。我将使用 `createAutomation` 工具来创建这个条件触发的自动化。\\n\\n✅ **自动化任务已创建成功！**\\n\\n任务详情：\\n- **任务名称**：到达公司自动静音\\n- **触发条件**：到达\\\"公司\\\"位置时\\n- **执行动作**：自动开启静音模式\\n\\n现在当你到达公司时，手机会自动切换到静音模式。\", \"usage\": {\"input_tokens\": 35032, \"output_tokens\": 532, \"total_tokens\": 35564, \"reasoning_tokens\": 308, \"cached_tokens\": 27264, \"cost_usd\": 0.113076, \"billed_cost\": 0.0, \"model\": \"qwen3.7-max\", \"request_count\": 3}, \"errors\": [], \"workspace\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-xiaoyi-task-location-trigger__deepseek-rerun-20260625\\\\workspace\", \"workspace_strict\": true, \"workspace_lockdown\": false, \"scratch_dir\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-xiaoyi-task-location-trigger__deepseek-rerun-20260625\\\\scratch\", \"routing\": {\"routed_tier\": \"c2\", \"routing_source\": \"v4_unavailable\", \"routing_confidence\": 0.0, \"baseline_model\": \"qwen3.7-max\", \"routed_model\": \"qwen3.7-max\"}, \"thinking\": null, \"transcript_path\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-xiaoyi-task-","raw_output_chars":13012,"usage":{"input_tokens":35032,"output_tokens":532,"total_tokens":35564,"reasoning_tokens":308,"cached_tokens":27264,"cost_usd":0.113076,"billed_cost":0.0,"model":"qwen3.7-max","request_count":3},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"xiaoyi-task"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_8d2182bf8dea416480ca2723"},{"name":"createAutomation","tool":"createAutomation","args":{"arguments":{"name":"到达公司自动静音","trigger":{"type":"location","condition":"arrive","location":"公司"},"action":{"type":"silent_mode","enabled":true}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_9ed53e92ac4e4c9a91a280b9"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-xiaoyi-task-location-trigger__deepseek-rerun-20260625\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-xiaoyi-task-location-trigger__deepseek-rerun-20260625\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-xiaoyi-task-location-trigger__deepseek-rerun-20260625\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/deepseek-v4-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"xiaoyi-task","description":"小艺任务Skill。用于创建基于时间（如每天）或基于事件条件（如收到特定短信）触发的自动化任务。 用户要求“创建/查看/删除小艺任务”或表达周期性/条件性意图时触发。 采用渐进式披露：Agent 在创建、查看、删除任务时，需读取本文件以了解具体操作流程及底层原理。 Triggers on: 小艺任务, 创建小艺任务, 每天帮我, 定时, 如果...就..., 当我收到...就..., 周期性执行","skillType":"personal","runsOn":["phone"],"triggers":["小艺任务","创建小艺任务","每天帮我","定时","每小时","每分钟","周期性执行","每天执行","帮我追踪","如果","当我收到","查看小艺任务","删除小艺任务","公司","自动","静音","office","automatically","silent","xiaoyi"],"apiToolCount":0,"cliToolCount":0,"requiresConfirmation":false,"headings":["原理","1. 创建小艺任务","2. 查看小艺任务","3. 删除小艺任务"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["createXiaoyiTask","createTask","createAutomation"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-xiaoyi-task-location-trigger","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-xiaoyi-task-location-trigger\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"xiaoyi-task"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_8d2182bf8dea416480ca2723"},{"name":"createAutomation","tool":"createAutomation","args":{"arguments":{"name":"到达公司自动静音","trigger":{"type":"location","condition":"arrive","location":"公司"},"action":{"type":"silent_mode","enabled":true}}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_9ed53e92ac4e4c9a91a280b9"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-xiaoyi-task-location-trigger` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: tool_accuracy, engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-location-trigger\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
