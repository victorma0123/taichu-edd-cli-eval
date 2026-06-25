# Agent 评测一键脚本说明

`D:\code\ops` 目录下提供 4 个一键运行脚本，用于运行 TaiChu / Hermes / OpenClaw / OpenSquilla 的 agent capability 评测。

## 脚本入口

| 场景 | Windows 双击脚本 | Linux / WSL 脚本 |
| --- | --- | --- |
| 全量四框架评测 | `D:\code\ops\run_agent_eval_all_windows.cmd` | `/mnt/d/code/ops/run_agent_eval_all_linux.sh` |
| 仅 TaiChu 评测 | `D:\code\ops\run_agent_eval_taichu_windows.cmd` | `/mnt/d/code/ops/run_agent_eval_taichu_linux.sh` |

Linux 脚本按 WSL 场景设计，会调用 Windows 侧的 `powershell.exe` 和 `D:\code\edd-project` 下的评测工程。

## 默认配置

当前一键脚本默认使用：

| 配置项 | 默认值 |
| --- | --- |
| 评测工程 | `D:\code\edd-project\taichu-langfuse-eval` |
| 输出目录 | `D:\code\test_result\<run_id>` |
| 设备画像 | `simulated_phone` |
| 评分配置 | `configs\agent-scoring.default.json` |
| LLM Judge 配置 | `configs\taichu.local.json` |
| LLM Judge 超时 | `15` 秒 |
| 全量评测对象 | `all` |
| TaiChu 单测对象 | `taichu` |

输出目录命名格式：

```text
yyyyMMdd-HHmmss__quad__agent-capability__simphone__qwen37__full
yyyyMMdd-HHmmss__taichu__agent-capability__simphone__qwen37__full
```

## 常用可调参数

这些参数来自底层 runner：

```text
D:\code\edd-project\taichu-langfuse-eval\scripts\run-agent-capability-score.ps1
```

| 参数 | 可选值 / 示例 | 说明 |
| --- | --- | --- |
| `-Subject` | `all`, `taichu`, `openclaw`, `hermes`, `opensquilla` | 指定评测哪个框架 |
| `-CaseId` | `agent-prompt-taichu-...` | 只跑指定 case，可传多个 |
| `-PromptId` | `zh-multi-agent-release-checklist` | 只跑指定 prompt，可传多个 |
| `-TaiChuDeviceProfile` | `cloud`, `simulated_phone`, `real_device` | TaiChu 设备画像 |
| `-ScoringConfig` | `.\configs\agent-scoring.default.json` | 评分规则配置 |
| `-LlmJudge` | switch | 开启 LLM as Judge |
| `-LlmJudgeConfig` | `.\configs\taichu.local.json` | LLM Judge 模型和密钥配置 |
| `-LlmJudgeTimeoutSeconds` | `15`, `30` | 单次 LLM Judge 超时时间 |
| `-LlmJudgeSubject` | `taichu`, `openclaw` | 只对指定框架启用 LLM Judge，可传多个 |
| `-LlmJudgeLimit` | `10` | 限制 LLM Judge 数量，调试用 |
| `-MaxScenariosPerSkill` | `1`, `2` | 每个 skill 最多生成多少场景 |
| `-Results` | `...\eval-results.jsonl` | 原始运行结果输出文件 |
| `-Report` | `...\agent-capability-report.md` | Markdown 报告输出文件 |
| `-ScoreCsv` | `...\langfuse-scores.csv` | 评分 CSV 输出文件 |
| `-SkipGenerate` | switch | 跳过用例生成，复用已有数据 |
| `-DryRun` | switch | 只检查流程，不实际执行 |
| `-FailOnCaseFailure` | switch | 有 case 失败时让进程失败 |
| `-NoReport` | switch | 不生成 Markdown 报告 |
| `-NoScoreCsv` | switch | 不生成评分 CSV |
| `-NoLangfuseChart` | switch | 不生成 HTML 图表报告 |

## 常用改法

### 1. 只跑 TaiChu

