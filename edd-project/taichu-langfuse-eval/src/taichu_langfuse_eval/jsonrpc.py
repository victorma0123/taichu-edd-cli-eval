from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .cases import EvalCase
from .config import EvalConfig
from .runner import CommandResult


@dataclass(frozen=True)
class JsonRpcResponse:
    status_code: int
    body: dict[str, Any] | None
    raw_body: str


def run_jsonrpc_case(case: EvalCase, config: EvalConfig) -> CommandResult:
    if case.jsonrpc is None:
        raise ValueError(f"case {case.id} does not define jsonrpc settings")

    run_dir = config.run_root / case.id
    run_dir.mkdir(parents=True, exist_ok=True)
    values = {
        "project_root": str(config.project_root),
        "taichu_repo": str(config.taichu_repo),
        "taichu_config": str(config.taichu_config),
        "run_dir": str(run_dir),
    }
    url = case.jsonrpc.url.format(**values)
    payload = {
        "jsonrpc": "2.0",
        "method": case.jsonrpc.method,
        "params": case.jsonrpc.params,
        "id": case.jsonrpc.request_id,
    }
    request_body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        **case.jsonrpc.headers,
    }

    started = time.perf_counter()
    timed_out = False
    response: JsonRpcResponse
    try:
        response = _post_json(url, request_body, headers, case.timeout_seconds)
        exit_code = 0 if 200 <= response.status_code < 300 else 1
        stderr = ""
    except TimeoutError as exc:
        timed_out = True
        response = JsonRpcResponse(status_code=0, body=None, raw_body="")
        exit_code = 124
        stderr = str(exc)
    except urllib.error.URLError as exc:
        response = JsonRpcResponse(status_code=0, body=None, raw_body="")
        exit_code = 1
        stderr = str(exc)

    duration = time.perf_counter() - started
    stdout = json.dumps(
        {
            "request": payload,
            "status_code": response.status_code,
            "response": response.body if response.body is not None else response.raw_body,
        },
        ensure_ascii=False,
        indent=2,
    )
    command = f"jsonrpc POST {url} method={case.jsonrpc.method}"
    result = CommandResult(
        case_id=case.id,
        command=command,
        cwd=str(config.project_root),
        exit_code=exit_code,
        stdout=stdout,
        stderr=stderr,
        duration_seconds=duration,
        timed_out=timed_out,
        run_dir=run_dir,
    )
    _write_jsonrpc_artifacts(run_dir, payload, response, result)
    return result


def _post_json(
    url: str,
    request_body: bytes,
    headers: dict[str, str],
    timeout_seconds: int,
) -> JsonRpcResponse:
    request = urllib.request.Request(
        url=url,
        data=request_body,
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout_seconds) as handle:
            raw_body = handle.read().decode("utf-8", errors="replace")
            return JsonRpcResponse(
                status_code=handle.status,
                body=_decode_json(raw_body),
                raw_body=raw_body,
            )
    except urllib.error.HTTPError as exc:
        raw_body = exc.read().decode("utf-8", errors="replace")
        return JsonRpcResponse(
            status_code=exc.code,
            body=_decode_json(raw_body),
            raw_body=raw_body,
        )
    except TimeoutError:
        raise TimeoutError(f"JSON-RPC request timed out after {timeout_seconds} seconds")


def _decode_json(raw_body: str) -> dict[str, Any] | None:
    try:
        value = json.loads(raw_body)
    except json.JSONDecodeError:
        return None
    return value if isinstance(value, dict) else {"value": value}


def _write_jsonrpc_artifacts(
    run_dir: Path,
    request_payload: dict[str, Any],
    response: JsonRpcResponse,
    result: CommandResult,
) -> None:
    (run_dir / "request.json").write_text(
        json.dumps(request_payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (run_dir / "response.json").write_text(result.stdout, encoding="utf-8")
    (run_dir / "stdout.log").write_text(result.stdout, encoding="utf-8")
    (run_dir / "stderr.log").write_text(result.stderr, encoding="utf-8")
    (run_dir / "command.txt").write_text(
        f"command={result.command}\nstatus_code={response.status_code}\nexit_code={result.exit_code}\n",
        encoding="utf-8",
    )
