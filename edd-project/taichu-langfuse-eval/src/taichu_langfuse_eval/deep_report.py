from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from typing import Any

from .cases import load_cases


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="deep-quality-report")
    parser.add_argument("--results", default="outputs/eval-results.jsonl")
    parser.add_argument("--output", default="outputs/deep-quality-report.md")
    parser.add_argument("--dataset", default="datasets/deep_quality_taichu_openclaw_cases.jsonl")
    parser.add_argument("--suite", default="deep-quality")
    args = parser.parse_args(argv)

    results_path = Path(args.results)
    output_path = Path(args.output)
    dataset_path = Path(args.dataset)
    enabled_case_ids = _enabled_suite_case_ids(dataset_path, args.suite)
    records = _latest_suite_records(_load_records(results_path), enabled_case_ids, args.suite)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(_render(records, results_path, args.suite), encoding="utf-8")
    print(f"{args.suite} report written: {output_path}")
    return 0


def _load_records(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    records: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def _enabled_suite_case_ids(path: Path, suite: str) -> set[str] | None:
    if not path.exists():
        return None
    case_ids = set()
    for case in load_cases(path):
        if case.enabled and case.metadata.get("suite") == suite:
            case_ids.add(case.id)
    return case_ids


def _latest_suite_records(records: list[dict[str, Any]], enabled_case_ids: set[str] | None, suite: str) -> list[dict[str, Any]]:
    latest: dict[str, dict[str, Any]] = {}
    for record in records:
        case_id = str(record.get("case", {}).get("id", ""))
        if enabled_case_ids is not None and case_id not in enabled_case_ids:
            continue
        metadata = record.get("case", {}).get("metadata", {})
        if metadata.get("suite") != suite:
            continue
        latest[case_id] = record
    return list(latest.values())


def _render(records: list[dict[str, Any]], results_path: Path, suite: str) -> str:
    subject_scores: dict[str, dict[str, float]] = defaultdict(lambda: {"earned": 0.0, "total": 0.0})
    dimension_scores: dict[tuple[str, str], dict[str, float]] = defaultdict(lambda: {"earned": 0.0, "total": 0.0})

    rows = []
    for record in records:
        metadata = record.get("case", {}).get("metadata", {})
        subject = str(metadata.get("subject", "unknown"))
        dimension = str(metadata.get("dimension", metadata.get("capability", "unknown")))
        weight = float(metadata.get("weight", 1))
        passed = _passed(record)
        earned = weight if passed else 0.0
        subject_scores[subject]["earned"] += earned
        subject_scores[subject]["total"] += weight
        dimension_scores[(subject, dimension)]["earned"] += earned
        dimension_scores[(subject, dimension)]["total"] += weight
        rows.append((subject, dimension, weight, passed, record))

    lines = [
        f"# {_title(suite)} Report",
        "",
        f"- Source results: `{results_path}`",
        f"- Suite: `{suite}`",
        f"- Cases: `{len(records)}`",
        "",
        "## Subject Score",
        "",
        "| Subject | Weighted Score | Earned | Total |",
        "|---|---:|---:|---:|",
    ]
    for subject in sorted(subject_scores):
        score = subject_scores[subject]
        pct = _pct(score["earned"], score["total"])
        lines.append(f"| `{subject}` | `{pct}` | {score['earned']:.1f} | {score['total']:.1f} |")

    lines.extend(["", "## Dimension Score", "", "| Subject | Dimension | Score | Earned | Total |", "|---|---|---:|---:|---:|"])
    for (subject, dimension), score in sorted(dimension_scores.items()):
        lines.append(
            f"| `{subject}` | `{dimension}` | `{_pct(score['earned'], score['total'])}` | "
            f"{score['earned']:.1f} | {score['total']:.1f} |"
        )

    lines.extend(["", "## Case Matrix", "", "| Subject | Dimension | Weight | Status | Case |", "|---|---|---:|---|---|"])
    for subject, dimension, weight, passed, record in sorted(rows):
        case_id = record.get("case", {}).get("id", "unknown")
        lines.append(
            f"| `{subject}` | `{dimension}` | {weight:.1f} | "
            f"`{'PASS' if passed else 'FAIL'}` | `{case_id}` |"
        )

    failed = [record for _, _, _, passed, record in rows if not passed]
    lines.extend(["", "## Failed Cases", ""])
    if not failed:
        lines.append("No failed deep-quality cases.")
    else:
        lines.extend(["| Case | Subject | Dimension | Exit | Repair Context |", "|---|---|---|---:|---|"])
        for record in failed:
            case = record.get("case", {})
            metadata = case.get("metadata", {})
            result = record.get("result", {})
            run_dir = Path(str(result.get("run_dir", "")))
            lines.append(
                f"| `{case.get('id', 'unknown')}` | `{metadata.get('subject', 'unknown')}` | "
                f"`{metadata.get('dimension', 'unknown')}` | {result.get('exit_code', '')} | "
                f"`{run_dir / 'repair-context.md'}` |"
            )

    return "\n".join(lines) + "\n"


def _title(value: str) -> str:
    return value.replace("-", " ").replace("_", " ").title()


def _passed(record: dict[str, Any]) -> bool:
    for score in record.get("scores", []):
        if score.get("name") == "passed":
            return float(score.get("value", 0)) >= 1
    return False


def _pct(earned: float, total: float) -> str:
    if total <= 0:
        return "n/a"
    return f"{earned / total * 100:.1f}%"


if __name__ == "__main__":
    raise SystemExit(main())