直接双击：

```text
D:\code\ops\run_agent_eval_taichu_windows.cmd
```

或在 WSL 中执行：

```bash
bash /mnt/d/code/ops/run_agent_eval_taichu_linux.sh
```

### 2. 跑全量四框架

直接双击：

```text
D:\code\ops\run_agent_eval_all_windows.cmd
```

或在 WSL 中执行：

```bash
bash /mnt/d/code/ops/run_agent_eval_all_linux.sh
```

### 3. 只跑某一个 case

一键脚本默认不暴露 `-CaseId`。如果临时调试单 case，建议直接执行底层命令：

```powershell
cd D:\code\edd-project\taichu-langfuse-eval
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\run-agent-capability-score.ps1 `
  -Subject taichu `
  -CaseId agent-prompt-taichu-zh-skill-app-management-create-clone `
  -TaiChuDeviceProfile simulated_phone `
  -ScoringConfig .\configs\agent-scoring.default.json `
  -LlmJudge `
  -LlmJudgeConfig .\configs\taichu.local.json `
  -LlmJudgeTimeoutSeconds 15
```

### 4. 只跑某个框架

把 `-Subject` 改成目标框架即可：

```powershell
-Subject hermes
-Subject openclaw
-Subject opensquilla
-Subject taichu
```

### 5. 切换真实手机模式

如果后续接入真实手机，把脚本中的两处 `simulated_phone` 改成 `real_device`：

```cmd
set "TAICHU_EVAL_DEVICE_PROFILE=real_device"
...
-TaiChuDeviceProfile real_device
```

对应 Linux / WSL 脚本中改：

```bash
\$env:TAICHU_EVAL_DEVICE_PROFILE = 'real_device'
...
-TaiChuDeviceProfile real_device
```

## 环境变量

一键脚本会自动设置：

| 环境变量 | 说明 |
| --- | --- |
| `TAICHU_EVAL_DEVICE_PROFILE` | TaiChu 设备画像，默认 `simulated_phone` |
| `EVAL_OUTPUT_DIR` | 原始输出目录 |
| `EVAL_RUN_ROOT` | 每个 case 的运行过程目录 |

底层 runner 还会读取这些可选环境变量：

| 环境变量 | 说明 |
| --- | --- |
| `TAICHU_SERVICE_TOKEN` | TaiChu service token |
| `TAICHU_A_SYSTEM_TOKEN` | A-System token |
| `TAICHU_WEB_USERNAME` | TaiChu Web 用户名 |
| `TAICHU_WEB_PASSWORD` | TaiChu Web 密码 |
| `TAICHU_WEB_OAUTH_BASE` | TaiChu OAuth 地址 |
| `TAICHU_WEB_GATEWAY_BASE` | TaiChu Gateway 地址 |
| `TAICHU_CONFIG` | 默认 LLM Judge 配置路径 |

## 输出文件

每次运行会在 `D:\code\test_result\<run_id>` 下生成：

| 路径 | 内容 |
| --- | --- |
| `outputs\eval-results.jsonl` | 原始 case 执行结果 |
| `case-runs\` | 每条 case 的运行中间产物 |
| `merged\agent-capability-report.md` | Markdown 报告 |
| `merged\langfuse-scores.csv` | 评分 CSV |
| `merged\langfuse-scores.report.html` | HTML 可视化报告 |

## 注意事项

1. Windows 脚本可以直接双击运行，结束后会 `pause`，方便查看输出目录和退出码。
2. Linux 脚本需要在 WSL 中运行，并要求存在 `wslpath` 和 `powershell.exe`。
3. 默认开启 LLM Judge。如果只想快速检查流程，可以直接调用底层 runner 加 `-DryRun`。
4. 如果只修改报告模板、不重新跑模型，可以复用已有 `langfuse-scores.csv` 重新生成 HTML 报告。
5. TaiChu 评测默认使用 `simulated_phone`，避免没有真实手机时把端云发现链路误判成模型能力问题。
