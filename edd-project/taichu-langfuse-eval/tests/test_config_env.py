import os
from pathlib import Path
import tempfile
import unittest

from taichu_langfuse_eval.config import _load_dotenv_fallback


class ConfigEnvTests(unittest.TestCase):
    def test_fallback_loads_simple_dotenv_values_without_overwriting(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / ".env"
            path.write_text(
                "\n".join(
                    [
                        "TAICHU_SERVICE_BASE_URL=http://127.0.0.1:3002/v1/agent",
                        'LANGFUSE_BASE_URL="http://localhost:3300"',
                    ]
                ),
                encoding="utf-8",
            )
            old_service = os.environ.pop("TAICHU_SERVICE_BASE_URL", None)
            old_langfuse = os.environ.get("LANGFUSE_BASE_URL")
            os.environ["LANGFUSE_BASE_URL"] = "keep-me"
            try:
                _load_dotenv_fallback(path)
                self.assertEqual(os.environ["TAICHU_SERVICE_BASE_URL"], "http://127.0.0.1:3002/v1/agent")
                self.assertEqual(os.environ["LANGFUSE_BASE_URL"], "keep-me")
            finally:
                if old_service is None:
                    os.environ.pop("TAICHU_SERVICE_BASE_URL", None)
                else:
                    os.environ["TAICHU_SERVICE_BASE_URL"] = old_service
                if old_langfuse is None:
                    os.environ.pop("LANGFUSE_BASE_URL", None)
                else:
                    os.environ["LANGFUSE_BASE_URL"] = old_langfuse


if __name__ == "__main__":
    unittest.main()
