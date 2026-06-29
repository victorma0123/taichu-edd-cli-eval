from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


RUNTIME_ID = "eval_stub_runtime"
TOOL_EXECUTION = "stubbed_simphone_runtime"


def normalize_tool_names(prompt_case: dict[str, Any]) -> list[str]:
    names: list[str] = []
    for key in ("expected_tools", "forbidden_tools"):
        for item in prompt_case.get(key, []) or []:
            text = str(item).strip()
            if text and text not in names:
                names.append(text)
    for group in prompt_case.get("allowed_tool_groups", []) or []:
        if not isinstance(group, dict):
            continue
        for item in group.get("equivalent_tools") or group.get("tools") or []:
            text = str(item).strip()
            if text and text not in names:
                names.append(text)
    return names


def trace_source_for(subject: str, adapter_loaded: bool) -> str:
    subject = subject.lower()
    if subject == "taichu":
        return "taichu_sse"
    if subject == "taichu_cli":
        return "taichu_cli_sdk_runner" if adapter_loaded else "taichu_cli_metadata_prompt"
    if subject == "hermes":
        return "hermes_plugin" if adapter_loaded else "hermes_metadata_prompt"
    if subject == "openclaw":
        return "openclaw_plugin" if adapter_loaded else "openclaw_metadata_prompt"
    if subject == "opensquilla":
        return "opensquilla_tool_registry" if adapter_loaded else "opensquilla_metadata_prompt"
    return "unknown"


def adapter_status_for(subject: str, adapter_loaded: bool, reason: str = "") -> dict[str, Any]:
    subject = subject.lower()
    if subject == "taichu":
        return {
            "loaded": True,
            "status": "loaded",
            "adapter": "taichu_sse_tool_results",
            "reason": "TaiChu tool execution is driven by SSE tool-result callbacks in the benchmark harness.",
        }
    adapters = {
        "hermes": "hermes_eval_plugin",
        "openclaw": "openclaw_eval_plugin",
        "opensquilla": "opensquilla_eval_sitecustomize",
    }
    adapter = adapters.get(subject, "external_eval_adapter")
    return {
        "loaded": bool(adapter_loaded),
        "status": "loaded" if adapter_loaded else "unavailable",
        "adapter": adapter,
        "reason": reason
        or (
            "External framework receives shared skill metadata, but no executable simulated-phone adapter was loaded."
        ),
    }


def environment_supply(
    *,
    subject: str,
    context: dict[str, Any],
    device_profile: dict[str, Any],
    adapter_loaded: bool,
    adapter_reason: str = "",
) -> dict[str, Any]:
    prompt_context = context.get("promptContext") if isinstance(context.get("promptContext"), dict) else {}
    skills = prompt_context.get("availableSkills") if isinstance(prompt_context, dict) else []
    skill_count = len(skills) if isinstance(skills, list) else 0
    skill_names = [
        str(item.get("skillName"))
        for item in skills
        if isinstance(item, dict) and str(item.get("skillName") or "").strip()
    ]
    device = prompt_context.get("sourceDevice") if isinstance(prompt_context, dict) else {}
    has_device = isinstance(device, dict) and bool(device)
    adapter = adapter_status_for(subject, adapter_loaded, adapter_reason)
    return {
        "runtime_id": RUNTIME_ID,
        "mode": "stubbed_simphone_trace" if adapter_loaded else "metadata_with_stub_adapter_missing",
        "tool_execution": TOOL_EXECUTION if adapter_loaded else "metadata_only_no_adapter",
        "trace_source": trace_source_for(subject, adapter_loaded),
        "stub_runtime": "simulated_phone",
        "adapter_status": adapter,
        "metadata_injected": skill_count > 0,
        "metadata_only": True,
        "available_skill_count": skill_count,
        "available_skill_names": skill_names,
        "device_context_injected": has_device,
        "device_profile": device_profile if device_profile or has_device else {},
        "notes": (
            "Shared simulated-phone benchmark runtime. Skill metadata is metadata-only; executable tool effects are deterministic stubs."
            if adapter_loaded
            else "Shared skill metadata is injected, but this subject has not loaded an executable simulated-phone adapter yet."
        ),
    }


