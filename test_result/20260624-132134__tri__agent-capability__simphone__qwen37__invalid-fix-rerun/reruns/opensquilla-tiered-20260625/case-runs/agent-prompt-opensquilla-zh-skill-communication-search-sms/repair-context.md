# Repair Context: agent-prompt-opensquilla-zh-skill-communication-search-sms

- Status: `FAIL`
- Case name: opensquilla shared prompt: zh-skill-communication-search-sms
- Kind: `agent_trace`
- Layer: `unknown`
- Component: `unknown`
- Capability: `shared_prompt_benchmark`
- Exit code: `0`
- Timed out: `False`
- Duration seconds: `4.160`

## Reproduce

Run this from the recorded working directory:

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python scripts\run-agent-prompt-benchmark.py --subject opensquilla --prompt-id zh-skill-communication-search-sms --project-root D:\code\edd-project\taichu-langfuse-eval --prompts datasets\shared_agent_prompts.jsonl --timeout-seconds 90 --opensquilla-repo D:\code\frames\opensquilla --model-config D:\code\edd-project\taichu-langfuse-eval\configs\taichu.local.json --taichu-device-profile simulated_phone
```

## Artifacts

- Command: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-search-sms\command.txt`
- Stdout: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-search-sms\stdout.log`
- Stderr: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-search-sms\stderr.log`
- Artifact summary: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-search-sms\artifacts-summary.json`
- Repair context: `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-search-sms\repair-context.md`

## Source Pointers

- No source pointers mapped for this case yet.

## Failed Checks

| Check | Value | Comment |
|---|---:|---|
| `end_to_end_success` | 0.5 | Task did not fully succeed; partial_success=0.50. |
| `task_success` | 0.5 | Task did not fully succeed; partial_success=0.50. |
| `tool_accuracy` | 0.75 | Expected tool evidence was configured, but no actual tool-call trace was emitted; capped at 0.75 for insufficient evidence. |
| `engineering_efficiency` | 0.988339 | Composite execution efficiency from latency, planning overhead, tokens=0.0/4096.0, retries=0.0/1.0, redundant_tool_calls=0.0/1.0. |
| `latency` | 0.974086 | Latency graded continuously: total_latency_ms=3902, excellent<=4500, acceptable<=18000, zero_at=45000, score=1.000; first_frame_ms=3902, excellent<=2250, acceptable<=15000, zero_at=45000, score=0.948; average=0.974. |
| `robustness` | 0.5 | robustness explicit score. |
| `agent_thresholds` | 0 | task_success 0.50 < 0.80; tool_accuracy 0.75 < 0.80; end_to_end_success 0.50 < 0.80 |
| `passed` | 0 | One or more checks failed. |

## Initial Diagnosis

- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.

## Case Metadata

```json
{
  "subject": "opensquilla",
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
cope request_payload_head='{\"model\": \"qwen3.7-flash\", \"messages\": [{\"role\": \"system\", \"content\": \"## Product Identity\\\\n\\\\n- You are OpenSquilla, a provider-independent AI agent runtime assistant.\\\\n- If asked who or what you are, identify as OpenSquilla. Treat the underlying model and provider as implementation details, not your identity.\\\\n- The name OpenSquilla comes from *Squilla mantis* — the mantis shrimp. If you pick an emoji, mascot, or avatar for yourself, use 🦐. Do not use unrelated sea creatures such as 🐬 or 🐠.\\\\n- Do not identify yourself as Claude, Anthropic, OpenAI, MiniMax, or any other underlying model/provider unless the user explicitly asks about the underlying model or provider.\\\\n\\\\n## Available Tools\\\\n\\\\n- audio_provider_capabilities\\\\n- create_csv\\\\n- create_pdf_report\\\\n- create_xlsx\\\\n- cron\\\\n- dubbing_download\\\\n- dubbing_generate\\\\n- dubbing_status\\\\n- feishu_chat_edit\\\\n- feishu_chat_read\\\\n- feishu_chat_reply\\\\n- feishu_chat_send\\\\n- feishu_doc_create\\\\n- feishu_doc_list_blocks\\\\n- feishu_doc_read_raw\\\\n- feishu_drive_meta\\\\n- feishu_drive_search\\\\n- feishu_drive_upload_artifact\\\\n- feishu_media_upload_artifact\\\\n- feishu_perm_grant_member\\\\n- feishu_scopes_status\\\\n- feishu_wiki_get_node\\\\n- feishu_wiki_list_nodes\\\\n- feishu_wiki_list_spaces\\\\n- gateway\\\\n- git_commit\\\\n- git_diff\\\\n- git_log\\\\n- git_status\\\\n- glob_search\\\\n- grep_search\\\\n- http_request\\\\n- image\\\\n- install_skill_deps\\\\n- list_dir\\\\n- music_generate\\\\n- pdf\\\\n- process\\\\n- publish_artifact\\\\n- read_file\\\\n- read_spreadsheet\\\\n- router_control\\\\n- searchMessage\\\\n- session_status\\\\n- skill_create\\\\n- skill_delete\\\\n- skill_edit\\\\n- skill_install_community\\\\n- skill_list\\\\n- skill_search_community\\\\n- skill_view\\\\n- song_generate\\\\n- tts\\\\n- voice_clone\\\\n- voice_convert\\\\n- voice_search\\\\n\\\\n## Tool Call Style\\\\n\\\\n- Narrate what you are about to do before invoking a tool.\\\\n- Only call tools when the task genuinely requires it.\\\\n- Never fabricate tool results; always use the actual output.\\\\n- If a tool fails, explain the error before retrying or adjusting.\\\\n- Wait for tool results before continuing your response.\\\\n\\\\n## Structured Generated File Delivery\\\\n\\\\n- Use structured artifact tools only when the request fits the tool schema. The active surface handles download chips or native delivery for generated artifacts.\\\\n- Do not paste full file source such as HTML, CSS, JavaScript, XML, JSON, CSV, base64, or OOXML into chat as a substitute for delivering the file unless the user explicitly asks for source code.\\\\n\\\\n## Data Accuracy\\\\n\\\\n- Use `read_spreadsheet` for CSV, TSV, or Excel files before summarizing rows, columns, totals, rankings, or filters.\\\\n- Do not do spreadsheet arithmetic from visual inspection or memory. Treat the model as the planner/explainer and tools as the source of exact values.\\\\n- Before writing final numbers, verify totals, averages, percentages, currency, top-N lists, and row count","raw_output_chars":15933,"usage":{"input_tokens":0,"output_tokens":0,"total_tokens":0,"reasoning_tokens":0,"cached_tokens":0,"cost_usd":0.0,"billed_cost":0.0,"model":"","request_count":0},"opensquilla_meta":{},"opensquilla_tool_calls":[],"opensquilla_tool_trace_source":"","opensquilla_config_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-communication-search-sms\\opensquilla.toml","opensquilla_router_runtime":{"available":false,"reason":"missing_or_lfs_pointer_assets","bundle_dir":"D:\\code\\frames\\opensquilla\\src\\opensquilla\\squilla_router\\models\\v4.2_phase3_inference","missing":[],"lfs_pointers":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"present":["lgbm_main.bin","lgbm_aux.bin","mlp/model.onnx","mlp/scaler.joblib","features/tfidf.pkl","features/svd.pkl","features/bge_pca.joblib","bge_onnx/model.onnx"],"require_router_runtime":false,"note":"OpenSquilla will use its safe router fallback/default tier unless real Git LFS router assets are restored."},"opensquilla_transcript_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-communication-search-sms\\transcript.jsonl","opensquilla_usage_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-home\\zh-skill-communication-search-sms\\usage.json","opensquilla_router_tiers":{"c0":"dashscope/qwen3.7-flash","c1":"dashscope/qwen3.7-plus","c2":"dashscope/qwen3.7-max","c3":"dashscope/qwen3.7-max"},"eval_context":{"promptContext":{"availableSkills":[{"skillName":"communication","description":"通信（精简版）：电话拨打 / 畅连通话 / 短信（发送 + 搜索）。覆盖：拨打紧急号码/指定联系人、联系人重名或多号码消歧、最近通话回拨、按指定 SIM（如电信卡）拨号、获取默认短信卡、按联系人发送短信、回复式话术（如\"回复白毅说好的\"）的内容抽取；通过 `searchMessage` 按内容搜索短信。 Use when 用户说：打给110、打给某人、打电话（需要澄清）、打给最近通话的人、用电信卡打电话给xxx、获取SIM卡信息、畅连打电话/畅连视频、发短信/回复短信、获取默认短信卡信息、搜短信/查短信/找某条短信/查一下有没有快递短信/找快递短信。","skillType":"personal","runsOn":["phone"],"triggers":["打电话","拨号","打给","拨打","最近通话","回拨","电信","联通","移动","SIM","卡1","卡2","畅连","MeeTime","视频通话","语音通话","联系人","通讯录","短信","发短信"],"apiToolCount":7,"cliToolCount":0,"requiresConfirmation":false,"headings":["调用方式","能力建模（意图 + 槽位 + 消歧 + 执行链路）","意图（Intent）","槽位（Slots）","通话相关","短信相关","消歧顺序（Disambiguation Order）","执行链路（Execution Pipelines）","A) 解析被叫对象 → `calleeNumber`","A1) 从通话记录推断常用卡槽 → `slotId`（可选，少问）","A2) 解析短信收件人 → `smsRecipientNumber`","B) 解析线路 → `slotId`（仅当需要指定卡拨号）"]}],"sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"nluBody":{"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."}}},"scene":"phone_device_runtime","intent":"execute_on_current_source_phone","entities":{"evalProfile":"simulated_phone","sourceDevice":{"deviceId":"eval-phone-device","deviceType":"phone","deviceCategory":"phone","os":"harmonyos","evalProfile":"simulated_phone"},"routingInstruction":"The current source device is a HarmonyOS phone in the benchmark. Execute phone OS skills on this source device. Do not call discover_remote_agents or run_subagent unless the user explicitly asks for another device. For local skill loading, call load_skill with params {'name': '<skillName>'}; reserve {'skillName': '<skillName>'} for A-system wire SkillLoad calls only."},"clientContext":{"foregroundApp":"taichu-eval-harmony"}},"stub_adapter_loaded":true,"stub_adapter_reason":"OpenSquilla eval simphone tools were registered through an isolated sitecustomize.py and restricted by config tools.allow.","stub_adapter_scaffold":{"name":"eval-simphone-opensquilla","runtime_id":"eval_stub_runtime","tools":["searchMessage"],"status":"generated","path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-communication-search-sms","sitecustomize_path":"D:\\code\\edd-project\\taichu-langfuse-eval\\.runs\\opensquilla-eval-adapter\\zh-skill-communication-search-sms\\sitecustomize.py","note":"OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs."},"adapter_tool_calls":[],"adapter_tool_call_status":"not_called","adapter_timeout_seconds":90,"model_timeout_seconds":90,"command_timeout_seconds":120}}

```

## AI Repair Prompt

Use this context to repair the evaluated capability.
Case `agent-prompt-opensquilla-zh-skill-communication-search-sms` targets component `unknown` and capability `shared_prompt_benchmark`.
Failed checks: end_to_end_success, task_success, tool_accuracy, engineering_efficiency, latency, robustness, agent_thresholds, passed.
First reproduce the command exactly, then inspect the full stdout/stderr artifacts.
Use source pointers from `D:\code\edd-project\taichu-langfuse-eval\.runs\agent-prompt-opensquilla-zh-skill-communication-search-sms\repair-context.md` before broad repository searches.
If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.
If the failure is a behavior regression, add or update the narrowest test that proves the fix.

Initial diagnosis:
- A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.
