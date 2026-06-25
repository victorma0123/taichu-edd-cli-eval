from pathlib import Path
import json
import tempfile
import unittest

from taichu_langfuse_eval.cases import EvalCase, Expectations
from taichu_langfuse_eval.diagnostics import write_repair_context
from taichu_langfuse_eval.report import generate_report
from taichu_langfuse_eval.runner import CommandResult
from taichu_langfuse_eval.scoring import score_result


class DiagnosticsReportTests(unittest.TestCase):
    def test_repair_context_includes_failed_checks_and_reproduce_command(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = Path(tmp) / "case"
            run_dir.mkdir()
            case = EvalCase(
                id="case",
                name="Broken case",
                command="cargo check",
                cwd="D:\\repo",
                expect=Expectations(exit_code=0, stderr_not_contains=("error:",)),
                metadata={"layer": "L2", "component": "core/taichu-core-sdk", "capability": "sdk_compile"},
            )
            result = CommandResult(
                case_id="case",
                command="cargo check",
                cwd="D:\\repo",
                exit_code=1,
                stdout="",
                stderr="error: could not compile taichu-core-sdk",
                duration_seconds=1.2,
                timed_out=False,
                run_dir=run_dir,
            )
            scores = score_result(case, result)

            path = write_repair_context(case, result, scores)

            text = path.read_text(encoding="utf-8")
            self.assertIn("Failed Checks", text)
            self.assertIn("cargo check", text)
            self.assertIn("Rust build failed", text)

    def test_report_summarizes_failed_case_and_repair_context(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            results = root / "eval-results.jsonl"
            run_dir = root / ".runs" / "case"
            record = {
                "case": {
                    "id": "case",
                    "name": "Broken case",
                    "metadata": {"layer": "L2", "component": "core"},
                },
                "result": {
                    "exit_code": 1,
                    "duration_seconds": 0.5,
                    "run_dir": str(run_dir),
                },
                "scores": [
                    {"name": "exit_code", "value": 0.0, "comment": "Expected exit code 0, got 1."},
                    {"name": "passed", "value": 0.0, "comment": "One or more checks failed."},
                ],
            }
            results.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")

            report = generate_report(results, root / "report.md")

            text = report.read_text(encoding="utf-8")
            self.assertIn("Failed: `1`", text)
            self.assertIn("repair-context.md", text)
            self.assertIn("Expected exit code 0", text)
