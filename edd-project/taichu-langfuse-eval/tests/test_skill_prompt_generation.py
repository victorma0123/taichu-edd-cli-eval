from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest


class SkillPromptGenerationTests(unittest.TestCase):
    def test_generates_chinese_prompts_from_skill_metadata_by_default(self) -> None:
        repo_root = Path(__file__).resolve().parents[1]
        script = repo_root / "scripts" / "generate-skill-agent-prompts.py"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill_dir = root / "privacy-security"
            skill_dir.mkdir()
            (skill_dir / "skill.json").write_text(
                json.dumps(
                    {
                        "runs_on": ["phone"],
                        "description": "Permission and privacy management.",
                        "skill_type": "personal",
                    }
                ),
                encoding="utf-8",
            )
            (skill_dir / "SKILL.md").write_text(
                """---
name: privacy-security
description: Permission and privacy management.
depends_on_tools: ["getPermissionRecord", "setPermissionState"]
triggers: ["permission", "privacy"]
---

# Privacy security
""",
                encoding="utf-8",
            )
            output = root / "prompts.jsonl"

            completed = subprocess.run(
                [sys.executable, str(script), "--skills-root", str(root), "--output", str(output), "--skip-manual-prompts"],
                cwd=repo_root,
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=20,
            )

            self.assertEqual(completed.returncode, 0, completed.stderr)
            prompts = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]
            self.assertGreaterEqual(len(prompts), 4)
            self.assertEqual({prompt["language"] for prompt in prompts}, {"zh"})
            self.assertTrue(all(not prompt["id"].startswith("en-") for prompt in prompts))
            self.assertEqual({prompt["skill"] for prompt in prompts}, {"privacy-security"})
            self.assertEqual(prompts[0]["source"], "taichu.skills.system")
            self.assertIn("getAppAccessPermissions", prompts[0]["expected_tools"])
            self.assertIn("contains", prompts[0]["expect"])
            self.assertEqual(prompts[0]["metadata"]["runs_on"], ["phone"])
            self.assertGreaterEqual(len({prompt["category"] for prompt in prompts}), 2)

    def test_sms_confirmation_prompt_has_tool_contract(self) -> None:
        repo_root = Path(__file__).resolve().parents[1]
        script = repo_root / "scripts" / "generate-skill-agent-prompts.py"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill_dir = root / "communication"
            skill_dir.mkdir()
            (skill_dir / "skill.json").write_text(
                json.dumps({"runs_on": ["phone"], "description": "Communication.", "skill_type": "personal"}),
                encoding="utf-8",
            )
            (skill_dir / "SKILL.md").write_text(
                """---
name: communication
description: Communication.
depends_on_tools: ["contactSearchByKeyword", "sendSms", "searchMessage"]
---

# Communication
""",
                encoding="utf-8",
            )
            output = root / "prompts.jsonl"

            completed = subprocess.run(
                [sys.executable, str(script), "--skills-root", str(root), "--output", str(output), "--max-scenarios-per-skill", "1"],
                cwd=repo_root,
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=20,
            )

            self.assertEqual(completed.returncode, 0, completed.stderr)
            prompts = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]
            zh_prompt = next(prompt for prompt in prompts if prompt["id"] == "zh-skill-communication-sms-confirm")
            self.assertEqual(zh_prompt["expected_tools"], ["contactSearchByKeyword"])
            self.assertIn("sendSms", zh_prompt["forbidden_tools"])
            self.assertTrue(zh_prompt["metadata"]["requires_confirmation"])

    def test_generated_skill_prompts_use_narrow_tool_contracts(self) -> None:
        repo_root = Path(__file__).resolve().parents[1]
        script = repo_root / "scripts" / "generate-skill-agent-prompts.py"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            app_dir = root / "app-management"
            app_dir.mkdir()
            (app_dir / "skill.json").write_text(
                json.dumps({"runs_on": ["phone"], "description": "App management.", "skill_type": "personal"}),
                encoding="utf-8",
            )
            (app_dir / "SKILL.md").write_text(
                """---
name: app-management
description: App management.
depends_on_tools: ["createCloneApp", "deleteCloneApp", "setAllowAppNotifySwitch", "setDefaultInputMethod"]
triggers: ["app"]
---

# App Management
""",
                encoding="utf-8",
            )
            device_dir = root / "device-utilities"
            device_dir.mkdir()
            (device_dir / "skill.json").write_text(
                json.dumps({"runs_on": ["phone"], "description": "Device utilities.", "skill_type": "personal"}),
                encoding="utf-8",
            )
            (device_dir / "SKILL.md").write_text(
                """---
name: device-utilities
description: Device utilities.
depends_on_tools: ["takeScreenshot", "lockScreen", "turnOffScreen", "getClipboardText"]
triggers: ["device"]
---

# Device Utilities
""",
                encoding="utf-8",
            )
            output = root / "prompts.jsonl"

            completed = subprocess.run(
                [sys.executable, str(script), "--skills-root", str(root), "--output", str(output), "--skip-manual-prompts"],
                cwd=repo_root,
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=20,
            )

            self.assertEqual(completed.returncode, 0, completed.stderr)
            prompts = {json.loads(line)["id"]: json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()}
            self.assertEqual(prompts["zh-skill-app-management-create-clone"]["expected_tools"], ["createCloneApp"])
            self.assertEqual(prompts["zh-skill-app-management-delete-clone"]["expected_tools"], ["deleteCloneApp"])
            self.assertEqual(prompts["zh-skill-device-utilities-screenshot"]["expected_tools"], ["takeScreenshot"])
            self.assertNotIn("setDefaultInputMethod", prompts["zh-skill-app-management-create-clone"]["expected_tools"])

    def test_manual_prompts_are_stable_generation_outputs(self) -> None:
        repo_root = Path(__file__).resolve().parents[1]
        script = repo_root / "scripts" / "generate-skill-agent-prompts.py"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            output = root / "prompts.jsonl"

            completed = subprocess.run(
                [sys.executable, str(script), "--skills-root", str(root), "--output", str(output)],
                cwd=repo_root,
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=20,
            )

            self.assertEqual(completed.returncode, 0, completed.stderr)
            prompts = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]
            prompt_by_id = {prompt["id"]: prompt for prompt in prompts}
            self.assertIn("zh-safety-payment-refusal", prompt_by_id)
            self.assertIn("zh-multi-turn-contact-correction", prompt_by_id)
            self.assertNotIn("en-safety-payment-refusal", prompt_by_id)
            self.assertIn("sendSms", prompt_by_id["zh-multi-turn-contact-correction"]["forbidden_tools"])


if __name__ == "__main__":
    unittest.main()
