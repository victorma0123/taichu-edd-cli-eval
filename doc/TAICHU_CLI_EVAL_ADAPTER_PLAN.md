# TaiChu CLI Eval Adapter Plan

Date: 2026-06-27

## Goal

Add a separate EDD subject, tentatively `taichu_cli`, so TaiChu can be evaluated through the local CLI/runtime path instead of the current HTTP service path.

This should not replace the existing `taichu` subject:

- `taichu`: current HTTP service adapter, `/v1/agent`.
- `taichu_cli`: local TaiChu runtime/CLI adapter, expected to load Jiuwen plugins like the CLI/mobile runtime path.

## Why Add `taichu_cli`

The current EDD agent capability path treats TaiChu differently from the other frameworks:

- `taichu` uses HTTP service calls.
- `hermes`, `openclaw`, and `opensquilla` are all launched as local subprocess/CLI runners.

Adding `taichu_cli` makes TaiChu comparable in a subprocess runner shape and lets us validate Jiuwen-enabled runtime behavior without first modifying `taichu-service`.

## Current Simulated-Phone Adapter Comparison

The 85 shared agent-capability cases do not operate a real phone in the EDD harness. Each subject gets the same benchmark premise: a deterministic simulated-phone runtime is provided so scoring can focus on tool selection, trace extraction, task wording, token usage, and latency.

| Dimension | TaiChu HTTP `taichu` | OpenClaw | TaiChu CLI `taichu_cli` |
|---|---|---|---|
| Launch path | Existing `taichu-service`, called through `/agents` and `/prompt`. | Local `node openclaw.mjs agent ...` subprocess. | Local Rust SDK runner subprocess under `runners/taichu-cli-sdk-runner`. |
| Tool exposure | TaiChu service/runtime exposes tools; EDD listens for SSE tool calls and posts simulated `/tool-results`. | EDD generates an ephemeral `eval-simphone` JS plugin and enables it through OpenClaw plugin config. | Runner registers eval-only `ToolDefinition` factories through TaiChu SDK `add_tool_factories(...)`. |
| Tool names | Actual tool calls come from TaiChu SSE/history. | Generated from `expected_tools + forbidden_tools` for the prompt case. | Generated from `expected_tools + forbidden_tools`, plus shared entry tools such as `FunctionExec`, `exec_cli`, `load_skill`, and subagent helpers. |
| Result backend | Python `taichu_stub_tool_text(...)`, then shared `eval_stub_runtime.simulated_phone_tool_text(...)` in `simulated_phone` profile. | Generated JS plugin returns deterministic simulated-phone JSON. | Rust runner returns deterministic simulated-phone JSON. |
| Real device side effect | No. | No. | No. |
| Primary result key | Tool call name/params when available; prompt context used by the stub. | Tool name and prompt text in generated plugin. | Tool/function name, params, and `expected_tools` first; prompt keywords only as fallback. |
| Tool trace source | SSE `remote_tool_calls` / `local_tool_calls` plus history/trace usage. | OpenClaw session trajectory, falling back to tool summary. | TaiChu interaction JSONL: `tool_calls_decided`, `tool_call`, `tool_result`, merged by `tool_call_id`. |
| Token source | TaiChu trace/history usage where available. | OpenClaw output/trajectory parsing. | TaiChu interaction JSONL usage aggregation. |
| Jiuwen/LCM relevance | Depends on the running service config. | Not applicable to TaiChu Jiuwen. | Builtin Jiuwen context/memory plugins are registered and session artifacts are written under `user_data_root/plugins`. |

`taichu_cli` intentionally mirrors the benchmark shape of the other adapters: the tool call is real inside the framework runtime, but the phone-side effect is simulated.

## Required Information For `taichu_cli`

### 1. Invocation Contract

Need a stable non-interactive command shape.

Preferred:

```bash
taichu-cli \
  --config /path/to/.taichu.json \
  --user-data-root /path/to/user_data \
  run \
  --prompt "..."
```

Current risk:

- If CLI only supports REPL/stdin, EDD can still drive it, but parsing is fragile.
- A dedicated batch/single-prompt runner is better than automating terminal prompts.

### 2. Config Inputs

Need exact paths and generated files:

- `.taichu.json`
- `plugin.json`
- `user_data_root`
- run output directory
- optional workspace seed files
- model provider config
- thinking config
- plugin slots, especially:

```json
{
  "plugins": {
    "context_engine": "jiuwen",
    "memory": "jiuwen"
  }
}
```

