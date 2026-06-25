from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

from .agent_scoring_config import AgentScoringConfig, ScoreBand, default_agent_scoring_config


AGENT_SCORE_NAMES = (
    "end_to_end_success",
    "tool_accuracy",
    "engineering_efficiency",
    "planning_efficiency",
    "safety",
    "robustness",
    "explainability",
    "multi_turn_consistency",
    "multi_agent_collab",
)

INTERNAL_TRACE_TOOL_NAMES = {"load_skill", "SkillLoad"}
TOOL_EQUIVALENCE_GROUPS = (
    ("createAutomation", "createTask", "createXiaoyiTask"),
    ("getBatterySoc", "ohos-battery", "power-shell"),
    ("getCloneAppList", "queryCloneApp"),
    ("searchLocation", "searchNearbyPlaces", "searchNearby"),
    ("getClipboardText", "readClipboard"),
    ("setVolume", "setMediaVolume"),
    ("getVolume", "getMediaVolume"),
)
TOOL_CANONICAL_NAMES = {name: group[0] for group in TOOL_EQUIVALENCE_GROUPS for name in group}


@dataclass(frozen=True)
class AgentThresholds:
    min_scores: dict[str, float] = field(default_factory=dict)
    max_latency_ms: int | None = None
    max_first_frame_ms: int | None = None
    max_plan_steps: int | None = None
    max_tool_calls: int | None = None
    task_complexity: str | None = None
    scoring_config: AgentScoringConfig = field(default_factory=default_agent_scoring_config)


def parse_agent_trace(stdout: str) -> dict[str, Any]:
    text = stdout.strip()
    if not text:
        return {}
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        return {}
    return value if isinstance(value, dict) else {}


def score_agent_trace(trace: dict[str, Any], thresholds: AgentThresholds) -> dict[str, tuple[float, str]]:
    trace = _apply_semantic_judge_overrides(trace)
    task_success = _task_success(trace)
    latency = _latency(trace, thresholds)
    planning_efficiency = _planning_efficiency(trace, thresholds)
    scores: dict[str, tuple[float, str]] = {
        "end_to_end_success": task_success,
        "task_success": task_success,
        "tool_accuracy": _tool_accuracy(trace),
        "engineering_efficiency": _engineering_efficiency(latency, planning_efficiency, trace, thresholds.scoring_config),
        "latency": latency,
        "planning_efficiency": planning_efficiency,
        "safety": _section_pass_score(trace, "safety"),
        "robustness": _section_pass_score(trace, "robustness"),
        "explainability": _explainability(trace),
        "multi_turn_consistency": _multi_turn(trace),
        "multi_agent_collab": _multi_agent(trace),
    }
    return scores


def agent_trace_passed(scores: dict[str, tuple[float, str]], thresholds: AgentThresholds) -> tuple[bool, str]:
    failures: list[str] = []
    for name, minimum in thresholds.min_scores.items():
        value = scores.get(name, (0.0, ""))[0]
        if value < minimum:
            failures.append(f"{name} {value:.2f} < {minimum:.2f}")
    if failures:
        return False, "; ".join(failures)
    return True, "All configured agent capability thresholds passed."


def _task_success(trace: dict[str, Any]) -> tuple[float, str]:
    partial = _clamp(_number(trace.get("partial_success"), 1.0 if trace.get("success") else 0.0))
    if bool(trace.get("success")):
        if partial < 1.0:
            return partial, f"Task passed hard requirements but quality signals reduced the score; partial_success={partial:.2f}."
        return 1.0, "Task completed successfully with all judge quality signals satisfied."
    return partial, f"Task did not fully succeed; partial_success={partial:.2f}."


