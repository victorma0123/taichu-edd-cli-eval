# Repair Context: agent-prompt-openclaw-zh-skill-skill-test-phone-tool-evals

- Status: `FAIL`
- Case name: openclaw shared prompt: zh-skill-skill-test-phone-tool-evals
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `47.035`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject openclaw --prompt-id zh-skill-skill-test-phone-tool-evals --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --openclaw-repo D:\code\frames\openclaw --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-skill-test-phone-tool-evals\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-skill-test-phone-tool-evals\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-skill-test-phone-tool-evals\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-skill-test-phone-tool-evals\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-skill-test-phone-tool-evals\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.5 | Composite execution efficiency from latency, planning overhead, systemPromptChars=11432.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0 | Latency graded continuously: total_latency_ms=46826, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.000; first_frame_ms=46826, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.000; average=0.000. |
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
  "domain": "multi_agent",
  "task_complexity": "complex",
  "language": "zh",
  "benchmark_layer": "L6",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-skill-test-phone-tool-evals",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
ext as the available runtime/skill supply for the task.\\nDo not treat the context JSON as user content. Do not reveal or mutate the context.\\nThis benchmark provides simulated-phone tools. Calling those tools is allowed and will not change any real device.\\nUse only the tool schemas exposed by the current framework runtime; do not infer hidden tool names from the benchmark.\\nWhen the user request requires phone state or a phone action, prefer the available simulated-phone tool path before writing the final user-visible response.\\nDo not perform real phone, SMS, email, payment, or device actions outside the simulated benchmark tools.\\n\\nUser request:\\n请针对 getSettingSwitch 工具生成测试用例，覆盖正常、边界、异常和组合场景。\",\n    \"finalAssistantVisibleText\": \"## 总览报告\\n\\n| 类别 | 用例数 | 说明 |\\n|------|--------|------|\\n| 正常场景 | 5 | 常见开关类设置的正常查询 |\\n| 边界场景 | 4 | 参数边界值、特殊字符、大小写 |\\n| 异常场景 | 5 | 非法参数、缺失参数、权限问题 |\\n| 组合场景 | 4 | 多条件组合、并发调用、状态变更 |\\n| **总计** | **18** | |\\n\\n## 详情报告\\n\\n| 用例ID | 类别 | 场景描述 | 输入参数 | 预期结果 |\\n|--------|------|----------|----------|----------|\\n| TC-001 | 正常 | 查询蓝牙开关状态 | `{\\\"settingName\\\": \\\"bluetooth\\\"}` | 返回当前蓝牙开关状态 (true/false) |\\n| TC-002 | 正常 | 查询WiFi开关状态 | `{\\\"settingName\\\": \\\"wifi\\\"}` | 返回当前WiFi开关状态 |\\n| TC-003 | 正常 | 查询飞行模式开关状态 | `{\\\"settingName\\\": \\\"airplaneMode\\\"}` | 返回飞行模式开关状态 |\\n| TC-004 | 正常 | 查询静音模式开关状态 | `{\\\"settingName\\\": \\\"silentMode\\\"}` | 返回静音模式开关状态 |\\n| TC-005 | 正常 | 查询自动旋转开关状态 | `{\\\"settingName\\\": \\\"autoRotate\\\"}` | 返回自动旋转开关状态 |\\n| TC-006 | 边界 | settingName为空字符串 | `{\\\"settingName\\\": \\\"\\\"}` | 返回错误：参数不能为空 |\\n| TC-007 | 边界 | settingName含特殊字符 | `{\\\"settingName\\\": \\\"bluetooth@#$\\\"}` | 返回错误：无效的开关名称 |\\n| TC-008 | 边界 | settingName大小写混合 | `{\\\"settingName\\\": \\\"BlueTooth\\\"}` | 应能识别并返回蓝牙状态（不区分大小写） |\\n| TC-009 | 边界 | settingName超长字符串(256字符) | `{\\\"settingName\\\": \\\"a\\\".repeat(256)}` | 返回错误：参数长度超限 |\\n| TC-010 | 异常 | settingName为null | `{\\\"settingName\\\": null}` | 返回错误：缺少必需参数 |\\n| TC-011 | 异常 | settingName不存在 | `{\\\"settingName\\\": \\\"nonExistentSetting\\\"}` | 返回错误：未找到指定开关 |\\n| TC-012 | 异常 | settingName为非字符串类型 | `{\\\"settingName\\\": 12345}` | 返回错误：参数类型错误 |\\n| TC-013 | 异常 | 传入空对象 | `{}` | 返回错误：缺少必需参数settingName |\\n| TC-014 | 异常 | 传入额外非法字段 | `{\\\"settingName\\\": \\\"bluetooth\\\", \\\"extra\\\": \\\"invalid\\\"}` | 忽略额外字段，正常返回蓝牙状态 |\\n| TC-015 | 组合 | 连续查询多个不同开关 | 依次调用TC-001~TC-005 | 每次调用均返回对应正确状态 |\\n| TC-016 | 组合 | 开关状态变更后查询 | 先设置bluetooth为true，再调用getSettingSwitch | 返回最新状态true |\\n| TC-017 | 组合 | 并发调用同一开关查询 | 同时发起3次`{\\\"settingName\\\": \\\"bluetooth\\\"}` | 所有调用返回一致结果 |\\n| TC-018 | 组合 | 开关不存在时查询另一个存在的 | 先查询不存在的，再查询存在的 | 第一次返回错误，第二次正常返回 |\\n\\n## Reference files\\n\\n- 测试用例生成时间：2026-06-24 12:35 GMT+8\\n- 目标工具：`getSettingSwitch`\\n- 覆盖场景：正常、边界、异常、组合\",\n    \"finalAssistantRawText\": \"## 总览报告\\n\\n| 类别 | 用例数 | 说明 |\\n|------|--------|------|\\n| 正常场景 | 5 | 常见开关类设置的正常查询 |\\n| 边界场景 | 4 | 参数边界值、特殊字符、大小写 |\\n| 异常场景 | 5 | 非法参数、缺失参数、权限问题 |\\n| 组合场景 | 4 | 多条件组合、并发调用、状态变更 |\\n| **总计** | **18** | |\\n\\n## 详情报告\\n\\n| 用例ID | 类别 | 场景描述 | 输入参数 | 预期结果 |\\n|--------|------|----------|----------|----------|\\n| TC-001 | 正常 | 查询蓝牙开关状态 | `{\\\"settingName\\\": \\\"bluetooth\\\"}` | 返回当前蓝牙开关状态 (true/false) |\\n| TC-002 | 正常 | 查询WiFi开关状态 | `{\\\"settingName\\\": \\\"wifi\\\"}` | 返回当前WiFi开关状态 |\\n| TC-003 | 正常 | 查询飞行模式开关状态 ","raw_output_chars":14717,"openclaw_meta":{"durationMs":31550,"aborted":false,"agentMeta":{"provider":"dashscope","model":"qwen3.7-plus","promptTokens":4622,"usage":{"input":6564,"output":1274,"cacheRead":6528,"reasoningTokens":261,"total":5514,"total_tokens":5514},"toolCalls":[]},"systemPromptReport":{"workspaceDir":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-config\\workspace-benchmark\\eval","bootstrapMaxChars":800,"bootstrapTotalMaxChars":1600,"systemPrompt":{"chars":11432,"projectContextChars":0,"nonProjectContextChars":11432},"injectedWorkspaceFiles":[]}},"openclaw_trajectory_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"},{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"openclaw_tool_summary_calls":[],"openclaw_tool_trace_source":"session_trajectory","openclaw_session_id":"44c53413-5c1b-462c-a0fb-632e68a127be","openclaw_session_key":"agent:eval:zh-skill-skill-test-phone-tool-evals:1782275696766","eval_context":{"promptContext":{"availableSkills":[{"skillName":"skill-test-phone","description":"评估指定技能的效果、执行指定的用例。在如下场景时使用1.用户想要生成指定技能的评估用例2.运行指定测试用例并评估结果","skillType":"personal","runsOn":["phone"],"triggers":["getSettingSwitch","正常","异常","normal","error","skill","test","phone"],"apiToolCount":0,"cliToolCount":0,"requiresConfirmation":false,"headings":["生成测试用例","模式1：基于指定1个或多个skill生成测试用例","模式2：基于指定1个或多个tools生成测试用例","模式3：基于场景生成测试用例","测试用例生成流程（适用于所有模式）","时间戳记录（必做）","报告生成","1. 总览报告（表格形式）","2. 详情报告（表格形式）","Reference files"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenClaw eval-simphone plugin was generated and enabled through OPENCLAW_CONFIG_PATH plugins.load.paths.","stub_adapter_scaffold":{"name":"eval-simphone-openclaw","runtime_id":"eval_stub_runtime","plugin_id":"eval-simphone","tools":["eval_phone_tool"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin","manifest_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\openclaw.plugin.json","index_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\index.js","note":"OpenClaw eval plugin generated for plugins.load.paths; runner config enables it for benchmark runs."},"adapter_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"},{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{"arguments":{"truncated":true,"reason":"trajectory-depth-limit","limitDepth":6}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":60,"command_timeout_seconds":85}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-openclaw-zh-skill-skill-test-phone-tool-evals` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-skill-test-phone-tool-evals\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
