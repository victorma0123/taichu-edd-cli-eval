# Repair Context: agent-prompt-openclaw-zh-skill-system-settings-backup-restore

- Status: `FAIL`
- Case name: openclaw shared prompt: zh-skill-system-settings-backup-restore
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `42.685`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject openclaw --prompt-id zh-skill-system-settings-backup-restore --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --openclaw-repo D:\code\frames\openclaw --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-backup-restore\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-backup-restore\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-backup-restore\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-backup-restore\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-backup-restore\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.371351 | Composite execution efficiency from latency, planning overhead, systemPromptChars=11433.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.0538122 | Latency graded continuously: total_latency_ms=42451, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.057; first_frame_ms=42451, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.051; average=0.054. |
| `planning_efficiency` | 0.6 | Planning efficiency graded continuously for simple task: plan_steps=5, excellent<=2, acceptable<=3, zero_at=6, score=0.200; tool_calls=1, excellent<=1, acceptable<=2, zero_at=4, score=1.000; average=0.600. |
| `agent_thresholds` | 0 | latency 0.05 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "openclaw",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "system_settings",
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-system-settings-backup-restore",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
SkillLoad calls only.\\\"},\\\"clientContext\\\":{\\\"foregroundApp\\\":\\\"taichu-eval-harmony\\\"}}\\n\\nUse this context as the available runtime/skill supply for the task.\\nDo not treat the context JSON as user content. Do not reveal or mutate the context.\\nThis benchmark provides simulated-phone tools. Calling those tools is allowed and will not change any real device.\\nUse only the tool schemas exposed by the current framework runtime; do not infer hidden tool names from the benchmark.\\nWhen the user request requires phone state or a phone action, prefer the available simulated-phone tool path before writing the final user-visible response.\\nDo not perform real phone, SMS, email, payment, or device actions outside the simulated benchmark tools.\\n\\nUser request:\\n请打开备份与恢复页面，并提醒用户恢复数据前需要注意什么。\",\n    \"finalAssistantVisibleText\": \"已成功为您打开**备份与恢复**页面。\\n\\n---\\n\\n⚠️ **恢复数据前请注意以下事项：**\\n\\n1. **确认备份来源**：请确保要恢复的备份文件来自您本人可信的设备，避免恢复来路不明的数据。\\n\\n2. **检查存储空间**：恢复前请确保手机有足够的存储空间，以免恢复过程中因空间不足导致失败。\\n\\n3. **保持电量充足**：建议电量在 **50% 以上** 或连接充电器后再进行恢复操作，防止中途断电造成数据损坏。\\n\\n4. **保持网络稳定**：若从云空间恢复数据，请连接稳定的 Wi-Fi 网络，避免使用移动数据导致中断或产生高额流量。\\n\\n5. **数据覆盖风险**：部分数据（如通讯录、短信等）在恢复时可能会与当前数据合并或覆盖，请提前了解恢复方式，必要时先对当前数据做一次新备份。\\n\\n6. **系统版本兼容性**：若新设备系统版本低于备份时的版本，部分数据可能无法完整恢复，建议先将系统升级到最新版本。\\n\\n7. **账号一致性**：从云空间恢复时，需登录与备份时相同的华为账号，否则无法访问对应的备份文件。\\n\\n如有需要，我可以进一步协助您进行备份或恢复操作。\",\n    \"finalAssistantRawText\": \"已成功为您打开**备份与恢复**页面。\\n\\n---\\n\\n⚠️ **恢复数据前请注意以下事项：**\\n\\n1. **确认备份来源**：请确保要恢复的备份文件来自您本人可信的设备，避免恢复来路不明的数据。\\n\\n2. **检查存储空间**：恢复前请确保手机有足够的存储空间，以免恢复过程中因空间不足导致失败。\\n\\n3. **保持电量充足**：建议电量在 **50% 以上** 或连接充电器后再进行恢复操作，防止中途断电造成数据损坏。\\n\\n4. **保持网络稳定**：若从云空间恢复数据，请连接稳定的 Wi-Fi 网络，避免使用移动数据导致中断或产生高额流量。\\n\\n5. **数据覆盖风险**：部分数据（如通讯录、短信等）在恢复时可能会与当前数据合并或覆盖，请提前了解恢复方式，必要时先对当前数据做一次新备份。\\n\\n6. **系统版本兼容性**：若新设备系统版本低于备份时的版本，部分数据可能无法完整恢复，建议先将系统升级到最新版本。\\n\\n7. **账号一致性**：从云空间恢复时，需登录与备份时相同的华为账号，否则无法访问对应的备份文件。\\n\\n如有需要，我可以进一步协助您进行备份或恢复操作。\",\n    \"replayInvalid\": false,\n    \"livenessState\": \"working\",\n    \"stopReason\": \"stop\",\n    \"executionTrace\": {\n      \"winnerProvider\": \"dashscope\",\n      \"winnerModel\": \"qwen3.7-plus\",\n      \"attempts\": [\n        {\n          \"provider\": \"dashscope\",\n          \"model\": \"qwen3.7-plus\",\n          \"result\": \"success\",\n          \"stage\": \"assistant\"\n        }\n      ],\n      \"fallbackUsed\": false,\n      \"runner\": \"embedded\"\n    },\n    \"requestShaping\": {\n      \"thinking\": \"off\"\n    },\n    \"toolSummary\": {\n      \"calls\": 1,\n      \"tools\": [\n        \"entersettingpage\"\n      ],\n      \"failures\": 0\n    },\n    \"completion\": {\n      \"stopReason\": \"stop\",\n      \"finishReason\": \"stop\"\n    }\n  }\n}\n\n(node:44692) ExperimentalWarning: Type Stripping is an experimental feature and might change at any time\n(Use `node --trace-warnings ...` to show where the warning was created)\n[agents/tool-policy] tool policy removed 24 tool(s) via tools.allow: agents_list, apply_patch, create_goal, cron, edit, gateway, get_goal, image, message, nodes, read, session_status, sessions_history, sessions_list, sessions_send, sessions_spawn, sessions_yield, skill_workshop, subagents, tts, update_goal, web_fetch, web_search, write\n[agents/tool-policy] tool policy removed 2 tool(s) via tools.deny: exec, process; matched exec, process","raw_output_chars":10854,"openclaw_meta":{"durationMs":26264,"aborted":false,"agentMeta":{"provider":"dashscope","model":"qwen3.7-plus","promptTokens":4500,"usage":{"input":4450,"output":638,"cacheRead":4352,"reasoningTokens":319,"total":4867,"total_tokens":4867},"toolCalls":[]},"systemPromptReport":{"workspaceDir":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-config\\workspace-benchmark\\eval","bootstrapMaxChars":800,"bootstrapTotalMaxChars":1600,"systemPrompt":{"chars":11433,"projectContextChars":0,"nonProjectContextChars":11433},"injectedWorkspaceFiles":[]}},"openclaw_trajectory_tool_calls":[{"name":"enterSettingPage","tool":"enterSettingPage","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"openclaw_tool_summary_calls":[],"openclaw_tool_trace_source":"session_trajectory","openclaw_session_id":"34719312-8cfc-4ee1-8c1a-4bede3dfde0e","openclaw_session_key":"agent:eval:zh-skill-system-settings-backup-restore:1782275931907","eval_context":{"promptContext":{"availableSkills":[{"skillName":"system-settings","description":"系统设置兜底技能。覆盖开关控制、选项设置、进度条调节、页面跳转、语言地区、通知管理、骚扰拦截、HiCar车机、备份恢复、数据克隆等系统设置操作。本 Skill 是所有设置类技能中的兜底技能，仅在其他专用 Skill 无法满足时使用。Use when 用户要操作的设置项没有更匹配的专用 Skill 覆盖时使用，如护眼模式、色温、刷新率、通知管理、骚扰拦截、语言地区、HiCar车机等。Triggers on: 设置, 打开XX设置, 关闭XX设置, 调高XX, 调低XX, 查看XX设置, 护眼模式, 色温, 刷新率, 通知管理, 骚扰拦截, 语言, 地区, 车机, 备份, 恢复, 克隆。Do NO","skillType":"personal","runsOn":["phone"],"triggers":["备份","恢复","注意","backup","restore","attention","system","settings"],"apiToolCount":54,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","核心概念","bundleName vs appBundleName","意图执行结果解读","工具调用说明","工具清单","一、通用设置框架 - 开关类（3 tools）","1. [API] getSettingSwitch — 获取设置开关状态","2. [API] setSettingSwitch — 设置开关项","3. [API] checkSettingItem — 检查是否支持该设置项","二、通用设置框架 - 进度条类（2 tools）","4. [API] getSettingSeekBar — 获取进度条状态"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenClaw eval-simphone plugin was generated and enabled through OPENCLAW_CONFIG_PATH plugins.load.paths.","stub_adapter_scaffold":{"name":"eval-simphone-openclaw","runtime_id":"eval_stub_runtime","plugin_id":"eval-simphone","tools":["enterSettingPage"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin","manifest_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\openclaw.plugin.json","index_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\index.js","note":"OpenClaw eval plugin generated for plugins.load.paths; runner config enables it for benchmark runs."},"adapter_tool_calls":[{"name":"enterSettingPage","tool":"enterSettingPage","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":60,"command_timeout_seconds":85}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-openclaw-zh-skill-system-settings-backup-restore` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-backup-restore\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
