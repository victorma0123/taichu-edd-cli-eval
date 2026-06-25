from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .cases import EvalCase
from .config import EvalConfig
from .runner import CommandResult


@dataclass(frozen=True)
class HttpResponse:
    status_code: int
    body: Any
    raw_body: str


def run_service_prompt_case(case: EvalCase, config: EvalConfig) -> CommandResult:
    if case.service_prompt is None:
        raise ValueError(f"case {case.id} does not define service_prompt settings")

    run_dir = config.run_root / case.id
    run_dir.mkdir(parents=True, exist_ok=True)
    values = _format_values(config, run_dir)
    settings = case.service_prompt
    base_url = settings.base_url.format(**values).rstrip("/")
    headers = _headers(settings.headers, values, config)
    user_id = settings.user_id.format(**values)
    device_id = settings.device_id.format(**values)
    headers.setdefault("X-User-Id", user_id)
    headers.setdefault("X-Device-Id", device_id)
    headers.setdefault("X-Channel-Id", "eval")
    headers.setdefault("X-Sender", "DM")

    started = time.perf_counter()
    timed_out = False
    stderr = ""
    steps: list[dict[str, Any]] = []
    agent_id = ""
    session_id = ""
    history: HttpResponse | None = None
    create_response: HttpResponse | None = None
    prompt_response: HttpResponse | None = None

    try:
        health = _request_json("GET", f"{base_url}/health", headers, None, 10)
        steps.append({"name": "health", "status_code": health.status_code, "body": health.body})
        if not 200 <= health.status_code < 300:
            raise RuntimeError(f"health check failed with HTTP {health.status_code}")

        create_body = _format_json(settings.create_agent, values)
        create_response = _request_json(
            "POST",
            f"{base_url}/agents",
            headers,
            create_body,
            case.timeout_seconds,
        )
        steps.append(
            {
                "name": "create_agent",
                "status_code": create_response.status_code,
                "body": create_response.body,
            }
        )
        if not 200 <= create_response.status_code < 300:
            raise RuntimeError(f"create agent failed with HTTP {create_response.status_code}")
        if not isinstance(create_response.body, dict):
            raise RuntimeError("create agent response was not a JSON object")
        agent_id = str(create_response.body.get("agentId") or "")
        session_id = str(create_response.body.get("sessionId") or "")
        if not agent_id:
            raise RuntimeError("create agent response did not include agentId")

        prompt_body = {"text": settings.text.format(**values)}
        if settings.context:
            prompt_body["context"] = _format_json(settings.context, values)
        prompt_response = _request_json(
            "POST",
            f"{base_url}/agents/{urllib.parse.quote(agent_id)}/prompt",
            headers,
            prompt_body,
            case.timeout_seconds,
        )
        steps.append(
            {
                "name": "prompt",
                "status_code": prompt_response.status_code,
                "body": prompt_response.body,
            }
        )
        if not 200 <= prompt_response.status_code < 300:
            raise RuntimeError(f"prompt failed with HTTP {prompt_response.status_code}")

        deadline = started + case.timeout_seconds
        while True:
            if time.perf_counter() >= deadline:
                timed_out = True
                raise TimeoutError(
                    f"service prompt did not produce an assistant history entry after {case.timeout_seconds} seconds"
                )
            time.sleep(settings.poll_interval_seconds)
            history_url = (
                f"{base_url}/agents/{urllib.parse.quote(agent_id)}/history"
                f"?limit={settings.history_limit}"
            )
            history = _request_json("GET", history_url, headers, None, case.timeout_seconds)
            if not 200 <= history.status_code < 300:
                raise RuntimeError(f"history failed with HTTP {history.status_code}")
            if _assistant_messages(history.body):
                break
    except TimeoutError as exc:
        stderr = str(exc)
        timed_out = True
    except (RuntimeError, urllib.error.URLError) as exc:
        stderr = str(exc)

    duration = time.perf_counter() - started
    exit_code = 0 if not stderr and not timed_out else (124 if timed_out else 1)
    stdout_payload = {
        "service": {
            "base_url": base_url,
            "agent_id": agent_id,
            "session_id": session_id,
        },
        "request": {
            "text": settings.text,
            "user_id": user_id,
            "device_id": device_id,
            "context": prompt_body.get("context"),
        },
        "steps": steps,
        "create_response": create_response.body if create_response else None,
        "prompt_response": prompt_response.body if prompt_response else None,
        "history": history.body if history else None,
        "assistant_messages": _assistant_messages(history.body if history else None),
    }
    stdout = json.dumps(stdout_payload, ensure_ascii=False, indent=2)
    result = CommandResult(
        case_id=case.id,
        command=f"service_prompt POST {base_url}/agents/.../prompt",
        cwd=str(config.project_root),
        exit_code=exit_code,
        stdout=stdout,
        stderr=stderr,
        duration_seconds=duration,
        timed_out=timed_out,
        run_dir=run_dir,
    )
    _write_artifacts(run_dir, result, stdout_payload)
    return result


