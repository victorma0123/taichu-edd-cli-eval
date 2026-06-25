from pathlib import Path
import unittest

from taichu_langfuse_eval.cases import EvalCase, Expectations
from taichu_langfuse_eval.runner import CommandResult
from taichu_langfuse_eval.scoring import score_result


class JsonRpcScoringTests(unittest.TestCase):
    def test_scores_jsonrpc_result_contains_nested_dict(self) -> None:
        case = EvalCase(
            id="rpc",
            name="rpc",
            kind="jsonrpc",
            expect=Expectations(
                exit_code=0,
                jsonrpc_result_contains={"status": "ok"},
            ),
        )
        result = CommandResult(
            case_id="rpc",
            command="jsonrpc POST http://example.test method=health.check",
            cwd=".",
            exit_code=0,
            stdout='{"response":{"jsonrpc":"2.0","result":{"status":"ok","version":"1"},"id":1}}',
            stderr="",
            duration_seconds=0.1,
            timed_out=False,
            run_dir=Path(".runs/rpc"),
        )

        scores = score_result(case, result)

        self.assertEqual(next(score for score in scores if score.name == "jsonrpc_result_contains").value, 1.0)
        self.assertEqual(next(score for score in scores if score.name == "passed").value, 1.0)

    def test_scores_jsonrpc_error_code(self) -> None:
        case = EvalCase(
            id="rpc",
            name="rpc",
            kind="jsonrpc",
            expect=Expectations(exit_code=0, jsonrpc_error_code=-32601),
        )
        result = CommandResult(
            case_id="rpc",
            command="jsonrpc POST http://example.test method=missing",
            cwd=".",
            exit_code=0,
            stdout='{"response":{"jsonrpc":"2.0","error":{"code":-32601,"message":"method not found"},"id":1}}',
            stderr="",
            duration_seconds=0.1,
            timed_out=False,
            run_dir=Path(".runs/rpc"),
        )

        scores = score_result(case, result)

        self.assertEqual(next(score for score in scores if score.name == "jsonrpc_error_code").value, 1.0)
        self.assertEqual(next(score for score in scores if score.name == "passed").value, 1.0)
