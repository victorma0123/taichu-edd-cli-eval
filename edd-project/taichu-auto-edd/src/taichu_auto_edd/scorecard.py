from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Any


DEFAULT_METRICS = (
    "passed",
    "task_success",
    "tool_accuracy",
    "engineering_efficiency",
    "latency",
    "planning_efficiency",
)


def build_langfuse_scorecard(results_path: Path, *, subject: str = "taichu") -> dict[str, Any]:
    records = _load_jsonl(results_path)
    rows = [record for record in records if _subject(record) == subject]
    cases: dict[str, dict[str, Any]] = {}
    sums: dict[str, list[float]] = defaultdict(list)
    for record in rows:
        scores = _score_map(record)
        case_scores = {metric: _score_value(scores, metric) for metric in DEFAULT_METRICS if metric in scores}
        for metric, value in case_scores.items():
            sums[metric].append(value)
        cases[_case_id(record)] = {
            "domain": record.get("case", {}).get("metadata", {}).get("domain", "unknown"),
            "scores": case_scores,
        }
    aggregate = {
        metric: {
            "avg": round(sum(values) / len(values), 6) if values else 0.0,
            "count": len(values),
            "passed_count": sum(1 for value in values if value >= 1.0),
        }
        for metric, values in sums.items()
    }
    return {
        "source": str(results_path),
        "subject": subject,
        "case_count": len(cases),
        "aggregate": aggregate,
        "cases": cases,
    }


def compare_scorecards(
    baseline: dict[str, Any],
    candidate: dict[str, Any],
    *,
    aggregate_min_delta: float = 0.0,
    max_case_drop: float = 0.02,
    required_metrics: tuple[str, ...] = ("passed", "task_success", "tool_accuracy"),
) -> dict[str, Any]:
    failures: list[dict[str, Any]] = []
    metrics = sorted(set(baseline.get("aggregate", {})) | set(candidate.get("aggregate", {})))
    aggregate_delta: dict[str, float] = {}
    for metric in metrics:
        b = float(baseline.get("aggregate", {}).get(metric, {}).get("avg", 0.0))
        c = float(candidate.get("aggregate", {}).get(metric, {}).get("avg", 0.0))
        delta = round(c - b, 6)
        aggregate_delta[metric] = delta
        if metric in required_metrics and delta < aggregate_min_delta:
            failures.append(
                {
                    "type": "aggregate_regression",
                    "metric": metric,
                    "baseline": b,
                    "candidate": c,
                    "delta": delta,
                    "required_delta": aggregate_min_delta,
                }
            )
    case_drops: list[dict[str, Any]] = []
    for case_id, baseline_case in baseline.get("cases", {}).items():
        candidate_case = candidate.get("cases", {}).get(case_id)
        if not candidate_case:
            failures.append({"type": "missing_candidate_case", "case_id": case_id})
            continue
        for metric in required_metrics:
            b = float(baseline_case.get("scores", {}).get(metric, 0.0))
            c = float(candidate_case.get("scores", {}).get(metric, 0.0))
            drop = round(b - c, 6)
            if drop > max_case_drop:
                item = {
                    "type": "case_regression",
                    "case_id": case_id,
                    "metric": metric,
                    "baseline": b,
                    "candidate": c,
                    "drop": drop,
                    "max_case_drop": max_case_drop,
                }
                case_drops.append(item)
                failures.append(item)
    return {
        "ok": not failures,
        "failures": failures,
        "aggregate_delta": aggregate_delta,
        "case_drops": case_drops[:100],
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


def _score_map(record: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {str(item.get("name")): item for item in record.get("scores", []) if isinstance(item, dict)}


def _score_value(scores: dict[str, dict[str, Any]], name: str) -> float:
    try:
        return float(scores.get(name, {}).get("value", 0.0))
    except (TypeError, ValueError):
        return 0.0