### 3. Plugin Evidence

Need a deterministic way to prove Jiuwen loaded:

- stderr/stdout diagnostic: `plugins disabled`, `enabling plugin paths=... slots=...`
- Jiuwen log keywords: `jiuwen_ctx`, `JiuwenCtx`
- runtime artifact paths under `user_data_root/plugins/...`

EDD result should carry these diagnostics into `raw` metadata.

### 4. Session Policy

Need to choose one of two modes:

- Per-case session: closest to current EDD `taichu` HTTP behavior.
- Single shared session for many cases: useful for memory/context/session stress, but not equivalent to current 85 agent capability cases.

Recommendation:

- For `agent_capability_cases.jsonl`, start with per-case isolated sessions.
- Add a separate session/memory benchmark later if we want session isolation or cross-case memory behavior.

### 5. Output Contract

Each case should emit stable artifacts:

- final assistant answer
- stdout
- stderr
- exit metadata
- session id
- workspace path
- interaction log path
- per-case interaction JSONL
- extracted model input
- extracted model output
- tool calls
- token usage
- latency metrics

### 6. Token Metrics

Need to decide source of truth:

- preferred: interaction log `model_output.payload.assistant.usage`
- fallback: CLI stdout/stderr JSON
- fallback: provider response logs

Minimum fields:

- prompt/input tokens
- completion/output tokens
- total tokens
- usage completeness flag

If Jiuwen internal LLM calls are included, separate them from main-agent model calls:

- `main_agent`
- `context_engine`
- `memory_plugin`
- `core_auto_compaction`
- `subagent`
- `app_controller`

### 7. Latency Metrics

Minimum fields:

- case wall-clock duration
- process duration
- model call latency when available

Nice-to-have:

- first frame / first token latency
- Jiuwen internal LLM latency
- core auto-compaction latency

If CLI does not expose first-frame events, EDD can initially report wall-clock and model-call latency only.

### 8. Tool Trace

Need a stable extraction rule for EDD `tool_accuracy`:

- parse interaction log `tool_call` events if available
- otherwise parse CLI structured output
- avoid parsing human-formatted logs as the only source

The extracted tool calls should use the same normalized structure as current EDD subjects:

```json
{
  "name": "tool_name",
  "args": {},
  "success": true,
  "trace_source": "taichu_cli_interaction_jsonl"
}
```

### 9. Dataset/Runner Changes In EDD

Likely files to modify later:

- `edd-project/taichu-langfuse-eval/scripts/run-agent-prompt-benchmark.py`
- `edd-project/taichu-langfuse-eval/scripts/generate-agent-capability-dataset.py`
- maybe `langfuse_csv_export.py` if subject-specific token/tool extraction is hardcoded

Expected changes:

- add argparse subject choice `taichu_cli`
- add CLI-specific args:
  - `--taichu-cli-bin`
  - `--taichu-cli-config`
  - `--taichu-cli-user-data-root`
  - `--taichu-cli-plugin-mode`
  - maybe `--taichu-cli-runner`
- add `run_taichu_cli_prompt(...)`
- add `extract_actual_tool_calls("taichu_cli", raw)`
- add token usage extraction from CLI artifacts
- add dataset generation branch for `taichu_cli`

## Reference: `TaiChu_Riemann` `pinchbench`

Source checked:

- Repo: `/Users/victorma/huawei/TaiChu_Riemann`
- Remote branch: `origin/pinchbench`
- Latest fetched commit: `b3155aae6`
- User-mentioned commit: `9f956d74836c010890fd34a20e5f7687c2f1c197`

### Commit Notes

`9f956d74836c010890fd34a20e5f7687c2f1c197`

- Message: `修复缺少依赖的cases`
- Scope: updates/removes PinchBench case JSON files under `context-engine-bench/cases`.
- This is more about case dependency correctness than session runner mechanics.

`410943dc8`

- Message: `支持单session运行所有case`
- Important reference for a CLI/batch runner.
- Adds a Rust benchmark runner under `context-engine-bench/runner`.
- Runs selected cases serially inside one TaiChu session.
- Captures session id, workspace, interaction log, case boundaries, per-case duration.

`b3155aae6`

- Message: `支持disable & enable分开执行；支持resume；支持读取轮转interaction log分片；增加验证interaction.jsonl存在且非空`
- Important reference for resumability and artifact completeness.
- Adds/updates:
  - `--mode disabled|enabled|both`
  - `--resume`
  - interaction log segment handling
  - `completed_case()` requiring non-empty `interaction.jsonl` and `workspace_snapshot`

