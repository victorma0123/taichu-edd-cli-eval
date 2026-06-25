from __future__ import annotations

import base64
import hmac
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ServiceReadyOptions:
    base_url: str
    run_dir: Path
    start_script: Path | None = None
    build_script: Path | None = None
    build_if_missing: bool = True
    force_restart: bool = False
    config_dir: Path | None = None
    skills_root: Path | None = None
    wait_seconds: int = 60
    user_id: str = "eval-user"
    langfuse_project: Path = Path(r"D:\code\edd-project\taichu-langfuse-eval")
    prompt_id: str = "zh-skill-app-management-query-clone-support"
    prompts: str = "datasets/shared_agent_prompts.jsonl"
    prompt_timeout_seconds: int = 45
    prompt_smoke: bool = False
    taichu_device_profile: str = "cloud"


def ensure_taichu_service_ready(options: ServiceReadyOptions) -> dict[str, Any]:
    started_at = time.perf_counter()
    run_dir = options.run_dir.resolve()
    run_dir.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "ok": False,
        "service_ready": False,
        "prompt_smoke_ok": None,
        "failure_type": "",
        "base_url": options.base_url.rstrip("/"),
        "run_dir": str(run_dir),
        "python_executable": sys.executable,
        "module_path": __file__,
        "wsl_exe": _wsl_exe(),
        "taichu_device_profile": options.taichu_device_profile,
        "steps": [],
    }

    before = _health_check(options.base_url)
    result["steps"].append({"name": "health_before_start", **before})
    if options.force_restart:
        if options.start_script is None:
            result["failure_type"] = "force_restart_without_start_script"
            result["duration_ms"] = _elapsed_ms(started_at)
            return result
        restart_steps, restart = _prepare_and_start_service(options, start_step_name="force_restart_service")
        result["steps"].extend(restart_steps)
        if not restart["ok"]:
            result["failure_type"] = restart.get("failure_type") or "service_start_failed"
            result["duration_ms"] = _elapsed_ms(started_at)
            return result
    elif not before["ok"]:
        if options.start_script is None:
            result["failure_type"] = "health_failed"
            result["duration_ms"] = _elapsed_ms(started_at)
            return result
        start_steps, start = _prepare_and_start_service(options, start_step_name="start_service")
        result["steps"].extend(start_steps)
        if not start["ok"]:
            result["failure_type"] = start.get("failure_type") or "service_start_failed"
            result["duration_ms"] = _elapsed_ms(started_at)
            return result

    health = _wait_for_health(options.base_url, options.wait_seconds)
    result["steps"].append({"name": "health_after_start", **health})
    if not health["ok"]:
        result["failure_type"] = "health_failed"
        result["duration_ms"] = _elapsed_ms(started_at)
        return result

    token = _mint_token_from_config_dir(options.config_dir, options.user_id)
    auth_step = {
        "ok": bool(token),
        "source": "secret.yaml" if token else "",
        "config_dir": str(options.config_dir.resolve()) if options.config_dir else "",
        "token_redacted": bool(token),
    }
    result["steps"].append({"name": "mint_eval_jwt", **auth_step})
    if not token:
        result["failure_type"] = "auth_failed"
        result["duration_ms"] = _elapsed_ms(started_at)
        return result

    a_system_token = _a_system_token_from_config_dir(options.config_dir)
    a_system_step = {
        "ok": bool(a_system_token),
        "source": "secret.yaml" if a_system_token else "",
        "config_dir": str(options.config_dir.resolve()) if options.config_dir else "",
        "token_redacted": bool(a_system_token),
    }
    result["steps"].append({"name": "check_a_system_token", **a_system_step})
    if not a_system_token:
        result["failure_type"] = "a_system_auth_failed"
        result["duration_ms"] = _elapsed_ms(started_at)
        return result

    skills_step = _ensure_runtime_skills(options)
    result["steps"].append({"name": "ensure_runtime_skills", **skills_step})
    if not skills_step["ok"]:
        result["failure_type"] = skills_step.get("failure_type") or "runtime_skills_failed"
        result["duration_ms"] = _elapsed_ms(started_at)
        return result

    agent = _create_agent_smoke(options.base_url, token, options.user_id, run_dir)
    result["steps"].append({"name": "create_agent_smoke", **agent})
    if not agent["ok"]:
        restarted = False
        if _should_restart_after_agent_smoke_failure(agent) and options.start_script is not None:
            restart_steps, restart = _prepare_and_start_service(
                options,
                start_step_name="restart_service_after_agent_smoke_failure",
            )
            result["steps"].extend(restart_steps)
            restarted = bool(restart["ok"])
            if restart["ok"]:
                health_after_restart = _wait_for_health(options.base_url, options.wait_seconds)
                result["steps"].append({"name": "health_after_restart", **health_after_restart})
                if health_after_restart["ok"]:
                    agent = _create_agent_smoke(options.base_url, token, options.user_id, run_dir)
                    result["steps"].append({"name": "create_agent_smoke_after_restart", **agent})
        if not agent["ok"]:
            result["failure_type"] = "create_agent_failed_after_restart" if restarted else "create_agent_failed"
            result["duration_ms"] = _elapsed_ms(started_at)
            return result

    result["service_ready"] = True
    if options.prompt_smoke:
        smoke = _run_prompt_smoke(options, token, a_system_token)
        result["steps"].append({"name": "prompt_smoke", **smoke})
        result["prompt_smoke_ok"] = smoke["ok"]
        if not smoke["ok"]:
            result["failure_type"] = smoke.get("failure_type") or "prompt_smoke_failed"
            result["duration_ms"] = _elapsed_ms(started_at)
            return result

    result["ok"] = True
    result["failure_type"] = ""
    result["duration_ms"] = _elapsed_ms(started_at)
    return result


