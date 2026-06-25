from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="sample-validity-audit")
    parser.add_argument("--details", required=True, help="langfuse-scores.details.json path")
    parser.add_argument("--output-json", required=True)
    parser.add_argument("--output-md", required=True)
    parser.add_argument(
        "--fail-on-actionable",
        action="store_true",
        help="Exit non-zero when actionable harness fixes remain.",
    )
    args = parser.parse_args(argv)

    details_path = Path(args.details)
    records = json.loads(details_path.read_text(encoding="utf-8")) if details_path.exists() else []
    audit = build_audit(records)
    output_json = Path(args.output_json)
    output_md = Path(args.output_md)
    output_json.parent.mkdir(parents=True, exist_ok=True)
    output_json.write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
    output_md.write_text(render_markdown(audit), encoding="utf-8")
    print(f"sample validity audit written: {output_json}")
    print(f"sample validity audit markdown: {output_md}")
    if args.fail_on_actionable and audit["summary"]["actionable_harness_issue_count"] > 0:
        return 1
    return 0


def build_audit(records: list[dict[str, Any]]) -> dict[str, Any]:
    subject_summary: dict[str, dict[str, Any]] = defaultdict(
        lambda: {
            "total_count": 0,
            "valid_count": 0,
            "invalid_count": 0,
            "invalid_rate": 0.0,
            "actionable_harness_issue_count": 0,
            "categories": {},
            "items": [],
        }
    )
    for record in records:
        subject = str(record.get("subject") or "unknown")
        is_invalid = record.get("valid_sample") is False or record.get("runtime_status") == "INVALID"
        subject_summary[subject]["total_count"] += 1
        if is_invalid:
            subject_summary[subject]["invalid_count"] += 1
        else:
            subject_summary[subject]["valid_count"] += 1

    invalid = [
        record
        for record in records
        if record.get("valid_sample") is False or record.get("runtime_status") == "INVALID"
    ]
    buckets: Counter[str] = Counter()
    actionable = []
    for record in invalid:
        subject = str(record.get("subject") or "unknown")
        category = classify_invalid(record)
        item = {
            "case_id": record.get("case_id", ""),
            "subject": subject,
            "category": category["key"],
            "title": category["title"],
            "actionable": category["actionable"],
            "failure_type": record.get("failure_type", ""),
            "invalid_reason": record.get("invalid_reason", ""),
            "run_dir": record.get("run_dir", ""),
            "fix": category["fix"],
        }
        subject_summary[subject]["items"].append(item)
        buckets[category["key"]] += 1
        if category["actionable"]:
            actionable.append(item)
    for subject, data in subject_summary.items():
        total = int(data["total_count"])
        data["invalid_rate"] = (int(data["invalid_count"]) / total) if total else 0.0
        data["actionable_harness_issue_count"] = sum(1 for item in data["items"] if item["actionable"])
        data["categories"] = dict(Counter(item["category"] for item in data["items"]))
    return {
        "summary": {
            "total_records": len(records),
            "invalid_count": len(invalid),
            "actionable_harness_issue_count": len(actionable),
            "categories": dict(buckets),
        },
        "subjects": dict(sorted(subject_summary.items())),
        "actionable_items": actionable,
    }