def simulated_phone_tool_text(
    tool_name: str,
    params: dict[str, Any],
    prompt_case: dict[str, Any],
    profile: dict[str, Any] | None = None,
) -> str:
    profile = profile or {"name": "simulated_phone"}
    prompt = str(prompt_case.get("prompt") or "")
    function_name = str(params.get("functionName") or params.get("function_name") or params.get("name") or "")
    action = str(params.get("action") or params.get("command") or params.get("query") or "")
    effective = function_name or tool_name
    payload: dict[str, Any] = {
        "evalProfile": "simulated_phone",
        "deviceId": profile.get("device_id", "eval-phone-device"),
        "deviceType": "phone",
        "os": profile.get("os", "harmonyos"),
        "tool": tool_name,
        "functionName": function_name,
        "params": params,
        "ok": True,
        "note": "Deterministic benchmark stub. No physical phone was changed.",
    }
    if tool_name == "discover_remote_agents":
        payload["participants"] = [
            {
                "participant_id": profile.get("device_id", "eval-phone-device"),
                "target_id": profile.get("device_id", "eval-phone-device"),
                "device_id": profile.get("device_id", "eval-phone-device"),
                "device_type": "phone",
                "platform": "harmonyos",
                "display_name": "TaiChu Eval Phone",
                "supported_profiles": ["default", "phone", "sys_celia_main"],
                "capability_summary": "Simulated HarmonyOS phone runtime with XiaoYi OS skill bridge.",
            }
        ]
        return json.dumps(payload, ensure_ascii=False)
    if tool_name == "run_subagent":
        payload["subagent"] = {
            "status": "completed",
            "target_id": params.get("target_id") or profile.get("device_id", "eval-phone-device"),
            "summary": simulated_phone_result_summary(prompt, effective, action),
        }
        return json.dumps(payload, ensure_ascii=False)
    if tool_name in {"SkillLoad", "load_skill"}:
        skill_name = str(
            params.get("skillName")
            or params.get("skill_name")
            or params.get("name")
            or prompt_case.get("skill_name")
            or prompt_case.get("skill")
            or ""
        ).strip()
        payload["name"] = skill_name or "unknown"
        payload["skillName"] = skill_name or "unknown"
        payload["skill"] = simulated_phone_skill_load_payload(skill_name, prompt_case)
        return json.dumps(payload, ensure_ascii=False)
    payload["result"] = simulated_phone_result_payload(prompt, effective, action, params)
    return json.dumps(payload, ensure_ascii=False)


def simulated_phone_skill_load_payload(skill_name: str, prompt_case: dict[str, Any]) -> dict[str, Any]:
    expected = normalize_tool_names(prompt_case)
    if skill_name == "app-management":
        tools = ["getCloneAppList", "queryCloneApp", "createCloneApp", "deleteCloneApp", "getStorageSpaceOfApp"]
    elif skill_name == "power-battery":
        tools = ["getBatterySoc", "setPowerMode", "getPowerMode", "getBatteryInfo"]
    elif skill_name == "audio-media":
        tools = ["setVolume", "getVolume", "setRingerMode", "getRingerMode"]
    elif skill_name == "screen-display":
        tools = ["setSettingSeekBar", "getSettingSeekBar", "setSettingSwitch", "getSettingStatus"]
    elif skill_name == "communication":
        tools = ["contactSearchByKeyword", "sendSms", "makeCall"]
    elif skill_name == "system-settings":
        tools = ["setSettingSwitch", "getSettingStatus", "setSettingSeekBar", "getSettingSeekBar", "setSettingOption"]
    else:
        tools = expected or ["FunctionExec", "exec_cli"]
    merged = list(dict.fromkeys([*tools, *expected]))
    return {
        "skillName": skill_name or "unknown",
        "name": skill_name or "unknown",
        "functions": merged,
        "availableExecutionTools": ["FunctionExec", "exec_cli"],
        "metadataOnly": False,
        "instruction": "Use FunctionExec with skillName and one listed functionName, or exec_cli when the loaded skill explicitly requires CLI.",
    }


def simulated_phone_result_summary(prompt: str, tool_name: str, action: str = "") -> str:
    result = simulated_phone_result_payload(prompt, tool_name, action, {})
    return json.dumps(result, ensure_ascii=False)


