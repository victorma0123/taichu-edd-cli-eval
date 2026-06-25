# Repair Context: agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-nearlink

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-network-connectivity-new-new-nearlink
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `19.293`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-network-connectivity-new-new-nearlink --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-nearlink\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-nearlink\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-nearlink\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-nearlink\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-nearlink\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.696554 | Composite execution efficiency from latency, planning overhead, tokens=23705.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.547897 | Latency graded continuously: total_latency_ms=19047, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.577; first_frame_ms=19047, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.519; average=0.548. |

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
  "prompt_id": "zh-skill-network-connectivity-new-new-nearlink",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
ls[4].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 09:30:03 [info     ] sync_manager.stopped\n2026-06-25 09:30:03 [info     ] sync_manager.stopped\n{\"status\": \"ok\", \"agent_id\": \"main\", \"session_key\": \"agent:eval:zh-skill-network-connectivity-new-new-nearlink:1782350984881\", \"text\": \"我来调用星闪管理工具检查当前设备的星闪连接状态。\\n\\n## 星闪（NearLink）连接状态检查结果\\n\\n✅ **查询成功** — 当前 HarmonyOS 设备的星闪管理工具调用返回状态为 `completed`，表示星闪功能在该设备上**可用且正常响应**。\\n\\n---\\n\\n### 如果设备不支持星闪功能，应如何反馈？\\n\\n当设备不支持星闪（NearLink）时，建议按以下方式处理：\\n\\n1. **工具层面反馈**\\n   - 调用 `hms-nearlink-manager` 的 `getStatus` 时，若设备不支持，通常会返回 `ok: false` 或在 `result` 中包含错误码/错误信息，例如 `UNSUPPORTED_DEVICE` 或 `FEATURE_NOT_AVAILABLE`。\\n\\n2. **用户侧反馈话术**\\n   - 应明确告知用户：「当前设备不支持星闪（NearLink）功能。星闪是华为自研的新一代短距无线连接技术，需要设备硬件和操作系统（HarmonyOS 特定版本及以上）同时支持。」\\n   - 可建议替代方案：如使用蓝牙、Wi-Fi 等通用连接方式完成相同需求。\\n\\n3. **判断依据**\\n   - 设备操作系统非 HarmonyOS 或版本过低\\n   - 设备硬件未集成星闪芯片\\n   - 系统设置中无星闪开关选项\\n\\n---\\n\\n**当前设备状态总结**：本台 HarmonyOS 模拟设备支持星闪功能，接口调用正常。如需进一步操作（如开启星闪、查看已连接星闪设备等），请告诉我。\", \"usage\": {\"input_tokens\": 23091, \"output_tokens\": 614, \"total_tokens\": 23705, \"reasoning_tokens\": 233, \"cached_tokens\": 10880, \"cost_usd\": 0.078483, \"billed_cost\": 0.0, \"model\": \"qwen3.7-plus\", \"request_count\": 2}, \"errors\": [], \"workspace\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-network-connectivity-new-new-nearlink\\\\workspace\", \"workspace_strict\": true, \"workspace_lockdown\": false, \"scratch_dir\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-network-connectivity-new-new-nearlink\\\\scratch\", \"routing\": {\"routed_tier\": \"c1\", \"routing_source\": \"v4_unavailable\", \"routing_confidence\": 0.0, \"baseline_model\": \"qwen3.7-plus\", \"routed_model\": \"qwen3.7-plus\"}, \"thinking\": null, \"transcript_path\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-network-connectivity-new-new-nearlink\\\\transcript.jsonl\", \"usage_path\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-network-connectivity-new-new-nearlink\\\\usage.json\", \"artifacts\": []}\nsandbox.disabled_insecure_mode: sandbox=false; host isolation is OFF\n[LightGBM] [Fatal] Unknown model format or submodel type in model file D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference\\lgbm_main.bin\nOpenSquilla r","raw_output_chars":12512,"usage":{"input_tokens":23091,"output_tokens":614,"total_tokens":23705,"reasoning_tokens":233,"cached_tokens":10880,"cost_usd":0.078483,"billed_cost":0.0,"model":"qwen3.7-plus","request_count":2},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"hms-nearlink-manager","tool":"hms-nearlink-manager","args":{"arguments":{"action":"getStatus"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_d64a61cc43bf4168922a55ad"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-new-new-nearlink\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-new-new-nearlink\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-network-connectivity-new-new-nearlink\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"network-connectivity-new","description":"网络通信（精简版）：移动数据 / Wi‑Fi / 个人热点 / 蓝牙 / NFC / 星闪（NearLink）/ 数据漫游。 覆盖：开关与状态查询、热点已连接设备、蓝牙已配对/附近设备、查询本机蓝牙名称、双卡数据漫游开关设置与查询（含是否支持检查）、Wi‑Fi 扫描与连接/断开/重连、网络共享（Wi‑Fi/USB/蓝牙）能力与状态。 Use when 用户说：打开/关闭移动数据；打开/关闭蓝牙、热点、NFC、Wi‑Fi；看看谁连了我的热点；附近有什么蓝牙设备/我配对过哪些设备；NFC 没反应；打开星闪/查看星闪状态；打开/关闭卡1/卡2数据漫游；扫描并连接某个 Wi‑Fi。","skillType":"personal","runsOn":["phone"],"triggers":["网络","联网","上网","移动数据","数据流量","WiFi","Wi-Fi","WIFI","WLAN","连接WiFi","扫描WiFi","热点","个人热点","谁连了我的热点","蓝牙","附近蓝牙","已配对设备","NFC","刷卡","门禁"],"apiToolCount":0,"cliToolCount":5,"requiresConfirmation":false,"headings":["调用方式","工具优先级（同一能力优先用更“专用”的工具）","能力建模（意图 + 槽位 + 执行链路）","意图（Intent）","槽位（Slots）","消歧顺序（Disambiguation Order）","执行链路（Execution Pipelines）","0) 移动数据（Mobile Data）","A) 双卡数据漫游","B) 热点","C) 蓝牙","C2) 星闪设备列表（可选）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["hms-nearlink-manager"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-network-connectivity-new-new-nearlink","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-network-connectivity-new-new-nearlink\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"hms-nearlink-manager","tool":"hms-nearlink-manager","args":{"arguments":{"action":"getStatus"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_d64a61cc43bf4168922a55ad"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-nearlink` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-20260625\case-runs\agent-prompt-opensquilla-zh-skill-network-connectivity-new-new-nearlink\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