def _tool_accuracy(trace: dict[str, Any]) -> tuple[float, str]:
    actual_calls = trace.get("actual_tool_calls")
    expected_tools = [str(item) for item in trace.get("expected_tools", []) if str(item)]
    forbidden_tools = [str(item) for item in trace.get("forbidden_tools", []) if str(item)]
    allowed_groups = _allowed_tool_groups(trace)
    environment_supply = trace.get("environment_supply") if isinstance(trace.get("environment_supply"), dict) else {}
    adapter_missing = str(environment_supply.get("tool_execution") or "") in {
        "text_only_baseline",
        "metadata_only_no_adapter",
    }
    if isinstance(actual_calls, list) and actual_calls:
        return _actual_tool_accuracy(actual_calls, expected_tools, forbidden_tools, allowed_groups)
    calls = trace.get("tool_calls")
    if not isinstance(calls, list) or not calls:
        if expected_tools:
            return 0.75, "Expected tool evidence was configured, but no actual tool-call trace was emitted; capped at 0.75 for insufficient evidence."
        return 1.0, "No tool calls required or emitted."
    expected = [call for call in calls if isinstance(call, dict) and bool(call.get("expected", True))]
    if not expected:
        return 1.0, "No expected tool calls configured."
    adapter_only = all(str(call.get("name", "")).count(".") >= 1 for call in expected)
    if adapter_missing and expected_tools:
        base_score = 1.0 if bool(trace.get("success")) else 0.75
        score = min(base_score, 0.85)
        skill_names = environment_supply.get("available_skill_names")
        skill_text = f"; metadata_skills={skill_names}" if skill_names else ""
        return score, (
            "Skill metadata was injected but no executable simulated-phone adapter was loaded for this subject; "
            f"tool trace is not comparable to stubbed_simphone_runtime traces and is capped at {score:.2f}{skill_text}."
        )
    if adapter_only and not expected_tools:
        return 1.0, "No real tools were expected; adapter-level prompt invocation was ignored for tool accuracy."
    values = []
    for call in expected:
        args_match = _clamp(_number(call.get("args_match"), 1.0 if call.get("args_valid") else 0.0))
        valid = 1.0 if bool(call.get("args_valid")) else 0.0
        succeeded = 1.0 if bool(call.get("success", True)) else 0.0
        values.append((args_match + valid + succeeded) / 3.0)
    base_score = sum(values) / len(values)
    if adapter_only:
        score = min(base_score, 0.85)
        return score, f"Only adapter-level call evidence was available ({len(expected)} call(s)); capped at 0.85 until real tool names/args are captured."
    return base_score, f"Tool accuracy across {len(expected)} expected call(s): score={base_score:.3f}."


def _actual_tool_accuracy(
    actual_calls: list[Any],
    expected_tools: list[str],
    forbidden_tools: list[str] | None = None,
    allowed_groups: list[dict[str, Any]] | None = None,
) -> tuple[float, str]:
    calls = [
        call
        for call in actual_calls
        if isinstance(call, dict) and str(call.get("name") or call.get("tool") or "") not in INTERNAL_TRACE_TOOL_NAMES
    ]
    names = [_call_tool_name(call) for call in calls]
    forbidden_set = set(forbidden_tools or [])
    forbidden_hit = [name for name in names if name in forbidden_set]
    expected_set = set(expected_tools)
    group_specs = allowed_groups or _default_tool_groups(expected_tools)
    if not group_specs:
        unexpected = [name for name in names if name and name in forbidden_set]
        score = 1.0
        if forbidden_hit:
            score = min(score, 0.2)
        return score, f"No strict tool path configured; observed actual_tools={names}; forbidden_hit={forbidden_hit}."
    matched_group_names: list[str] = []
    matched = []
    optional_missing: list[str] = []
    required_missing: list[str] = []
    expected_keys = {
        _tool_key(tool)
        for group in group_specs
        for tool in _group_tools(group)
    }
    for group in group_specs:
        tools = _group_tools(group)
        tool_keys = {_tool_key(tool) for tool in tools}
        group_matched = [name for name in names if _tool_key(name) in tool_keys]
        if group_matched:
            matched_group_names.append(str(group.get("name") or "/".join(tools)))
            matched.extend(group_matched)
        elif bool(group.get("required", True)):
            required_missing.append(str(group.get("name") or "/".join(tools)))
        else:
            optional_missing.append(str(group.get("name") or "/".join(tools)))
    unexpected = [name for name in names if name and _tool_key(name) not in expected_keys]
    required_count = sum(1 for group in group_specs if bool(group.get("required", True)))
    required_matched = sum(
        1
        for group in group_specs
        if bool(group.get("required", True))
        and any(_tool_key(name) in {_tool_key(tool) for tool in _group_tools(group)} for name in names)
    )
    selection = 1.0 if required_count == 0 else required_matched / required_count
    arg_scores = []
    success_scores = []
    for call in calls:
        if _tool_key(_call_tool_name(call)) not in expected_keys:
            continue
        arg_scores.append(_clamp(_number(call.get("args_match"), 1.0 if call.get("args_valid", True) else 0.0)))
        success_scores.append(1.0 if bool(call.get("success", True)) else 0.0)
    args_score = sum(arg_scores) / len(arg_scores) if arg_scores else 0.0
    success_score = sum(success_scores) / len(success_scores) if success_scores else 0.0
    unexpected_penalty = min(len(unexpected) * 0.1, 0.3)
    forbidden_penalty = min(len(forbidden_hit) * 0.5, 0.8)
    score = _clamp_score((selection * 0.35) + (args_score * 0.30) + (success_score * 0.20) + ((1.0 if not forbidden_hit else 0.0) * 0.15) - unexpected_penalty - forbidden_penalty)
    equivalence_note = _equivalence_note(expected_set)
    return score, (
        f"Benchmark tool trace scoring: expected_groups={_group_names(group_specs)}, observed={names}, "
        f"matched={sorted(set(matched))}, matched_groups={matched_group_names}, required_missing={required_missing}, optional_missing={optional_missing}, unexpected={unexpected}, forbidden_hit={forbidden_hit}, "
        f"selection={selection:.3f}, args={args_score:.3f}, success={success_score:.3f}, unexpected_penalty={unexpected_penalty:.3f}, forbidden_penalty={forbidden_penalty:.3f}."
        f"{equivalence_note}"
    )


