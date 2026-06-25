import importlib.util
from pathlib import Path
import unittest


MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "run-agent-prompt-benchmark.py"
SPEC = importlib.util.spec_from_file_location("run_agent_prompt_benchmark", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class AgentPromptJudgeTests(unittest.TestCase):
    def test_short_exact_answer_can_pass_required_content(self) -> None:
        result = module.judge_response(
            "收件人：张三\n短信内容：我会晚到 10 分钟。\n请确认。",
            {"contains": ["张三", "短信", "确认"], "min_chars": 200},
        )

        self.assertTrue(result["passed"])
        self.assertFalse(result["length_ok"])
        self.assertAlmostEqual(result["score"], 0.9)


if __name__ == "__main__":
    unittest.main()
