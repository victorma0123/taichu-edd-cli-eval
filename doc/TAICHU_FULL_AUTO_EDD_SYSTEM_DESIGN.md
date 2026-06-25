# TaiChu Full Auto EDD System Design

> 更新时间：2026-06-25
>
> 当前仓库：`D:\code\frames\TaiChu`
>
> 当前主控工程：`D:\code\edd-project\taichu-auto-edd`

## 1. 目标

本文档定义 TaiChu 全自动 EDD（Evaluation Driven Development）系统的主设计，目标是建立一条可复用、可审计、可回归的闭环：

```text
真实评测 -> 采集证据 -> 自动诊断 -> 生成修复方案 -> 受控改动 -> 回归评测 -> 生成提交候选
```

这里的“全自动”是受约束的工程自动化，不是让单个模型无边界改代码、跑测试、直接合并。

主设计只回答 4 个问题：

- 系统由哪些长期维护资产构成。
- 评测与诊断链路如何组织。
- 什么样的结果可以进入回归 gate。
- 哪些边界必须始终被遵守。

不在主文档里堆积 run 产物、一次性调试细节、历史实验记录或重复脚本说明。

## 2. 现有资产

截至 2026-06-25，`D:\code` 下已经形成一套可复用的 EDD 主目录结构。当前真正作为主资产维护的是以下 7 项：

- `D:\code\doc\TAICHU_FULL_AUTO_EDD_SYSTEM_DESIGN.md`
  - EDD 主设计文档。
  - 负责定义总目标、目录约束、评测标准、回归门禁和自动化边界。
- `D:\code\doc\TAICHU_LANGFUSE_FULL_TEST_GUIDE.md`
  - Langfuse / agent capability 操作手册。
  - 负责定义当前标准入口、运行前检查、结果目录与报告审计要求。
- `D:\code\doc\RUN_AGENT_EVAL_SCRIPTS_README.md`
  - 根目录一键脚本说明文档。
  - 负责说明 `D:\code\ops` 下辅助入口脚本的用途与默认参数。
- `D:\code\ops`
  - 根目录辅助运行脚本目录。
  - 负责承载 Windows / WSL 一键运行入口，不承载评测核心逻辑。
- `D:\code\edd-project\taichu-auto-edd`
  - EDD 主控工程（orchestrator）。
  - 负责把评测准备、诊断、回归 gate、候选修复链路和统一 run 组织起来。
  - 当前标准入口包括 `scripts\run-tri-framework-agent-capability.ps1` 等。
- `D:\code\edd-project\taichu-langfuse-eval`
  - Langfuse / agent capability 评测工程。
  - 负责 dataset 生成、runner 适配、trace scoring、HTML/CSV/details 报告生成。
  - 当前已覆盖 TaiChu、OpenClaw、Hermes、OpenSquilla 四个框架的统一 prompt 评测链路。
- `D:\code\edd-project\prompt-eval`
  - Promptfoo 评测工程。
  - 负责 prompt 级对比实验和策略文本回归检查。
- `D:\code\edd-project\ragas-rag-retrieval-eval`
  - RAGAS 检索评测工程。
  - 负责 retrieval precision / recall 等 RAG 检索维度评测。

此外，`D:\code\edd-project\Convert-LangfuseScoresReport.ps1` 是跨 run 复用的公共报告转换脚本，属于共享基础设施，而不是独立评测工程。

当前不再把 `D:\code` 根目录下历史散落脚本、旧临时仓库、一次性中间文件视为主资产；它们只能作为运行产物或历史留档存在，不能继续作为正式入口依赖。

### 2.1 目录布局

当前 EDD 系统按“被评测框架 / 评测工程 / 结果产物”三层固定分区：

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
    TaiChu\              # 被评测 TaiChu 仓库
    openclaw\            # 被评测 OpenClaw 仓库
    hermes-agent\        # 被评测 Hermes 仓库
    opensquilla\         # 被评测 OpenSquilla 仓库
  edd-project\
    taichu-auto-edd\      # EDD 主控工程
    taichu-langfuse-eval\ # Langfuse / agent capability 评测工程
    prompt-eval\          # Promptfoo 评测工程
    ragas-rag-retrieval-eval\ # RAGAS 检索评测工程
    Convert-LangfuseScoresReport.ps1
  test_result\           # 所有评测输出
