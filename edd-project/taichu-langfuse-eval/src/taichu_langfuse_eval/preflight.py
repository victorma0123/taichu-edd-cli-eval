from __future__ import annotations

import argparse
import json
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from .config import load_config


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="taichu-langfuse-preflight")
    parser.add_argument("--output", default="")
    args = parser.parse_args(argv)

    project_root = _find_project_root()
    config = load_config(project_root)
    payload = run_preflight(config.taichu_service_base_url, config.langfuse_host)
    if args.output:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if payload["passed"] else 1


def run_preflight(taichu_base_url: str, langfuse_host: str) -> dict[str, Any]:
    checks = [
        _http_check("taichu_service", _health_candidates(taichu_base_url), required=True),
        _http_check("langfuse", [langfuse_host.rstrip("/") + "/api/public/health"], required=False),
    ]
    return {
        "passed": all(check["passed"] for check in checks if check["required"]),
        "checks": checks,
    }


def _health_candidates(base_url: str) -> list[str]:
    base = (base_url or "http://127.0.0.1:3000/v1/agent").rstrip("/")
    candidates = [base + "/health"]
    if base.endswith("/v1/agent"):
        candidates.append(base[: -len("/v1/agent")] + "/health")
    return candidates


def _http_check(name: str, urls: list[str], *, required: bool) -> dict[str, Any]:
    attempts = []
    for url in urls:
        try:
            with urllib.request.urlopen(url, timeout=5) as response:
                body = response.read(512).decode("utf-8", errors="replace")
                ok = 200 <= response.status < 300
                attempts.append({"url": url, "status": response.status, "ok": ok, "body_preview": body})
                if ok:
                    return {"name": name, "required": required, "passed": True, "attempts": attempts}
        except (OSError, urllib.error.URLError) as exc:
            attempts.append({"url": url, "status": None, "ok": False, "error": str(exc)})
    return {"name": name, "required": required, "passed": False, "attempts": attempts}


def _find_project_root() -> Path:
    current = Path.cwd().resolve()
    for candidate in (current, *current.parents):
        if (candidate / "pyproject.toml").exists() and (candidate / "datasets").is_dir():
            return candidate
    return current


if __name__ == "__main__":
    raise SystemExit(main())
