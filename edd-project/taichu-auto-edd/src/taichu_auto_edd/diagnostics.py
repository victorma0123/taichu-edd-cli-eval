from __future__ import annotations

import ast
import json
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


SCORE_NAMES = (
    "passed",
    "task_success",
    "end_to_end_success",
    "tool_accuracy",
    "engineering_efficiency",
    "latency",
    "planning_efficiency",
)


def diagnose_langfuse_results(results_path: Path, *, subject: str = "taichu") -> dict[str, Any]:
    records = _load_jsonl(results_path)
    subject_records = [r for r in records if _subject(r) == subject]
    summary = _score_summary(records)
    weak_domains = _weak_domains(subject_records)
    mismatch = _tool_mismatch_summary(subject_records)
    findings = _findings(subject_records, weak_domains, mismatch)
    markdown = _render_markdown(results_path, subject, summary, weak_domains, mismatch, findings)
    return {
        "results_path": str(results_path),
        "subject": subject,
        "summary": summary,
        "weak_domains": weak_domains,
        "tool_mismatch": mismatch,
        "findings": findings,
        "markdown": markdown,
    }


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                records.append(json.loads(line))
    return records


def _subject(record: dict[str, Any]) -> str:
    return str(record.get("case", {}).get("metadata", {}).get("subject", ""))


def _domain(record: dict[str, Any]) -> str:
    return str(record.get("case", {}).get("metadata", {}).get("domain", "unknown"))


def _case_id(record: dict[str, Any]) -> str:
    return str(record.get("case", {}).get("id", "unknown"))