def _health_check(base_url: str) -> dict[str, Any]:
    candidates = _health_urls(base_url)
    checks: list[dict[str, Any]] = []
    for url in candidates:
        response = _request_json("GET", url, {}, None, timeout=10)
        checks.append(
            {
                "url": url,
                "status": response.get("status"),
                "ok": bool(response.get("ok")),
                "error": response.get("error", ""),
            }
        )
        if response.get("ok"):
            return {"ok": True, "checks": checks}
    return {"ok": False, "checks": checks}


def _wait_for_health(base_url: str, wait_seconds: int) -> dict[str, Any]:
    deadline = time.perf_counter() + max(1, wait_seconds)
    last = _health_check(base_url)
    while time.perf_counter() < deadline:
        if last["ok"]:
            return last
        time.sleep(2)
        last = _health_check(base_url)
    return last


def _health_urls(base_url: str) -> list[str]:
    base = base_url.rstrip("/")
    urls = [f"{base}/health"]
    parsed = urllib.parse.urlparse(base)
    if parsed.scheme and parsed.netloc:
        urls.append(f"{parsed.scheme}://{parsed.netloc}/health")
    output: list[str] = []
    seen: set[str] = set()
    for url in urls:
        if url not in seen:
            seen.add(url)
            output.append(url)
    return output


