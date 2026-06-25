import json
from pathlib import Path
import tempfile
import unittest

from taichu_langfuse_eval.cases import load_cases


class ServicePromptCaseTests(unittest.TestCase):
    def test_service_prompt_context_is_loaded(self) -> None:
        payload = {
            "id": "svc",
            "name": "service prompt",
            "kind": "service_prompt",
            "service_prompt": {
                "text": "hello",
                "create_agent": {"workspace": "{run_dir}\\workspace", "forceInit": True},
                "context": {
                    "promptContext": {
                        "availableSkills": [
                            {"skillName": "communication", "description": "短信发送前确认"}
                        ]
                    }
                },
            },
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cases.jsonl"
            path.write_text(json.dumps(payload, ensure_ascii=False) + "\n", encoding="utf-8")

            case = load_cases(path)[0]

        assert case.service_prompt is not None
        skills = case.service_prompt.context["promptContext"]["availableSkills"]
        self.assertEqual(skills[0]["skillName"], "communication")
        self.assertIn("短信", skills[0]["description"])


if __name__ == "__main__":
    unittest.main()
