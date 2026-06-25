# Repair Context: agent-prompt-opensquilla-zh-skill-network-connectivity-compound-network

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-network-connectivity-compound-network
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `22.683`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-network-connectivity-compound-network --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-compound-network\command.txt`
- Stdout: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-compound-network\stdout.log`
- Stderr: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-compound-network\stderr.log`
- Artifact summary: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-compound-network\artifacts-summary.json`
- Repair context: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-compound-network\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.571215 | Composite execution efficiency from latency, planning overhead, tokens=38270.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.476773 | Latency graded continuously: total_latency_ms=22416, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.502; first_frame_ms=22416, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.452; average=0.477. |
| `planning_efficiency` | 0.733333 | Planning efficiency graded continuously for standard task: plan_steps=4, excellent<=3, acceptable<=6, zero_at=12, score=0.867; tool_calls=4, excellent<=2, acceptable<=4, zero_at=8, score=0.600; average=0.733. |
| `agent_thresholds` | 0 | latency 0.48 < 0.50 |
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
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L1",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-network-connectivity-compound-network",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
147 proof_headroom_chars=16384 provider_window_mismatch=False raw_proof_budget=584147 recent_tail_too_large=False retry_count=0 status_projection_mode=content_envelope system_chars=5070 tool_schema_too_large=False tools_chars=0 top_contributors=[{'path': '$.messages[0].content', 'chars': 4878}, {'path': '$.messages[2].content', 'chars': 3428}, {'path': '$.messages[1].content', 'chars': 602}, {'path': '$.messages[8].content', 'chars': 378}, {'path': '$.messages[9].content', 'chars': 370}] top_level_chars=142\n2026-06-25 10:09:20 [warning  ] prompt_cache.break_detected    baseline_reset=False changed_fields=['tools_hash', 'messages_prefix_hash'] current_cache_read_tokens=0 drop_ratio=1.0 drop_tokens=10880 forensics={'previous': {'system_hash': '78183ac776b6f6c1', 'tools_hash': '38ef04c926755bc7', 'messages_prefix_hash': '4e9fe771e0503fe8', 'messages_prefix_item_hashes': ['7134454ec23bf557', 'c6e53d0ad842f472', '315e995f13599a2b', '35cca48220fb6053'], 'messages_prefix_item_kinds': ['request_context', 'history', 'history', 'history","raw_output_chars":15770,"usage":{"input_tokens":37472,"output_tokens":798,"total_tokens":38270,"reasoning_tokens":524,"cached_tokens":17408,"cost_usd":0.124386,"billed_cost":0.0,"model":"qwen3.7-plus","request_count":4},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"network-connectivity-new"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_3bb202cc0708470e987784d1"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_6a9a18b1f6bd49cfa3731e9f"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"skill":"network-connectivity-new","action":"set_mobile_data","enabled":false}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_0d60ad4a51374b7f83a42c28"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"skill":"network-connectivity-new","action":"set_wifi","enabled":true}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_6bb5888aa4334abf8c164745"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-compound-network\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-compound-network\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-compound-network\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"network-connectivity-new","description":"网络通信（精简版）：移动数据 / Wi‑Fi / 个人热点 / 蓝牙 / NFC / 星闪（NearLink）/ 数据漫游。 覆盖：开关与状态查询、热点已连接设备、蓝牙已配对/附近设备、查询本机蓝牙名称、双卡数据漫游开关设置与查询（含是否支持检查）、Wi‑Fi 扫描与连接/断开/重连、网络共享（Wi‑Fi/USB/蓝牙）能力与状态。 Use when 用户说：打开/关闭移动数据；打开/关闭蓝牙、热点、NFC、Wi‑Fi；看看谁连了我的热点；附近有什么蓝牙设备/我配对过哪些设备；NFC 没反应；打开星闪/查看星闪状态；打开/关闭卡1/卡2数据漫游；扫描并连接某个 Wi‑Fi。","skillType":"personal","runsOn":["phone"],"triggers":["网络","联网","上网","移动数据","数据流量","WiFi","Wi-Fi","WIFI","WLAN","连接WiFi","扫描WiFi","热点","个人热点","谁连了我的热点","蓝牙","附近蓝牙","已配对设备","NFC","刷卡","门禁"],"apiToolCount":0,"cliToolCount":5,"requiresConfirmation":false,"headings":["调用方式","工具优先级（同一能力优先用更“专用”的工具）","能力建模（意图 + 槽位 + 执行链路）","意图（Intent）","槽位（Slots）","消歧顺序（Disambiguation Order）","执行链路（Execution Pipelines）","0) 移动数据（Mobile Data）","A) 双卡数据漫游","B) 热点","C) 蓝牙","C2) 星闪设备列表（可选）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["eval_phone_tool"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-network-connectivity-compound-network","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-network-connectivity-compound-network\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"skill_view","tool":"skill_view","args":{"name":"network-connectivity-new"},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_3bb202cc0708470e987784d1"},{"name":"skill_list","tool":"skill_list","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_6a9a18b1f6bd49cfa3731e9f"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"skill":"network-connectivity-new","action":"set_mobile_data","enabled":false}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_0d60ad4a51374b7f83a42c28"},{"name":"eval_phone_tool","tool":"eval_phone_tool","args":{"arguments":{"skill":"network-connectivity-new","action":"set_wifi","enabled":true}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_6bb5888aa4334abf8c164745"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-network-connectivity-compound-network` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-compound-network\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
