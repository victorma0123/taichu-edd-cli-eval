# TaiChu Auto EDD

This project is the EDD orchestrator for `D:\code\frames\TaiChu`.

It does not replace Langfuse, Promptfoo, RAGAS, or TaiChu native tests. It coordinates them into an auditable loop:

1. collect current evaluation evidence
2. diagnose weak TaiChu areas
3. create a patch workspace/worktree
4. run baseline and candidate gates
5. produce commit and PR evidence

Current MVP commands:

```powershell
cd D:\code\edd-project\taichu-auto-edd
$env:PYTHONPATH = "src"
python -m taichu_auto_edd.cli preflight --output runs\preflight.json
python -m taichu_auto_edd.cli ensure-taichu-service `
  --run-dir runs\edd-phone-skill-policy-20260622 `
  --output runs\edd-phone-skill-policy-20260622\taichu-service-ready.json `
  --start-script runs\edd-phone-skill-policy-20260622\start-taichu-service-win.ps1 `
  --build-script runs\edd-phone-skill-policy-20260622\build-taichu-service-win.ps1 `
  --config-dir runs\edd-phone-skill-policy-20260622\service-config-win `
  --taichu-device-profile simulated_phone
python -m taichu_auto_edd.cli diagnose-langfuse `
  --results D:\code\test_result\agent-capability-zh-only-20260617-212622\outputs\eval-results.jsonl `
  --output runs\diagnosis
python -m taichu_auto_edd.cli deepeval-smoke --output runs\deepeval-smoke.json
```

Rules:

- Never modify `D:\code\frames\TaiChu` directly for scoring.
- Use a dedicated worktree under `D:\code\edd-project\taichu-auto-edd\worktrees\<run-id>\TaiChu`.
- Do not auto-merge. PR creation is allowed only after gates pass and the user explicitly wants that step.
- Treat local JSONL evaluation results as the source of truth; Langfuse upload failure must not erase local evidence.

TaiChu live scoring preflight:

- Default rule: evaluate TaiChu as a black-box service. Do not modify `D:\code\frames\TaiChu` for scoring.
- If a code change is needed, use a dedicated git worktree under `D:\code\edd-project\taichu-auto-edd\worktrees\<run-id>\TaiChu`; keep the original repo untouched.
- Always run `ensure-taichu-service` before Langfuse live scoring. It separates failures into service start, health, auth, create-agent, and optional prompt-smoke stages.
- The standard gate checks the Windows `taichu-service.exe` binary before start. If the build artifact is gone, it runs the run-local build script when configured; otherwise readiness fails as `build_artifact_missing` instead of a generic timeout.
- `service_ready=true` means the local service is up, health passed, a short-lived JWT was minted from the run config, and `POST /agents` returned an agent id.
- TaiChu scoring requires `auth.a_system_token` in the local run `secret.yaml`. The standard wrapper creates an eval-only token in the run config when it is missing, restarts the local service, and passes it as `TAICHU_A_SYSTEM_TOKEN` for `/tool-results` only.
- TaiChu prompt cases must inject metadata-only `promptContext.availableSkills`. Full skill content, tool definitions, and expected/forbidden scoring answers are blocked by the benchmark gate before `/prompt`; this is required for every TaiChu scoring run.
- Daily tri-framework benchmark uses `taichu-service` with `-TaiChuDeviceProfile simulated_phone` when phone OS capabilities are needed. This must supply phone-like HTTP metadata, a rendered NLU/recalled-context source-device hint, and synchronized runtime system skills from `D:\code\frames\TaiChu\skills\system`, plus deterministic local OS/tool stubs, while keeping TaiChu, Hermes, and openclaw comparable.
- The readiness gate must verify/synchronize `run_dir\workspaces\eval-user\agent_instances\sys_celia_main\meta_data\skills` before prompt smoke. Missing system skills make TaiChu fall back to `app_controller`, which requires a real phone relay and is not a valid daily simulated-phone result.
- Real HarmonyOS end-to-end validation uses `taichu-ffi-v2` on an attached phone and must be reported separately from daily benchmark scores.
- Optional `--prompt-smoke` runs one real prompt after service readiness. A prompt timeout is a TaiChu runtime/model/tool-loop issue, not a service-unavailable issue.

Standard live scoring entry:

```powershell
cd D:\code\edd-project\taichu-auto-edd
.\scripts\run-langfuse-live-with-taichu-service.ps1 `
  -Subject taichu `
  -TaiChuDeviceProfile simulated_phone
```

This wrapper runs the readiness gate first, signs the eval JWT in memory, disables web auto-login, and then calls the Langfuse scoring pipeline. Use `-SkipScore` to only verify the TaiChu service gate.

Standard tri-framework benchmark entry:

```powershell
cd D:\code\edd-project\taichu-auto-edd
.\scripts\run-tri-framework-agent-capability.ps1 `
  -TaiChuDeviceProfile simulated_phone
```

The tri-framework wrapper writes per-subject artifacts under `D:\code\test_result\<run-id>\subjects\...` and the merged report under `D:\code\test_result\<run-id>\merged\langfuse-scores.report.html`.

Report post-audit gate:

- After every merged report, audit the report itself before using it for TaiChu diagnosis.
- The report must show `total / valid / invalid` samples, invalid rate, and the denominator used by each capability average.
- If invalid samples are excluded from averages, the HTML and audit notes must say so explicitly. A score such as OpenClaw `end_to_end_success=100%` must be shown as valid-sample-only, e.g. `13/13 valid samples`, not implied as `85/85`.
- If `invalid_rate > 20%` for any subject, mark it as `runner/harness risk` and avoid treating capability averages as full-run capability conclusions.
- Fix obvious evaluation-framework problems first, then regenerate a `mode=audit` report from the same `eval-results.jsonl`; include `source_run`, `source_results`, and a note in the manifest.
- Do not use LLM judge fallback text as final root cause. When LLM judge is unavailable, label the diagnosis as rule fallback and repair the judge path before making hard conclusions.

Standard result directory naming:

- Default run ids use `yyyyMMdd-HHmmss__scope__suite__profile__model__mode`.
- Examples:
  - `20260623-183000__tri__agent-capability__simphone__qwen37__full`
  - `20260623-183500__tri__agent-capability__simphone__qwen37__audit`
  - `20260623-184000__taichu__agent-capability__simphone__qwen37__live`
- Use `-RunId` only when reproducing or regenerating a named run. New benchmark output should not use ad hoc names such as `rulefix`, `final`, or `new-layout`.
- Every merged manifest should include `run_id_schema_version`, `scope`, `suite`, `profile`, `model`, `mode`, and `generated_at` so old and regenerated reports are distinguishable without opening the HTML.
