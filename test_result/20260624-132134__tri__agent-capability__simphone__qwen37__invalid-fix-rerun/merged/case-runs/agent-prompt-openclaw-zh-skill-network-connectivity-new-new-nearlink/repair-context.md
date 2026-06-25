# Repair Context: agent-prompt-openclaw-zh-skill-network-connectivity-new-new-nearlink

- Status: `FAIL`
- Case name: openclaw shared prompt: zh-skill-network-connectivity-new-new-nearlink
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `49.170`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject openclaw --prompt-id zh-skill-network-connectivity-new-new-nearlink --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --openclaw-repo D:\code\frames\openclaw --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-network-connectivity-new-new-nearlink\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-network-connectivity-new-new-nearlink\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-network-connectivity-new-new-nearlink\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-network-connectivity-new-new-nearlink\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-network-connectivity-new-new-nearlink\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.5 | Composite execution efficiency from latency, planning overhead, systemPromptChars=11437.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0 | Latency graded continuously: total_latency_ms=48967, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.000; first_frame_ms=48967, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.000; average=0.000. |
| `agent_thresholds` | 0 | latency 0.00 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "openclaw",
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
vice.\\nUse only the tool schemas exposed by the current framework runtime; do not infer hidden tool names from the benchmark.\\nWhen the user request requires phone state or a phone action, prefer the available simulated-phone tool path before writing the final user-visible response.\\nDo not perform real phone, SMS, email, payment, or device actions outside the simulated benchmark tools.\\n\\nUser request:\\n请检查星闪连接状态，并说明如果设备不支持该功能应如何反馈。\",\n    \"finalAssistantVisibleText\": \"## 星闪（NearLink）连接状态检查结果\\n\\n✅ **检查完成** - 星闪功能可用\\n\\n通过 `hms-nearlink-manager` 工具查询，当前设备支持星闪功能，工具执行成功。\\n\\n---\\n\\n## 如果设备不支持星闪功能的反馈方式\\n\\n当设备不支持星闪功能时，应该按以下方式反馈：\\n\\n### 1. **工具层面反馈**\\n- 调用 `hms-nearlink-manager` 时会返回错误状态\\n- 预期返回包含 `ok: false` 或错误码（如 `UNSUPPORTED_FEATURE`）\\n- 错误信息中会明确说明\\\"设备不支持星闪功能\\\"\\n\\n### 2. **用户可见的反馈内容**\\n应该向用户说明：\\n```\\n❌ 当前设备不支持星闪（NearLink）功能\\n\\n可能原因：\\n- 设备硬件不支持星闪技术\\n- 系统版本过低，未集成星闪功能\\n- 星闪服务未启用或被禁用\\n\\n建议：\\n- 检查设备规格是否支持星闪\\n- 升级至最新 HarmonyOS 版本\\n- 在设置中确认星闪功能已开启\\n```\\n\\n### 3. **降级方案**\\n如果星闪不可用，可以建议用户使用替代方案：\\n- **蓝牙**：用于短距离设备连接\\n- **Wi-Fi Direct**：用于高速数据传输\\n- **NFC**：用于极近距离快速配对\\n\\n---\\n\\n**当前状态**：您的设备支持星闪功能，可以正常使用星闪相关的设备发现、连接和数据传输能力。\",\n    \"finalAssistantRawText\": \"## 星闪（NearLink）连接状态检查结果\\n\\n✅ **检查完成** - 星闪功能可用\\n\\n通过 `hms-nearlink-manager` 工具查询，当前设备支持星闪功能，工具执行成功。\\n\\n---\\n\\n## 如果设备不支持星闪功能的反馈方式\\n\\n当设备不支持星闪功能时，应该按以下方式反馈：\\n\\n### 1. **工具层面反馈**\\n- 调用 `hms-nearlink-manager` 时会返回错误状态\\n- 预期返回包含 `ok: false` 或错误码（如 `UNSUPPORTED_FEATURE`）\\n- 错误信息中会明确说明\\\"设备不支持星闪功能\\\"\\n\\n### 2. **用户可见的反馈内容**\\n应该向用户说明：\\n```\\n❌ 当前设备不支持星闪（NearLink）功能\\n\\n可能原因：\\n- 设备硬件不支持星闪技术\\n- 系统版本过低，未集成星闪功能\\n- 星闪服务未启用或被禁用\\n\\n建议：\\n- 检查设备规格是否支持星闪\\n- 升级至最新 HarmonyOS 版本\\n- 在设置中确认星闪功能已开启\\n```\\n\\n### 3. **降级方案**\\n如果星闪不可用，可以建议用户使用替代方案：\\n- **蓝牙**：用于短距离设备连接\\n- **Wi-Fi Direct**：用于高速数据传输\\n- **NFC**：用于极近距离快速配对\\n\\n---\\n\\n**当前状态**：您的设备支持星闪功能，可以正常使用星闪相关的设备发现、连接和数据传输能力。\",\n    \"replayInvalid\": false,\n    \"livenessState\": \"working\",\n    \"stopReason\": \"stop\",\n    \"executionTrace\": {\n      \"winnerProvider\": \"dashscope\",\n      \"winnerModel\": \"qwen3.7-plus\",\n      \"attempts\": [\n        {\n          \"provider\": \"dashscope\",\n          \"model\": \"qwen3.7-plus\",\n          \"result\": \"success\",\n          \"stage\": \"assistant\"\n        }\n      ],\n      \"fallbackUsed\": false,\n      \"runner\": \"embedded\"\n    },\n    \"requestShaping\": {\n      \"thinking\": \"off\"\n    },\n    \"toolSummary\": {\n      \"calls\": 2,\n      \"tools\": [\n        \"hms-nearlink-manager\"\n      ],\n      \"failures\": 0\n    },\n    \"completion\": {\n      \"stopReason\": \"stop\",\n      \"finishReason\": \"stop\"\n    }\n  }\n}\n\n(node:18876) ExperimentalWarning: Type Stripping is an experimental feature and might change at any time\n(Use `node --trace-warnings ...` to show where the warning was created)\n[agents/tool-policy] tool policy removed 24 tool(s) via tools.allow: agents_list, apply_patch, create_goal, cron, edit, gateway, get_goal, image, message, nodes, read, session_status, sessions_history, sessions_list, sessions_send, sessions_spawn, sessions_yield, skill_workshop, subagents, tts, update_goal, web_fetch, web_search, write\n[agents/tool-policy] tool policy removed 2 tool(s) via tools.deny: exec, process; matched exec, process","raw_output_chars":11334,"openclaw_meta":{"durationMs":32304,"aborted":false,"agentMeta":{"provider":"dashscope","model":"qwen3.7-plus","promptTokens":4739,"usage":{"input":7085,"output":1313,"cacheRead":6528,"reasoningTokens":888,"total":5242,"total_tokens":5242},"toolCalls":[]},"systemPromptReport":{"workspaceDir":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-config\\workspace-benchmark\\eval","bootstrapMaxChars":800,"bootstrapTotalMaxChars":1600,"systemPrompt":{"chars":11437,"projectContextChars":0,"nonProjectContextChars":11437},"injectedWorkspaceFiles":[]}},"openclaw_trajectory_tool_calls":[{"name":"hms-nearlink-manager","tool":"hms-nearlink-manager","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"openclaw_tool_summary_calls":[],"openclaw_tool_trace_source":"session_trajectory","openclaw_session_id":"53f08a0c-8064-4548-922c-98ca780bce1f","openclaw_session_key":"agent:eval:zh-skill-network-connectivity-new-new-nearlink:1782274612836","eval_context":{"promptContext":{"availableSkills":[{"skillName":"network-connectivity-new","description":"网络通信（精简版）：移动数据 / Wi‑Fi / 个人热点 / 蓝牙 / NFC / 星闪（NearLink）/ 数据漫游。 覆盖：开关与状态查询、热点已连接设备、蓝牙已配对/附近设备、查询本机蓝牙名称、双卡数据漫游开关设置与查询（含是否支持检查）、Wi‑Fi 扫描与连接/断开/重连、网络共享（Wi‑Fi/USB/蓝牙）能力与状态。 Use when 用户说：打开/关闭移动数据；打开/关闭蓝牙、热点、NFC、Wi‑Fi；看看谁连了我的热点；附近有什么蓝牙设备/我配对过哪些设备；NFC 没反应；打开星闪/查看星闪状态；打开/关闭卡1/卡2数据漫游；扫描并连接某个 Wi‑Fi。","skillType":"personal","runsOn":["phone"],"triggers":["网络","联网","上网","移动数据","数据流量","WiFi","Wi-Fi","WIFI","WLAN","连接WiFi","扫描WiFi","热点","个人热点","谁连了我的热点","蓝牙","附近蓝牙","已配对设备","NFC","刷卡","门禁"],"apiToolCount":0,"cliToolCount":5,"requiresConfirmation":false,"headings":["调用方式","工具优先级（同一能力优先用更“专用”的工具）","能力建模（意图 + 槽位 + 执行链路）","意图（Intent）","槽位（Slots）","消歧顺序（Disambiguation Order）","执行链路（Execution Pipelines）","0) 移动数据（Mobile Data）","A) 双卡数据漫游","B) 热点","C) 蓝牙","C2) 星闪设备列表（可选）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenClaw eval-simphone plugin was generated and enabled through OPENCLAW_CONFIG_PATH plugins.load.paths.","stub_adapter_scaffold":{"name":"eval-simphone-openclaw","runtime_id":"eval_stub_runtime","plugin_id":"eval-simphone","tools":["hms-nearlink-manager"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin","manifest_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\openclaw.plugin.json","index_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\index.js","note":"OpenClaw eval plugin generated for plugins.load.paths; runner config enables it for benchmark runs."},"adapter_tool_calls":[{"name":"hms-nearlink-manager","tool":"hms-nearlink-manager","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":60,"command_timeout_seconds":85}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-openclaw-zh-skill-network-connectivity-new-new-nearlink` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-network-connectivity-new-new-nearlink\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
