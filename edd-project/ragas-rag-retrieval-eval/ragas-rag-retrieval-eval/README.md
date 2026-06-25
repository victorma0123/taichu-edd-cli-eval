# RAGAS RAG Retrieval Evaluation

This project uses the open-source RAGAS framework to evaluate RAG retrieval quality.

The default flow evaluates retrieval with document IDs, so it can run without an LLM API key:

- `IDBasedContextPrecision`: how much of the retrieved context is relevant.
- `IDBasedContextRecall`: how much of the expected relevant context was retrieved.

You can later extend it with LLM-based metrics such as context precision and context recall when you want semantic judging.

## Project Structure

```text
ragas-rag-retrieval-eval/
  data/
    retrieval_cases.jsonl      # Example evaluation cases
  outputs/                     # Generated reports
  src/
    ragas_retrieval_eval/
      cli.py                   # Command line entry
  requirements.txt
  README.md
```

## Environment

Recommended Python version: 3.10, 3.11, or 3.12.

This project pins `requires-python = ">=3.10,<3.13"` because RAGAS and its ML/data dependencies are much more reliable on those versions than on very new Python releases.

Create and activate a virtual environment:

```powershell
cd D:\code\ragas-rag-retrieval-eval
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

If PowerShell blocks virtual environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run Evaluation

Run the bundled sample evaluation:

```powershell
ragas-retrieval-eval --input data\retrieval_cases.jsonl --output outputs\report.json
```

Expected output:

```text
case_id  id_based_context_precision  id_based_context_recall
...

Summary:
  id_based_context_precision: ...
  id_based_context_recall: ...
```

The JSON report is written to:

```text
outputs\report.json
```

## Input Format

Each line in `data/retrieval_cases.jsonl` is one JSON object:

```json
{
  "case_id": "case-001",
  "user_input": "What is the refund policy?",
  "retrieved_context_ids": ["doc-refund-001", "doc-shipping-001"],
  "reference_context_ids": ["doc-refund-001"]
}
```

Fields:

- `case_id`: unique case identifier.
- `user_input`: user question or query.
- `retrieved_context_ids`: document IDs returned by your retriever, in rank order.
- `reference_context_ids`: ground-truth relevant document IDs.

To test your own RAG retrieval system, export its retrieval results into this JSONL shape, then run the same command with your file path.

## Integrating Your Retriever

Typical workflow:

1. Prepare a benchmark set of user questions.
2. For each question, manually label the relevant document IDs as `reference_context_ids`.
3. Run your retriever and record returned document IDs as `retrieved_context_ids`.
4. Run this project to compute retrieval precision and recall.

Example command for a custom dataset:

```powershell
ragas-retrieval-eval --input data\my_retrieval_cases.jsonl --output outputs\my_report.json
```

## Optional LLM-Based RAGAS Metrics

RAGAS also supports semantic metrics that use an LLM judge, such as context precision and context recall. Those are useful when exact document IDs are not enough and you want the metric to judge whether retrieved text supports the answer.

A typical extension needs:

- `user_input`
- `retrieved_contexts`
- `reference` or `reference_contexts`
- an LLM provider API key, such as `OPENAI_API_KEY`

Keep the ID-based metrics for fast regression checks, and add LLM-based metrics for deeper quality analysis on smaller sampled datasets.

## Useful Commands

```powershell
# Install dependencies
pip install -r requirements.txt

# Run sample evaluation
ragas-retrieval-eval --input data\retrieval_cases.jsonl --output outputs\report.json

# Show CLI help
ragas-retrieval-eval --help
```