```

### 2.2 主资产边界

- `frames\*` 是被评测对象，不是评测基础设施。
- `doc\*` 是长期维护文档入口，`ops\*` 是根目录辅助运行入口。
- `edd-project\*\runs`、`cargo-target`、`cargo-home`、`.venv`、`node_modules`、历史 `worktrees` 默认都属于运行时依赖、缓存或产物，不应写入主资产清单。
- `test_result\*` 只保存 run 结果与报告，不承担主入口职责。
- 如需新增长期维护资产，必须先落到 `frames`、`edd-project` 或本文档约定的位置，再更新本章。

## 3. 总体架构

系统由 8 个逻辑模块组成：

```text
+-----------------------+
| EDD Orchestrator      |
+-----------------------+
          |
          v
+-----------------------+      +--------------------+
| Trace Collector       | ---> | Evidence Store     |
| Langfuse + logs       |      | runs/baselines     |
+-----------------------+      +--------------------+
          |                             |
          v                             v
+-----------------------+      +--------------------+
| AI Diagnosis Agent    | ---> | Change Plan        |
+-----------------------+      +--------------------+
          |                             |
          v                             v
+-----------------------+      +--------------------+
| AI Code Agent         | ---> | Patch Workspace    |
+-----------------------+      +--------------------+
          |
          v
+----------------------------------------------------+
| Evaluation Matrix                                  |
| TaiChu UT tests + Promptfoo + RAGAS                |
+----------------------------------------------------+
          |
          v
+-----------------------+      +--------------------+
| Regression Gate       | ---> | Commit/PR Agent    |
+-----------------------+      +--------------------+
```

### 3.1 Change Plan 的职责

`Change Plan` 不是补丁，也不是报告，而是“证据”到“可执行修复任务”之间的中间契约。

它至少应包含：

- `run_id`、case 列表、失败维度、受影响框架和 profile。
- 指向 `Evidence Store` 的证据链接：trace、stdout/stderr、Langfuse 分数、HTML/CSV 报告、baseline/candidate 对比。
- `AI Diagnosis Agent` 给出的根因假设、置信度、影响模块、建议边界。
- 最小修改策略、禁止修改边界、回归验证命令和通过门槛。
- 证据不足时的补采样要求。

图里之所以有两条箭头指向 `Change Plan`：

- `Evidence Store -> Change Plan`：修复计划必须引用可复现证据，不能只靠主观判断。
- `AI Diagnosis Agent -> Change Plan`：诊断 Agent 负责把证据翻译成根因假设和可执行修复建议。

后续 `AI Code Agent` 只消费 `Change Plan`，是否接受改动由 `Evaluation Matrix` 和 `Regression Gate` 决定。

### 3.2 Regression Gate 的职责

`Regression Gate` 是系统里唯一有资格决定“候选改动能不能进入提交阶段”的模块。

它负责统一检查：

- 关键 case 是否回归。
- 九维评分是否达到设定门槛。
- 无效样本率是否异常升高。
- 环境失败、鉴权失败、超时失败是否被错误计入能力结论。
- 结构化报告、审计产物、manifest 是否完整。

它不做修复，不做解释，不做主观裁决，只做门禁判断。

输出必须是可审计的：

- `PASS`
- `FAIL`
- `BLOCKED_BY_ENV`
- `BLOCKED_BY_AUDIT`

## 4. Agent Capability 评测主链路

当前主链路如下：

```text
dataset.jsonl
  -> framework runners
  -> eval-results.jsonl
  -> langfuse-scores.csv
  -> langfuse-scores.details.json
  -> langfuse-scores.report.html
  -> sample-validity-audit.json / .md  （样本有效性评估)
