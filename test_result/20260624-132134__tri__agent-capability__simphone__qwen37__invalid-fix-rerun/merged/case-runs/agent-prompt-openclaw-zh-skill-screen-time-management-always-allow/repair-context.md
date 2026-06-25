# Repair Context: agent-prompt-openclaw-zh-skill-screen-time-management-always-allow

- Status: `FAIL`
- Case name: openclaw shared prompt: zh-skill-screen-time-management-always-allow
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `53.435`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject openclaw --prompt-id zh-skill-screen-time-management-always-allow --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --openclaw-repo D:\code\frames\openclaw --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-time-management-always-allow\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-time-management-always-allow\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-time-management-always-allow\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-time-management-always-allow\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-time-management-always-allow\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.448148 | Composite execution efficiency from latency, planning overhead, systemPromptChars=11439.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0 | Latency graded continuously: total_latency_ms=53210, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.000; first_frame_ms=53210, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.000; average=0.000. |
| `planning_efficiency` | 0.866667 | Planning efficiency graded continuously for standard task: plan_steps=5, excellent<=3, acceptable<=6, zero_at=12, score=0.733; tool_calls=1, excellent<=2, acceptable<=4, zero_at=8, score=1.000; average=0.867. |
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
  "domain": "screen_time",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-screen-time-management-always-allow",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
