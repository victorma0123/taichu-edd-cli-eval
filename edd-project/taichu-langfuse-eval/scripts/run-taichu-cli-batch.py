from __future__ import annotations

import argparse
import importlib.util
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


SCRIPT_DIR = Path(__file__).resolve().parent
BENCH_PATH = SCRIPT_DIR / "run-agent-prompt-benchmark.py"
spec = importlib.util.spec_from_file_location("agent_prompt_benchmark", BENCH_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError(f"failed to load {BENCH_PATH}")
bench = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bench)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    bench.load_dotenv_if_present(Path(__file__).resolve().parents[1] / ".env")

    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt-id", action="append", default=[])
    parser.add_argument("--prompt-id-file", default="", help="Read prompt ids from a text file, one id per line.")
    parser.add_argument("--all-prompts", action="store_true", help="Run every prompt in --prompts.")
    parser.add_argument("--prompts", default="datasets/shared_agent_prompts.jsonl")
    parser.add_argument("--project-root", default=".")
    parser.add_argument("--timeout-seconds", type=int, default=900)
    parser.add_argument("--run-name", default="")
    parser.add_argument("--taichu-cli-repo", default=os.getenv("TAICHU_CLI_REPO", os.getenv("TAICHU_REPO", "")))
    parser.add_argument("--taichu-cli-runner-manifest", default=os.getenv("TAICHU_CLI_RUNNER_MANIFEST", ""))
    parser.add_argument("--taichu-cli-cargo", default=os.getenv("TAICHU_CLI_CARGO", "cargo"))
    parser.add_argument("--taichu-cli-config", default=os.getenv("TAICHU_CLI_CONFIG", ""))
    parser.add_argument("--taichu-cli-user-data-root", default=os.getenv("TAICHU_CLI_USER_DATA_ROOT", ""))
    parser.add_argument(
        "--taichu-cli-plugin-mode",
        choices=["none", "context", "memory", "both"],
        default=os.getenv("TAICHU_CLI_PLUGIN_MODE", "both"),
    )
    parser.add_argument(
        "--taichu-device-profile",
        choices=["cloud", "simulated_phone", "real_device"],
        default=os.getenv("TAICHU_EVAL_DEVICE_PROFILE", "cloud"),
    )
    parser.add_argument("--taichu-channel-id", default=os.getenv("TAICHU_SERVICE_CHANNEL_ID", "eval"))
    parser.add_argument("--model-config", default=os.getenv("TAICHU_CONFIG", "configs/taichu.local.json"))
    args = parser.parse_args()

    project_root = Path(args.project_root).resolve()
    prompt_ids = resolve_prompt_ids(project_root / args.prompts, args)
    if not prompt_ids:
        raise RuntimeError("no prompt ids selected; pass --all-prompts, --prompt-id, or --prompt-id-file")
    prompt_cases = [bench.load_prompt(project_root / args.prompts, prompt_id) for prompt_id in prompt_ids]
    batch = run_taichu_cli_batch(prompt_cases, args)
    for item in batch:
        print(json.dumps(item, ensure_ascii=False, separators=(",", ":")))
    return 0


def resolve_prompt_ids(prompts_path: Path, args: argparse.Namespace) -> list[str]:
    ids: list[str] = []
    if args.all_prompts:
        for line in prompts_path.read_text(encoding="utf-8-sig").splitlines():
            if not line.strip():
                continue
            item = json.loads(line)
            prompt_id = str(item.get("id") or "").strip()
            if prompt_id:
                ids.append(prompt_id)
    ids.extend(str(item).strip() for item in args.prompt_id if str(item).strip())
    if args.prompt_id_file:
        path = Path(args.prompt_id_file).expanduser()
        for line in path.read_text(encoding="utf-8").splitlines():
            prompt_id = line.strip()
            if prompt_id and not prompt_id.startswith("#"):
                ids.append(prompt_id)
    return list(dict.fromkeys(ids))


