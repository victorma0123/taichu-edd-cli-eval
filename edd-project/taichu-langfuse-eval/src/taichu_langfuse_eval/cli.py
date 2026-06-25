from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .cases import load_cases
from .artifacts import write_artifact_summary
from .config import load_config
from .diagnostics import write_repair_context
from .jsonrpc import run_jsonrpc_case
from .langfuse_adapter import LangfuseRecorder
from .report import generate_report
from .runner import run_case
from .scoring import score_result
from .agent_scoring_config import load_agent_scoring_config
from .service_prompt import run_service_prompt_case


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="taichu-langfuse-eval")
    subparsers = parser.add_subparsers(dest="command", required=True)

    list_parser = subparsers.add_parser("list", help="List enabled and disabled eval cases.")
    list_parser.add_argument("--dataset", default="datasets/command_cases.jsonl")

    run_parser = subparsers.add_parser("run", help="Run eval cases and record results.")
    run_parser.add_argument("--dataset", default="datasets/command_cases.jsonl")
    run_parser.add_argument("--case-id", action="append", default=[])
    run_parser.add_argument("--include-disabled", action="store_true")
    run_parser.add_argument("--dry-run", action="store_true")

    report_parser = subparsers.add_parser("report", help="Generate a markdown report from local eval results.")
    report_parser.add_argument("--results", default="outputs/eval-results.jsonl")
    report_parser.add_argument("--output", default="outputs/eval-report.md")
    report_parser.add_argument("--all-records", action="store_true")

    args = parser.parse_args(argv)
    project_root = _find_project_root()
    config = load_config(project_root)
    scoring_config = load_agent_scoring_config(project_root)

    if args.command == "report":
        results_path = _resolve_path(project_root, args.results)
        output_path = _resolve_path(project_root, args.output)
        generated = generate_report(results_path, output_path, latest_only=not args.all_records)
        print(f"Report written: {generated}")
        return 0

    dataset_path = _resolve_path(project_root, args.dataset)
    cases = load_cases(dataset_path)

    if args.command == "list":
        for case in cases:
            state = "enabled" if case.enabled else "disabled"
            print(f"{case.id}\t{state}\t{case.name}")
        return 0

    selected_case_ids = set(args.case_id)
    selected = [
        case
        for case in cases
        if (args.include_disabled or case.enabled)
        and (not selected_case_ids or case.id in selected_case_ids)
    ]
    if not selected:
        print("No cases selected.", file=sys.stderr)
        return 2

    config.run_root.mkdir(parents=True, exist_ok=True)
    config.output_dir.mkdir(parents=True, exist_ok=True)

    recorder = LangfuseRecorder(config, dry_run=args.dry_run)
    failures = 0
    for case in selected:
        print(f"RUN {case.id}: {case.name}")
        if case.kind == "jsonrpc":
            result = run_jsonrpc_case(case, config)
        elif case.kind == "service_prompt":
            result = run_service_prompt_case(case, config)
        else:
            result = run_case(case, config)
        scores = score_result(case, result, scoring_config=scoring_config)
        write_artifact_summary(result.run_dir)
        repair_context = write_repair_context(case, result, scores)
        recorder.record(case, result, scores)
        passed = next(score for score in scores if score.name == "passed")
        print(
            f"DONE {case.id}: passed={int(passed.value)} exit={result.exit_code} duration={result.duration_seconds:.2f}s"
        )
        if passed.value < 1:
            print(f"REPAIR_CONTEXT {repair_context}")
        if passed.value < 1:
            failures += 1
    recorder.flush()
    return 1 if failures else 0


def _find_project_root() -> Path:
    current = Path.cwd().resolve()
    for candidate in (current, *current.parents):
        if (candidate / "pyproject.toml").exists() and (candidate / "datasets").is_dir():
            return candidate
    return current


def _resolve_path(project_root: Path, value: str) -> Path:
    path = Path(value)
    if path.is_absolute():
        return path
    return project_root / path


if __name__ == "__main__":
    raise SystemExit(main())