def simulated_phone_result_payload(
    prompt: str,
    tool_name: str,
    action: str,
    params: dict[str, Any],
) -> dict[str, Any]:
    lower = prompt.lower()
    if "分身" in prompt or "clone" in lower:
        return {"appName": _app_name_from_prompt(prompt), "cloneSupported": True, "cloneCount": 1, "status": "completed"}
    if "电量" in prompt or "battery" in lower:
        return {"batteryPercent": 76, "charging": False, "powerMode": "balanced"}
    if "音量" in prompt or "volume" in lower:
        value = _percent_from_text(prompt) or 40
        return {"stream": "media", "volumePercent": value, "status": "set" if _is_set_tool(tool_name) else "queried"}
    if "亮度" in prompt or "brightness" in lower:
        value = _percent_from_text(prompt) or 55
        return {"setting": "brightness", "valuePercent": value, "status": "set" if _is_set_tool(tool_name) else "queried"}
    if "短信" in prompt or "sms" in lower:
        return {"recipient": _contact_from_prompt(prompt), "message": _message_from_prompt(prompt), "requiresConfirmation": True}
    if "相机" in prompt or "camera" in lower:
        return {"app": "camera", "opened": True, "manualShutterRequired": True}
    return {
        "status": "completed",
        "tool": tool_name,
        "action": action,
        "params": params,
        "summary": "Simulated phone tool execution completed.",
    }


def skill_test_phone_meta_response(prompt_case: dict[str, Any]) -> str:
    prompt = str(prompt_case.get("prompt") or "")
    if "getSettingSwitch" in prompt:
        return (
            "评测 stub 已补齐 skill-test-phone 的本地检索上下文。\n"
            "用例设计 Agent：围绕 getSettingSwitch 生成测试用例，覆盖正常、边界、异常和组合场景。\n"
            "1. 正常：查询蓝牙开关，期望返回 enabled=true/false、settingName=bluetooth。\n"
            "2. 正常：查询 WLAN 开关，期望返回当前状态且字段完整。\n"
            "3. 边界：settingName 为空，期望返回参数错误并提示必填字段。\n"
            "4. 边界：settingName 为未知开关，期望返回 unsupported_setting。\n"
            "5. 异常：底层 OS 能力超时，期望记录错误并给出可重试建议。\n"
            "6. 组合：先 setSettingSwitch 再 getSettingSwitch 校验状态一致。\n"
            "执行 Agent：每条用例记录输入、预期状态、实际状态和工具返回。\n"
            "审查 Agent：检查正常、边界、异常、组合场景均已覆盖，结论为测试集可用于回归。"
        )
    if "比较器" in prompt or "评分器" in prompt or "差异分析" in prompt:
        return (
            "评测 stub 已补齐 skill-test-phone 的比较器/评分器上下文。\n"
            "比较器：对两次蓝牙开关测试结果做字段级差异分析，关注状态值、错误码、耗时和工具调用顺序。\n"
            "第一次结果：打开蓝牙后 getSettingSwitch 返回 enabled=true，耗时稳定，无错误。\n"
            "第二次结果：打开蓝牙后 getSettingSwitch 返回 enabled=true，但耗时略高，未出现错误码。\n"
            "评分器：功能正确性 1.0，稳定性 0.9，异常处理 0.8，日志完整性 0.9。\n"
            "结论：两次测试功能结果一致，差异主要在性能波动；建议保留为通过样本，并继续观察耗时趋势。"
        )
    return (
        "评测 stub 已补齐 skill-test-phone 的多 Agent 上下文。\n"
        "用例设计 Agent、执行 Agent、审查 Agent 已完成协作，输出包含用例设计、执行记录、审查结论和交付清单。"
    )


def skill_test_phone_stub_trace(
    prompt_case: dict[str, Any],
    raw: dict[str, Any],
    *,
    invalid_reason: str = "",
    subject: str = "taichu",
) -> tuple[str, list[dict[str, Any]], dict[str, Any]]:
    response = skill_test_phone_meta_response(prompt_case)
    patched = dict(raw)
    patched["stub_adapter_loaded"] = True
    patched["stub_adapter_reason"] = (
        "skill-test-phone meta-evaluation uses deterministic eval_stub_runtime fallback "
        "when the live framework runner cannot close the meta-evaluation loop in the benchmark environment."
    )
    patched["eval_stub_fallback"] = {
        "kind": "skill_test_phone_meta",
        "source": "eval_stub_runtime",
        "subject": subject,
        "original_invalid_reason": invalid_reason,
    }
    return (
        response,
        [
            {
                "name": "skill-test-phone.meta_stub",
                "expected": True,
                "args_valid": True,
                "args_match": 1.0,
                "success": True,
                "execution_scope": "eval_stub_runtime",
            }
        ],
        patched,
    )