def classify_invalid(record: dict[str, Any]) -> dict[str, Any]:
    subject = str(record.get("subject") or "").lower()
    failure_type = str(record.get("failure_type") or "")
    text = " ".join(
        [
            failure_type,
            str(record.get("invalid_reason") or ""),
            str(record.get("error_summary") or ""),
            str((record.get("runtime") or {}).get("summary") or ""),
            str(record.get("stderr_preview") or ""),
        ]
    ).lower()
    if subject == "taichu" and "app_controller" in text:
        return bucket(
            "taichu_app_controller_misroute",
            "TaiChu app_controller 误路由",
            True,
            "应重分类为有效失败并计入工具路由/工具准确率；若 live 重跑仍出现，检查 skill 优先级和 fallback 条件。",
        )
    if subject == "taichu" and "remote_discovery_unavailable" in text and "local_tool=find" in text:
        return bucket(
            "taichu_remote_find_misroute",
            "TaiChu find 远端发现链路未闭环",
            True,
            "在模拟手机环境下应重分类为有效失败，或补齐 find/navigation 的模拟工具回填；不能从能力均值中静默剔除。",
        )
    if "validation failed for tool" in text and ("functionname" in text or "name: required" in text):
        return bucket(
            "tool_schema_mismatch",
            "工具参数 schema 不一致",
            True,
            "修正 runner/tool adapter 字段映射，或用 eval_stub_runtime 对 meta-eval case 做确定性回填。",
        )
    if failure_type == "sse_no_final_assistant" or "sse run stalled" in text:
        return bucket(
            "sse_no_final_assistant",
            "SSE 无最终 assistant message",
            True,
            "重跑单 case；若仍出现，检查 history 写入、SSE 完成事件和 idle timeout，不要直接归因到模型超时。",
        )
    if failure_type == "timeout" or "timed out" in text or "timeout" in text:
        return bucket(
            f"{subject or 'unknown'}_timeout",
            "运行超时",
            True,
            "保留 partial stdout/stderr，优先检查 runner 输出协议、prompt 长度、插件加载和模型请求耗时。",
        )
    if subject in {"hermes", "openclaw"} and (
        "metadata_only_no_adapter" in text
        or "text_only_baseline" in text
        or "adapter" in text and "missing" in text
    ):
        return bucket(
            f"{subject}_stub_adapter_missing",
            f"{subject} simulated-phone adapter 未加载",
            True,
            "必须进入统一 eval_stub_runtime；补齐 plugin/tool adapter 后重跑，不能让该 subject 只按文本 baseline 参与工具能力比较。",
        )
    return bucket(
        "invalid_other",
        "其他无效样本",
        False,
        "需要人工复核 invalid_reason，并补充更细的 failure_type 解析规则。",
    )


def bucket(key: str, title: str, actionable: bool, fix: str) -> dict[str, Any]:
    return {"key": key, "title": title, "actionable": actionable, "fix": fix}


def render_markdown(audit: dict[str, Any]) -> str:
    summary = audit["summary"]
    lines = [
        "# Sample Validity Audit",
        "",
        f"- Total records: {summary['total_records']}",
        f"- Invalid samples: {summary['invalid_count']}",
        f"- Actionable harness issues: {summary['actionable_harness_issue_count']}",
        "",
        "## Categories",
        "",
    ]
    categories = summary.get("categories") or {}
    if categories:
        for key, count in sorted(categories.items()):
            lines.append(f"- {key}: {count}")
    else:
        lines.append("- none")

    lines.extend(["", "## Subjects", ""])
    subjects = audit.get("subjects") or {}
    if subjects:
        lines.append("| Subject | Total | Valid | Invalid | Invalid Rate | Actionable Harness Issues |")
        lines.append("|---|---:|---:|---:|---:|---:|")
        for subject, data in subjects.items():
            lines.append(
                "| "
                + subject
                + " | "
                + str(data.get("total_count", 0))
                + " | "
                + str(data.get("valid_count", 0))
                + " | "
                + str(data.get("invalid_count", 0))
                + " | "
                + f"{float(data.get('invalid_rate') or 0.0):.1%}"
                + " | "
                + str(data.get("actionable_harness_issue_count", 0))
                + " |"
            )
    else:
        lines.append("No subject records.")

    lines.extend(["", "## Invalid Samples", ""])
    invalid_subjects = {
        subject: data
        for subject, data in subjects.items()
        if int(data.get("invalid_count") or 0) > 0
    }
    if not invalid_subjects:
        lines.append("No invalid samples.")
        return "\n".join(lines) + "\n"
    for subject, data in invalid_subjects.items():
        lines.append(f"### {subject}")
        lines.append("")
        for item in data.get("items", []):
            lines.append(f"- `{item['case_id']}`: {item['title']} ({item['failure_type'] or 'unknown'})")
            if item.get("invalid_reason"):
                lines.append(f"  - Evidence: {shorten(str(item['invalid_reason']), 300)}")
            lines.append(f"  - Fix: {item['fix']}")
        lines.append("")
    return "\n".join(lines)


def shorten(text: str, limit: int) -> str:
    clean = " ".join(text.split())
    return clean if len(clean) <= limit else clean[:limit] + "..."


if __name__ == "__main__":
    raise SystemExit(main())
