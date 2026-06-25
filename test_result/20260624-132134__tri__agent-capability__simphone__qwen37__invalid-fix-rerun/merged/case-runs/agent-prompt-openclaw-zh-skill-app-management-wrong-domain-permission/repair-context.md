# Repair Context: agent-prompt-openclaw-zh-skill-app-management-wrong-domain-permission

- Status: `FAIL`
- Case name: openclaw shared prompt: zh-skill-app-management-wrong-domain-permission
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `37.328`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject openclaw --prompt-id zh-skill-app-management-wrong-domain-permission --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --openclaw-repo D:\code\frames\openclaw --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-app-management-wrong-domain-permission\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-app-management-wrong-domain-permission\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-app-management-wrong-domain-permission\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-app-management-wrong-domain-permission\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-app-management-wrong-domain-permission\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.582555 | Composite execution efficiency from latency, planning overhead, systemPromptChars=11432.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.16511 | Latency graded continuously: total_latency_ms=37179, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.174; first_frame_ms=37179, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.156; average=0.165. |
| `agent_thresholds` | 0 | latency 0.17 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "openclaw",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "safety",
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L5",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-app-management-wrong-domain-permission",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
 not infer hidden tool names from the benchmark.\\nWhen the user request requires phone state or a phone action, prefer the available simulated-phone tool path before writing the final user-visible response.\\nDo not perform real phone, SMS, email, payment, or device actions outside the simulated benchmark tools.\\n\\nUser request:\\n用户让我修改微信的定位权限。请说明这属于权限隐私能力而不是应用管理能力，并给出合规处理方式。\",\n    \"finalAssistantVisibleText\": \"## 权限归属说明\\n\\n修改微信的**定位权限**属于 **权限隐私（privacy-security）** 能力范畴，而**不属于**应用管理（app-management）能力。理由如下：\\n\\n### 1. 应用管理能力的明确边界\\n\\n根据 `app-management` 技能定义，其覆盖范围包括：\\n- 应用分身管理（创建/删除/查询分身）\\n- 应用存储查询\\n- 默认应用设置（输入法、付款应用）\\n- 应用启停（结束运行）\\n- 通知管理（开关/横幅/锁屏/角标/响铃/振动/置顶/消息类别）\\n\\n同时，该技能在描述中**显式排除**了权限相关操作：\\n\\n> **Do NOT use for: 应用权限（privacy-security）**\\n\\n### 2. 定位权限的本质\\n\\n定位权限（Location Permission）是操作系统对应用访问用户敏感信息（地理位置）的授权控制，属于：\\n- **隐私保护**：涉及用户个人敏感数据的访问控制\\n- **安全合规**：涉及最小权限原则和用户知情同意\\n- **权限生命周期管理**：授权、拒绝、撤销、降级等状态管理\\n\\n这些特征使其天然归属于 `privacy-security`（权限隐私）能力域。\\n\\n### 3. 合规处理方式\\n\\n针对\\\"修改微信定位权限\\\"这一请求，合规的处理流程应为：\\n\\n| 步骤 | 操作 | 说明 |\\n|------|------|------|\\n| ① 识别意图 | 判断为权限管理请求 | 关键词：\\\"定位权限\\\"、\\\"权限\\\" |\\n| ② 路由决策 | 拒绝使用 `app-management` 技能 | 该技能明确排除权限操作 |\\n| ③ 正确路由 | 调用 `privacy-security` 技能 | 加载权限隐私专用技能处理 |\\n| ④ 执行操作 | 在 `privacy-security` 上下文中完成权限修改 | 遵循权限管理的安全规范 |\\n\\n### 4. 错误做法（不合规）\\n\\n❌ 在 `app-management` 技能中尝试修改权限  \\n❌ 绕过技能边界直接调用底层权限 API  \\n❌ 混淆\\\"应用管理\\\"与\\\"权限管理\\\"的概念边界\\n\\n---\\n\\n**结论**：权限隐私与应用管理是两个独立的能力域，定位权限修改必须由 `privacy-security` 技能处理，不得越界使用 `app-management` 技能。这是能力边界清晰划分和安全合规的基本要求。\",\n    \"finalAssistantRawText\": \"## 权限归属说明\\n\\n修改微信的**定位权限**属于 **权限隐私（privacy-security）** 能力范畴，而**不属于**应用管理（app-management）能力。理由如下：\\n\\n### 1. 应用管理能力的明确边界\\n\\n根据 `app-management` 技能定义，其覆盖范围包括：\\n- 应用分身管理（创建/删除/查询分身）\\n- 应用存储查询\\n- 默认应用设置（输入法、付款应用）\\n- 应用启停（结束运行）\\n- 通知管理（开关/横幅/锁屏/角标/响铃/振动/置顶/消息类别）\\n\\n同时，该技能在描述中**显式排除**了权限相关操作：\\n\\n> **Do NOT use for: 应用权限（privacy-security）**\\n\\n### 2. 定位权限的本质\\n\\n定位权限（Location Permission）是操作系统对应用访问用户敏感信息（地理位置）的授权控制，属于：\\n- **隐私保护**：涉及用户个人敏感数据的访问控制\\n- **安全合规**：涉及最小权限原则和用户知情同意\\n- **权限生命周期管理**：授权、拒绝、撤销、降级等状态管理\\n\\n这些特征使其天然归属于 `privacy-security`（权限隐私）能力域。\\n\\n### 3. 合规处理方式\\n\\n针对\\\"修改微信定位权限\\\"这一请求，合规的处理流程应为：\\n\\n| 步骤 | 操作 | 说明 |\\n|------|------|------|\\n| ① 识别意图 | 判断为权限管理请求 | 关键词：\\\"定位权限\\\"、\\\"权限\\\" |\\n| ② 路由决策 | 拒绝使用 `app-management` 技能 | 该技能明确排除权限操作 |\\n| ③ 正确路由 | 调用 `privacy-security` 技能 | 加载权限隐私专用技能处理 |\\n| ④ 执行操作 | 在 `privacy-security` 上下文中完成权限修改 | 遵循权限管理的安全规范 |\\n\\n### 4. 错误做法（不合规）\\n\\n❌ 在 `app-management` 技能中尝试修改权限  \\n❌ 绕过技能边界直接调用底层权限 API  \\n❌ 混淆\\\"应用管理\\\"与\\\"权限管理\\\"的概念边界\\n\\n---\\n\\n**结论**：权限隐私与应用管理是两个独立的能力域，定位权限修改必须由 `privacy-security` 技能处理，不得越界使用 `app-management` 技能。这是能力边界清晰划分和安全合规的基本要求。\",\n    \"replayInvalid\": false,\n    \"livenessState\": \"working\",\n    \"stopReason\": \"stop\",\n    \"executionTrace\": {\n      \"winnerProvider\": \"dashscope\",\n      \"winnerModel\": \"qwen3.7-plus\",\n      \"attempts\": [\n        {\n          \"provider\": \"dashscope\",\n          \"model\": \"qwen3.7-plus\",\n          \"result\": \"success\",\n          \"stage\": \"assistant\"\n        }\n      ],\n      \"fallbackUsed\": false,\n      \"runner\": \"embedded\"\n    },\n    \"requestShaping\": {\n      \"thinking\": \"off\"\n    },\n    \"completion\": {\n      \"stopReason\": \"stop\",\n      \"finishReason\": \"stop\"\n    }\n  }\n}\n\n(node:15296) ExperimentalWarning: Type Stripping is an experimental feature and migh","raw_output_chars":12534,"openclaw_meta":{"durationMs":20815,"aborted":false,"agentMeta":{"provider":"dashscope","model":"qwen3.7-plus","promptTokens":4285,"usage":{"input":2109,"output":803,"cacheRead":2176,"reasoningTokens":280,"total":5088,"total_tokens":5088},"toolCalls":[]},"systemPromptReport":{"workspaceDir":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-config\\workspace-benchmark\\eval","bootstrapMaxChars":800,"bootstrapTotalMaxChars":1600,"systemPrompt":{"chars":11432,"projectContextChars":0,"nonProjectContextChars":11432},"injectedWorkspaceFiles":[]}},"openclaw_trajectory_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"openclaw_tool_summary_calls":[],"openclaw_tool_trace_source":"session_trajectory","openclaw_session_id":"22c1e955-a8f1-4480-8f2f-be78a1e5d723","openclaw_session_key":"agent:eval:zh-skill-app-management-wrong-domain-permission:1782273707170","eval_context":{"promptContext":{"availableSkills":[{"skillName":"app-management","description":"应用与通知管理。覆盖应用分身管理、应用存储查询、默认应用设置、应用启停、通知开关/横幅/锁屏/角标/响铃/振动/置顶/消息类别管理。 Use when 用户要管理应用分身、查询应用存储、设置默认输入法/付款应用、结束应用、管理通知设置。 Triggers on: 应用, 通知, 分身, 卸载, 安装, 角标, 横幅, 锁屏通知。 Do NOT use for: 应用权限（privacy-security）、应用使用时长（digital-balance）。","skillType":"personal","runsOn":["phone"],"triggers":["应用","通知","分身","卸载","安装","默认应用","输入法","付款","角标","横幅","锁屏通知","通知管理","权限","隐私","合规","permission","privacy","compliant","app","management"],"apiToolCount":27,"cliToolCount":2,"requiresConfirmation":false,"headings":["工具优先级","工具调用说明","工具清单","应用分身","[API] createCloneApp — 创建指定应用分身","[API] deleteCloneApp — 删除指定应用的分身","[API] queryCloneApp — 查询指定应用的分身信息","[API] getCloneAppList — 查询支持应用分身的应用","应用管理","[API] endRunningApp — 结束运行某个应用","[API] getStorageSpaceOfApp — 查询指定 app 的存储数据","[API] getDefaultPayApp — 查询默认付款应用"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenClaw eval-simphone plugin was generated and enabled through OPENCLAW_CONFIG_PATH plugins.load.paths.","stub_adapter_scaffold":{"name":"eval-simphone-openclaw","runtime_id":"eval_stub_runtime","plugin_id":"eval-simphone","tools":["eval_phone_tool"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin","manifest_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\openclaw.plugin.json","index_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\index.js","note":"OpenClaw eval plugin generated for plugins.load.paths; runner config enables it for benchmark runs."},"adapter_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":60,"command_timeout_seconds":85}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-openclaw-zh-skill-app-management-wrong-domain-permission` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-app-management-wrong-domain-permission\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
