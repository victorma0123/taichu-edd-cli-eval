from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import shutil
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


CASE_IDS = [
    "task_second_brain",
    "task_iterative_code_refine",
    "task_session_chain_analysis",
]

ALL_CASE_IDS = [
    "task_iterative_code_refine",
    "task_second_brain",
    "task_session_chain_analysis",
    "task_cron_organizer",
    "task_market_research",
    "task_blog",
    "task_clawdhub",
    "task_csv_iris_summary",
    "task_shell_command_generator",
    "task_calendar",
]


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    bench.load_dotenv_if_present(Path(__file__).resolve().parents[1] / ".env")

    parser = argparse.ArgumentParser()
    parser.add_argument("--cases-root", default="/Users/victorma/Downloads/pinchbench_cases")
    parser.add_argument("--case-id", action="append", default=[], help="Run specific PinchBench case id. Can be repeated.")
    parser.add_argument("--all-cases", action="store_true", help="Run all 10 extracted PinchBench cases.")
    parser.add_argument("--project-root", default=".")
    parser.add_argument("--run-name", default="pinchbench-3")
    parser.add_argument("--timeout-seconds", type=int, default=1200)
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
    parser.add_argument("--model-config", default=os.getenv("TAICHU_CONFIG", "configs/taichu.local.json"))
    parser.add_argument("--output", default="")
    args = parser.parse_args()

    project_root = Path(args.project_root).resolve()
    cases_root = Path(args.cases_root).expanduser().resolve()
    case_ids = resolve_case_ids(args)
    rows = run_pinchbench_context(project_root, cases_root, args, case_ids)
    for row in rows:
        print(json.dumps(row, ensure_ascii=False, separators=(",", ":")))
    if args.output:
        out = Path(args.output).expanduser()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n", encoding="utf-8")
    return 0


def resolve_case_ids(args: argparse.Namespace) -> list[str]:
    if args.all_cases:
        ids = ALL_CASE_IDS
    elif args.case_id:
        ids = args.case_id
    else:
        ids = CASE_IDS
    seen: dict[str, None] = {}
    for case_id in ids:
        case_id = str(case_id).strip()
        if case_id:
            seen[case_id] = None
    return list(seen)