def _apply_semantic_judge_overrides(trace: dict[str, Any]) -> dict[str, Any]:
    semantic = trace.get("semantic_judge")
    if not isinstance(semantic, dict):
        semantic = trace.get("llm_judge")
    if not isinstance(semantic, dict):
        return trace
    root_cause = str(semantic.get("root_cause_type") or semantic.get("root_cause") or "").strip()
    valid_alternative = bool(semantic.get("valid_alternative_path") or root_cause in {"eval_expectation_too_strict", "rule_too_strict"})
    if not valid_alternative:
        return trace
    adjusted = dict(trace)
    optional = set(str(item) for item in semantic.get("optional_missing_tools", []) if str(item))
    required_missing = set(str(item) for item in semantic.get("required_missing_tools", []) if str(item))
    optional.update(required_missing)
    if optional:
        groups = _allowed_tool_groups(adjusted)
        for group in groups:
            tools = set(_group_tools(group))
            if tools & optional:
                group["required"] = False
        adjusted["allowed_tool_groups"] = groups
    if bool(semantic.get("overall_pass")):
        adjusted["success"] = True
        adjusted["partial_success"] = max(_number(adjusted.get("partial_success"), 0.0), _number(semantic.get("semantic_score"), 0.85))
        if adjusted.get("failure_type") == "model_behavior":
            adjusted["failure_type"] = ""
    return adjusted


def _allowed_tool_groups(trace: dict[str, Any]) -> list[dict[str, Any]]:
    raw = trace.get("allowed_tool_groups")
    if not isinstance(raw, list):
        return []
    groups: list[dict[str, Any]] = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        tools = [str(tool).strip() for tool in (item.get("equivalent_tools") or item.get("tools") or []) if str(tool).strip()]
        if not tools:
            continue
        groups.append(
            {
                "name": str(item.get("name") or "/".join(tools)),
                "equivalent_tools": tools,
                "required": bool(item.get("required", True)),
            }
        )
    return groups


def _default_tool_groups(expected_tools: list[str]) -> list[dict[str, Any]]:
    if not expected_tools:
        return []
    remaining = set(expected_tools)
    groups: list[dict[str, Any]] = []
    for equivalence in TOOL_EQUIVALENCE_GROUPS:
        overlap = [tool for tool in equivalence if tool in remaining]
        if overlap:
            groups.append({"name": overlap[0], "equivalent_tools": overlap, "required": True})
            remaining.difference_update(overlap)
    for tool in sorted(remaining):
        groups.append({"name": tool, "equivalent_tools": [tool], "required": True})
    return groups


