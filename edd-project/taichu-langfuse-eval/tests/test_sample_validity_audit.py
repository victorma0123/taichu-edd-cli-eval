import tempfile
from pathlib import Path
import sys
import unittest


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from taichu_langfuse_eval.sample_validity_audit import build_audit, main


class SampleValidityAuditTests(unittest.TestCase):
    def test_build_audit_reports_subject_validity_even_without_invalid_samples(self) -> None:
        audit = build_audit(
            [
                {
                    "case_id": "case-1",
                    "subject": "taichu",
                    "valid_sample": True,
                    "runtime_status": "VALID",
                },
                {
                    "case_id": "case-2",
                    "subject": "hermes",
                    "valid_sample": True,
                    "runtime_status": "VALID",
                },
            ]
        )

        self.assertEqual(audit["summary"]["total_records"], 2)
        self.assertEqual(audit["summary"]["invalid_count"], 0)
        self.assertEqual(audit["subjects"]["taichu"]["total_count"], 1)
        self.assertEqual(audit["subjects"]["taichu"]["valid_count"], 1)
        self.assertEqual(audit["subjects"]["taichu"]["invalid_count"], 0)
        self.assertEqual(audit["subjects"]["hermes"]["invalid_rate"], 0.0)

    def test_fail_on_actionable_returns_nonzero_for_harness_issue(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            details = root / "details.json"
            details.write_text(
                """[
  {
    "case_id": "case-1",
    "subject": "taichu",
    "valid_sample": false,
    "runtime_status": "INVALID",
    "failure_type": "harness_schema_mismatch",
    "invalid_reason": "Validation failed for tool: name: required"
  }
]""",
                encoding="utf-8",
            )

            exit_code = main(
                [
                    "--details",
                    str(details),
                    "--output-json",
                    str(root / "audit.json"),
                    "--output-md",
                    str(root / "audit.md"),
                    "--fail-on-actionable",
                ]
            )

            self.assertEqual(exit_code, 1)


if __name__ == "__main__":
    unittest.main()
