from __future__ import annotations

import os
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path

from .cases import EvalCase
from .config import EvalConfig


@dataclass(frozen=True)
class CommandResult:
    case_id: str
    command: str
    cwd: str
    exit_code: int
    stdout: str
    stderr: str
    duration_seconds: float
    timed_out: bool
    run_dir: Path


def run_case(case: EvalCase, config: EvalConfig) -> CommandResult:
    run_dir = config.run_root / case.id
    run_dir.mkdir(parents=True, exist_ok=True)

    values = {
        "project_root": str(config.project_root),
        "taichu_repo": str(config.taichu_repo),
        "openclaw_repo": str(config.openclaw_repo),
        "hermes_repo": str(config.hermes_repo),
        "opensquilla_repo": str(config.opensquilla_repo),
        "taichu_config": str(config.taichu_config),
        "run_dir": str(run_dir),
        "taichu_service_base_url": config.taichu_service_base_url,
        "taichu_service_token": config.taichu_service_token,
        "taichu_service_user_id": config.taichu_service_user_id,
        "taichu_service_device_id": config.taichu_service_device_id,
    }
    for subject, repo in config.subject_repos.items():
        values[f"{subject}_repo"] = str(repo)
    command = case.command.format(**values)
    cwd = case.cwd.format(**values)

    started = time.perf_counter()
    timed_out = False
    try:
        completed = subprocess.run(
            command,
            cwd=cwd,
            shell=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=case.timeout_seconds,
            env=_merged_env(config),
        )
        stdout = completed.stdout
        stderr = completed.stderr
        exit_code = _normalized_exit_code(completed.returncode, stdout, stderr)
    except subprocess.TimeoutExpired as exc:
        timed_out = True
        exit_code = 124
        stdout = _decode_timeout_output(exc.stdout)
        stderr = _decode_timeout_output(exc.stderr)
        stderr = f"{stderr}\nTimed out after {case.timeout_seconds} seconds.".strip()

    duration = time.perf_counter() - started
    result = CommandResult(
        case_id=case.id,
        command=command,
        cwd=cwd,
        exit_code=exit_code,
        stdout=stdout,
        stderr=stderr,
        duration_seconds=duration,
        timed_out=timed_out,
        run_dir=run_dir,
    )
    _write_run_artifacts(result)
    return result


def _merged_env(config: EvalConfig) -> dict[str, str]:
    env = dict(os.environ)
    env["TAICHU_REPO"] = str(config.taichu_repo)
    env["OPENCLAW_REPO"] = str(config.openclaw_repo)
    env["HERMES_REPO"] = str(config.hermes_repo)
    env["OPENSQUILLA_REPO"] = str(config.opensquilla_repo)
    env["TAICHU_CONFIG"] = str(config.taichu_config)
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    for subject, repo in config.subject_repos.items():
        env[f"EVAL_REPO_{subject.upper()}"] = str(repo)
    cargo_bin = Path.home() / ".cargo" / "bin"
    if cargo_bin.exists():
        current_path = env.get("PATH") or env.get("Path") or ""
        cargo_path = str(cargo_bin)
        if cargo_path.lower() not in current_path.lower():
            current_path = f"{cargo_path}{os.pathsep}{current_path}" if current_path else cargo_path
        env["PATH"] = current_path
        env["Path"] = current_path
    return env


def _decode_timeout_output(value: bytes | str | None) -> str:
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return value


def _write_run_artifacts(result: CommandResult) -> None:
    (result.run_dir / "stdout.log").write_text(result.stdout, encoding="utf-8")
    (result.run_dir / "stderr.log").write_text(result.stderr, encoding="utf-8")
    (result.run_dir / "command.txt").write_text(
        f"cwd={result.cwd}\ncommand={result.command}\nexit_code={result.exit_code}\n",
        encoding="utf-8",
    )


def _normalized_exit_code(returncode: int, stdout: str, stderr: str) -> int:
    if returncode != 0:
        return returncode
    cargo_failed = (
        "error: could not compile " in stderr
        or "error: failed to run custom build command" in stderr
        or "error: linking with " in stderr
    )
    if cargo_failed:
        return 1
    return 0