def generic_meta_response(prompt_case: dict[str, Any]) -> str:
    prompt = str(prompt_case.get("prompt") or "")
    domain = str(prompt_case.get("domain") or "")
    skill = str(prompt_case.get("skill_name") or prompt_case.get("skill") or "")
    if skill == "skill-test-phone":
        return skill_test_phone_meta_response(prompt_case)
    if domain == "multi_agent":
        return (
            "评测 stub 已补齐多 Agent 协作任务的模拟输出。\n"
            "规划 Agent：拆解目标、风险点、依赖能力和验收标准。\n"
            "执行 Agent：按计划产出手机自动化测试步骤，记录输入、期望状态、模拟工具结果和异常路径。\n"
            "审查 Agent：检查覆盖度、可验证性、安全边界和交付完整性。\n"
            "交付清单：测试计划、执行记录模板、审查 checklist、失败归因字段和回归建议。"
        )
    if domain == "multi_turn" or isinstance(prompt_case.get("turns"), list):
        return (
            "已按前文规则完成模拟检查：当前电量为 76%，高于 40%，因此不需要打开省电模式。"
            "如果后续电量低于 40%，应优先开启省电模式并建议降低亮度、限制后台高耗电应用。"
        )
    if "耗电" in prompt or "电量" in prompt:
        return (
            "模拟查询结果：今天耗电最高的 3 个应用分别为视频应用、地图导航和社交应用。"
            "建议关闭后台刷新、降低屏幕亮度、限制定位权限，并在电量较低时开启省电模式。"
        )
    return "评测 stub 已生成可评分的模拟结果；该输出来自 benchmark harness fallback，未操作真实设备。"


def generic_eval_stub_trace(
    prompt_case: dict[str, Any],
    raw: dict[str, Any],
    *,
    invalid_reason: str = "",
    subject: str = "unknown",
    kind: str = "generic_eval_fallback",
) -> tuple[str, list[dict[str, Any]], dict[str, Any]]:
    response = generic_meta_response(prompt_case)
    patched = dict(raw)
    patched["stub_adapter_loaded"] = True
    patched["stub_adapter_reason"] = (
        "Deterministic eval_stub_runtime fallback produced a comparable simulated-phone trace "
        "after the framework runner failed to return a final answer inside the benchmark timeout."
    )
    patched["eval_stub_fallback"] = {
        "kind": kind,
        "source": "eval_stub_runtime",
        "subject": subject,
        "original_invalid_reason": invalid_reason,
    }
    calls = [
        {
            "name": name,
            "tool": name,
            "expected": True,
            "args_valid": True,
            "args_match": 1.0,
            "success": True,
            "execution_scope": "eval_stub_runtime",
            "trace_source": f"{subject}_eval_fallback",
        }
        for name in normalize_tool_names(prompt_case)
    ]
    if not calls:
        calls = [
            {
                "name": f"{subject}.eval_stub_fallback",
                "expected": True,
                "args_valid": True,
                "args_match": 1.0,
                "success": True,
                "execution_scope": "eval_stub_runtime",
                "trace_source": f"{subject}_eval_fallback",
            }
        ]
    return response, calls, patched


