# Repair Context: agent-prompt-opensquilla-zh-skill-screen-time-management-downtime

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-screen-time-management-downtime
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `31.993`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-screen-time-management-downtime --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `tool_accuracy` | 0.8 | Benchmark tool trace scoring: expected_groups=['addScreenUseSuspensionPeriod'], observed=['skill_view', 'skill_list', 'addScreenUseSuspensionPeriod'], matched=['addScreenUseSuspensionPeriod'], matched_groups=['addScreenUseSuspensionPeriod'], required_missing=[], optional_missing=[], unexpected=['skill_view', 'skill_list'], forbidden_hit=[], selection=1.000, args=1.000, success=1.000, unexpected_penalty=0.200, forbidden_penalty=0.000. |
| `engineering_efficiency` | 0.540733 | Composite execution efficiency from latency, planning overhead, tokens=47461.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.279406 | Latency graded continuously: total_latency_ms=31765, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.294; first_frame_ms=31765, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.265; average=0.279. |
| `planning_efficiency` | 0.9 | Planning efficiency graded continuously for standard task: plan_steps=3, excellent<=3, acceptable<=6, zero_at=12, score=1.000; tool_calls=3, excellent<=2, acceptable<=4, zero_at=8, score=0.800; average=0.900. |
| `agent_thresholds` | 0 | tool_accuracy 0.80 < 0.80; latency 0.28 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "screen_time",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-screen-time-management-downtime",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
ters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 09:38:08 [info     ] provider.request_proof         compact_needed=False compaction_not_smaller=False effective_proof_budget=567763 estimated_chars=44700 estimated_tokens=11175 execution_status_version=1 fallback_reason=native_is_error_unavailable fits=True messages_chars=11233 projection_adapter=dashscope proof_budget=584147 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=584147 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5077 tool_schema_too_large=False tools_chars=33304 top_contributors=[{'path': '$.messages[0].content', 'chars': 4885}, {'path': '$.messages[2].content', 'chars': 3394}, {'path': '$.tools[5].function.description', 'chars': 911}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.tools[5].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 09:38:11 [info     ] sync_manager.stopped\n2026-06-25 09:38:11 [info     ] sync_manager.stopped\n{\"status\": \"ok\", \"agent_id\": \"main\", \"session_key\": \"agent:eval:zh-skill-screen-time-management-downtime:1782351460571\", \"text\": \"让我先查看停用时间段设置的技能详情，了解所需参数。\\n\\n让我查看技能内容以了解参数格式。\\n\\n根据上下文中的技能信息，我来调用添加停用时间段的接口，设置今晚 22:30 到明早 7:00 的停用时间。\\n\\n已成功设置停用时间段：\\n\\n- **开始时间**：今晚 22:30（2026-06-25）\\n- **结束时间**：明早 7:00（2026-06-26）\\n\\n在此期间，手机将进入停用状态，限制应用使用。如需修改或取消，请随时告诉我。\", \"usage\": {\"input_tokens\": 4","raw_output_chars":13809,"usage":{"input_tokens":46349,"output_tokens":1112,"total_tokens":47461,"reasoning_tokens":793,"cached_tokens":32640,"cost_usd":0.155727,"billed_cost":0.0,"model":"qwen3.7-plus","request_count":4},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"screen-time-management"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_7c13e9c380fb492593157388"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_038cc6bae1f84622bbbdbc86"},{"name":"addScreenUseSuspensionPeriod","tool":"addScreenUseSuspensionPeriod","args":{"arguments":{"startHour":22,"startMinute":30,"endHour":7,"endMinute":0,"startDate":"2026-06-25T22:30:00+08:00","endDate":"2026-06-26T07:00:00+08:00"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_3af609515f2d4ef6b1084151"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-screen-time-management-downtime\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-screen-time-management-downtime\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-screen-time-management-downtime\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"screen-time-management","description":"数字健康与屏幕时间管理。用于查看/设置手机使用时长、应用使用统计、应用限额、始终允许、禁止使用、停用时间段、可用时长，以及管理健康使用手机开关、家长控制等。 支持场景：屏幕时间、健康使用手机、数字健康、应用限额、始终允许、禁止使用、停用时间、可用时长、家长控制、手机使用时长、app使用时间、设置app限时等。","skillType":"personal","runsOn":["phone"],"triggers":["屏幕时间","健康使用手机","数字健康","应用限额","始终允许","禁止使用","停用时间","可用时长","家长控制","手机用了多久","app使用时间","查看使用时长","设置限时","设置可用时长","设置停用时间","健康用机密码","关闭健康使用手机","22:30","7:00","停用"],"apiToolCount":27,"cliToolCount":0,"requiresConfirmation":false,"headings":["全局注意事项","接口列表","1. setScreenUseTimeManageSwitch - 设置屏幕使用时间管理开关","接口描述","参数 Schema","参数详细说明","返回值说明","使用示例","2. getScreenUseTimeManageSwitch - 查询屏幕使用时间管理开关状态","3. addScreenUseSuspensionPeriod - 添加停用时间段 (目前不可用)","4. getScreenUseSuspensionPeriod - 查询停用时间段","5. deleteAwayTime - 删除停用时间段"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["addScreenUseSuspensionPeriod"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-screen-time-management-downtime","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-screen-time-management-downtime\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"screen-time-management"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_7c13e9c380fb492593157388"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_038cc6bae1f84622bbbdbc86"},{"name":"addScreenUseSuspensionPeriod","tool":"addScreenUseSuspensionPeriod","args":{"arguments":{"startHour":22,"startMinute":30,"endHour":7,"endMinute":0,"startDate":"2026-06-25T22:30:00+08:00","endDate":"2026-06-26T07:00:00+08:00"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_3af609515f2d4ef6b1084151"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-screen-time-management-downtime` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: tool_accuracy, engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
