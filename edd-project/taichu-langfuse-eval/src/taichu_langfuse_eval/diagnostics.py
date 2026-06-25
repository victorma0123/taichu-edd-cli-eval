from __future__ import annotations

import json
from pathlib import Path

from .cases import EvalCase
from .artifacts import ARTIFACT_SUMMARY_FILENAME
from .owner_map import source_pointers
from .runner import CommandResult
from .scoring import Score


REPAIR_CONTEXT_FILENAME = "repair-context.md"


def write_repair_context(case: EvalCase, result: CommandResult, scores: list[Score]) -> Path:
    path = result.run_dir / REPAIR_CONTEXT_FILENAME
    failed_scores = _failed_scores(scores)
    status = "PASS" if not failed_scores else "FAIL"
    diagnosis = _diagnosis(case, result, failed_scores)
    pointers = source_pointers(case, result)

    path.write_text(
        "\n".join(
            [
                f"# Repair Context: {case.id}",
                "",
                f"- Status: `{status}`",
                f"- Case name: {case.name}",
                f"- Kind: `{case.kind}`",
                f"- Layer: `{case.metadata.get('layer', 'unknown')}`",
                f"- Component: `{case.metadata.get('component', 'unknown')}`",
                f"- Capability: `{case.metadata.get('capability', case.metadata.get('kind', 'unknown'))}`",
                f"- Exit code: `{result.exit_code}`",
                f"- Timed out: `{result.timed_out}`",
                f"- Duration seconds: `{result.duration_seconds:.3f}`",
                "",
                "## Reproduce",
                "",
                "Run this from the recorded working directory:",
                "",
                "```powershell",
                f"cd {result.cwd}",
                result.command,
                "```",
                "",
                "## Artifacts",
                "",
                f"- Command: `{result.run_dir / 'command.txt'}`",
                f"- Stdout: `{result.run_dir / 'stdout.log'}`",
                f"- Stderr: `{result.run_dir / 'stderr.log'}`",
                f"- Artifact summary: `{result.run_dir / ARTIFACT_SUMMARY_FILENAME}`",
                f"- Repair context: `{path}`",
                "",
                "## Source Pointers",
                "",
                _source_pointer_list(pointers),
                "",
                "## Failed Checks",
                "",
                _failed_checks_table(failed_scores),
                "",
                "## Initial Diagnosis",
                "",
                diagnosis,
                "",
                "## Case Metadata",
                "",
                "```json",
                json.dumps(case.metadata, ensure_ascii=False, indent=2),
                "```",
                "",
                "## Stderr Tail",
                "",
                "```text",
                _tail(result.stderr),
                "```",
                "",
                "## Stdout Tail",
                "",
                "```text",
                _tail(result.stdout),
                "```",
                "",
                "## AI Repair Prompt",
                "",
                _repair_prompt(case, result, failed_scores, diagnosis),
                "",
            ]
        ),
        encoding="utf-8",
    )
    return path


def _failed_scores(scores: list[Score]) -> list[Score]:
    return [
        score
        for score in scores
        if score.value < 1 and score.name not in {"duration_seconds"}
    ]


def _failed_checks_table(failed_scores: list[Score]) -> str:
    if not failed_scores:
        return "No failed checks."
    rows = ["| Check | Value | Comment |", "|---|---:|---|"]
    for score in failed_scores:
        rows.append(f"| `{score.name}` | {score.value:g} | {_escape_table(score.comment)} |")
    return "\n".join(rows)


def _diagnosis(case: EvalCase, result: CommandResult, failed_scores: list[Score]) -> str:
    combined = f"{result.stderr}\n{result.stdout}".lower()
    hints: list[str] = []
    component = str(case.metadata.get("component", ""))
    stdout_json = _json_object(result.stdout)
    missing = stdout_json.get("missing") if isinstance(stdout_json, dict) else None

    if result.timed_out:
        hints.append("The case timed out. Check service readiness, network calls, dependency downloads, and long-running build steps before changing assertions.")
    if result.exit_code != 0:
        hints.append("The command returned a non-zero exit code. Reproduce the exact command first and inspect stderr before changing the dataset.")
    if isinstance(missing, list) and missing:
        missing_text = ", ".join(str(item) for item in missing)
        if str(case.metadata.get("capability", "")).endswith("env_precheck"):
            hints.append(f"Environment prerequisites are missing: {missing_text}. This is an environment readiness issue unless the precheck itself is wrong.")
        else:
            hints.append(f"The precheck reported missing required items: {missing_text}. Compare the dataset expectation with the current TaiChu layout before changing code.")
    if "modulenotfounderror" in combined or "no module named" in combined:
        hints.append("Python import failed. Check PYTHONPATH, virtualenv installation, and package metadata.")
    if "not recognized" in combined or "command not found" in combined or "cannot execute" in combined:
        hints.append("A required executable is missing or not on PATH. Check the toolchain before debugging TaiChu behavior.")
    if "connection refused" in combined or "actively refused" in combined or "health check failed" in combined:
        hints.append("A live service endpoint is unreachable. Start the service, verify base URL/token, then rerun.")
    if "error: could not compile" in combined or "error[" in combined or "failed to run custom build command" in combined:
        hints.append("Rust build failed. Inspect the first compiler error in stderr; later errors are often cascading.")
    if "panicked" in combined or "thread 'main' panicked" in combined:
        hints.append("Runtime panic detected. Inspect the panic site/backtrace and the component owning this case.")
    if not missing and "missing" in combined and "passed" in combined:
        hints.append("A source/route precheck reported missing expected files or markers. Compare the dataset expectation with the current TaiChu layout before changing code.")
    if failed_scores and any(score.name.endswith("_contains") for score in failed_scores):
        hints.append("A text assertion failed. Decide whether the behavior regressed or the assertion is too brittle; prefer stable machine-readable output for future cases.")
    if component:
        hints.append(f"Start code inspection from component `{component}` and the paths mentioned in the dataset metadata.")
    if not hints:
        hints.append("No obvious failure signature was detected. Use the reproduce command and full logs as the source of truth.")
    return "\n".join(f"- {hint}" for hint in hints)


def _repair_prompt(case: EvalCase, result: CommandResult, failed_scores: list[Score], diagnosis: str) -> str:
    checks = ", ".join(score.name for score in failed_scores) or "none"
    return "\n".join(
        [
            "Use this context to repair the evaluated capability.",
            f"Case `{case.id}` targets component `{case.metadata.get('component', 'unknown')}` and capability `{case.metadata.get('capability', case.metadata.get('kind', 'unknown'))}`.",
            f"Failed checks: {checks}.",
            "First reproduce the command exactly, then inspect the full stdout/stderr artifacts.",
            f"Use source pointers from `{result.run_dir / REPAIR_CONTEXT_FILENAME}` before broad repository searches.",
            "If the failure is environment-only, document the missing prerequisite instead of changing TaiChu code.",
            "If the failure is a behavior regression, add or update the narrowest test that proves the fix.",
            "",
            "Initial diagnosis:",
            diagnosis,
        ]
    )


def _tail(text: str, limit: int = 8000) -> str:
    if not text:
        return ""
    if len(text) <= limit:
        return text
    return text[-limit:]


def _escape_table(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def _source_pointer_list(pointers: list[str]) -> str:
    if not pointers:
        return "- No source pointers mapped for this case yet."
    return "\n".join(f"- `{pointer}`" for pointer in pointers)


def _json_object(text: str) -> dict[str, object]:
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        return {}
    return value if isinstance(value, dict) else {}