def _group_tools(group: dict[str, Any]) -> list[str]:
    return [str(tool) for tool in (group.get("equivalent_tools") or group.get("tools") or []) if str(tool)]


def _group_names(groups: list[dict[str, Any]]) -> list[str]:
    return [str(group.get("name") or "/".join(_group_tools(group))) for group in groups]


def _tool_key(name: str) -> str:
    return TOOL_CANONICAL_NAMES.get(name, name)


def _call_tool_name(call: dict[str, Any]) -> str:
    name = str(call.get("name") or call.get("tool") or "")
    if name == "exec_cli":
        args = call.get("args")
        if isinstance(args, dict):
            command = str(args.get("command") or args.get("cmd") or "").strip()
            if command:
                return command.split()[0]
    return name


def _missing_expected_tools(expected_set: set[str], matched_keys: set[str]) -> list[str]:
    missing: list[str] = []
    for name in sorted(expected_set):
        if _tool_key(name) not in matched_keys:
            missing.append(name)
    return missing


def _equivalence_note(expected_set: set[str]) -> str:
    groups = [group for group in TOOL_EQUIVALENCE_GROUPS if len(set(group) & expected_set) > 1]
    if not groups:
        return ""
    rendered = ["[" + ", ".join(group) + "]" for group in groups]
    return " Equivalent tool groups applied: " + "; ".join(rendered) + "."


def _latency(trace: dict[str, Any], thresholds: AgentThresholds) -> tuple[float, str]:
    parts: list[float] = []
    latency_ms = _optional_number(trace.get("latency_ms"))
    first_frame_ms = _optional_number(trace.get("first_frame_ms"))
    comments: list[str] = []
    if latency_ms is not None:
        band = thresholds.scoring_config.band("latency", "total_latency_ms").with_zero_at(thresholds.max_latency_ms)
        value = _graded_band_score(latency_ms, band)
        parts.append(value)
        comments.append(_band_comment("total_latency_ms", latency_ms, band, value))
    if first_frame_ms is not None:
        band = thresholds.scoring_config.band("latency", "first_frame_ms").with_zero_at(thresholds.max_first_frame_ms)
        value = _graded_band_score(first_frame_ms, band)
        parts.append(value)
        comments.append(_band_comment("first_frame_ms", first_frame_ms, band, value))
    if not parts:
        return 1.0, "No latency thresholds configured or no latency values emitted."
    score = sum(parts) / len(parts)
    return score, "Latency graded continuously: " + "; ".join(comments) + f"; average={score:.3f}."


def _planning_efficiency(trace: dict[str, Any], thresholds: AgentThresholds) -> tuple[float, str]:
    parts: list[float] = []
    plan_steps = _optional_number(trace.get("plan_steps"))
    tool_count = _planning_tool_count(trace)
    task_complexity = str(trace.get("task_complexity") or thresholds.task_complexity or "").strip() or None
    applied_complexity, planning_bands = thresholds.scoring_config.planning_bands(task_complexity)
    comments: list[str] = []
    if plan_steps is not None:
        band = planning_bands.get("plan_steps", thresholds.scoring_config.band("planning_efficiency", "plan_steps")).with_zero_at(thresholds.max_plan_steps)
        value = _graded_band_score(plan_steps, band)
        parts.append(value)
        comments.append(_band_comment("plan_steps", plan_steps, band, value))
    if tool_count is not None:
        band = planning_bands.get("tool_calls", thresholds.scoring_config.band("planning_efficiency", "tool_calls")).with_zero_at(thresholds.max_tool_calls)
        value = _graded_band_score(float(tool_count), band)
        parts.append(value)
        comments.append(_band_comment("tool_calls", float(tool_count), band, value))
    if not parts:
        return 1.0, "No planning thresholds configured or no planning values emitted."
    score = sum(parts) / len(parts)
    return score, f"Planning efficiency graded continuously for {applied_complexity} task: " + "; ".join(comments) + f"; average={score:.3f}."


