from __future__ import annotations

import importlib.util
import json
import subprocess
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


def run_preflight(
    *,
    taichu_repo: Path,
    langfuse_project: Path,
    promptfoo_project: Path,
    ragas_project: Path,
) -> dict[str, Any]:
    checks: list[dict[str, Any]] = []
    checks.append(_path_check("taichu_repo", taichu_repo, expected="dir", required=True))
    checks.append(_path_check("langfuse_project", langfuse_project, expected="dir", required=True))
    checks.append(_path_check("promptfoo_project", promptfoo_project, expected="dir", required=True))
    checks.append(_path_check("ragas_project", ragas_project, expected="dir", required=True))

    if taichu_repo.exists():
        checks.append(_git_status_check(taichu_repo))
        checks.append(_git_remote_check(taichu_repo, "https://taichu.fun/gitea/SystemAgentDev/TaiChu"))
    if promptfoo_project.exists():
        checks.append(_path_check("promptfoo_config", promptfoo_project / "promptfooconfig.yaml", expected="file", required=True))
        checks.append(_path_check("promptfoo_package", promptfoo_project / "node_modules" / "promptfoo", expected="dir", required=False))
    if ragas_project.exists():
        checks.append(_path_check("ragas_cli", ragas_project / "src" / "ragas_retrieval_eval" / "cli.py", expected="file", required=True))
    if langfuse_project.exists():
        checks.append(_path_check("langfuse_runner", langfuse_project / "scripts" / "run-agent-capability-score.ps1", expected="file", required=True))

    checks.append(
        {
            "name": "deepeval_import",
            "required": False,
            "ok": importlib.util.find_spec("deepeval") is not None,
            "detail": "install with: python -m pip install -U deepeval",
        }
    )

    required_failed = [item for item in checks if item["required"] and not item["ok"]]
    return {
        "ok": not required_failed,
        "required_failed": [item["name"] for item in required_failed],
        "checks": checks,
    }


def _path_check(name: str, path: Path, *, expected: str, required: bool) -> dict[str, Any]:
    exists = path.is_dir() if expected == "dir" else path.is_file()
    return {
        "name": name,
        "required": required,
        "ok": exists,
        "path": str(path),
        "detail": f"expected {expected}",
    }


def _git_status_check(repo: Path) -> dict[str, Any]:
    proc = subprocess.run(
        ["git", "-C", str(repo), "status", "--short"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=20,
    )
    lines = [line for line in proc.stdout.splitlines() if line.strip()]
    sensitive = [line for line in lines if "secret" in line.lower() or ".env" in line.lower()]
    return {
        "name": "taichu_git_status",
        "required": True,
        "ok": proc.returncode == 0,
        "dirty": bool(lines),
        "dirty_count": len(lines),
        "sensitive_dirty": sensitive,
        "detail": "dirty worktree is allowed only if EDD uses a separate git worktree",
        "stdout": proc.stdout,
        "stderr": proc.stderr,
    }


def _git_remote_check(repo: Path, expected_url: str) -> dict[str, Any]:
    proc = subprocess.run(
        ["git", "-C", str(repo), "remote", "-v"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=20,
    )
    expected = _normalized_remote(expected_url)
    remotes = [
        _normalized_remote(parts[1])
        for line in proc.stdout.splitlines()
        if (parts := line.split()) and len(parts) >= 2
    ]
    return {
        "name": "taichu_gitea_remote",
        "required": True,
        "ok": proc.returncode == 0 and expected in remotes,
        "expected_url": expected_url,
        "expected_normalized": expected,
        "remote_normalized": remotes,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
    }


def _normalized_remote(value: str) -> str:
    parsed = urlparse(value)
    if parsed.scheme in {"http", "https"}:
        path = parsed.path.removesuffix(".git").strip("/")
        return f"{parsed.hostname or ''}/{path}".lower()
    return value.removesuffix(".git").lower()
