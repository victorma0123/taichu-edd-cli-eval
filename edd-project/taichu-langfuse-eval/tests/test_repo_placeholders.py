from pathlib import Path
import tempfile
import unittest

from taichu_langfuse_eval.cases import EvalCase
from taichu_langfuse_eval.config import EvalConfig
from taichu_langfuse_eval.runner import run_case


class RepoPlaceholderTests(unittest.TestCase):
    def test_runner_expands_extensible_repo_placeholders(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            run_root = root / "runs"
            config = EvalConfig(
                project_root=root,
                taichu_repo=Path(r"D:\code\frames\TaiChu"),
                openclaw_repo=Path(r"D:\code\frames\openclaw"),
                hermes_repo=Path(r"D:\code\frames\hermes-agent"),
                opensquilla_repo=Path(r"D:\code\frames\opensquilla"),
                taichu_config=root / "taichu.local.json",
                run_root=run_root,
                output_dir=root / "outputs",
                command_shell="powershell",
                langfuse_host="",
                langfuse_public_key="",
                langfuse_secret_key="",
                taichu_service_base_url="http://127.0.0.1:3000/v1/agent",
                taichu_service_token="",
                taichu_service_user_id="eval-user",
                taichu_service_device_id="eval-device",
                extra_repos={"sample": Path(r"D:\code\sample-agent")},
            )
            case = EvalCase(
                id="placeholders",
                name="placeholders",
                cwd="{project_root}",
                command=(
                    "powershell -NoProfile -Command "
                    "\"'{openclaw_repo}'; '{hermes_repo}'; '{opensquilla_repo}'; '{taichu_repo}'; '{sample_repo}'\""
                ),
                timeout_seconds=30,
            )

            result = run_case(case, config)

            self.assertEqual(result.exit_code, 0)
            self.assertIn(r"D:\code\frames\openclaw", result.stdout)
            self.assertIn(r"D:\code\frames\hermes-agent", result.stdout)
            self.assertIn(r"D:\code\frames\opensquilla", result.stdout)
            self.assertIn(r"D:\code\frames\TaiChu", result.stdout)
            self.assertIn(r"D:\code\sample-agent", result.stdout)
