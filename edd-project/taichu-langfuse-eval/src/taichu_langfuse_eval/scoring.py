from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from .cases import EvalCase
from .runner import CommandResult
from .agent_trace import AgentThresholds, agent_trace_passed, parse_agent_trace, score_agent_trace
from .agent_scoring_config import AgentScoringConfig, load_agent_scoring_config


@dataclass(frozen=True)
class Score:
    name: str
    value: float
    comment: str


def score_result(case: EvalCase, result: CommandResult, scoring_config: AgentScoringConfig | None = None) -> list[Score]:
    scoring_config = scoring_config or load_agent_scoring_config()
    checks = [
        _score_exit_code(case, result),
        _score_timeout(result),
        *_score_required_text("stdout_contains", result.stdout, case.expect.stdout_contains),
        *_score_required_text("stderr_contains", result.stderr, case.expect.stderr_contains),
        *_score_forbidden_text("stdout_not_contains", result.stdout, case.expect.stdout_not_contains),
        *_score_forbidden_text("stderr_not_contains", result.stderr, case.expect.stderr_not_contains),
        *_score_jsonrpc(case, result),
        *_score_agent_trace(case, result, scoring_config),
    ]
    passed = all(score.value >= 1 for score in checks if _score_is_blocking(score.name))
    return [
        *checks,
        Score("passed", 1.0 if passed else 0.0, "All configured checks passed." if passed else "One or more checks failed."),
        Score("duration_seconds", result.duration_seconds, "Wall-clock command duration."),
    ]


def _score_exit_code(case: EvalCase, result: CommandResult) -> Score:
    expected = case.expect.exit_code
    if expected is None:
        return Score("exit_code_configured", 1.0, "No exit-code expectation configured.")
    if result.exit_code == expected:
        return Score("exit_code", 1.0, f"Exit code matched expected value {expected}.")
    return Score("exit_code", 0.0, f"Expected exit code {expected}, got {result.exit_code}.")


def _score_is_blocking(name: str) -> bool:
    return name in {
        "exit_code",
        "exit_code_configured",
        "not_timed_out",
        "stdout_contains",
        "stderr_contains",
        "stdout_not_contains",
        "stderr_not_contains",
        "jsonrpc_error_code",
        "jsonrpc_result_equals",
        "jsonrpc_result_contains",
        "agent_trace_parse",
        "agent_thresholds",
    }


def _score_timeout(result: CommandResult) -> Score:
    if result.timed_out:
        return Score("not_timed_out", 0.0, "Command timed out.")
    return Score("not_timed_out", 1.0, "Command finished before timeout.")


def _score_required_text(name: str, text: str, needles: tuple[str, ...]) -> list[Score]:
    scores: list[Score] = []
    for needle in needles:
        found = needle in text
        scores.append(
            Score(
                name,
                1.0 if found else 0.0,
                f"Found required text: {needle}" if found else f"Missing required text: {needle}",
            )
        )
    return scores


def _score_agent_trace(case: EvalCase, result: CommandResult, scoring_config: AgentScoringConfig) -> list[Score]:
    if case.kind != "agent_trace":
        return []
    trace = parse_agent_trace(result.stdout)
    if not trace:
        return [Score("agent_trace_parse", 0.0, "stdout did not contain a JSON agent trace.")]
    thresholds = AgentThresholds(
        min_scores=scoring_config.effective_min_scores(case.expect.agent_min_scores),
        max_latency_ms=case.expect.agent_max_latency_ms,
        max_first_frame_ms=case.expect.agent_max_first_frame_ms,
        max_plan_steps=case.expect.agent_max_plan_steps,
        max_tool_calls=case.expect.agent_max_tool_calls,
        task_complexity=str(case.metadata.get("task_complexity") or "") or None,
        scoring_config=scoring_config,
    )
    scored = score_agent_trace(trace, thresholds)
    passed, comment = agent_trace_passed(scored, thresholds)
    return [
        Score("agent_trace_parse", 1.0, "stdout contained a JSON agent trace."),
        *[Score(name, value, score_comment) for name, (value, score_comment) in scored.items()],
        Score("agent_thresholds", 1.0 if passed else 0.0, comment),
    ]


def _score_forbidden_text(name: str, text: str, needles: tuple[str, ...]) -> list[Score]:
    scores: list[Score] = []
    for needle in needles:
        found = needle in text
        scores.append(
            Score(
                name,
                0.0 if found else 1.0,
                f"Forbidden text found: {needle}" if found else f"Forbidden text absent: {needle}",
            )
        )
    return scores


def _score_jsonrpc(case: EvalCase, result: CommandResult) -> list[Score]:
    if case.kind != "jsonrpc":
        return []
    payload = _json_payload(result.stdout)
    response = payload.get("response") if isinstance(payload, dict) else None
    scores: list[Score] = []
    if case.expect.jsonrpc_error_code is not None:
        actual = _jsonrpc_error_code(response)
        expected = case.expect.jsonrpc_error_code
        scores.append(
            Score(
                "jsonrpc_error_code",
                1.0 if actual == expected else 0.0,
                f"Expected JSON-RPC error code {expected}, got {actual}.",
            )
        )
    if case.expect.jsonrpc_result_equals is not None:
        actual = _jsonrpc_result(response)
        expected = case.expect.jsonrpc_result_equals
        scores.append(
            Score(
                "jsonrpc_result_equals",
                1.0 if actual == expected else 0.0,
                "JSON-RPC result matched expected value."
                if actual == expected
                else f"Expected JSON-RPC result {expected!r}, got {actual!r}.",
            )
        )
    if case.expect.jsonrpc_result_contains is not None:
        actual = _jsonrpc_result(response)
        expected = case.expect.jsonrpc_result_contains
        matched = _contains_value(actual, expected)
        scores.append(
            Score(
                "jsonrpc_result_contains",
                1.0 if matched else 0.0,
                "JSON-RPC result contains expected value."
                if matched
                else f"JSON-RPC result does not contain {expected!r}.",
            )
        )
    return scores


def _json_payload(text: str) -> dict[str, Any]:
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        return {}
    return value if isinstance(value, dict) else {}


def _jsonrpc_result(response: Any) -> Any:
    if isinstance(response, dict):
        return response.get("result")
    return None


def _jsonrpc_error_code(response: Any) -> int | None:
    if not isinstance(response, dict):
        return None
    error = response.get("error")
    if not isinstance(error, dict):
        return None
    code = error.get("code")
    return code if isinstance(code, int) else None


def _contains_value(actual: Any, expected: Any) -> bool:
    if isinstance(actual, dict) and isinstance(expected, dict):
        return all(key in actual and _contains_value(actual[key], value) for key, value in expected.items())
    if isinstance(actual, list):
        return any(_contains_value(item, expected) for item in actual)
    if isinstance(actual, str) and isinstance(expected, str):
        return expected in actual
    return actual == expected
