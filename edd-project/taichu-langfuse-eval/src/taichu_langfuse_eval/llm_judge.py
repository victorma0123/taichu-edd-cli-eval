from __future__ import annotations

import hashlib
import json
import os
import re
import socket
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ROOT_CAUSE_TYPES = {
    "pass",
    "eval_expectation_too_strict",
    "tool_selection_missing",
    "tool_hallucination",
    "tool_execution_failed",
    "stub_limitation",
    "response_not_grounded",
    "response_quality_issue",
    "runtime_error",
    "harness_gap",
    "unclear",
}


@dataclass(frozen=True)
class LlmJudgeConfig:
    enabled: bool = False
    model: str = ""
    base_url: str = ""
    api_key: str = ""
    timeout_seconds: int = 15
    cache_dir: Path | None = None
    subjects: frozenset[str] = frozenset()
    case_ids: frozenset[str] = frozenset()
    failed_only: bool = True
    max_cases: int = 0


def load_llm_judge_config(
    *,
    enabled: bool,
    model_config_path: Path | None = None,
    cache_dir: Path | None = None,
    timeout_seconds: int = 15,
    subjects: list[str] | None = None,
    case_ids: list[str] | None = None,
    failed_only: bool = True,
    max_cases: int = 0,
) -> LlmJudgeConfig:
    if not enabled:
        return LlmJudgeConfig(enabled=False)
    env_model = os.getenv("AGENT_EVAL_JUDGE_MODEL") or os.getenv("AGENT_EVAL_MODEL")
    env_base_url = os.getenv("AGENT_EVAL_JUDGE_BASE_URL") or os.getenv("AGENT_EVAL_BASE_URL")
    env_api_key = os.getenv("AGENT_EVAL_JUDGE_API_KEY") or os.getenv("AGENT_EVAL_API_KEY")
    config = _read_model_config(model_config_path) if model_config_path else {}
    return LlmJudgeConfig(
        enabled=True,
        model=str(env_model or config.get("model") or ""),
        base_url=str(env_base_url or config.get("base_url") or ""),
        api_key=str(env_api_key or config.get("api_key") or ""),
        timeout_seconds=timeout_seconds,
        cache_dir=cache_dir,
        subjects=frozenset(item for item in (subjects or []) if item),
        case_ids=frozenset(item for item in (case_ids or []) if item),
        failed_only=failed_only,
        max_cases=max_cases,
    )


def judge_trace_with_llm(
    *,
    trace: dict[str, Any],
    case_id: str,
    subject: str,
    rule_scores: dict[str, Any],
    rule_comments: dict[str, str],
    config: LlmJudgeConfig,
) -> dict[str, Any]:
    if not config.enabled:
        return {"status": "disabled"}
    if not config.model or not config.base_url:
        return {"status": "unavailable", "error": "LLM judge model/base_url is not configured."}
    payload = _judge_payload(trace, case_id, subject, rule_scores, rule_comments)
    cache_key = _cache_key(config.model, payload)
    payload_meta = _payload_meta(config.model, payload)
    if config.cache_dir is not None:
        cached = _read_cache(config.cache_dir, cache_key)
        if cached is not None:
            cached.setdefault("status", "ok")
            cached["cached"] = True
            return cached
    try:
        raw = _chat_completion(config, _system_prompt(), _user_prompt(payload))
        parsed = _parse_json_object(raw)
        result = _normalize_result(parsed)
        result["status"] = "ok"
        result["cached"] = False
        result["model"] = config.model
        result["request_meta"] = payload_meta
        if config.cache_dir is not None:
            _write_cache(config.cache_dir, cache_key, result)
        return result
    except TimeoutError as exc:  # pragma: no cover - integration/network behavior.
        return _unavailable_result(exc, config, payload_meta, "timeout")
    except socket.timeout as exc:  # pragma: no cover - integration/network behavior.
        return _unavailable_result(exc, config, payload_meta, "timeout")
    except urllib.error.URLError as exc:  # pragma: no cover - integration/network behavior.
        reason = getattr(exc, "reason", None)
        error_type = "timeout" if isinstance(reason, (TimeoutError, socket.timeout)) or "timed out" in str(exc).lower() else "network_error"
        return _unavailable_result(exc, config, payload_meta, error_type)
    except Exception as exc:  # pragma: no cover - exercised by integration use.
        error_type = "timeout" if "timed out" in str(exc).lower() or "timeout" in str(exc).lower() else "error"
        return _unavailable_result(exc, config, payload_meta, error_type)


