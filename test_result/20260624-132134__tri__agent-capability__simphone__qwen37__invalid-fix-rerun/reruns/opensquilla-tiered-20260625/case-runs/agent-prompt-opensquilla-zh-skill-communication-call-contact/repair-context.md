# Repair Context: agent-prompt-opensquilla-zh-skill-communication-call-contact

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-communication-call-contact
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `21.627`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-communication-call-contact --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-call-contact\command.txt`
- Stdout: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-call-contact\stdout.log`
- Stderr: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-call-contact\stderr.log`
- Artifact summary: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-call-contact\artifacts-summary.json`
- Repair context: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-call-contact\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `tool_accuracy` | 0.9 | Benchmark tool trace scoring: expected_groups=['contactSearchByKeyword'], observed=['skill_view', 'contactSearchByKeyword', 'contactSearchByKeyword'], matched=['contactSearchByKeyword'], matched_groups=['contactSearchByKeyword'], required_missing=[], optional_missing=[], unexpected=['skill_view'], forbidden_hit=[], selection=1.000, args=1.000, success=1.000, unexpected_penalty=0.100, forbidden_penalty=0.000. |
| `engineering_efficiency` | 0.639305 | Composite execution efficiency from latency, planning overhead, tokens=38247.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.498454 | Latency graded continuously: total_latency_ms=21389, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.525; first_frame_ms=21389, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.472; average=0.498. |
| `planning_efficiency` | 0.9 | Planning efficiency graded continuously for standard task: plan_steps=3, excellent<=3, acceptable<=6, zero_at=12, score=1.000; tool_calls=3, excellent<=2, acceptable<=4, zero_at=8, score=0.800; average=0.900. |
| `agent_thresholds` | 0 | latency 0.50 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "communication",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-communication-call-contact",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
].function.description', 'chars': 911}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.tools[5].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 10:06:10 [info     ] provider.request_proof         compact_needed=False compaction_not_smaller=False effective_proof_budget=567763 estimated_chars=11745 estimated_tokens=2936 execution_status_version=1 fallback_reason=native_is_error_unavailable fits=True messages_chars=11591 projection_adapter=dashscope proof_budget=584147 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=584147 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5066 tool_schema_too_large=False tools_chars=0 top_contributors=[{'path': '$.messages[0].content', 'chars': 4874}, {'path': '$.messages[2].content', 'chars': 3451}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.messages[8].content', 'chars': 366}, {'path': '$.messages[6].content', 'chars': 338}] top_level_chars=142\n2026-06-25 10:06:16 [warning  ] prompt_cache.break_detected    baseline_reset=False changed_fields=['tools_hash', 'messages_prefix_hash'] current_cache_read_tokens=0 drop_ratio=1.0 drop_tokens=10880 forensics={'previous': {'system_hash': '9811bf7ea7fc21ec', 'tools_hash': '627fda6d281b7fb2', 'messages_prefix_hash': '632978ec9f4aca6a', 'messages_prefix_item_hashes': ['7134454ec23bf557', 'dd1fe64406b235cb', '5ced806fbeb85780', 'b8e785bd0ffa90d1'], 'messages_prefix_item_kinds': ['request_context', 'history', 'history', 'history'], 'cache_control_hash': 'ef0725","raw_output_chars":15586,"usage":{"input_tokens":37536,"output_tokens":711,"total_tokens":38247,"reasoning_tokens":516,"cached_tokens":21760,"cost_usd":0.123273,"billed_cost":0.0,"model":"qwen3.7-plus","request_count":4},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"communication"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_6637110d9c864588b084017c"},{"name":"contactSearchByKeyword","tool":"contactSearchByKeyword","args":{"arguments":{"keyword":"李四"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_86d14c84a9d94694bd326581"},{"name":"contactSearchByKeyword","tool":"contactSearchByKeyword","args":{"arguments":{"keyword":"李四","action":"search_contact"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_0a0083ed08224a5496c2fb15"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-communication-call-contact\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-communication-call-contact\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-communication-call-contact\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"communication","description":"通信（精简版）：电话拨打 / 畅连通话 / 短信（发送 + 搜索）。覆盖：拨打紧急号码/指定联系人、联系人重名或多号码消歧、最近通话回拨、按指定 SIM（如电信卡）拨号、获取默认短信卡、按联系人发送短信、回复式话术（如\"回复白毅说好的\"）的内容抽取；通过 `searchMessage` 按内容搜索短信。 Use when 用户说：打给110、打给某人、打电话（需要澄清）、打给最近通话的人、用电信卡打电话给xxx、获取SIM卡信息、畅连打电话/畅连视频、发短信/回复短信、获取默认短信卡信息、搜短信/查短信/找某条短信/查一下有没有快递短信/找快递短信。","skillType":"personal","runsOn":["phone"],"triggers":["打电话","拨号","打给","拨打","最近通话","回拨","电信","联通","移动","SIM","卡1","卡2","畅连","MeeTime","视频通话","语音通话","联系人","通讯录","短信","发短信"],"apiToolCount":7,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","能力建模（意图 + 槽位 + 消歧 + 执行链路）","意图（Intent）","槽位（Slots）","通话相关","短信相关","消歧顺序（Disambiguation Order）","执行链路（Execution Pipelines）","A) 解析被叫对象 → `calleeNumber`","A1) 从通话记录推断常用卡槽 → `slotId`（可选，少问）","A2) 解析短信收件人 → `smsRecipientNumber`","B) 解析线路 → `slotId`（仅当需要指定卡拨号）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["contactSearchByKeyword"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-communication-call-contact","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-communication-call-contact\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"communication"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_6637110d9c864588b084017c"},{"name":"contactSearchByKeyword","tool":"contactSearchByKeyword","args":{"arguments":{"keyword":"李四"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_86d14c84a9d94694bd326581"},{"name":"contactSearchByKeyword","tool":"contactSearchByKeyword","args":{"arguments":{"keyword":"李四","action":"search_contact"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_0a0083ed08224a5496c2fb15"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-communication-call-contact` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: tool_accuracy, engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-call-contact\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
