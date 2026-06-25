from pathlib import Path
import unittest

from taichu_langfuse_eval.cases import EvalCase, Expectations
from taichu_langfuse_eval.runner import CommandResult
from taichu_langfuse_eval.scoring import score_result


class ScoringTests(unittest.TestCase):
    def test_scores_pass_when_expectations_match(self) -> None:
        case = EvalCase(
            id="case-1",
            name="case",
            command="echo ok",
            cwd=".",
            expect=Expectations(
                exit_code=0,
                stdout_contains=("ok",),
                stderr_not_contains=("panic",),
            ),
        )
        result = CommandResult(
            case_id="case-1",
            command="echo ok",
            cwd=".",
            exit_code=0,
            stdout="ok\n",
            stderr="",
            duration_seconds=0.1,
            timed_out=False,
            run_dir=Path(".runs/case-1"),
        )

        scores = score_result(case, result)

        self.assertEqual(next(score for score in scores if score.name == "passed").value, 1.0)

    def test_scores_fail_on_forbidden_text(self) -> None:
        case = EvalCase(
            id="case-1",
            name="case",
            command="echo panic",
            cwd=".",
            expect=Expectations(exit_code=0, stdout_not_contains=("panic",)),
        )
        result = CommandResult(
            case_id="case-1",
            command="echo panic",
            cwd=".",
            exit_code=0,
            stdout="panic\n",
            stderr="",
            duration_seconds=0.1,
            timed_out=False,
            run_dir=Path(".runs/case-1"),
        )

        scores = score_result(case, result)

        self.assertEqual(next(score for score in scores if score.name == "passed").value, 0.0)