def _judge_payload(
    trace: dict[str, Any],
    case_id: str,
    subject: str,
    rule_scores: dict[str, Any],
    rule_comments: dict[str, str],
) -> dict[str, Any]:
    actual_calls = trace.get("actual_tool_calls") if isinstance(trace.get("actual_tool_calls"), list) else []
    return {
        "case_id": case_id,
        "subject": subject,
        "prompt": _shorten(str(trace.get("prompt", "") or ""), 700),
        "response": _shorten(str(trace.get("response", "") or ""), 1200),
        "domain": trace.get("domain", ""),
        "language": trace.get("language", ""),
        "expected_tools": trace.get("expected_tools", []),
        "forbidden_tools": trace.get("forbidden_tools", []),
        "actual_tool_calls": [_compact_tool_call(call) for call in actual_calls if isinstance(call, dict)],
        "judge": trace.get("judge", {}),
        "environment_supply": trace.get("environment_supply", {}),
        "openclaw_meta": trace.get("openclaw_meta", {}),
        "token_usage": trace.get("token_usage", {}),
        "failure_type": trace.get("failure_type", ""),
        "invalid_reason": trace.get("invalid_reason", ""),
        "error_summary": trace.get("error_summary", ""),
        "rule_scores": {key: _jsonable(value) for key, value in rule_scores.items()},
        "rule_comments": {key: _shorten(value, 350) for key, value in rule_comments.items()},
    }


def _compact_tool_call(call: dict[str, Any]) -> dict[str, Any]:
    return {
        "name": call.get("name") or call.get("tool"),
        "raw_name": call.get("raw_name"),
        "skillName": call.get("skillName"),
        "args": call.get("args"),
        "args_valid": call.get("args_valid"),
        "args_match": call.get("args_match"),
        "success": call.get("success"),
    }


def _system_prompt() -> str:
    return (
        "You are an evaluator for phone-agent benchmark traces. Judge semantic task completion, "
        "tool-use sufficiency, and root cause. Prefer user intent and tool semantics over rigid "
        "tool-name matching. A missing expected tool is only a real defect if it is necessary and "
        "no observed tool path reasonably satisfies the same purpose. Return strict JSON only."
    )


def _user_prompt(payload: dict[str, Any]) -> str:
    schema = {
        "overall_pass": "boolean",
        "semantic_score": "number 0..1",
        "tool_path_sufficient": "boolean",
        "valid_alternative_path": "boolean",
        "root_cause_type": "one of: " + ", ".join(sorted(ROOT_CAUSE_TYPES)),
        "root_cause_summary": "Chinese one-sentence root cause",
        "evidence": ["Chinese evidence bullet"],
        "required_missing_tools": ["tool name"],
        "optional_missing_tools": ["tool name"],
        "unexpected_tools": ["tool name"],
        "actionable_fix": "Chinese concrete fix suggestion",
        "confidence": "number 0..1",
    }
    return (
        "Evaluate this benchmark trace. Decide whether the actual tool path and final response are "
        "semantically acceptable for the user request. If the configured expected_tools are too strict, "
        "say so explicitly.\n\n"
        f"Required JSON schema:\n{json.dumps(schema, ensure_ascii=False, indent=2)}\n\n"
        f"Trace payload:\n{json.dumps(payload, ensure_ascii=False, indent=2)}"
    )


