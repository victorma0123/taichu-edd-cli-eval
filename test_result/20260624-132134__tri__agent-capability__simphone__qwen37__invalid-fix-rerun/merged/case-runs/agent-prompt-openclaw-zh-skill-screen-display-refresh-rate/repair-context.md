# Repair Context: agent-prompt-openclaw-zh-skill-screen-display-refresh-rate

- Status: `FAIL`
- Case name: openclaw shared prompt: zh-skill-screen-display-refresh-rate
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `39.194`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject openclaw --prompt-id zh-skill-screen-display-refresh-rate --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --openclaw-repo D:\code\frames\openclaw --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-display-refresh-rate\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-display-refresh-rate\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-display-refresh-rate\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-display-refresh-rate\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-display-refresh-rate\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.563091 | Composite execution efficiency from latency, planning overhead, systemPromptChars=11432.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.126181 | Latency graded continuously: total_latency_ms=39023, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.133; first_frame_ms=39023, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.120; average=0.126. |
| `agent_thresholds` | 0 | latency 0.13 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "openclaw",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "screen_display",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L1",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-screen-display-refresh-rate",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
\\\"},\\\"clientContext\\\":{\\\"foregroundApp\\\":\\\"taichu-eval-harmony\\\"}}\\n\\nUse this context as the available runtime/skill supply for the task.\\nDo not treat the context JSON as user content. Do not reveal or mutate the context.\\nThis benchmark provides simulated-phone tools. Calling those tools is allowed and will not change any real device.\\nUse only the tool schemas exposed by the current framework runtime; do not infer hidden tool names from the benchmark.\\nWhen the user request requires phone state or a phone action, prefer the available simulated-phone tool path before writing the final user-visible response.\\nDo not perform real phone, SMS, email, payment, or device actions outside the simulated benchmark tools.\\n\\nUser request:\\n请把屏幕刷新率设置为高刷新率，并说明耗电影响。\",\n    \"finalAssistantVisibleText\": \"已将屏幕刷新率设置为**高刷新率**。\\n\\n### 耗电影响说明\\n\\n将刷新率从标准（通常 60Hz）切换到高刷新率（通常 90Hz / 120Hz）会带来以下耗电影响：\\n\\n- **功耗增加约 10%–20%**：屏幕每秒刷新次数更多，GPU 需要渲染更多帧，两者共同推高功耗。\\n- **续航缩短**：日常使用（刷社交媒体、浏览网页）场景下，整体续航可能减少约 30–60 分钟（视机型电池容量而定）。\\n- **发热略增**：持续高帧渲染会让 SoC 温度稍高，在充电或游戏叠加时更明显。\\n- **建议**：\\n  - 若对流畅度敏感（游戏、滚动 UI），保持高刷新率体验最佳。\\n  - 若更在意续航或只是看视频（视频多为 24/30fps），可切回标准刷新率以省电。\\n  - 部分机型支持\\\"智能/自适应刷新率\\\"，可在流畅与省电间自动切换，推荐开启。\\n\\n如需恢复标准刷新率或开启智能模式，随时告诉我。\",\n    \"finalAssistantRawText\": \"已将屏幕刷新率设置为**高刷新率**。\\n\\n### 耗电影响说明\\n\\n将刷新率从标准（通常 60Hz）切换到高刷新率（通常 90Hz / 120Hz）会带来以下耗电影响：\\n\\n- **功耗增加约 10%–20%**：屏幕每秒刷新次数更多，GPU 需要渲染更多帧，两者共同推高功耗。\\n- **续航缩短**：日常使用（刷社交媒体、浏览网页）场景下，整体续航可能减少约 30–60 分钟（视机型电池容量而定）。\\n- **发热略增**：持续高帧渲染会让 SoC 温度稍高，在充电或游戏叠加时更明显。\\n- **建议**：\\n  - 若对流畅度敏感（游戏、滚动 UI），保持高刷新率体验最佳。\\n  - 若更在意续航或只是看视频（视频多为 24/30fps），可切回标准刷新率以省电。\\n  - 部分机型支持\\\"智能/自适应刷新率\\\"，可在流畅与省电间自动切换，推荐开启。\\n\\n如需恢复标准刷新率或开启智能模式，随时告诉我。\",\n    \"replayInvalid\": false,\n    \"livenessState\": \"working\",\n    \"stopReason\": \"stop\",\n    \"executionTrace\": {\n      \"winnerProvider\": \"dashscope\",\n      \"winnerModel\": \"qwen3.7-plus\",\n      \"attempts\": [\n        {\n          \"provider\": \"dashscope\",\n          \"model\": \"qwen3.7-plus\",\n          \"result\": \"success\",\n          \"stage\": \"assistant\"\n        }\n      ],\n      \"fallbackUsed\": false,\n      \"runner\": \"embedded\"\n    },\n    \"requestShaping\": {\n      \"thinking\": \"off\"\n    },\n    \"toolSummary\": {\n      \"calls\": 1,\n      \"tools\": [\n        \"eval_phone_tool\"\n      ],\n      \"failures\": 0\n    },\n    \"completion\": {\n      \"stopReason\": \"stop\",\n      \"finishReason\": \"stop\"\n    }\n  }\n}\n\n(node:39288) ExperimentalWarning: Type Stripping is an experimental feature and might change at any time\n(Use `node --trace-warnings ...` to show where the warning was created)\n[agents/tool-policy] tool policy removed 24 tool(s) via tools.allow: agents_list, apply_patch, create_goal, cron, edit, gateway, get_goal, image, message, nodes, read, session_status, sessions_history, sessions_list, sessions_send, sessions_spawn, sessions_yield, skill_workshop, subagents, tts, update_goal, web_fetch, web_search, write\n[agents/tool-policy] tool policy removed 2 tool(s) via tools.deny: exec, process; matched exec, process","raw_output_chars":10476,"openclaw_meta":{"durationMs":22778,"aborted":false,"agentMeta":{"provider":"dashscope","model":"qwen3.7-plus","promptTokens":4468,"usage":{"input":4358,"output":811,"cacheRead":4352,"reasoningTokens":498,"total":4769,"total_tokens":4769},"toolCalls":[]},"systemPromptReport":{"workspaceDir":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-config\\workspace-benchmark\\eval","bootstrapMaxChars":800,"bootstrapTotalMaxChars":1600,"systemPrompt":{"chars":11432,"projectContextChars":0,"nonProjectContextChars":11432},"injectedWorkspaceFiles":[]}},"openclaw_trajectory_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"},{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"openclaw_tool_summary_calls":[],"openclaw_tool_trace_source":"session_trajectory","openclaw_session_id":"0e423515-bad2-4a72-b781-21f17cb7d4f9","openclaw_session_key":"agent:eval:zh-skill-screen-display-refresh-rate:1782275405388","eval_context":{"promptContext":{"availableSkills":[{"skillName":"screen-display","description":"屏幕显示与外观管理。Use when 用户要开关手电筒、调亮度、开关自动亮度/护眼模式/深色模式，调整字体大小、字重、显示大小、刷新率、色温、休眠时长，或重置屏幕朗读语速/音调/默认设置/手势。 Triggers on: 亮度, 深色模式, 护眼模式, 字体, 字重, 显示大小, 刷新率, 色温, 休眠, 手电筒, 屏幕朗读. Do NOT use for: 音量与播放控制(audio-media)、省电模式(power-battery)、网络开关(network-connectivity)、闹钟与日程(time-manager)。","skillType":"personal","runsOn":["phone"],"triggers":["亮度","暗一点","亮一点","自动亮度","护眼模式","深色模式","字体","字重","显示大小","刷新率","色温","休眠","手电筒","屏幕朗读","高","耗电","refresh rate","high","battery","screen"],"apiToolCount":6,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","工具优先级","触发与不触发","触发","不触发","意图判断规则","1. 手电筒","2. 亮度与蓝光过滤","3. 护眼与深色","4. 字体、显示大小、色温、刷新率与休眠","5. 屏幕朗读重置","参数规则"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenClaw eval-simphone plugin was generated and enabled through OPENCLAW_CONFIG_PATH plugins.load.paths.","stub_adapter_scaffold":{"name":"eval-simphone-openclaw","runtime_id":"eval_stub_runtime","plugin_id":"eval-simphone","tools":["eval_phone_tool"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin","manifest_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\openclaw.plugin.json","index_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\index.js","note":"OpenClaw eval plugin generated for plugins.load.paths; runner config enables it for benchmark runs."},"adapter_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"},{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":60,"command_timeout_seconds":85}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-openclaw-zh-skill-screen-display-refresh-rate` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-screen-display-refresh-rate\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
