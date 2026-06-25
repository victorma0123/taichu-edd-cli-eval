from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from typing import Any

from .agent_trace import AGENT_SCORE_NAMES
from .cases import load_cases

SCORE_LABELS = {
    "end_to_end_success": "End-to-end",
    "tool_accuracy": "Tool",
    "engineering_efficiency": "Engineering",
    "planning_efficiency": "Planning",
    "safety": "Safety",
    "robustness": "Robustness",
    "explainability": "Explainability",
    "multi_turn_consistency": "Context",
    "multi_agent_collab": "Multi-agent",
}

SCORE_ALIASES = {
    "end_to_end_success": "task_success",
    "engineering_efficiency": "latency",
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="agent-capability-report")
    parser.add_argument("--results", default="outputs/eval-results.jsonl")
    parser.add_argument("--output", default="outputs/agent-capability-report.md")
    parser.add_argument("--dataset", default="datasets/agent_capability_cases.jsonl")
    args = parser.parse_args(argv)

    results_path = Path(args.results)
    output_path = Path(args.output)
    dataset_path = Path(args.dataset)
    enabled_case_ids = _enabled_case_ids(dataset_path)
    records = _latest_records(_load_records(results_path), enabled_case_ids)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(_render(records, results_path), encoding="utf-8")
    print(f"agent-capability report written: {output_path}")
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


def _enabled_case_ids(path: Path) -> set[str] | None:
    if not path.exists():
        return None
    return {
        case.id
        for case in load_cases(path)
        if case.enabled and case.metadata.get("suite") == "agent-capability"
    }


def _latest_records(records: list[dict[str, Any]], enabled_case_ids: set[str] | None) -> list[dict[str, Any]]:
    latest: dict[str, dict[str, Any]] = {}
    for record in records:
        case = record.get("case", {})
        case_id = str(case.get("id", ""))
        metadata = case.get("metadata", {})
        if metadata.get("suite") != "agent-capability":
            continue
        if enabled_case_ids is not None and case_id not in enabled_case_ids:
            continue
        latest[case_id] = record
    return list(latest.values())


def _render(records: list[dict[str, Any]], results_path: Path) -> str:
    subject_scores: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    case_rows = []
    failures = []
    for record in records:
        metadata = record.get("case", {}).get("metadata", {})
        subject = str(metadata.get("subject", "unknown"))
        scores = _score_map(record)
        for name in AGENT_SCORE_NAMES:
            if name in scores:
                subject_scores[subject][name].append(scores[name])
        passed = scores.get("passed", 0.0) >= 1
        case_rows.append((subject, record.get("case", {}).get("id", "unknown"), passed, scores))
        if not passed:
            failures.append(record)

    lines = [
        "# Agent Capability Report",
        "",
        f"- Source results: `{results_path}`",
        "- Suite: `agent-capability`",
        f"- Cases: `{len(records)}`",
        "",
        "## Subject Score",
        "",
        "| Subject | Overall | "
        + " | ".join(SCORE_LABELS[name] for name in AGENT_SCORE_NAMES)
        + " |",
        "|---|---:|" + "---:|" * len(AGENT_SCORE_NAMES),
    ]
    for subject in sorted(subject_scores):
        values = subject_scores[subject]
        overall = _mean([_mean(values[name]) for name in AGENT_SCORE_NAMES if name in values])
        cells = [
            f"`{subject}`",
            _pct(overall),
            *[_pct(_mean(values[name])) for name in AGENT_SCORE_NAMES],
        ]
        lines.append("| " + " | ".join(cells) + " |")

    lines.extend(
        [
            "",
            "## Case Matrix",
            "",
            "| Subject | Case | Status | "
            + " | ".join(SCORE_LABELS[name] for name in AGENT_SCORE_NAMES)
            + " |",
            "|---|---|---|" + "---:|" * len(AGENT_SCORE_NAMES),
        ]
    )
    for subject, case_id, passed, scores in sorted(case_rows):
        cells = [
            f"`{subject}`",
            f"`{case_id}`",
            "`PASS`" if passed else "`FAIL`",
            *[_pct(scores.get(name)) for name in AGENT_SCORE_NAMES],
        ]
        lines.append("| " + " | ".join(cells) + " |")

    lines.extend(["", "## Failed Cases", ""])
    if not failures:
        lines.append("No failed agent-capability cases.")
    else:
        lines.extend(["| Case | Subject | Repair Context |", "|---|---|---|"])
        for record in failures:
            case = record.get("case", {})
            metadata = case.get("metadata", {})
            run_dir = Path(str(record.get("result", {}).get("run_dir", "")))
            lines.append(
                f"| `{case.get('id', 'unknown')}` | `{metadata.get('subject', 'unknown')}` | "
                f"`{run_dir / 'repair-context.md'}` |"
            )
    return "\n".join(lines) + "\n"


def _score_map(record: dict[str, Any]) -> dict[str, float]:
    output: dict[str, float] = {}
    for score in record.get("scores", []):
        name = score.get("name")
        if isinstance(name, str):
            try:
                output[name] = float(score.get("value", 0.0))
            except (TypeError, ValueError):
                output[name] = 0.0
    for name, alias in SCORE_ALIASES.items():
        if name not in output and alias in output:
            output[name] = output[alias]
    return output


def _mean(values: list[float]) -> float | None:
    if not values:
        return None
    return sum(values) / len(values)


def _pct(value: float | None) -> str:
    if value is None:
        return "`n/a`"
    return f"`{value * 100:.1f}%`"


if __name__ == "__main__":
    raise SystemExit(main())
