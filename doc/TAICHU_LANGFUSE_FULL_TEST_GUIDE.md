# TaiChu Langfuse Full Test Guide

> 更新时间：2026-06-25
>
> 适用目录：`D:\code\edd-project\taichu-langfuse-eval`
>
> 推荐主入口：`D:\code\edd-project\taichu-auto-edd`

## 1. 文档定位

这份文档是“怎么跑”的操作手册，不是总设计文档。

它只回答 5 个问题：

- 现在应该从哪个目录、哪个脚本启动评测。
- 四个框架的标准评测链路是什么。
- 结果会输出到哪里。
- 哪些前置条件必须满足。
- 报告生成后还要做什么审计。

总设计、门禁原则、评分哲学以主文档为准：

[TAICHU_FULL_AUTO_EDD_SYSTEM_DESIGN.md](D:/code/doc/TAICHU_FULL_AUTO_EDD_SYSTEM_DESIGN.md)

## 2. 当前工程结构

当前评测相关目录如下：

```text
D:\code\
  doc\
    RUN_AGENT_EVAL_SCRIPTS_README.md
    TAICHU_FULL_AUTO_EDD_SYSTEM_DESIGN.md
    TAICHU_LANGFUSE_FULL_TEST_GUIDE.md
  ops\
    run_agent_eval_all_windows.cmd
    run_agent_eval_all_linux.sh
    run_agent_eval_taichu_windows.cmd
    run_agent_eval_taichu_linux.sh
  frames\
    TaiChu\
    openclaw\
    hermes-agent\
    opensquilla\
  edd-project\
    taichu-auto-edd\
    taichu-langfuse-eval\
    prompt-eval\
    ragas-rag-retrieval-eval\
    Convert-LangfuseScoresReport.ps1
  test_result\
```

其中：

- `taichu-auto-edd` 是主控工程，负责统一 run、统一目录、统一报告产物。
- `taichu-langfuse-eval` 是 agent capability 评测核心工程。
- `prompt-eval` 和 `ragas-rag-retrieval-eval` 是补充评测工程，不是日常四框架跑分主入口。

## 3. 当前标准评测对象

当前标准被评测框架共有 4 个：

- `taichu`
- `openclaw`
- `hermes`
- `opensquilla`

它们对应的仓库目录应固定放在：

```text
D:\code\frames\TaiChu
D:\code\frames\openclaw
D:\code\frames\hermes-agent
D:\code\frames\opensquilla
```

后续新增框架也应继续放在 `D:\code\frames` 下。

## 4. 推荐入口

根目录辅助入口统一放在：

```text
D:\code\ops
```

### 4.1 日常四框架统一跑分

这是当前推荐的标准入口：

```powershell
cd D:\code\edd-project\taichu-auto-edd
.\scripts\run-tri-framework-agent-capability.ps1 `
  -TaiChuDeviceProfile simulated_phone
```

说明：

- 这个入口会统一准备 TaiChu service。
- 会生成 shared prompts 和四框架 case matrix。
- 会分别跑 TaiChu、OpenClaw、Hermes、OpenSquilla。
- 会合并结果并生成统一 HTML / CSV / details / audit 产物。

### 4.2 仅跑 TaiChu live

当只想验证 TaiChu live 链路时，使用：

```powershell
cd D:\code\edd-project\taichu-auto-edd
.\scripts\run-langfuse-live-with-taichu-service.ps1 `
  -Subject taichu `
  -TaiChuDeviceProfile simulated_phone
```

### 4.3 直接使用底层评分工程

仅在你明确知道自己在做什么时，才直接进入底层工程：

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
```

对应底层入口包括：

- `scripts\run-agent-capability-score.ps1`
- `scripts\run-agent-prompt-benchmark.py`
- `scripts\generate-agent-capability-dataset.py`
- `scripts\generate-skill-agent-prompts.py`

正常日常跑分优先走 `taichu-auto-edd`，不要把底层脚本当成主入口长期手工拼装。

## 5. 环境准备

### 5.1 Python 依赖

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 5.2 Langfuse

