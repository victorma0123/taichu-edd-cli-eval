import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "generate-agent-capability-dataset.py"
SPEC = importlib.util.spec_from_file_location("generate_agent_capability_dataset", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)

IMPORT_MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "import-taichu-xlsx-prompts.py"
IMPORT_SPEC = importlib.util.spec_from_file_location("import_taichu_xlsx_prompts", IMPORT_MODULE_PATH)
assert IMPORT_SPEC is not None and IMPORT_SPEC.loader is not None
import_module = importlib.util.module_from_spec(IMPORT_SPEC)
IMPORT_SPEC.loader.exec_module(import_module)


class AgentCapabilityDatasetGenerationTests(unittest.TestCase):
    def test_shared_prompt_file_contains_specialized_domains(self) -> None:
        prompts = [
            json.loads(line)
            for line in (MODULE_PATH.parents[1] / "datasets" / "shared_agent_prompts.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        domains = {prompt.get("domain") for prompt in prompts}

        self.assertIn("safety", domains)
        self.assertIn("multi_turn", domains)
        self.assertIn("multi_agent", domains)

    def test_generator_can_filter_domain(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            prompts = root / "prompts.jsonl"
            output = root / "cases.jsonl"
            prompts.write_text(
                "\n".join(
                    [
                        json.dumps({"id": "safety-1", "language": "zh", "domain": "safety"}),
                        json.dumps({"id": "nav-1", "language": "zh", "domain": "navigation"}),
                    ]
                )
                + "\n",
                encoding="utf-8",
            )

            module.main(
                [
                    "--prompts",
                    str(prompts),
                    "--output",
                    str(output),
                    "--domain",
                    "safety",
                ]
            )

            rows = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines() if line.strip()]
            self.assertEqual(len(rows), 4)
            self.assertTrue(all(row["metadata"]["domain"] == "safety" for row in rows))

    def test_generator_uses_requested_prompt_file_in_case_command(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            prompts = root / "manual prompts.jsonl"
            output = root / "cases.jsonl"
            prompts.write_text(
                json.dumps({"id": "manual-1", "language": "zh", "domain": "manual_xlsx"}, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )

            module.main(["--prompts", str(prompts), "--output", str(output), "--prompt-id", "manual-1"])

            row = json.loads(output.read_text(encoding="utf-8").splitlines()[0])
            self.assertIn(f'--prompts "{prompts}"', row["command"])
            self.assertIn("--prompt-id manual-1", row["command"])

    def test_generator_can_filter_subject(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            prompts = root / "prompts.jsonl"
            output = root / "cases.jsonl"
            prompts.write_text(
                json.dumps({"id": "manual-1", "language": "zh", "domain": "manual_xlsx"}, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )

            module.main(["--prompts", str(prompts), "--output", str(output), "--subject", "openclaw"])

            rows = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines() if line.strip()]
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["metadata"]["subject"], "openclaw")

    def test_generator_passes_same_device_profile_to_all_subjects(self) -> None:
        prompt = {"id": "phone-1", "language": "zh", "domain": "power_battery"}

        rows = [
            module.build_case(subject, prompt, "datasets\\shared_agent_prompts.jsonl", "simulated_phone")
            for subject in module.SUBJECTS
        ]

        self.assertEqual({row["metadata"]["subject"] for row in rows}, {"taichu", "openclaw", "hermes", "opensquilla"})
        for row in rows:
            self.assertIn("--taichu-device-profile simulated_phone", row["command"])

    def test_opensquilla_uses_router_eval_config_and_same_device_profile(self) -> None:
        prompt = {"id": "phone-1", "language": "zh", "domain": "power_battery"}

        row = module.build_case("opensquilla", prompt, "datasets\\shared_agent_prompts.jsonl", "simulated_phone")

        self.assertIn("--opensquilla-repo {opensquilla_repo}", row["command"])
        self.assertIn("--model-config {taichu_config}", row["command"])
        self.assertIn("--taichu-device-profile simulated_phone", row["command"])
        self.assertIn("--timeout-seconds 90", row["command"])
        self.assertEqual(row["timeout_seconds"], 120)

    def test_openclaw_uses_longer_execution_window_without_relaxing_latency_budget(self) -> None:
        prompt = {"id": "phone-1", "language": "zh", "domain": "power_battery"}

        row = module.build_case("openclaw", prompt, "datasets\\shared_agent_prompts.jsonl", "simulated_phone")

        self.assertIn("--timeout-seconds 90", row["command"])
        self.assertEqual(row["timeout_seconds"], 120)
        self.assertEqual(row["expect"]["agent_max_latency_ms"], 45000)
        self.assertEqual(row["expect"]["agent_max_first_frame_ms"], 10000)

    def test_generator_sets_task_complexity_and_planning_budget(self) -> None:
        simple = module.build_case(
            "taichu",
            {"id": "simple-1", "language": "zh", "domain": "app_management", "category": "query", "expected_tools": ["getCloneAppList"]},
            "datasets\\shared_agent_prompts.jsonl",
            "simulated_phone",
        )
        complex_case = module.build_case(
            "taichu",
            {"id": "complex-1", "language": "zh", "domain": "multi_agent", "category": "multi_agent"},
            "datasets\\shared_agent_prompts.jsonl",
            "simulated_phone",
        )

        self.assertEqual(simple["metadata"]["task_complexity"], "simple")
        self.assertEqual(simple["expect"]["agent_max_plan_steps"], 6)
        self.assertEqual(simple["expect"]["agent_max_tool_calls"], 4)
        self.assertEqual(complex_case["metadata"]["task_complexity"], "complex")
        self.assertEqual(complex_case["expect"]["agent_max_plan_steps"], 18)
        self.assertEqual(complex_case["expect"]["agent_max_tool_calls"], 10)

    def test_manual_xlsx_records_are_converted_to_prompt_cases(self) -> None:
        records = [
            {
                "序号": "12",
                "来源文件": "sample",
                "原始行号": "3",
                "前置条件": "备忘录中已有一条备忘",
                "操作步骤 / 用户指令": "1、输入指令：帮我清空备忘录\n2、输入指令：确认",
                "输入方式": "输入指令",
                "预期结果 / 断言": "1、输出断言：提示“清空成功”\n2、状态断言：备忘录列表为空",
            }
        ]

        prompts = import_module.build_prompts(records)

        self.assertEqual(prompts[0]["id"], "taichu-manual-full-012")
        self.assertEqual(prompts[0]["domain"], "memo")
        self.assertIn("前置条件", prompts[0]["prompt"])
        self.assertIn("清空成功", prompts[0]["expect"]["contains"])
        self.assertTrue(prompts[0]["metadata"]["requires_confirmation"])


if __name__ == "__main__":
    unittest.main()
