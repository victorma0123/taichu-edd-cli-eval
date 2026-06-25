from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class CatalogExpectation:
    min_device_default_cases: int = 10
    min_device_full_cases: int = 30
    min_cloud_smoke_cases: int = 12
    min_jiuwen_sessions: int = 50


def build_catalog(taichu_repo: Path) -> dict[str, Any]:
    device_script = taichu_repo / "clients" / "flutteragui" / "run_device_smoke_tests.sh"
    cloud_smoke = taichu_repo / "ci" / "scripts" / "lib" / "dev-cloud-smoke.py"
    minimal_doc = taichu_repo / "docs" / "testing" / "cases" / "minimal-set-smoke-analysis.md"
    full_doc = taichu_repo / "docs" / "testing" / "cases" / "full-set-smoke-gap-analysis.md"
    corpus = taichu_repo / "plugins" / "context_engine" / "jiuwen" / "resources" / "corpus.json"

    device = _device_cases(device_script)
    cloud = _cloud_cases(cloud_smoke)
    minimal = _minimal_set(minimal_doc)
    full = _full_set(full_doc)
    jiuwen = _jiuwen_corpus(corpus)

    return {
        "repo": str(taichu_repo),
        "sources": {
            "device_smoke": str(device_script),
            "cloud_smoke": str(cloud_smoke),
            "minimal_set_analysis": str(minimal_doc),
            "full_set_gap_analysis": str(full_doc),
            "jiuwen_corpus": str(corpus),
        },
        "device_smoke": device,
        "cloud_smoke": cloud,
        "minimal_set": minimal,
        "full_set": full,
        "jiuwen_corpus": jiuwen,
    }


def validate_catalog(catalog: dict[str, Any], expectation: CatalogExpectation | None = None) -> list[str]:
    expectation = expectation or CatalogExpectation()
    failures: list[str] = []
    device = catalog.get("device_smoke", {})
    cloud = catalog.get("cloud_smoke", {})
    jiuwen = catalog.get("jiuwen_corpus", {})
    if len(device.get("default_cases", [])) < expectation.min_device_default_cases:
        failures.append("device default smoke case count is below expectation")
    if len(device.get("full_cases", [])) < expectation.min_device_full_cases:
        failures.append("device full smoke case count is below expectation")
    if len(cloud.get("cases", [])) < expectation.min_cloud_smoke_cases:
        failures.append("cloud smoke case count is below expectation")
    if int(jiuwen.get("session_count", 0)) < expectation.min_jiuwen_sessions:
        failures.append("jiuwen corpus session count is below expectation")
    if not catalog.get("minimal_set", {}).get("covered_cases"):
        failures.append("minimal-set smoke coverage table was not parsed")
    if not catalog.get("full_set", {}).get("covered_scopes"):
        failures.append("full-set smoke coverage table was not parsed")
    return failures


def _device_cases(path: Path) -> dict[str, Any]:
    text = _read(path)
    default_cases = _bash_array(text, "SMOKE_CASES")
    full_only_cases = _bash_array(text, "FULL_ONLY_CASES")
    grey_cases = _bash_array(text, "GREY_SMOKE_CASES")
    explicit_cases = sorted(set(_case_names_from_usage(text)) - set(default_cases) - set(full_only_cases) - set(grey_cases))
    return {
        "default_cases": default_cases,
        "full_only_cases": full_only_cases,
        "full_cases": [*default_cases, *full_only_cases],
        "grey_cases": grey_cases,
        "explicit_only_candidates": explicit_cases,
        "counts": {
            "default": len(default_cases),
            "full_only": len(full_only_cases),
            "full": len(default_cases) + len(full_only_cases),
            "grey": len(grey_cases),
            "explicit_only_candidates": len(explicit_cases),
        },
    }


def _cloud_cases(path: Path) -> dict[str, Any]:
    text = _read(path)
    cases = re.findall(r'with\s+smoke_case\("([^"]+)"\)', text)
    return {
        "cases": cases,
        "counts": {"total": len(cases)},
    }


def _minimal_set(path: Path) -> dict[str, Any]:
    text = _read(path)
    covered: list[dict[str, str]] = []
    for line in text.splitlines():
        if not line.startswith("|") or "`" not in line:
            continue
        cells = _markdown_cells(line)
        if len(cells) >= 4 and cells[0].strip().isdigit():
            covered.append(
                {
                    "excel_row": cells[0].strip(),
                    "name": cells[1].strip(),
                    "conclusion": cells[2].strip(),
                    "smoke_case": _strip_code(cells[3].strip()),
                }
            )
    return {
        "covered_cases": [item for item in covered if item["smoke_case"] and item["smoke_case"] != "暂不加入"],
        "row_count": len(covered),
    }


def _full_set(path: Path) -> dict[str, Any]:
    text = _read(path)
    total_match = re.search(r"全集用例数：(\d+)", text)
    blocking_match = re.search(r"当前 blocking `--full`：(\d+)", text)
    covered_scopes: list[dict[str, str]] = []
    for line in text.splitlines():
        if not line.startswith("|") or "`" not in line:
            continue
        cells = _markdown_cells(line)
        if len(cells) >= 2 and cells[0] not in {"范围", "---"}:
            covered_scopes.append({"scope": cells[0].strip(), "smoke_cases": cells[1].strip()})
    return {
        "total_excel_cases": int(total_match.group(1)) if total_match else None,
        "blocking_full_cases": int(blocking_match.group(1)) if blocking_match else None,
        "covered_scopes": covered_scopes,
    }


def _jiuwen_corpus(path: Path) -> dict[str, Any]:
    value = json.loads(_read(path))
    sessions = value.get("sessions", {})
    categories: dict[str, int] = {}
    complexities: dict[str, int] = {}
    if isinstance(sessions, dict):
        for item in sessions.values():
            session = item.get("session", {}) if isinstance(item, dict) else {}
            category = str(session.get("category_name") or session.get("category") or "unknown")
            complexity = str(session.get("final_complexity") or "unknown")
            categories[category] = categories.get(category, 0) + 1
            complexities[complexity] = complexities.get(complexity, 0) + 1
    return {
        "version": value.get("version"),
        "embedding_dim": value.get("embedding_dim"),
        "session_count": len(value.get("session_order", [])),
        "category_counts": categories,
        "complexity_counts": complexities,
    }


def _bash_array(text: str, name: str) -> list[str]:
    match = re.search(rf'{re.escape(name)}=\((.*?)\)', text, flags=re.DOTALL)
    if not match:
        return []
    return re.findall(r'"([^"]+)"', match.group(1))


def _case_names_from_usage(text: str) -> list[str]:
    match = re.search(r"--case\s+([^\]]+)\]", text)
    if not match:
        return []
    return [part.strip() for part in match.group(1).split("|") if part.strip()]


def _markdown_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _strip_code(value: str) -> str:
    return value.replace("`", "").strip()


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")