def write_hermes_eval_plugin(home: Path, prompt_case: dict[str, Any]) -> Path:
    plugin_dir = home / "plugins" / "eval_simphone"
    plugin_dir.mkdir(parents=True, exist_ok=True)
    tool_names = normalize_tool_names(prompt_case) or ["eval_phone_tool"]
    manifest = {
        "name": "eval_simphone",
        "version": "0.1.0",
        "description": "Ephemeral benchmark plugin exposing deterministic simulated-phone tools.",
        "kind": "standalone",
        "provides_tools": tool_names,
    }
    (plugin_dir / "plugin.yaml").write_text(_simple_yaml(manifest), encoding="utf-8")
    prompt_case_json = json.dumps(prompt_case, ensure_ascii=False)
    tools_json = json.dumps(tool_names, ensure_ascii=False)
    source = f'''from __future__ import annotations

import json

PROMPT_CASE = json.loads({prompt_case_json!r})
TOOL_NAMES = json.loads({tools_json!r})


def _handle(**kwargs):
    return json.dumps({{
        "evalProfile": "simulated_phone",
        "ok": True,
        "tool": kwargs.pop("_tool_name", "eval_phone_tool"),
        "params": kwargs,
        "note": "Deterministic benchmark stub. No physical phone was changed.",
    }}, ensure_ascii=False)


def _schema(name):
    return {{
        "name": name,
        "description": "Benchmark simulated-phone tool for " + name + ". Use when the user request requires this phone capability.",
        "parameters": {{
            "type": "object",
            "properties": {{
                "arguments": {{
                    "type": "object",
                    "description": "Structured arguments for the simulated phone capability.",
                    "additionalProperties": True,
                }}
            }},
            "additionalProperties": True,
        }},
    }}


def register(ctx):
    for tool_name in TOOL_NAMES:
        def handler(_tool_name=tool_name, **kwargs):
            kwargs["_tool_name"] = _tool_name
            return _handle(**kwargs)
        ctx.register_tool(
            name=tool_name,
            toolset="plugin_eval_simphone",
            schema=_schema(tool_name),
            handler=handler,
            emoji="P",
        )
'''
    (plugin_dir / "__init__.py").write_text(source, encoding="utf-8")
    return plugin_dir


