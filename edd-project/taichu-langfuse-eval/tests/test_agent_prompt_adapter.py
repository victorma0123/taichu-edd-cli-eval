from __future__ import annotations

import importlib.util
from pathlib import Path
import unittest


def load_adapter():
    path = Path(__file__).resolve().parents[1] / "scripts" / "run-agent-prompt-benchmark.py"
    spec = importlib.util.spec_from_file_location("run_agent_prompt_benchmark", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("failed to load adapter")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class AgentPromptAdapterTests(unittest.TestCase):
    def test_extracts_gateway_boundary_json(self) -> None:
        adapter = load_adapter()
        raw = '--boundary\r\nContent-Type: application/json\r\n\r\n{"accessToken":"abc","hwUid":"u1"}\r\n--boundary--'

        self.assertEqual(
            adapter.decode_json(raw),
            {"accessToken": "abc", "hwUid": "u1"},
        )

    def test_bearer_preserves_existing_prefix(self) -> None:
        adapter = load_adapter()

        self.assertEqual(adapter.bearer("abc"), "Bearer abc")
        self.assertEqual(adapter.bearer("Bearer abc"), "Bearer abc")


if __name__ == "__main__":
    unittest.main()
