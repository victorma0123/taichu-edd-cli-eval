from pathlib import Path
import tempfile
import json
import unittest

from taichu_langfuse_eval.testset_catalog import build_catalog, validate_catalog


class TestsetCatalogTests(unittest.TestCase):
    def test_builds_catalog_from_native_sources(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "clients" / "flutteragui").mkdir(parents=True)
            (root / "ci" / "scripts" / "lib").mkdir(parents=True)
            (root / "docs" / "testing" / "cases").mkdir(parents=True)
            (root / "plugins" / "context_engine" / "jiuwen" / "resources").mkdir(parents=True)
            (root / "clients" / "flutteragui" / "run_device_smoke_tests.sh").write_text(
                'SMOKE_CASES=("hello" "subagent" "web_search" "a" "b" "c" "d" "e" "f" "g")\n'
                'GREY_SMOKE_CASES=("grey")\n'
                'FULL_ONLY_CASES=("f1" "f2" "f3" "f4" "f5" "f6" "f7" "f8" "f9" "f10" "f11" "f12" "f13" "f14" "f15" "f16" "f17" "f18" "f19" "f20")\n',
                encoding="utf-8",
            )
            (root / "ci" / "scripts" / "lib" / "dev-cloud-smoke.py").write_text(
                "\n".join(f'with smoke_case("case_{idx}"):' for idx in range(12)),
                encoding="utf-8",
            )
            (root / "docs" / "testing" / "cases" / "minimal-set-smoke-analysis.md").write_text(
                "| Excel 行 | 用例名称 | 结论 | Smoke case |\n| 11 | 列出目录 | 已新增 | `xlsx_ls_documents` |\n",
                encoding="utf-8",
            )
            (root / "docs" / "testing" / "cases" / "full-set-smoke-gap-analysis.md").write_text(
                "- 全集用例数：336。\n- 当前 blocking `--full`：30 条\n| 范围 | Smoke case |\n| 文件 | `xlsx_ls_documents` |\n",
                encoding="utf-8",
            )
            corpus = {
                "version": 1,
                "embedding_dim": 1024,
                "session_order": [f"s{idx}" for idx in range(50)],
                "sessions": {f"s{idx}": {"session": {"category_name": "文档", "final_complexity": "simple"}} for idx in range(50)},
            }
            (root / "plugins" / "context_engine" / "jiuwen" / "resources" / "corpus.json").write_text(
                json.dumps(corpus, ensure_ascii=False),
                encoding="utf-8",
            )

            catalog = build_catalog(root)
            failures = validate_catalog(catalog)

            self.assertEqual(catalog["device_smoke"]["counts"]["full"], 30)
            self.assertEqual(catalog["cloud_smoke"]["counts"]["total"], 12)
            self.assertEqual(catalog["jiuwen_corpus"]["session_count"], 50)
            self.assertEqual(failures, [])