如需本地 Langfuse：

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
.\scripts\bootstrap-langfuse.ps1
.\scripts\start-langfuse.ps1
```

默认地址：

```text
http://localhost:3030
```

### 5.3 TaiChu service 相关环境变量

至少应明确：

```dotenv
TAICHU_SERVICE_BASE_URL=http://127.0.0.1:3000/v1/agent
LANGFUSE_HOST=http://localhost:3030
LANGFUSE_PUBLIC_KEY=pk-lf-...
LANGFUSE_SECRET_KEY=sk-lf-...
```

如果直接跑底层脚本，还应确认 repo 映射：

```dotenv
TAICHU_REPO=D:\code\frames\TaiChu
OPENCLAW_REPO=D:\code\frames\openclaw
HERMES_REPO=D:\code\frames\hermes-agent
OPENSQUILLA_REPO=D:\code\frames\opensquilla
```

## 6. 评测前必须确认的事

正式跑分前，必须确认以下前置门禁：

- TaiChu service health 可访问。
- Python venv 可用。
- 四个框架仓库路径存在。
- device profile 明确。
- Langfuse 可用性已知。
- skill metadata 注入不会泄漏评分答案。

如果这些不满足，结果只能视为环境失败，不能直接解释为模型能力问题。

## 7. 四框架环境一致性标准

这是当前最关键的测试约束之一。

四框架评测必须共享：

- 同一份 `shared_agent_prompts.jsonl`
- 同源 skill metadata
- 同一个 `TaiChuDeviceProfile`
- 同类型 benchmark runtime 供给

当前默认推荐 profile：

```text
simulated_phone
```

### 7.1 skill 注入规则

TaiChu、OpenClaw、Hermes、OpenSquilla 都只能拿到 metadata-only skill 上下文。

允许注入的内容仅限：

- `skillName`
- `description`
- `skillType`
- `runsOn`
- `triggers`
- `headings`
- `apiToolCount`
- `cliToolCount`
- `requiresConfirmation`

明确禁止注入：

- `expected_tools`
- `forbidden_tools`
- 完整 `SKILL.md`
- 完整 tool definitions
- 任何评分答案

### 7.2 device profile 一致性

生成 dataset 时，四框架必须共享同一个 device profile。

当前已落地约束：

- `generate-agent-capability-dataset.py` 会给所有 subject 带同一个 `--taichu-device-profile`
- 默认使用 `simulated_phone`

如果某个框架没有带同 profile，这次对比结果应视为无效。

## 8. OpenSquilla 特别说明

OpenSquilla 已纳入统一评测链路，不再是外部临时实验框架。

当前评测特点：

- 作为 `subject=opensquilla` 进入统一 benchmark。
- 共享 `simulated_phone` 环境供给。
- 共享 metadata-only skill context。
- 支持 router tier 到不同模型档位的映射。
- token 使用会从 `opensquilla_meta.usage` 或等价 provider payload 中读取。

因此它的结果应直接进入 merged 报告，而不是另存一套旁路统计。

## 9. 输出目录与命名

所有标准结果都应写入：

```text
D:\code\test_result\<run-id>\
```

标准 `run-id`：

```text
yyyyMMdd-HHmmss__scope__suite__profile__model__mode
```

示例：

```text
20260625-132134__tri__agent-capability__simphone__qwen37__full
```

### 9.1 关键输出

每次四框架统一跑分后，至少应看到：

```text
D:\code\test_result\<run-id>\
  subjects\
    taichu\
    openclaw\
    hermes\
    opensquilla\
  merged\
    manifest.json
    outputs\eval-results.jsonl
    langfuse-scores.csv
    langfuse-scores.details.json
    langfuse-scores.capability-summary.csv
    langfuse-scores.report.html
    sample-validity-audit.json
    sample-validity-audit.md
```

## 10. 报告生成与重算

如果 merged 结果已经存在，只需要重算报告，可以直接使用：

[Convert-LangfuseScoresReport.ps1](D:/code/edd-project/Convert-LangfuseScoresReport.ps1)

示例：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File `
  D:\code\edd-project\Convert-LangfuseScoresReport.ps1 `
  -InputPath D:\code\test_result\<run-id>\merged\langfuse-scores.csv `
  -OutputDirectory D:\code\test_result\<run-id>\merged
```

注意：

- 这属于报告重算，不是重新调用四框架。
- 若只是重算报告，应在 manifest 或备注中明确是 audit 性质。

## 11. 样本有效性审计

每次 merged 报告生成后，必须运行样本有效性审计。

标准审计产物：

- `sample-validity-audit.json`
- `sample-validity-audit.md`

它至少要说明：

- 每个 subject 的 `total / valid / invalid`
- 无效样本率
- 可操作 harness 问题数量

如果出现大量：

- `runtime_error`
- `service_unavailable`
- `auth_failed`
- `timeout`

则必须先修评测链路或环境，再解读分数。

## 12. 常见运行模式

### 12.1 正式四框架评测

```powershell
cd D:\code\edd-project\taichu-auto-edd
.\scripts\run-tri-framework-agent-capability.ps1 -TaiChuDeviceProfile simulated_phone
```

### 12.2 仅跑指定 prompt

```powershell
cd D:\code\edd-project\taichu-auto-edd
.\scripts\run-tri-framework-agent-capability.ps1 `
  -TaiChuDeviceProfile simulated_phone `
  -PromptId zh-skill-app-management-query-clone-support
```

### 12.3 避免并行

```powershell
cd D:\code\edd-project\taichu-auto-edd
.\scripts\run-tri-framework-agent-capability.ps1 `
  -TaiChuDeviceProfile simulated_phone `
  -NoParallel
```

### 12.4 仅做本地调试

底层脚本可用 `-DryRun` 或本地 transport 调试，但这不等于正式可比跑分。

## 13. 什么时候不要继续解读分数

出现以下情况时，应先停下来修 harness，而不是继续讨论哪个框架更强：

- 四框架环境注入不一致
- device profile 不一致
- 大量无效样本
- TaiChu service readiness 未通过
- token / auth 异常
- 报告未生成 `details` 或 `sample-validity-audit`
- merged 结果来自不同 run 却被硬拼

## 14. 最小操作建议

如果你只是想稳定地跑一版当前标准结果，最小流程就是：

1. 确认 `D:\code\frames` 下四个框架目录都在。
2. 确认 `taichu-langfuse-eval` 的 Python venv 可用。
3. 确认 TaiChu service 能起来。
4. 执行：

```powershell
cd D:\code\edd-project\taichu-auto-edd
.\scripts\run-tri-framework-agent-capability.ps1 -TaiChuDeviceProfile simulated_phone
```

5. 看：

[langfuse-scores.report.html](D:/code/test_result)

实际查看时进入对应 `<run-id>\merged\langfuse-scores.report.html`。

## 15. 维护规则

后续更新这份文档时，遵守三条规则：

1. 只写当前仍然有效的入口、目录和流程。
2. 不把历史调试记录、一次性故障处理过程堆回主手册。
3. 一旦标准入口、框架集合、输出目录、审计要求变化，先更新本文档。