def _score_map(record: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {str(item.get("name")): item for item in record.get("scores", []) if isinstance(item, dict)}


def _score_value(record: dict[str, Any], name: str, default: float = 0.0) -> float:
    item = _score_map(record).get(name, {})
    try:
        return float(item.get("value", default))
    except (TypeError, ValueError):
        return default


def _score_summary(records: list[dict[str, Any]]) -> dict[str, Any]:
    by_subject: dict[str, dict[str, Any]] = {}
    for subject in sorted({_subject(r) for r in records if _subject(r)}):
        rows = [r for r in records if _subject(r) == subject]
        entry: dict[str, Any] = {"cases": len(rows), "scores": {}}
        for name in SCORE_NAMES:
            values = [_score_value(r, name) for r in rows if name in _score_map(r)]
            if values:
                metric: dict[str, Any] = {"avg": round(statistics.mean(values), 4)}
                if name in {"passed", "task_success", "end_to_end_success"}:
                    metric["count_1"] = sum(1 for value in values if value >= 1.0)
                    metric["total"] = len(values)
                entry["scores"][name] = metric
        by_subject[subject] = entry
    return by_subject


def _weak_domains(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        rows[_domain(record)].append(record)
    output: list[dict[str, Any]] = []
    for domain, domain_records in rows.items():
        failed = [r for r in domain_records if _score_value(r, "passed") < 1.0]
        tool_failed = [r for r in domain_records if _score_value(r, "tool_accuracy") < 0.8]
        e2e_ok_but_failed = [
            r
            for r in domain_records
            if _score_value(r, "task_success") >= 1.0 and _score_value(r, "passed") < 1.0
        ]
        output.append(
            {
                "domain": domain,
                "cases": len(domain_records),
                "failed": len(failed),
                "fail_rate": round(len(failed) / len(domain_records), 4) if domain_records else 0,
                "tool_failed": len(tool_failed),
                "e2e_ok_but_failed": len(e2e_ok_but_failed),
                "avg_tool_accuracy": round(statistics.mean([_score_value(r, "tool_accuracy") for r in domain_records]), 4),
                "example_cases": [_case_id(r) for r in failed[:5]],
            }
        )
    return sorted(output, key=lambda item: (-item["failed"], item["domain"]))


def _tool_mismatch_summary(records: list[dict[str, Any]]) -> dict[str, Any]:
    missing: Counter[str] = Counter()
    unexpected: Counter[str] = Counter()
    pairs: Counter[tuple[str, str]] = Counter()
    domain_patterns: dict[str, Counter[str]] = defaultdict(Counter)
    examples: list[dict[str, Any]] = []
    for record in records:
        comment = _score_map(record).get("tool_accuracy", {}).get("comment", "")
        if not isinstance(comment, str):
            continue
        missing_items = _extract_list(comment, "missing")
        unexpected_items = _extract_list(comment, "unexpected")
        observed_items = _extract_list(comment, "observed")
        for item in missing_items:
            missing[item] += 1
            domain_patterns[_domain(record)][f"missing:{item}"] += 1
        for item in unexpected_items:
            unexpected[item] += 1
            domain_patterns[_domain(record)][f"unexpected:{item}"] += 1
        for item in missing_items:
            for observed in observed_items:
                pairs[(item, observed)] += 1
        if missing_items or unexpected_items:
            examples.append(
                {
                    "case_id": _case_id(record),
                    "domain": _domain(record),
                    "task_success": _score_value(record, "task_success"),
                    "tool_accuracy": _score_value(record, "tool_accuracy"),
                    "missing": missing_items,
                    "unexpected": unexpected_items,
                    "observed": observed_items,
                }
            )
    return {
        "missing_top": missing.most_common(30),
        "unexpected_top": unexpected.most_common(30),
        "missing_observed_pairs_top": [(list(key), count) for key, count in pairs.most_common(30)],
        "domain_patterns": {domain: counter.most_common(15) for domain, counter in domain_patterns.items()},
        "examples": examples[:80],
    }


def _extract_list(text: str, label: str) -> list[str]:
    match = re.search(rf"{re.escape(label)}=(\[[^\]]*\])", text)
    if not match:
        return []
    try:
        value = ast.literal_eval(match.group(1))
    except (SyntaxError, ValueError):
        return []
    return [str(item) for item in value]


def _findings(
    records: list[dict[str, Any]],
    weak_domains: list[dict[str, Any]],
    mismatch: dict[str, Any],
) -> list[dict[str, Any]]:
    e2e_ok_but_failed = [
        r for r in records if _score_value(r, "task_success") >= 1.0 and _score_value(r, "passed") < 1.0
    ]
    findings: list[dict[str, Any]] = []
    if e2e_ok_but_failed:
        findings.append(
            {
                "id": "finding-tool-trace-normalization",
                "component": "taichu-langfuse-eval + TaiChu A-system tool trace",
                "severity": "high",
                "symptom": f"{len(e2e_ok_but_failed)} TaiChu cases completed end-to-end but failed final pass because tool_accuracy/agent_thresholds were below threshold.",
                "suspected_root_cause": "Actual FunctionExec/exec_cli tool names and skill API aliases are not normalized consistently against expected skill APIs.",
                "evidence": [_case_id(r) for r in e2e_ok_but_failed[:10]],
                "recommended_action": "Add an explicit skill API alias map and make Langfuse scoring consume canonical FunctionExec functionName values. Do not treat load_skill as business-tool failure.",
                "gates": ["langfuse targeted TaiChu rerun", "Langfuse all-framework regression"],
            }
        )
    top_domains = [item for item in weak_domains if item["failed"] > 0][:5]
    if top_domains:
        findings.append(
            {
                "id": "finding-high-fail-domains",
                "component": "TaiChu skill routing / prompt skill selection",
                "severity": "high",
                "symptom": "Failures cluster in domains: "
                + ", ".join(f"{item['domain']}({item['failed']})" for item in top_domains),
                "suspected_root_cause": "The model often picks generic read/app_controller/web paths or aliases instead of the skill-specific FunctionExec API names.",
                "evidence": [case for item in top_domains for case in item["example_cases"][:2]],
                "recommended_action": "Start with the highest-fail domain and fix the smallest shared root cause before broad prompt rewrites.",
                "gates": ["targeted domain dataset", "full agent_capability_cases rerun"],
            }
        )
    unexpected_read = dict(mismatch.get("unexpected_top", [])).get("read", 0)
    if unexpected_read:
        findings.append(
            {
                "id": "finding-generic-file-tool-leakage",
                "component": "TaiChu prompt/tool policy",
                "severity": "medium",
                "symptom": f"`read` appears as an unexpected tool in {unexpected_read} TaiChu mismatches.",
                "suspected_root_cause": "For phone skill tasks, prompt/tool policy still allows the model to inspect files instead of using loaded skill APIs.",
                "evidence": [
                    item["case_id"]
                    for item in mismatch.get("examples", [])
                    if "read" in item.get("unexpected", [])
                ][:10],
                "recommended_action": "Tighten phone-cloud instructions and/or domain gating so device-control tasks prefer load_skill + FunctionExec over file tools.",
                "gates": ["PromptFoo if prompt text changes", "Langfuse targeted rerun"],
            }
        )
    return findings


def _render_markdown(
    results_path: Path,
    subject: str,
    summary: dict[str, Any],
    weak_domains: list[dict[str, Any]],
    mismatch: dict[str, Any],
    findings: list[dict[str, Any]],
) -> str:
    lines = [
        "# TaiChu EDD Diagnosis",
        "",
        f"- Results: `{results_path}`",
        f"- Subject: `{subject}`",
        "",
        "## Score Summary",
        "",
        "| Subject | Cases | Passed | Task Success | Tool Accuracy Avg | Latency Avg | Planning Avg |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for name, entry in summary.items():
        scores = entry["scores"]
        passed = scores.get("passed", {})
        task = scores.get("task_success", {})
        lines.append(
            f"| {name} | {entry['cases']} | {passed.get('count_1', 0)}/{passed.get('total', 0)} | "
            f"{task.get('count_1', 0)}/{task.get('total', 0)} | "
            f"{scores.get('tool_accuracy', {}).get('avg', 0):.3f} | "
            f"{scores.get('latency', {}).get('avg', 0):.3f} | "
            f"{scores.get('planning_efficiency', {}).get('avg', 0):.3f} |"
        )
    lines.extend(["", "## Weak Domains", ""])
    lines.extend(["| Domain | Cases | Failed | Tool Failed | E2E OK But Failed | Avg Tool Accuracy |", "|---|---:|---:|---:|---:|---:|"])
    for item in weak_domains[:15]:
        lines.append(
            f"| {item['domain']} | {item['cases']} | {item['failed']} | {item['tool_failed']} | "
            f"{item['e2e_ok_but_failed']} | {item['avg_tool_accuracy']:.3f} |"
        )
    lines.extend(["", "## Tool Mismatch Hotspots", ""])
    lines.append("Top missing tools: " + ", ".join(f"`{name}`({count})" for name, count in mismatch["missing_top"][:12]))
    lines.append("")
    lines.append("Top unexpected tools: " + ", ".join(f"`{name}`({count})" for name, count in mismatch["unexpected_top"][:12]))
    lines.extend(["", "## Findings", ""])
    for item in findings:
        lines.extend(
            [
                f"### {item['id']}",
                "",
                f"- Component: {item['component']}",
                f"- Severity: {item['severity']}",
                f"- Symptom: {item['symptom']}",
                f"- Suspected root cause: {item['suspected_root_cause']}",
                f"- Recommended action: {item['recommended_action']}",
                "- Evidence: " + ", ".join(f"`{case}`" for case in item["evidence"][:10]),
                "- Gates: " + ", ".join(f"`{gate}`" for gate in item["gates"]),
                "",
            ]
        )
    return "\n".join(lines).rstrip() + "\n"
