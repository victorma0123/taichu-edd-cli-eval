from __future__ import annotations

import argparse
import json
from pathlib import Path

from .deepeval_runner import run_deepeval_langfuse_sample, run_deepeval_smoke
from .diagnostics import diagnose_langfuse_results
from .preflight import run_preflight
from .scorecard import build_langfuse_scorecard, compare_scorecards
from .taichu_service import ServiceReadyOptions, ensure_taichu_service_ready


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="taichu-auto-edd")
    subparsers = parser.add_subparsers(dest="command", required=True)

    preflight = subparsers.add_parser("preflight", help="Check local EDD prerequisites.")
    preflight.add_argument("--output", default="runs/preflight.json")
    preflight.add_argument("--taichu-repo", default=r"D:\code\frames\TaiChu")
    preflight.add_argument("--langfuse-project", default=r"D:\code\edd-project\taichu-langfuse-eval")
    preflight.add_argument("--promptfoo-project", default=r"D:\code\edd-project\prompt-eval")
    preflight.add_argument("--ragas-project", default=r"D:\code\edd-project\ragas-rag-retrieval-eval")

    diagnose = subparsers.add_parser(
        "diagnose-langfuse",
        help="Analyze Langfuse local eval-results.jsonl and produce TaiChu weakness findings.",
    )
    diagnose.add_argument("--results", required=True)
    diagnose.add_argument("--output", default="runs/diagnosis")
    diagnose.add_argument("--subject", default="taichu")

    deepeval = subparsers.add_parser(
        "deepeval-smoke",
        help="Check whether DeepEval is installed and run a tiny local smoke when possible.",
    )
    deepeval.add_argument("--output", default="runs/deepeval-smoke.json")

    deepeval_sample = subparsers.add_parser(
        "deepeval-langfuse-sample",
        help="Run a small DeepEval semantic sample from Langfuse eval-results.jsonl.",
    )
    deepeval_sample.add_argument("--results", required=True)
    deepeval_sample.add_argument("--subject", default="taichu")
    deepeval_sample.add_argument("--limit", type=int, default=10)
    deepeval_sample.add_argument("--output", required=True)

    scorecard = subparsers.add_parser("scorecard", help="Build a scorecard from eval-results.jsonl.")
    scorecard.add_argument("--results", required=True)
    scorecard.add_argument("--subject", default="taichu")
    scorecard.add_argument("--output", required=True)

    compare = subparsers.add_parser("compare-scorecards", help="Compare baseline and candidate scorecards.")
    compare.add_argument("--baseline", required=True)
    compare.add_argument("--candidate", required=True)
    compare.add_argument("--output", required=True)
    compare.add_argument("--aggregate-min-delta", type=float, default=0.0)
    compare.add_argument("--max-case-drop", type=float, default=0.02)

    ensure_service = subparsers.add_parser(
        "ensure-taichu-service",
        help="Start/check local TaiChu service and verify auth/create-agent before live scoring.",
    )
    ensure_service.add_argument("--output", default="runs/taichu-service-ready.json")
    ensure_service.add_argument("--run-dir", default="runs/taichu-service-ready")
    ensure_service.add_argument("--base-url", default="http://127.0.0.1:3000/v1/agent")
    ensure_service.add_argument("--start-script", default="")
    ensure_service.add_argument("--build-script", default="")
    ensure_service.add_argument("--no-build-if-missing", action="store_true")
    ensure_service.add_argument("--force-restart", action="store_true")
    ensure_service.add_argument("--config-dir", default="")
    ensure_service.add_argument("--skills-root", default=r"D:\code\frames\TaiChu\skills\system")
    ensure_service.add_argument("--wait-seconds", type=int, default=60)
    ensure_service.add_argument("--user-id", default="eval-user")
    ensure_service.add_argument("--langfuse-project", default=r"D:\code\edd-project\taichu-langfuse-eval")
    ensure_service.add_argument("--prompt-id", default="zh-skill-app-management-query-clone-support")
    ensure_service.add_argument("--prompts", default="datasets/shared_agent_prompts.jsonl")
    ensure_service.add_argument("--prompt-timeout-seconds", type=int, default=45)
    ensure_service.add_argument("--prompt-smoke", action="store_true")
    ensure_service.add_argument(
        "--taichu-device-profile",
        choices=["cloud", "simulated_phone", "real_device"],
        default="cloud",
    )

    args = parser.parse_args(argv)

    if args.command == "preflight":
        result = run_preflight(
            taichu_repo=Path(args.taichu_repo),
            langfuse_project=Path(args.langfuse_project),
            promptfoo_project=Path(args.promptfoo_project),
            ragas_project=Path(args.ragas_project),
        )
        _write_json(Path(args.output), result)
        print(f"preflight written: {Path(args.output).resolve()}")
        return 0 if result["ok"] else 1

    if args.command == "diagnose-langfuse":
        output_dir = Path(args.output)
        result = diagnose_langfuse_results(Path(args.results), subject=args.subject)
        output_dir.mkdir(parents=True, exist_ok=True)
        _write_json(output_dir / "root-causes.json", result)
        (output_dir / "findings.md").write_text(result["markdown"], encoding="utf-8")
        print(f"diagnosis written: {output_dir.resolve()}")
        return 0

    if args.command == "deepeval-smoke":
        result = run_deepeval_smoke()
        _write_json(Path(args.output), result)
        print(f"deepeval smoke written: {Path(args.output).resolve()}")
        return 0 if result["ok"] or result["status"] == "skipped" else 1

    if args.command == "deepeval-langfuse-sample":
        result = run_deepeval_langfuse_sample(
            Path(args.results),
            subject=args.subject,
            limit=args.limit,
        )
        _write_json(Path(args.output), result)
        print(f"deepeval sample written: {Path(args.output).resolve()}")
        return 0 if result["ok"] or result["status"] == "skipped" else 1

    if args.command == "scorecard":
        result = build_langfuse_scorecard(Path(args.results), subject=args.subject)
        _write_json(Path(args.output), result)
        print(f"scorecard written: {Path(args.output).resolve()}")
        return 0

    if args.command == "compare-scorecards":
        baseline = json.loads(Path(args.baseline).read_text(encoding="utf-8"))
        candidate = json.loads(Path(args.candidate).read_text(encoding="utf-8"))
        result = compare_scorecards(
            baseline,
            candidate,
            aggregate_min_delta=args.aggregate_min_delta,
            max_case_drop=args.max_case_drop,
        )
        _write_json(Path(args.output), result)
        print(f"gate result written: {Path(args.output).resolve()}")
        return 0 if result["ok"] else 1

    if args.command == "ensure-taichu-service":
        start_script = Path(args.start_script) if args.start_script else None
        build_script = Path(args.build_script) if args.build_script else None
        config_dir = Path(args.config_dir) if args.config_dir else None
        skills_root = Path(args.skills_root) if args.skills_root else None
        result = ensure_taichu_service_ready(
            ServiceReadyOptions(
                base_url=args.base_url,
                run_dir=Path(args.run_dir),
                start_script=start_script,
                build_script=build_script,
                build_if_missing=not args.no_build_if_missing,
                force_restart=args.force_restart,
                config_dir=config_dir,
                skills_root=skills_root,
                wait_seconds=args.wait_seconds,
                user_id=args.user_id,
                langfuse_project=Path(args.langfuse_project),
                prompt_id=args.prompt_id,
                prompts=args.prompts,
                prompt_timeout_seconds=args.prompt_timeout_seconds,
                prompt_smoke=args.prompt_smoke,
                taichu_device_profile=args.taichu_device_profile,
            )
        )
        _write_json(Path(args.output), result)
        print(f"taichu service readiness written: {Path(args.output).resolve()}")
        return 0 if result["ok"] else 1

    raise AssertionError(f"unknown command: {args.command}")


def _write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
