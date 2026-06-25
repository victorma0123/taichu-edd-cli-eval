from __future__ import annotations

import argparse
import json
from pathlib import Path
from statistics import mean
from typing import Any

METRIC_NAMES = [
    "id_based_context_precision",
    "id_based_context_recall",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Evaluate RAG retrieval quality with RAGAS ID-based metrics.",
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/retrieval_cases.jsonl"),
        help="Path to JSONL retrieval cases.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("outputs/report.json"),
        help="Path to write the JSON evaluation report.",
    )
    parser.add_argument(
        "--engine",
        choices=["auto", "local", "ragas"],
        default="auto",
        help=(
            "Evaluation engine. 'local' uses built-in ID metrics, 'ragas' requires "
            "RAGAS dependencies, and 'auto' uses RAGAS when available."
        ),
    )
    return parser.parse_args()


def load_cases(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    cases: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue

            try:
                case = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_number}: {exc}") from exc

            validate_case(case, line_number)
            cases.append(case)

    if not cases:
        raise ValueError(f"No evaluation cases found in {path}")

    return cases


def validate_case(case: dict[str, Any], line_number: int) -> None:
    required_fields = {
        "case_id": str,
        "user_input": str,
        "retrieved_context_ids": list,
        "reference_context_ids": list,
    }

    for field, expected_type in required_fields.items():
        if field not in case:
            raise ValueError(f"Line {line_number} is missing required field: {field}")
        if not isinstance(case[field], expected_type):
            raise ValueError(
                f"Line {line_number} field {field} must be {expected_type.__name__}"
            )

    for field in ("retrieved_context_ids", "reference_context_ids"):
        if not all(isinstance(item, str) for item in case[field]):
            raise ValueError(f"Line {line_number} field {field} must contain strings")
        if len(case[field]) != len(set(case[field])):
            raise ValueError(f"Line {line_number} field {field} must not contain duplicates")


def build_dataset(cases: list[dict[str, Any]]) -> Dataset:
    from datasets import Dataset

    return Dataset.from_list(
        [
            {
                "user_input": case["user_input"],
                "retrieved_context_ids": case["retrieved_context_ids"],
                "reference_context_ids": case["reference_context_ids"],
            }
            for case in cases
        ]
    )


def score_case_locally(case: dict[str, Any]) -> dict[str, float]:
    retrieved_ids = case["retrieved_context_ids"]
    reference_ids = case["reference_context_ids"]
    retrieved_set = set(retrieved_ids)
    reference_set = set(reference_ids)
    matched_count = len(retrieved_set & reference_set)

    precision = matched_count / len(retrieved_ids) if retrieved_ids else 0.0
    recall = matched_count / len(reference_set) if reference_set else 0.0

    return {
        "id_based_context_precision": precision,
        "id_based_context_recall": recall,
    }


def evaluate_cases_locally(cases: list[dict[str, Any]]) -> dict[str, Any]:
    scored_cases = [
        {
            "case_id": case["case_id"],
            "user_input": case["user_input"],
            "retrieved_context_ids": case["retrieved_context_ids"],
            "reference_context_ids": case["reference_context_ids"],
            "metrics": score_case_locally(case),
        }
        for case in cases
    ]

    summary = {
        metric: mean(case["metrics"][metric] for case in scored_cases)
        for metric in METRIC_NAMES
    }

    return {
        "engine": "local",
        "summary": summary,
        "cases": scored_cases,
    }


def evaluate_cases_with_ragas(cases: list[dict[str, Any]]) -> dict[str, Any]:
    from ragas import evaluate
    from ragas.metrics import IDBasedContextPrecision, IDBasedContextRecall

    dataset = build_dataset(cases)
    result = evaluate(
        dataset=dataset,
        metrics=[
            IDBasedContextPrecision(),
            IDBasedContextRecall(),
        ],
    )

    rows = result.to_pandas().to_dict(orient="records")

    scored_cases = []
    for case, row in zip(cases, rows, strict=True):
        scored_cases.append(
            {
                "case_id": case["case_id"],
                "user_input": case["user_input"],
                "retrieved_context_ids": case["retrieved_context_ids"],
                "reference_context_ids": case["reference_context_ids"],
                "metrics": {
                    metric: float(row[metric])
                    for metric in METRIC_NAMES
                    if metric in row and row[metric] is not None
                },
            }
        )

    summary = {
        metric: mean(case["metrics"][metric] for case in scored_cases)
        for metric in METRIC_NAMES
    }

    return {
        "engine": "ragas",
        "summary": summary,
        "cases": scored_cases,
    }


def evaluate_cases(cases: list[dict[str, Any]], engine: str) -> dict[str, Any]:
    if engine == "local":
        return evaluate_cases_locally(cases)

    try:
        return evaluate_cases_with_ragas(cases)
    except ImportError as exc:
        if engine == "ragas":
            raise RuntimeError(
                "RAGAS dependencies are not installed. Install with "
                "`pip install -e .[ragas]` on Python 3.10-3.12, or run with "
                "`--engine local`."
            ) from exc

        report = evaluate_cases_locally(cases)
        report["engine"] = "local"
        report["engine_note"] = (
            "RAGAS dependencies were not available, so the built-in local ID metrics "
            "were used."
        )
        return report


def print_report(report: dict[str, Any]) -> None:
    headers = [
        "case_id",
        "id_based_context_precision",
        "id_based_context_recall",
    ]
    print("  ".join(headers))
    print("-" * 76)

    for case in report["cases"]:
        print(
            f"{case['case_id']}  "
            f"{case['metrics']['id_based_context_precision']:.4f}  "
            f"{case['metrics']['id_based_context_recall']:.4f}"
        )

    print("\nSummary:")
    for metric, value in report["summary"].items():
        print(f"  {metric}: {value:.4f}")


def main() -> None:
    args = parse_args()
    cases = load_cases(args.input)
    report = evaluate_cases(cases, args.engine)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print_report(report)
    print(f"\nEngine: {report['engine']}")
    if "engine_note" in report:
        print(f"Note: {report['engine_note']}")
    print(f"\nReport written to: {args.output}")


if __name__ == "__main__":
    main()
