from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    load_dotenv_if_present(Path(__file__).resolve().parents[1] / ".env")
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default=os.getenv("TAICHU_SERVICE_BASE_URL", "http://127.0.0.1:3000/v1/agent"))
    parser.add_argument("--token", default=os.getenv("TAICHU_SERVICE_TOKEN", ""))
    parser.add_argument("--timeout-seconds", type=int, default=5)
    parser.add_argument("--project-root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args()

    base_url = str(args.base_url).rstrip("/")
    headers = {
        "Content-Type": "application/json",
        "X-User-Id": "eval-user",
        "X-Device-Id": "eval-device",
        "X-Channel-Id": os.getenv("TAICHU_SERVICE_CHANNEL_ID", "eval"),
        "X-Sender": os.getenv("TAICHU_SERVICE_SENDER", "DM"),
    }
    token = str(args.token or "").strip()
    if token:
        headers["Authorization"] = bearer(token)

    report: dict[str, Any] = {
        "base_url": base_url,
        "token_present": bool(token),
        "token_length": len(token),
        "checks": [],
    }

    health = request_json("GET", f"{base_url}/health", headers, None, args.timeout_seconds)
    report["checks"].append(summarize("health", health))
    if not health.get("ok"):
        report["status"] = "service_unavailable"
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 2

    workspace = Path(args.project_root) / ".runs" / "taichu-preflight" / "workspace"
    workspace.mkdir(parents=True, exist_ok=True)
    create = request_json(
        "POST",
        f"{base_url}/agents",
        headers,
        {"workspace": str(workspace), "forceInit": True},
        args.timeout_seconds,
    )
    report["checks"].append(summarize("create_agent", create))
    agent_id = ""
    body = create.get("body")
    if isinstance(body, dict):
        agent_id = str(body.get("agentId") or body.get("agent_id") or "")
    if agent_id:
        delete = request_json(
            "DELETE",
            f"{base_url}/agents/{urllib.parse.quote(agent_id)}",
            headers,
            None,
            args.timeout_seconds,
        )
        report["checks"].append(summarize("delete_agent", delete))
        report["status"] = "ok"
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    raw = str(create.get("raw") or create.get("body") or "").lower()
    if create.get("status") in {401, 403} or "invalid token" in raw or "authorization" in raw:
        report["status"] = "auth_failed"
        report["hint"] = "TAICHU_SERVICE_TOKEN is missing or invalid for this TaiChu service."
    else:
        report["status"] = "create_agent_failed"
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 3


def summarize(name: str, result: dict[str, Any]) -> dict[str, Any]:
    body = result.get("body")
    body_preview = body
    if isinstance(body_preview, str):
        body_preview = body_preview[:200]
    elif isinstance(body_preview, dict):
        body_preview = {key: ("<redacted>" if "token" in key.lower() else value) for key, value in body_preview.items()}
    return {
        "name": name,
        "ok": bool(result.get("ok")),
        "status": result.get("status"),
        "error": result.get("error"),
        "body_preview": body_preview,
    }


def request_json(method: str, url: str, headers: dict[str, str], body: Any, timeout: int) -> dict[str, Any]:
    data = None if body is None else json.dumps(body, ensure_ascii=True).encode("ascii")
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read().decode("utf-8", errors="replace")
            return {"status": response.status, "ok": 200 <= response.status < 300, "body": decode_json(raw), "raw": raw}
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        return {"status": exc.code, "ok": False, "body": decode_json(raw), "raw": raw}
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return {"status": None, "ok": False, "body": None, "raw": "", "error": str(exc)}


def decode_json(raw: str) -> Any:
    if not raw:
        return None
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return raw


def bearer(value: str) -> str:
    token = value.strip()
    return token if token.lower().startswith("bearer ") else f"Bearer {token}"


def load_dotenv_if_present(path: Path) -> None:
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8-sig", errors="ignore").splitlines():
        item = line.strip()
        if not item or item.startswith("#") or "=" not in item:
            continue
        key, value = item.split("=", 1)
        key = key.strip()
        if not key or key in os.environ:
            continue
        os.environ[key] = value.strip().strip('"').strip("'")


if __name__ == "__main__":
    raise SystemExit(main())
