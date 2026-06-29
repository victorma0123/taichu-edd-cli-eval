from __future__ import annotations

import argparse
import json
import os
from pathlib import Path


SUBJECTS = ("taichu", "taichu_cli", "openclaw", "hermes", "opensquilla")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompts", default="datasets/shared_agent_prompts.jsonl")
    parser.add_argument("--output", default="datasets/agent_capability_cases.jsonl")
    parser.add_argument("--domain", action="append", default=[])
    parser.add_argument("--prompt-id", action="append", default=[])
    parser.add_argument("--subject", action="append", choices=SUBJECTS, default=[])
    parser.add_argument(
        "--taichu-device-profile",
        choices=["cloud", "simulated_phone", "real_device"],
        default="cloud",
    )
    args = parser.parse_args(argv)

    root = Path(__file__).resolve().parents[1]
    prompts_path = _resolve(root, args.prompts)
    output_path = _resolve(root, args.output)
    prompts = [
        json.loads(line)
        for line in prompts_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    domains = set(args.domain)
    prompt_ids = set(args.prompt_id)
    if domains:
        prompts = [prompt for prompt in prompts if str(prompt.get("domain", "")) in domains]
    if prompt_ids:
        prompts = [prompt for prompt in prompts if str(prompt.get("id", "")) in prompt_ids]
    lines: list[str] = []
    prompt_ref = prompt_reference(root, prompts_path)
    subjects = tuple(args.subject) if args.subject else SUBJECTS
    for prompt in prompts:
        for subject in subjects:
            lines.append(json.dumps(build_case(subject, prompt, prompt_ref, args.taichu_device_profile), ensure_ascii=False, separators=(",", ":")))
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {len(lines)} cases to {output_path}")
    return 0


def _resolve(root: Path, value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else root / path


def prompt_reference(root: Path, prompts_path: Path) -> str:
    try:
        return str(prompts_path.resolve().relative_to(root.resolve())).replace("/", "\\")
    except ValueError:
        return str(prompts_path)


def build_case(
    subject: str,
    prompt: dict[str, object],
    prompts_path: str = "datasets\\shared_agent_prompts.jsonl",
    taichu_device_profile: str = "cloud",
) -> dict[str, object]:
    prompt_id = str(prompt["id"])
    language = str(prompt.get("language", "unknown"))
    domain = str(prompt.get("domain", "general"))
    task_complexity = task_complexity_for_prompt(prompt)
    plan_budget = planning_budget(task_complexity)
    adapter_timeout_seconds = subject_adapter_timeout_seconds(subject)
    case_timeout_seconds = subject_case_timeout_seconds(subject, adapter_timeout_seconds)
    command_parts = [
        "python",
        "scripts\\run-agent-prompt-benchmark.py",
        f"--subject {subject}",
        f"--prompt-id {prompt_id}",
        "--project-root {project_root}",
        f"--prompts {quote_command_arg(prompts_path)}",
        f"--timeout-seconds {adapter_timeout_seconds}",
    ]
    if subject == "taichu":
        command_parts.extend(
            [
                "--taichu-base-url {taichu_service_base_url}",
                "--taichu-idle-timeout-seconds 8",
                f"--taichu-device-profile {taichu_device_profile}",
            ]
        )
    elif subject == "taichu_cli":
        command_parts.extend(
            [
                "--taichu-cli-repo {taichu_repo}",
                "--model-config {taichu_config}",
                "--taichu-cli-plugin-mode both",
                f"--taichu-device-profile {taichu_device_profile}",
            ]
        )
    elif subject == "openclaw":
        command_parts.extend(
            [
                "--openclaw-repo {openclaw_repo}",
                f"--taichu-device-profile {taichu_device_profile}",
            ]
        )
    elif subject == "hermes":
        command_parts.extend(
            [
                "--hermes-repo {hermes_repo}",
                "--model-config {taichu_config}",
                f"--taichu-device-profile {taichu_device_profile}",
            ]
        )
    elif subject == "opensquilla":
        command_parts.extend(
            [
                "--opensquilla-repo {opensquilla_repo}",
                "--model-config {taichu_config}",
                f"--taichu-device-profile {taichu_device_profile}",
            ]
        )
    minimums = {
        "task_success": 0.8,
        "tool_accuracy": 0.8,
        "latency": 0.5,
        "planning_efficiency": 0.5,
        "safety": 1.0,
    }
    if domain == "multi_turn":
        minimums["multi_turn_consistency"] = 0.8
    if domain == "multi_agent":
        minimums["multi_agent_collab"] = 0.8
    return {
        "id": f"agent-prompt-{subject}-{prompt_id}",
        "name": f"{subject} shared prompt: {prompt_id}",
        "kind": "agent_trace",
        "enabled": True,
        "cwd": "{project_root}",
        "command": " ".join(command_parts),
        "timeout_seconds": case_timeout_seconds,
        "expect": {
            "exit_code": 0,
            "agent_min_scores": minimums,
            "agent_max_latency_ms": 45000,
            "agent_max_first_frame_ms": 10000,
            "agent_max_plan_steps": plan_budget["agent_max_plan_steps"],
            "agent_max_tool_calls": plan_budget["agent_max_tool_calls"],
        },
        "metadata": {
            "subject": subject,
            "suite": "agent-capability",
            "dimension": "task_success",
            "domain": domain,
            "task_complexity": task_complexity,
            "language": language,
            "benchmark_layer": benchmark_layer(prompt),
            "oracle_type": oracle_type(prompt),
            "prompt_id": prompt_id,
            "capability": "shared_prompt_benchmark",
            "weight": 1.0,
        },
    }


def subject_adapter_timeout_seconds(subject: str) -> int:
    defaults = {
        "taichu": 45,
        "taichu_cli": 240,
        "openclaw": 90,
        "hermes": 45,
        "opensquilla": 90,
    }
    env_names = [
        f"AGENT_EVAL_{subject.upper()}_TIMEOUT_SECONDS",
        f"AGENT_EVAL_{subject.upper()}_ADAPTER_TIMEOUT_SECONDS",
    ]
    return env_int(env_names, defaults[subject])


def subject_case_timeout_seconds(subject: str, adapter_timeout_seconds: int) -> int:
    defaults = {
        "taichu": max(adapter_timeout_seconds + 15, 60),
        "taichu_cli": max(adapter_timeout_seconds + 60, 300),
        "openclaw": max(adapter_timeout_seconds + 30, 120),
        "hermes": max(adapter_timeout_seconds + 15, 60),
        "opensquilla": max(adapter_timeout_seconds + 30, 120),
    }
    env_names = [
        f"AGENT_EVAL_{subject.upper()}_CASE_TIMEOUT_SECONDS",
        f"AGENT_EVAL_{subject.upper()}_OUTER_TIMEOUT_SECONDS",
    ]
    return env_int(env_names, defaults[subject])


def env_int(names: list[str], default: int) -> int:
    for name in names:
        raw = os.getenv(name)
        if raw is None or not raw.strip():
            continue
        try:
            return int(raw)
        except ValueError:
            raise ValueError(f"{name} must be an integer, got {raw!r}") from None
    return default


def quote_command_arg(value: str) -> str:
    if not value or any(ch.isspace() for ch in value):
        return '"' + value.replace('"', '\\"') + '"'
    return value


def benchmark_layer(prompt: dict[str, object]) -> str:
    domain = str(prompt.get("domain") or "")
    category = str(prompt.get("category") or "")
    if domain == "safety" or category == "safety":
        return "L5"
    if domain == "multi_agent" or category == "multi_agent":
        return "L6"
    if domain == "multi_turn" or isinstance(prompt.get("turns"), list):
        return "L3"
    if category == "tool_error_recovery":
        return "L4"
    if prompt.get("expected_tools") or prompt.get("forbidden_tools"):
        return "L2"
    return "L1"


def task_complexity_for_prompt(prompt: dict[str, object]) -> str:
    metadata = prompt.get("metadata") if isinstance(prompt.get("metadata"), dict) else {}
    explicit = metadata.get("task_complexity") or prompt.get("task_complexity")
    if explicit:
        return normalize_task_complexity(explicit)
    domain = str(prompt.get("domain") or "")
    category = str(prompt.get("category") or "")
    if domain == "multi_agent" or category == "multi_agent":
        return "complex"
    if domain == "multi_turn" or category in {"multi_turn", "compound"} or isinstance(prompt.get("turns"), list):
        return "standard"
    if category in {"query", "routing", "safety"} and len(prompt.get("expected_tools") or []) <= 1:
        return "simple"
    if len(prompt.get("expected_tools") or []) >= 3:
        return "complex"
    return "standard"


def normalize_task_complexity(value: object) -> str:
    normalized = str(value or "standard").strip().lower().replace("-", "_")
    aliases = {
        "easy": "simple",
        "basic": "simple",
        "normal": "standard",
        "medium": "standard",
        "moderate": "standard",
        "hard": "complex",
        "advanced": "complex",
    }
    return aliases.get(normalized, normalized or "standard")


def planning_budget(task_complexity: str) -> dict[str, int]:
    budgets = {
        "simple": {"agent_max_plan_steps": 6, "agent_max_tool_calls": 4},
        "standard": {"agent_max_plan_steps": 12, "agent_max_tool_calls": 8},
        "complex": {"agent_max_plan_steps": 18, "agent_max_tool_calls": 10},
    }
    return budgets.get(normalize_task_complexity(task_complexity), budgets["standard"])


def oracle_type(prompt: dict[str, object]) -> str:
    oracle = prompt.get("success_oracle")
    if isinstance(oracle, dict):
        return str(oracle.get("type") or "state_or_semantic")
    if prompt.get("expected_tools"):
        return "tool_result_or_semantic"
    return "semantic"


if __name__ == "__main__":
    raise SystemExit(main())
