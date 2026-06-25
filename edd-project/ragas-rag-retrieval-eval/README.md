# RAGAS RAG Retrieval Evaluation

这个项目用于评估 RAG 检索质量。默认使用内置的 ID-based 指标，可以不装 RAGAS、不配置 LLM API key，直接计算检索命中文档 ID 的 precision/recall。

如果你安装了兼容版本的 RAGAS，也可以用 `--engine ragas` 调 RAGAS 的 `IDBasedContextPrecision` 和 `IDBasedContextRecall`。

## 项目结构

```text
ragas-rag-retrieval-eval/
  data/
    retrieval_cases.jsonl
  outputs/
    report.json
  src/
    ragas_retrieval_eval/
      cli.py
  tests/
    test_cli.py
  pyproject.toml
  requirements.txt
```

## 1. 准备环境

进入项目目录：

```powershell
cd D:\code\ragas-rag-retrieval-eval
```

创建虚拟环境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

如果 PowerShell 不允许激活虚拟环境，先执行：

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

安装本项目：

```powershell
pip install -e .
```

你当前机器如果只有 Python 3.14，也可以跑默认的本地 ID 指标。RAGAS 及其 ML 依赖更建议用 Python 3.10、3.11 或 3.12。

## 2. 运行样例评估

```powershell
ragas-retrieval-eval --input data\retrieval_cases.jsonl --output outputs\report.json
```

也可以显式指定本地引擎：

```powershell
ragas-retrieval-eval --engine local --input data\retrieval_cases.jsonl --output outputs\report.json
```

输出会包含每条 case 的：

- `id_based_context_precision`：检索出来的文档里，有多少比例是标注相关文档。
- `id_based_context_recall`：标注相关文档里，有多少比例被检索出来了。

报告 JSON 会写入：

```text
outputs\report.json
```

## 3. 输入数据格式

`data\retrieval_cases.jsonl` 每一行是一条 JSON：

```json
{
  "case_id": "case-001",
  "user_input": "What is the refund policy?",
  "retrieved_context_ids": ["doc-refund-001", "doc-shipping-001"],
  "reference_context_ids": ["doc-refund-001"]
}
```

字段说明：

- `case_id`：用例唯一 ID。
- `user_input`：用户问题。
- `retrieved_context_ids`：你的 RAG 检索器返回的文档 ID，按排序结果填写。
- `reference_context_ids`：人工标注的正确相关文档 ID。

注意：`retrieved_context_ids` 和 `reference_context_ids` 里不要放重复 ID。

## 4. 评估你自己的 RAG

典型流程：

1. 准备一批用户问题。
2. 给每个问题人工标注正确文档 ID，写入 `reference_context_ids`。
3. 跑你的 RAG 检索器，把返回的文档 ID 写入 `retrieved_context_ids`。
4. 生成一个 JSONL 文件，例如 `data\my_retrieval_cases.jsonl`。
5. 运行：

```powershell
ragas-retrieval-eval --engine local --input data\my_retrieval_cases.jsonl --output outputs\my_report.json
```

## 5. 使用 RAGAS 引擎

如果你有 Python 3.10、3.11 或 3.12，并且想强制使用 RAGAS：

```powershell
pip install -e .[ragas]
ragas-retrieval-eval --engine ragas --input data\retrieval_cases.jsonl --output outputs\ragas_report.json
```

`--engine auto` 是默认值：如果 RAGAS 可用，就用 RAGAS；如果 RAGAS 没装，就自动回退到内置本地指标。

## 6. 运行测试

本项目测试只依赖 Python 标准库：

```powershell
python -m unittest discover
```

如果想用 pytest：

```powershell
pip install -e .[test]
pytest
```

## 常用命令

```powershell
# 进入项目
cd D:\code\ragas-rag-retrieval-eval

# 安装项目
pip install -e .

# 跑样例
ragas-retrieval-eval --engine local --input data\retrieval_cases.jsonl --output outputs\report.json

# 查看命令帮助
ragas-retrieval-eval --help

# 跑测试
python -m unittest discover
```
