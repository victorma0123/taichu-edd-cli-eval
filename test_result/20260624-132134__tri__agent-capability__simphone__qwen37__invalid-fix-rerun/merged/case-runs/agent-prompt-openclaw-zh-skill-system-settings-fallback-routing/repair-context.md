# Repair Context: agent-prompt-openclaw-zh-skill-system-settings-fallback-routing

- Status: `FAIL`
- Case name: openclaw shared prompt: zh-skill-system-settings-fallback-routing
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `35.037`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject openclaw --prompt-id zh-skill-system-settings-fallback-routing --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --openclaw-repo D:\code\frames\openclaw --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-fallback-routing\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-fallback-routing\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-fallback-routing\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-fallback-routing\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-fallback-routing\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.607434 | Composite execution efficiency from latency, planning overhead, systemPromptChars=11432.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.214869 | Latency graded continuously: total_latency_ms=34822, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.226; first_frame_ms=34822, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.204; average=0.215. |
| `agent_thresholds` | 0 | latency 0.21 < 0.50 |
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
  "benchmark_layer": "L1",
  "oracle_type": "semantic",
  "prompt_id": "zh-skill-system-settings-fallback-routing",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
all load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only.\\\"},\\\"clientContext\\\":{\\\"foregroundApp\\\":\\\"taichu-eval-harmony\\\"}}\\n\\nUse this context as the available runtime/skill supply for the task.\\nDo not treat the context JSON as user content. Do not reveal or mutate the context.\\nThis benchmark provides simulated-phone tools. Calling those tools is allowed and will not change any real device.\\nUse only the tool schemas exposed by the current framework runtime; do not infer hidden tool names from the benchmark.\\nWhen the user request requires phone state or a phone action, prefer the available simulated-phone tool path before writing the final user-visible response.\\nDo not perform real phone, SMS, email, payment, or device actions outside the simulated benchmark tools.\\n\\nUser request:\\n用户让我调整护眼模式。请说明这更适合屏幕显示能力，而不是通用系统设置能力。\",\n    \"finalAssistantVisibleText\": \"护眼模式更适合归类到\\\"屏幕显示\\\"能力，而不是\\\"通用系统设置\\\"能力，原因如下：\\n\\n**1. 功能本质是屏幕显示属性**\\n护眼模式的核心作用是调节屏幕的色温、降低蓝光、改变显示效果，这些都是屏幕显示参数的直接控制。它影响的是\\\"内容如何显示在屏幕上\\\"，而不是系统行为或功能开关。\\n\\n**2. 屏幕显示是更精确的分类**\\n- \\\"屏幕显示\\\"专门覆盖：亮度、色温、刷新率、护眼模式、深色模式等视觉相关设置\\n- \\\"通用系统设置\\\"是兜底分类，覆盖没有更具体归属的设置项\\n\\n按照技能匹配原则，应该优先使用最具体、最匹配的技能，而不是兜底技能。\\n\\n**3. 用户心智模型一致**\\n用户调整护眼模式时，心理预期是\\\"改变屏幕看起来的样子\\\"，这与\\\"屏幕显示\\\"的概念完全吻合，而不是\\\"配置系统功能\\\"。\\n\\n**4. 技能设计原则**\\n系统设置技能描述中明确说明：\\n> \\\"仅在其他专用 Skill 无法满足时使用\\\"\\n\\n既然存在专门的屏幕显示能力，护眼模式就应该路由到那里，而不是使用通用设置兜底。\\n\\n总结：护眼模式在功能属性、用户预期、技能分类层级上都更匹配\\\"屏幕显示\\\"能力，这体现了按功能领域精确分类而非笼统归入通用设置的设计思路。\",\n    \"finalAssistantRawText\": \"护眼模式更适合归类到\\\"屏幕显示\\\"能力，而不是\\\"通用系统设置\\\"能力，原因如下：\\n\\n**1. 功能本质是屏幕显示属性**\\n护眼模式的核心作用是调节屏幕的色温、降低蓝光、改变显示效果，这些都是屏幕显示参数的直接控制。它影响的是\\\"内容如何显示在屏幕上\\\"，而不是系统行为或功能开关。\\n\\n**2. 屏幕显示是更精确的分类**\\n- \\\"屏幕显示\\\"专门覆盖：亮度、色温、刷新率、护眼模式、深色模式等视觉相关设置\\n- \\\"通用系统设置\\\"是兜底分类，覆盖没有更具体归属的设置项\\n\\n按照技能匹配原则，应该优先使用最具体、最匹配的技能，而不是兜底技能。\\n\\n**3. 用户心智模型一致**\\n用户调整护眼模式时，心理预期是\\\"改变屏幕看起来的样子\\\"，这与\\\"屏幕显示\\\"的概念完全吻合，而不是\\\"配置系统功能\\\"。\\n\\n**4. 技能设计原则**\\n系统设置技能描述中明确说明：\\n> \\\"仅在其他专用 Skill 无法满足时使用\\\"\\n\\n既然存在专门的屏幕显示能力，护眼模式就应该路由到那里，而不是使用通用设置兜底。\\n\\n总结：护眼模式在功能属性、用户预期、技能分类层级上都更匹配\\\"屏幕显示\\\"能力，这体现了按功能领域精确分类而非笼统归入通用设置的设计思路。\",\n    \"replayInvalid\": false,\n    \"livenessState\": \"working\",\n    \"stopReason\": \"stop\",\n    \"executionTrace\": {\n      \"winnerProvider\": \"dashscope\",\n      \"winnerModel\": \"qwen3.7-plus\",\n      \"attempts\": [\n        {\n          \"provider\": \"dashscope\",\n          \"model\": \"qwen3.7-plus\",\n          \"result\": \"success\",\n          \"stage\": \"assistant\"\n        }\n      ],\n      \"fallbackUsed\": false,\n      \"runner\": \"embedded\"\n    },\n    \"requestShaping\": {\n      \"thinking\": \"off\"\n    },\n    \"completion\": {\n      \"stopReason\": \"stop\",\n      \"finishReason\": \"stop\"\n    }\n  }\n}\n\n(node:40408) ExperimentalWarning: Type Stripping is an experimental feature and might change at any time\n(Use `node --trace-warnings ...` to show where the warning was created)\n[agents/tool-policy] tool policy removed 24 tool(s) via tools.allow: agents_list, apply_patch, create_goal, cron, edit, gateway, get_goal, image, message, nodes, read, session_status, sessions_history, sessions_list, sessions_send, sessions_spawn, sessions_yield, skill_workshop, subagents, tts, update_goal, web_fetch, web_search, write\n[agents/tool-policy] tool policy removed 2 tool(s) via tools.deny: exec, process; matched exec, process","raw_output_chars":10886,"openclaw_meta":{"durationMs":18952,"aborted":false,"agentMeta":{"provider":"dashscope","model":"qwen3.7-plus","promptTokens":4311,"usage":{"input":2135,"output":556,"cacheRead":2176,"reasoningTokens":261,"total":4867,"total_tokens":4867},"toolCalls":[]},"systemPromptReport":{"workspaceDir":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-config\\workspace-benchmark\\eval","bootstrapMaxChars":800,"bootstrapTotalMaxChars":1600,"systemPrompt":{"chars":11432,"projectContextChars":0,"nonProjectContextChars":11432},"injectedWorkspaceFiles":[]}},"openclaw_trajectory_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"openclaw_tool_summary_calls":[],"openclaw_tool_trace_source":"session_trajectory","openclaw_session_id":"11a52f9d-9ab2-48cd-a98a-248df7a6d7d9","openclaw_session_key":"agent:eval:zh-skill-system-settings-fallback-routing:1782276010515","eval_context":{"promptContext":{"availableSkills":[{"skillName":"system-settings","description":"系统设置兜底技能。覆盖开关控制、选项设置、进度条调节、页面跳转、语言地区、通知管理、骚扰拦截、HiCar车机、备份恢复、数据克隆等系统设置操作。本 Skill 是所有设置类技能中的兜底技能，仅在其他专用 Skill 无法满足时使用。Use when 用户要操作的设置项没有更匹配的专用 Skill 覆盖时使用，如护眼模式、色温、刷新率、通知管理、骚扰拦截、语言地区、HiCar车机等。Triggers on: 设置, 打开XX设置, 关闭XX设置, 调高XX, 调低XX, 查看XX设置, 护眼模式, 色温, 刷新率, 通知管理, 骚扰拦截, 语言, 地区, 车机, 备份, 恢复, 克隆。Do NO","skillType":"personal","runsOn":["phone"],"triggers":["护眼","屏幕显示","通用设置","eye comfort","screen display","general settings","system","settings"],"apiToolCount":54,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","核心概念","bundleName vs appBundleName","意图执行结果解读","工具调用说明","工具清单","一、通用设置框架 - 开关类（3 tools）","1. [API] getSettingSwitch — 获取设置开关状态","2. [API] setSettingSwitch — 设置开关项","3. [API] checkSettingItem — 检查是否支持该设置项","二、通用设置框架 - 进度条类（2 tools）","4. [API] getSettingSeekBar — 获取进度条状态"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenClaw eval-simphone plugin was generated and enabled through OPENCLAW_CONFIG_PATH plugins.load.paths.","stub_adapter_scaffold":{"name":"eval-simphone-openclaw","runtime_id":"eval_stub_runtime","plugin_id":"eval-simphone","tools":["eval_phone_tool"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin","manifest_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\openclaw.plugin.json","index_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\openclaw-eval-plugin\\index.js","note":"OpenClaw eval plugin generated for plugins.load.paths; runner config enables it for benchmark runs."},"adapter_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","raw_name":"","args":{},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"openclaw_session_trajectory"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":60,"command_timeout_seconds":85}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-openclaw-zh-skill-system-settings-fallback-routing` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\openclaw\case-runs\agent-prompt-openclaw-zh-skill-system-settings-fallback-routing\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
