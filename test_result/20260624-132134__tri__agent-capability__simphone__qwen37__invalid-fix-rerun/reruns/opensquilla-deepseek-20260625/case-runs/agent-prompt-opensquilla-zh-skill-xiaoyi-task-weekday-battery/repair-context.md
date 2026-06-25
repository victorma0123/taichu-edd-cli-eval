# Repair Context: agent-prompt-opensquilla-zh-skill-xiaoyi-task-weekday-battery

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-xiaoyi-task-weekday-battery
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `21.957`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-xiaoyi-task-weekday-battery --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-weekday-battery\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-weekday-battery\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-weekday-battery\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-weekday-battery\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-weekday-battery\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `tool_accuracy` | 0.8 | Benchmark tool trace scoring: expected_groups=['createAutomation'], observed=['skill_view', 'skill_list', 'createXiaoyiTask'], matched=['createXiaoyiTask'], matched_groups=['createAutomation'], required_missing=[], optional_missing=[], unexpected=['skill_view', 'skill_list'], forbidden_hit=[], selection=1.000, args=1.000, success=1.000, unexpected_penalty=0.200, forbidden_penalty=0.000. Equivalent tool groups applied: [createAutomation, createTask, createXiaoyiTask]. |
| `engineering_efficiency` | 0.671606 | Composite execution efficiency from latency, planning overhead, tokens=38412.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.492459 | Latency graded continuously: total_latency_ms=21673, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.518; first_frame_ms=21673, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.467; average=0.492. |
| `agent_thresholds` | 0 | tool_accuracy 0.80 < 0.80; latency 0.49 < 0.50 |
| `passed` | 0 | One or more checks failed. |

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
  "prompt_id": "zh-skill-xiaoyi-task-weekday-battery",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
ption', 'chars': 496}] top_level_chars=142\n2026-06-25 15:19:06 [info     ] provider.request_proof         compact_needed=False compaction_not_smaller=False effective_proof_budget=547689 estimated_chars=11844 estimated_tokens=2961 execution_status_version=1 fallback_reason=native_is_error_unavailable fits=True messages_chars=11690 projection_adapter=dashscope proof_budget=564073 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=564073 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5120 tool_schema_too_large=False tools_chars=0 top_contributors=[{'path': '$.messages[0].content', 'chars': 4926}, {'path': '$.messages[2].content', 'chars': 3175}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.messages[8].content', 'chars': 602}, {'path': '$.messages[7].tool_calls[0].function.arguments', 'chars': 486}] top_level_chars=142\n2026-06-25 15:19:11 [warning  ] prompt_cache.break_detected    baseline_reset=False changed_fields=['tools_hash', 'messages_prefix_hash'] current_cache_read_tokens=0 drop_ratio=1.0 drop_tokens=10496 forensics={'previous': {'system_hash': 'c00609234a478881', 'tools_hash': '2a67f7282d1fcb74', 'messages_prefix_hash': 'be4b506ab122a0df', 'messages_prefix_item_hashes': ['7134454ec23bf557', 'bcc8d63fa4f11c73', '97c2940492ebf036', 'e7de5700df91bfca'], 'messages_prefix_item_kinds': ['request_context', 'history', 'hist","raw_output_chars":15849,"usage":{"input_tokens":37632,"output_tokens":780,"total_tokens":38412,"reasoning_tokens":436,"cached_tokens":20992,"cost_usd":0.124596,"billed_cost":0.0,"model":"qwen3.7-max","request_count":4},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"xiaoyi-task"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_f05377a8099f44ac9d41c4d0"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_7ab71f0c877946d8916ecb32"},{"name":"createXiaoyiTask","tool":"createXiaoyiTask","args":{"arguments":{"task_type":"condition_and_time","time_trigger":{"cron":"0 8 * * 1-5","description":"工作日早上8:00","timezone":"Asia/Shanghai"},"condition":{"type":"battery_below","threshold":40,"description":"电量低于40%"},"action":{"type":"notification","content":"电量不足40%，记得带充电器！"},"name":"工作日低电量提醒带充电器"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_26cd378372f34612b590e8b1"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-xiaoyi-task-weekday-battery__deepseek-rerun-20260625\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-xiaoyi-task-weekday-battery__deepseek-rerun-20260625\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-xiaoyi-task-weekday-battery__deepseek-rerun-20260625\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/deepseek-v4-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"xiaoyi-task","description":"小艺任务Skill。用于创建基于时间（如每天）或基于事件条件（如收到特定短信）触发的自动化任务。 用户要求“创建/查看/删除小艺任务”或表达周期性/条件性意图时触发。 采用渐进式披露：Agent 在创建、查看、删除任务时，需读取本文件以了解具体操作流程及底层原理。 Triggers on: 小艺任务, 创建小艺任务, 每天帮我, 定时, 如果...就..., 当我收到...就..., 周期性执行","skillType":"personal","runsOn":["phone"],"triggers":["小艺任务","创建小艺任务","每天帮我","定时","每小时","每分钟","周期性执行","每天执行","帮我追踪","如果","当我收到","查看小艺任务","删除小艺任务","工作日","8","40","weekday","8:00","xiaoyi","task"],"apiToolCount":0,"cliToolCount":0,"requiresConfirmation":false,"headings":["原理","1. 创建小艺任务","2. 查看小艺任务","3. 删除小艺任务"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["createXiaoyiTask","createTask","createAutomation"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-xiaoyi-task-weekday-battery","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-xiaoyi-task-weekday-battery\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"xiaoyi-task"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_f05377a8099f44ac9d41c4d0"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_7ab71f0c877946d8916ecb32"},{"name":"createXiaoyiTask","tool":"createXiaoyiTask","args":{"arguments":{"task_type":"condition_and_time","time_trigger":{"cron":"0 8 * * 1-5","description":"工作日早上8:00","timezone":"Asia/Shanghai"},"condition":{"type":"battery_below","threshold":40,"description":"电量低于40%"},"action":{"type":"notification","content":"电量不足40%，记得带充电器！"},"name":"工作日低电量提醒带充电器"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_26cd378372f34612b590e8b1"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-xiaoyi-task-weekday-battery` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: tool_accuracy, engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-xiaoyi-task-weekday-battery\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