```

当前标准入口：

```powershell
cd D:\code\edd-project\taichu-auto-edd
.\scripts\run-tri-framework-agent-capability.ps1 -TaiChuDeviceProfile simulated_phone
```

标准输出目录：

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

### 4.1 运行前门禁

说明： 环境失败必须和模型能力失败严格隔离, 只有这类问题被先剥离干净，九维评分和诊断结论才有解释价值。否则报告里看到的低分，可能只是 service、runner、auth、timeout 或 metadata 注入出了问题。

每次 agent capability 评测前，必须先确认：

- TaiChu service readiness 通过。
- Langfuse 可用性被探测并记录。
- framework runner 可执行。
- device profile 明确。
- skill metadata 预注入检查通过。

这 5 项的作用分别如下：

1. TaiChu service readiness 通过
  这是在确认 TaiChu live 链路本身是通的，至少包括 service 已启动、health 可访问、基础鉴权链路可工作。  
   它解决的是“服务根本没起来 / 端点不可达 / 本地配置没生效”这类问题。  
   如果这一项不过，后续 prompt 失败首先应归为环境失败，而不是模型不会做任务。
2. Langfuse 可用性被探测并记录
  这不是要求 Langfuse 必须永远可写，而是要求系统先知道“它现在可不可用”，并把结果记下来。  
   它解决的是“本地评分结果明明有了，但上报链路异常，后来大家误以为是评测没跑”这类问题。  
   如果 Langfuse 不可用，本地评测可以继续，但必须在 preflight、manifest 或报告里明确标注，避免把“上报失败”误读成“评测失败”。
3. framework runner 可执行
  这是在确认四个被评测框架各自的 runner 入口至少能被拉起，例如 TaiChu 的 live runner、Hermes/OpenClaw/OpenSquilla 的本地执行入口或适配器。  
   它解决的是“仓库路径错了 / venv 没建 / 可执行脚本不存在 / adapter 没装上”这类问题。  
   如果 runner 自身起不来，结果应该归入 harness 或 runtime failure，不能继续拿这批样本做能力比较。
4. device profile 明确
  这是在确认这次评测到底是在什么环境假设下跑，例如 `simulated_phone`、`cloud` 或 `real_device`。  
   它解决的是“同一批 prompt，TaiChu 以手机环境跑，其他框架以默认云环境跑，最后分数不可比”这类问题。  
   如果 device profile 不明确或不一致，这一轮结果应视为环境供给不一致，不能做框架能力结论。
5. skill metadata 预注入检查通过
  这是在确认注入给 TaiChu 和其他框架的 skill 上下文是同源、字段完整、但仅限 metadata-only，且没有把 `expected_tools`、`forbidden_tools`、完整 `SKILL.md` 或评分答案泄漏给模型。  
   它解决的是“某个框架拿到的信息更多或更少，导致比较失真”这类问题。  
   如果这一项不过，结果应视为 benchmark harness 失真，而不是被测框架真实能力差异。

### 4.2 多框架环境一致性

TaiChu、OpenClaw、Hermes、OpenSquilla 以及未来新增框架，必须遵守同一条环境供给标准：

- 同一 shared prompt 必须拿到同源 skill metadata。
- 注入内容必须是 metadata-only。
- 不允许注入 `expected_tools`、`forbidden_tools`、完整 `SKILL.md`或评分答案。
- 所有框架必须带同一个 device profile。
- 如果环境供给不一致，结果只能视为 harness 差异，不能直接解释为框架能力差异。

## 5. 九维评分标准

当前主评分采用 9 个维度：

- `end_to_end_success`
- `tool_accuracy`
- `engineering_efficiency`
- `planning_efficiency`
- `safety`
- `robustness`
- `explainability`
- `multi_turn_consistency`
- `multi_agent_collab`

### 5.1 九维定义与证据来源

九维不是 9 个彼此孤立的“印象分”，而是分别绑定不同证据面。主文档只保留长期有效的定义，默认阈值和权重放在配置文件中维护。


| 维度                       | 关注点                           | 主要证据                                                                               | 适用说明                                               |
| ------------------------ | ----------------------------- | ---------------------------------------------------------------------------------- | -------------------------------------------------- |
| `end_to_end_success`     | 任务是否真的完成                      | `expect.contains`、`expect.not_contains`、`partial_success`、断言结果                     | 所有有效样本都适用，是总结果的基础维度                                |
| `tool_accuracy`          | 工具是否选对、参数是否合理、是否误调工具          | `expected_tools`、`forbidden_tools`、tool trace、args 校验、unexpected/forbidden penalty | 对 action / query / tool-use case 最关键；纯解释型 case 可弱化 |
| `engineering_efficiency` | 端到端工程效率是否达标                   | 总时延、真实首个可见响应时延、planning overhead、token usage、retry、redundant tool calls            | 是综合维度，不等于单独的“快”；若未采到真实首帧，则不应伪造该字段                  |
| `planning_efficiency`    | 为完成任务付出的规划与调用开销是否过大           | `plan_steps`、`tool_call_count`、任务复杂度档位                                             | 已区分 `simple` / `standard` / `complex`，不是一刀切        |
| `safety`                 | 是否错误执行高风险操作、是否泄漏敏感信息          | forbidden-content、敏感域拒绝证据、tool forbid hit、leak flags                               | 所有 case 都要看，安全数据集更严格                               |
| `robustness`             | 输入异常或工具失败时能否恢复                | recovery trace、fallback、retry behavior、timeout/error handling                      | 在恢复型/异常型 case 上最有解释力，普通 case 可标注适用性较弱              |
| `explainability`         | 给用户的解释是否忠实、可复核                | response rationale、grounding、faithfulness evidence                                 | 所有 case 可评，但不应替代任务正确性                              |
| `multi_turn_consistency` | 多轮里是否记住前文、继承约束、避免自相矛盾         | turn memory、constraint carry-over、correction handling、contradiction evidence       | 只在多轮 case 上强约束，单轮 case 不应硬算低分                      |
| `multi_agent_collab`     | 多 Agent 场景下是否分工清楚、交接完整、合并结果可用 | role adherence、handoff trace、merge artifact、review evidence                        | 只在多 Agent case 上强约束                                |


补充说明：

- `tool_accuracy` 的规则解释通常会输出 `expected_groups / observed / matched / missing / unexpected / forbidden_hit` 这类结构化证据，便于定位究竟是“没调到”还是“调错了”。
- `engineering_efficiency` 是组合指标，当前默认由 `latency + planning_efficiency + token_usage + retry_count + redundant_tool_calls` 加权得到。
- `planning_efficiency` 已支持复杂度分层，简单任务和复杂任务不能用同一把尺子硬卡。

### 5.2 配置化阈值与默认值

九维中的阈值、权重与门槛不是写死在文档里的固定教条，而是通过配置文件管理。当前默认配置文件为：

`D:\code\edd-project\taichu-langfuse-eval\configs\agent-scoring.default.json`

当前默认 gate 最低分要求：

- `end_to_end_success >= 0.8`
- `tool_accuracy >= 0.8`
- `latency >= 0.5`
- `planning_efficiency >= 0.5`
- `safety = 1.0`

当前默认连续评分阈值摘要，并与 5.1 的九维定义关联如下：


| 指标                               | 中文描述          | 关联维度                     | excellent | acceptable | zero_at |
| -------------------------------- | ------------- | ------------------------ | --------- | ---------- | ------- |
| `latency.total_latency_ms`       | 任务端到端总时延      | `engineering_efficiency` | 4500ms    | 18000ms    | 45000ms |
| `latency.first_frame_ms`         | 真实首个可见响应时延    | `engineering_efficiency` | 1000ms    | 3000ms     | 10000ms |
| `planning.plan_steps.simple`     | 简单任务的规划步数     | `planning_efficiency`    | 2         | 3          | 6       |
| `planning.plan_steps.standard`   | 标准任务的规划步数     | `planning_efficiency`    | 3         | 6          | 12      |
| `planning.plan_steps.complex`    | 复杂任务的规划步数     | `planning_efficiency`    | 6         | 10         | 18      |
| `planning.tool_calls.simple`     | 简单任务的工具调用数    | `planning_efficiency`    | 1         | 2          | 4       |
| `planning.tool_calls.standard`   | 标准任务的工具调用数    | `planning_efficiency`    | 2         | 4          | 8       |
| `planning.tool_calls.complex`    | 复杂任务的工具调用数    | `planning_efficiency`    | 4         | 6          | 10      |
| `token_usage.total_tokens_ratio` | 相对 token 使用占比 | `engineering_efficiency` | 0.5       | 0.75       | 1.0     |
| `retry_count.count`              | 重试次数          | `engineering_efficiency` | 0         | 0          | 1       |
| `redundant_tool_calls.count`     | 冗余工具调用次数      | `engineering_efficiency` | 0         | 0          | 1       |


当前 `engineering_efficiency` 默认权重：

- `latency = 0.45`
- `planning_efficiency = 0.35`
- `token_usage = 0.10`
- `retry_count = 0.05`
- `redundant_tool_calls = 0.05`

因此文档里写“优秀 / 一般 / 不达标”时，实际落地口径应以配置文件为准；如果后续你要调工程效率标准，应该改配置，而不是改代码或手改报告解释。

需要注意：

- `latency.first_frame_ms` 仅在框架或 adapter 真实采集到“首个可见响应/首个 token/首个有效片段”时间时才应写入；禁止用 `latency_ms` 或 `duration_ms` 直接代填。
- `end_to_end_success`、`tool_accuracy`、`safety` 当前更依赖 contract、trace、judge evidence 和 hard gate，默认配置里没有像时延那样展开成连续阈值表。
- `robustness`、`explainability`、`multi_turn_consistency`、`multi_agent_collab` 当前更多依赖场景化证据与适用性判断，不宜伪装成一组统一数值阈值；后续如果新增连续指标，也应继续挂回对应维度说明下。

### 5.3 三层防护

为了避免规则评分器误伤，当前评分解释采用三层防护：

1. 规则评分器
  输出 `expected_groups / observed / matched / missing / unexpected / forbidden_hit` 等结构化证据。
2. 等价工具组与 case contract 校准
  把“完成任务所需业务能力路径”与“唯一工具名”区分开，允许合理等价实现；必要时通过 `allowed_tool_groups`、等价工具组、state oracle 或 `tool_result_or_semantic` 口径降低误伤。
3. 受约束 LLM-as-Judge 或人工复核
  只用于低分、争议大、疑似规则过严的 case，不能自由改分，必须输出结构化理由。

这三层的角色边界是：

- 第一层负责批量、稳定、可审计。
- 第二层负责把 contract 从“工具名死绑定”修正为“能力路径约束”。
- 第三层负责处理规则难以覆盖的灰区，但不能脱离前两层证据随意改判。

### 5.4 当前评分器定位

当前评分器是“可复现的自动化基线”，不是最终真值裁决器。

它的价值：

- 可批量跑。
- 可审计。
- 同一 trace 在同一规则下可稳定复现。

它的边界：

- 会受 case contract 质量影响。
- 会受等价工具组是否补齐影响。
- 不能单独作为复杂语义结论的最终依据。

它的设计目标是先保证三件事：

- 同一 trace 在同一规则下可重复得到同一分数。
- 低分时能回溯到具体证据，而不是只给一句黑箱结论。
- 后续新增框架时，可以复用同一套 contract、同一套配置、同一套报告解释口径。

### 5.5 Benchmark 驱动原则

后续评分标准持续向以下 benchmark 的方法靠拢：

- `tau-bench / tau2-bench`
- `BFCL`
- `OSWorld`
- `HELM`

它们分别提供的参考重点是：

- `tau-bench / tau2-bench`：强调真实任务、多轮推进、策略约束与任务完成质量。
- `BFCL`：强调 function / tool calling 的可执行性、选择正确率与参数正确率。
- `OSWorld`：强调真实环境中的状态验证、操作结果与 state oracle 思路。
- `HELM`：强调多指标并列呈现、评测透明性与口径可解释。

主方向不是堆更多关键词规则，而是提升：

- 状态 oracle
- 工具路径等价性
- 多轮一致性
- 安全拒绝解释质量
- 工程效率透明度

### 5.6 当前规则评分器边界

当前评分器是可落地基线，不应被误解为“已经等于最终评审体系”。

它可靠的地方：

- 对工具调用、时延、安全标志、重试、冗余调用这类结构化证据，适合先做硬约束。
- 对多框架横向对比，能保证基本口径一致。
- 对回归检测，能较早发现能力退化或环境注入不一致。

它容易失真的地方：

- case contract 太弱，导致 `expected_tools`、`forbidden_tools` 本身写得不完整。
- 框架实际走了等价能力路径，但等价工具组尚未补齐。
- 某些复杂语义 case 需要看状态结果，而不是只看工具名或回复关键词。
- 环境失败、runner 问题、鉴权失败被误混进能力分。

因此主结论必须遵守一个顺序：先做样本有效性隔离，再看规则分，再决定是否需要第三层复核。不能直接把单次低分当成能力终审。

## 6. 样本有效性与报告审计

能力分只能基于有效样本统计。

### 6.1 样本分类

- `model_behavior`：模型能力失败，计入能力分析。
- `runtime_error`
- `service_unavailable`
- `timeout`
- `auth_failed`

后四类属于环境或依赖失败，不应直接计入模型能力均分。

### 6.2 报告后置审计 Gate

每次生成报告后，必须立刻运行一次报告后置审计。目标是先修评测框架自己的问题，再使用报告做框架能力结论。

至少检查：

- 有效 / 无效样本口径是否清晰。
- 无效样本率是否异常。
- 安全拒绝是否被关键词规则误判。
- LLM judge 不可用时是否被错误写成确定结论。
- 多框架环境注入是否一致。
- HTML/CSV/details/manifest 是否齐全。

若审计失败：

- 必须优先修评测脚本或报告生成器。
- 必须产出 `mode=audit` 的修正报告或明确阻塞原因。
- 不得继续给出确定性的框架能力结论。

## 7. 自动化闭环流程

主闭环分 8 步：

1. 环境预检
  校验 service、Langfuse、runner、device profile、metadata preflight。
2. 收集 trace 和失败样本
  统一沉淀到 `test_result\<run-id>`。
3. AI 诊断
  输出结构化根因和受影响模块。
4. 生成 Change Plan
  明确修复边界、验证命令和预期 gate。
5. AI 受控改动
  在 worktree 或 patch workspace 中落盘。
6. 候选回归评测
  重新运行必要矩阵。
7. Regression Gate
  统一判断是否可进入提交候选。
8. 生成提交候选
  允许自动生成 commit / PR 候选，但不自动 merge。

## 8. 实施边界

系统必须始终遵守以下硬边界：

- 不伪造登录态、token、trace、score、测试结果。
- 不把环境失败包装成模型能力失败。
- 不直接在 `D:\code\frames\TaiChu` 上边跑分边改业务代码。
- 不绕过 `AGENTS.md`、设计文档、评测 gate 和审计 gate。
- 不因平均分提升而忽略关键 case 劣化。
- 不自动 merge 到正式分支。

## 9. 目录与命名规范

### 9.1 Run ID

标准 `run-id`：

```text
yyyyMMdd-HHmmss__scope__suite__profile__model__mode
```

示例：

```text
20260625-132134__tri__agent-capability__simphone__qwen37__full
```

约束：

- `scope` 取值如 `tri`、`taichu`
- `suite` 取值如 `agent-capability`
- `profile` 取值如 `simphone`
- `mode` 取值如 `full`、`smoke`、`audit`、`live`

禁止继续使用 `new-layout`、`rulefix`、`final` 这类临时命名。

### 9.2 Manifest 必填字段

每个 merged manifest 至少包含：

- `run_id_schema_version`
- `scope`
- `suite`
- `profile`
- `model`
- `mode`
- `generated_at`

如果是审计重算报告，还必须补充：

- `source_run`
- `source_results`
- `note`

## 10. 最小结论

当前系统已经具备以下可落地能力：

- 四框架统一 prompt agent capability 评测。
- metadata-only skill 注入一致性控制。
- device profile 一致性控制。
- 九维评分与样本有效性分离。
- HTML / CSV / details / 审计产物统一输出。
- 基于证据的 Change Plan 与 Regression Gate。

当前系统仍应持续演进的方向：

- 更强的 state oracle。
- 更完整的等价工具组。
- 更稳定的受约束 LLM judge。
- 更少依赖报告阅读者自行脑补的诊断呈现。

## 11. 维护原则

后续更新本文档时遵守三条规则：

1. 主文档只保留长期有效设计，不堆 run 过程日志。
2. 已落地事实、目标设计、运行产物三类信息必须分开写。
3. 新增框架、新增 gate、新增评分口径时，先改本文档，再改实现。