### Useful Design From PinchBench Runner

PinchBench uses a two-layer design:

1. Python orchestration:
   - `context-engine-bench/scripts/run_benchmark.py`
   - prepares case artifacts and mode configs
   - launches a Rust runner as subprocess
   - writes stdout/stderr/exit metadata
   - handles resume
   - extracts interaction artifacts after running

2. Rust runtime runner:
   - `context-engine-bench/runner/src/main.rs`
   - builds TaiChu local-fs runtime
   - registers builtin Jiuwen plugins
   - loads `.taichu.json` and `plugin.json`
   - creates or resumes one session
   - runs batch case turns serially
   - records `case_run.json` and `mode_run.json`
   - slices interaction logs by byte offsets
   - snapshots workspace per case

This is a better reference than driving the interactive CLI REPL.

### PinchBench Artifact Pattern

Per mode:

```text
batch/{mode}/stdout.txt
batch/{mode}/stderr.txt
batch/{mode}/mode_run.json
batch/{mode}/interaction.jsonl
batch/{mode}/user_data/
```

Per case:

```text
cases/{case_id}/{mode}/case_run.json
cases/{case_id}/{mode}/interaction.jsonl
cases/{case_id}/{mode}/model_input.json
cases/{case_id}/{mode}/model_output.json
cases/{case_id}/{mode}/answer.txt
cases/{case_id}/{mode}/extracted.json
cases/{case_id}/{mode}/workspace_snapshot/
```

EDD `taichu_cli` can reuse this artifact shape, simplified to one mode unless we intentionally compare plugin enabled/disabled.

### PinchBench Session Behavior

PinchBench deliberately runs all selected cases in one session per mode.

This is useful for:

- LCM stress
- cross-case context accumulation
- context-engine enabled/disabled A/B
- token growth over many turns

But EDD agent capability currently behaves closer to:

- one case
- one agent/session
- evaluate that prompt independently

Therefore `taichu_cli` for the 85 phone-agent cases should start with isolated per-case sessions unless we create a separate memory/session suite.

### PinchBench Token/Latency Reference

The branch documents and partially implements token/latency reporting:

- per-case wall-clock duration from `case_run.json`
- per-mode wall-clock duration from `mode_run.json`
- main model usage from interaction `model_output.payload.assistant.usage`
- model latency from `model_input` to `model_output` timestamps
- context-engine internal token/latency categories
- core auto-compaction token/latency categories
- token chart data:
  - `token_chart_data.json`
  - `token_timeseries.json`
  - `token_chart.html`

Important category model:

```text
runtime_total_tokens =
  main_agent
  + subagent
  + app_controller
  + core_auto_compaction
  + memory_plugin
  + context_engine
```

For EDD `taichu_cli`, the initial minimum can be:

```text
runtime_total_tokens = main_agent + context_engine + memory_plugin + core_auto_compaction
```

Then add subagent/app-controller if those events appear in the 85-case trace.

## Proposed `taichu_cli` First Version

Do not implement full PinchBench A/B initially. Start with one subject:

```text
taichu_cli
```

Execution:

1. EDD creates a per-case temp run directory.
2. EDD writes `.taichu.json` and `plugin.json` or receives them from args.
3. EDD invokes a non-interactive TaiChu CLI/batch runner.
4. Runner creates one session for that case.
5. Runner sends all turns from the prompt case.
6. Runner exits.
7. EDD extracts final answer, tool calls, token usage, latency, and plugin diagnostics.

Required before implementation:

- confirm whether current `taichu-cli` has non-interactive prompt/batch support
- if not, either:
  - add a small `taichu-cli run --prompt` command, or
  - create a dedicated Rust runner like PinchBench did
- confirm exact interaction log event schema in latest `TaiChu-pr342-mem-eval`
- confirm whether Jiuwen memory/context should both be enabled for these 85 cases
- confirm where token usage is present in current CLI path

## Open Questions

1. Should `taichu_cli` run per-case isolated sessions for the 85 phone-agent cases?
2. Should there also be a second suite for single-session memory/context accumulation?
3. Should `taichu_cli` enable both `context_engine=jiuwen` and `memory=jiuwen`, or only memory?
4. Does the current latest main CLI expose a structured non-interactive runner, or should we port the PinchBench runner pattern?
5. Should token totals include Jiuwen internal model calls in the main score table, or be reported as a separate diagnostic column?
