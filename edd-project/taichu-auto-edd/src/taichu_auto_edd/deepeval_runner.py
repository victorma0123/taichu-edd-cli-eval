from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
from typing import Any


def run_deepeval_smoke() -> dict[str, Any]:
    """Run a tiny DeepEval availability check.

    The real EDD gate should generate DeepEval cases from Langfuse traces.
    This smoke intentionally avoids network calls and only verifies whether the
    local package can be imported. Full metrics usually require an LLM judge
    provider and should be configured explicitly.
    """

    if importlib.util.find_spec("deepeval") is None:
        return {
            "ok": False,
            "status": "skipped",
            "reason": "deepeval is not installed",
            "install": "python -m pip install -U deepeval",
            "recommended_metrics": [
                "GEval for task-specific answer quality",
                "AnswerRelevancyMetric for response relevance",
                "ContextualRelevancyMetric for RAG context relevance",
                "TaskCompletionMetric or custom GEval for agent task completion",
            ],
        }
    try:
        import deepeval  # type: ignore

        return {
            "ok": True,
            "status": "available",
            "module": getattr(deepeval, "__name__", "deepeval"),
            "note": "DeepEval is importable. Configure judge model env before running semantic gates.",
        }
    except Exception as exc:  # pragma: no cover - defensive availability probe
        return {
            "ok": False,
            "status": "error",
            "reason": str(exc),
        }


def run_deepeval_langfuse_sample(
    results_path: Path,
    *,
    subject: str = "taichu",
    limit: int = 10,
) -> dict[str, Any]:
    """Run a small DeepEval semantic sample from Langfuse local results.

    This is intentionally an auxiliary gate. It checks whether failed/low-score
    TaiChu responses are semantically relevant enough for human inspection, while
    deterministic Langfuse scorecards remain the merge gate.
    """

    if importlib.util.find_spec("deepeval") is None:
        return {
            "ok": False,
            "status": "skipped",
            "reason": "deepeval is not installed",
            "install": "python -m pip install -U deepeval",
        }

    from deepeval import evaluate  # type: ignore
    from deepeval.metrics import AnswerRelevancyMetric  # type: ignore
    from deepeval.test_case import LLMTestCase  # type: ignore

    records = _load_jsonl(results_path)
    selected = []
    for record in records:
        if _subject(record) != subject:
            continue
        trace = _trace_from_stdout(record.get("result", {}))
        prompt = str(trace.get("prompt") or "")
        response = str(trace.get("response_preview") or trace.get("response") or "")
        if not prompt or not response:
            continue
        selected.append((record, prompt, response))
        if len(selected) >= limit:
            break

    if not selected:
        return {"ok": False, "status": "error", "reason": "no usable prompt/response pairs"}

    threshold = float(os.getenv("DEEPEVAL_ANSWER_RELEVANCY_THRESHOLD", "0.6"))
    metric = AnswerRelevancyMetric(threshold=threshold)
    test_cases = [
        LLMTestCase(input=prompt, actual_output=response)
        for _record, prompt, response in selected
    ]
    evaluation = evaluate(test_cases, [metric])
    failures = []
    for index, test_case in enumerate(test_cases):
        score = getattr(test_case.metrics_metadata[0], "score", None) if getattr(test_case, "metrics_metadata", None) else None
        if score is not None and float(score) < threshold:
            failures.append(
                {
                    "case_id": _case_id(selected[index][0]),
                    "score": float(score),
                    "threshold": threshold,
                }
            )
    return {
        "ok": not failures,
        "status": "evaluated",
        "subject": subject,
        "sample_count": len(test_cases),
        "threshold": threshold,
        "failures": failures,
        "raw": str(evaluation),
    }


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                records.append(json.loads(line))
    return records


def _subject(record: dict[str, Any]) -> str:
    return str(record.get("case", {}).get("metadata", {}).get("subject", ""))


def _case_id(record: dict[str, Any]) -> str:
    return str(record.get("case", {}).get("id", "unknown"))


def _trace_from_stdout(result: dict[str, Any]) -> dict[str, Any]:
    stdout = str(result.get("stdout") or "")
    for line in reversed(stdout.splitlines()):
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            payload = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(payload, dict):
            return payload
    return {}
