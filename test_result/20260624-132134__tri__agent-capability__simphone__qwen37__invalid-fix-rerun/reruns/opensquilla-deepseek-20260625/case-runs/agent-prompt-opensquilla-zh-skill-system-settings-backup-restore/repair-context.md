# Repair Context: agent-prompt-opensquilla-zh-skill-system-settings-backup-restore

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-system-settings-backup-restore
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `13.552`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-system-settings-backup-restore --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-system-settings-backup-restore\command.txt`
- Stdout: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-system-settings-backup-restore\stdout.log`
- Stderr: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-system-settings-backup-restore\stderr.log`
- Artifact summary: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-system-settings-backup-restore\artifacts-summary.json`
- Repair context: `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-system-settings-backup-restore\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `engineering_efficiency` | 0.763429 | Composite execution efficiency from latency, planning overhead, tokens=23142.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.69651 | Latency graded continuously: total_latency_ms=13293, excellent<=4500, acceptable<=18000, zero_at=45000, score=0.739; first_frame_ms=13293, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.654; average=0.697. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
  "suite": "agent-capability",
  "dimension": "task_success",
  "domain": "system_settings",
  "task_complexity": "simple",
  "language": "zh",
  "benchmark_layer": "L2",
  "oracle_type": "tool_result_or_semantic",
  "prompt_id": "zh-skill-system-settings-backup-restore",
  "capability": "shared_prompt_benchmark",
  "weight": 1.0
}
```

## Stderr Tail

```text

```

## Stdout Tail

