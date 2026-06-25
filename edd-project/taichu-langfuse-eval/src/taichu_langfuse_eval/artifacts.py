from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ARTIFACT_SUMMARY_FILENAME = "artifacts-summary.json"

KNOWN_ARTIFACTS = {
    "timeline": ("timeline.jsonl", "artifacts/timeline.jsonl"),
    "history": ("history/session_history.json", "artifacts/history/session_history.json", "session_history.json"),
    "interaction": ("interaction/interaction.jsonl", "artifacts/interaction/interaction.jsonl", "interaction.jsonl"),
    "debug_trace": ("debug/trace.jsonl", "artifacts/debug/trace.jsonl", "trace.jsonl"),
    "system_test_summary": ("system-test-summary.json",),
}


def write_artifact_summary(run_dir: Path) -> dict[str, Any]:
    summary = summarize_artifacts(run_dir)
    (run_dir / ARTIFACT_SUMMARY_FILENAME).write_text(
        json.dumps(summary, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return summary


def summarize_artifacts(run_dir: Path) -> dict[str, Any]:
    artifacts: dict[str, Any] = {}
    for name, candidates in KNOWN_ARTIFACTS.items():
        path = _find_candidate(run_dir, candidates)
        if path is None:
            continue
        artifacts[name] = _summarize_one(name, path)

    extra_records = _extra_records(run_dir, {item["path"] for item in artifacts.values()})
    return {
        "run_dir": str(run_dir),
        "artifacts": artifacts,
        "extra_records": extra_records,
        "diagnostic_signals": _diagnostic_signals(artifacts),
    }


def _find_candidate(run_dir: Path, candidates: tuple[str, ...]) -> Path | None:
    for relative in candidates:
        path = run_dir / relative
        if path.exists() and path.is_file():
            return path
    return None


def _summarize_one(name: str, path: Path) -> dict[str, Any]:
    if name in {"timeline", "interaction", "debug_trace"}:
        lines = _jsonl(path)
        return {
            "path": str(path),
            "kind": name,
            "line_count": len(lines),
            "event_kinds": _count_field(lines, "kind"),
            "roles": _count_field(lines, "role"),
            "error_count": _count_errors(lines),
            "first": lines[0] if lines else None,
            "last": lines[-1] if lines else None,
        }
    if name == "history":
        value = _json(path)
        messages = _history_messages(value)
        return {
            "path": str(path),
            "kind": name,
            "message_count": len(messages),
            "roles": _count_field(messages, "role"),
            "last_message": messages[-1] if messages else None,
        }
    value = _json(path)
    return {
        "path": str(path),
        "kind": name,
        "keys": sorted(value.keys()) if isinstance(value, dict) else [],
        "value": value,
    }


def _extra_records(run_dir: Path, known_paths: set[str]) -> list[dict[str, Any]]:
    artifacts_dir = run_dir / "artifacts"
    if not artifacts_dir.exists():
        return []
    records: list[dict[str, Any]] = []
    for path in artifacts_dir.rglob("*"):
        if not path.is_file() or str(path) in known_paths:
            continue
        records.append(
            {
                "path": str(path),
                "relative_path": str(path.relative_to(run_dir)),
                "bytes": path.stat().st_size,
            }
        )
    return records


def _jsonl(path: Path) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line:
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError:
                value = {"raw": line}
            items.append(value if isinstance(value, dict) else {"value": value})
    return items


def _json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8", errors="replace"))
    except json.JSONDecodeError:
        return {"raw": path.read_text(encoding="utf-8", errors="replace")}


def _history_messages(value: Any) -> list[dict[str, Any]]:
    if isinstance(value, dict) and isinstance(value.get("messages"), list):
        return [item for item in value["messages"] if isinstance(item, dict)]
    if isinstance(value, list):
        return [item for item in value if isinstance(item, dict)]
    return []


def _count_field(items: list[dict[str, Any]], field: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for item in items:
        value = item.get(field)
        if value is None and isinstance(item.get("payload"), dict):
            value = item["payload"].get(field)
        if value is not None:
            key = str(value)
            counts[key] = counts.get(key, 0) + 1
    return counts


def _count_errors(items: list[dict[str, Any]]) -> int:
    count = 0
    for item in items:
        text = json.dumps(item, ensure_ascii=False).lower()
        if "error" in text or "failed" in text or "panic" in text:
            count += 1
    return count


def _diagnostic_signals(artifacts: dict[str, Any]) -> list[str]:
    signals: list[str] = []
    timeline = artifacts.get("timeline") or {}
    event_kinds = timeline.get("event_kinds") or {}
    if event_kinds:
        signals.append(f"timeline_events={','.join(sorted(event_kinds))}")
    for name in ("timeline", "interaction", "debug_trace"):
        error_count = (artifacts.get(name) or {}).get("error_count", 0)
        if error_count:
            signals.append(f"{name}_errors={error_count}")
    history = artifacts.get("history") or {}
    roles = history.get("roles") or {}
    if roles and not roles.get("assistant"):
        signals.append("history_missing_assistant_message")
    return signals