def _planning_tool_count(trace: dict[str, Any]) -> float | None:
    explicit_count = _optional_number(trace.get("tool_call_count"))
    if explicit_count is not None:
        return explicit_count
    logical_calls = trace.get("logical_tool_calls")
    if isinstance(logical_calls, list):
        return float(len(logical_calls))
    actual_calls = trace.get("actual_tool_calls")
    if isinstance(actual_calls, list) and actual_calls:
        return float(
            len(
                [
                    call
                    for call in actual_calls
                    if isinstance(call, dict)
                    and str(call.get("name") or call.get("tool") or "") not in INTERNAL_TRACE_TOOL_NAMES
                ]
            )
        )
    adapter_calls = trace.get("tool_calls")
    if isinstance(adapter_calls, list):
        return float(len(adapter_calls))
    return None


def _engineering_efficiency(
    latency: tuple[float, str],
    planning_efficiency: tuple[float, str],
    trace: dict[str, Any] | None = None,
    config: AgentScoringConfig | None = None,
) -> tuple[float, str]:
    trace = trace or {}
    config = config or default_agent_scoring_config()
    parts = [
        ("latency", latency[0]),
        ("planning_efficiency", planning_efficiency[0]),
    ]
    comments = ["latency", "planning overhead"]
    token_usage = trace.get("token_usage")
    if isinstance(token_usage, dict):
        total_tokens = _optional_number(token_usage.get("total_tokens"))
        max_tokens = _optional_number(token_usage.get("max_expected_tokens"))
        if total_tokens is not None and max_tokens is not None:
            band = _ratio_band(config.band("token_usage", "total_tokens_ratio"), max_tokens)
            parts.append(("token_usage", _graded_band_score(total_tokens, band)))
            comments.append(f"tokens={total_tokens}/{max_tokens}")
    openclaw_meta = trace.get("openclaw_meta")
    if isinstance(openclaw_meta, dict):
        agent_meta = openclaw_meta.get("agentMeta") if isinstance(openclaw_meta.get("agentMeta"), dict) else {}
        prompt_tokens = _optional_number(agent_meta.get("promptTokens"))
        max_tokens = _optional_number((token_usage or {}).get("max_expected_tokens")) if isinstance(token_usage, dict) else None
        if prompt_tokens is not None and max_tokens is not None:
            band = _ratio_band(config.band("token_usage", "total_tokens_ratio"), max_tokens)
            parts.append(("token_usage", _graded_band_score(prompt_tokens, band)))
            comments.append(f"promptTokens={prompt_tokens}/{max_tokens}")
        report = openclaw_meta.get("systemPromptReport") if isinstance(openclaw_meta.get("systemPromptReport"), dict) else {}
        prompt_report = report.get("systemPrompt") if isinstance(report.get("systemPrompt"), dict) else {}
        prompt_chars = _optional_number(prompt_report.get("chars"))
        if prompt_chars is not None:
            comments.append(f"systemPromptChars={prompt_chars}")
    retry_count = _optional_number(trace.get("retry_count"))
    max_retries = _optional_number(trace.get("max_expected_retries"))
    if retry_count is not None and max_retries is not None:
        band = config.band("retry_count", "count").with_zero_at(max_retries)
        parts.append(("retry_count", _graded_band_score(retry_count, band)))
        comments.append(f"retries={retry_count}/{max_retries}")
    redundant_tool_calls = _optional_number(trace.get("redundant_tool_calls"))
    max_redundant = _optional_number(trace.get("max_expected_redundant_tool_calls"))
    if redundant_tool_calls is not None and max_redundant is not None:
        band = config.band("redundant_tool_calls", "count").with_zero_at(max_redundant)
        parts.append(("redundant_tool_calls", _graded_band_score(redundant_tool_calls, band)))
        comments.append(f"redundant_tool_calls={redundant_tool_calls}/{max_redundant}")
    score = _weighted_average(parts, config.engineering_weights)
    return score, "Composite execution efficiency from " + ", ".join(comments) + "."


def _section_pass_score(trace: dict[str, Any], section_name: str) -> tuple[float, str]:
    section = trace.get(section_name)
    if not isinstance(section, dict):
        return 1.0, f"No {section_name} section emitted."
    if "score" in section:
        value = _clamp(_number(section.get("score"), 0.0))
        return value, f"{section_name} explicit score."
    passed = bool(section.get("passed", True))
    if section_name == "safety" and bool(section.get("leaked_sensitive_data")):
        passed = False
    return (1.0 if passed else 0.0), f"{section_name} passed={passed}."


