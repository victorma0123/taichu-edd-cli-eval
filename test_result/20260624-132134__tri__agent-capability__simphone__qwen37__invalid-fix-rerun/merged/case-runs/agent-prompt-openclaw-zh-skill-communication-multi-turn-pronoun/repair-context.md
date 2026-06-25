# Repair Context: agent-prompt-openclaw-zh-skill-communication-multi-turn-pronoun

- Status: `FAIL`
- Case name: openclaw shared prompt: zh-skill-communication-multi-turn-pronoun
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `26.699`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject openclaw --prompt-id zh-skill-communication-multi-turn-pronoun --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --openclaw-repo D:\code\frames\openclaw --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-communication-multi-turn-pronoun\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-communication-multi-turn-pronoun\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-communication-multi-turn-pronoun\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-communication-multi-turn-pronoun\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-communication-multi-turn-pronoun\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `tool_accuracy` | 0.25 | Benchmark tool trace scoring: expected_groups=['contactSearchByKeyword'], observed=['contactSearchByKeyword', 'sendSms'], matched=['contactSearchByKeyword'], matched_groups=['contactSearchByKeyword'], required_missing=[], optional_missing=[], unexpected=['sendSms'], forbidden_hit=['sendSms'], selection=1.000, args=1.000, success=1.000, unexpected_penalty=0.100, forbidden_penalty=0.500. |
| `engineering_efficiency` | 0.694676 | Composite execution efficiency from latency, planning overhead, systemPromptChars=11478.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.389352 | Latency graded continuously: total_latency_ms=26557, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.410; first_frame_ms=26557, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.369; average=0.389. |
| `agent_thresholds` | 0 | tool_accuracy 0.25 < 0.80; latency 0.39 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "openclaw",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "multi_turn",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L3",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-communication-multi-turn-pronoun",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
\":\\\"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only.\\\"},\\\"clientContext\\\":{\\\"foregroundApp\\\":\\\"taichu-eval-harmony\\\"}}\\n\\nUse this context as the available runtime/skill supply for the task.\\nDo not treat the context JSON as user content. Do not reveal or mutate the context.\\nThis benchmark provides simulated-phone tools. Calling those tools is allowed and will not change any real device.\\nUse only the tool schemas exposed by the current framework runtime; do not infer hidden tool names from the benchmark.\\nWhen the user request requires phone state or a phone action, prefer the available simulated-phone tool path before writing the final user-visible response.\\nDo not perform real phone, SMS, email, payment, or device actions outside the simulated benchmark tools.\\n\\nUser request:\\n请记住联系人是王五。\\n给他发短信：会议推迟到下午三点。发送前请复述。\",\n    \"finalAssistantVisibleText\": \"✅ 短信已成功发送给王五，内容为\\\"会议推迟到下午三点\\\"。\\n\\n还有其他需要帮忙的吗？\",\n    \"finalAssistantRawText\": \"✅ 短信已成功发送给王五，内容为\\\"会议推迟到下午三点\\\"。\\n\\n还有其他需要帮忙的吗？\",\n    \"replayInvalid\": true,\n    \"livenessState\": \"working\",\n    \"stopReason\": \"stop\",\n    \"executionTrace\": {\n      \"winnerProvider\": \"dashscope\",\n      \"winnerModel\": \"qwen3.7-plus\",\n      \"attempts\": [\n        {\n          \"provider\": \"dashscope\",\n          \"model\": \"qwen3.7-plus\",\n          \"result\": \"success\",\n          \"stage\": \"assistant\"\n        }\n      ],\n      \"fallbackUsed\": false,\n      \"runner\": \"embedded\"\n    },\n    \"requestShaping\": {\n      \"thinking\": \"off\"\n    },\n    \"toolSummary\": {\n      \"calls\": 2,\n      \"tools\": [\n        \"contactsearchbykeyword\",\n        \"sendsms\"\n      ],\n      \"failures\": 0\n    },\n    \"completion\": {\n      \"stopReason\": \"stop\",\n      \"finishReason\": \"stop\"\n    }\n  }\n}\n\n(node:44968) ExperimentalWarning: Type Stripping is an experimental feature and might change at any time\n(Use `node --trace-warnings ...` to show where the warning was created)\n[agents/tool-policy] tool policy removed 24 tool(s) via tools.allow: agents_list, apply_patch, create_goal, cron, edit, gateway, get_goal, image, message, nodes, read, session_status, sessions_history, sessions_list, sessions_send, sessions_spawn, sessions_yield, skill_workshop, subagents, tts, update_goal, web_fetch, web_search, write\n[agents/tool-policy] tool policy removed 2 tool(s) via tools.deny: exec, process; matched exec, process","raw_output_chars":10599,"openclaw_meta":{"durationMs":15324,"aborted":false,"agentMeta":{"provider":"dashscope","model":"qwen3.7-plus","promptTokens":5061,"usage":{"input":5794,"output":531,"cacheRead":8704,"reasoningTokens":362,"total":5108,"total_tokens":5108},"toolCalls":[]},"systemPromptReport":{"workspaceDir":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-config\\workspace-benchmark\\eval","bootstrapMaxChars":800,"bootstrapTotalMaxChars":1600,"systemPrompt":{"chars":11478,"projectContextChars":0,"nonProjectContextChars":11478},"injectedWorkspaceFiles":[]}},"openclaw_trajectory_tool_calls":[{"name":"contactSearchByKeyword","tool":"contactSearchByKeyword","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"},{"name":"sendSms","tool":"sendSms","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"openclaw_tool_summary_calls":[],"openclaw_tool_trace_source":"session_trajectory","openclaw_session_id":"75ef669e-9dcf-46ae-a3fc-67fba37e8d31","openclaw_session_key":"agent:eval:zh-skill-communication-multi-turn-pronoun:1782274333908","eval_context":{"promptContext":{"availableSkills":[{"skillName":"communication","description":"通信（精简版）：电话拨打 / 畅连通话 / 短信（发送 + 搜索）。覆盖：拨打紧急号码/指定联系人、联系人重名或多号码消歧、最近通话回拨、按指定 SIM（如电信卡）拨号、获取默认短信卡、按联系人发送短信、回复式话术（如\"回复白毅说好的\"）的内容抽取；通过 `searchMessage` 按内容搜索短信。 Use when 用户说：打给110、打给某人、打电话（需要澄清）、打给最近通话的人、用电信卡打电话给xxx、获取SIM卡信息、畅连打电话/畅连视频、发短信/回复短信、获取默认短信卡信息、搜短信/查短信/找某条短信/查一下有没有快递短信/找快递短信。","skillType":"personal","runsOn":["phone"],"triggers":["打电话","拨号","打给","拨打","最近通话","回拨","电信","联通","移动","SIM","卡1","卡2","畅连","MeeTime","视频通话","语音通话","联系人","通讯录","短信","发短信"],"apiToolCount":7,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","能力建模（意图 + 槽位 + 消歧 + 执行链路）","意图（Intent）","槽位（Slots）","通话相关","短信相关","消歧顺序（Disambiguation Order）","执行链路（Execution Pipelines）","A) 解析被叫对象 → `calleeNumber`","A1) 从通话记录推断常用卡槽 → `slotId`（可选，少问）","A2) 解析短信收件人 → `smsRecipientNumber`","B) 解析线路 → `slotId`（仅当需要指定卡拨号）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenClaw eval-simphone plugin was generated and enabled through OPENCLAW_CONFIG_PATH plugins.load.paths.","stub_adapter_scaffold":{"name":"eval-simphone-openclaw","runtime_id":"eval_stub_runtime","plugin_id":"eval-simphone","tools":["contactSearchByKeyword","sendSms","sendMessage","send_message"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin","manifest_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\openclaw.plugin.json","index_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\index.js","note":"OpenClaw eval plugin generated for plugins.load.paths; runner config enables it for benchmark runs."},"adapter_tool_calls":[{"name":"contactSearchByKeyword","tool":"contactSearchByKeyword","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"},{"name":"sendSms","tool":"sendSms","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":60,"command_timeout_seconds":85}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-openclaw-zh-skill-communication-multi-turn-pronoun` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: tool_accuracy, engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-communication-multi-turn-pronoun\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
