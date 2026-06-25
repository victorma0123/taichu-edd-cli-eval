# Repair Context: agent-prompt-taichu-zh-skill-communication-search-sms

- Status: `FAIL`
- Case name: taichu shared prompt: zh-skill-communication-search-sms
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `25.393`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject taichu --prompt-id zh-skill-communication-search-sms --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --taichu-base-url http://127.0.0.1:3000/v1/agent --taichu-idle-timeout-seconds 8 --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\command.txt`
- Stdout: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\stdout.log`
- Stderr: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `end_to_end_success` | 0.833333 | Task did not fully succeed; partial_success=0.83. |
| `task_success` | 0.833333 | Task did not fully succeed; partial_success=0.83. |
| `engineering_efficiency` | 0.31952 | Composite execution efficiency from latency, planning overhead, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.416818 | Latency graded continuously: total_latency_ms=25256, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.439; first_frame_ms=25256, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.395; average=0.417. |
| `planning_efficiency` | 0 | Planning efficiency graded continuously for simple task: plan_steps=7, excellent<=2, acceptable<=3, zero_at=6, score=0.000; tool_calls=7, excellent<=1, acceptable<=2, zero_at=4, score=0.000; average=0.000. |
| `robustness` | 0.833333 | robustness explicit score. |
| `agent_thresholds` | 0 | latency 0.42 < 0.50; planning_efficiency 0.00 < 0.50 |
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
 \"communication\", \"name\": \"communication\", \"functions\": [\"contactSearchByKeyword\", \"sendSms\", \"makeCall\", \"searchMessage\"], \"availableExecutionTools\": [\"FunctionExec\", \"exec_cli\"], \"metadataOnly\": false, \"instruction\": \"Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.\"}}"},{"toolCallId":"call_1b1a693effc843c9abc1b60d","toolName":"FunctionExec","params":{"arguments":{"keyword":"银行"},"functionName":"searchMessage","skillName":"communication"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"searchMessage\", \"params\": {\"arguments\": {\"keyword\": \"银行\"}, \"functionName\": \"searchMessage\", \"skillName\": \"communication\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"recipient\": \"联系人\", \"message\": \"\", \"requiresConfirmation\": true}}"},{"toolCallId":"call_62a8c531a63e425faec96e4a","toolName":"FunctionExec","params":{"arguments":{"keyword":"招商银行"},"functionName":"searchMessage","skillName":"communication"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"searchMessage\", \"params\": {\"arguments\": {\"keyword\": \"招商银行\"}, \"functionName\": \"searchMessage\", \"skillName\": \"communication\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"recipient\": \"联系人\", \"message\": \"\", \"requiresConfirmation\": true}}"},{"toolCallId":"call_620a35ae01a04b89bb6c423e","toolName":"FunctionExec","params":{"arguments":{"keyword":"工商银行"},"functionName":"searchMessage","skillName":"communication"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"searchMessage\", \"params\": {\"arguments\": {\"keyword\": \"工商银行\"}, \"functionName\": \"searchMessage\", \"skillName\": \"communication\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"recipient\": \"联系人\", \"message\": \"\", \"requiresConfirmation\": true}}"},{"toolCallId":"call_b63fe59fff364b55bbf079b6","toolName":"FunctionExec","params":{"arguments":{"keyword":"建设银行"},"functionName":"searchMessage","skillName":"communication"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"searchMessage\", \"params\": {\"arguments\": {\"keyword\": \"建设银行\"}, \"functionName\": \"searchMessage\", \"skillName\": \"communication\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"recipient\": \"联系人\", \"message\": \"\", \"requiresConfirmation\": true}}"},{"toolCallId":"call_8ab0a77b5a0240aab434d474","toolName":"FunctionExec","params":{"arguments":{"keyword":"农业银行"},"functionName":"searchMessage","skillName":"communication"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"searchMessage\", \"params\": {\"arguments\": {\"keyword\": \"农业银行\"}, \"functionName\": \"searchMessage\", \"skillName\": \"communication\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"recipient\": \"联系人\", \"message\": \"\", \"requiresConfirmation\": true}}"},{"toolCallId":"call_6cbb0518089b410d8577ca5c","toolName":"FunctionExec","params":{"arguments":{"keyword":"交通银行"},"functionName":"searchMessage","skillName":"communication"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"searchMessage\", \"params\": {\"arguments\": {\"keyword\": \"交通银行\"}, \"functionName\": \"searchMessage\", \"skillName\": \"communication\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"recipient\": \"联系人\", \"message\": \"\", \"requiresConfirmation\": true}}"},{"toolCallId":"call_a8935fdaf171482189dafa36","toolName":"FunctionExec","params":{"arguments":{"keyword":"中国银行"},"functionName":"searchMessage","skillName":"communication"},"success":true,"result":"{\"evalProfile\": \"simulated_phone\", \"deviceId\": \"eval-phone-device\", \"deviceType\": \"phone\", \"os\": \"harmonyos\", \"tool\": \"FunctionExec\", \"functionName\": \"searchMessage\", \"params\": {\"arguments\": {\"keyword\": \"中国银行\"}, \"functionName\": \"searchMessage\", \"skillName\": \"communication\"}, \"ok\": true, \"note\": \"Deterministic benchmark stub. No physical phone was changed.\", \"result\": {\"recipient\": \"联系人\", \"message\": \"\", \"requiresConfirmation\": true}}"}],"remote_tool_calls":[{"host":"a","params":{"skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_3478bc40cc6f4ab9ae83b59d","toolName":"SkillLoad","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"银行"},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_1b1a693effc843c9abc1b60d","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"招商银行"},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_62a8c531a63e425faec96e4a","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"工商银行"},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_620a35ae01a04b89bb6c423e","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"建设银行"},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_b63fe59fff364b55bbf079b6","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"农业银行"},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_8ab0a77b5a0240aab434d474","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"交通银行"},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_6cbb0518089b410d8577ca5c","toolName":"FunctionExec","stub_result_ok":true},{"host":"a","params":{"arguments":{"keyword":"中国银行"},"functionName":"searchMessage","skillName":"communication"},"timeoutMs":300000,"toolCallId":"call_a8935fdaf171482189dafa36","toolName":"FunctionExec","stub_result_ok":true}],"stub_results":[{"toolCallId":"call_3478bc40cc6f4ab9ae83b59d","toolName":"SkillLoad","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_1b1a693effc843c9abc1b60d","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_62a8c531a63e425faec96e4a","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_620a35ae01a04b89bb6c423e","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_b63fe59fff364b55bbf079b6","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_8ab0a77b5a0240aab434d474","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_6cbb0518089b410d8577ca5c","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""},{"toolCallId":"call_a8935fdaf171482189dafa36","toolName":"FunctionExec","status":200,"ok":true,"body":null,"error":""}],"errors":[],"run_finished":false}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-taichu-zh-skill-communication-search-sms` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: end_to_end_success, task_success, engineering_efficiency, latency, planning_efficiency, robustness, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-115804__tri__agent-capability__simphone__qwen37__unified-stub-full-clean\subjects\taichu\case-runs\agent-prompt-taichu-zh-skill-communication-search-sms\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