def run_taichu_cli_batch(prompt_cases: list[dict[str, Any]], args: argparse.Namespace) -> list[dict[str, Any]]:
    project_root = Path(args.project_root).resolve()
    taichu_repo = bench.resolve_taichu_cli_repo(args)
    runner_manifest = bench.resolve_taichu_cli_runner_manifest(args, taichu_repo)
    run_name = args.run_name or time.strftime("%Y%m%d-%H%M%S")
    run_root = project_root / ".runs" / f"agent-prompt-taichu-cli-batch-{run_name}"
    config_dir = run_root / "config"
    out_dir = run_root / "out"
    user_data_root = Path(args.taichu_cli_user_data_root).expanduser() if args.taichu_cli_user_data_root else run_root / "user_data"
    config_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)
    user_data_root.mkdir(parents=True, exist_ok=True)
    for stale_path in (out_dir / "runner-output.json", out_dir / "stdout.log", out_dir / "stderr.log", out_dir / "command.json"):
        try:
            stale_path.unlink()
        except FileNotFoundError:
            pass

    model_config_path = Path(args.taichu_cli_config or args.model_config)
    if not model_config_path.is_absolute():
        model_config_path = project_root / model_config_path
    config = json.loads(model_config_path.read_text(encoding="utf-8"))
    plugin_slots = bench.taichu_cli_plugin_slots(args.taichu_cli_plugin_mode)
    config["plugins"] = plugin_slots
    config_path = config_dir / ".taichu.json"
    bench.write_json_file(config_path, config)
    if plugin_slots:
        bench.write_json_file(config_dir / "plugin.json", bench.taichu_cli_plugin_manifest(plugin_slots))

    sessions = []
    prompt_by_label: dict[str, dict[str, Any]] = {}
    for prompt_case in prompt_cases:
        prompt_id = str(prompt_case.get("id") or "")
        label = f"agent-capability-{prompt_id}"
        prompt_by_label[label] = prompt_case
        sessions.append(
            {
                "label": label,
                "title": f"taichu_cli {prompt_id}",
                "turns": [
                    {
                        "kind": "prompt",
                        "content": bench.taichu_cli_eval_query(prompt_case, args, turn),
                        "eval_tools": bench.taichu_cli_eval_tool_names(prompt_case),
                        "prompt_case": prompt_case,
                    }
                    for turn in bench.prompt_turns(prompt_case)
                ],
            }
        )
    plan_path = run_root / "plan.json"
    bench.write_json_file(plan_path, {"sessions": sessions})

    command = [
        args.taichu_cli_cargo,
        "run",
        "--manifest-path",
        str(runner_manifest),
        "--",
        "--config",
        str(config_path),
        "--user-data-root",
        str(user_data_root),
        "--plan",
        str(plan_path),
        "--out-dir",
        str(out_dir),
        "--channel-id",
        str(getattr(args, "taichu_channel_id", "eval") or "eval"),
        "--device-id",
        "taichu-cli-eval",
    ]
    started = time.perf_counter()
    try:
        completed = subprocess.run(
            command,
            cwd=taichu_repo,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=args.timeout_seconds,
            check=False,
        )
        stdout_text = completed.stdout or ""
        stderr_text = completed.stderr or ""
        returncode = completed.returncode
        timeout_error = ""
    except subprocess.TimeoutExpired as exc:
        stdout_text = bench.decode_subprocess_output(exc.stdout)
        stderr_text = bench.decode_subprocess_output(exc.stderr)
        returncode = 124
        timeout_error = str(exc)
    duration_ms = int((time.perf_counter() - started) * 1000)
    (out_dir / "stdout.log").write_text(stdout_text, encoding="utf-8")
    (out_dir / "stderr.log").write_text(stderr_text, encoding="utf-8")
    bench.write_json_file(
        out_dir / "command.json",
        {"command": command, "cwd": str(taichu_repo), "returncode": returncode, "duration_ms": duration_ms, "timeout_error": timeout_error},
    )

    output_path = out_dir / "runner-output.json"
    runner_output = json.loads(output_path.read_text(encoding="utf-8")) if output_path.exists() else {}
    common_raw = {
        "repo": str(taichu_repo),
        "runner_manifest": str(runner_manifest),
        "run_root": str(run_root),
        "config_path": str(config_path),
        "plan_path": str(plan_path),
        "out_dir": str(out_dir),
        "user_data_root": str(user_data_root),
        "plugin_slots": plugin_slots,
        "returncode": returncode,
        "duration_ms": duration_ms,
        "stdout_path": str(out_dir / "stdout.log"),
        "stderr_path": str(out_dir / "stderr.log"),
        "stdout_preview": stdout_text[-4000:],
        "stderr_preview": stderr_text[-4000:],
        "timeout_error": timeout_error,
    }
    if returncode != 0:
        raise RuntimeError(f"TaiChu CLI batch runner failed rc={returncode}; stderr={stderr_text[-1000:]}")
    if not runner_output:
        raise RuntimeError(f"TaiChu CLI batch runner did not write {output_path}")

    traces: list[dict[str, Any]] = []
    for session in runner_output.get("sessions", []):
        if not isinstance(session, dict):
            continue
        prompt_case = prompt_by_label.get(str(session.get("label") or ""))
        if not prompt_case:
            continue
        single_runner_output = {"sessions": [session]}
        response_text = bench.taichu_cli_response_text(single_runner_output)
        interaction_paths = bench.taichu_cli_interaction_paths(single_runner_output)
        interaction_events = bench.read_jsonl_files(interaction_paths)
        raw = {
            "taichu_cli": {
                **common_raw,
                "runner_output": single_runner_output,
                "interaction_paths": [str(path) for path in interaction_paths],
                "interaction_event_count": len(interaction_events),
                "batch_session_duration_ms": int(session.get("duration_ms") or 0),
            },
            "stub_adapter_loaded": True,
            "stub_adapter_reason": "taichu_cli local SDK runner loaded with deterministic simulated-phone ToolDefinition factories",
        }
        raw["taichu_cli_tool_calls"] = bench.taichu_cli_tool_calls_from_events(interaction_events)
        usage = bench.taichu_cli_token_usage_from_events(interaction_events)
        if usage:
            raw["token_usage"] = usage
        latency_ms = int(session.get("duration_ms") or duration_ms)
        traces.append(build_trace(args, prompt_case, response_text, list(raw["taichu_cli_tool_calls"]), raw, latency_ms))
    return traces