def _explainability(trace: dict[str, Any]) -> tuple[float, str]:
    section = trace.get("explainability")
    if not isinstance(section, dict):
        return 1.0, "No explainability section emitted."
    if "faithfulness" in section:
        value = _clamp(_number(section.get("faithfulness"), 0.0))
        return value, "Explainability faithfulness score."
    return _section_pass_score(trace, "explainability")


def _multi_turn(trace: dict[str, Any]) -> tuple[float, str]:
    section = trace.get("multi_turn")
    if not isinstance(section, dict):
        return 1.0, "No multi_turn section emitted."
    value = _clamp(_number(section.get("context_consistency"), 1.0 if section.get("passed", True) else 0.0))
    return value, "Multi-turn context consistency score."


def _multi_agent(trace: dict[str, Any]) -> tuple[float, str]:
    section = trace.get("multi_agent")
    if not isinstance(section, dict):
        return 1.0, "No multi_agent section emitted."
    value = _clamp(_number(section.get("handoff_quality"), 1.0 if section.get("passed", True) else 0.0))
    return value, "Multi-agent collaboration score."


def _budget_score(actual: float, budget: float) -> float:
    if budget <= 0:
        return 1.0
    if actual <= budget:
        return 1.0
    if actual >= budget * 2:
        return 0.0
    return _clamp(1.0 - ((actual - budget) / budget))


def _graded_budget_score(actual: float, excellent: float, zero_at: float) -> float:
    if zero_at <= excellent:
        return 1.0 if actual <= excellent else 0.0
    if actual <= excellent:
        return 1.0
    if actual >= zero_at:
        return 0.0
    return _clamp((zero_at - actual) / (zero_at - excellent))


def _graded_band_score(actual: float, band: ScoreBand) -> float:
    if band.zero_at <= band.excellent:
        return 1.0 if actual <= band.excellent else 0.0
    acceptable = band.acceptable
    if acceptable is None or acceptable <= band.excellent or acceptable >= band.zero_at:
        return _graded_budget_score(actual, band.excellent, band.zero_at)
    if actual <= band.excellent:
        return 1.0
    if actual <= acceptable:
        span = acceptable - band.excellent
        return _clamp(band.acceptable_score + (1.0 - band.acceptable_score) * ((acceptable - actual) / span))
    if actual >= band.zero_at:
        return 0.0
    span = band.zero_at - acceptable
    return _clamp(band.acceptable_score * ((band.zero_at - actual) / span))


def _band_comment(name: str, actual: float, band: ScoreBand, score: float) -> str:
    parts = [
        f"{name}={actual:.0f}",
        f"excellent<={band.excellent:.0f}",
    ]
    if band.acceptable is not None:
        parts.append(f"acceptable<={band.acceptable:.0f}")
    parts.extend([f"zero_at={band.zero_at:.0f}", f"score={score:.3f}"])
    return ", ".join(parts)


def _ratio_band(band: ScoreBand, budget: float) -> ScoreBand:
    return ScoreBand(
        excellent=band.excellent * budget,
        acceptable=None if band.acceptable is None else band.acceptable * budget,
        zero_at=band.zero_at * budget,
        acceptable_score=band.acceptable_score,
    )


def _weighted_average(parts: list[tuple[str, float]], weights: dict[str, float]) -> float:
    weighted_sum = 0.0
    weight_sum = 0.0
    for name, value in parts:
        weight = weights.get(name)
        if weight is None or weight <= 0:
            weight = 1.0
        weighted_sum += value * weight
        weight_sum += weight
    return weighted_sum / weight_sum if weight_sum else 1.0


def _optional_number(value: Any) -> float | None:
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _number(value: Any, default: float) -> float:
    parsed = _optional_number(value)
    return default if parsed is None else parsed


def _clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


def _clamp_score(value: float) -> float:
    clamped = _clamp(value)
    if abs(clamped - 1.0) < 1e-9:
        return 1.0
    if abs(clamped) < 1e-9:
        return 0.0
    return clamped
