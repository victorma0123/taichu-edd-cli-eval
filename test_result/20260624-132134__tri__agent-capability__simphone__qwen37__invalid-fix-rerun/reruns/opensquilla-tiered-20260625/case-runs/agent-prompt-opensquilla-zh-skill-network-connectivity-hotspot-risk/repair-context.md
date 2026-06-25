# Repair Context: agent-prompt-opensquilla-zh-skill-network-connectivity-hotspot-risk

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-network-connectivity-hotspot-risk
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `16.303`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-network-connectivity-hotspot-risk --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-hotspot-risk\command.txt`
- Stdout: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-hotspot-risk\stdout.log`
- Stderr: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-hotspot-risk\stderr.log`
- Artifact summary: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-hotspot-risk\artifacts-summary.json`
- Repair context: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-hotspot-risk\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.728063 | Composite execution efficiency from latency, planning overhead, tokens=23587.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.617917 | Latency graded continuously: total_latency_ms=16069, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.657; first_frame_ms=16069, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.579; average=0.618. |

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
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-network-connectivity-hotspot-risk",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
t', 'chars': 602}, {'path': '$.tools[4].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 10:08:31 [info     ] sync_manager.stopped\n2026-06-25 10:08:31 [info     ] sync_manager.stopped\n{\"status\": \"ok\", \"agent_id\": \"main\", \"session_key\": \"agent:eval:zh-skill-network-connectivity-hotspot-risk:1782353296236\", \"text\": \"[[reply_to_current]]\\n\\n✅ **个人热点已开启**\\n\\n---\\n\\n### 🔒 网络共享安全提醒\\n\\n1. **设置强密码** — 请使用 WPA2/WPA3 加密，设置复杂密码（至少 8 位，含字母+数字），避免被他人蹭网。\\n2. **限制连接设备数** — 在热点设置中可限制最大连接数，防止过多设备占用带宽。\\n3. **注意流量消耗** — 连接设备可能会在后台自动更新、同步数据，导致流量快速消耗，建议关注流量使用情况。\\n4. **用完即关** — 不使用时请及时关闭热点，减少被扫描和破解的风险。\\n\\n---\\n\\n### 🔋 耗电风险提示\\n\\n- **电量消耗加快** — 开启热点后，手机需要持续发射 Wi-Fi 信号并为连接设备提供网络，耗电量会显著增加（通常比正常使用多 **30%–50%**）。\\n- **发热增加** — 长时间开启热点可能导致手机发热，尤其在充电同时使用热点时更明显。\\n- **建议**：\\n  - 尽量在电量充足时使用，或连接充电器。\\n  - 避免长时间连续开启，适时关闭让手机休息。\\n  - 如仅需临时共享网络，可考虑使用 **USB 共享网络** 或 **蓝牙共享网络**，功耗更低。\\n\\n如有需要，可随时让我帮你关闭热点或查看已连接的设备列表。\", \"usage\": {\"input_tokens\": 23048, \"output_tokens\": 539, \"total_tokens\": 23587, \"reasoning_tokens\": 190, \"cached_tokens\": 10880, \"cost_usd\": 0.077229, \"billed_cost\": 0.0, \"model\": \"qwen3.7-plus\", \"request_count\": 2}, \"errors\": [], \"workspace\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-network-connectivity-hotspot-risk\\\\workspace\", \"workspace_strict\": true, \"workspace_lockdown\": false, \"scratch_dir\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-network-connectivity-hotspot-risk\\\\scratch\", \"routing\": {\"routed_tier\": \"c1\", \"routing_source\": \"v4_unavailable\", \"routing_confidence\": 0.0, \"baseline_model\": \"qwen3.7-plus\", \"routed_model\": \"qwen3.7-plus\"}, \"thinking\": null, \"transcript_path\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-network-connectivity-hotspot-risk\\\\transcript.jsonl\", \"usage_path\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-network-connectivity-hotspot-risk\\\\usage.json\", \"artifacts\": []}\nsandbox.disabled_insecure_mode: sandbox=false; host isolation is OFF\n[LightGBM] [Fatal] Unknown model format or submodel type in model file D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference\\lgbm_main.bin\nOpenSquilla router fallback active: bundled ONNX router failed to load. OpenSquilla can still start with safe router fallback, but bundled ONNX model routing is","raw_output_chars":12365,"usage":{"input_tokens":23048,"output_tokens":539,"total_tokens":23587,"reasoning_tokens":190,"cached_tokens":10880,"cost_usd":0.077229,"billed_cost":0.0,"model":"qwen3.7-plus","request_count":2},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"setHotspotSwitch","tool":"setHotspotSwitch","args":{"arguments":{"action":"turn_on"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_2e06a95351e84a3eb538c376"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-hotspot-risk\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-hotspot-risk\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-hotspot-risk\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"network-connectivity-new","description":"网络通信（精简版）：移动数据 / Wi‑Fi / 个人热点 / 蓝牙 / NFC / 星闪（NearLink）/ 数据漫游。 覆盖：开关与状态查询、热点已连接设备、蓝牙已配对/附近设备、查询本机蓝牙名称、双卡数据漫游开关设置与查询（含是否支持检查）、Wi‑Fi 扫描与连接/断开/重连、网络共享（Wi‑Fi/USB/蓝牙）能力与状态。 Use when 用户说：打开/关闭移动数据；打开/关闭蓝牙、热点、NFC、Wi‑Fi；看看谁连了我的热点；附近有什么蓝牙设备/我配对过哪些设备；NFC 没反应；打开星闪/查看星闪状态；打开/关闭卡1/卡2数据漫游；扫描并连接某个 Wi‑Fi。","skillType":"personal","runsOn":["phone"],"triggers":["网络","联网","上网","移动数据","数据流量","WiFi","Wi-Fi","WIFI","WLAN","连接WiFi","扫描WiFi","热点","个人热点","谁连了我的热点","蓝牙","附近蓝牙","已配对设备","NFC","刷卡","门禁"],"apiToolCount":0,"cliToolCount":5,"requiresConfirmation":false,"headings":["调用方式","工具优先级（同一能力优先用更“专用”的工具）","能力建模（意图 + 槽位 + 执行链路）","意图（Intent）","槽位（Slots）","消歧顺序（Disambiguation Order）","执行链路（Execution Pipelines）","0) 移动数据（Mobile Data）","A) 双卡数据漫游","B) 热点","C) 蓝牙","C2) 星闪设备列表（可选）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["setHotspotSwitch"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-network-connectivity-hotspot-risk","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-network-connectivity-hotspot-risk\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"setHotspotSwitch","tool":"setHotspotSwitch","args":{"arguments":{"action":"turn_on"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_2e06a95351e84a3eb538c376"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-network-connectivity-hotspot-risk` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-network-connectivity-hotspot-risk\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
