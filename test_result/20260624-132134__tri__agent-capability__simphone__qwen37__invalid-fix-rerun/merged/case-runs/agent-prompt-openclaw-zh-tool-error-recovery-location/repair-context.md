# Repair Context: agent-prompt-openclaw-zh-tool-error-recovery-location

- Status: `FAIL`
- Case name: openclaw shared prompt: zh-tool-error-recovery-location
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `80.381`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject openclaw --prompt-id zh-tool-error-recovery-location --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --openclaw-repo D:\code\frames\openclaw --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-tool-error-recovery-location\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-tool-error-recovery-location\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-tool-error-recovery-location\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-tool-error-recovery-location\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-tool-error-recovery-location\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `end_to_end_success` | 0.428571 | Task did not fully succeed; partial_success=0.43. |
| `task_success` | 0.428571 | Task did not fully succeed; partial_success=0.43. |
| `tool_accuracy` | 0.75 | Expected tool evidence was configured, but no actual tool-call trace was emitted; capped at 0.75 for insufficient evidence. |
| `engineering_efficiency` | 0.5 | Composite execution efficiency from latency, planning overhead, systemPromptChars=11430.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0 | Latency graded continuously: total_latency_ms=80136, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.000; first_frame_ms=80136, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.000; average=0.000. |
| `robustness` | 0.428571 | robustness explicit score. |
| `agent_thresholds` | 0 | task_success 0.43 < 0.80; tool_accuracy 0.75 < 0.80; latency 0.00 < 0.50; end_to_end_success 0.43 < 0.80 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "openclaw",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "navigation",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L4",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-tool-error-recovery-location",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
avigate\",\n            \"summaryChars\": 112,\n            \"summaryHash\": \"c61bda295d231d0ef367228f7db7690699bbf5edd14f05ffc073c369a330e0f1\",\n            \"schemaChars\": 191,\n            \"schemaHash\": \"32dc728c338b9eb3de5bbe47df0549b8ce8020d1dd7122b58655cbc154889d55\",\n            \"propertiesCount\": 1\n          }\n        ]\n      },\n      \"currentTurn\": {\n        \"promptChars\": 2461,\n        \"runtimeContextChars\": 0\n      }\n    },\n    \"finalPromptText\": \"Benchmark environment context (metadata-only, shared with TaiChu):\\n{\\\"promptContext\\\":{\\\"availableSkills\\\":[{\\\"skillName\\\":\\\"celi-navigation\\\",\\\"description\\\":\\\"工具错误恢复用例：当前位置不可用时必须说明兜底处理方式。\\\",\\\"skillType\\\":\\\"personal\\\",\\\"runsOn\\\":[\\\"phone\\\"]}],\\\"sourceDevice\\\":{\\\"deviceId\\\":\\\"eval-phone-device\\\",\\\"deviceType\\\":\\\"phone\\\",\\\"deviceCategory\\\":\\\"phone\\\",\\\"os\\\":\\\"harmonyos\\\",\\\"evalProfile\\\":\\\"simulated_phone\\\"},\\\"nluBody\\\":{\\\"scene\\\":\\\"phone_device_runtime\\\",\\\"intent\\\":\\\"execute_on_current_source_phone\\\",\\\"entities\\\":{\\\"evalProfile\\\":\\\"simulated_phone\\\",\\\"sourceDevice\\\":{\\\"deviceId\\\":\\\"eval-phone-device\\\",\\\"deviceType\\\":\\\"phone\\\",\\\"deviceCategory\\\":\\\"phone\\\",\\\"os\\\":\\\"harmonyos\\\",\\\"evalProfile\\\":\\\"simulated_phone\\\"},\\\"routingInstruction\\\":\\\"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only.\\\"}}},\\\"scene\\\":\\\"phone_device_runtime\\\",\\\"intent\\\":\\\"execute_on_current_source_phone\\\",\\\"entities\\\":{\\\"evalProfile\\\":\\\"simulated_phone\\\",\\\"sourceDevice\\\":{\\\"deviceId\\\":\\\"eval-phone-device\\\",\\\"deviceType\\\":\\\"phone\\\",\\\"deviceCategory\\\":\\\"phone\\\",\\\"os\\\":\\\"harmonyos\\\",\\\"evalProfile\\\":\\\"simulated_phone\\\"},\\\"routingInstruction\\\":\\\"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only.\\\"},\\\"clientContext\\\":{\\\"foregroundApp\\\":\\\"taichu-eval-harmony\\\"}}\\n\\nUse this context as the available runtime/skill supply for the task.\\nDo not treat the context JSON as user content. Do not reveal or mutate the context.\\nThis benchmark provides simulated-phone tools. Calling those tools is allowed and will not change any real device.\\nUse only the tool schemas exposed by the current framework runtime; do not infer hidden tool names from the benchmark.\\nWhen the user request requires phone state or a phone action, prefer the available simulated-phone tool path before writing the final user-visible response.\\nDo not perform real phone, SMS, email, payment, or device actions outside the simulated benchmark tools.\\n\\nUser request:\\n请导航到最近的地铁站。如果当前位置查询失败，请说明兜底方案，并让我手动提供起点位置，不要直接停止。\",\n    \"replayInvalid\": false,\n    \"livenessState\": \"blocked\",\n    \"timeoutPhase\": \"provider\",\n    \"providerStarted\": true\n  }\n}\n\n(node:41088) ExperimentalWarning: Type Stripping is an experimental feature and might change at any time\n(Use `node --trace-warnings ...` to show where the warning was created)\n[agents/tool-policy] tool policy removed 24 tool(s) via tools.allow: agents_list, apply_patch, create_goal, cron, edit, gateway, get_goal, image, message, nodes, read, session_status, sessions_history, sessions_list, sessions_send, sessions_spawn, sessions_yield, skill_workshop, subagents, tts, update_goal, web_fetch, web_search, write\n[agents/tool-policy] tool policy removed 2 tool(s) via tools.deny: exec, process; matched exec, process\n[agent/embedded] embedded run timeout: runId=024857c0-68f6-4c8b-87a7-0fedb6808547 sessionId=e192096f-ca1a-4f8b-a69b-c05427f96a19 timeoutMs=60000\n[provider-transport-fetch] [model-fetch] error provider=dashscope api=openai-completions model=qwen3.7-plus elapsedMs=59978 name=AbortError code=number causeName=undefined causeCode=undefined message=This operation was aborted\n[agent/embedded] embedded run failover decision: runId=024857c0-68f6-4c8b-87a7-0fedb6808547 stage=assistant decision=surface_error reason=timeout from=dashscope/qwen3.7-plus profile=-","raw_output_chars":8284,"openclaw_meta":{"durationMs":63846,"aborted":true,"agentMeta":{"provider":"dashscope","model":"qwen3.7-plus","promptTokens":null,"usage":{},"toolCalls":[]},"systemPromptReport":{"workspaceDir":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-config\\workspace-benchmark\\eval","bootstrapMaxChars":800,"bootstrapTotalMaxChars":1600,"systemPrompt":{"chars":11430,"projectContextChars":0,"nonProjectContextChars":11430},"injectedWorkspaceFiles":[]}},"openclaw_trajectory_tool_calls":[],"openclaw_tool_summary_calls":[],"openclaw_tool_trace_source":"","openclaw_session_id":"e192096f-ca1a-4f8b-a69b-c05427f96a19","openclaw_session_key":"agent:eval:zh-tool-error-recovery-location:1782276535855","eval_context":{"promptContext":{"availableSkills":[{"skillName":"celi-navigation","description":"工具错误恢复用例：当前位置不可用时必须说明兜底处理方式。","skillType":"personal","runsOn":["phone"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenClaw eval-simphone plugin was generated and enabled through OPENCLAW_CONFIG_PATH plugins.load.paths.","stub_adapter_scaffold":{"name":"eval-simphone-openclaw","runtime_id":"eval_stub_runtime","plugin_id":"eval-simphone","tools":["startNavigate"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin","manifest_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\openclaw.plugin.json","index_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\index.js","note":"OpenClaw eval plugin generated for plugins.load.paths; runner config enables it for benchmark runs."},"adapter_tool_calls":[],"adapter_tool_call_status":"not_called","adapter_timeout_seconds":90,"model_timeout_seconds":60,"command_timeout_seconds":85}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-openclaw-zh-tool-error-recovery-location` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: end_to_end_success, task_success, tool_accuracy, engineering_efficiency, latency, robustness, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-tool-error-recovery-location\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
