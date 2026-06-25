from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Expectations:
    exit_code: int | None = None
    stdout_contains: tuple[str, ...] = ()
    stderr_contains: tuple[str, ...] = ()
    stdout_not_contains: tuple[str, ...] = ()
    stderr_not_contains: tuple[str, ...] = ()
    jsonrpc_error_code: int | None = None
    jsonrpc_result_equals: Any | None = None
    jsonrpc_result_contains: Any | None = None
    agent_min_scores: dict[str, float] = field(default_factory=dict)
    agent_max_latency_ms: int | None = None
    agent_max_first_frame_ms: int | None = None
    agent_max_plan_steps: int | None = None
    agent_max_tool_calls: int | None = None


@dataclass(frozen=True)
class JsonRpcRequest:
    url: str
    method: str
    params: Any | None = None
    request_id: str | int = 1
    headers: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class ServicePromptRequest:
    base_url: str = "{taichu_service_base_url}"
    headers: dict[str, str] = field(default_factory=dict)
    user_id: str = "{taichu_service_user_id}"
    device_id: str = "{taichu_service_device_id}"
    create_agent: dict[str, Any] = field(default_factory=dict)
    context: dict[str, Any] = field(default_factory=dict)
    text: str = ""
    poll_interval_seconds: float = 2.0
    history_limit: int = 20


@dataclass(frozen=True)
class EvalCase:
    id: str
    name: str
    kind: str = "command"
    command: str = ""
    cwd: str = "{project_root}"
    timeout_seconds: int = 300
    enabled: bool = True
    expect: Expectations = field(default_factory=Expectations)
    metadata: dict[str, Any] = field(default_factory=dict)
    jsonrpc: JsonRpcRequest | None = None
    service_prompt: ServicePromptRequest | None = None


def load_cases(path: Path) -> list[EvalCase]:
    cases: list[EvalCase] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, raw_line in enumerate(handle, start=1):
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            payload = json.loads(line)
            cases.append(_parse_case(payload, line_number))
    return cases


def _parse_case(payload: dict[str, Any], line_number: int) -> EvalCase:
    kind = str(payload.get("kind") or "command")
    required = ["id", "name"]
    if kind in {"command", "agent_trace"}:
        required.append("command")
    elif kind == "jsonrpc":
        required.append("jsonrpc")
    elif kind == "service_prompt":
        required.append("service_prompt")
    else:
        raise ValueError(f"case line {line_number} has unsupported kind: {kind}")

    missing = [key for key in required if not payload.get(key)]
    if missing:
        joined = ", ".join(missing)
        raise ValueError(f"case line {line_number} missing required field(s): {joined}")

    expect_payload = payload.get("expect") or {}
    expectations = Expectations(
        exit_code=expect_payload.get("exit_code"),
        stdout_contains=tuple(expect_payload.get("stdout_contains") or ()),
        stderr_contains=tuple(expect_payload.get("stderr_contains") or ()),
        stdout_not_contains=tuple(expect_payload.get("stdout_not_contains") or ()),
        stderr_not_contains=tuple(expect_payload.get("stderr_not_contains") or ()),
        jsonrpc_error_code=expect_payload.get("jsonrpc_error_code"),
        jsonrpc_result_equals=expect_payload.get("jsonrpc_result_equals"),
        jsonrpc_result_contains=expect_payload.get("jsonrpc_result_contains"),
        agent_min_scores={
            str(key): float(value)
            for key, value in dict(expect_payload.get("agent_min_scores") or {}).items()
        },
        agent_max_latency_ms=expect_payload.get("agent_max_latency_ms"),
        agent_max_first_frame_ms=expect_payload.get("agent_max_first_frame_ms"),
        agent_max_plan_steps=expect_payload.get("agent_max_plan_steps"),
        agent_max_tool_calls=expect_payload.get("agent_max_tool_calls"),
    )
    return EvalCase(
        id=str(payload["id"]),
        name=str(payload["name"]),
        kind=kind,
        command=str(payload.get("command") or ""),
        cwd=str(payload.get("cwd") or "{project_root}"),
        timeout_seconds=int(payload.get("timeout_seconds") or 300),
        enabled=bool(payload.get("enabled", True)),
        expect=expectations,
        metadata=dict(payload.get("metadata") or {}),
        jsonrpc=_parse_jsonrpc(payload.get("jsonrpc"), line_number)
        if kind == "jsonrpc"
        else None,
        service_prompt=_parse_service_prompt(payload.get("service_prompt"), line_number)
        if kind == "service_prompt"
        else None,
    )


def _parse_jsonrpc(payload: Any, line_number: int) -> JsonRpcRequest:
    if not isinstance(payload, dict):
        raise ValueError(f"case line {line_number} jsonrpc must be an object")
    missing = [key for key in ("url", "method") if not payload.get(key)]
    if missing:
        joined = ", ".join(missing)
        raise ValueError(f"case line {line_number} jsonrpc missing field(s): {joined}")
    headers = payload.get("headers") or {}
    if not isinstance(headers, dict):
        raise ValueError(f"case line {line_number} jsonrpc.headers must be an object")
    return JsonRpcRequest(
        url=str(payload["url"]),
        method=str(payload["method"]),
        params=payload.get("params"),
        request_id=payload.get("id", 1),
        headers={str(key): str(value) for key, value in headers.items()},
    )


def _parse_service_prompt(payload: Any, line_number: int) -> ServicePromptRequest:
    if not isinstance(payload, dict):
        raise ValueError(f"case line {line_number} service_prompt must be an object")
    text = str(payload.get("text") or "")
    if not text:
        raise ValueError(f"case line {line_number} service_prompt missing field: text")
    headers = payload.get("headers") or {}
    if not isinstance(headers, dict):
        raise ValueError(f"case line {line_number} service_prompt.headers must be an object")
    create_agent = payload.get("create_agent") or {}
    if not isinstance(create_agent, dict):
        raise ValueError(f"case line {line_number} service_prompt.create_agent must be an object")
    context = payload.get("context") or {}
    if not isinstance(context, dict):
        raise ValueError(f"case line {line_number} service_prompt.context must be an object")
    return ServicePromptRequest(
        base_url=str(payload.get("base_url") or "{taichu_service_base_url}"),
        headers={str(key): str(value) for key, value in headers.items()},
        user_id=str(payload.get("user_id") or "{taichu_service_user_id}"),
        device_id=str(payload.get("device_id") or "{taichu_service_device_id}"),
        create_agent=create_agent,
        context=context,
        text=text,
        poll_interval_seconds=float(payload.get("poll_interval_seconds") or 2.0),
        history_limit=int(payload.get("history_limit") or 20),
    )
