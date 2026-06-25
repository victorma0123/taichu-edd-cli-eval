from __future__ import annotations

import argparse
import json
from pathlib import Path
from statistics import mean
from typing import Any

from datasets import Dataset
from ragas import evaluate
from ragas.metrics import IDBasedContextPrecision, IDBasedContextRecall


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


def build_dataset(cases: list[dict[str, Any]]) -> Dataset:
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


def evaluate_cases(cases: list[dict[str, Any]]) -> dict[str, Any]:
    dataset = build_dataset(cases)
    result = evaluate(
        dataset=dataset,
        metrics=[
            IDBasedContextPrecision(),
            IDBasedContextRecall(),
        ],
    )

    rows = result.to_pandas().to_dict(orient="records")
    metric_names = [
        "id_based_context_precision",
        "id_based_context_recall",
    ]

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
                    for metric in metric_names
                    if metric in row and row[metric] is not None
                },
            }
        )

    summary = {
        metric: mean(case["metrics"][metric] for case in scored_cases)
        for metric in metric_names
    }

    return {
        "summary": summary,
        "cases": scored_cases,
    }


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
    report = evaluate_cases(cases)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print_report(report)
    print(f"\nReport written to: {args.output}")


if __name__ == "__main__":
    main()

