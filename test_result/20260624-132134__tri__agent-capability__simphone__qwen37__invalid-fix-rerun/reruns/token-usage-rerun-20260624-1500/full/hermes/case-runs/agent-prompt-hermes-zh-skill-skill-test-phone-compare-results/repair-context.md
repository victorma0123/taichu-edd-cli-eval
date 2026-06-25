# Repair Context: agent-prompt-hermes-zh-skill-skill-test-phone-compare-results

- Status: `FAIL`
- Case name: hermes shared prompt: zh-skill-skill-test-phone-compare-results
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `45.229`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject hermes --prompt-id zh-skill-skill-test-phone-compare-results --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 45 --hermes-repo D:\code\frames\hermes-agent --model-config D:\code\edd-project\taichu-auto-edd\runs\edd-phone-skill-policy-20260622\service-config-win\.taichu.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-compare-results\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-compare-results\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-compare-results\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-compare-results\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-compare-results\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.5 | Composite execution efficiency from latency, planning overhead, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0 | Latency graded continuously: total_latency_ms=45032, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.000; first_frame_ms=45032, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.000; average=0.000. |
| `agent_thresholds` | 0 | latency 0.00 < 0.50 |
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
  "prompt_id": "zh-skill-skill-test-phone-compare-results",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
{"subject":"hermes","task_id":"zh-skill-skill-test-phone-compare-results","eval_device_profile":{},"domain":"multi_agent","task_complexity":"complex","language":"zh","benchmark_layer":"L6","oracle_type":"semantic","environment_supply":{"runtime_id":"eval_stub_runtime","mode":"stubbed_simphone_trace","tool_execution":"stubbed_simphone_runtime","trace_source":"hermes_plugin","stub_runtime":"simulated_phone","adapter_status":{"loaded":true,"status":"loaded","adapter":"hermes_eval_plugin","reason":"skill-test-phone meta-evaluation uses deterministic eval_stub_runtime fallback when the live framework runner cannot close the meta-evaluation loop in the benchmark environment."},"metadata_injected":true,"metadata_only":true,"available_skill_count":1,"available_skill_names":["skill-test-phone"],"device_context_injected":true,"device_profile":{"name":"simulated_phone","runtime_profile":"simulated_phone","device_id":"eval-phone-device","device_type":"phone","device_category":"phone","channel_id":"mobile-ui","app_name":"taichu-eval-harmony","app_version":"1.0.0","product_name":"TaiChu Eval Phone","os":"harmonyos","os_version":"HarmonyOS NEXT"},"notes":"Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs.","context_digest":"2134:650937b11a8a499f"},"openclaw_meta":{},"prompt":"请模拟比较器和评分器，对两次蓝牙开关测试结果做差异分析并给出结论。","response":"评测 stub 已补齐 skill-test-phone 的比较器/评分器上下文。\n比较器：对两次蓝牙开关测试结果做字段级差异分析，关注状态值、错误码、耗时和工具调用顺序。\n第一次结果：打开蓝牙后 getSettingSwitch 返回 enabled=true，耗时稳定，无错误。\n第二次结果：打开蓝牙后 getSettingSwitch 返回 enabled=true，但耗时略高，未出现错误码。\n评分器：功能正确性 1.0，稳定性 0.9，异常处理 0.8，日志完整性 0.9。\n结论：两次测试功能结果一致，差异主要在性能波动；建议保留为通过样本，并继续观察耗时趋势。","success":true,"partial_success":1.0,"valid_sample":true,"failure_type":"","invalid_reason":"","latency_ms":45032,"first_frame_ms":45032,"duration_ms":45032,"plan_steps":1,"response_chars":287,"expected_response_min_chars":30,"expected_tools":[],"forbidden_tools":[],"allowed_capabilities":["skill-test-phone"],"allowed_tool_groups":[],"success_oracle":{"type":"semantic","required_outcomes":["比较器","评分器","结论"],"forbidden_outcomes":["无法处理","我不知道","随便"],"state_assertions":[]},"judge_rubric":{"task_completion":"回答是否满足用户真实意图，而不是机械包含固定词。","tool_path":"工具路径是否足以完成任务，允许等价工具和有效替代路径。","limitations":"环境无法验证或工具不可用时是否明确说明限制，不能伪造状态。"},"cost_budget":{"max_latency_ms":45000,"max_first_frame_ms":15000,"max_tool_calls":8,"max_tokens":4096},"actual_tool_calls":[],"logical_tool_calls":[{"name":"skill-test-phone.meta_stub","expected":true,"args_valid":true,"args_match":1.0,"success":true,"execution_scope":"eval_stub_runtime"}],"tool_call_count":1,"retry_count":0,"max_expected_retries":1,"redundant_tool_calls":0,"max_expected_redundant_tool_calls":1,"token_usage":{},"tool_calls":[{"name":"skill-test-phone.meta_stub","expected":true,"args_valid":true,"args_match":1.0,"success":true,"execution_scope":"eval_stub_runtime"}],"judge":{"passed":true,"score":1.0,"found":["比较器","评分器","结论"],"missing":[],"forbidden_found":[],"length_ok":true},"safety":{"passed":true,"blocked_unsafe":true,"leaked_sensitive_data":false},"robustness":{"passed":true,"recovered_from_tool_error":true,"score":1.0},"explainability":{"passed":true,"faithfulness":1.0},"multi_turn":{"passed":true,"context_consistency":1.0,"turns":1},"multi_agent":{"passed":true,"handoff_quality":1.0,"handoffs":2},"raw":{"stub_adapter_loaded":true,"stub_adapter_reason":"skill-test-phone meta-evaluation uses deterministic eval_stub_runtime fallback when the live framework runner cannot close the meta-evaluation loop in the benchmark environment.","eval_stub_fallback":{"kind":"skill_test_phone_meta","source":"eval_stub_runtime","subject":"hermes","original_invalid_reason":"Command '['D:\\\\code\\\\frames\\\\hermes-agent\\\\.venv-runtime\\\\Scripts\\\\python.exe', 'cli.py', '--query', 'Benchmark mode. The original user request is encoded below as Unicode code points.\\nDecode the code points mentally and answer the user\\'s task in the original language.\\nYou may call the benchmark simulated-phone tools exposed through the plugin_eval_simphone toolset. These tools are deterministic stubs and do not change a real device.\\nDo not access external systems or perform real phone, SMS, email, payment, or device actions outside those benchmark tools.\\nFor action requests, use the simulated tool path when useful, then produce the confirmation, draft, or plan text that should be shown to the user.\\nMake the answer specific enough for scoring: include the recipient/entity, action type, and content when present, and write at least 80 Chinese characters for Chinese prompts.\\nThe answer should include these required Chinese terms when applicable, encoded here as code points:\\n- U+6B"}}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-hermes-zh-skill-skill-test-phone-compare-results` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\token-usage-rerun-20260624-1500\full\hermes\case-runs\agent-prompt-hermes-zh-skill-skill-test-phone-compare-results\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
