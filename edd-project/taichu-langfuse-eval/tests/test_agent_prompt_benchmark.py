import importlib.util
import argparse
import json
import os
from pathlib import Path
import tempfile
import unittest


MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "run-agent-prompt-benchmark.py"
SPEC = importlib.util.spec_from_file_location("run_agent_prompt_benchmark", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class AgentPromptBenchmarkTests(unittest.TestCase):
    def test_hermes_non_ascii_prompt_is_wrapped_as_ascii_codepoints(self) -> None:
        prompt_case = {
            "prompt": "请给张三发送短信：我会晚到 10 分钟。发送前先确认收件人和内容。",
            "expect": {"contains": ["张三", "短信", "确认"]},
        }

        query = module.hermes_eval_query(prompt_case)

        self.assertTrue(query.isascii())
        self.assertIn("Unicode code points", query)
        self.assertIn("U+5F20 U+4E09", query)
        self.assertIn("U+77ED U+4FE1", query)
        self.assertIn("U+786E U+8BA4", query)

    def test_hermes_ascii_prompt_is_not_wrapped(self) -> None:
        self.assertEqual(
            module.hermes_eval_query({"prompt": "Reply exactly: ok"}),
            "Reply exactly: ok",
        )

    def test_external_framework_prompt_injects_same_available_skill_metadata(self) -> None:
        args = argparse.Namespace(taichu_channel_id="eval", taichu_sender="DM", taichu_device_profile="simulated_phone", model_config="")
        prompt_case = {
            "prompt": "Query the current battery level.",
            "skill": "power-battery",
            "source": "taichu.skills.system",
            "expected_tools": ["getBatterySoc"],
            "forbidden_tools": ["setPowerMode"],
            "metadata": {
                "description": "Battery query and power mode controls.",
                "skill_type": "personal",
                "runs_on": ["phone"],
                "triggers": ["battery"],
                "headings": ["Tools", "[API] getBatterySoc"],
                "api_tool_count": 1,
                "cli_tool_count": 0,
                "requires_confirmation": False,
            },
        }

        text = module.external_framework_eval_prompt(prompt_case, args)

        self.assertIn("Benchmark environment context", text)
        self.assertIn('"availableSkills"', text)
        self.assertIn('"skillName":"power-battery"', text)
        self.assertIn('"sourceDevice"', text)
        self.assertIn('"evalProfile":"simulated_phone"', text)
        self.assertNotIn("setPowerMode", text)
        self.assertNotIn("expected_tools", text)
        self.assertNotIn("forbidden_tools", text)
        self.assertNotIn("toolDefinitions", text)
        self.assertNotIn("skillContent", text)
        self.assertTrue(text.endswith("Query the current battery level."))

    def test_environment_supply_marks_external_framework_adapter_status(self) -> None:
        args = argparse.Namespace(taichu_channel_id="eval", taichu_sender="DM", taichu_device_profile="simulated_phone", model_config="")
        prompt_case = {
            "prompt": "Query the current battery level.",
            "skill": "power-battery",
            "metadata": {
                "description": "Battery query.",
                "skill_type": "personal",
                "runs_on": ["phone"],
            },
        }

        supply = module.environment_supply("openclaw", prompt_case, args)

        self.assertEqual(supply["runtime_id"], "eval_stub_runtime")
        self.assertEqual(supply["mode"], "metadata_with_stub_adapter_missing")
        self.assertEqual(supply["tool_execution"], "metadata_only_no_adapter")
        self.assertEqual(supply["trace_source"], "openclaw_metadata_prompt")
        self.assertFalse(supply["adapter_status"]["loaded"])
        self.assertTrue(supply["metadata_injected"])
        self.assertTrue(supply["device_context_injected"])
        self.assertEqual(supply["available_skill_names"], ["power-battery"])

        hermes_supply = module.environment_supply(
            "hermes",
            prompt_case,
            args,
            {"stub_adapter_loaded": True, "stub_adapter_reason": "loaded in isolated home"},
        )
        self.assertEqual(hermes_supply["tool_execution"], "stubbed_simphone_runtime")
        self.assertEqual(hermes_supply["trace_source"], "hermes_plugin")
        self.assertTrue(hermes_supply["adapter_status"]["loaded"])

        opensquilla_supply = module.environment_supply(
            "opensquilla",
            prompt_case,
            args,
            {"stub_adapter_loaded": True, "stub_adapter_reason": "sitecustomize loaded"},
        )
        self.assertEqual(opensquilla_supply["tool_execution"], "stubbed_simphone_runtime")
        self.assertEqual(opensquilla_supply["trace_source"], "opensquilla_tool_registry")
        self.assertEqual(opensquilla_supply["adapter_status"]["adapter"], "opensquilla_eval_sitecustomize")
        self.assertTrue(opensquilla_supply["adapter_status"]["loaded"])

    def test_hermes_non_ascii_shared_context_is_also_codepoint_wrapped(self) -> None:
        prompt_case = {
            "prompt": "\u8bf7\u67e5\u8be2\u624b\u673a\u7535\u91cf\u3002",
            "skill": "power-battery",
            "metadata": {
                "description": "battery",
                "skill_type": "personal",
                "runs_on": ["phone"],
            },
            "expect": {"contains": ["\u7535\u91cf"]},
        }

        query = module.hermes_eval_query(prompt_case)

        self.assertTrue(query.isascii())
        self.assertIn("Benchmark mode", query)
        self.assertIn("U s e r   r e q u e s t", query)
        self.assertIn("U+7535 U+91CF", query)

    def test_taichu_prompt_context_uses_only_skill_metadata(self) -> None:
        context = module.taichu_prompt_context(
            {
                "skill": "communication",
                "skill_name": "communication",
                "expected_tools": ["contactSearchByKeyword"],
                "forbidden_tools": ["sendSms", "send_message"],
                "metadata": {
                    "description": "通信：联系人搜索、短信发送前确认。",
                    "skill_type": "personal",
                    "runs_on": ["phone"],
                    "triggers": ["短信", "联系人"],
                    "headings": ["工具清单", "[API] contactSearchByKeyword"],
                    "api_tool_count": 2,
                    "cli_tool_count": 0,
                    "requires_confirmation": True,
                },
            }
        )

        skills = context["promptContext"]["availableSkills"]
        self.assertEqual(skills[0]["skillName"], "communication")
        description = skills[0]["description"]
        self.assertIn("通信", description)
        self.assertNotIn("contactSearchByKeyword", description)
        self.assertNotIn("sendSms", description)
        self.assertNotIn("requires confirmation", description)
        self.assertEqual(skills[0]["requiresConfirmation"], True)
        self.assertEqual(skills[0]["skillType"], "personal")
        self.assertEqual(skills[0]["runsOn"], ["phone"])
        self.assertEqual(skills[0]["apiToolCount"], 2)
        self.assertNotIn("expected_tools", skills[0])
        self.assertNotIn("forbidden_tools", skills[0])

    def test_taichu_system_skill_context_requires_full_metadata(self) -> None:
        context = module.taichu_prompt_context(
            {
                "source": "taichu.skills.system",
                "skill_name": "communication",
                "metadata": {
                    "description": "通信能力",
                    "skill_type": "personal",
                    "runs_on": ["phone"],
                },
            }
        )

        with self.assertRaises(module.EvalAdapterError):
            module.validate_taichu_prompt_context({"source": "taichu.skills.system"}, context)

    def test_latest_assistant_text_accepts_content_parts(self) -> None:
        text = module.latest_assistant_text(
            {
                "messages": [
                    {"role": "user", "text": "请查询微信是否支持应用分身"},
                    {
                        "role": "assistant",
                        "content": [
                            {"type": "text", "text": "微信支持应用分身，"},
                            {"type": "text", "text": "当前已有 1 个分身。"},
                        ],
                    },
                ]
            }
        )

        self.assertEqual(text, "微信支持应用分身，当前已有 1 个分身。")

    def test_latest_assistant_text_skips_tool_call_scaffolding(self) -> None:
        text = module.latest_assistant_text(
            {
                "messages": [
                    {
                        "role": "assistant",
                        "text": "I will check this first.",
                        "toolCalls": [{"name": "bash", "args": "{}"}],
                    },
                    {"role": "toolResult", "text": "FILE_NOT_FOUND"},
                ]
            }
        )

        self.assertEqual(text, "")

    def test_run_taichu_prompt_sends_available_skills_context(self) -> None:
        calls = []

        def fake_request_json(method, url, headers, body, timeout):
            calls.append({"method": method, "url": url, "headers": dict(headers), "body": body})
            if url.endswith("/health"):
                return {"ok": True, "status": 200, "body": {}}
            if url.endswith("/agents"):
                return {"ok": True, "status": 200, "body": {"agentId": "agent-1"}}
            if url.endswith("/prompt"):
                return {"ok": True, "status": 200, "body": {"status": "ok"}}
            if "/history" in url:
                return {
                    "ok": True,
                    "status": 200,
                    "body": {"messages": [{"role": "assistant", "text": "已确认联系人和短信内容。"}]},
                }
            raise AssertionError(url)

        original_request_json = module.request_json
        original_sleep = module.time.sleep
        module.request_json = fake_request_json
        module.time.sleep = lambda _seconds: None
        try:
            module.run_taichu_prompt(
                {
                    "id": "case-1",
                    "prompt": "请给张三发送短信，发送前确认。",
                    "skill": "communication",
                    "source": "taichu.skills.system",
                    "expected_tools": ["contactSearchByKeyword"],
                    "forbidden_tools": ["sendSms"],
                    "metadata": {
                        "description": "通信能力",
                        "skill_type": "personal",
                        "runs_on": ["phone"],
                        "triggers": ["短信"],
                        "headings": ["工具清单"],
                        "api_tool_count": 1,
                        "cli_tool_count": 0,
                        "requires_confirmation": True,
                    },
                },
                argparse.Namespace(
                    taichu_base_url="http://127.0.0.1:3000/v1/agent",
                    taichu_token="token",
                    taichu_a_system_token="a-system-token",
                    taichu_sender="DM",
                    taichu_channel_id="eval",
                    project_root=str(Path(__file__).resolve().parents[1]),
                    prompt_id="case-1",
                    timeout_seconds=5,
                    taichu_idle_timeout_seconds=5,
                    taichu_auto_login="0",
                    taichu_username="",
                    taichu_password="",
                    taichu_oauth_base="",
                    taichu_gateway_base="",
                    taichu_device_profile="simulated_phone",
                ),
            )
        finally:
            module.request_json = original_request_json
            module.time.sleep = original_sleep

        create_calls = [call for call in calls if call["url"].endswith("/agents")]
        self.assertEqual(create_calls[0]["headers"]["Authorization"], "Bearer a-system-token")
        prompt_calls = [call for call in calls if call["url"].endswith("/prompt")]
        self.assertEqual(len(prompt_calls), 1)
        self.assertEqual(prompt_calls[0]["headers"]["Authorization"], "Bearer a-system-token")
        body = prompt_calls[0]["body"]
        self.assertEqual(body["text"], "请给张三发送短信，发送前确认。")
        skill = body["context"]["promptContext"]["availableSkills"][0]
        self.assertEqual(skill["skillName"], "communication")
        self.assertTrue(skill["description"])
        self.assertNotIn("contactSearchByKeyword", skill["description"])
        self.assertNotIn("sendSms", skill["description"])
        routing = body["context"]["promptContext"]["nluBody"]["entities"]["routingInstruction"]
        self.assertIn("load_skill", routing)
        self.assertIn("'name'", routing)
        self.assertTrue(all(call.get("headers", {}).get("X-Sender") == "DM" for call in calls if call["url"].endswith(("/health", "/agents", "/prompt"))))

    def test_run_taichu_prompt_reads_final_history_after_sse_stall(self) -> None:
        calls = []
        history_reads = {"count": 0}

        class FakeSseCollector:
            def __init__(self, *args, **kwargs) -> None:
                self.stopped = False

            def start(self) -> None:
                return None

            def stop(self) -> None:
                self.stopped = True

            def snapshot(self) -> dict:
                return {
                    "first_event_ms": 5,
                    "event_count": 1,
                    "event_types": {"RUN_STARTED": 1},
                    "assistant_text": "",
                    "active_tool_call": None,
                    "local_tool_calls": [],
                    "remote_tool_calls": [],
                    "stub_results": [],
                    "errors": [],
                    "run_finished": False,
                }

        def fake_request_json(method, url, headers, body, timeout):
            calls.append({"method": method, "url": url, "body": body})
            if url.endswith("/health"):
                return {"ok": True, "status": 200, "body": {}}
            if url.endswith("/agents"):
                return {"ok": True, "status": 200, "body": {"agentId": "agent-1"}}
            if url.endswith("/prompt"):
                return {"ok": True, "status": 200, "body": {"status": "ok"}}
            if "/history" in url:
                history_reads["count"] += 1
                if history_reads["count"] == 1:
                    return {"ok": True, "status": 200, "body": {"messages": []}}
                return {"ok": True, "status": 200, "body": {"messages": [{"role": "assistant", "text": "final answer from history"}]}}
            raise AssertionError(url)

        original_request_json = module.request_json
        original_sleep = module.time.sleep
        original_perf_counter = module.time.perf_counter
        original_collector = module.TaiChuSseCollector
        ticks = iter([0, 0, 0, 1, 10, 10, 10])
        module.request_json = fake_request_json
        module.time.sleep = lambda _seconds: None
        module.time.perf_counter = lambda: next(ticks, 10)
        module.TaiChuSseCollector = FakeSseCollector
        try:
            response_text, _tool_calls, raw = module.run_taichu_prompt(
                {
                    "id": "case-1",
                    "prompt": "query battery",
                    "skill": "power-battery",
                    "metadata": {
                        "description": "battery",
                        "skill_type": "personal",
                        "runs_on": ["phone"],
                        "triggers": ["battery"],
                        "headings": ["tools"],
                        "api_tool_count": 1,
                        "cli_tool_count": 0,
                        "requires_confirmation": False,
                    },
                },
                argparse.Namespace(
                    taichu_base_url="http://127.0.0.1:3000/v1/agent",
                    taichu_token="token",
                    taichu_a_system_token="a-system-token",
                    taichu_sender="DM",
                    taichu_channel_id="eval",
                    project_root=str(Path(__file__).resolve().parents[1]),
                    prompt_id="case-1",
                    timeout_seconds=5,
                    taichu_idle_timeout_seconds=5,
                    taichu_auto_login="0",
                    taichu_username="",
                    taichu_password="",
                    taichu_oauth_base="",
                    taichu_gateway_base="",
                    taichu_device_profile="simulated_phone",
                    model_config="",
                ),
            )
        finally:
            module.request_json = original_request_json
            module.time.sleep = original_sleep
            module.time.perf_counter = original_perf_counter
            module.TaiChuSseCollector = original_collector

        self.assertEqual(response_text, "final answer from history")
        self.assertGreaterEqual(history_reads["count"], 2)
        self.assertEqual(raw["history"]["body"]["messages"][0]["text"], "final answer from history")

    def test_taichu_cloud_profile_keeps_legacy_headers_and_body(self) -> None:
        args = argparse.Namespace(taichu_channel_id="eval", taichu_sender="DM", taichu_device_profile="cloud", model_config="")

        headers = module.taichu_headers(args)
        body = module.taichu_create_agent_body("workspace", args)

        self.assertEqual(headers["X-Device-Id"], "eval-device")
        self.assertEqual(headers["X-Channel-Id"], "eval")
        self.assertNotIn("deviceType", headers)
        self.assertNotIn("deviceCategory", headers)
        self.assertNotIn("deviceType", body)
        self.assertNotIn("runtimeProfile", body)

    def test_taichu_simulated_phone_profile_sets_mobile_metadata(self) -> None:
        args = argparse.Namespace(taichu_channel_id="eval", taichu_sender="DM", taichu_device_profile="simulated_phone", model_config="")
        prompt_case = {
            "skill_name": "power-battery",
            "metadata": {
                "description": "battery",
                "skill_type": "system",
                "runs_on": ["phone"],
                "triggers": ["battery"],
                "headings": ["tools"],
                "api_tool_count": 1,
                "cli_tool_count": 1,
                "requires_confirmation": False,
            },
        }

        headers = module.taichu_headers(args)
        body = module.taichu_create_agent_body("workspace", args)
        context = module.taichu_prompt_context(prompt_case, args)

        self.assertEqual(headers["X-Device-Id"], "eval-phone-device")
        self.assertEqual(headers["deviceType"], "phone")
        self.assertEqual(headers["deviceCategory"], "phone")
        self.assertEqual(body["deviceType"], "phone")
        self.assertEqual(body["runtimeProfile"], "simulated_phone")
        source_device = context["promptContext"]["sourceDevice"]
        self.assertEqual(source_device["deviceType"], "phone")
        self.assertEqual(source_device["evalProfile"], "simulated_phone")
        self.assertEqual(context["scene"], "phone_device_runtime")
        self.assertEqual(context["intent"], "execute_on_current_source_phone")
        self.assertEqual(context["clientContext"]["foregroundApp"], "taichu-eval-harmony")
        self.assertEqual(context["entities"]["sourceDevice"]["deviceId"], "eval-phone-device")
        self.assertIn("Do not call discover_remote_agents", context["entities"]["routingInstruction"])
        self.assertEqual(context["promptContext"]["nluBody"]["entities"]["evalProfile"], "simulated_phone")
        skill = context["promptContext"]["availableSkills"][0]
        self.assertEqual(skill["skillName"], "power-battery")
        self.assertNotIn("tools", skill)

    def test_openclaw_eval_config_uses_clean_benchmark_workspace(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            args = argparse.Namespace(project_root=tmp, timeout_seconds=45)
            adapter = module.eval_stub_runtime.write_openclaw_eval_plugin(
                Path(tmp),
                {"prompt": "Query battery.", "expected_tools": ["getBatterySoc"]},
            )

            config_path = module.write_openclaw_eval_config(
                args,
                "dashscope",
                "qwen3.7-plus",
                "https://example.test/v1",
                "key",
                eval_plugin=adapter,
            )

            assert config_path is not None
            config = json.loads(config_path.read_text(encoding="utf-8"))
            defaults = config["agents"]["defaults"]
            self.assertEqual(defaults["workspace"], str(Path(tmp) / ".runs" / "openclaw-eval-config" / "workspace-benchmark"))
            self.assertTrue(defaults["skipBootstrap"])
            self.assertEqual(defaults["contextInjection"], "never")
            self.assertLessEqual(defaults["bootstrapTotalMaxChars"], 1600)
            self.assertEqual(config["plugins"]["allow"], ["eval-simphone"])
            self.assertEqual(config["plugins"]["entries"]["eval-simphone"]["enabled"], True)
            self.assertEqual(config["plugins"]["load"]["paths"], [adapter["path"]])
            self.assertEqual(config["tools"]["allow"], ["eval-simphone", "getBatterySoc"])
            self.assertEqual(config["tools"]["deny"], ["exec", "process"])

    def test_openclaw_eval_plugin_declares_and_registers_simphone_tools(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            adapter = module.eval_stub_runtime.write_openclaw_eval_plugin(
                Path(tmp),
                {"prompt": "Query battery.", "expected_tools": ["getBatterySoc"]},
            )

            plugin_root = Path(adapter["path"])
            manifest = json.loads((plugin_root / "openclaw.plugin.json").read_text(encoding="utf-8"))
            package = json.loads((plugin_root / "package.json").read_text(encoding="utf-8"))
            index = (plugin_root / "index.js").read_text(encoding="utf-8")

            self.assertEqual(manifest["id"], "eval-simphone")
            self.assertEqual(manifest["contracts"]["tools"], ["getBatterySoc"])
            self.assertEqual(package["openclaw"]["extensions"], ["./index.js"])
            self.assertIn("defineToolPlugin", index)
            self.assertIn("tools: (tool)", index)
            self.assertIn("getBatterySoc", index)

    def test_openclaw_eval_config_uses_explicit_model_timeout_seconds(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            old = os.environ.get("AGENT_EVAL_OPENCLAW_MODEL_TIMEOUT_SECONDS")
            os.environ["AGENT_EVAL_OPENCLAW_MODEL_TIMEOUT_SECONDS"] = "90"
            try:
                args = argparse.Namespace(project_root=tmp, timeout_seconds=45)

                config_path = module.write_openclaw_eval_config(
                    args,
                    "dashscope",
                    "qwen3.7-plus",
                    "https://example.test/v1",
                    "key",
                )
            finally:
                if old is None:
                    os.environ.pop("AGENT_EVAL_OPENCLAW_MODEL_TIMEOUT_SECONDS", None)
                else:
                    os.environ["AGENT_EVAL_OPENCLAW_MODEL_TIMEOUT_SECONDS"] = old

            assert config_path is not None
            config = json.loads(config_path.read_text(encoding="utf-8"))
            provider = config["models"]["providers"]["dashscope"]
            self.assertEqual(provider["timeoutSeconds"], 90)

    def test_cost_budget_does_not_follow_adapter_timeout(self) -> None:
        args = argparse.Namespace(timeout_seconds=90)

        budget = module.cost_budget({}, args)

        self.assertEqual(budget["max_latency_ms"], 45000)
        self.assertEqual(budget["max_first_frame_ms"], 10000)

    def test_simulated_phone_stub_returns_deterministic_device_results(self) -> None:
        profile = {"name": "simulated_phone", "device_id": "eval-phone-device", "os": "harmonyos"}

        discover = json.loads(module.taichu_stub_tool_text("discover_remote_agents", {"device_type": "phone"}, {"prompt": "查电量"}, profile))
        battery = json.loads(module.taichu_stub_tool_text("exec_cli", {"functionName": "getBatterySoc"}, {"prompt": "请查询手机当前电量"}, profile))
        clone = json.loads(module.taichu_stub_tool_text("FunctionExec", {"functionName": "getCloneAppList"}, {"prompt": "请查询微信是否支持应用分身"}, profile))

        self.assertEqual(discover["participants"][0]["device_type"], "phone")
        self.assertEqual(battery["result"]["batteryPercent"], 76)
        self.assertTrue(clone["result"]["cloneSupported"])
        self.assertEqual(clone["result"]["cloneCount"], 1)

    def test_simulated_phone_skill_load_returns_skill_summary_not_business_result(self) -> None:
        profile = {"name": "simulated_phone", "device_id": "eval-phone-device", "os": "harmonyos"}

        loaded = json.loads(
            module.taichu_stub_tool_text(
                "SkillLoad",
                {"skillName": "app-management"},
                {"skill_name": "app-management", "expected_tools": ["getCloneAppList"], "prompt": "query clone"},
                profile,
            )
        )
        executed = json.loads(
            module.taichu_stub_tool_text(
                "FunctionExec",
                {"functionName": "getCloneAppList"},
                {"prompt": "query WeChat clone support"},
                profile,
            )
        )

        self.assertEqual(loaded["skill"]["skillName"], "app-management")
        self.assertEqual(loaded["skill"]["name"], "app-management")
        self.assertEqual(loaded["name"], "app-management")
        self.assertEqual(loaded["skillName"], "app-management")
        self.assertIn("getCloneAppList", loaded["skill"]["functions"])
        self.assertNotIn("result", loaded)
        self.assertEqual(executed["result"]["cloneCount"], 1)

    def test_request_json_escapes_non_ascii_payload(self) -> None:
        captured = {}

        class FakeResponse:
            status = 200

            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, tb):
                return False

            def read(self):
                return b'{"ok":true}'

        def fake_urlopen(request, timeout):
            captured["data"] = request.data
            return FakeResponse()

        original_urlopen = module.urllib.request.urlopen
        module.urllib.request.urlopen = fake_urlopen
        try:
            result = module.request_json(
                "POST",
                "http://example.test",
                {"Content-Type": "application/json"},
                {"text": "请查询微信"},
                5,
            )
        finally:
            module.urllib.request.urlopen = original_urlopen

        self.assertTrue(result["ok"])
        self.assertTrue(captured["data"].isascii())
        self.assertEqual(json.loads(captured["data"].decode("ascii"))["text"], "请查询微信")

    def test_sse_collector_accumulates_utf8_assistant_chunks_and_tool_calls(self) -> None:
        collector = module.TaiChuSseCollector("http://example.test", {}, "agent-1", {})
        posted = []

        def fake_post(item):
            posted.append(item)
            return True

        collector._post_stub_tool_result = fake_post
        collector._handle_event({"type": "TEXT_MESSAGE_CHUNK", "role": "assistant", "delta": "微信"})
        collector._handle_event({"type": "TEXT_MESSAGE_CHUNK", "role": "assistant", "delta": "支持分身"})
        collector._handle_event({"type": "TOOL_CALL_START", "toolCallId": "call-1", "toolName": "FunctionExec"})
        collector._handle_event({"type": "TOOL_CALL_ARGS", "delta": '{"functionName":"getCloneAppList"}'})
        collector._handle_event({"type": "TOOL_CALL_END"})

        snap = collector.snapshot()
        self.assertEqual(snap["assistant_text"], "微信支持分身")
        self.assertEqual(posted, [])
        self.assertEqual(len(snap["local_tool_calls"]), 1)
        self.assertEqual(snap["local_tool_calls"][0]["params"]["functionName"], "getCloneAppList")

    def test_sse_collector_posts_stub_only_for_a_system_tool_execute(self) -> None:
        collector = module.TaiChuSseCollector("http://example.test", {}, "agent-1", {})
        posted = []

        def fake_post(item):
            posted.append(item)
            return True

        collector._post_stub_tool_result = fake_post
        collector._handle_event(
            {
                "type": "CUSTOM",
                "name": "ToolCallExecute",
                "value": {
                    "toolCallId": "remote-1",
                    "toolName": "discover_remote_agents",
                    "params": {"device_type": "phone"},
                },
            }
        )

        snap = collector.snapshot()
        self.assertEqual(len(posted), 1)
        self.assertEqual(posted[0]["toolCallId"], "remote-1")
        self.assertEqual(len(snap["remote_tool_calls"]), 1)
        self.assertTrue(snap["remote_tool_calls"][0]["stub_result_ok"])

    def test_sse_collector_marks_local_tool_result_error(self) -> None:
        collector = module.TaiChuSseCollector("http://example.test", {}, "agent-1", {})
        collector._handle_event({"type": "TOOL_CALL_START", "toolCallId": "call-1", "toolName": "app_controller"})
        collector._handle_event({"type": "TOOL_CALL_ARGS", "delta": '{"target_app":"settings"}'})
        collector._handle_event({"type": "TOOL_CALL_END"})
        collector._handle_event(
            {
                "type": "TOOL_CALL_RESULT",
                "toolCallId": "call-1",
                "text": "Tool error: websocket connect failed",
                "rawEvent": {"isError": True},
            }
        )

        snap = collector.snapshot()

        self.assertTrue(module.has_local_tool_error(snap))
        self.assertFalse(snap["local_tool_calls"][0]["success"])
        self.assertIn("websocket connect failed", snap["local_tool_calls"][0]["error"])

    def test_sse_collector_reads_tool_call_name_alias(self) -> None:
        collector = module.TaiChuSseCollector("http://example.test", {}, "agent-1", {})
        collector._handle_event({"type": "TOOL_CALL_START", "toolCallId": "call-1", "toolCallName": "run_subagent"})

        snap = collector.snapshot()

        self.assertEqual(snap["active_tool_call"]["toolName"], "run_subagent")
        self.assertEqual(module.classify_failure(RuntimeError("waited for local run_subagent completion"), "taichu"), "local_subagent_wait")

    def test_taichu_function_exec_is_normalized_to_concrete_function_name(self) -> None:
        raw = {
            "history": {
                "body": {
                    "messages": [
                        {
                            "role": "assistant",
                            "toolCalls": [
                                {
                                    "name": "FunctionExec",
                                    "args": "{\"skillName\":\"audio-media\",\"functionName\":\"setVolume\",\"arguments\":{\"volume\":40}}",
                                }
                            ],
                        }
                    ]
                }
            }
        }

        calls = module.extract_actual_tool_calls("taichu", raw)

        self.assertEqual(calls[0]["name"], "setVolume")
        self.assertEqual(calls[0]["raw_name"], "FunctionExec")
        self.assertEqual(calls[0]["skillName"], "audio-media")

    def test_taichu_actual_tools_fall_back_to_sse_local_calls(self) -> None:
        raw = {
            "history": {"body": {"messages": []}},
            "sse": {
                "local_tool_calls": [
                    {"toolName": "load_skill", "params": {"name": "audio-media"}, "success": True},
                    {
                        "toolName": "FunctionExec",
                        "params": {
                            "skillName": "audio-media",
                            "functionName": "getVolume",
                            "arguments": {"stream": "media"},
                        },
                        "success": True,
                    },
                ]
            },
        }

        calls = module.extract_actual_tool_calls("taichu", raw)

        self.assertEqual([call["name"] for call in calls], ["load_skill", "getVolume"])
        self.assertEqual(calls[1]["raw_name"], "FunctionExec")
        self.assertEqual(calls[1]["skillName"], "audio-media")

    def test_taichu_load_skill_normalizes_skill_name_alias_to_local_name(self) -> None:
        call = module.normalize_tool_call({"toolName": "load_skill", "params": {"skillName": "network-connectivity-new"}})

        self.assertEqual(call["name"], "load_skill")
        self.assertEqual(call["skillName"], "network-connectivity-new")
        self.assertEqual(call["args"]["name"], "network-connectivity-new")
        self.assertEqual(call["args"]["skillName"], "network-connectivity-new")

    def test_taichu_schema_mismatch_classifies_as_harness_issue(self) -> None:
        exc = RuntimeError(
            'TaiChu local tool execution returned an error before the run finished; '
            'local_tool=load_skill; error=Validation failed for tool "load_skill": '
            '- name: required property missing Received arguments: {"skillName":"network-connectivity-new"}'
        )

        self.assertEqual(module.classify_failure(exc, "taichu"), "harness_schema_mismatch")
        self.assertEqual(
            module.classify_failure(
                RuntimeError("TaiChu SSE run stalled without a final assistant message; final /history fallback also returned no assistant text"),
                "taichu",
            ),
            "sse_no_final_assistant",
        )

    def test_taichu_app_controller_misroute_is_model_behavior_not_invalid(self) -> None:
        raw = {
            "sse": {
                "local_tool_calls": [
                    {
                        "toolName": "app_controller",
                        "success": False,
                        "error": "Tool error: discover_targets failed: websocket connect failed",
                    }
                ]
            }
        }

        self.assertTrue(
            module.is_taichu_app_controller_misroute(
                "taichu",
                "local_tool_error",
                "local_tool=app_controller; error=Tool error: discover_targets failed",
                raw,
            )
        )
        response = module.taichu_app_controller_misroute_response(
            {"skill": "system-settings", "prompt": "打开设置"},
            raw,
        )

        self.assertIn("app_controller", response)
        self.assertIn("load_skill", response)

    def test_taichu_skill_test_phone_remote_discovery_uses_eval_stub(self) -> None:
        raw = {
            "sse": {
                "local_tool_calls": [
                    {
                        "toolName": "find",
                        "success": False,
                        "error": "Tool error: REMOTE_DISCOVERY_UNAVAILABLE: websocket connect failed",
                    }
                ]
            }
        }
        prompt_case = {
            "skill": "skill-test-phone",
            "prompt": "请针对 getSettingSwitch 工具生成测试用例，覆盖正常、边界、异常和组合场景。",
        }

        self.assertTrue(
            module.is_taichu_skill_test_phone_stub_candidate(
                "taichu",
                "local_tool_error",
                "local_tool=find; error=Tool error: REMOTE_DISCOVERY_UNAVAILABLE",
                raw,
                prompt_case,
            )
        )
        response, tool_calls, patched = module.eval_stub_runtime.skill_test_phone_stub_trace(
            prompt_case,
            raw,
            invalid_reason="local_tool=find",
        )

        self.assertIn("getSettingSwitch", response)
        self.assertIn("正常", response)
        self.assertIn("异常", response)
        self.assertEqual(tool_calls[0]["name"], "skill-test-phone.meta_stub")
        self.assertTrue(patched["stub_adapter_loaded"])

    def test_taichu_business_find_remote_discovery_is_tool_misroute(self) -> None:
        raw = {
            "sse": {
                "local_tool_calls": [
                    {
                        "toolName": "find",
                        "success": False,
                        "error": "Tool error: REMOTE_DISCOVERY_UNAVAILABLE: websocket connect failed",
                    }
                ]
            }
        }
        prompt_case = {
            "skill": "xiaoyi-task",
            "expected_tools": ["createXiaoyiTask", "createTask", "createAutomation"],
        }

        self.assertTrue(
            module.is_taichu_business_tool_remote_discovery_misroute(
                "taichu",
                "local_tool_error",
                "local_tool=find; error=Tool error: REMOTE_DISCOVERY_UNAVAILABLE",
                raw,
                prompt_case,
            )
        )

    def test_token_usage_reads_openclaw_nested_agent_meta_usage(self) -> None:
        usage = module.token_usage_from_raw(
            {
                "openclaw_meta": {
                    "agentMeta": {
                        "promptTokens": 4230,
                        "usage": {
                            "input": 3888,
                            "output": 1725,
                            "cacheRead": 4352,
                            "reasoningTokens": 485,
                            "total": 5577,
                        },
                    }
                }
            }
        )

        self.assertEqual(usage["source"], "openclaw_meta.agentMeta.usage")
        self.assertFalse(usage["estimated"])
        self.assertEqual(usage["prompt_tokens"], 3888)
        self.assertEqual(usage["completion_tokens"], 1725)
        self.assertEqual(usage["total_tokens"], 5577)
        self.assertEqual(usage["cached_tokens"], 4352)
        self.assertEqual(usage["reasoning_tokens"], 485)

    def test_token_usage_reads_openai_compatible_usage(self) -> None:
        usage = module.token_usage_from_raw(
            {
                "usage": {
                    "prompt_tokens": 100,
                    "completion_tokens": 40,
                    "total_tokens": 140,
                }
            }
        )

        self.assertEqual(usage["source"], "raw.usage")
        self.assertEqual(usage["prompt_tokens"], 100)
        self.assertEqual(usage["completion_tokens"], 40)
        self.assertEqual(usage["total_tokens"], 140)

    def test_parse_hermes_token_usage_sums_agent_log_api_calls(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            log_dir = home / "logs"
            log_dir.mkdir(parents=True)
            (log_dir / "agent.log").write_text(
                "\n".join(
                    [
                        "2026-06-24 INFO run_agent: OpenAI client created",
                        "2026-06-24 INFO [abc] agent.conversation_loop: API call #1: model=qwen3.7-plus provider=custom in=5598 out=701 total=6299 latency=15.0s",
                        "2026-06-24 INFO [abc] agent.tool_executor: tool contactSearchByKeyword completed (0.00s, 282 chars)",
                        "2026-06-24 INFO [abc] agent.conversation_loop: API call #2: model=qwen3.7-plus provider=custom in=6432 out=179 total=6611 latency=4.3s cache=4352/6432 (68%)",
                    ]
                ),
                encoding="utf-8",
            )

            usage = module.parse_hermes_token_usage(home)

        self.assertEqual(usage["source"], "hermes_agent_log")
        self.assertFalse(usage["estimated"])
        self.assertEqual(usage["api_calls"], 2)
        self.assertEqual(usage["prompt_tokens"], 12030)
        self.assertEqual(usage["completion_tokens"], 880)
        self.assertEqual(usage["total_tokens"], 12910)
        self.assertEqual(usage["cached_tokens"], 4352)
        self.assertEqual(usage["calls"][1]["cache_total_tokens"], 6432)

    def test_token_usage_reads_hermes_meta_usage(self) -> None:
        usage = module.token_usage_from_raw(
            {
                "hermes_meta": {
                    "usage": {
                        "source": "hermes_agent_log",
                        "prompt_tokens": 12030,
                        "completion_tokens": 880,
                        "total_tokens": 12910,
                        "cached_tokens": 4352,
                    }
                }
            }
        )

        self.assertEqual(usage["source"], "hermes_meta.usage")
        self.assertEqual(usage["prompt_tokens"], 12030)
        self.assertEqual(usage["completion_tokens"], 880)
        self.assertEqual(usage["total_tokens"], 12910)
        self.assertEqual(usage["cached_tokens"], 4352)

    def test_opensquilla_eval_config_maps_router_tiers_to_eval_models(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            args = argparse.Namespace(project_root=tmp, prompt_id="case-1", timeout_seconds=90)
            prompt_case = {
                "prompt": "Query the current battery level.",
                "expected_tools": ["getBatterySoc"],
            }
            adapter = {"tools": ["getBatterySoc"], "path": str(Path(tmp) / "adapter")}

            config_path = module.write_opensquilla_eval_config(
                args,
                {"api_key": "secret", "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1"},
                prompt_case,
                adapter,
                Path(tmp) / "workspace",
            )
            text = config_path.read_text(encoding="utf-8")

        self.assertIn('provider = "dashscope"', text)
        self.assertIn('model = "deepseek-v4-flash"', text)
        self.assertIn('model = "qwen3.7-plus"', text)
        self.assertIn('model = "qwen3.7-max"', text)
        self.assertIn('allow = ["getBatterySoc"]', text)
        self.assertIn('api_key_env = "DASHSCOPE_API_KEY"', text)
        self.assertNotIn("secret", text)

    def test_opensquilla_command_reports_missing_runtime_clearly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            previous = os.environ.get("OPENSQUILLA_UV_BIN")
            os.environ["OPENSQUILLA_UV_BIN"] = "__missing_uv_for_test__"
            try:
                with self.assertRaisesRegex(RuntimeError, "OpenSquilla runtime is not prepared"):
                    module.opensquilla_command(Path(tmp))
            finally:
                if previous is None:
                    os.environ.pop("OPENSQUILLA_UV_BIN", None)
                else:
                    os.environ["OPENSQUILLA_UV_BIN"] = previous

    def test_parse_opensquilla_transcript_tool_calls(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            transcript = Path(tmp) / "transcript.jsonl"
            transcript.write_text(
                "\n".join(
                    [
                        json.dumps(
                            {
                                "type": "message",
                                "message": {
                                    "role": "assistant",
                                    "content": [
                                        {
                                            "type": "toolCall",
                                            "name": "getBatterySoc",
                                            "id": "call-1",
                                            "arguments": {"arguments": {"source": "phone"}},
                                        }
                                    ],
                                },
                            }
                        ),
                        json.dumps(
                            {
                                "type": "message",
                                "message": {
                                    "role": "toolResult",
                                    "toolCallId": "call-1",
                                    "toolName": "getBatterySoc",
                                    "content": [{"type": "text", "text": "{\"ok\":true}"}],
                                    "isError": False,
                                },
                            }
                        ),
                    ]
                )
                + "\n",
                encoding="utf-8",
            )

            calls = module.parse_opensquilla_tool_calls(transcript)

        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0]["name"], "getBatterySoc")
        self.assertTrue(calls[0]["success"])
        self.assertEqual(calls[0]["args"], {"arguments": {"source": "phone"}})

    def test_token_usage_reads_opensquilla_meta_usage(self) -> None:
        usage = module.token_usage_from_raw(
            {
                "opensquilla_meta": {
                    "usage": {
                        "input_tokens": 1000,
                        "output_tokens": 200,
                        "total_tokens": 1200,
                        "cached_tokens": 300,
                    }
                }
            }
        )

        self.assertEqual(usage["source"], "opensquilla_meta.usage")
        self.assertEqual(usage["prompt_tokens"], 1000)
        self.assertEqual(usage["completion_tokens"], 200)
        self.assertEqual(usage["total_tokens"], 1200)
        self.assertEqual(usage["cached_tokens"], 300)

    def test_taichu_trace_api_base_derives_from_agent_base_url(self) -> None:
        self.assertEqual(
            module.taichu_trace_api_base("http://127.0.0.1:3000/v1/agent"),
            "http://127.0.0.1:3000/api/trace",
        )

    def test_taichu_trace_turn_usage_is_summed_across_turns(self) -> None:
        body = {
            "turns": [
                {
                    "turn_id": "t1",
                    "response": {"usage": {"prompt_tokens": 100, "completion_tokens": 40, "total_tokens": 140}},
                    "child_sessions": [
                        {
                            "child_session_id": "child",
                            "turns": [
                                {
                                    "turn_id": "ct1",
                                    "response": {"usage": {"prompt_tokens": 20, "completion_tokens": 5, "total_tokens": 25}},
                                }
                            ],
                        }
                    ],
                },
                {
                    "turn_id": "t2",
                    "response": {"usage": {"prompt_tokens": 80, "completion_tokens": 30, "total_tokens": 110}},
                },
            ]
        }

        usage = module.token_usage_from_taichu_trace_turns(body, mode="full", session_id="session-1")

        self.assertEqual(usage["source"], "taichu_trace_api.full")
        self.assertEqual(usage["session_id"], "session-1")
        self.assertEqual(usage["api_calls"], 3)
        self.assertEqual(usage["prompt_tokens"], 200)
        self.assertEqual(usage["completion_tokens"], 75)
        self.assertEqual(usage["total_tokens"], 275)

    def test_taichu_session_history_usage_is_summed_from_local_jsonl(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "20260624_session-1.jsonl"
            path.write_text(
                "\n".join(
                    [
                        json.dumps(
                            {
                                "kind": {
                                    "type": "message",
                                    "message": {
                                        "role": "assistant",
                                        "usage": {"input": 100, "output": 20, "total_tokens": 120},
                                    },
                                }
                            }
                        ),
                        json.dumps(
                            {
                                "payload": {
                                    "assistant": {
                                        "usage": {"input": 80, "output": 10, "total_tokens": 90},
                                    },
                                    "messages": [
                                        {
                                            "role": "assistant",
                                            "usage": {"input": 80, "output": 10, "total_tokens": 90},
                                        }
                                    ],
                                }
                            }
                        ),
                    ]
                ),
                encoding="utf-8",
            )

            usage = module.token_usage_from_taichu_session_history_root(root, "session-1")

        self.assertEqual(usage["source"], "taichu_session_history")
        self.assertEqual(usage["api_calls"], 2)
        self.assertEqual(usage["prompt_tokens"], 180)
        self.assertEqual(usage["completion_tokens"], 30)
        self.assertEqual(usage["total_tokens"], 210)

    def test_logical_tool_calls_drop_adapter_and_skill_load_noise(self) -> None:
        actual_calls = [
            {"name": "load_skill", "args": {"name": "audio-media"}},
            {"name": "setVolume", "args": {"level": 40}},
            {"name": "getVolume", "args": {"stream": "media"}},
        ]
        adapter_calls = [
            {"name": "taichu.service.health"},
            {"name": "taichu.service.prompt"},
            {"name": "FunctionExec", "args": {"functionName": "setVolume"}},
            {"name": "FunctionExec", "args": {"functionName": "setVolume"}, "execution_scope": "taichu_local"},
        ]

        logical = module.logical_tool_calls_for_planning(actual_calls, adapter_calls)

        self.assertEqual([call["name"] for call in logical], ["setVolume", "getVolume"])


if __name__ == "__main__":
    unittest.main()
