from pathlib import Path
import json
import tempfile
import unittest

from taichu_langfuse_eval.artifacts import summarize_artifacts
from taichu_langfuse_eval.cases import EvalCase
from taichu_langfuse_eval.owner_map import source_pointers
from taichu_langfuse_eval.runner import CommandResult


class ArtifactOwnerMapTests(unittest.TestCase):
    def test_summarizes_system_test_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = Path(tmp)
            (run_dir / "artifacts" / "history").mkdir(parents=True)
            (run_dir / "artifacts" / "interaction").mkdir(parents=True)
            (run_dir / "artifacts" / "debug").mkdir(parents=True)
            (run_dir / "artifacts" / "timeline.jsonl").write_text(
                json.dumps({"kind": "run_started"}) + "\n" + json.dumps({"kind": "run_finished"}) + "\n",
                encoding="utf-8",
            )
            (run_dir / "artifacts" / "history" / "session_history.json").write_text(
                json.dumps({"messages": [{"role": "user"}, {"role": "assistant"}]}),
                encoding="utf-8",
            )
            (run_dir / "artifacts" / "interaction" / "interaction.jsonl").write_text(
                json.dumps({"role": "assistant", "text": "ok"}) + "\n",
                encoding="utf-8",
            )
            (run_dir / "artifacts" / "debug" / "trace.jsonl").write_text(
                json.dumps({"kind": "llm_call"}) + "\n",
                encoding="utf-8",
            )

            summary = summarize_artifacts(run_dir)

            self.assertEqual(summary["artifacts"]["timeline"]["line_count"], 2)
            self.assertEqual(summary["artifacts"]["history"]["roles"]["assistant"], 1)
            self.assertIn("timeline_events=run_finished,run_started", summary["diagnostic_signals"])

    def test_source_pointers_include_component_and_signature_paths(self) -> None:
        case = EvalCase(
            id="device",
            name="device",
            metadata={"component": "harmonyos-device", "capability": "device_env_precheck"},
        )
        result = CommandResult(
            case_id="device",
            command="precheck",
            cwd=".",
            exit_code=1,
            stdout='{"missing":["ohpm","OHOS_SDK_ROOT"]}',
            stderr="",
            duration_seconds=1,
            timed_out=False,
            run_dir=Path(".runs/device"),
        )

        pointers = source_pointers(case, result)

        self.assertTrue(any("clients\\flutteragui" in pointer for pointer in pointers))
        self.assertTrue(any("ffi-v2" in pointer for pointer in pointers))

    def test_source_pointers_include_hermes_component_paths(self) -> None:
        case = EvalCase(
            id="hermes",
            name="hermes",
            metadata={"component": "hermes/agent-assets", "capability": "agent_extensibility"},
        )
        result = CommandResult(
            case_id="hermes",
            command="precheck",
            cwd=".",
            exit_code=1,
            stdout="missing hermes agent assets",
            stderr="",
            duration_seconds=1,
            timed_out=False,
            run_dir=Path(".runs/hermes"),
        )

        pointers = source_pointers(case, result)

        self.assertTrue(any("hermes-agent" in pointer for pointer in pointers))
        self.assertTrue(any("optional-skills" in pointer for pointer in pointers))
