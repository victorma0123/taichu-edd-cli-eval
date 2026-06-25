# Repair Context: agent-prompt-taichu-zh-skill-communication-search-sms

- Status: `FAIL`
- Case name: taichu shared prompt: zh-skill-communication-search-sms
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `34.219`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-skill-communication-search-sms --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `end_to_end_success` | 0.833333 | Task did not fully succeed; partial_success=0.83. |
| `task_success` | 0.833333 | Task did not fully succeed; partial_success=0.83. |
| `engineering_efficiency` | 0.378958 | Composite execution efficiency from latency, planning overhead, tokens=69850.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.231019 | Latency graded continuously: total_latency_ms=34057, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.243; first_frame_ms=34057, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.219; average=0.231. |
| `planning_efficiency` | 0.5 | Planning efficiency graded continuously for simple task: plan_steps=2, excellent<=2, acceptable<=3, zero_at=6, score=1.000; tool_calls=12, excellent<=1, acceptable<=2, zero_at=4, score=0.000; average=0.500. |
| `robustness` | 0.833333 | robustness explicit score. |
| `agent_thresholds` | 0 | latency 0.23 < 0.50 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "taichu",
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
:{"arguments":{"keyword":"95533","limit":20},"functionName":"searchMessage","skillName":"communication"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"searchMessage\", \"params\": {\"arguments\": {\"keyword\": \"95533\", \"limit\": 20}, \"functionName\": \"searchMessage\", \"skillName\": \"communication\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"recipient\": \"联系人\", \"message\": \"\", \"requiresConfirmation\": true}}"},{"toolCallId":"call_2f6169b860fc40b0a897873c","toolName":"FunctionExec","params":{"arguments":{"keyword":"信用卡","limit":20},"functionName":"searchMessage","skillName":"communication"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"searchMessage\", \"params\": {\"arguments\": {\"keyword\": \"信用卡\", \"limit\": 20}, \"functionName\": \"searchMessage\", \"skillName\": \"communication\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"recipient\": \"联系人\", \"message\": \"\", \"requiresConfirmation\": true}}"},{"toolCallId":"call_99328ea23a9b46f58d719e25","toolName":"FunctionExec","params":{"arguments":{"keyword":"账户","limit":20},"functionName":"searchMessage","skillName":"communication"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"searchMessage\", \"params\": {\"arguments\": {\"keyword\": \"账户\", \"limit\": 20}, \"functionName\": \"searchMessage\", \"skillName\": \"communication\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"recipient\": \"联系人\", \"message\": \"\", \"requiresConfirmation\": true}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_3abb191c72b84fd79f6ab83b","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"银行","limit":50},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_efb87aad51e5416c97e2bb2e","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"招商银行","limit":20},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_499783f105ce4ede84a0cfd3","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"工商银行","limit":20},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_ba3800b3f4ad478f8b88c7ca","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"建设银行","limit":20},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_3845148ead8a4cd98413b719","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"农业银行","limit":20},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_acde743186df4eaab5ed8387","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"中国银行","limit":20},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_195e85d9966f4e3880439cae","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"交通银行","limit":20},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_63afffecb8ee44a681fb5a6f","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"95555","limit":20},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_e9f47f71b28748ad845d80a3","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"95588","limit":20},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_e15ad7658a4949f5a2498886","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"95533","limit":20},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_f637c763121b4de88a027909","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"信用卡","limit":20},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_2f6169b860fc40b0a897873c","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"账户","limit":20},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_99328ea23a9b46f58d719e25","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_3abb191c72b84fd79f6ab83b","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_efb87aad51e5416c97e2bb2e","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_499783f105ce4ede84a0cfd3","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_ba3800b3f4ad478f8b88c7ca","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_3845148ead8a4cd98413b719","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_acde743186df4eaab5ed8387","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_195e85d9966f4e3880439cae","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_63afffecb8ee44a681fb5a6f","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_e9f47f71b28748ad845d80a3","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_e15ad7658a4949f5a2498886","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_f637c763121b4de88a027909","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_2f6169b860fc40b0a897873c","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_99328ea23a9b46f58d719e25","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":true},"token_usage":{"source":"taichu_session_history","estimated":false,"session_id":"a769920b-1f5c-474f-8856-f29786ff3915","api_calls":5,"prompt_tokens":68502,"completion_tokens":1348,"total_tokens":69850,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_072329_a769920b.jsonl"]},"taichu_trace_usage":{"ok":true,"source":"taichu_session_history","session_id":"a769920b-1f5c-474f-8856-f29786ff3915","usage":{"source":"taichu_session_history","estimated":false,"session_id":"a769920b-1f5c-474f-8856-f29786ff3915","api_calls":5,"prompt_tokens":68502,"completion_tokens":1348,"total_tokens":69850,"max_expected_tokens":4096,"history_root":"D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history","history_files":["D:\\code\\edd-project\\taichu-auto-edd\\runs\\edd-phone-skill-policy-20260622\\workspaces\\.taichu-service-sessions\\history\\20260624_072329_a769920b.jsonl"]},"fallback_from":"taichu_trace_api","trace_api_errors":["full: HTTP 404 ","my: HTTP 404 "]}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-skill-communication-search-sms` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: end_to_end_success, task_success, engineering_efficiency, latency, planning_efficiency, robustness, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
