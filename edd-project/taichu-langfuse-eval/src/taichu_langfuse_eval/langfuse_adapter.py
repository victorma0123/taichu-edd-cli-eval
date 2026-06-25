from __future__ import annotations

import json
import os
import base64
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from .artifacts import ARTIFACT_SUMMARY_FILENAME
from .cases import EvalCase
from .config import EvalConfig
from .runner import CommandResult
from .scoring import Score


class LangfuseRecorder:
    def __init__(self, config: EvalConfig, dry_run: bool = False) -> None:
        self._config = config
        self._dry_run = dry_run
        self._client: Any | None = None
        self._transport = os.getenv("EVAL_LANGFUSE_TRANSPORT", "api").lower()
        if not dry_run and config.langfuse_configured:
            if self._transport in {"api", "ingestion"}:
                return
            os.environ["LANGFUSE_HOST"] = config.langfuse_host
            os.environ["LANGFUSE_BASE_URL"] = config.langfuse_host
            os.environ["LANGFUSE_PUBLIC_KEY"] = config.langfuse_public_key
            os.environ["LANGFUSE_SECRET_KEY"] = config.langfuse_secret_key
            os.environ.setdefault("LANGFUSE_TIMEOUT", "2")
            os.environ.setdefault("LANGFUSE_FLUSH_AT", "1")
            os.environ.setdefault("LANGFUSE_FLUSH_INTERVAL", "1")
            try:
                from langfuse import get_client

                self._client = get_client()
            except Exception as exc:  # noqa: BLE001
                _warn(f"WARN Langfuse SDK init failed, writing local output only: {exc}")

    @property
    def enabled(self) -> bool:
        if self._dry_run:
            return False
        if self._transport in {"api", "ingestion"}:
            return self._config.langfuse_configured
        return self._client is not None

    def record(self, case: EvalCase, result: CommandResult, scores: list[Score]) -> None:
        self._write_local_record(case, result, scores)
        if not self.enabled:
            return
        try:
            if self._transport == "api":
                self._record_with_api(case, result, scores)
            elif self._transport == "ingestion":
                self._record_with_ingestion(case, result, scores)
            else:
                self._record_with_observe(case, result, scores)
        except Exception as exc:  # noqa: BLE001
            _warn(f"WARN Langfuse record failed, local output was kept: {exc}")

    def flush(self) -> None:
        if self._client is not None and hasattr(self._client, "flush"):
            try:
                self._client.flush()
            except Exception as exc:  # noqa: BLE001
                _warn(f"WARN Langfuse flush failed, local output was kept: {exc}")

    def _record_with_observe(self, case: EvalCase, result: CommandResult, scores: list[Score]) -> None:
        from langfuse import observe

        client = self._client
        assert client is not None

        @observe(name=case.name)
        def observed_eval() -> dict[str, Any]:
            payload = _trace_payload(case, result)
            artifact_summary = _artifact_summary(result)
            if hasattr(client, "update_current_trace"):
                client.update_current_trace(
                    name=case.name,
                    input={"command": result.command, "cwd": result.cwd},
                    output=_output_summary(result),
                    metadata={**payload["metadata"], "artifact_summary": artifact_summary},
                    tags=_trace_tags(case),
                    session_id=case.id,
                )
            if artifact_summary:
                self._record_artifact_observation(case, artifact_summary)
            for score in scores:
                if hasattr(client, "score_current_trace"):
                    client.score_current_trace(
                        name=score.name,
                        value=score.value,
                        comment=score.comment,
                    )
            return payload

        observed_eval()

    def _record_with_api(self, case: EvalCase, result: CommandResult, scores: list[Score]) -> None:
        trace_id = str(uuid4())
        payload = _trace_payload(case, result)
        artifact_summary = _artifact_summary(result)
        _post_langfuse_api(
            self._config,
            "/api/public/traces",
            {
                "id": trace_id,
                "name": case.name,
                "sessionId": case.id,
                "input": {"command": result.command, "cwd": result.cwd},
                "output": _output_summary(result),
                "metadata": {**payload["metadata"], "artifact_summary": artifact_summary},
                "tags": _trace_tags(case),
            },
        )
        for score in scores:
            _post_langfuse_api(
                self._config,
                "/api/public/scores",
                {
                    "traceId": trace_id,
                    "name": score.name,
                    "value": score.value,
                    "comment": score.comment,
                },
            )

    def _record_with_ingestion(self, case: EvalCase, result: CommandResult, scores: list[Score]) -> None:
        trace_id = str(uuid4())
        timestamp = datetime.now(timezone.utc).isoformat()
        payload = _trace_payload(case, result)
        artifact_summary = _artifact_summary(result)
        events: list[dict[str, Any]] = [
            {
                "id": str(uuid4()),
                "timestamp": timestamp,
                "type": "trace-create",
                "body": {
                    "id": trace_id,
                    "name": case.name,
                    "sessionId": case.id,
                    "input": {"command": result.command, "cwd": result.cwd},
                    "output": _output_summary(result),
                    "metadata": {**payload["metadata"], "artifact_summary": artifact_summary},
                    "tags": _trace_tags(case),
                },
            }
        ]
        for score in scores:
            events.append(
                {
                    "id": str(uuid4()),
                    "timestamp": timestamp,
                    "type": "score-create",
                    "body": {
                        "traceId": trace_id,
                        "name": score.name,
                        "value": score.value,
                        "comment": score.comment,
                    },
                }
            )
        _post_ingestion(self._config, {"batch": events})

    def _record_artifact_observation(self, case: EvalCase, artifact_summary: dict[str, Any]) -> None:
        from langfuse import observe

        @observe(name=f"{case.id} artifacts")
        def observed_artifacts() -> dict[str, Any]:
            return artifact_summary

        observed_artifacts()

    def _write_local_record(self, case: EvalCase, result: CommandResult, scores: list[Score]) -> None:
        self._config.output_dir.mkdir(parents=True, exist_ok=True)
        output_path = self._config.output_dir / "eval-results.jsonl"
        record = {
            "case": {
                "id": case.id,
                "name": case.name,
                "metadata": case.metadata,
            },
            "result": _result_payload(result),
            "scores": [score.__dict__ for score in scores],
        }
        with output_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def _trace_payload(case: EvalCase, result: CommandResult) -> dict[str, Any]:
    return {
        "input": {"command": result.command, "cwd": result.cwd},
        "output": _output_summary(result),
        "metadata": {
            **case.metadata,
            "case_id": case.id,
            "exit_code": result.exit_code,
            "duration_seconds": result.duration_seconds,
            "timed_out": result.timed_out,
            "run_dir": str(result.run_dir),
            "stdout_log": str(result.run_dir / "stdout.log"),
            "stderr_log": str(result.run_dir / "stderr.log"),
            "repair_context": str(result.run_dir / "repair-context.md"),
            "artifact_summary": str(result.run_dir / ARTIFACT_SUMMARY_FILENAME),
        },
    }


