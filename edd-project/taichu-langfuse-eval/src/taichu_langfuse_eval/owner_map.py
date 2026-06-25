from __future__ import annotations

from .cases import EvalCase
from .runner import CommandResult


COMPONENT_PATHS = {
    "langfuse": [
        "D:\\code\\edd-project\\taichu-langfuse-eval\\scripts",
        "D:\\code\\edd-project\\taichu-langfuse-eval\\.env",
    ],
    "eval-runner": ["D:\\code\\edd-project\\taichu-langfuse-eval\\src\\taichu_langfuse_eval"],
    "config": ["D:\\code\\edd-project\\taichu-langfuse-eval\\configs"],
    "repo": ["D:\\code\\frames\\TaiChu"],
    "hermes/repo": ["D:\\code\\frames\\hermes-agent"],
    "docs": ["D:\\code\\frames\\TaiChu\\docs"],
    "hermes/docs": ["D:\\code\\frames\\hermes-agent\\docs", "D:\\code\\frames\\hermes-agent\\README.md"],
    "apps/taichu-cli": ["D:\\code\\frames\\TaiChu\\apps\\taichu-cli"],
    "core/taichu-core-sdk": ["D:\\code\\frames\\TaiChu\\core\\taichu-core-sdk"],
    "services/rust/taichu-service": ["D:\\code\\frames\\TaiChu\\services\\rust\\taichu-service"],
    "services/rust/taichu-service/system_test": [
        "D:\\code\\frames\\TaiChu\\services\\rust\\taichu-service\\src\\system_test",
        "D:\\code\\frames\\TaiChu\\libs\\system-test",
    ],
    "libs/system-test": ["D:\\code\\frames\\TaiChu\\libs\\system-test"],
    "cloud-collab": ["D:\\code\\frames\\TaiChu\\cloud-collab"],
    "cloud-collab/taichu-sdk": ["D:\\code\\frames\\TaiChu\\cloud-collab\\taichu-sdk"],
    "clients/flutteragui": ["D:\\code\\frames\\TaiChu\\clients\\flutteragui"],
    "harmonyos-device": [
        "D:\\code\\frames\\TaiChu\\clients\\flutteragui",
        "D:\\code\\frames\\TaiChu\\libs\\mobile\\taichu-ffi-v2",
        "D:\\code\\frames\\TaiChu\\docs\\guides\\ffi-v2-developer-guide.md",
    ],
    "hermes/cli": [
        "D:\\code\\frames\\hermes-agent\\cli.py",
        "D:\\code\\frames\\hermes-agent\\run_agent.py",
        "D:\\code\\frames\\hermes-agent\\hermes_cli",
    ],
    "hermes/build": [
        "D:\\code\\frames\\hermes-agent\\pyproject.toml",
        "D:\\code\\frames\\hermes-agent\\package.json",
        "D:\\code\\frames\\hermes-agent\\uv.lock",
    ],
    "hermes/tests": [
        "D:\\code\\frames\\hermes-agent\\tests",
        "D:\\code\\frames\\hermes-agent\\apps\\desktop\\src",
    ],
    "hermes/agent-assets": [
        "D:\\code\\frames\\hermes-agent\\AGENTS.md",
        "D:\\code\\frames\\hermes-agent\\skills",
        "D:\\code\\frames\\hermes-agent\\optional-skills",
        "D:\\code\\frames\\hermes-agent\\plugins",
        "D:\\code\\frames\\hermes-agent\\providers",
    ],
}

SIGNATURE_PATHS = (
    (
        "modulenotfounderror",
        ["D:\\code\\edd-project\\taichu-langfuse-eval\\src", "D:\\code\\edd-project\\taichu-langfuse-eval\\pyproject.toml"],
    ),
    (
        "no module named",
        ["D:\\code\\edd-project\\taichu-langfuse-eval\\src", "D:\\code\\edd-project\\taichu-langfuse-eval\\pyproject.toml"],
    ),
    ("error: could not compile", ["D:\\code\\frames\\TaiChu\\Cargo.cloud.toml"]),
    ("failed to run custom build command", ["D:\\code\\frames\\TaiChu\\Cargo.cloud.toml"]),
    ("health check failed", ["D:\\code\\frames\\TaiChu\\services\\rust\\taichu-service\\src"]),
    (
        "connection refused",
        [
            "D:\\code\\edd-project\\taichu-langfuse-eval\\.env",
            "D:\\code\\frames\\TaiChu\\services\\rust\\taichu-service",
        ],
    ),
    ("ohpm", ["D:\\code\\frames\\TaiChu\\clients\\flutteragui", "D:\\code\\frames\\TaiChu\\docs\\guides"]),
    ("hvigorw", ["D:\\code\\frames\\TaiChu\\clients\\flutteragui"]),
    ("ohos_sdk_root", ["D:\\code\\frames\\TaiChu\\docs\\guides\\ffi-v2-developer-guide.md"]),
)


def source_pointers(case: EvalCase, result: CommandResult) -> list[str]:
    pointers: list[str] = []
    component = str(case.metadata.get("component", ""))
    pointers.extend(COMPONENT_PATHS.get(component, []))

    combined = f"{result.stderr}\n{result.stdout}".lower()
    for signature, paths in SIGNATURE_PATHS:
        if signature in combined:
            pointers.extend(paths)

    seen: set[str] = set()
    output: list[str] = []
    for pointer in pointers:
        if pointer not in seen:
            output.append(pointer)
            seen.add(pointer)
    return output
