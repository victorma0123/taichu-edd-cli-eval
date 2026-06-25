# Repair Context: agent-prompt-hermes-zh-skill-skill-test-phone-tool-evals

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-skill-test-phone-tool-evals
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `44.395`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-skill-test-phone-tool-evals --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-tool-evals\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-tool-evals\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-tool-evals\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-tool-evals\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-tool-evals\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.457163 | Composite execution efficiency from latency, planning overhead, tokens=15074.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.0159178 | Latency graded continuously: total_latency_ms=44246, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.017; first_frame_ms=44246, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.015; average=0.016. |
| `agent_thresholds` | 0 | latency 0.02 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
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
下均能返回正确结果或合理的错误提示。任务ID：36a08463-b9f7-4e5a-b497-5bdb400a3f2b。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":44246,"first_frame_ms":44246,"duration_ms":44246,"plan_steps":1,"response_chars":2595,"expected_response_min_chars":30,"expected_tools":[],"forbidden_tools":[],"allowed_capabilities":["skill-test-phone"],"allowed_tool_groups":[],"success_oracle":{"type":"semantic","required_outcomes":["getSettingSwitch","正常","异常"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":13122,"completion_tokens":1952,"total_tokens":15074,"cached_tokens":4352},"tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["getSettingSwitch","正常","异常"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":2},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n已针对 getSettingSwitch 工具生成测试用例，覆盖正常、边界、异常和组合四类场景。以下为详细测试用例报告：\n\n---\n\n一、正常场景测试用例\n\n| 用例编号 | 用例名称 | 前置条件 | 输入参数 | 预期结果 |\n|---------|---------|---------|---------|---------|\n| TC-001 | 获取已开启的设置开关状态 | 设备设置中存在目标开关且处于开启状态 | switchName=\"wifi_switch\" | 返回开关状态为 true（已开启） |\n| TC-002 | 获取已关闭的设置开关状态 | 设备设置中存在目标开关且处于关闭状态 | switchName=\"bluetooth_switch\" | 返回开关状态为 false（已关闭） |\n| TC-003 | 获取系统默认开关状态 | 设备处于出厂默认设置 | switchName=\"auto_rotation\" | 返回开关默认状态值 |\n| TC-004 | 连续多次获取同一开关状态 | 开关状态在查询期间未发生变化 | switchName=\"wifi_switch\"，连续调用3次 | 每次返回结果一致且正确 |\n\n二、边界场景测试用例\n\n| 用例编号 | 用例名称 | 前置条件 | 输入参数 | 预期结果 |\n|---------|---------|---------|---------|---------|\n| TC-101 | 开关名称为最短有效字符串 | 存在长度为1的开关名 | switchName=\"a\" | 正常返回该开关状态 |\n| TC-102 | 开关名称为最大允许长度 | 存在系统允许的最大长度开关名 | switchName=最大长度字符串 | 正常返回该开关状态 |\n| TC-103 | 开关状态刚好发生切换时查询 | 开关正在从开启切换为关闭的瞬间 | switchName=\"wifi_switch\" | 返回切换后的最新状态或明确提示状态变更中 |\n| TC-104 | 设备中开关数量为零时查询 | 设备无任何可查询开关 | switchName=\"any_switch\" | 返回空列表或明确的无数据提示 |\n| TC-105 | 开关值恰好为布尔边界值 | 开关值为 true/false | switchName=\"edge_switch\" | 精确返回 true 或 false，不产生歧义 |\n\n三、异常场景测试用例\n\n| 用例编号 | 用例名称 | 前置条件 | 输入参数 | 预期结果 |\n|---------|---------|---------|---------|---------|\n| TC-201 | 查询不存在的开关名称 | 设备中不存在指定开关 | switchName=\"nonexistent_switch\" | 返回错误码及\"开关不存在\"提示信息 |\n| TC-202 | 传入空字符串作为开关名 | 无 | switchName=\"\" | 返回参数校验失败错误 |\n| TC-203 | 传入 null 作为开关名 | 无 | switchName=null | 返回参数不能为空错误 |\n| TC-204 | 传入特殊字符作为开关名 | 无 | switchName=\"@#$%^&*\" | 返回参数格式不合法错误 |\n| TC-205 | 传入超长字符串作为开关名 | 无 | switchName=超过最大长度限制的字符串 | 返回参数长度超限错误 |\n| TC-206 | 设备设置服务不可用时查询 | 系统设置服务已崩溃或未启动 | switchName=\"wifi_switch\" | 返回服务不可用错误，提示稍后重试 |\n| TC-207 | 无权限访问设置开关 | 当前应用未获得设置读取权限 | switchName=\"wifi_switch\" | 返回权限不足错误 |\n| TC-208 | 查询过程中设备重启 | 查询请求发出后设备发生重启 | switchName=\"wifi_switch\" | 返回请求中断错误，不返回错误数据 |\n\n四、组合场景测试用例\n\n| 用例编号 | 用例名称 | 前置条件 | 输入参数 | 预期结果 |\n|---------|---------|---------|---------|---------|\n| TC-301 | 批量获取多个开关状态 | 设备中存在多个开关 | switchNames=[\"wifi\", \"bluetooth\", \"gps\"] | 返回所有开关状态列表，每个状态正确 |\n| TC-302 | 批量获取包含不存在开关的混合列表 | 列表中部分开关存在，部分不存在 | switchNames=[\"wifi\", \"fake_switch\"] | 存在的开关返回正确状态，不存在的返回对应错误信息 |\n| TC-303 | 并发查询同一开关 | 多个线程/进程同时查询 | 并发调用 getSettingSwitch(\"wifi_switch\") | 各请求均返回正确结果，无数据竞争 |\n| TC-304 | 查询后立即修改再查询 | 开关状态在两次查询之间被修改 | 第一次查询→修改开关→第二次查询 | 第二次查询返回修改后的新状态 |\n| TC-305 | 设备低电量模式下查询开关 | 设备电量低于10%，进入省电模式 | switchName=\"wifi_switch\" | 正常返回开关状态，不受省电模式影响 |\n| TC-306 | 多用户切换后查询开关状态 | 设备从用户A切换到用户B | switchName=\"wifi_switch\" | 返回当前用户B对应的开关状态 |\n\n---\n\n总结：本次共生成 18 条测试用例，其中正常场景 4 条、边界场景 5 条、异常场景 8 条、组合场景 6 条。用例覆盖了 getSettingSwitch 工具在正常调用、边界输入、异常输入及服务异常等情况下的行为验证，确保工具在各种条件下均能返回正确结果或合理的错误提示。任务ID：36a08463-b9f7-4e5a-b497-5bdb400a3f2b。\n\n\nsession_id: 20260624_154316_f2159a","raw_output_chars":2680,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":13122,"completion_tokens":1952,"total_tokens":15074,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":6203,"completion_tokens":549,"total_tokens":6752},{"call":2,"prompt_tokens":6919,"completion_tokens":1403,"total_tokens":8322,"cached_tokens":4352,"cache_total_tokens":6919}],"cached_tokens":4352}},"hermes_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"skill-test-phone","description":"评估指定技能的效果、执行指定的用例。在如下场景时使用1.用户想要生成指定技能的评估用例2.运行指定测试用例并评估结果","skillType":"personal","runsOn":["phone"],"triggers":["getSettingSwitch","正常","异常","normal","error","skill","test","phone"],"apiToolCount":0,"cliToolCount":0,"requiresConfirmation":false,"headings":["生成测试用例","模式1：基于指定1个或多个skill生成测试用例","模式2：基于指定1个或多个tools生成测试用例","模式3：基于场景生成测试用例","测试用例生成流程（适用于所有模式）","时间戳记录（必做）","报告生成","1. 总览报告（表格形式）","2. 详情报告（表格形式）","Reference files"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-skill-test-phone-tool-evals` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-tool-evals\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