```text
eters.properties.schedule.description', 'chars': 496}] top_level_chars=101\n2026-06-25 15:16:37 [info     ] sync_manager.stopped\n2026-06-25 15:16:37 [info     ] sync_manager.stopped\n{\"status\": \"ok\", \"agent_id\": \"main\", \"session_key\": \"agent:eval:zh-skill-system-settings-backup-restore:1782371785030\", \"text\": \"好的，我先打开手机的备份与恢复页面备份与恢复页面已成功打开 ✅\\n\\n在恢复数据前，请您注意以下几点重要事项：\\n\\n---\\n\\n### ⚠️ 恢复数据前的注意事项\\n\\n| 注意事项 | 说明 |\\n|---------|------|\\n| **🔐 备份当前数据** | 恢复操作会覆盖设备上的现有数据，建议先进行一次完整备份，以防数据丢失。 |\\n| **📱 电量充足** | 确保手机电量在 **50%以上**，恢复过程较长，中途断电可能导致数据损坏。 |\\n| **📶 网络稳定** | 如果从云端恢复数据，建议使用稳定的 Wi-Fi 网络，避免流量消耗过大。 |\\n| **🔑 账号密码** | 确认您记得云备份所用的华为账号和密码，部分应用的数据恢复可能需要重新登录。 |\\n| **💾 存储空间** | 确保手机有足够的存储空间来容纳将要恢复的数据。 |\\n| **🔄 版本兼容性** | 确认备份数据来源于同系统版本或兼容版本，跨大版本恢复可能出现兼容问题。 |\\n| **⏳ 耐心等待** | 恢复过程中请勿操作手机或强制关机，等待恢复完成提示。 |\\n\\n---\\n\\n如果您准备好开始恢复，请告诉我具体的恢复方式（例如从**云端备份**恢复还是从**本地存储**恢复），我可以进一步引导您操作。\", \"usage\": {\"input_tokens\": 22469, \"output_tokens\": 673, \"total_tokens\": 23142, \"reasoning_tokens\": 323, \"cached_tokens\": 11008, \"cost_usd\": 0.0033341000000000004, \"billed_cost\": 0.0, \"model\": \"deepseek-v4-flash\", \"request_count\": 2}, \"errors\": [], \"workspace\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-system-settings-backup-restore__deepseek-rerun-20260625\\\\workspace\", \"workspace_strict\": true, \"workspace_lockdown\": false, \"scratch_dir\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-system-settings-backup-restore__deepseek-rerun-20260625\\\\scratch\", \"routing\": {\"routed_tier\": \"c0\", \"routing_source\": \"v4_unavailable\", \"routing_confidence\": 0.0, \"baseline_model\": \"deepseek-v4-flash\", \"routed_model\": \"deepseek-v4-flash\"}, \"thinking\": null, \"transcript_path\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-system-settings-backup-restore__deepseek-rerun-20260625\\\\transcript.jsonl\", \"usage_path\": \"D:\\\\code\\\\edd-project\\\\taichu-langfuse-eval\\\\.runs\\\\opensquilla-eval-home\\\\zh-skill-system-settings-backup-restore__deepseek-rerun-20260625\\\\usage.json\", \"artifacts\": []}\nsandbox.disabled_insecure_mode: sandbox=false; host isolation is OFF\n[LightGBM] [Fatal] Unknown model format or submodel type in model file D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference\\lgbm_main.bin\nOp","raw_output_chars":12523,"usage":{"input_tokens":22469,"output_tokens":673,"total_tokens":23142,"reasoning_tokens":323,"cached_tokens":11008,"cost_usd":0.0033341000000000004,"billed_cost":0.0,"model":"deepseek-v4-flash","request_count":2},"opensquilla_meta":{},"opensquilla_tool_calls":[{"name":"enterSettingPage","tool":"enterSettingPage","args":{"arguments":{"page":"备份与恢复","action":"open"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_a226c4975b9946ae89f0fdc3"}],"opensquilla_tool_trace_source":"transcript_jsonl","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-system-settings-backup-restore__deepseek-rerun-20260625\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-system-settings-backup-restore__deepseek-rerun-20260625\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-system-settings-backup-restore__deepseek-rerun-20260625\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/deepseek-v4-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"system-settings","description":"系统设置兜底技能。覆盖开关控制、选项设置、进度条调节、页面跳转、语言地区、通知管理、骚扰拦截、HiCar车机、备份恢复、数据克隆等系统设置操作。本 Skill 是所有设置类技能中的兜底技能，仅在其他专用 Skill 无法满足时使用。Use when 用户要操作的设置项没有更匹配的专用 Skill 覆盖时使用，如护眼模式、色温、刷新率、通知管理、骚扰拦截、语言地区、HiCar车机等。Triggers on: 设置, 打开XX设置, 关闭XX设置, 调高XX, 调低XX, 查看XX设置, 护眼模式, 色温, 刷新率, 通知管理, 骚扰拦截, 语言, 地区, 车机, 备份, 恢复, 克隆。Do NO","skillType":"personal","runsOn":["phone"],"triggers":["备份","恢复","注意","backup","restore","attention","system","settings"],"apiToolCount":54,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","核心概念","bundleName vs appBundleName","意图执行结果解读","工具调用说明","工具清单","一、通用设置框架 - 开关类（3 tools）","1. [API] getSettingSwitch — 获取设置开关状态","2. [API] setSettingSwitch — 设置开关项","3. [API] checkSettingItem — 检查是否支持该设置项","二、通用设置框架 - 进度条类（2 tools）","4. [API] getSettingSeekBar — 获取进度条状态"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["enterSettingPage"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-system-settings-backup-restore","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-system-settings-backup-restore\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[{"name":"enterSettingPage","tool":"enterSettingPage","args":{"arguments":{"page":"备份与恢复","action":"open"}},"args_valid":true,"args_match":1.0,"success":true,"trace_source":"opensquilla_transcript_jsonl","tool_call_id":"call_a226c4975b9946ae89f0fdc3"}],"adapter_tool_call_status":"called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-system-settings-backup-restore` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: engineering_efficiency, latency.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\test_result\20260624-132134__tri__agent-capability__simphone__qwen37__invalid-fix-rerun\reruns\opensquilla-deepseek-20260625\case-runs\agent-prompt-opensquilla-zh-skill-system-settings-backup-restore\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
