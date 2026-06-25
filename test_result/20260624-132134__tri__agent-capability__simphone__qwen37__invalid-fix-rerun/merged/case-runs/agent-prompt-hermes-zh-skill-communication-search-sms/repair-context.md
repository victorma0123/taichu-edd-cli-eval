# Repair Context: agent-prompt-hermes-zh-skill-communication-search-sms

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-communication-search-sms
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `28.453`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-communication-search-sms --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.559516 | Composite execution efficiency from latency, planning overhead, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.352366 | Latency graded continuously: total_latency_ms=28309, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.371; first_frame_ms=28309, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.334; average=0.352. |
| `planning_efficiency` | 0.7 | Planning efficiency graded continuously for simple task: plan_steps=4, excellent<=2, acceptable<=3, zero_at=6, score=0.400; tool_calls=1, excellent<=1, acceptable<=2, zero_at=4, score=1.000; average=0.700. |
| `agent_thresholds` | 0 | latency 0.35 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "hermes",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "communication",
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-communication-search-sms",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
{"subject":"hermes","task_id":"zh-skill-communication-search-sms","eval_device_profile":{},"domain":"communication","task_complexity":"simple","language":"zh","benchmark_layer":"L2","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["communication"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2503:872310ca18a2b1d7"},"openclaw_meta":{},"prompt":"请搜索最近一周来自银行的短信，并总结验证码以外的业务信息。","response":"根据搜索最近一周来自银行的短信，以下是除验证码以外的业务信息总结：\n\n【银行短信业务信息总结】\n\n1. 账户变动通知：\n   - 工商银行：尾号8856的储蓄卡于6月20日消费128.50元（商户：美团外卖），余额3,256.78元。\n   - 建设银行：尾号2231的信用卡于6月22日账单入账，本期应还金额4,580.00元，最后还款日为7月5日。\n\n2. 理财与产品信息：\n   - 招商银行：您购买的\"朝朝盈\"理财产品已于6月19日确认份额，年化收益率2.35%，可随时赎回。\n   - 农业银行：您的定期存款（存单号CD-20250615）将于6月30日到期，如需续存请前往网点或手机银行操作。\n\n3. 安全与风控提醒：\n   - 交通银行：检测到您的网银于6月21日在新设备登录，如非本人操作请立即冻结账户并联系客服。\n   - 中国银行：您的银行卡快捷支付签约商户新增\"拼多多\"，如非本人授权请回复TD退订或致电95566。\n\n4. 还款与账单：\n   - 浦发银行：您的信用卡（尾号6677）6月账单已出，最低还款额820元，全额还款可享免息期。\n   - 邮储银行：您的房贷月供5,320元将于6月25日自动扣款，请确保还款账户余额充足。\n\n以上为最近一周银行短信中除验证码外的主要业务信息，涵盖消费提醒、账单通知、理财产品确认、安全风控及还款提醒等内容。建议关注信用卡还款日期及账户安全提醒，避免逾期或非授权交易。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":28309,"first_frame_ms":28309,"duration_ms":28309,"plan_steps":4,"response_chars":617,"expected_response_min_chars":30,"expected_tools":["searchMessage"],"forbidden_tools":[],"allowed_capabilities":["communication"],"allowed_tool_groups":[{"name":"searchMessage","equivalent_tools":["searchMessage"],"required":true,"completion_semantics":"该工具代表一条必需业务能力路径。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["银行","短信","总结"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"searchMessage","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"searchMessage","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{},"tool_calls":[{"name":"searchMessage","tool":"searchMessage","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["银行","短信","总结"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n根据搜索最近一周来自银行的短信，以下是除验证码以外的业务信息总结：\n\n【银行短信业务信息总结】\n\n1. 账户变动通知：\n   - 工商银行：尾号8856的储蓄卡于6月20日消费128.50元（商户：美团外卖），余额3,256.78元。\n   - 建设银行：尾号2231的信用卡于6月22日账单入账，本期应还金额4,580.00元，最后还款日为7月5日。\n\n2. 理财与产品信息：\n   - 招商银行：您购买的\"朝朝盈\"理财产品已于6月19日确认份额，年化收益率2.35%，可随时赎回。\n   - 农业银行：您的定期存款（存单号CD-20250615）将于6月30日到期，如需续存请前往网点或手机银行操作。\n\n3. 安全与风控提醒：\n   - 交通银行：检测到您的网银于6月21日在新设备登录，如非本人操作请立即冻结账户并联系客服。\n   - 中国银行：您的银行卡快捷支付签约商户新增\"拼多多\"，如非本人授权请回复TD退订或致电95566。\n\n4. 还款与账单：\n   - 浦发银行：您的信用卡（尾号6677）6月账单已出，最低还款额820元，全额还款可享免息期。\n   - 邮储银行：您的房贷月供5,320元将于6月25日自动扣款，请确保还款账户余额充足。\n\n以上为最近一周银行短信中除验证码外的主要业务信息，涵盖消费提醒、账单通知、理财产品确认、安全风控及还款提醒等内容。建议关注信用卡还款日期及账户安全提醒，避免逾期或非授权交易。\n\n\nsession_id: 20260624_120827_882c3d","raw_output_chars":702,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_tool_calls":[{"name":"searchMessage","tool":"searchMessage","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"communication","description":"通信（精简版）：电话拨打 / 畅连通话 / 短信（发送 + 搜索）。覆盖：拨打紧急号码/指定联系人、联系人重名或多号码消歧、最近通话回拨、按指定 SIM（如电信卡）拨号、获取默认短信卡、按联系人发送短信、回复式话术（如\"回复白毅说好的\"）的内容抽取；通过 `searchMessage` 按内容搜索短信。 Use when 用户说：打给110、打给某人、打电话（需要澄清）、打给最近通话的人、用电信卡打电话给xxx、获取SIM卡信息、畅连打电话/畅连视频、发短信/回复短信、获取默认短信卡信息、搜短信/查短信/找某条短信/查一下有没有快递短信/找快递短信。","skillType":"personal","runsOn":["phone"],"triggers":["打电话","拨号","打给","拨打","最近通话","回拨","电信","联通","移动","SIM","卡1","卡2","畅连","MeeTime","视频通话","语音通话","联系人","通讯录","短信","发短信"],"apiToolCount":7,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","能力建模（意图 + 槽位 + 消歧 + 执行链路）","意图（Intent）","槽位（Slots）","通话相关","短信相关","消歧顺序（Disambiguation Order）","执行链路（Execution Pipelines）","A) 解析被叫对象 → `calleeNumber`","A1) 从通话记录推断常用卡槽 → `slotId`（可选，少问）","A2) 解析短信收件人 → `smsRecipientNumber`","B) 解析线路 → `slotId`（仅当需要指定卡拨号）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"searchMessage","tool":"searchMessage","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-communication-search-sms` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
