from __future__ import annotations

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from ragas_retrieval_eval.cli import (
    evaluate_cases,
    load_cases,
    score_case_locally,
)


class LocalMetricTests(unittest.TestCase):
    def test_score_case_locally(self) -> None:
        case = {
            "case_id": "case-001",
            "user_input": "question",
            "retrieved_context_ids": ["doc-a", "doc-b", "doc-c"],
            "reference_context_ids": ["doc-a", "doc-c", "doc-d"],
        }

        self.assertEqual(
            score_case_locally(case),
            {
                "id_based_context_precision": 2 / 3,
                "id_based_context_recall": 2 / 3,
            },
        )

    def test_evaluate_cases_locally(self) -> None:
        cases = [
            {
                "case_id": "case-001",
                "user_input": "question 1",
                "retrieved_context_ids": ["doc-a", "doc-b"],
                "reference_context_ids": ["doc-a"],
            },
            {
                "case_id": "case-002",
                "user_input": "question 2",
                "retrieved_context_ids": ["doc-x"],
                "reference_context_ids": ["doc-y"],
            },
        ]

        report = evaluate_cases(cases, engine="local")

        self.assertEqual(report["engine"], "local")
        self.assertEqual(report["summary"]["id_based_context_precision"], 0.25)
        self.assertEqual(report["summary"]["id_based_context_recall"], 0.5)
        self.assertEqual(len(report["cases"]), 2)


class LoadCaseTests(unittest.TestCase):
    def test_load_cases_rejects_duplicate_ids(self) -> None:
        case = {
            "case_id": "case-001",
            "user_input": "question",
            "retrieved_context_ids": ["doc-a", "doc-a"],
            "reference_context_ids": ["doc-a"],
        }

        with TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "cases.jsonl"
            path.write_text(json.dumps(case), encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "must not contain duplicates"):
                load_cases(path)


if __name__ == "__main__":
    unittest.main()