def _format_values(config: EvalConfig, run_dir: Path) -> dict[str, str]:
    values = {
        "project_root": str(config.project_root),
        "taichu_repo": str(config.taichu_repo),
        "openclaw_repo": str(config.openclaw_repo),
        "hermes_repo": str(config.hermes_repo),
        "taichu_config": str(config.taichu_config),
        "run_dir": str(run_dir),
        "taichu_service_base_url": config.taichu_service_base_url,
        "taichu_service_token": config.taichu_service_token,
        "taichu_service_user_id": config.taichu_service_user_id,
        "taichu_service_device_id": config.taichu_service_device_id,
    }
    for subject, repo in config.subject_repos.items():
        values[f"{subject}_repo"] = str(repo)
    return values


def _headers(raw_headers: dict[str, str], values: dict[str, str], config: EvalConfig) -> dict[str, str]:
    headers = {
        "Content-Type": "application/json",
        **{key: value.format(**values) for key, value in raw_headers.items()},
    }
    if config.taichu_service_token and "Authorization" not in headers:
        headers["Authorization"] = f"Bearer {config.taichu_service_token}"
    return headers


def _format_json(value: Any, values: dict[str, str]) -> Any:
    if isinstance(value, dict):
        return {str(key): _format_json(item, values) for key, item in value.items()}
    if isinstance(value, list):
        return [_format_json(item, values) for item in value]
    if isinstance(value, str):
        return value.format(**values)
    return value


def _request_json(
    method: str,
    url: str,
    headers: dict[str, str],
    body: Any,
    timeout_seconds: int,
) -> HttpResponse:
    data = None
    if body is not None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(url=url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout_seconds) as handle:
            raw_body = handle.read().decode("utf-8", errors="replace")
            return HttpResponse(handle.status, _decode_json(raw_body), raw_body)
    except urllib.error.HTTPError as exc:
        raw_body = exc.read().decode("utf-8", errors="replace")
        return HttpResponse(exc.code, _decode_json(raw_body), raw_body)


def _decode_json(raw_body: str) -> Any:
    if not raw_body:
        return None
    try:
        return json.loads(raw_body)
    except json.JSONDecodeError:
        return raw_body


def _assistant_messages(history_body: Any) -> list[str]:
    if not isinstance(history_body, dict):
        return []
    messages = history_body.get("messages")
    if not isinstance(messages, list):
        return []
    output: list[str] = []
    for message in messages:
        if not isinstance(message, dict) or message.get("role") != "assistant":
            continue
        text = message.get("text")
        if isinstance(text, str) and text.strip():
            output.append(text)
    return output


def _write_artifacts(run_dir: Path, result: CommandResult, payload: dict[str, Any]) -> None:
    (run_dir / "stdout.log").write_text(result.stdout, encoding="utf-8")
    (run_dir / "stderr.log").write_text(result.stderr, encoding="utf-8")
    (run_dir / "response.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (run_dir / "command.txt").write_text(
        f"cwd={result.cwd}\ncommand={result.command}\nexit_code={result.exit_code}\n",
        encoding="utf-8",
    )
