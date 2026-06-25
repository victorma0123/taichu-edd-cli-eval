# TaiChu Langfuse Eval

这个项目用于在本机部署 Langfuse，并把 `D:\code_submit\TaiChu` 的评测运行结果记录为 Langfuse traces 和 scores。

## 目录结构

- `scripts/`：本地 Langfuse 启停脚本。
- `datasets/`：评测用例，JSONL 格式。
- `configs/`：TaiChu 和评测配置样例。
- `src/taichu_langfuse_eval/`：评测执行器、评分器、Langfuse 上报适配层。
- `outputs/`：本地评测结果备份。

## 1. 准备环境

前置依赖：

- Docker Desktop
- Git
- Python 3.10+
- Rust/Cargo，用于运行 TaiChu CLI 类用例

创建虚拟环境并安装依赖：

```powershell
cd D:\code\taichu-langfuse-eval
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

## 2. 启动本地 Langfuse

本项目默认使用官方 `langfuse/langfuse` 仓库作为部署来源，不把上游源码混进评测代码。

```powershell
.\scripts\bootstrap-langfuse.ps1
.\scripts\start-langfuse.ps1
```

启动后打开：

```text
http://localhost:3030
```

在 Langfuse UI 中创建 project，然后把 public key 和 secret key 填入 `.env`：

```dotenv
LANGFUSE_HOST=http://localhost:3030
LANGFUSE_PUBLIC_KEY=pk-lf-...
LANGFUSE_SECRET_KEY=sk-lf-...
```

## 3. 配置 TaiChu

复制 TaiChu 配置样例，并填入你的 OpenAI-compatible 模型配置：

```powershell
Copy-Item configs\taichu.example.json configs\taichu.local.json
```

默认评测配置会读取：

```dotenv
TAICHU_REPO=D:\code_submit\TaiChu
TAICHU_CONFIG=D:\code\taichu-langfuse-eval\configs\taichu.local.json
```

## 4. 运行评测

### TaiChu / OpenClaw 对比评测

当前对比评测分三层：

| Suite | 目的 | 是否依赖真实运行环境 | 和手机侧任务通过率的关系 |
|---|---|---|---|
| `deep-quality` | 代码库深度质量基准：文档、测试、能力目录、安全边界、运行清单 | 否 | 判断项目是否具备支撑复杂任务的工程基础 |
| `runtime-live` | 运行时健康基准：CLI、service、launcher、设备环境 | 是 | 手机任务的前置门槛；runtime 不通时，手机任务失败更可能是环境/服务问题 |
| `mobile-task` | 手机侧 prompt 任务通过率：设置、文件、日历、相册、跨 App、设备控制等 | 是 | 核心功能质量指标，衡量真实手机任务是否完成 |

运行深度质量基准：

```powershell
$env:PYTHONPATH='src'
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.cli run --dataset datasets\deep_quality_taichu_openclaw_cases.jsonl --dry-run
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.deep_report --results outputs\eval-results.jsonl --output outputs\deep-quality-report.md --dataset datasets\deep_quality_taichu_openclaw_cases.jsonl --suite deep-quality
```

运行 runtime-live 基准：

```powershell
$env:PYTHONPATH='src'
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.cli run --dataset datasets\runtime_live_taichu_openclaw_cases.jsonl --dry-run
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.deep_report --results outputs\eval-results.jsonl --output outputs\runtime-live-report.md --dataset datasets\runtime_live_taichu_openclaw_cases.jsonl --suite runtime-live
```

运行手机侧 prompt 任务：

```powershell
$env:PYTHONPATH='src'
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.cli run --dataset datasets\taichu_service_prompt_cases.jsonl --dry-run
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.deep_report --results outputs\eval-results.jsonl --output outputs\mobile-task-report.md --dataset datasets\taichu_service_prompt_cases.jsonl --suite mobile-task
```

写入 Langfuse 时去掉 `--dry-run`。在 Langfuse UI 中按 tag 过滤：

- `suite:deep-quality`
- `suite:runtime-live`
- `suite:mobile-task`
- `subject:taichu`
- `subject:openclaw`
- `subject:hermes`

Repo paths are configurable through `.env`:

```dotenv
TAICHU_REPO=D:\code_submit\TaiChu
OPENCLAW_REPO=D:\code\openclaw
HERMES_REPO=D:\code\hermes-agent
```

Additional repositories can be exposed without code changes by setting
`EVAL_REPO_<SUBJECT>=<path>` and using `{subject_repo}` in dataset commands.
For example, `EVAL_REPO_FOO=D:\code\foo-agent` enables `{foo_repo}`.

按 L0-L6 分层运行当前已经完善的能力矩阵：

```powershell
.\scripts\run-taichu-layered-eval.ps1 -Layer L1,L4,L5,L6 -DryRun
```

默认不要求 Langfuse 已启动，适合先做源码/入口静态自检。需要把结果正式写入 Langfuse 时，先启动 Langfuse 并加 `-RequireLangfuse`：

```powershell
.\scripts\run-taichu-layered-eval.ps1 -Layer L0,L1,L2 -RequireLangfuse
```

当前分层 dataset：

| 层级 | 文件 | 说明 |
|---|---|---|
| L0 | `datasets\L0_eval_platform_cases.jsonl` | Langfuse、评测器、配置自检 |
| L1 | `datasets\L1_source_entry_cases.jsonl` | TaiChu 源码结构、文档、CLI/service/smoke 入口 |
| L2 | `datasets\L2_cli_sdk_cases.jsonl` | Cargo、SDK 文档、CLI list；重编译型 SDK check 默认 disabled |
| L3 | `datasets\L3_taichu_service_cases.jsonl` | taichu-service 源码入口；live health/prompt 默认 disabled |
| L4 | `datasets\L4_system_test_debug_cases.jsonl` | system-test/debug 源码和 `/tests/*` 路由检查；live API 默认 disabled |
| L5 | `datasets\L5_cloud_collab_cases.jsonl` | cloud-collab/Cloud SDK 源码和文档；云 SDK 编译默认 disabled |
| L6 | `datasets\L6_harmony_device_cases.jsonl` | HarmonyOS/FFI/设备 smoke 入口；设备环境和真机 smoke 默认 disabled |
| L7 | `datasets\L7_taichu_native_testsets.jsonl` | TaiChu 原生测试集清单：端侧 smoke、云侧 smoke、最小/全集覆盖文档、jiuwen corpus |

先跑 CLI 列会话的最小用例：

```powershell
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.cli run --dataset datasets\command_cases.jsonl
```

仅本地调试，不上报 Langfuse：

```powershell
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.cli run --dataset datasets\command_cases.jsonl --dry-run
```

查看用例：

```powershell
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.cli list --dataset datasets\command_cases.jsonl
```

生成本地 Markdown 汇总报告：

```powershell
.\scripts\generate-taichu-eval-report.ps1
```

报告位置：

```text
D:\code\taichu-langfuse-eval\outputs\eval-report.md
```

每个 case 运行目录还会生成给 AI 修复用的上下文文件：

```text
D:\code\taichu-langfuse-eval\.runs\<case-id>\repair-context.md
D:\code\taichu-langfuse-eval\.runs\<case-id>\artifacts-summary.json
```

失败时优先把 `repair-context.md` 交给 AI，它包含复现命令、失败断言、日志路径、日志尾部、源码指针和初步归因。`artifacts-summary.json` 会汇总 system-test 的 timeline、history、interaction log 和 debug trace。

## 5. 用例格式

每行一个 JSON：

```json
{
  "id": "taichu-cli-list-sessions",
  "name": "taichu-cli list sessions",
  "enabled": true,
  "cwd": "{taichu_repo}",
  "command": "cargo run -p taichu-cli -- --config {taichu_config} --user-data-root {run_dir}\\user-data list",
  "timeout_seconds": 180,
  "expect": {
    "exit_code": 0,
    "stdout_contains": ["no sessions"],
    "stderr_not_contains": ["panicked"]
  },
  "metadata": {
    "component": "apps/taichu-cli"
  }
}
```

可用占位符：

- `{taichu_repo}`
- `{taichu_config}`
- `{run_dir}`
- `{project_root}`

## 6. JSON-RPC 用例

除命令型用例外，也支持 `kind: "jsonrpc"` 的 JSON-RPC 2.0 HTTP POST 用例：

```json
{
  "id": "jsonrpc-health",
  "name": "JSON-RPC health",
  "kind": "jsonrpc",
  "enabled": true,
  "jsonrpc": {
    "url": "http://127.0.0.1:8080/rpc",
    "method": "health.check",
    "params": {},
    "id": 1,
    "headers": {
      "Authorization": "Bearer replace-me"
    }
  },
  "timeout_seconds": 30,
  "expect": {
    "exit_code": 0,
    "jsonrpc_result_contains": {
      "status": "ok"
    }
  }
}
```

运行示例：

```powershell
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.cli run --dataset datasets\jsonrpc_cases.example.jsonl --include-disabled --dry-run
```

支持的 JSON-RPC 断言：

- `jsonrpc_result_equals`
- `jsonrpc_result_contains`
- `jsonrpc_error_code`

## 7. 停止 Langfuse

```powershell
.\scripts\stop-langfuse.ps1
```

## 当前边界

第一版评测器以命令执行为边界，适合接入 TaiChu CLI、现有 smoke 脚本、构建脚本或自定义 Python/PowerShell 包装脚本。Langfuse 负责保存 trace、stdout/stderr 摘要、退出码、耗时和规则评分。更细粒度的模型输入输出评测可以在后续接入 TaiChu interaction JSONL 后再扩展。

## 分层脚本补充

新增脚本：

- `scripts\run-taichu-layered-eval.ps1`：按 L0-L6 选择 dataset，并复用 `run-taichu-eval.ps1` 执行。
- `scripts\run-taichu-cargo.ps1`：用 TaiChu `Cargo.cloud.toml` 创建临时 workspace，执行指定 Cargo 参数。
- `scripts\check-taichu-service-health.ps1`：检查 `TAICHU_SERVICE_BASE_URL` 对应 health 端点。
- `scripts\check-taichu-system-test-source.ps1`：检查 system-test/debug 源码和 taichu-service `/tests/*` 路由标记。
- `scripts\check-taichu-cloud-collab-source.ps1`：检查 Cloud SDK、协同组件和云协同文档。
- `scripts\check-harmony-device-env.ps1`：检查 hdc、Flutter、OHOS SDK、ohpm/hvigorw、设备 smoke 入口和 FFI 源码。
- `scripts\generate-taichu-eval-report.ps1`：从本地 JSONL 结果生成 Markdown 报告，聚合失败 case 和 `repair-context.md` 路径。
- `scripts\run-taichu-system-test-live.ps1`：对接 taichu-service `/tests/*`，创建 case/run、轮询结果并下载 records。
- `scripts\build-taichu-testset-catalog.ps1`：从 TaiChu 仓库原生测试素材中生成测试集 catalog。

`run-taichu-eval.ps1` 新增 `-SkipLangfuseCheck`，用于不启动 Langfuse 时先跑本地自检。正式上报 Langfuse 时不要加这个参数。

## TaiChu 原生测试集

`L7_taichu_native_testsets.jsonl` 不再凭空造 case，而是从 TaiChu 仓库已有测试资产抽取：

- `clients\flutteragui\run_device_smoke_tests.sh`：端侧 default/full/grey/explicit smoke case。
- `ci\scripts\lib\dev-cloud-smoke.py`：云侧 smoke case。
- `docs\testing\cases\minimal-set-smoke-analysis.md`：最小集 Excel 到 smoke 的映射。
- `docs\testing\cases\full-set-smoke-gap-analysis.md`：全集 336 条用例的 smoke 覆盖和 gap。
- `plugins\context_engine\jiuwen\resources\corpus.json`：jiuwen intent corpus。

生成 catalog：

```powershell
$env:PYTHONPATH='src'
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.cli run --dataset datasets\L7_taichu_native_testsets.jsonl --case-id l7-taichu-native-testset-catalog --dry-run
```

输出位置：

```text
D:\code\taichu-langfuse-eval\.runs\l7-taichu-native-testset-catalog\taichu-testset-catalog.json
```

## Docker 网络排查

如果拉镜像时报 `registry-1.docker.io` EOF，通常是 Docker Desktop daemon 没走可用代理。可以在 Docker Desktop 的 Settings -> Resources -> Proxies 里配置本机代理，例如：

```text
HTTP proxy:  http://host.docker.internal:7890
HTTPS proxy: http://host.docker.internal:7890
```

保存并重启 Docker Desktop 后，先验证：

```powershell
docker pull hello-world
```

也可以在 `%USERPROFILE%\.docker\daemon.json` 中配置 registry mirrors，保存后重启 Docker Desktop：

```json
{
  "registry-mirrors": [
    "https://docker.1ms.run",
    "https://docker.m.daocloud.io"
  ]
}
```

## 8. 测试 taichu-service 的 prompt 用例

CLI 用例只覆盖 `taichu-cli`。如果要测试 `taichu-service` 的 HTTP 接入，先启动 TaiChu service：

```powershell
cd D:\code_submit\TaiChu
$env:TAICHU_CONFIG_DIR="services\rust\taichu-service\conf"
cargo run -p taichu-service
```

然后在另一个 PowerShell 中配置评测器连接信息：

```powershell
cd D:\code\taichu-langfuse-eval
$env:TAICHU_SERVICE_BASE_URL="http://127.0.0.1:3000/v1/agent"
$env:TAICHU_SERVICE_TOKEN="<taichu-service secret.yaml 里的 auth.a_system_token>"
$env:TAICHU_SERVICE_SENDER="DM"
$env:TAICHU_SERVICE_USER_ID="eval-user"
$env:TAICHU_SERVICE_DEVICE_ID="eval-device"
```

注意：如果要在 agent prompt 跑分里让 TaiChu 看到并调用 `FunctionExec`，`TAICHU_SERVICE_TOKEN` 必须是服务端
`conf/secret.yaml` 里的 `auth.a_system_token`，并且请求头要带 `X-Sender: DM`。普通 Web JWT 只能进入 web caller
路径，即使 prompt context 里有 `availableSkills`，也不会获得 A-system 的 `FunctionExec` 工具面。

运行“今天天气怎么样”示例：

```powershell
.\.venv\Scripts\python.exe -m taichu_langfuse_eval.cli run --dataset datasets\taichu_service_prompt_cases.jsonl --dry-run
```

这个用例会自动执行：

1. `GET /v1/agent/health`
2. `POST /v1/agent/agents`
3. `POST /v1/agent/agents/{agentId}/prompt`，body 为 `{"text":"今天天气怎么样"}`
4. 轮询 `GET /v1/agent/agents/{agentId}/history`，直到出现 assistant 消息或超时

结果会写入 `outputs\eval-results.jsonl`，单次运行的完整请求和 history 会写到 `.runs\taichu-service-weather-today\response.json`。
