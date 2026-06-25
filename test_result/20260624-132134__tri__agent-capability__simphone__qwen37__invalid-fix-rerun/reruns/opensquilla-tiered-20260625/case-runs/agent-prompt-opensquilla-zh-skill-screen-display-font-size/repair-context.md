# Repair Context: agent-prompt-opensquilla-zh-skill-screen-display-font-size

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-screen-display-font-size
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `14.443`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-screen-display-font-size --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-display-font-size\command.txt`
- Stdout: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-display-font-size\stdout.log`
- Stderr: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-display-font-size\stderr.log`
- Artifact summary: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-display-font-size\artifacts-summary.json`
- Repair context: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-display-font-size\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.71572 | Composite execution efficiency from latency, planning overhead, tokens=37223.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.668266 | Latency graded continuously: total_latency_ms=14219, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.712; first_frame_ms=14219, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.625; average=0.668. |
| `planning_efficiency` | 0.9 | Planning efficiency graded continuously for standard task: plan_steps=3, excellent<=3, acceptable<=6, zero_at=12, score=1.000; tool_calls=3, excellent<=2, acceptable<=4, zero_at=8, score=0.800; average=0.900. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "screen_display",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L1",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-screen-display-font-size",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
oo_large=False tools_chars=33278 top_contributors=[{'path': '$.messages[0].content', 'chars': 4865}, {'path': '$.messages[2].content', 'chars': 3315}, {'path': '$.tools[4].function.description', 'chars': 911}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.tools[4].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 10:14:26 [info     ] provider.request_proof         compact_needed=False compaction_not_smaller=False effective_proof_budget=567763 estimated_chars=11221 estimated_tokens=2805 execution_status_version=1 fallback_reason=native_is_error_unavailable fits=True messages_chars=11067 projection_adapter=dashscope proof_budget=584147 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=584147 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5057 tool_schema_too_large=False tools_chars=0 top_contributors=[{'path': '$.messages[0].content', 'chars': 4865}, {'path': '$.messages[2].content', 'chars': 3315}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.messages[8].content', 'chars': 391}, {'path': '$.messages[4].content', 'chars': 273}] top_level_chars=142\n2026-06-25 10:14:28 [warning  ] prompt_cache.break_detected    baseline_reset=False changed_fields=['tools_hash', 'messages_prefix_hash'] current_cache_read_tokens=0 drop_ratio=1.0 drop_tokens=10880 forensics={'previous': {'system_hash': 'ebbf5e9963451d3d', 'tools_hash': '38ef04c926755bc7', 'messages_prefix_hash': 'de17e7f78ebb6899', 'messages_prefix_item_hashes': ['7134454ec23bf557', '48a2406708e06e66', 'c9c3839f0a52b917', '5b11e6eed7cb8551'], 'messages_prefix_item_kinds': ['request_context', 'history', 'history', 'history'], 'cache_control_hash': '2e47f442ec20","raw_output_chars":15525,"usage":{"input_tokens":36912,"output_tokens":311,"total_tokens":37223,"reasoning_tokens":168,"cached_tokens":17408,"cost_usd":0.115401,"billed_cost":0.0,"model":"qwen3.7-plus","request_count":4},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"screen-display"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_c8e5ddfb8e14408ab3d6ada9"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_0740a0036014411286a56ae9"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"action":"adjust_font_size","direction":"increase","steps":1,"change_display_size":false}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_73a200db0db448f4a2d73e3f"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-screen-display-font-size\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-screen-display-font-size\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-screen-display-font-size\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"screen-display","description":"屏幕显示与外观管理。Use when 用户要开关手电筒、调亮度、开关自动亮度/护眼模式/深色模式，调整字体大小、字重、显示大小、刷新率、色温、休眠时长，或重置屏幕朗读语速/音调/默认设置/手势。 Triggers on: 亮度, 深色模式, 护眼模式, 字体, 字重, 显示大小, 刷新率, 色温, 休眠, 手电筒, 屏幕朗读. Do NOT use for: 音量与播放控制(audio-media)、省电模式(power-battery)、网络开关(network-connectivity)、闹钟与日程(time-manager)。","skillType":"personal","runsOn":["phone"],"triggers":["亮度","暗一点","亮一点","自动亮度","护眼模式","深色模式","字体","字重","显示大小","刷新率","色温","休眠","手电筒","屏幕朗读","一级","font size","one level","display size","screen","display"],"apiToolCount":6,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","工具优先级","触发与不触发","触发","不触发","意图判断规则","1. 手电筒","2. 亮度与蓝光过滤","3. 护眼与深色","4. 字体、显示大小、色温、刷新率与休眠","5. 屏幕朗读重置","参数规则"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["eval_phone_tool"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-screen-display-font-size","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-screen-display-font-size\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"screen-display"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_c8e5ddfb8e14408ab3d6ada9"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_0740a0036014411286a56ae9"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"action":"adjust_font_size","direction":"increase","steps":1,"change_display_size":false}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_73a200db0db448f4a2d73e3f"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-screen-display-font-size` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-display-font-size\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