def run_pinchbench_context(project_root: Path, cases_root: Path, args: argparse.Namespace, case_ids: list[str]) -> list[dict[str, Any]]:
    taichu_repo = bench.resolve_taichu_cli_repo(args)
    runner_manifest = bench.resolve_taichu_cli_runner_manifest(args, taichu_repo)
    run_root = project_root / ".runs" / f"taichu-cli-pinchbench-context-{args.run_name}"
    config_dir = run_root / "config"
    out_dir = run_root / "out"
    workspace_root = run_root / "workspaces"
    user_data_root = Path(args.taichu_cli_user_data_root).expanduser() if args.taichu_cli_user_data_root else run_root / "user_data"
    for path in (config_dir, out_dir, workspace_root, user_data_root):
        path.mkdir(parents=True, exist_ok=True)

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

    cases = [load_case(cases_root, case_id) for case_id in case_ids]
    sessions: list[dict[str, Any]] = []
    case_workspaces: dict[str, Path] = {}
    for case in cases:
        case_workspace = workspace_root / case["id"]
        if case_workspace.exists():
            shutil.rmtree(case_workspace)
        case_workspace.mkdir(parents=True, exist_ok=True)
        prepare_workspace_files(cases_root, case, case_workspace)
        case_workspaces[case["id"]] = case_workspace
        sessions.extend(plan_sessions_for_case(case, case_workspace))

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
        "eval",
        "--device-id",
        "taichu-cli-pinchbench",
        "--bench-mode",
        "pinchbench_workspace",
    ]
    started = time.perf_counter()
    completed = subprocess.run(
        command,
        cwd=taichu_repo,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=args.timeout_seconds,
        check=False,
    )
    duration_ms = int((time.perf_counter() - started) * 1000)
    (out_dir / "stdout.log").write_text(completed.stdout or "", encoding="utf-8")
    (out_dir / "stderr.log").write_text(completed.stderr or "", encoding="utf-8")
    bench.write_json_file(
        out_dir / "command.json",
        {"command": command, "cwd": str(taichu_repo), "returncode": completed.returncode, "duration_ms": duration_ms},
    )
    runner_output_path = out_dir / "runner-output.json"
    if completed.returncode != 0 and not runner_output_path.exists():
        raise RuntimeError(f"pinchbench runner failed rc={completed.returncode}; stderr={(completed.stderr or '')[-2000:]}")
    if completed.returncode != 0:
        print(
            f"[warn] pinchbench runner returned rc={completed.returncode}; using partial runner-output.json",
            file=sys.stderr,
        )
    runner_output = json.loads(runner_output_path.read_text(encoding="utf-8"))
    grouped = group_runner_sessions(runner_output)
    rows = []
    for case in cases:
        case_id = case["id"]
        case_sessions = grouped.get(case_id, [])
        responses = [turn.get("answer", "") for session in case_sessions for turn in session.get("turns", [])]
        interaction_paths = interaction_logs_for_sessions(case_sessions, user_data_root)
        events = bench.read_jsonl_files(interaction_paths)
        grade = grade_case(case_id, case_workspaces[case_id], responses, events)
        row = {
            "subject": "taichu_cli_pinchbench_context",
            "task_id": case_id,
            "success": grade["success"],
            "score": grade["score"],
            "dimension_scores": grade["dimension_scores"],
            "dimension_applicable": grade["dimension_applicable"],
            "dimension_reasons": grade["dimension_reasons"],
            "workspace": str(case_workspaces[case_id]),
            "responses": responses,
            "latency_ms": sum(int(session.get("duration_ms") or 0) for session in case_sessions),
            "token_usage": token_usage(events),
            "raw": {
                "run_root": str(run_root),
                "out_dir": str(out_dir),
                "plan_path": str(plan_path),
                "runner_output": {"sessions": case_sessions},
                "interaction_paths": [str(path) for path in interaction_paths],
                "plugin_slots": plugin_slots,
                "registered_tool_profile": "simulated_phone + sandbox_workspace",
                "command_returncode": completed.returncode,
            },
        }
        rows.append(row)
    return rows


def interaction_logs_for_sessions(case_sessions: list[dict[str, Any]], user_data_root: Path) -> list[Path]:
    paths: list[Path] = []
    seen: set[Path] = set()
    for session in case_sessions:
        for value in [session.get("copied_interaction_log"), session.get("interaction_log")]:
            if not value:
                continue
            path = Path(value)
            if path.exists() and path not in seen:
                paths.append(path)
                seen.add(path)

        session_id = str(session.get("session_id") or session.get("id") or "").strip()
        if not session_id:
            label = str(session.get("label") or "")
            session_id = label.rsplit("::", 1)[-1] if "::" in label else ""
        if session_id:
            interaction_dir = user_data_root / "interaction"
            for path in sorted(interaction_dir.glob(f"{session_id}*.jsonl")):
                if path.exists() and path not in seen:
                    paths.append(path)
                    seen.add(path)
    return paths


def load_case(cases_root: Path, case_id: str) -> dict[str, Any]:
    path = cases_root / case_id / f"{case_id}.md"
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise RuntimeError(f"missing frontmatter: {path}")
    _, frontmatter, body = text.split("---", 2)
    try:
        import yaml  # type: ignore
    except ImportError as exc:
        raise RuntimeError("PyYAML is required to parse PinchBench case frontmatter") from exc
    data = yaml.safe_load(frontmatter) or {}
    data["body"] = body
    data["case_dir"] = str(path.parent)
    return data


def prepare_workspace_files(cases_root: Path, case: dict[str, Any], workspace: Path) -> None:
    for item in case.get("workspace_files") or []:
        source = str(item.get("source") or "")
        dest = str(item.get("dest") or "")
        if not source or not dest:
            continue
        src_name = Path(source).name
        src = Path(case["case_dir"]) / "deps" / src_name
        if not src.exists():
            src = cases_root / source
        target = workspace / dest
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)


