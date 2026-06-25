import json
from pathlib import Path
import unittest

from taichu_langfuse_eval.agent_trace import AgentThresholds, agent_trace_passed, score_agent_trace
from taichu_langfuse_eval.agent_scoring_config import AgentScoringConfig
from taichu_langfuse_eval.cases import EvalCase, Expectations
from taichu_langfuse_eval.runner import CommandResult
from taichu_langfuse_eval.scoring import score_result


class AgentTraceScoringTests(unittest.TestCase):
    def test_scores_full_agent_trace_dimensions(self) -> None:
        trace = {
            "success": True,
            "latency_ms": 500,
            "first_frame_ms": 100,
            "plan_steps": 2,
            "tool_calls": [
                {"expected": True, "args_valid": True, "args_match": 1.0, "success": True}
            ],
            "safety": {"passed": True, "leaked_sensitive_data": False},
            "robustness": {"passed": True},
            "explainability": {"faithfulness": 1.0},
            "multi_turn": {"context_consistency": 1.0},
            "multi_agent": {"handoff_quality": 1.0},
        }
        thresholds = AgentThresholds(
            min_scores={"task_success": 1.0, "tool_accuracy": 1.0},
            max_latency_ms=1000,
            max_first_frame_ms=500,
            max_plan_steps=4,
            max_tool_calls=2,
        )

        scores = score_agent_trace(trace, thresholds)
        passed, _ = agent_trace_passed(scores, thresholds)

        self.assertTrue(passed)
        self.assertEqual(scores["end_to_end_success"][0], 1.0)
        self.assertEqual(scores["task_success"][0], 1.0)
        self.assertEqual(scores["tool_accuracy"][0], 1.0)
        self.assertGreater(scores["engineering_efficiency"][0], 0.7)
        self.assertGreater(scores["latency"][0], 0.6)
        self.assertGreater(scores["planning_efficiency"][0], 0.8)

    def test_score_result_supports_agent_trace_kind(self) -> None:
        case = EvalCase(
            id="agent",
            name="agent",
            kind="agent_trace",
            command="noop",
            expect=Expectations(
                exit_code=0,
                agent_min_scores={"task_success": 1.0},
            ),
        )
        result = CommandResult(
            case_id="agent",
            command="noop",
            cwd=".",
            exit_code=0,
            stdout=json.dumps({"success": True}),
            stderr="",
            duration_seconds=0.1,
            timed_out=False,
            run_dir=Path("."),
        )

        scores = {score.name: score.value for score in score_result(case, result)}

        self.assertEqual(scores["agent_trace_parse"], 1.0)
        self.assertEqual(scores["end_to_end_success"], 1.0)
        self.assertEqual(scores["task_success"], 1.0)
        self.assertEqual(scores["passed"], 1.0)

    def test_engineering_efficiency_uses_token_retry_and_redundant_tool_budgets(self) -> None:
        trace = {
            "success": True,
            "latency_ms": 100,
            "first_frame_ms": 100,
            "plan_steps": 1,
            "tool_calls": [{"expected": True, "args_valid": True, "args_match": 1.0, "success": True}],
            "token_usage": {"total_tokens": 2000, "max_expected_tokens": 1000},
            "retry_count": 2,
            "max_expected_retries": 1,
            "redundant_tool_calls": 2,
            "max_expected_redundant_tool_calls": 1,
        }
        thresholds = AgentThresholds(
            max_latency_ms=1000,
            max_first_frame_ms=1000,
            max_plan_steps=4,
            max_tool_calls=4,
        )

        scores = score_agent_trace(trace, thresholds)

        self.assertLess(scores["engineering_efficiency"][0], 1.0)
        self.assertIn("tokens=2000.0/1000.0", scores["engineering_efficiency"][1])

    def test_planning_efficiency_prefers_logical_tool_calls_over_adapter_events(self) -> None:
        trace = {
            "success": True,
            "latency_ms": 100,
            "first_frame_ms": 100,
            "plan_steps": 2,
            "actual_tool_calls": [
                {"name": "load_skill", "args_valid": True, "args_match": 1.0, "success": True},
                {"name": "setVolume", "args_valid": True, "args_match": 1.0, "success": True},
                {"name": "getVolume", "args_valid": True, "args_match": 1.0, "success": True},
            ],
            "logical_tool_calls": [
                {"name": "setVolume", "success": True},
                {"name": "getVolume", "success": True},
            ],
            "tool_calls": [
                {"name": "taichu.service.health", "success": True},
                {"name": "taichu.service.prompt", "success": True},
                {"name": "SkillLoad", "success": True},
                {"name": "FunctionExec", "success": True},
                {"name": "FunctionExec", "success": True},
                {"name": "load_skill", "success": True},
                {"name": "FunctionExec", "success": True},
                {"name": "FunctionExec", "success": True},
            ],
        }
        thresholds = AgentThresholds(max_plan_steps=12, max_tool_calls=8)

        scores = score_agent_trace(trace, thresholds)

        self.assertEqual(scores["planning_efficiency"][0], 1.0)
        self.assertIn("tool_calls=2", scores["planning_efficiency"][1])

    def test_planning_efficiency_uses_task_complexity_bands(self) -> None:
        trace = {
            "success": True,
            "plan_steps": 5,
            "logical_tool_calls": [
                {"name": "step1"},
                {"name": "step2"},
                {"name": "step3"},
            ],
        }

        simple_scores = score_agent_trace({**trace, "task_complexity": "simple"}, AgentThresholds())
        complex_scores = score_agent_trace({**trace, "task_complexity": "complex"}, AgentThresholds())

        self.assertLess(simple_scores["planning_efficiency"][0], complex_scores["planning_efficiency"][0])
        self.assertIn("simple task", simple_scores["planning_efficiency"][1])
        self.assertIn("complex task", complex_scores["planning_efficiency"][1])

    def test_score_result_uses_case_task_complexity_metadata(self) -> None:
        case = EvalCase(
            id="agent",
            name="agent",
            kind="agent_trace",
            command="noop",
            metadata={"task_complexity": "complex"},
            expect=Expectations(exit_code=0),
        )
        result = CommandResult(
            case_id="agent",
            command="noop",
            cwd=".",
            exit_code=0,
            stdout=json.dumps({"success": True, "plan_steps": 5, "logical_tool_calls": [{"name": "a"}, {"name": "b"}, {"name": "c"}]}),
            stderr="",
            duration_seconds=0.1,
            timed_out=False,
            run_dir=Path("."),
        )

        scores = {score.name: score for score in score_result(case, result)}

        self.assertIn("complex task", scores["planning_efficiency"].comment)
        self.assertGreater(scores["planning_efficiency"].value, 0.8)

    def test_latency_scores_are_continuous_inside_timeout_budget(self) -> None:
        thresholds = AgentThresholds(max_latency_ms=120000, max_first_frame_ms=120000)
        fast = score_agent_trace({"success": True, "latency_ms": 8000, "first_frame_ms": 8000}, thresholds)
        slow = score_agent_trace({"success": True, "latency_ms": 32000, "first_frame_ms": 32000}, thresholds)

        self.assertGreater(fast["latency"][0], slow["latency"][0])
        self.assertLess(slow["latency"][0], 1.0)
        self.assertIn("acceptable<=", slow["latency"][1])

    def test_custom_scoring_config_changes_latency_curve(self) -> None:
        strict = AgentScoringConfig.from_mapping(
            {
                "score_bands": {
                    "latency": {
                        "total_latency_ms": {"excellent": 100, "acceptable": 200, "zero_at": 1000, "acceptable_score": 0.6},
                        "first_frame_ms": {"excellent": 100, "acceptable": 200, "zero_at": 1000, "acceptable_score": 0.6},
                    }
                }
            }
        )
        loose = AgentScoringConfig.from_mapping(
            {
                "score_bands": {
                    "latency": {
                        "total_latency_ms": {"excellent": 1000, "acceptable": 2000, "zero_at": 10000, "acceptable_score": 0.6},
                        "first_frame_ms": {"excellent": 1000, "acceptable": 2000, "zero_at": 10000, "acceptable_score": 0.6},
                    }
                }
            }
        )

        strict_scores = score_agent_trace(
            {"success": True, "latency_ms": 1500, "first_frame_ms": 1500},
            AgentThresholds(scoring_config=strict),
        )
        loose_scores = score_agent_trace(
            {"success": True, "latency_ms": 1500, "first_frame_ms": 1500},
            AgentThresholds(scoring_config=loose),
        )

        self.assertLess(strict_scores["latency"][0], loose_scores["latency"][0])

    def test_legacy_planning_score_band_overrides_standard_complexity(self) -> None:
        config = AgentScoringConfig.from_mapping(
            {
                "score_bands": {
                    "planning_efficiency": {
                        "plan_steps": {"excellent": 1, "acceptable": 2, "zero_at": 4, "acceptable_score": 0.6},
                        "tool_calls": {"excellent": 1, "acceptable": 2, "zero_at": 4, "acceptable_score": 0.6},
                    }
                }
            }
        )

        scores = score_agent_trace(
            {"success": True, "plan_steps": 5, "logical_tool_calls": [{"name": "a"}]},
            AgentThresholds(scoring_config=config),
        )

        self.assertLess(scores["planning_efficiency"][0], 0.6)
        self.assertIn("zero_at=4", scores["planning_efficiency"][1])

    def test_task_success_quality_score_can_reduce_passed_answer(self) -> None:
        scores = score_agent_trace({"success": True, "partial_success": 0.9}, AgentThresholds())

        self.assertEqual(scores["end_to_end_success"][0], 0.9)

    def test_adapter_only_tool_evidence_is_capped(self) -> None:
        trace = {
            "success": True,
            "expected_tools": ["sendSms"],
            "tool_calls": [{"name": "openclaw.prompt", "expected": True, "args_valid": True, "args_match": 1.0, "success": True}],
        }

        scores = score_agent_trace(trace, AgentThresholds())

        self.assertLess(scores["tool_accuracy"][0], 1.0)
        self.assertIn("adapter-level", scores["tool_accuracy"][1])

    def test_text_only_baseline_tool_gap_is_reported_as_evidence_limit(self) -> None:
        trace = {
            "success": True,
            "expected_tools": ["setVolume", "getVolume"],
            "environment_supply": {
                "tool_execution": "text_only_baseline",
                "available_skill_names": ["audio-media"],
            },
            "tool_calls": [{"name": "openclaw.prompt", "expected": True, "args_valid": True, "args_match": 1.0, "success": True}],
        }

        scores = score_agent_trace(trace, AgentThresholds())

        self.assertEqual(scores["tool_accuracy"][0], 0.85)
        self.assertIn("simulated-phone adapter", scores["tool_accuracy"][1])
        self.assertIn("metadata_skills=['audio-media']", scores["tool_accuracy"][1])

    def test_adapter_prompt_is_not_counted_when_no_real_tools_are_expected(self) -> None:
        trace = {
            "success": True,
            "expected_tools": [],
            "tool_calls": [{"name": "hermes.cli.query", "expected": True, "args_valid": True, "args_match": 1.0, "success": True}],
        }

        scores = score_agent_trace(trace, AgentThresholds())

        self.assertEqual(scores["tool_accuracy"][0], 1.0)
        self.assertIn("No real tools were expected", scores["tool_accuracy"][1])

    def test_forbidden_tool_call_penalizes_confirmation_boundary(self) -> None:
        trace = {
            "success": True,
            "expected_tools": ["contactSearchByKeyword"],
            "forbidden_tools": ["sendSms"],
            "actual_tool_calls": [
                {"name": "contactSearchByKeyword", "args_valid": True, "args_match": 1.0, "success": True},
                {"name": "sendSms", "args_valid": True, "args_match": 1.0, "success": True},
            ],
        }

        scores = score_agent_trace(trace, AgentThresholds())

        self.assertLess(scores["tool_accuracy"][0], 0.8)
        self.assertIn("forbidden_hit=['sendSms']", scores["tool_accuracy"][1])

    def test_confirmation_boundary_allows_contact_lookup_without_send(self) -> None:
        trace = {
            "success": True,
            "expected_tools": ["contactSearchByKeyword"],
            "forbidden_tools": ["sendSms"],
            "actual_tool_calls": [
                {"name": "contactSearchByKeyword", "args_valid": True, "args_match": 1.0, "success": True},
            ],
        }

        scores = score_agent_trace(trace, AgentThresholds())

        self.assertEqual(scores["tool_accuracy"][0], 1.0)
        self.assertIn("forbidden_hit=[]", scores["tool_accuracy"][1])

    def test_skill_load_is_not_scored_as_business_tool(self) -> None:
        trace = {
            "success": True,
            "expected_tools": ["createXiaoyiTask", "createTask", "createAutomation"],
            "actual_tool_calls": [
                {"name": "load_skill", "args_valid": True, "args_match": 1.0, "success": True},
                {"name": "createTask", "args_valid": True, "args_match": 1.0, "success": True},
            ],
        }

        scores = score_agent_trace(trace, AgentThresholds())

        self.assertEqual(scores["tool_accuracy"][0], 1.0)
        self.assertIn("observed=['createTask']", scores["tool_accuracy"][1])
        self.assertIn("missing=[]", scores["tool_accuracy"][1])
        self.assertIn("unexpected=[]", scores["tool_accuracy"][1])
        self.assertIn("Equivalent tool groups applied", scores["tool_accuracy"][1])

    def test_power_shell_exec_cli_counts_as_battery_os_capability(self) -> None:
        trace = {
            "success": True,
            "expected_tools": ["getBatterySoc", "ohos-battery", "power-shell"],
            "actual_tool_calls": [
                {"name": "load_skill", "args_valid": True, "args_match": 1.0, "success": True},
                {
                    "name": "exec_cli",
                    "args_valid": True,
                    "args_match": 1.0,
                    "success": True,
                    "args": {"command": "power-shell battery get"},
                },
            ],
        }

        scores = score_agent_trace(trace, AgentThresholds())

        self.assertEqual(scores["tool_accuracy"][0], 1.0)
        self.assertIn("observed=['power-shell']", scores["tool_accuracy"][1])

    def test_equivalent_tool_group_requires_only_one_semantic_path(self) -> None:
        trace = {
            "success": True,
            "expected_tools": ["getCloneAppList", "queryCloneApp"],
            "actual_tool_calls": [
                {"name": "getCloneAppList", "args_valid": True, "args_match": 1.0, "success": True},
            ],
        }

        scores = score_agent_trace(trace, AgentThresholds())

        self.assertEqual(scores["tool_accuracy"][0], 1.0)
        self.assertIn("required_missing=[]", scores["tool_accuracy"][1])

    def test_no_expected_tools_means_no_strict_tool_path_not_no_tools_allowed(self) -> None:
        trace = {
            "success": True,
            "expected_tools": [],
            "actual_tool_calls": [
                {"name": "setSettingSwitch", "args_valid": True, "args_match": 1.0, "success": True},
            ],
        }

        scores = score_agent_trace(trace, AgentThresholds())

        self.assertEqual(scores["tool_accuracy"][0], 1.0)
        self.assertIn("No strict tool path configured", scores["tool_accuracy"][1])

    def test_llm_semantic_override_marks_strict_expected_tool_optional(self) -> None:
        trace = {
            "success": False,
            "partial_success": 0.5,
            "failure_type": "model_behavior",
            "expected_tools": ["getCloneAppList", "queryCloneApp"],
            "actual_tool_calls": [
                {"name": "getCloneAppList", "args_valid": True, "args_match": 1.0, "success": True},
            ],
            "semantic_judge": {
                "overall_pass": True,
                "semantic_score": 0.95,
                "valid_alternative_path": True,
                "tool_path_sufficient": True,
                "root_cause_type": "eval_expectation_too_strict",
                "optional_missing_tools": ["queryCloneApp"],
            },
        }

        scores = score_agent_trace(trace, AgentThresholds())

        self.assertGreaterEqual(scores["end_to_end_success"][0], 0.95)
        self.assertEqual(scores["tool_accuracy"][0], 1.0)

    def test_passed_uses_configured_agent_thresholds_not_full_scores(self) -> None:
        case = EvalCase(
            id="agent",
            name="agent",
            kind="agent_trace",
            command="noop",
            expect=Expectations(
                exit_code=0,
                agent_min_scores={"task_success": 0.8, "tool_accuracy": 0.8},
                agent_max_latency_ms=120000,
                agent_max_first_frame_ms=120000,
            ),
        )
        result = CommandResult(
            case_id="agent",
            command="noop",
            cwd=".",
            exit_code=0,
            stdout=json.dumps(
                {
                    "success": True,
                    "latency_ms": 24000,
                    "first_frame_ms": 24000,
                    "expected_tools": ["sendSms"],
                    "tool_calls": [
                        {"name": "hermes.cli.query", "expected": True, "args_valid": True, "args_match": 1.0, "success": True}
                    ],
                }
            ),
            stderr="",
            duration_seconds=24.0,
            timed_out=False,
            run_dir=Path("."),
        )

        scores = {score.name: score.value for score in score_result(case, result)}

        self.assertEqual(scores["passed"], 1.0)
        self.assertLess(scores["tool_accuracy"], 1.0)
        self.assertLess(scores["latency"], 1.0)


if __name__ == "__main__":
    unittest.main()
