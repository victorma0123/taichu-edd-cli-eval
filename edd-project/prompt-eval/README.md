# prompt-eval

Prompt evaluation project based on Promptfoo, configured for Alibaba Cloud Model Studio / DashScope through the OpenAI-compatible API.

## Quick Start

1. Enter the project:

```powershell
cd D:\code\prompt-eval
```

2. Install dependencies:

```bash
npm install
```

3. Set your API key:

```powershell
$env:DASHSCOPE_API_KEY="sk-..."
```

Or create a local `.env` from `.env.example`.

4. Run evaluations:

```bash
npm run eval
```

5. Generate timestamped report files:

```powershell
npm run eval:report
```

Reports are written to `reports/` as JSON, HTML, and TXT files.

6. View results:

```bash
npm run view
```

## Files

- `promptfooconfig.yaml`: Promptfoo eval config.
- `prompts/assistant.txt`: Prompt template under test.
- `scripts/run-eval.ps1`: One-command evaluation report generator.
- `tests/`: Reserved for larger test sets when the suite grows.
- `.env.example`: Environment variable template.

## Provider Config

The config maps your Alibaba Bailian / DashScope OpenAI-compatible provider to Promptfoo:

- Provider label: `ali-bailian-openai`
- Model: `qwen3.5-plus`
- Base URL: `https://dashscope.aliyuncs.com/compatible-mode/v1`
- API key env var: `DASHSCOPE_API_KEY`

Do not put the real API key in `promptfooconfig.yaml`. Set `DASHSCOPE_API_KEY` in your shell or local `.env` instead.

## Common Commands

```powershell
npm run promptfoo:version
npm run eval
npm run eval:report
npm run view
```

All npm scripts set `PROMPTFOO_CONFIG_DIR=.promptfoo`, so Promptfoo keeps local state inside this project instead of writing to your global user config directory.

To pass the key for one run without setting a persistent environment variable:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/run-eval.ps1 -ApiKey "sk-..."
```