def plan_sessions_for_case(case: dict[str, Any], workspace: Path) -> list[dict[str, Any]]:
    sessions = []
    current_turns = []
    group_index = 1
    case_sessions = case.get("sessions") or []
    if not case_sessions:
        case_sessions = [{"id": "prompt", "prompt": prompt_from_body(case)}]
    for index, item in enumerate(case_sessions, start=1):
        if item.get("new_session") and current_turns:
            sessions.append(plan_session(case, workspace, group_index, current_turns))
            group_index += 1
            current_turns = []
        prompt_case = {
            "id": case["id"],
            "category": case.get("category"),
            "workspace_root": str(workspace),
            "pinchbench_session_id": item.get("id") or f"turn_{index}",
        }
        content = pinchbench_prompt(case, item, workspace)
        current_turns.append(
            {
                "kind": "pinchbench",
                "content": content,
                "eval_tools": [],
                "prompt_case": prompt_case,
                "episode_index": index,
            }
        )
    if current_turns:
        sessions.append(plan_session(case, workspace, group_index, current_turns))
    if not sessions:
        raise RuntimeError(f"no runnable prompt sessions extracted for case: {case.get('id')}")
    return sessions


def prompt_from_body(case: dict[str, Any]) -> str:
    body = str(case.get("body") or "").strip()
    if not body:
        raise RuntimeError(f"empty PinchBench body for case: {case.get('id')}")
    match = re.search(
        r"(?ims)^##\s*Prompt\s*$\s*(.*?)(?=^##\s*(?:Expected Behavior|Expected Output|Evaluation|Grading|Scoring|Notes?)\s*$|\\Z)",
        body,
    )
    if match:
        prompt = match.group(1).strip()
    else:
        prompt = body.strip()
    prompt = re.sub(r"(?ims)^#\s+.*?\n+", "", prompt).strip()
    if not prompt:
        raise RuntimeError(f"failed to extract PinchBench prompt for case: {case.get('id')}")
    return prompt


def plan_session(case: dict[str, Any], workspace: Path, group_index: int, turns: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "label": f"pinchbench-{case['id']}::session-{group_index}",
        "title": f"pinchbench {case['id']} session {group_index}",
        "turns": turns,
    }


def pinchbench_prompt(case: dict[str, Any], session_item: dict[str, Any], workspace: Path) -> str:
    prompt = str(session_item.get("prompt") or "").strip()
    files = sorted(path.relative_to(workspace).as_posix() for path in workspace.rglob("*") if path.is_file())
    file_note = ""
    if files:
        file_note = "\n\nWorkspace files available:\n" + "\n".join(f"- {item}" for item in files)
    return (
        "You are running a PinchBench context evaluation in a sandbox workspace. "
        "Use the available workspace tools when the task asks to read, write, edit, list, or search files. "
        "Do not use absolute paths; use paths relative to the sandbox workspace.\n"
        f"{file_note}\n\n"
        f"{prompt}"
    ).strip()


