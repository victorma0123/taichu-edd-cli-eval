# Repair Context: agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-bluetooth-device

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-network-connectivity-new-new-bluetooth-device
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `31.292`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-network-connectivity-new-new-bluetooth-device --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-bluetooth-device\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-bluetooth-device\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-bluetooth-device\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-bluetooth-device\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-bluetooth-device\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `tool_accuracy` | 0.8 | Benchmark tool trace scoring: expected_groups=['getBluetoothDeviceName'], observed=['skill_view', 'skill_list', 'getBluetoothDeviceName', 'getBluetoothDeviceName', 'getBluetoothDeviceName'], matched=['getBluetoothDeviceName'], matched_groups=['getBluetoothDeviceName'], required_missing=[], optional_missing=[], unexpected=['skill_view', 'skill_list'], forbidden_hit=[], selection=1.000, args=1.000, success=1.000, unexpected_penalty=0.200, forbidden_penalty=0.000. |
| `engineering_efficiency` | 0.267439 | Composite execution efficiency from latency, planning overhead, tokens=50521.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.29431 | Latency graded continuously: total_latency_ms=31059, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.310; first_frame_ms=31059, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.279; average=0.294. |
| `planning_efficiency` | 0.1 | Planning efficiency graded continuously for simple task: plan_steps=5, excellent<=2, acceptable<=3, zero_at=6, score=0.200; tool_calls=5, excellent<=1, acceptable<=2, zero_at=4, score=0.000; average=0.100. |
| `agent_thresholds` | 0 | tool_accuracy 0.80 < 0.80; latency 0.29 < 0.50; planning_efficiency 0.10 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "network_connectivity",
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-network-connectivity-new-new-bluetooth-device",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
].function.description', 'chars': 911}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.tools[4].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 09:30:49 [warning  ] prompt_cache.break_detected    baseline_reset=False changed_fields=['messages_prefix_hash'] current_cache_read_tokens=0 drop_ratio=1.0 drop_tokens=10880 forensics={'previous': {'system_hash': 'd693ced385fdf4bf', 'tools_hash': 'c56673118ce0b909', 'messages_prefix_hash': '9b64a45bf3cd87fa', 'messages_prefix_item_hashes': ['7134454ec23bf557', '549051f4ee0c8264', '14b6ebc3ec98ea22', 'e8bf3bc9099283cb'], 'messages_pref","raw_output_chars":16702,"usage":{"input_tokens":49511,"output_tokens":1010,"total_tokens":50521,"reasoning_tokens":742,"cached_tokens":21760,"cost_usd":0.163683,"billed_cost":0.0,"model":"qwen3.7-plus","request_count":5},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"network-connectivity-new"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_8e7f5d3281eb4e16a02537c9"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_48b621625d7c48f89a1acdd2"},{"name":"getBluetoothDeviceName","tool":"getBluetoothDeviceName","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_731493bc5f564f4b9288f980"},{"name":"getBluetoothDeviceName","tool":"getBluetoothDeviceName","args":{"arguments":{"query":"connected_devices"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_f68678aef1bc4d029d1b450e"},{"name":"getBluetoothDeviceName","tool":"getBluetoothDeviceName","args":{"arguments":{"action":"list_connected","device_type":"all"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_fa17df564f3d4b6ea7b97d01"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-new-new-bluetooth-device\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-new-new-bluetooth-device\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-new-new-bluetooth-device\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"network-connectivity-new","description":"网络通信（精简版）：移动数据 / Wi‑Fi / 个人热点 / 蓝牙 / NFC / 星闪（NearLink）/ 数据漫游。 覆盖：开关与状态查询、热点已连接设备、蓝牙已配对/附近设备、查询本机蓝牙名称、双卡数据漫游开关设置与查询（含是否支持检查）、Wi‑Fi 扫描与连接/断开/重连、网络共享（Wi‑Fi/USB/蓝牙）能力与状态。 Use when 用户说：打开/关闭移动数据；打开/关闭蓝牙、热点、NFC、Wi‑Fi；看看谁连了我的热点；附近有什么蓝牙设备/我配对过哪些设备；NFC 没反应；打开星闪/查看星闪状态；打开/关闭卡1/卡2数据漫游；扫描并连接某个 Wi‑Fi。","skillType":"personal","runsOn":["phone"],"triggers":["网络","联网","上网","移动数据","数据流量","WiFi","Wi-Fi","WIFI","WLAN","连接WiFi","扫描WiFi","热点","个人热点","谁连了我的热点","蓝牙","附近蓝牙","已配对设备","NFC","刷卡","门禁"],"apiToolCount":0,"cliToolCount":5,"requiresConfirmation":false,"headings":["调用方式","工具优先级（同一能力优先用更“专用”的工具）","能力建模（意图 + 槽位 + 执行链路）","意图（Intent）","槽位（Slots）","消歧顺序（Disambiguation Order）","执行链路（Execution Pipelines）","0) 移动数据（Mobile Data）","A) 双卡数据漫游","B) 热点","C) 蓝牙","C2) 星闪设备列表（可选）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["getBluetoothDeviceName"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-network-connectivity-new-new-bluetooth-device","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-network-connectivity-new-new-bluetooth-device\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"network-connectivity-new"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_8e7f5d3281eb4e16a02537c9"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_48b621625d7c48f89a1acdd2"},{"name":"getBluetoothDeviceName","tool":"getBluetoothDeviceName","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_731493bc5f564f4b9288f980"},{"name":"getBluetoothDeviceName","tool":"getBluetoothDeviceName","args":{"arguments":{"query":"connected_devices"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_f68678aef1bc4d029d1b450e"},{"name":"getBluetoothDeviceName","tool":"getBluetoothDeviceName","args":{"arguments":{"action":"list_connected","device_type":"all"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_fa17df564f3d4b6ea7b97d01"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-bluetooth-device` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: tool_accuracy, engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-bluetooth-device\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