def _trace_tags(case: EvalCase) -> list[str]:
    tags = ["local-eval"]
    metadata = case.metadata
    for key in ("subject", "suite", "layer", "capability", "component"):
        value = metadata.get(key)
        if value:
            tags.append(f"{key}:{_tag_value(str(value))}")
    return tags


def _tag_value(value: str) -> str:
    return value.strip().replace("\\", "/").replace(" ", "-").lower()


def _result_payload(result: CommandResult) -> dict[str, Any]:
    payload = _output_summary(result)
    payload.update(
        {
            "case_id": result.case_id,
            "command": result.command,
            "cwd": result.cwd,
            "run_dir": str(result.run_dir),
        }
    )
    return payload


def _output_summary(result: CommandResult) -> dict[str, Any]:
    return {
        "exit_code": result.exit_code,
        "duration_seconds": round(result.duration_seconds, 3),
        "timed_out": result.timed_out,
        "stdout_preview": _preview(result.stdout),
        "stderr_preview": _preview(result.stderr),
    }


def _preview(text: str, limit: int = 4000) -> str:
    if len(text) <= limit:
        return text
    return text[:limit] + "\n...[truncated]"


def _artifact_summary(result: CommandResult) -> dict[str, Any]:
    path = result.run_dir / ARTIFACT_SUMMARY_FILENAME
    if not path.exists():
        return {}
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return value if isinstance(value, dict) else {}


def _post_ingestion(config: EvalConfig, payload: dict[str, Any]) -> None:
    _post_langfuse_api(config, "/api/public/ingestion", payload)


def _post_langfuse_api(config: EvalConfig, path: str, payload: dict[str, Any]) -> None:
    url = config.langfuse_host.rstrip("/") + path
    token = base64.b64encode(
        f"{config.langfuse_public_key}:{config.langfuse_secret_key}".encode("utf-8")
    ).decode("ascii")
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        headers={
            "Authorization": f"Basic {token}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            response.read()
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Langfuse API {path} failed HTTP {exc.code}: {body}") from exc


def _warn(message: str) -> None:
    encoding = getattr(sys.stderr, "encoding", None) or "utf-8"
    safe = message.encode(encoding, errors="replace").decode(encoding, errors="replace")
    print(safe, file=sys.stderr)