def _start_service(script: Path) -> dict[str, Any]:
    script = script.resolve()
    if not script.is_file():
        return {"ok": False, "error": f"start script not found: {script}"}
    if script.suffix.lower() == ".sh":
        proc = _run_wsl_script(script, timeout=120)
    elif script.suffix.lower() == ".ps1":
        proc = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                str(script),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )
    else:
        proc = subprocess.run(
            [str(script)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )
    return {
        "ok": proc.returncode == 0,
        "exit_code": proc.returncode,
        "stdout_tail": _tail(proc.stdout),
        "stderr_tail": _tail(proc.stderr),
    }


def _prepare_and_start_service(
    options: ServiceReadyOptions,
    *,
    start_step_name: str,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    steps: list[dict[str, Any]] = []
    if options.start_script is None:
        return steps, {"ok": False, "failure_type": "start_script_missing", "error": "start script is not configured"}

    artifact = _check_start_script_artifact(options.start_script)
    if artifact is not None:
        steps.append({"name": f"{start_step_name}_artifact_check", **artifact})
        if not artifact["ok"]:
            if (
                artifact.get("failure_type") == "build_artifact_missing"
                and options.build_if_missing
                and options.build_script is not None
            ):
                build = _build_service(options.build_script)
                steps.append({"name": f"{start_step_name}_build_if_missing", **build})
                if not build["ok"]:
                    return steps, {
                        "ok": False,
                        "failure_type": build.get("failure_type") or "build_failed",
                        "error": build.get("error", ""),
                        "build_script": str(options.build_script.resolve()),
                    }
                artifact_after_build = _check_start_script_artifact(options.start_script)
                if artifact_after_build is not None:
                    steps.append({"name": f"{start_step_name}_artifact_check_after_build", **artifact_after_build})
                    if not artifact_after_build["ok"]:
                        return steps, {
                            "ok": False,
                            "failure_type": artifact_after_build.get("failure_type") or "build_artifact_missing",
                            "error": artifact_after_build.get("error", ""),
                            "missing_binary": artifact_after_build.get("missing_binary", ""),
                        }
            else:
                return steps, {
                    "ok": False,
                    "failure_type": artifact.get("failure_type") or "start_artifact_failed",
                    "error": artifact.get("error", ""),
                    "missing_binary": artifact.get("missing_binary", ""),
                }

    start = _start_service(options.start_script)
    steps.append({"name": start_step_name, **start})
    return steps, start


def _check_start_script_artifact(script: Path) -> dict[str, Any] | None:
    if not script.is_file():
        return {"ok": False, "failure_type": "start_script_missing", "error": f"start script not found: {script}"}
    if script.suffix.lower() == ".ps1":
        return _check_powershell_start_script_artifact(script)
    if script.suffix.lower() != ".sh":
        return None
    text = script.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"(?m)^\s*BIN=(?:\"([^\"]+)\"|'([^']+)'|([^\s#]+))", text)
    if not match:
        return {"ok": True, "checked": False, "reason": "no BIN assignment found"}
    binary = next(group for group in match.groups() if group)
    if "$" in binary:
        return {"ok": True, "checked": False, "reason": f"dynamic BIN assignment skipped: {binary}"}
    exists = _wsl_test_path(binary, executable=True)
    if exists["ok"]:
        return {"ok": True, "checked": True, "binary": binary}
    return {
        "ok": False,
        "checked": True,
        "failure_type": "build_artifact_missing",
        "missing_binary": binary,
        "error": exists.get("error") or f"WSL binary is missing or not executable: {binary}",
        "wsl_exe": exists.get("wsl_exe", ""),
        "wsl_exit_code": exists.get("exit_code"),
        "stdout_tail": exists.get("stdout_tail", ""),
        "stderr_tail": exists.get("stderr_tail", ""),
    }


def _check_powershell_start_script_artifact(script: Path) -> dict[str, Any] | None:
    text = script.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"(?mi)^\s*\$bin\s*=\s*(?:\"([^\"]+)\"|'([^']+)'|([^\r\n#]+))", text)
    if not match:
        return {"ok": True, "checked": False, "reason": "no $bin assignment found"}
    binary = next(group for group in match.groups() if group).strip()
    if "$" in binary:
        return {"ok": True, "checked": False, "reason": f"dynamic $bin assignment skipped: {binary}"}
    binary_path = Path(binary)
    if binary_path.is_file():
        return {"ok": True, "checked": True, "binary": str(binary_path)}
    return {
        "ok": False,
        "checked": True,
        "failure_type": "build_artifact_missing",
        "missing_binary": str(binary_path),
        "error": f"Windows binary is missing: {binary_path}",
    }


