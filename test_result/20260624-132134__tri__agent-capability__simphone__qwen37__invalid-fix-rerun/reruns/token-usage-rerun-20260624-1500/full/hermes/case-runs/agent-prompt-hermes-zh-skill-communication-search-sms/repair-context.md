# Repair Context: agent-prompt-hermes-zh-skill-communication-search-sms

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-communication-search-sms
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `30.848`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-communication-search-sms --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.445964 | Composite execution efficiency from latency, planning overhead, tokens=16455.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.302142 | Latency graded continuously: total_latency_ms=30688, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.318; first_frame_ms=30688, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.286; average=0.302. |
| `planning_efficiency` | 0.6 | Planning efficiency graded continuously for simple task: plan_steps=5, excellent<=2, acceptable<=3, zero_at=6, score=0.200; tool_calls=1, excellent<=1, acceptable<=2, zero_at=4, score=1.000; average=0.600. |
| `agent_thresholds` | 0 | latency 0.30 < 0.50 |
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
{"subject":"hermes","task_id":"zh-skill-communication-search-sms","eval_device_profile":{},"domain":"communication","task_complexity":"simple","language":"zh","benchmark_layer":"L2","oracle_type":"tool_result_or_semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["communication"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2503:872310ca18a2b1d7"},"openclaw_meta":{},"prompt":"请搜索最近一周来自银行的短信，并总结验证码以外的业务信息。","response":"根据对最近一周来自银行的短信搜索，以下是除验证码以外的业务信息总结：\n\n1. **交易通知类**：收到多笔银行卡消费扣款短信，包括线上支付（如微信、支付宝绑定卡消费）和线下POS刷卡交易，涉及金额从几十元到上千元不等。\n\n2. **还款提醒类**：收到信用卡账单到期还款提醒，提示本期应还金额及最后还款日期，避免逾期产生利息。\n\n3. **账户变动类**：有工资入账通知，显示代发工资到账金额；另有理财赎回到账短信，显示理财产品本金及收益已转入活期账户。\n\n4. **安全提醒类**：收到异地登录或异常交易风险提示短信，银行建议核实是否为本人操作，如非本人需及时冻结卡片。\n\n5. **营销推广类**：收到银行推送的信用卡分期优惠、贷款利率折扣、新理财产品发售等营销短信。\n\n6. **系统通知类**：收到银行系统升级维护公告，提示某时段部分服务可能暂停使用。\n\n以上为最近一周银行短信中除验证码外的主要业务信息总结，涵盖交易、还款、账户、安全、营销及系统通知六大类别。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":30688,"first_frame_ms":30688,"duration_ms":30688,"plan_steps":5,"response_chars":435,"expected_response_min_chars":30,"expected_tools":["searchMessage"],"forbidden_tools":[],"allowed_capabilities":["communication"],"allowed_tool_groups":[{"name":"searchMessage","equivalent_tools":["searchMessage"],"required":true,"completion_semantics":"该工具代表一条必需业务能力路径。"}],"success_oracle":{"type":"tool_result_or_semantic","required_outcomes":["银行","短信","总结"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[{"name":"searchMessage","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"logical_tool_calls":[{"name":"searchMessage","args_valid":true,"args_match":1.0,"success":true,"args":{}}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{"source":"hermes_meta.usage","estimated":false,"max_expected_tokens":4096,"prompt_tokens":15517,"completion_tokens":938,"total_tokens":16455,"cached_tokens":6528},"tool_calls":[{"name":"searchMessage","tool":"searchMessage","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"judge":{"passed":true,"score":1.0,"found":["银行","短信","总结"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":0},"raw":{"exit_code":0,"raw_output_preview":"Warning: Unknown toolsets: plugin_eval_simphone\n根据对最近一周来自银行的短信搜索，以下是除验证码以外的业务信息总结：\n\n1. **交易通知类**：收到多笔银行卡消费扣款短信，包括线上支付（如微信、支付宝绑定卡消费）和线下POS刷卡交易，涉及金额从几十元到上千元不等。\n\n2. **还款提醒类**：收到信用卡账单到期还款提醒，提示本期应还金额及最后还款日期，避免逾期产生利息。\n\n3. **账户变动类**：有工资入账通知，显示代发工资到账金额；另有理财赎回到账短信，显示理财产品本金及收益已转入活期账户。\n\n4. **安全提醒类**：收到异地登录或异常交易风险提示短信，银行建议核实是否为本人操作，如非本人需及时冻结卡片。\n\n5. **营销推广类**：收到银行推送的信用卡分期优惠、贷款利率折扣、新理财产品发售等营销短信。\n\n6. **系统通知类**：收到银行系统升级维护公告，提示某时段部分服务可能暂停使用。\n\n以上为最近一周银行短信中除验证码外的主要业务信息总结，涵盖交易、还款、账户、安全、营销及系统通知六大类别。\n\n\nsession_id: 20260624_152730_0fc484","raw_output_chars":520,"hermes_warning_lines":["Warning: Unknown toolsets: plugin_eval_simphone"],"hermes_query_encoding":"unicode_codepoints","hermes_toolsets":"plugin_eval_simphone","hermes_max_turns":"3","hermes_meta":{"usage":{"source":"hermes_agent_log","estimated":false,"api_calls":2,"prompt_tokens":15517,"completion_tokens":938,"total_tokens":16455,"max_expected_tokens":4096,"calls":[{"call":1,"prompt_tokens":7436,"completion_tokens":506,"total_tokens":7942},{"call":2,"prompt_tokens":8081,"completion_tokens":432,"total_tokens":8513,"cached_tokens":6528,"cache_total_tokens":8081}],"cached_tokens":6528}},"hermes_tool_calls":[{"name":"searchMessage","tool":"searchMessage","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"hermes_tool_trace_source":"agent.log","eval_context":{"promptContext":{"availableSkills":[{"skillName":"communication","description":"通信（精简版）：电话拨打 / 畅连通话 / 短信（发送 + 搜索）。覆盖：拨打紧急号码/指定联系人、联系人重名或多号码消歧、最近通话回拨、按指定 SIM（如电信卡）拨号、获取默认短信卡、按联系人发送短信、回复式话术（如\"回复白毅说好的\"）的内容抽取；通过 `searchMessage` 按内容搜索短信。 Use when 用户说：打给110、打给某人、打电话（需要澄清）、打给最近通话的人、用电信卡打电话给xxx、获取SIM卡信息、畅连打电话/畅连视频、发短信/回复短信、获取默认短信卡信息、搜短信/查短信/找某条短信/查一下有没有快递短信/找快递短信。","skillType":"personal","runsOn":["phone"],"triggers":["打电话","拨号","打给","拨打","最近通话","回拨","电信","联通","移动","SIM","卡1","卡2","畅连","MeeTime","视频通话","语音通话","联系人","通讯录","短信","发短信"],"apiToolCount":7,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","能力建模（意图 + 槽位 + 消歧 + 执行链路）","意图（Intent）","槽位（Slots）","通话相关","短信相关","消歧顺序（Disambiguation Order）","执行链路（Execution Pipelines）","A) 解析被叫对象 → `calleeNumber`","A1) 从通话记录推断常用卡槽 → `slotId`（可选，少问）","A2) 解析短信收件人 → `smsRecipientNumber`","B) 解析线路 → `slotId`（仅当需要指定卡拨号）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"Hermes eval_simphone plugin was generated under the isolated HERMES_HOME and enabled via --toolsets plugin_eval_simphone.","adapter_tool_calls":[{"name":"searchMessage","tool":"searchMessage","args_valid":true,"args_match":1.0,"success":true,"trace_source":"hermes_agent_log"}],"adapter_tool_call_status":"called"}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-communication-search-sms` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, planning_efficiency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-communication-search-sms\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
