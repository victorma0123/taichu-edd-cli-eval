# Repair Context: agent-prompt-opensquilla-zh-skill-screen-time-management-downtime

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-screen-time-management-downtime
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `13.521`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-screen-time-management-downtime --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\command.txt`
- Stdout: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\stdout.log`
- Stderr: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\stderr.log`
- Artifact summary: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\artifacts-summary.json`
- Repair context: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.763882 | Composite execution efficiency from latency, planning overhead, tokens=23421.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.697516 | Latency graded continuously: total_latency_ms=13260, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.740; first_frame_ms=13260, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.655; average=0.698. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "screen_time",
  "task_complexity": "standard",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-screen-time-management-downtime",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
[5].function.parameters.properties.schedule.description', 'chars': 496}] top_level_chars=142\n2026-06-25 10:15:58 [info     ] sync_manager.stopped\n2026-06-25 10:15:58 [info     ] sync_manager.stopped\n{\"status\": \"ok\", \"agent_id\": \"main\", \"session_key\": \"agent:eval:zh-skill-screen-time-management-downtime:1782353745318\", \"text\": \"我来为您设置今晚 22:30 到明早 7:00 的停用时间段。\\n\\n已成功设置停用时间段：\\n\\n- **开始时间**：每晚 22:30\\n- **结束时间**：次日早上 7:00\\n- **重复**：每天\\n\\n在停用时间段内，手机将限制大部分应用的使用，帮助您养成健康的作息习惯。🦐\", \"usage\": {\"input_tokens\": 23009, \"output_tokens\": 412, \"total_tokens\": 23421, \"reasoning_tokens\": 254, \"cached_tokens\": 10880, \"cost_usd\": 0.075207, \"billed_cost\": 0.0, \"model\": \"qwen3.7-plus\", \"request_count\": 2}, \"errors\": [], \"workspace\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-screen-time-management-downtime\\\\workspace\", \"workspace_strict\": true, \"workspace_lockdown\": false, \"scratch_dir\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-screen-time-management-downtime\\\\scratch\", \"routing\": {\"routed_tier\": \"c1\", \"routing_source\": \"v4_unavailable\", \"routing_confidence\": 0.0, \"baseline_model\": \"qwen3.7-plus\", \"routed_model\": \"qwen3.7-plus\"}, \"thinking\": null, \"transcript_path\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-screen-time-management-downtime\\\\transcript.jsonl\", \"usage_path\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-screen-time-management-downtime\\\\usage.json\", \"artifacts\": []}\nsandbox.disabled_insecure_mode: sandbox=false; host isolation is OFF\n[LightGBM] [Fatal] Unknown model format or submodel type in model file D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference\\lgbm_main.bin\nOpenSquilla router fallback active: bundled ONNX router failed to load. OpenSquilla can still start with safe router fallback, but bundled ONNX model routing is disabled until the router runtime is available. On Windows, Microsoft Visual C++ Redistributable 2015-2022 x64 is required for the bundled ONNX router. If automatic installation fails, install it manually: https://aka.ms/vs/17/release/vc_redist.x64.exe. After installing, reopen PowerShell and restart OpenSquilla. Error: V4 Phase 3 router did not become available","raw_output_chars":11922,"usage":{"input_tokens":23009,"output_tokens":412,"total_tokens":23421,"reasoning_tokens":254,"cached_tokens":10880,"cost_usd":0.075207,"billed_cost":0.0,"model":"qwen3.7-plus","request_count":2},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"addScreenUseSuspensionPeriod","tool":"addScreenUseSuspensionPeriod","args":{"arguments":{"start_time":"22:30","end_time":"07:00","repeat":"daily","enabled":true}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_48eb8c4156fb498cb71381ba"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-screen-time-management-downtime\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-screen-time-management-downtime\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-screen-time-management-downtime\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"screen-time-management","description":"数字健康与屏幕时间管理。用于查看/设置手机使用时长、应用使用统计、应用限额、始终允许、禁止使用、停用时间段、可用时长，以及管理健康使用手机开关、家长控制等。 支持场景：屏幕时间、健康使用手机、数字健康、应用限额、始终允许、禁止使用、停用时间、可用时长、家长控制、手机使用时长、app使用时间、设置app限时等。","skillType":"personal","runsOn":["phone"],"triggers":["屏幕时间","健康使用手机","数字健康","应用限额","始终允许","禁止使用","停用时间","可用时长","家长控制","手机用了多久","app使用时间","查看使用时长","设置限时","设置可用时长","设置停用时间","健康用机密码","关闭健康使用手机","22:30","7:00","停用"],"apiToolCount":27,"cliToolCount":0,"requiresConfirmation":false,"headings":["全局注意事项","接口列表","1. setScreenUseTimeManageSwitch - 设置屏幕使用时间管理开关","接口描述","参数 Schema","参数详细说明","返回值说明","使用示例","2. getScreenUseTimeManageSwitch - 查询屏幕使用时间管理开关状态","3. addScreenUseSuspensionPeriod - 添加停用时间段 (目前不可用)","4. getScreenUseSuspensionPeriod - 查询停用时间段","5. deleteAwayTime - 删除停用时间段"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["addScreenUseSuspensionPeriod"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-screen-time-management-downtime","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-screen-time-management-downtime\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"addScreenUseSuspensionPeriod","tool":"addScreenUseSuspensionPeriod","args":{"arguments":{"start_time":"22:30","end_time":"07:00","repeat":"daily","enabled":true}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_48eb8c4156fb498cb71381ba"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-screen-time-management-downtime` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-screen-time-management-downtime\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
