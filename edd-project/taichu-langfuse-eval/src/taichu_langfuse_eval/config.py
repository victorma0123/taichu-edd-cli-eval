from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - exercised before dependencies are installed.
    load_dotenv = None


@dataclass(frozen=True)
class EvalConfig:
    project_root: Path
    taichu_repo: Path
    openclaw_repo: Path
    hermes_repo: Path
    opensquilla_repo: Path
    taichu_config: Path
    run_root: Path
    output_dir: Path
    command_shell: str
    langfuse_host: str
    langfuse_public_key: str
    langfuse_secret_key: str
    taichu_service_base_url: str
    taichu_service_token: str
    taichu_service_user_id: str
    taichu_service_device_id: str
    extra_repos: dict[str, Path] = field(default_factory=dict)

    @property
    def langfuse_configured(self) -> bool:
        return bool(
            self.langfuse_host
            and self.langfuse_public_key
            and self.langfuse_secret_key
        )

    @property
    def subject_repos(self) -> dict[str, Path]:
        return {
            "taichu": self.taichu_repo,
            "openclaw": self.openclaw_repo,
            "hermes": self.hermes_repo,
            "opensquilla": self.opensquilla_repo,
            **self.extra_repos,
        }


def load_config(project_root: Path) -> EvalConfig:
    env_path = project_root / ".env"
    if env_path.exists():
        if load_dotenv is not None:
            load_dotenv(env_path)
        else:
            _load_dotenv_fallback(env_path)

    taichu_repo = Path(os.getenv("TAICHU_REPO", r"D:\code\frames\TaiChu"))
    openclaw_repo = Path(os.getenv("OPENCLAW_REPO", r"D:\code\frames\openclaw"))
    hermes_repo = Path(os.getenv("HERMES_REPO", r"D:\code\frames\hermes-agent"))
    opensquilla_repo = Path(os.getenv("OPENSQUILLA_REPO", r"D:\code\frames\opensquilla"))
    extra_repos = _load_extra_repos({"taichu", "openclaw", "hermes", "opensquilla"})
    taichu_config = Path(
        os.getenv(
            "TAICHU_CONFIG",
            str(project_root / "configs" / "taichu.local.json"),
        )
    )
    run_root = Path(os.getenv("EVAL_RUN_ROOT", str(project_root / ".runs")))
    output_dir = Path(os.getenv("EVAL_OUTPUT_DIR", str(project_root / "outputs")))

    return EvalConfig(
        project_root=project_root,
        taichu_repo=taichu_repo,
        openclaw_repo=openclaw_repo,
        hermes_repo=hermes_repo,
        opensquilla_repo=opensquilla_repo,
        extra_repos=extra_repos,
        taichu_config=taichu_config,
        run_root=run_root,
        output_dir=output_dir,
        command_shell=os.getenv("EVAL_COMMAND_SHELL", "powershell"),
        langfuse_host=os.getenv("LANGFUSE_HOST")
        or os.getenv("LANGFUSE_BASE_URL", "http://localhost:3030"),
        langfuse_public_key=os.getenv("LANGFUSE_PUBLIC_KEY", ""),
        langfuse_secret_key=os.getenv("LANGFUSE_SECRET_KEY", ""),
        taichu_service_base_url=os.getenv(
            "TAICHU_SERVICE_BASE_URL",
            "http://127.0.0.1:3000/v1/agent",
        ),
        taichu_service_token=os.getenv("TAICHU_SERVICE_TOKEN", ""),
        taichu_service_user_id=os.getenv("TAICHU_SERVICE_USER_ID", "eval-user"),
        taichu_service_device_id=os.getenv("TAICHU_SERVICE_DEVICE_ID", "eval-device"),
    )


def _load_extra_repos(reserved: set[str]) -> dict[str, Path]:
    repos: dict[str, Path] = {}
    prefix = "EVAL_REPO_"
    for key, value in os.environ.items():
        if not key.startswith(prefix) or not value:
            continue
        subject = key[len(prefix) :].lower()
        if subject in reserved:
            continue
        if not subject.replace("_", "").isalnum():
            continue
        repos[subject] = Path(value)
    return repos


def _load_dotenv_fallback(path: Path) -> None:
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if not key or key in os.environ:
            continue
        value = value.strip().strip('"').strip("'")
        os.environ[key] = value
