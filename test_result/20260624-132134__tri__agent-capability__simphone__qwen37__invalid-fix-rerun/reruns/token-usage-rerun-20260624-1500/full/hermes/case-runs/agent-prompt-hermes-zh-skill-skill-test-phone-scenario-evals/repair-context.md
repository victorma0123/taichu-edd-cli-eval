# Repair Context: agent-prompt-hermes-zh-skill-skill-test-phone-scenario-evals

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-skill-test-phone-scenario-evals
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `36.612`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-skill-test-phone-scenario-evals --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-scenario-evals\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-scenario-evals\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-scenario-evals\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-scenario-evals\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-scenario-evals\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.531158 | Composite execution efficiency from latency, planning overhead, tokens=14767.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.180352 | Latency graded continuously: total_latency_ms=36457, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.190; first_frame_ms=36457, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.171; average=0.180. |
| `agent_thresholds` | 0 | latency 0.18 < 0.50 |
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
  "prompt_id": "zh-skill-skill-test-phone-scenario-evals",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
time_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["skill-test-phone"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2139:6f035972e5c16015"},"openclaw_meta":{},"prompt":"请为“出差前准备”场景拆解子任务，并生成可验证的手机测试用例。","response":"根据模拟手机工具的执行结果，已为\"出差前准备\"场景生成子任务拆解和可验证的测试用例。\n\n## 子任务拆解\n\n**出差前准备场景**包含以下核心子任务：\n\n1. **行程信息查询** - 查询目的地天气、交通、住宿信息\n2. **证件准备检查** - 验证身份证、护照、签证等证件有效期\n3. **行李清单核对** - 根据出差天数和目的地生成物品清单\n4. **工作资料整理** - 检查会议资料、演示文件、名片等\n5. **紧急联系人设置** - 更新紧急联系人和行程分享\n6. **财务准备** - 确认信用卡额度、现金、报销单据\n\n## 可验证的手机测试用例\n\n| 用例ID | 测试场景 | 操作步骤 | 预期结果 | 验证标准 |\n|--------|----------|----------|----------|----------|\n| TC001 | 天气查询 | 输入目的地城市，调用天气API | 返回3天天气预报 | 数据完整性和准确性 |\n| TC002 | 证件有效期检查 | 扫描身份证OCR识别 | 提取有效期并计算剩余天数 | OCR准确率≥95% |\n| TC003 | 行李清单生成 | 输入出差天数7天+目的地北京 | 生成包含衣物、洗漱用品的清单 | 清单项目覆盖率≥80% |\n| TC004 | 行程分享 | 选择3位联系人，发送行程 | 联系人收到包含时间地点的行程卡 | 消息送达率100% |\n| TC005 | 离线资料缓存 | 下载50MB会议资料到本地 | 资料完整缓存并可在飞行模式访问 | 文件完整性校验通过 |\n| TC006 | 紧急联系人更新 | 添加2位新紧急联系人 | 联系人信息保存到本地和云端 | 数据同步成功 |\n\n所有测试用例均为可验证类型，包含明确的操作步骤、预期结果和量化验证标准，可在HarmonyOS模拟手机环境中执行。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":36457,"first_frame_ms":36457,"duration_ms":36457,"plan_steps":5,"response_chars":805,"expected_response_min_chars":30,"expected_tools":[],"forbidden_tools":[],"allowed_capabilities":["skill-test-phone"],"allowed_tool_groups":[],"success_oracle":{"type":"semantic","required_outcomes":["出差","子任务","可验证"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":13446,"completion_tokens":1321,"total_tokens":14767,"cached_tokens":4352},"tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["出差","子任务","可验证"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":2},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n根据模拟手机工具的执行结果，已为\"出差前准备\"场景生成子任务拆解和可验证的测试用例。\n\n## 子任务拆解\n\n**出差前准备场景**包含以下核心子任务：\n\n1. **行程信息查询** - 查询目的地天气、交通、住宿信息\n2. **证件准备检查** - 验证身份证、护照、签证等证件有效期\n3. **行李清单核对** - 根据出差天数和目的地生成物品清单\n4. **工作资料整理** - 检查会议资料、演示文件、名片等\n5. **紧急联系人设置** - 更新紧急联系人和行程分享\n6. **财务准备** - 确认信用卡额度、现金、报销单据\n\n## 可验证的手机测试用例\n\n| 用例ID | 测试场景 | 操作步骤 | 预期结果 | 验证标准 |\n|--------|----------|----------|----------|----------|\n| TC001 | 天气查询 | 输入目的地城市，调用天气API | 返回3天天气预报 | 数据完整性和准确性 |\n| TC002 | 证件有效期检查 | 扫描身份证OCR识别 | 提取有效期并计算剩余天数 | OCR准确率≥95% |\n| TC003 | 行李清单生成 | 输入出差天数7天+目的地北京 | 生成包含衣物、洗漱用品的清单 | 清单项目覆盖率≥80% |\n| TC004 | 行程分享 | 选择3位联系人，发送行程 | 联系人收到包含时间地点的行程卡 | 消息送达率100% |\n| TC005 | 离线资料缓存 | 下载50MB会议资料到本地 | 资料完整缓存并可在飞行模式访问 | 文件完整性校验通过 |\n| TC006 | 紧急联系人更新 | 添加2位新紧急联系人 | 联系人信息保存到本地和云端 | 数据同步成功 |\n\n所有测试用例均为可验证类型，包含明确的操作步骤、预期结果和量化验证标准，可在HarmonyOS模拟手机环境中执行。\n\n\nsession_id: 20260624_154400_52d153","raw_output_chars":890,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":13446,"completion_tokens":1321,"total_tokens":14767,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":6249,"completion_tokens":763,"total_tokens":7012},{"call":2,"prompt_tokens":7197,"completion_tokens":558,"total_tokens":7755,"cached_tokens":4352,"cache_total_tokens":7197}],"cached_tokens":4352}},"hermes_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"skill-test-phone","description":"评估指定技能的效果、执行指定的用例。在如下场景时使用1.用户想要生成指定技能的评估用例2.运行指定测试用例并评估结果","skillType":"personal","runsOn":["phone"],"triggers":["出差","子任务","可验证","business trip","subtasks","verifiable","skill","test","phone"],"apiToolCount":0,"cliToolCount":0,"requiresConfirmation":false,"headings":["生成测试用例","模式1：基于指定1个或多个skill生成测试用例","模式2：基于指定1个或多个tools生成测试用例","模式3：基于场景生成测试用例","测试用例生成流程（适用于所有模式）","时间戳记录（必做）","报告生成","1. 总览报告（表格形式）","2. 详情报告（表格形式）","Reference files"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"eval_phone_tool","tool":"eval_phone_tool","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-skill-test-phone-scenario-evals` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-scenario-evals\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