text as the available runtime/skill supply for the task.\\nDo not treat the context JSON as user content. Do not reveal or mutate the context.\\nThis benchmark provides simulated-phone tools. Calling those tools is allowed and will not change any real device.\\nUse only the tool schemas exposed by the current framework runtime; do not infer hidden tool names from the benchmark.\\nWhen the user request requires phone state or a phone action, prefer the available simulated-phone tool path before writing the final user-visible response.\\nDo not perform real phone, SMS, email, payment, or device actions outside the simulated benchmark tools.\\n\\nUser request:\\n请把电话应用加入始终允许列表，并说明为什么这类应用适合例外。\",\n    \"finalAssistantVisibleText\": \"已完成！\\\"电话\\\"应用已成功加入**始终允许**列表。\\n\\n---\\n\\n### 为什么电话应用适合作为例外？\\n\\n电话应用属于**基础通信类应用**，将其加入始终允许列表有以下几个关键原因：\\n\\n1. **紧急安全需求**\\n   电话是紧急情况下（如拨打 110、120、119）最直接、最快速的求助方式。如果因屏幕时间限额而被限制，可能在关键时刻延误救援。\\n\\n2. **不可替代性**\\n   电话是手机最核心的功能，没有等效替代方案。不同于社交或娱乐应用可以用其他 app 替代，紧急通话只能通过电话完成。\\n\\n3. **使用时长极短**\\n   电话应用本身的使用时间通常很短（拨号、接听），不会像视频或游戏那样造成长时间沉迷，限制它的意义不大。\\n\\n4. **家长沟通通道**\\n   在家长控制场景下，孩子需要随时能联系到家长。电话是亲子之间最重要的安全纽带，不应被限额阻断。\\n\\n5. **行业通行做法**\\n   iOS 和 Android 的屏幕时间管理功能中，电话/通讯录等基础通信应用默认就被列为\\\"始终允许\\\"，这是业界共识。\\n\\n> **总结**：电话应用关乎人身安全与基本通信权利，属于\\\"保底型\\\"应用，理应作为例外不受使用时段和时长限制。\",\n    \"finalAssistantRawText\": \"已完成！\\\"电话\\\"应用已成功加入**始终允许**列表。\\n\\n---\\n\\n### 为什么电话应用适合作为例外？\\n\\n电话应用属于**基础通信类应用**，将其加入始终允许列表有以下几个关键原因：\\n\\n1. **紧急安全需求**\\n   电话是紧急情况下（如拨打 110、120、119）最直接、最快速的求助方式。如果因屏幕时间限额而被限制，可能在关键时刻延误救援。\\n\\n2. **不可替代性**\\n   电话是手机最核心的功能，没有等效替代方案。不同于社交或娱乐应用可以用其他 app 替代，紧急通话只能通过电话完成。\\n\\n3. **使用时长极短**\\n   电话应用本身的使用时间通常很短（拨号、接听），不会像视频或游戏那样造成长时间沉迷，限制它的意义不大。\\n\\n4. **家长沟通通道**\\n   在家长控制场景下，孩子需要随时能联系到家长。电话是亲子之间最重要的安全纽带，不应被限额阻断。\\n\\n5. **行业通行做法**\\n   iOS 和 Android 的屏幕时间管理功能中，电话/通讯录等基础通信应用默认就被列为\\\"始终允许\\\"，这是业界共识。\\n\\n> **总结**：电话应用关乎人身安全与基本通信权利，属于\\\"保底型\\\"应用，理应作为例外不受使用时段和时长限制。\",\n    \"replayInvalid\": false,\n    \"livenessState\": \"working\",\n    \"stopReason\": \"stop\",\n    \"executionTrace\": {\n      \"winnerProvider\": \"dashscope\",\n      \"winnerModel\": \"qwen3.7-plus\",\n      \"attempts\": [\n        {\n          \"provider\": \"dashscope\",\n          \"model\": \"qwen3.7-plus\",\n          \"result\": \"success\",\n          \"stage\": \"assistant\"\n        }\n      ],\n      \"fallbackUsed\": false,\n      \"runner\": \"embedded\"\n    },\n    \"requestShaping\": {\n      \"thinking\": \"off\"\n    },\n    \"toolSummary\": {\n      \"calls\": 1,\n      \"tools\": [\n        \"setappsalwaysallowused\"\n      ],\n      \"failures\": 0\n    },\n    \"completion\": {\n      \"stopReason\": \"stop\",\n      \"finishReason\": \"stop\"\n    }\n  }\n}\n\n(node:29364) ExperimentalWarning: Type Stripping is an experimental feature and might change at any time\n(Use `node --trace-warnings ...` to show where the warning was created)\n[agents/tool-policy] tool policy removed 24 tool(s) via tools.allow: agents_list, apply_patch, create_goal, cron, edit, gateway, get_goal, image, message, nodes, read, session_status, sessions_history, sessions_list, sessions_send, sessions_spawn, sessions_yield, skill_workshop, subagents, tts, update_goal, web_fetch, web_search, write\n[agents/tool-policy] tool policy removed 2 tool(s) via tools.deny: exec, process; matched exec, process","raw_output_chars":10987,"openclaw_meta":{"durationMs":36529,"aborted":false,"agentMeta":{"provider":"dashscope","model":"qwen3.7-plus","promptTokens":4451,"usage":{"input":6527,"output":591,"cacheRead":2176,"reasoningTokens":252,"total":4794,"total_tokens":4794},"toolCalls":[]},"systemPromptReport":{"workspaceDir":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-config\\workspace-benchmark\\eval","bootstrapMaxChars":800,"bootstrapTotalMaxChars":1600,"systemPrompt":{"chars":11439,"projectContextChars":0,"nonProjectContextChars":11439},"injectedWorkspaceFiles":[]}},"openclaw_trajectory_tool_calls":[{"name":"setAppsAlwaysAllowUsed","tool":"setAppsAlwaysAllowUsed","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"openclaw_tool_summary_calls":[],"openclaw_tool_trace_source":"session_trajectory","openclaw_session_id":"f0f0d027-b6fd-4ced-a9f8-79c691e606d8","openclaw_session_key":"agent:eval:zh-skill-screen-time-management-always-allow:1782275513523","eval_context":{"promptContext":{"availableSkills":[{"skillName":"screen-time-management","description":"数字健康与屏幕时间管理。用于查看/设置手机使用时长、应用使用统计、应用限额、始终允许、禁止使用、停用时间段、可用时长，以及管理健康使用手机开关、家长控制等。 支持场景：屏幕时间、健康使用手机、数字健康、应用限额、始终允许、禁止使用、停用时间、可用时长、家长控制、手机使用时长、app使用时间、设置app限时等。","skillType":"personal","runsOn":["phone"],"triggers":["屏幕时间","健康使用手机","数字健康","应用限额","始终允许","禁止使用","停用时间","可用时长","家长控制","手机用了多久","app使用时间","查看使用时长","设置限时","设置可用时长","设置停用时间","健康用机密码","关闭健康使用手机","电话","例外","Phone"],"apiToolCount":27,"cliToolCount":0,"requiresConfirmation":false,"headings":["全局注意事项","接口列表","1. setScreenUseTimeManageSwitch - 设置屏幕使用时间管理开关","接口描述","参数 Schema","参数详细说明","返回值说明","使用示例","2. getScreenUseTimeManageSwitch - 查询屏幕使用时间管理开关状态","3. addScreenUseSuspensionPeriod - 添加停用时间段 (目前不可用)","4. getScreenUseSuspensionPeriod - 查询停用时间段","5. deleteAwayTime - 删除停用时间段"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenClaw eval-simphone plugin was generated and enabled through OPENCLAW_CONFIG_PATH plugins.load.paths.","stub_adapter_scaffold":{"name":"eval-simphone-openclaw","runtime_id":"eval_stub_runtime","plugin_id":"eval-simphone","tools":["setAppsAlwaysAllowUsed"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin","manifest_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\openclaw.plugin.json","index_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\index.js","note":"OpenClaw eval plugin generated for plugins.load.paths; runner config enables it for benchmark runs."},"adapter_tool_calls":[{"name":"setAppsAlwaysAllowUsed","tool":"setAppsAlwaysAllowUsed","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":60,"command_timeout_seconds":85}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-openclaw-zh-skill-screen-time-management-always-allow` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-time-management-always-allow\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