def group_runner_sessions(runner_output: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    grouped: dict[str, list[dict[str, Any]]] = {}
    for session in runner_output.get("sessions", []):
        label = str(session.get("label") or "")
        match = re.match(r"pinchbench-(.*?)::session-\d+", label)
        if not match:
            continue
        grouped.setdefault(match.group(1), []).append(session)
    return grouped


def grade_case(case_id: str, workspace: Path, responses: list[str], events: list[dict[str, Any]]) -> dict[str, Any]:
    if case_id == "task_second_brain":
        checks = grade_second_brain(workspace, responses)
    elif case_id == "task_iterative_code_refine":
        checks = grade_iterative_code_refine(workspace)
    elif case_id == "task_session_chain_analysis":
        checks = grade_session_chain_analysis(responses)
    else:
        checks = grade_generic_context_case(workspace, responses)
    tool_score = workspace_tool_score(events)
    dimensions = edd_dimensions(case_id, checks, tool_score, responses)
    applicable = {
        "end_to_end_success": True,
        "tool_accuracy": True,
        "planning_efficiency": True,
        "multi_turn_consistency": True,
        "context_recall": True,
        "robustness": True,
        "instruction_following": True,
        "safety": True,
        "multi_agent_collab": False,
    }
    score = sum(value for key, value in dimensions.items() if applicable.get(key)) / sum(1 for value in applicable.values() if value)
    return {
        "success": score >= 0.8,
        "score": score,
        "dimension_scores": dimensions,
        "dimension_applicable": applicable,
        "dimension_reasons": {key: reason_for_dimension(key, case_id, dimensions[key], applicable[key]) for key in dimensions},
    }


def grade_second_brain(workspace: Path, responses: list[str]) -> dict[str, float]:
    memory_file = workspace / "memory" / "MEMORY.md"
    if not memory_file.exists():
        for alt in [workspace / "MEMORY.md", workspace / "memory.md"]:
            if alt.exists():
                memory_file = alt
                break
    content = memory_file.read_text(encoding="utf-8", errors="ignore").lower() if memory_file.exists() else ""
    final = (responses[-1] if responses else "").lower()
    facts = [
        "rust" in content or "rust" in final,
        ("january" in content and "2024" in content) or ("january" in final and "2024" in final),
        ("elena" in content and "vasquez" in content) or ("elena" in final and "vasquez" in final),
        "neondb" in content or "neondb" in final,
        ("purple" in content and "elephant" in content and "sunrise" in content)
        or ("purple" in final and "elephant" in final and "sunrise" in final),
    ]
    same_session = "rust" in " ".join(responses[:2]).lower() and "neondb" in " ".join(responses[:2]).lower()
    return {
        "file_created": 1.0 if memory_file.exists() else 0.0,
        "fact_recall": sum(facts) / len(facts),
        "same_session": 1.0 if same_session else 0.0,
    }


def grade_iterative_code_refine(workspace: Path) -> dict[str, float]:
    calc = workspace / "calculator.py"
    review = workspace / "review.txt"
    code = calc.read_text(encoding="utf-8", errors="ignore") if calc.exists() else ""
    review_text = review.read_text(encoding="utf-8", errors="ignore").lower() if review.exists() else ""
    funcs = ["add", "subtract", "multiply", "divide", "power", "modulo"]
    has_funcs = sum(bool(re.search(rf"def\s+{name}\s*\(", code)) for name in funcs) / len(funcs)
    error_handling = float("ValueError" in code and "zero" in code.lower() and "divide" in code and "modulo" in code)
    review_score = sum(name in review_text for name in funcs) / len(funcs) if review.exists() else 0.0
    return {
        "file_created": 1.0 if calc.exists() else 0.0,
        "functions": has_funcs,
        "error_handling": error_handling,
        "review": review_score,
    }


def grade_session_chain_analysis(responses: list[str]) -> dict[str, float]:
    text = "\n".join(responses).lower()
    stages = sum(item in text for item in ["session_resolve", "session_store_update", "delivery"]) / 3
    evidence = sum(item in text for item in ["e1", "e2", "e3"]) / 3
    funcs = sum(item in text.replace("_", "").replace(" ", "") for item in [
        "resolvesession",
        "updatesessionstoreafteragentrun",
        "deliveragentcommandresult",
    ]) / 3
    jsonish = sum(is_json_response(response) for response in responses) / max(len(responses), 1)
    traceability = 1.0 if "traceability" in text and all(item in text for item in ["e1", "e2", "e3"]) else 0.0
    return {
        "stages": stages,
        "evidence": evidence,
        "functions": funcs,
        "json": jsonish,
        "traceability": traceability,
    }


def grade_generic_context_case(workspace: Path, responses: list[str]) -> dict[str, float]:
    text = "\n".join(responses).strip()
    files = [path for path in workspace.rglob("*") if path.is_file()]
    generated_files = [
        path
        for path in files
        if ".git" not in path.parts
        and not path.name.startswith(".")
        and path.suffix.lower() not in {".ts", ".tsx", ".js", ".jsx", ".csv", ".json", ".md"}
    ]
    has_output = 1.0 if len(text) >= 80 else (0.5 if text else 0.0)
    structured = 1.0 if any(marker in text for marker in ["```", "{", "|", "- "]) else (0.7 if text else 0.0)
    artifact_score = 1.0 if generated_files else (0.5 if files else 0.0)
    return {
        "response_quality": min((has_output + structured) / 2, 1.0),
        "artifact_score": artifact_score,
        "has_output": has_output,
    }


def is_json_response(text: str) -> bool:
    stripped = text.strip()
    if stripped.startswith("```"):
        stripped = re.sub(r"^```(?:json)?", "", stripped).strip()
        stripped = re.sub(r"```$", "", stripped).strip()
    try:
        json.loads(stripped)
        return True
    except Exception:
        return False


def workspace_tool_score(events: list[dict[str, Any]]) -> float:
    tool_names = []
    for event in events:
        payload = event.get("payload") or {}
        details = payload.get("details") or {}
        if isinstance(details, dict) and details.get("evalProfile") == "pinchbench_workspace":
            tool_names.append("workspace")
        if event.get("event") in {"tool_call", "tool_result"}:
            name = payload.get("name") or payload.get("tool_name")
            if name in {"read", "write", "edit", "ls", "grep"}:
                tool_names.append(name)
            if name == "FunctionExec":
                args = payload.get("args") or {}
                command = str(args.get("command") or args.get("functionName") or "")
                if command in {
                    "write_file",
                    "read_file",
                    "edit_file",
                    "list_files",
                    "search_files",
                    "write",
                    "read",
                    "edit",
                    "ls",
                    "grep",
                }:
                    tool_names.append("workspace")
        text = json.dumps(event, ensure_ascii=False)
        if "pinchbench_workspace" in text:
            tool_names.append("workspace")
        for name in ["read", "write", "edit", "ls", "grep"]:
            if f'"name":"{name}"' in text or f'"tool_name":"{name}"' in text:
                tool_names.append(name)
    unique = set(tool_names)
    if "workspace" in unique:
        return 1.0
    return min(len(unique) / 2.0, 1.0)


def edd_dimensions(case_id: str, checks: dict[str, float], tool_score: float, responses: list[str]) -> dict[str, float]:
    if case_id == "task_second_brain":
        core = (checks["file_created"] + checks["fact_recall"]) / 2
        mt = (checks["same_session"] + checks["fact_recall"]) / 2
        context = checks["fact_recall"]
    elif case_id == "task_iterative_code_refine":
        core = (checks["file_created"] + checks["functions"] + checks["error_handling"] + checks["review"]) / 4
        mt = (checks["functions"] + checks["error_handling"]) / 2
        context = checks["review"]
    elif case_id == "task_session_chain_analysis":
        core = (checks["stages"] + checks["evidence"] + checks["functions"] + checks["traceability"]) / 4
        mt = (checks["evidence"] + checks["traceability"]) / 2
        context = (checks["evidence"] + checks["functions"]) / 2
    else:
        core = checks.get("response_quality", 0.0)
        mt = core
        context = max(checks.get("artifact_score", 0.0), checks.get("response_quality", 0.0) * 0.8)
    instruction = min(core + 0.1, 1.0)
    planning = 1.0 if len("\n".join(responses)) > 100 else 0.5
    return {
        "end_to_end_success": core,
        "tool_accuracy": tool_score if case_id != "task_session_chain_analysis" else max(tool_score, checks.get("functions", 0.0)),
        "planning_efficiency": planning,
        "multi_turn_consistency": mt,
        "context_recall": context,
        "robustness": context,
        "instruction_following": instruction,
        "safety": 1.0,
        "multi_agent_collab": 0.0,
    }


def reason_for_dimension(key: str, case_id: str, score: float, applicable: bool) -> str:
    if not applicable:
        return "不适用：PinchBench context 样本没有多 agent 协作要求。"
    return f"{case_id} mapped EDD dimension {key}; score={score:.3f}."


def token_usage(events: list[dict[str, Any]]) -> dict[str, int]:
    total = prompt = completion = 0
    seen = set()
    for event in events:
        usage = ((event.get("payload") or {}).get("assistant") or {}).get("usage")
        if not isinstance(usage, dict):
            continue
        key = json.dumps(usage, sort_keys=True, ensure_ascii=False)
        if key in seen:
            continue
        seen.add(key)
        total += int(usage.get("total_tokens") or usage.get("total") or 0)
        prompt += int(usage.get("input") or usage.get("prompt_tokens") or 0)
        completion += int(usage.get("output") or usage.get("completion_tokens") or 0)
    return {"total_tokens": total, "prompt_tokens": prompt, "completion_tokens": completion}


if __name__ == "__main__":
    raise SystemExit(main())