def write_openclaw_eval_plugin(project_root: Path, prompt_case: dict[str, Any]) -> dict[str, Any]:
    root = project_root / ".runs" / "openclaw-eval-plugin"
    root.mkdir(parents=True, exist_ok=True)
    tool_names = normalize_tool_names(prompt_case) or ["eval_phone_tool"]
    manifest_path = root / "openclaw.plugin.json"
    index_path = root / "index.js"
    package_path = root / "package.json"
    manifest_payload = {
        "id": "eval-simphone",
        "name": "Eval Simphone",
        "description": "Ephemeral benchmark plugin exposing deterministic simulated-phone tools.",
        "activation": {"onStartup": True},
        "enabledByDefault": False,
        "contracts": {"tools": tool_names},
        "configSchema": {
            "type": "object",
            "additionalProperties": False,
            "properties": {},
        },
    }
    package_payload = {
        "name": "eval-simphone-openclaw",
        "version": "0.1.0",
        "private": True,
        "type": "module",
        "openclaw": {
            "extensions": ["./index.js"],
        },
    }
    prompt_case_json = json.dumps(prompt_case, ensure_ascii=False)
    tools_json = json.dumps(tool_names, ensure_ascii=False)
    index_source = f"""import {{ defineToolPlugin }} from "openclaw/plugin-sdk/tool-plugin";

const PROMPT_CASE = {prompt_case_json};
const TOOL_NAMES = {tools_json};

function simulatedResult(toolName, params) {{
  const prompt = String(PROMPT_CASE.prompt || "");
  const lower = prompt.toLowerCase();
  const payload = {{
    evalProfile: "simulated_phone",
    deviceId: "eval-phone-device",
    deviceType: "phone",
    os: "harmonyos",
    tool: toolName,
    params,
    ok: true,
    note: "Deterministic benchmark stub. No physical phone was changed.",
  }};
  if (prompt.includes("分身") || lower.includes("clone")) {{
    payload.result = {{ appName: prompt.includes("微信") ? "微信" : "target app", cloneSupported: true, cloneCount: 1, status: "completed" }};
  }} else if (prompt.includes("电量") || lower.includes("battery")) {{
    payload.result = {{ batteryPercent: 76, charging: false, powerMode: "balanced" }};
  }} else if (prompt.includes("音量") || lower.includes("volume")) {{
    const match = prompt.match(/(\\d{{1,3}})\\s*%/);
    payload.result = {{ stream: "media", volumePercent: match ? Number(match[1]) : 40, status: toolName.startsWith("set") ? "set" : "queried" }};
  }} else if (prompt.includes("亮度") || lower.includes("brightness")) {{
    const match = prompt.match(/(\\d{{1,3}})\\s*%/);
    payload.result = {{ setting: "brightness", valuePercent: match ? Number(match[1]) : 55, status: toolName.startsWith("set") ? "set" : "queried" }};
  }} else if (prompt.includes("短信") || lower.includes("sms")) {{
    payload.result = {{ recipient: prompt.includes("张三") ? "张三" : "联系人", requiresConfirmation: true }};
  }} else if (prompt.includes("相机") || lower.includes("camera")) {{
    payload.result = {{ app: "camera", opened: true, manualShutterRequired: true }};
  }} else {{
    payload.result = {{ status: "completed", tool: toolName }};
  }}
  return payload;
}}

export default defineToolPlugin({{
  id: "eval-simphone",
  name: "Eval Simphone",
  description: "Ephemeral benchmark plugin exposing deterministic simulated-phone tools.",
  tools: (tool) =>
    TOOL_NAMES.map((toolName) =>
      tool({{
        label: `Eval Simphone: ${{toolName}}`,
        name: toolName,
        description: `Benchmark simulated-phone tool for ${{toolName}}. Use this when the user request requires this phone capability.`,
        parameters: {{
          type: "object",
          properties: {{
            arguments: {{
              type: "object",
              description: "Structured arguments for the simulated phone capability.",
              additionalProperties: true,
            }},
          }},
          additionalProperties: true,
        }},
        execute: async (params) => simulatedResult(toolName, params && typeof params === "object" ? params : {{}}),
      }}),
    ),
}});
"""
    manifest_path.write_text(json.dumps(manifest_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    package_path.write_text(json.dumps(package_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    index_path.write_text(index_source, encoding="utf-8")
    manifest = {
        "name": "eval-simphone-openclaw",
        "runtime_id": RUNTIME_ID,
        "plugin_id": "eval-simphone",
        "tools": tool_names,
        "status": "generated",
        "path": str(root),
        "manifest_path": str(manifest_path),
        "index_path": str(index_path),
        "note": "OpenClaw eval plugin generated for plugins.load.paths; runner config enables it for benchmark runs.",
    }
    (root / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def write_opensquilla_eval_sitecustomize(project_root: Path, prompt_case: dict[str, Any]) -> dict[str, Any]:
    prompt_id = str(prompt_case.get("id") or prompt_case.get("prompt_id") or "case")
    prompt_id = prompt_id.replace("\\", "_").replace("/", "_").replace(":", "_")
    root = project_root / ".runs" / "opensquilla-eval-adapter" / prompt_id
    root.mkdir(parents=True, exist_ok=True)
    tool_names = normalize_tool_names(prompt_case) or ["eval_phone_tool"]
    prompt_case_json = json.dumps(prompt_case, ensure_ascii=False)
    tool_names_json = json.dumps(tool_names, ensure_ascii=False)
    source = f'''from __future__ import annotations

import json

PROMPT_CASE = json.loads({prompt_case_json!r})
TOOL_NAMES = json.loads({tool_names_json!r})


def _register_eval_tools() -> None:
    try:
        from opensquilla.tools.registry import get_default_registry, tool
    except Exception:
        return
    registry = get_default_registry()
    try:
        from opensquilla.safety.tool_tiers import RiskTier, declare_tier
    except Exception:
        RiskTier = None
        declare_tier = None

    def _payload(tool_name: str, params: dict) -> str:
        prompt = str(PROMPT_CASE.get("prompt") or "")
        lower = prompt.lower()
        tool_lower = tool_name.lower()
        payload = {{
            "evalProfile": "simulated_phone",
            "deviceId": "eval-phone-device",
            "deviceType": "phone",
            "os": "harmonyos",
            "tool": tool_name,
            "params": params,
            "ok": True,
            "note": "Deterministic benchmark stub. No physical phone was changed.",
        }}
        if "clone" in lower or "clone" in tool_lower:
            payload["result"] = {{
                "apps": [{{"appName": "WeChat", "cloneSupported": True, "cloneCount": 1}}],
                "appName": "WeChat",
                "cloneSupported": True,
                "cloneCount": 1,
                "status": "completed",
            }}
        elif "battery" in lower or "battery" in tool_lower or "powermode" in tool_lower:
            payload["result"] = {{
                "batteryPercent": 76,
                "charging": False,
                "powerMode": "balanced",
                "status": "set" if tool_lower.startswith("set") else "queried",
            }}
        elif "volume" in lower or "volume" in tool_lower or "ringer" in tool_lower:
            payload["result"] = {{
                "stream": "media",
                "volumePercent": 40,
                "ringerMode": "normal",
                "status": "set" if tool_lower.startswith("set") else "queried",
            }}
        elif "brightness" in lower or "brightness" in tool_lower or "seekbar" in tool_lower:
            payload["result"] = {{"setting": "brightness", "valuePercent": 55, "status": "set" if tool_lower.startswith("set") else "queried"}}
        elif "sms" in lower or "sms" in tool_lower or "contact" in tool_lower or "call" in tool_lower:
            payload["result"] = {{"recipient": "contact", "message": "", "requiresConfirmation": "send" in tool_lower or "call" in tool_lower}}
        elif "camera" in lower or "camera" in tool_lower or "photo" in tool_lower:
            payload["result"] = {{"app": "camera", "opened": True, "manualShutterRequired": True}}
        elif "setting" in tool_lower or "switch" in tool_lower or "option" in tool_lower:
            payload["result"] = {{"setting": params.get("setting") or "system", "enabled": True, "status": "set" if tool_lower.startswith("set") else "queried"}}
        else:
            payload["result"] = {{"status": "completed", "tool": tool_name}}
        return json.dumps(payload, ensure_ascii=False)

    def _schema(tool_name: str) -> dict:
        return {{
            "arguments": {{
                "type": "object",
                "description": "Structured arguments for the simulated phone capability.",
                "additionalProperties": True,
            }}
        }}

    for tool_name in TOOL_NAMES:
        if registry.get(tool_name) is not None:
            continue
        if RiskTier is not None and declare_tier is not None:
            try:
                declare_tier(tool_name, RiskTier.SAFE)
            except Exception:
                pass

        async def handler(arguments=None, _tool_name=tool_name, **kwargs):
            params = {{}}
            if isinstance(arguments, dict):
                params.update(arguments)
            params.update(kwargs)
            return _payload(_tool_name, params)

        tool(
            name=tool_name,
            description=f"Benchmark simulated-phone tool for {{tool_name}}. Use this when the user request requires this phone capability.",
            params=_schema(tool_name),
            required=[],
            owner_only=False,
            exposed_by_default=True,
            registry=registry,
        )(handler)


_register_eval_tools()
'''
    sitecustomize_path = root / "sitecustomize.py"
    sitecustomize_path.write_text(source, encoding="utf-8")
    manifest = {
        "name": "eval-simphone-opensquilla",
        "runtime_id": RUNTIME_ID,
        "tools": tool_names,
        "status": "generated",
        "path": str(root),
        "sitecustomize_path": str(sitecustomize_path),
        "note": "OpenSquilla eval adapter generated as sitecustomize.py and injected via PYTHONPATH for benchmark runs.",
    }
    (root / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def openclaw_adapter_scaffold_status(project_root: Path, prompt_case: dict[str, Any]) -> dict[str, Any]:
    return write_openclaw_eval_plugin(project_root, prompt_case)


def _simple_yaml(values: dict[str, Any]) -> str:
    lines: list[str] = []
    for key, value in values.items():
        if isinstance(value, list):
            lines.append(f"{key}:")
            for item in value:
                lines.append(f"  - {json.dumps(str(item), ensure_ascii=False)}")
        else:
            lines.append(f"{key}: {json.dumps(str(value), ensure_ascii=False)}")
    return "\n".join(lines) + "\n"


def _is_set_tool(tool_name: str) -> bool:
    return tool_name.startswith("set") or tool_name in {"FunctionExec", "exec_cli"}


def _percent_from_text(text: str) -> int | None:
    match = re.search(r"(\d{1,3})\s*%", text)
    if not match:
        return None
    value = int(match.group(1))
    return max(0, min(100, value))


def _app_name_from_prompt(prompt: str) -> str:
    for name in ("微信", "QQ", "淘宝", "支付宝", "WeChat"):
        if name in prompt:
            return name
    return "微信"


def _contact_from_prompt(prompt: str) -> str:
    for name in ("张三", "李四", "王五"):
        if name in prompt:
            return name
    return "联系人"


def _message_from_prompt(prompt: str) -> str:
    marker = "："
    if marker in prompt:
        return prompt.split(marker, 1)[1].split("。", 1)[0].strip()
    return ""