def _build_service(script: Path) -> dict[str, Any]:
    script = script.resolve()
    if not script.is_file():
        return {"ok": False, "failure_type": "build_script_missing", "error": f"build script not found: {script}"}
    if script.suffix.lower() == ".sh":
        proc = _run_wsl_script(script, timeout=15 * 60)
    elif script.suffix.lower() == ".ps1":
        proc = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                str(script),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=15 * 60,
        )
    else:
        proc = subprocess.run(
            [str(script)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=15 * 60,
        )
    return {
        "ok": proc.returncode == 0,
        "failure_type": "" if proc.returncode == 0 else "build_failed",
        "exit_code": proc.returncode,
        "stdout_tail": _tail(proc.stdout),
        "stderr_tail": _tail(proc.stderr),
    }


def _wsl_test_path(path: str, *, executable: bool) -> dict[str, Any]:
    flag = "-x" if executable else "-e"
    wsl_exe = _wsl_exe()
    try:
        proc = subprocess.run(
            [wsl_exe, "bash", "-lc", f"test {flag} {shlex.quote(path)}"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=15,
        )
    except Exception as exc:  # noqa: BLE001 - preflight diagnostics.
        return {"ok": False, "wsl_exe": wsl_exe, "error": f"{type(exc).__name__}: {exc}"}
    return {
        "ok": proc.returncode == 0,
        "wsl_exe": wsl_exe,
        "exit_code": proc.returncode,
        "stdout_tail": _tail(proc.stdout),
        "stderr_tail": _tail(proc.stderr),
    }


def _run_wsl_script(script: Path, *, timeout: int) -> subprocess.CompletedProcess[str]:
    wsl_script = _windows_path_to_wsl(script)
    return subprocess.run(
        [_wsl_exe(), "bash", "-lc", shlex.quote(wsl_script)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )


def _wsl_exe() -> str:
    system_root = Path(os.environ.get("SystemRoot", r"C:\Windows"))
    for candidate in (system_root / "Sysnative" / "wsl.exe", system_root / "System32" / "wsl.exe"):
        if candidate.is_file():
            return str(candidate)
    return "wsl.exe"


def _windows_path_to_wsl(path: Path) -> str:
    text = str(path.resolve())
    drive = text[0].lower() if len(text) > 2 and text[1] == ":" else ""
    if drive:
        rest = text[3:].replace("\\", "/")
        return f"/mnt/{drive}/{rest}"
    return text.replace("\\", "/")


def _mint_token_from_config_dir(config_dir: Path | None, user_id: str) -> str:
    if config_dir is None:
        return ""
    secret_path = config_dir / "secret.yaml"
    if not secret_path.is_file():
        return ""
    text = secret_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"(?m)^\s*jwt_secret\s*:\s*[\"']?([^\"'\r\n#]+)", text)
    if not match:
        return ""
    secret = match.group(1).strip()
    if not secret:
        return ""
    now = int(time.time())
    claims = {
        "sub": user_id,
        "iat": now,
        "exp": now + 24 * 60 * 60,
        "deviceId": "eval-device",
        "appName": "taichu-eval",
        "hwUid": f"hwuid-{user_id}",
    }
    return _jwt_hs256(claims, secret.encode("utf-8"))


def _a_system_token_from_config_dir(config_dir: Path | None) -> str:
    if config_dir is None:
        return ""
    secret_path = config_dir / "secret.yaml"
    if not secret_path.is_file():
        return ""
    text = secret_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"(?m)^\s*a_system_token\s*:\s*[\"']?([^\"'\r\n#]*)", text)
    if not match:
        return ""
    return match.group(1).strip()


def _jwt_hs256(claims: dict[str, Any], secret: bytes) -> str:
    header = {"alg": "HS256", "typ": "JWT"}
    head = _b64url(json.dumps(header, separators=(",", ":"), ensure_ascii=False).encode("utf-8"))
    body = _b64url(json.dumps(claims, separators=(",", ":"), ensure_ascii=False).encode("utf-8"))
    signing_input = f"{head}.{body}".encode("ascii")
    signature = hmac.new(secret, signing_input, hashlib.sha256).digest()
    return f"{head}.{body}.{_b64url(signature)}"


def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")


def _should_restart_after_agent_smoke_failure(agent: dict[str, Any]) -> bool:
    error = str(agent.get("error") or "").lower()
    return "timeout" in error or "connection reset" in error or "connection aborted" in error


def _ensure_runtime_skills(options: ServiceReadyOptions) -> dict[str, Any]:
    if options.skills_root is None:
        return {"ok": True, "skipped": True, "reason": "skills_root_not_configured"}
    source_root = options.skills_root.resolve()
    if not source_root.is_dir():
        return {
            "ok": False,
            "failure_type": "skills_root_missing",
            "source_root": str(source_root),
            "error": f"skills root not found: {source_root}",
        }
    target_root = (
        options.run_dir.resolve()
        / "workspaces"
        / options.user_id
        / "agent_instances"
        / "sys_celia_main"
        / "meta_data"
        / "skills"
    )
    target_root.mkdir(parents=True, exist_ok=True)
    copied_files = 0
    copied_skills: list[str] = []
    for source_skill in sorted(path for path in source_root.iterdir() if path.is_dir()):
        target_skill = target_root / source_skill.name
        before = copied_files
        copied_files += _copy_tree_changed_files(source_skill, target_skill)
        if copied_files > before:
            copied_skills.append(source_skill.name)
    existing_skills = sorted(
        path.name
        for path in target_root.iterdir()
        if path.is_dir() and (path / "SKILL.md").is_file()
    )
    return {
        "ok": bool(existing_skills),
        "failure_type": "" if existing_skills else "runtime_skills_empty",
        "source_root": str(source_root),
        "target_root": str(target_root),
        "skill_count": len(existing_skills),
        "copied_files": copied_files,
        "copied_skills": copied_skills[:50],
        "skills": existing_skills[:100],
    }


def _copy_tree_changed_files(source_root: Path, target_root: Path) -> int:
    copied = 0
    for source in source_root.rglob("*"):
        rel = source.relative_to(source_root)
        target = target_root / rel
        if source.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        if _same_file_content(source, target):
            continue
        shutil.copy2(source, target)
        copied += 1
    return copied


def _same_file_content(source: Path, target: Path) -> bool:
    if not target.is_file():
        return False
    try:
        source_stat = source.stat()
        target_stat = target.stat()
        if source_stat.st_size != target_stat.st_size:
            return False
        return source.read_bytes() == target.read_bytes()
    except OSError:
        return False


def _create_agent_smoke(base_url: str, token: str, user_id: str, run_dir: Path) -> dict[str, Any]:
    workspace = run_dir / "service-ready-smoke-workspace"
    workspace.mkdir(parents=True, exist_ok=True)
    headers = _headers(token, user_id)
    started_at = time.perf_counter()
    response = _request_json(
        "POST",
        f"{base_url.rstrip('/')}/agents",
        headers,
        {"workspace": str(workspace), "forceInit": True},
        timeout=120,
    )
    body = response.get("body") if isinstance(response.get("body"), dict) else {}
    agent_id = str(body.get("agentId") or body.get("agent_id") or "") if isinstance(body, dict) else ""
    return {
        "ok": bool(response.get("ok")) and bool(agent_id),
        "status": response.get("status"),
        "agent_id_present": bool(agent_id),
        "error": response.get("error", ""),
        "duration_ms": _elapsed_ms(started_at),
        "body_keys": sorted(body.keys()) if isinstance(body, dict) else [],
    }


def _run_prompt_smoke(options: ServiceReadyOptions, token: str, a_system_token: str) -> dict[str, Any]:
    python = options.langfuse_project / ".venv" / "Scripts" / "python.exe"
    if not python.is_file():
        return {"ok": False, "failure_type": "langfuse_env_failed", "error": f"python venv missing: {python}"}
    script = options.langfuse_project / "scripts" / "run-agent-prompt-benchmark.py"
    if not script.is_file():
        return {"ok": False, "failure_type": "langfuse_env_failed", "error": f"benchmark script missing: {script}"}
    env = dict(os.environ)
    env["TAICHU_AUTO_LOGIN"] = "0"
    env["TAICHU_SERVICE_BASE_URL"] = options.base_url.rstrip("/")
    env["TAICHU_A_SYSTEM_TOKEN"] = a_system_token
    env["TAICHU_EVAL_DEVICE_PROFILE"] = options.taichu_device_profile
    command = [
        str(python),
        str(script),
        "--subject",
        "taichu",
        "--prompt-id",
        options.prompt_id,
        "--project-root",
        str(options.langfuse_project),
        "--prompts",
        options.prompts,
        "--timeout-seconds",
        str(options.prompt_timeout_seconds),
        "--taichu-base-url",
        options.base_url.rstrip("/"),
        "--taichu-auto-login",
        "0",
        "--taichu-token",
        token,
        "--taichu-a-system-token",
        a_system_token,
        "--taichu-device-profile",
        options.taichu_device_profile,
    ]
    started_at = time.perf_counter()
    proc = subprocess.run(
        command,
        cwd=str(options.langfuse_project),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=options.prompt_timeout_seconds + 30,
        env=env,
    )
    payload = _last_json_line(proc.stdout)
    failure_type = ""
    if isinstance(payload, dict):
        failure_type = str(payload.get("failure_type") or "")
    trace_success = isinstance(payload, dict) and bool(payload.get("success"))
    return {
        "ok": proc.returncode == 0 and trace_success and not payload.get("error_summary"),
        "exit_code": proc.returncode,
        "duration_ms": _elapsed_ms(started_at),
        "failure_type": failure_type or ("prompt_smoke_failed" if proc.returncode else ""),
        "stdout_tail": _tail(_redact_token(proc.stdout)),
        "stderr_tail": _tail(_redact_token(proc.stderr)),
        "trace": _redact_trace(payload) if isinstance(payload, dict) else None,
    }


def _request_json(method: str, url: str, headers: dict[str, str], body: Any, *, timeout: int) -> dict[str, Any]:
    data = None if body is None else json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            raw = response.read().decode("utf-8", errors="replace")
            return {"ok": 200 <= response.status < 300, "status": response.status, "body": _decode_json(raw), "raw": raw}
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        return {"ok": False, "status": exc.code, "body": _decode_json(raw), "raw": raw}
    except Exception as exc:  # noqa: BLE001 - preflight diagnostics.
        return {"ok": False, "status": None, "error": f"{type(exc).__name__}: {exc}"}


def _headers(token: str, user_id: str) -> dict[str, str]:
    return {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}",
        "X-User-Id": user_id,
        "X-Device-Id": "eval-device",
        "X-Channel-Id": "eval",
        "X-Sender": "DM",
    }


def _decode_json(raw: str) -> Any:
    if not raw:
        return None
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return raw[:1000]


def _last_json_line(text: str) -> Any:
    for line in reversed(text.splitlines()):
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            return json.loads(line)
        except json.JSONDecodeError:
            continue
    return None


def _redact_trace(payload: dict[str, Any]) -> dict[str, Any]:
    keep = {
        "subject",
        "task_id",
        "success",
        "valid_sample",
        "failure_type",
        "invalid_reason",
        "latency_ms",
        "error_summary",
    }
    return {key: payload.get(key) for key in keep if key in payload}


def _tail(text: str, limit: int = 2000) -> str:
    text = text or ""
    return text[-limit:] if len(text) > limit else text


def _redact_token(text: str) -> str:
    return re.sub(r"Bearer\s+[A-Za-z0-9_\-.]+", "Bearer <redacted>", text or "")


def _elapsed_ms(started_at: float) -> int:
    return int((time.perf_counter() - started_at) * 1000)
