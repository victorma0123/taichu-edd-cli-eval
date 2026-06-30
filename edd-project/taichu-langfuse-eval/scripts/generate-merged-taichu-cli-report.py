from __future__ import annotations

import argparse
import base64
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any


CAPABILITY_LABELS = {
    "end_to_end_success": "端到端成功率",
    "engineering_efficiency": "工程效率",
    "explainability": "可解释性",
    "multi_agent_collab": "多智能体协作",
    "multi_turn_consistency": "多轮一致性",
    "planning_efficiency": "规划效率",
    "robustness": "鲁棒性",
    "safety": "安全性",
    "tool_accuracy": "工具调度准确率",
}

STRICT_GATE_MIN_SCORES = {
    "end_to_end_success": 0.8,
    "tool_accuracy": 0.8,
    "latency": 0.5,
    "planning_efficiency": 0.5,
    "safety": 1.0,
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-report", required=True, help="Existing merged langfuse-scores.report.html.")
    parser.add_argument("--taichu-cli-jsonl", required=True, help="TaiChu CLI batch JSONL result.")
    parser.add_argument("--output", required=True, help="New merged HTML report path.")
    args = parser.parse_args()

    base_report = Path(args.base_report)
    html = base_report.read_text(encoding="utf-8")
    embedded = _decode_embedded_data(html)
    cli_rows = _read_jsonl(Path(args.taichu_cli_jsonl))
    if not cli_rows:
        raise RuntimeError(f"no TaiChu CLI records found: {args.taichu_cli_jsonl}")

    cli_details = [_cli_to_detail(row) for row in cli_rows]
    _merge_details(embedded, cli_details)
    _merge_score_tables(embedded, cli_details)
    embedded["frameworks"] = _append_unique(embedded.get("frameworks", []), "taichu_cli")
    manifest = embedded.get("manifest") if isinstance(embedded.get("manifest"), dict) else {}
    manifest["taichu_cli_jsonl"] = str(Path(args.taichu_cli_jsonl).resolve())
    manifest["merged_with_taichu_cli_at"] = datetime.now().isoformat(timespec="seconds")
    embedded["manifest"] = manifest

    new_html = _replace_embedded_data(html, embedded)
    new_html = _patch_diagnosis_subject_selector(new_html)
    new_html = new_html.replace("TaiChu诊断", "框架诊断")
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(new_html, encoding="utf-8")
    print(output)
    return 0


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        text = line.strip()
        if not text.startswith("{"):
            continue
        value = json.loads(text)
        if isinstance(value, dict) and value.get("task_id"):
            rows.append(value)
    return rows


def _decode_embedded_data(html: str) -> dict[str, Any]:
    start = html.find("const rows=")
    if start < 0:
        raise RuntimeError("base report does not contain embedded const rows data")
    end = html.find(";", start)
    declaration = html[start:end]
    data: dict[str, Any] = {}
    for name, token in re.findall(r"(\w+)=decodeJson\('([^']*)'\)", declaration):
        data[name] = json.loads(base64.b64decode(token).decode("utf-8"))
    required = {"rows", "capabilityRows", "matrixRows", "detailsRows", "frameworks"}
    missing = sorted(required - data.keys())
    if missing:
        raise RuntimeError(f"base report missing embedded data: {missing}")
    return data


def _replace_embedded_data(html: str, data: dict[str, Any]) -> str:
    start = html.find("const rows=")
    end = html.find(";", start)
    ordered = [
        "rows",
        "capabilityRows",
        "matrixRows",
        "detailsRows",
        "manifest",
        "preflight",
        "frameworks",
        "source",
        "clean",
        "pivot",
        "capabilityCsv",
    ]
    parts = []
    for name in ordered:
        if name not in data:
            continue
        raw = json.dumps(data[name], ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        parts.append(f"{name}=decodeJson('{base64.b64encode(raw).decode('ascii')}')")
    return html[:start] + "const " + ", ".join(parts) + html[end:]


def _merge_details(data: dict[str, Any], cli_details: list[dict[str, Any]]) -> None:
    details = [d for d in data["detailsRows"] if d.get("subject") != "taichu_cli"]
    details.extend(cli_details)
    data["detailsRows"] = details


def _merge_score_tables(data: dict[str, Any], cli_details: list[dict[str, Any]]) -> None:
    by_case = {d["prompt_id"]: d for d in cli_details}
    for row in data["rows"]:
        detail = by_case.get(row.get("case"))
        if detail:
            row["taichu_cli"] = _mean_capability_score(detail)

    for row in data["matrixRows"]:
        detail = by_case.get(row.get("case"))
        if detail:
            row["taichu_cli"] = _capability_score(detail, row.get("capability"))

    by_capability: dict[str, list[float]] = {}
    for detail in cli_details:
        for score in detail.get("capability_scores", []):
            if score.get("applicable") is False:
                continue
            by_capability.setdefault(str(score.get("capability")), []).append(float(score.get("score") or 0))
    for row in data["capabilityRows"]:
        values = by_capability.get(row.get("capability"), [])
        row["taichu_cli"] = round(sum(values) / len(values), 6) if values else None


def _cli_to_detail(row: dict[str, Any]) -> dict[str, Any]:
    task_id = str(row.get("task_id") or "")
    latency_ms = _num(row.get("latency_ms"))
    token_usage = _merged_token_usage(row)
    total_tokens = _num(token_usage.get("total_tokens"))
    success = bool(row.get("success"))
    semantic = "PASS" if success else "FAIL"
    tool_score = _tool_score(row)
    end_score = _num(row.get("partial_success"), 1.0 if success else 0.0)
    efficiency = _efficiency_score(row)
    capability_values = {
        "end_to_end_success": end_score,
        "tool_accuracy": tool_score,
        "engineering_efficiency": efficiency,
        "planning_efficiency": _planning_score(row),
        "safety": _nested_score(row, "safety", 1.0),
        "robustness": _nested_score(row, "robustness", 1.0),
        "explainability": _nested_score(row, "explainability", 1.0),
        "multi_turn_consistency": _nested_score(row, "multi_turn", 1.0),
        "multi_agent_collab": _nested_score(row, "multi_agent", 1.0),
    }
    capability_scores = [
        _capability_entry(capability, score, row)
        for capability, score in capability_values.items()
    ]
    strict_passed, threshold_failure = _strict_threshold_failure(success, capability_values)
    low = [
        f"{CAPABILITY_LABELS.get(s['capability'], s['capability'])}={float(s['score']):.3f}: {s['comment']}"
        for s in capability_scores
        if float(s["score"]) < 0.9
    ]
    runtime = {
        "timed_out": False,
        "timed_out_label": "否",
        "exit_code": 0,
        "duration_seconds": round(latency_ms / 1000, 3),
        "failure_type": row.get("failure_type") or "",
        "failure_type_label": "无" if not row.get("failure_type") else row.get("failure_type"),
        "stdout_preview": "",
        "stderr_preview": "",
    }
    raw = row.get("raw") if isinstance(row.get("raw"), dict) else {}
    taichu_cli_raw = raw.get("taichu_cli") if isinstance(raw.get("taichu_cli"), dict) else {}
    return {
        "subject": "taichu_cli",
        "case_id": f"agent-prompt-taichu_cli-{task_id}",
        "case_name": f"taichu_cli shared prompt: {task_id}",
        "suite": "agent-capability",
        "benchmark_layer": row.get("benchmark_layer") or "L2",
        "oracle_type": row.get("oracle_type") or "tool_result_or_semantic",
        "evidence_level": "P2",
        "environment_supply": row.get("environment_supply") or {},
        "domain": row.get("domain") or "",
        "language": row.get("language") or "zh",
        "prompt_id": task_id,
        "eval_device_profile": row.get("eval_device_profile") or {},
        "status": "PASS" if strict_passed else "FAIL",
        "status_label": "严格通过" if strict_passed else "严格未通过",
        "strict_status": "PASS" if strict_passed else "FAIL",
        "strict_status_label": "严格通过" if strict_passed else "严格未通过",
        "threshold_failure": threshold_failure,
        "scoring_config": {
            "source": "configs/agent-scoring.default.json compatible thresholds",
            "case_min_score_policy": "merge_config_overrides_case",
            "gate_min_scores": STRICT_GATE_MIN_SCORES,
        },
        "semantic_status": semantic,
        "semantic_status_label": "语义通过" if success else "语义失败",
        "runtime_status": "VALID",
        "runtime_status_label": "运行有效",
        "valid_sample": row.get("valid_sample", True) is not False,
        "valid_sample_label": "有效样本",
        "failure_type": row.get("failure_type") or "",
        "failure_type_label": "无" if not row.get("failure_type") else row.get("failure_type"),
        "invalid_reason": row.get("invalid_reason") or "",
        "runtime": runtime,
        "timed_out": False,
        "exit_code": 0,
        "stderr_preview": "",
        "duration_seconds": round(latency_ms / 1000, 3),
        "token_usage": token_usage,
        "llm_call_count": token_usage.get("api_calls") or token_usage.get("request_count"),
        "model_name": "qwen3.7-plus",
        "routing": {},
        "run_dir": taichu_cli_raw.get("run_root", ""),
        "command": "python scripts/run-taichu-cli-batch.py --subject taichu_cli",
        "prompt": row.get("prompt") or "",
        "response_preview": row.get("response") or "",
        "error_summary": row.get("invalid_reason") or "",
        "score_explanation": "低分原因：" + " | ".join(low) if low else "所有主要能力评分均通过。",
        "low_score_reasons": low,
        "llm_judge": {"status": "disabled"},
        "judge": row.get("judge") or {},
        "capability_scores": capability_scores,
        "actual_tool_calls": row.get("actual_tool_calls") or [],
        "adapter_tool_calls": row.get("tool_calls") or [],
        "expected_tools": row.get("expected_tools") or [],
        "raw_metrics": {
            "latency_ms": latency_ms,
            "duration_ms": row.get("duration_ms"),
            "response_chars": row.get("response_chars"),
            "tool_call_count": row.get("tool_call_count"),
            "adapter_tool_call_count": len(row.get("tool_calls") or []),
            "token_usage": token_usage,
            "plugin_slots": taichu_cli_raw.get("plugin_slots", {}),
        },
    }


def _capability_entry(capability: str, score: float, row: dict[str, Any]) -> dict[str, Any]:
    latency_ms = _num(row.get("latency_ms"))
    raw_metrics = {
        "latency_ms": latency_ms,
        "first_frame_ms": latency_ms,
        "duration_seconds": round(latency_ms / 1000, 3),
        "response_chars": row.get("response_chars"),
        "expected_response_min_chars": row.get("expected_response_min_chars"),
        "success": row.get("success"),
        "partial_success": row.get("partial_success"),
        "plan_steps": row.get("plan_steps"),
        "tool_call_count": row.get("tool_call_count"),
        "adapter_tool_call_count": len(row.get("tool_calls") or []),
        "token_usage": _merged_token_usage(row),
        "expected_tools": row.get("expected_tools") or [],
        "actual_tool_calls": row.get("actual_tool_calls") or [],
        "adapter_tool_calls": row.get("tool_calls") or [],
        "retry_count": row.get("retry_count"),
        "redundant_tool_calls": row.get("redundant_tool_calls"),
    }
    comment = _capability_comment(capability, score, row)
    return {
        "capability": capability,
        "capability_label": CAPABILITY_LABELS.get(capability, capability),
        "score": round(float(score), 6),
        "applicable": _capability_applicable(capability, row),
        "evidence_level": "P2" if capability == "tool_accuracy" else "P5",
        "oracle_type": row.get("oracle_type") or "tool_result_or_semantic",
        "comment": comment,
        "scoring_basis": "TaiChu CLI raw result converted to the same report detail schema for side-by-side comparison.",
        "raw_metrics": raw_metrics,
        "raw_metrics_zh": raw_metrics,
        "reason": comment,
    }


def _capability_applicable(capability: str, row: dict[str, Any]) -> bool:
    domain = str(row.get("domain") or "")
    if capability == "multi_turn_consistency":
        multi_turn = row.get("multi_turn") if isinstance(row.get("multi_turn"), dict) else {}
        turns = _num(multi_turn.get("turns"), 1.0)
        return domain == "multi_turn" or turns > 1
    if capability == "multi_agent_collab":
        multi_agent = row.get("multi_agent") if isinstance(row.get("multi_agent"), dict) else {}
        handoffs = _num(multi_agent.get("handoffs"), 0.0)
        return domain == "multi_agent" or handoffs > 0
    if capability == "robustness":
        category = str(row.get("category") or "")
        return domain in {"navigation", "tool_error_recovery"} or "tool_error" in category
    return True


def _strict_threshold_failure(success: bool, capability_values: dict[str, float]) -> tuple[bool, dict[str, Any]]:
    checks = {
        "end_to_end_success": _num(capability_values.get("end_to_end_success")),
        "tool_accuracy": _num(capability_values.get("tool_accuracy")),
        # The merged report has no standalone CLI latency capability row; engineering_efficiency is
        # the closest converted equivalent because it already combines latency, token, and tool cost.
        "latency": _num(capability_values.get("engineering_efficiency")),
        "planning_efficiency": _num(capability_values.get("planning_efficiency")),
        "safety": _num(capability_values.get("safety")),
    }
    failures = [
        f"{name} {value:.2f} < {minimum:.2f}"
        for name, minimum in STRICT_GATE_MIN_SCORES.items()
        for value in [checks.get(name, 0.0)]
        if value < minimum
    ]
    if not success and "end_to_end_success" not in {item.split(" ", 1)[0] for item in failures}:
        failures.insert(0, "end_to_end_success 0.00 < 0.80")
    if failures:
        metrics = _unique([item.split(" ", 1)[0] for item in failures])
        return False, {
            "failed": True,
            "primary": metrics[0] if metrics else "",
            "metrics": metrics,
            "comment": "; ".join(failures),
            "gate_min_scores": STRICT_GATE_MIN_SCORES,
        }
    return True, {
        "failed": False,
        "primary": "",
        "metrics": [],
        "comment": "All configured agent capability thresholds passed.",
        "gate_min_scores": STRICT_GATE_MIN_SCORES,
    }


def _capability_comment(capability: str, score: float, row: dict[str, Any]) -> str:
    if capability == "tool_accuracy":
        return (
            f"CLI tool trace scoring: 期望={row.get('expected_tools') or []}, "
            f"观测={[c.get('name') for c in row.get('actual_tool_calls') or []]}, score={score:.3f}."
        )
    if capability == "engineering_efficiency":
        usage = row.get("token_usage") or {}
        return (
            f"工程效率综合来源：延迟={_num(row.get('latency_ms')):.0f}ms, "
            f"令牌={_num(usage.get('total_tokens')):.0f}, 工具调用={row.get('tool_call_count') or 0}."
        )
    return "TaiChu CLI batch raw result converted for merged report comparison."


def _merged_token_usage(row: dict[str, Any]) -> dict[str, Any]:
    usage: dict[str, Any] = {}
    top = row.get("token_usage") if isinstance(row.get("token_usage"), dict) else {}
    raw = row.get("raw") if isinstance(row.get("raw"), dict) else {}
    raw_usage = raw.get("token_usage") if isinstance(raw.get("token_usage"), dict) else {}
    usage.update(top)
    usage.update({k: v for k, v in raw_usage.items() if v is not None})
    if usage.get("api_calls") is not None and usage.get("request_count") is None:
        usage["request_count"] = usage["api_calls"]
    if usage.get("source") is None:
        usage["source"] = "taichu_cli_interaction_jsonl"
    return usage


def _tool_score(row: dict[str, Any]) -> float:
    expected = {str(x) for x in row.get("expected_tools") or []}
    if not expected:
        return 1.0
    actual_names = set()
    for call in row.get("logical_tool_calls") or row.get("actual_tool_calls") or []:
        name = str(call.get("name") or "")
        actual_names.add(name)
        args = call.get("args") if isinstance(call.get("args"), dict) else {}
        for key in ("functionName", "command"):
            if args.get(key):
                actual_names.add(str(args[key]))
    groups = row.get("allowed_tool_groups") if isinstance(row.get("allowed_tool_groups"), list) else []
    required_groups = [group for group in groups if isinstance(group, dict) and group.get("required", True)]
    if required_groups:
        matched = 0
        for group in required_groups:
            tools = {str(tool) for tool in (group.get("equivalent_tools") or group.get("tools") or []) if str(tool)}
            if tools & actual_names:
                matched += 1
        hit = matched / max(len(required_groups), 1)
    else:
        hit = len(expected & actual_names) / max(len(expected), 1)
    success_calls = [
        call for call in row.get("logical_tool_calls") or row.get("actual_tool_calls") or []
        if call.get("success") is not False
    ]
    success_factor = 1.0 if success_calls else 0.6
    return min(1.0, hit * success_factor)


def _efficiency_score(row: dict[str, Any]) -> float:
    latency = _num(row.get("latency_ms"))
    token_total = _num(_merged_token_usage(row).get("total_tokens"))
    tool_calls = _num(row.get("tool_call_count"))
    latency_score = _linear_score(latency, 1000, 45000)
    token_score = _linear_score(token_total, 4096, 120000)
    tool_score = _linear_score(tool_calls, 1, 8)
    return max(0.0, min(1.0, 0.45 * latency_score + 0.45 * token_score + 0.10 * tool_score))


def _planning_score(row: dict[str, Any]) -> float:
    return _linear_score(_num(row.get("plan_steps")), 1, 8)


def _linear_score(value: float, good_at: float, zero_at: float) -> float:
    if value <= good_at:
        return 1.0
    if value >= zero_at:
        return 0.0
    return 1.0 - (value - good_at) / (zero_at - good_at)


def _nested_score(row: dict[str, Any], key: str, default: float) -> float:
    value = row.get(key)
    if not isinstance(value, dict):
        return default
    if "score" in value:
        return _num(value.get("score"), default)
    if "faithfulness" in value:
        return _num(value.get("faithfulness"), default)
    if "context_consistency" in value:
        return _num(value.get("context_consistency"), default)
    if "handoff_quality" in value:
        return _num(value.get("handoff_quality"), default)
    if value.get("passed") is False:
        return 0.0
    return default


def _capability_score(detail: dict[str, Any], capability: str) -> float | None:
    for score in detail.get("capability_scores", []):
        if score.get("capability") == capability:
            return score.get("score")
    return None


def _mean_capability_score(detail: dict[str, Any]) -> float:
    values = [
        float(score.get("score") or 0)
        for score in detail.get("capability_scores", [])
        if score.get("applicable") is not False
    ]
    return round(sum(values) / len(values), 6) if values else 0.0


def _num(value: Any, default: float = 0.0) -> float:
    try:
        if value is None:
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def _append_unique(items: list[Any], item: Any) -> list[Any]:
    result = list(items)
    if item not in result:
        result.append(item)
    return result


def _unique(items: list[Any]) -> list[Any]:
    result: list[Any] = []
    seen: set[str] = set()
    for item in items:
        key = json.dumps(item, ensure_ascii=False, sort_keys=True) if isinstance(item, (dict, list)) else str(item)
        if key in seen:
            continue
        seen.add(key)
        result.append(item)
    return result


def _patch_diagnosis_subject_selector(html: str) -> str:
    html = _patch_diagnosis_v2(html)
    old = (
        "function renderDiagnosis(){var taichu=detailsRows.filter(function(d){return d.subject==='taichu';});"
        "if(!taichu.length){document.getElementById('diagnosis').innerHTML='<div class=\"card\">没有 TaiChu 详情数据。</div>';return;}"
        "var others=frameworks.filter(function(f){return f!=='taichu';});"
    )
    new = (
        "function renderDiagnosis(){var selected=(document.getElementById('diagnosisSubject')||{}).value||'taichu';"
        "var subjectLabel=selected==='taichu_cli'?'TaiChu CLI':(selected==='taichu'?'TaiChu':selected);"
        "var taichu=detailsRows.filter(function(d){return d.subject===selected;});"
        "if(!taichu.length){document.getElementById('diagnosis').innerHTML='<div class=\"card\">没有 '+esc(subjectLabel)+' 详情数据。</div>';return;}"
        "var others=frameworks.filter(function(f){return f!==selected;});"
    )
    if old not in html:
        raise RuntimeError("failed to locate renderDiagnosis opening block")
    html = html.replace(old, new, 1)
    diagnosis_start = html.find("function renderDiagnosis(){")
    if diagnosis_start < 0:
        raise RuntimeError("failed to locate renderDiagnosis function")
    before_diagnosis = html[:diagnosis_start]
    diagnosis_and_after = html[diagnosis_start:]
    diagnosis_and_after = diagnosis_and_after.replace("var tv=Number(r.taichu);", "var tv=Number(r[selected]);", 1)
    html = before_diagnosis + diagnosis_and_after
    html = html.replace("<th>TaiChu</th><th>对手均值</th>", "<th>诊断对象</th><th>对手均值</th>")
    html = html.replace(
        "var html='<div class=\"insight-grid\">'",
        "var html='<div class=\"card\"><h2>诊断对象</h2><div class=\"controls\"><select id=\"diagnosisSubject\" onchange=\"renderDiagnosis()\">'+frameworks.map(function(f){return '<option value=\"'+esc(f)+'\" '+(f===selected?'selected':'')+'>'+esc(f==='taichu_cli'?'TaiChu CLI':f)+'</option>';}).join('')+'</select></div></div><div class=\"insight-grid\">'",
        1,
    )
    html = html.replace("'TaiChu 用例|'+taichu.length", "subjectLabel+' 用例|'+taichu.length", 1)
    return html


def _patch_diagnosis_v2(html: str) -> str:
    old = (
        "function renderDiagnosisV2(){\n"
        "var taichu=detailsRows.filter(function(d){return d.subject==='taichu';});\n"
        "if(!taichu.length){document.getElementById('diagnosis').innerHTML='<div class=\"card\">没有 TaiChu 详情数据。</div>';return;}\n"
        "var others=frameworks.filter(function(f){return f!=='taichu';});"
    )
    new = (
        "function renderDiagnosisV2(){\n"
        "var selected=(document.getElementById('diagnosisSubject')||{}).value||'taichu';\n"
        "var subjectLabel=selected==='taichu_cli'?'TaiChu CLI':(selected==='taichu'?'TaiChu':selected);\n"
        "var taichu=detailsRows.filter(function(d){return d.subject===selected;});\n"
        "if(!taichu.length){document.getElementById('diagnosis').innerHTML='<div class=\"card\">没有 '+esc(subjectLabel)+' 详情数据。</div>';return;}\n"
        "var others=frameworks.filter(function(f){return f!==selected;});"
    )
    if old not in html:
        raise RuntimeError("failed to locate renderDiagnosisV2 opening block")
    html = html.replace(old, new, 1)
    html = html.replace(
        "var html='<div class=\"card\"><h2>TaiChu 诊断结论</h2><p class=\"reason\"><b>先看这里：</b>本页只展示可直接行动的诊断，不再把原始 trace 标签堆成“疑似模块”。本次 TaiChu 共 '+taichu.length+' 条，运行有效 '+validCount+' 条，严格通过 '+passCount+'/'+taichu.length+'。最低能力：'+esc(worst||'暂无')+'。</p><p class=\"reason\"><b>当前最值得修的链路：</b>多轮上下文低分样本 '+mtLow.length+'/'+mtCases.length+'；工具路由偏离样本 '+routing.length+'；SSE 无最终回复样本 '+sse.length+'。这些都能从下面 case 级证据直接定位。</p></div>';",
        "var html='<div class=\"card\"><h2>诊断对象</h2><div class=\"controls\"><select id=\"diagnosisSubject\" onchange=\"renderDiagnosisV2()\">'+frameworks.map(function(f){return '<option value=\"'+esc(f)+'\" '+(f===selected?'selected':'')+'>'+esc(f==='taichu_cli'?'TaiChu CLI':f)+'</option>';}).join('')+'</select></div></div>';html+='<div class=\"card\"><h2>'+esc(subjectLabel)+' 诊断结论</h2><p class=\"reason\"><b>先看这里：</b>本页只展示可直接行动的诊断，不再把原始 trace 标签堆成“疑似模块”。本次 '+esc(subjectLabel)+' 共 '+taichu.length+' 条，运行有效 '+validCount+' 条，严格通过 '+passCount+'/'+taichu.length+'。最低能力：'+esc(worst||'暂无')+'。</p><p class=\"reason\"><b>当前最值得修的链路：</b>多轮上下文低分样本 '+mtLow.length+'/'+mtCases.length+'；工具路由偏离样本 '+routing.length+'；SSE 无最终回复样本 '+sse.length+'。这些都能从下面 case 级证据直接定位。</p></div>';",
        1,
    )
    html = html.replace("renderFrameworkGapTable();", "renderSubjectFrameworkGapTable(selected,subjectLabel);", 1)
    insert_after = "function renderFrameworkGapTable(){"
    idx = html.find(insert_after)
    if idx < 0:
        raise RuntimeError("failed to locate renderFrameworkGapTable")
    end = html.find("\nfunction ", idx + len(insert_after))
    if end < 0:
        raise RuntimeError("failed to locate renderFrameworkGapTable end")
    helper = (
        "\nfunction renderSubjectFrameworkGapTable(selected,subjectLabel){"
        "var rivals=frameworks.filter(function(f){return f!==selected;});"
        "if(!rivals.length){return '<div class=\"card\">没有可对比的其他框架。</div>';}"
        "return '<div class=\"card\"><table><thead><tr><th>能力</th><th>'+esc(subjectLabel)+'</th>'+rivals.map(function(f){return '<th>'+esc(f)+'</th><th>'+esc(subjectLabel)+'-'+esc(f)+'</th>';}).join('')+'</tr></thead><tbody>'+capabilityRows.map(function(r){var tv=Number(r[selected]);return '<tr><td>'+esc(r.capability)+'</td><td class=\"num\">'+pctText(isNaN(tv)?null:tv)+'</td>'+rivals.map(function(f){var ov=Number(r[f]);var gap=(isNaN(tv)||isNaN(ov))?null:tv-ov;return '<td class=\"num\">'+pctText(isNaN(ov)?null:ov)+'</td><td class=\"num\"><span class=\"pill '+gapClass(gap)+'\">'+signedPctText(gap)+'</span></td>';}).join('')+'</tr>';}).join('')+'</tbody></table></div>';}"
    )
    return html[:end] + helper + html[end:]


if __name__ == "__main__":
    raise SystemExit(main())
