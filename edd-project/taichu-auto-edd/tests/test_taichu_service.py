from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from taichu_auto_edd.taichu_service import (
    ServiceReadyOptions,
    _ensure_runtime_skills,
    _prepare_and_start_service,
    _run_prompt_smoke,
)


class TaiChuServiceReadinessTests(unittest.TestCase):
    def test_ensure_runtime_skills_copies_system_skills_to_eval_workspace(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "source-skills"
            (source / "app-management").mkdir(parents=True)
            (source / "app-management" / "SKILL.md").write_text("# app-management\n", encoding="utf-8")
            (source / "app-management" / "skill.json").write_text('{"runs_on":["phone"]}', encoding="utf-8")
            run_dir = root / "run"

            result = _ensure_runtime_skills(
                ServiceReadyOptions(
                    base_url="http://127.0.0.1:3000/v1/agent",
                    run_dir=run_dir,
                    skills_root=source,
                )
            )
            copied = (
                run_dir
                / "workspaces"
                / "eval-user"
                / "agent_instances"
                / "sys_celia_main"
                / "meta_data"
                / "skills"
                / "app-management"
                / "SKILL.md"
            )

            self.assertTrue(result["ok"])
            self.assertEqual(result["skill_count"], 1)
            self.assertIn("app-management", result["skills"])
            self.assertTrue(copied.is_file())

    def test_prompt_smoke_passes_simulated_phone_profile(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            python = project / ".venv" / "Scripts" / "python.exe"
            script = project / "scripts" / "run-agent-prompt-benchmark.py"
            python.parent.mkdir(parents=True)
            script.parent.mkdir(parents=True)
            python.write_text("", encoding="utf-8")
            script.write_text("", encoding="utf-8")
            completed = subprocess.CompletedProcess(
                args=[],
                returncode=0,
                stdout='{"subject":"taichu","success":true}\n',
                stderr="",
            )

            with patch("taichu_auto_edd.taichu_service.subprocess.run", return_value=completed) as run:
                result = _run_prompt_smoke(
                    ServiceReadyOptions(
                        base_url="http://127.0.0.1:3000/v1/agent",
                        run_dir=project / "run",
                        langfuse_project=project,
                        taichu_device_profile="simulated_phone",
                    ),
                    token="jwt-token",
                    a_system_token="ast-token",
                )

        self.assertTrue(result["ok"])
        command = run.call_args.args[0]
        env = run.call_args.kwargs["env"]
        self.assertIn("--taichu-device-profile", command)
        self.assertEqual(command[command.index("--taichu-device-profile") + 1], "simulated_phone")
        self.assertEqual(env["TAICHU_EVAL_DEVICE_PROFILE"], "simulated_phone")

    def test_missing_wsl_binary_runs_build_before_start(self) -> None:
        options = ServiceReadyOptions(
            base_url="http://127.0.0.1:3000/v1/agent",
            run_dir=Path("run"),
            start_script=Path("start-taichu-service-wsl.sh"),
            build_script=Path("build-taichu-service-wsl.sh"),
        )
        checks = [
            {"ok": False, "failure_type": "build_artifact_missing", "missing_binary": "/tmp/taichu-service"},
            {"ok": True, "checked": True, "binary": "/tmp/taichu-service"},
        ]

        with (
            patch("taichu_auto_edd.taichu_service._check_start_script_artifact", side_effect=checks),
            patch("taichu_auto_edd.taichu_service._build_service", return_value={"ok": True, "exit_code": 0}) as build,
            patch("taichu_auto_edd.taichu_service._start_service", return_value={"ok": True, "exit_code": 0}) as start,
        ):
            steps, result = _prepare_and_start_service(options, start_step_name="start_service")

        self.assertTrue(result["ok"])
        build.assert_called_once_with(Path("build-taichu-service-wsl.sh"))
        start.assert_called_once_with(Path("start-taichu-service-wsl.sh"))
        self.assertEqual(
            [step["name"] for step in steps],
            [
                "start_service_artifact_check",
                "start_service_build_if_missing",
                "start_service_artifact_check_after_build",
                "start_service",
            ],
        )

    def test_missing_wsl_binary_without_build_is_classified(self) -> None:
        options = ServiceReadyOptions(
            base_url="http://127.0.0.1:3000/v1/agent",
            run_dir=Path("run"),
            start_script=Path("start-taichu-service-wsl.sh"),
            build_if_missing=False,
        )

        with (
            patch(
                "taichu_auto_edd.taichu_service._check_start_script_artifact",
                return_value={
                    "ok": False,
                    "failure_type": "build_artifact_missing",
                    "missing_binary": "/tmp/taichu-service",
                },
            ),
            patch("taichu_auto_edd.taichu_service._start_service") as start,
        ):
            _steps, result = _prepare_and_start_service(options, start_step_name="start_service")

        self.assertFalse(result["ok"])
        self.assertEqual(result["failure_type"], "build_artifact_missing")
        self.assertEqual(result["missing_binary"], "/tmp/taichu-service")
        start.assert_not_called()


if __name__ == "__main__":
    unittest.main()