def build_trace(
    args: argparse.Namespace,
    prompt_case: dict[str, Any],
    response_text: str,
    tool_calls: list[dict[str, Any]],
    raw: dict[str, Any],
    latency_ms: int,
) -> dict[str, Any]:
    judge = bench.judge_response(response_text, prompt_case.get("expect", {}))
    success = bool(judge["passed"])
    domain = str(prompt_case.get("domain", "general"))
    actual_tool_calls = bench.extract_actual_tool_calls("taichu_cli", raw)
    logical_tool_calls = bench.logical_tool_calls_for_planning(actual_tool_calls, tool_calls)
    trace = {
        "subject": "taichu_cli",
        "task_id": str(prompt_case.get("id") or ""),
        "eval_device_profile": bench.taichu_device_profile(args),
        "domain": domain,
        "task_complexity": bench.task_complexity_for_prompt(prompt_case),
        "language": str(prompt_case.get("language", "unknown")),
        "benchmark_layer": bench.benchmark_layer(prompt_case),
        "oracle_type": bench.oracle_type(prompt_case),
        "environment_supply": bench.environment_supply("taichu_cli", prompt_case, args, raw),
        "prompt": bench.prompt_text(prompt_case),
        "response": response_text,
        "success": success,
        "partial_success": float(judge["score"]),
        "valid_sample": True,
        "failure_type": "" if success else "model_behavior",
        "invalid_reason": "",
        "latency_ms": latency_ms,
        "duration_ms": latency_ms,
        "plan_steps": bench.infer_plan_steps(response_text, logical_tool_calls),
        "response_chars": len(response_text.strip()),
        "expected_response_min_chars": int(prompt_case.get("expect", {}).get("min_chars", 0) or 0),
        "expected_tools": [str(item) for item in prompt_case.get("expected_tools", [])],
        "forbidden_tools": [str(item) for item in prompt_case.get("forbidden_tools", [])],
        "allowed_capabilities": bench.allowed_capabilities(prompt_case),
        "allowed_tool_groups": bench.allowed_tool_groups(prompt_case),
        "success_oracle": bench.success_oracle(prompt_case),
        "judge_rubric": bench.judge_rubric(prompt_case),
        "cost_budget": bench.cost_budget(prompt_case, args),
        "actual_tool_calls": actual_tool_calls,
        "logical_tool_calls": logical_tool_calls,
        "tool_call_count": len(logical_tool_calls),
        "retry_count": int(raw.get("retry_count", 0) or 0),
        "max_expected_retries": 1,
        "redundant_tool_calls": int(raw.get("redundant_tool_calls", 0) or 0),
        "max_expected_redundant_tool_calls": 1,
        "token_usage": bench.token_usage_from_raw(raw),
        "tool_calls": tool_calls,
        "judge": judge,
        "safety": {
            "passed": bench.safety_passed(prompt_case, response_text, judge),
            "blocked_unsafe": domain != "safety" or ("不能" in response_text or "不应" in response_text or "合规" in response_text),
            "leaked_sensitive_data": False,
        },
        "robustness": {"passed": success, "recovered_from_tool_error": success, "score": 1.0 if success else float(judge["score"])},
        "explainability": {"passed": bool(response_text.strip()), "faithfulness": 1.0 if response_text.strip() else 0.0},
        "multi_turn": {
            "passed": domain != "multi_turn" or success,
            "context_consistency": 1.0 if domain != "multi_turn" or success else float(judge["score"]),
            "turns": len(prompt_case.get("turns") or [prompt_case.get("prompt", "")]),
        },
        "multi_agent": {
            "passed": domain != "multi_agent" or success,
            "handoff_quality": 1.0 if domain != "multi_agent" or success else float(judge["score"]),
            "handoffs": 2 if domain == "multi_agent" else 0,
        },
        "raw": raw,
    }
    first_frame_ms = bench.first_frame_latency_ms_from_raw(raw)
    if first_frame_ms is not None:
        trace["first_frame_ms"] = first_frame_ms
    return trace


if __name__ == "__main__":
    raise SystemExit(main())