def _chat_completion(config: LlmJudgeConfig, system: str, user: str) -> str:
    url = config.base_url.rstrip("/") + "/chat/completions"
    body = {
        "model": config.model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "temperature": 0,
        "max_tokens": 900,
        "response_format": {"type": "json_object"},
    }
    data = json.dumps(body).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    if config.api_key:
        headers["Authorization"] = f"Bearer {config.api_key}"
    request = urllib.request.Request(url, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(request, timeout=config.timeout_seconds) as response:
        payload = json.loads(response.read().decode("utf-8"))
    choices = payload.get("choices")
    if not isinstance(choices, list) or not choices:
        raise RuntimeError("LLM judge returned no choices.")
    message = choices[0].get("message") if isinstance(choices[0], dict) else {}
    content = message.get("content") if isinstance(message, dict) else ""
    if not content:
        raise RuntimeError("LLM judge returned empty content.")
    return str(content)


def _unavailable_result(
    exc: Exception,
    config: LlmJudgeConfig,
    payload_meta: dict[str, Any],
    error_type: str,
) -> dict[str, Any]:
    return {
        "status": "unavailable",
        "error": str(exc),
        "error_type": error_type,
        "model": config.model,
        "request_meta": payload_meta,
    }


def _payload_meta(model: str, payload: dict[str, Any]) -> dict[str, Any]:
    text = json.dumps(payload, ensure_ascii=False, sort_keys=True)
    return {
        "model": model,
        "payload_chars": len(text),
        "payload_bytes": len(text.encode("utf-8")),
    }


def _parse_json_object(text: str) -> dict[str, Any]:
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if not match:
            raise
        value = json.loads(match.group(0))
    if not isinstance(value, dict):
        raise RuntimeError("LLM judge JSON is not an object.")
    return value


def _normalize_result(value: dict[str, Any]) -> dict[str, Any]:
    root_cause = str(value.get("root_cause_type") or "unclear").strip()
    if root_cause not in ROOT_CAUSE_TYPES:
        root_cause = "unclear"
    required_missing = _string_list(value.get("required_missing_tools"))
    optional_missing = _string_list(value.get("optional_missing_tools"))
    valid_alternative = bool(value.get("valid_alternative_path"))
    if root_cause == "eval_expectation_too_strict" or valid_alternative:
        optional_missing = [*optional_missing, *required_missing]
        required_missing = []
    return {
        "overall_pass": bool(value.get("overall_pass")),
        "semantic_score": _clamp_float(value.get("semantic_score"), 0.0),
        "tool_path_sufficient": bool(value.get("tool_path_sufficient")),
        "valid_alternative_path": valid_alternative,
        "root_cause_type": root_cause,
        "root_cause_summary": _shorten(str(value.get("root_cause_summary") or ""), 500),
        "evidence": _string_list(value.get("evidence"))[:6],
        "required_missing_tools": required_missing,
        "optional_missing_tools": sorted(set(optional_missing)),
        "unexpected_tools": _string_list(value.get("unexpected_tools")),
        "actionable_fix": _shorten(str(value.get("actionable_fix") or ""), 500),
        "confidence": _clamp_float(value.get("confidence"), 0.0),
    }


def _read_model_config(path: Path | None) -> dict[str, str]:
    if path is None or not path.exists():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    providers = payload.get("providers")
    provider = {}
    if isinstance(providers, list) and providers:
        default_provider = str(payload.get("default_provider") or "")
        provider = next((item for item in providers if item.get("name") == default_provider), providers[0])
    return {
        "model": str(payload.get("default_model") or ""),
        "base_url": str(provider.get("base_url") or ""),
        "api_key": str(provider.get("api_key") or ""),
    }


def _cache_key(model: str, payload: dict[str, Any]) -> str:
    text = json.dumps({"model": model, "payload": payload}, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _read_cache(cache_dir: Path, key: str) -> dict[str, Any] | None:
    path = cache_dir / f"{key}.json"
    if not path.exists():
        return None
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return None
    return value if isinstance(value, dict) else None


def _write_cache(cache_dir: Path, key: str, value: dict[str, Any]) -> None:
    cache_dir.mkdir(parents=True, exist_ok=True)
    path = cache_dir / f"{key}.json"
    payload = dict(value)
    payload["cached_at"] = int(time.time())
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def _jsonable(value: Any) -> Any:
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    if isinstance(value, tuple) and value:
        return _jsonable(value[0])
    return str(value)


def _string_list(value: Any) -> list[str]:
    if not isinstance(value, list):
        return []
    return [str(item).strip() for item in value if str(item).strip()]


def _clamp_float(value: Any, default: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    return max(0.0, min(1.0, number))


def _shorten(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    return text[: max(0, limit - 15)].rstrip() + "\n...[truncated]"
