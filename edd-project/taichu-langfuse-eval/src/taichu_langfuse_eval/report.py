from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any


def generate_report(results_path: Path, output_path: Path, latest_only: bool = True) -> Path:
    records = _load_records(results_path)
    if latest_only:
        records = _latest_by_case(records)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(_render_report(records, results_path), encoding="utf-8")
    return output_path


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


def _latest_by_case(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    latest: dict[str, dict[str, Any]] = {}
    for record in records:
        case_id = str(record.get("case", {}).get("id", "unknown"))
        latest[case_id] = record
    return list(latest.values())


def _render_report(records: list[dict[str, Any]], results_path: Path) -> str:
    total = len(records)
    failed = [record for record in records if not _passed(record)]
    passed = total - len(failed)
    by_layer = Counter(str(record.get("case", {}).get("metadata", {}).get("layer", "unknown")) for record in records)
    failed_by_layer = Counter(str(record.get("case", {}).get("metadata", {}).get("layer", "unknown")) for record in failed)

    lines = [
        "# TaiChu Eval Report",
        "",
        f"- Source results: `{results_path}`",
        f"- Total cases: `{total}`",
        f"- Passed: `{passed}`",
        f"- Failed: `{len(failed)}`",
        "",
        "## Layer Summary",
        "",
        "| Layer | Total | Failed |",
        "|---|---:|---:|",
    ]
    for layer in sorted(by_layer):
        lines.append(f"| `{layer}` | {by_layer[layer]} | {failed_by_layer[layer]} |")

    lines.extend(["", "## Failed Cases", ""])
    if not failed:
        lines.append("No failed cases in the selected records.")
    else:
        lines.extend(["| Case | Layer | Component | Exit | Repair Context |", "|---|---|---|---:|---|"])
        for record in failed:
            case = record.get("case", {})
            result = record.get("result", {})
            metadata = case.get("metadata", {})
            run_dir = Path(str(result.get("run_dir", "")))
            repair_context = run_dir / "repair-context.md"
            lines.append(
                "| "
                f"`{case.get('id', 'unknown')}` | "
                f"`{metadata.get('layer', 'unknown')}` | "
                f"`{metadata.get('component', 'unknown')}` | "
                f"{result.get('exit_code', '')} | "
                f"`{repair_context}` |"
            )

    lines.extend(["", "## Case Details", ""])
    for record in records:
        case = record.get("case", {})
        result = record.get("result", {})
        metadata = case.get("metadata", {})
        scores = record.get("scores", [])
        failed_scores = [score for score in scores if score.get("value", 1) < 1 and score.get("name") != "duration_seconds"]
        status = "PASS" if not failed_scores else "FAIL"
        lines.extend(
            [
                f"### {case.get('id', 'unknown')}",
                "",
                f"- Status: `{status}`",
                f"- Name: {case.get('name', '')}",
                f"- Layer: `{metadata.get('layer', 'unknown')}`",
                f"- Component: `{metadata.get('component', 'unknown')}`",
                f"- Exit code: `{result.get('exit_code', '')}`",
                f"- Duration seconds: `{result.get('duration_seconds', '')}`",
                f"- Run dir: `{result.get('run_dir', '')}`",
                f"- Repair context: `{Path(str(result.get('run_dir', ''))) / 'repair-context.md'}`",
                f"- Artifact summary: `{Path(str(result.get('run_dir', ''))) / 'artifacts-summary.json'}`",
                "",
            ]
        )
        if failed_scores:
            lines.extend(["Failed checks:", ""])
            for score in failed_scores:
                lines.append(f"- `{score.get('name')}`: {score.get('comment', '')}")
            lines.append("")
    return "\n".join(lines)


def _passed(record: dict[str, Any]) -> bool:
    for score in record.get("scores", []):
        if score.get("name") == "passed":
            return float(score.get("value", 0)) >= 1
    return False
