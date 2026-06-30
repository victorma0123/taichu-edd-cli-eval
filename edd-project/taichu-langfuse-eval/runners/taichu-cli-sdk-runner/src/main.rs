use std::collections::HashMap;
use std::fs;
use std::future::Future;
use std::io::Write;
use std::path::{Path, PathBuf};
use std::pin::Pin;
use std::sync::{Arc, RwLock};
use std::time::Instant;

use anyhow::{Context, Result};
use clap::Parser;
use serde::{Deserialize, Serialize};
use taichu_core_sdk::spi::BuiltinPlugin;
use taichu_core_sdk::{
    AccessContext, AgentToolResult, AgentToolUpdateCallback, AuthInfo, LocalFsRuntimeConfig,
    ModelPolicy, PromptInput, Runtime, RuntimeOptions, SessionError, SessionEvent, SessionOptions,
    TextContent, ThinkingConfig, ToolBuildContext, ToolDefinition, ToolDomains,
    ToolExecutionContext, ToolFactory, ToolResultContentBlock,
};
use tokio_util::sync::CancellationToken;

#[derive(Debug, Parser)]
struct Args {
    #[arg(long)]
    config: PathBuf,
    #[arg(long)]
    user_data_root: PathBuf,
    #[arg(long)]
    plan: PathBuf,
    #[arg(long)]
    out_dir: PathBuf,
    #[arg(long, default_value = "memory-eval-cli")]
    channel_id: String,
    #[arg(long, default_value = "local-bench")]
    device_id: String,
    #[arg(long, default_value = "phone")]
    bench_mode: String,
}

#[derive(Debug, Clone, Deserialize)]
struct CliFileConfig {
    #[serde(default, alias = "llm_providers")]
    providers: Vec<ProviderEntry>,
    #[serde(default)]
    default_model: Option<String>,
    #[serde(default)]
    default_provider: Option<String>,
    #[serde(default, alias = "thinking")]
    default_thinking: Option<String>,
    #[serde(default)]
    plugins: HashMap<String, String>,
}

#[derive(Debug, Clone, Deserialize)]
struct ProviderEntry {
    name: String,
    #[serde(default)]
    api_key: Option<String>,
    #[serde(default)]
    models: Option<ModelsConfig>,
    base_url: String,
}

#[derive(Debug, Clone, Deserialize)]
#[serde(untagged)]
enum ModelsConfig {
    CommaSeparated(String),
    Array(Vec<ModelEntry>),
}

#[derive(Debug, Clone, Deserialize)]
#[serde(untagged)]
enum ModelEntry {
    IdOnly(String),
    WithModality {
        id: String,
        #[serde(default)]
        supports_images: bool,
    },
}

#[derive(Debug, Deserialize)]
struct EvalPlan {
    sessions: Vec<PlanSession>,
}

#[derive(Debug, Deserialize)]
struct PlanSession {
    label: String,
    #[serde(default)]
    title: Option<String>,
    turns: Vec<PlanTurn>,
}

#[derive(Debug, Deserialize)]
struct PlanTurn {
    kind: String,
    content: String,
    #[serde(default)]
    eval_tools: Vec<String>,
    #[serde(default)]
    prompt_case: serde_json::Value,
    #[serde(default)]
    episode_index: Option<i64>,
    #[serde(default)]
    source_session: Option<String>,
    #[serde(default)]
    qa_index: Option<i64>,
}

#[derive(Debug, Serialize)]
struct RunnerOutput {
    sessions: Vec<SessionOutput>,
}

#[derive(Debug, Serialize)]
struct SessionOutput {
    label: String,
    session_id: String,
    workspace: String,
    interaction_log: Option<String>,
    copied_interaction_log: Option<String>,
    duration_ms: u128,
    turns: Vec<TurnOutput>,
}

#[derive(Debug, Serialize)]
struct TurnOutput {
    kind: String,
    episode_index: Option<i64>,
    source_session: Option<String>,
    qa_index: Option<i64>,
    query: String,
    answer: String,
    run_finished: bool,
    #[serde(skip_serializing_if = "Option::is_none")]
    error: Option<String>,
    duration_ms: u128,
}

struct PromptRunOutput {
    answer: String,
    run_finished: bool,
    error: Option<String>,
}

#[tokio::main]
async fn main() -> Result<()> {
    service_routing::init_tls();
    init_logging();
    let args = Args::parse();
    fs::create_dir_all(&args.user_data_root)?;
    fs::create_dir_all(&args.out_dir)?;

    let config = load_config(&args.config)?;
    let plan = load_plan(&args.plan)?;
    let prompt_cases = Arc::new(RwLock::new(HashMap::new()));
    let runtime = build_runtime(&args, &config, &plan, prompt_cases.clone())?;
    let auth = default_login_auth_info();
    runtime.login(auth.clone());
    match runtime.builtin_tool_names() {
        Ok(names) => eprintln!("taichu-cli-sdk-eval registered tools: {}", names.join(",")),
        Err(error) => eprintln!("taichu-cli-sdk-eval registered tools unavailable: {error}"),
    }
    let manager = runtime.session_manager()?;
    let access = AccessContext {
        principal_user_id: auth.user_id.clone(),
        channel_id: args.channel_id.clone(),
        device_id: args.device_id.clone(),
    };

    let mut output = RunnerOutput { sessions: vec![] };
    for session_plan in plan.sessions {
        let session_started = Instant::now();
        let handle = manager
            .create_session(
                access.clone(),
                SessionOptions {
                    title: session_plan
                        .title
                        .clone()
                        .or(Some(session_plan.label.clone())),
                    model_policy: Some(required_model_policy(&config)?),
                    thinking: thinking_config(&config)?,
                    ..SessionOptions::default()
                },
            )
            .await?;
        let mut session_output = SessionOutput {
            label: session_plan.label,
            session_id: handle.session_id().to_string(),
            workspace: handle.session_workspace_path().display().to_string(),
            interaction_log: handle
                .interaction_log_path()
                .map(|path| path.display().to_string()),
            copied_interaction_log: None,
            duration_ms: 0,
            turns: vec![],
        };
        println!(
            "session {} {}",
            session_output.label, session_output.session_id
        );
        for turn in session_plan.turns {
            println!(
                "turn {} {:?}",
                turn.kind,
                turn.qa_index.or(turn.episode_index)
            );
            let turn_started = Instant::now();
            if let Ok(mut cases) = prompt_cases.write() {
                cases.insert(handle.session_id().to_string(), turn.prompt_case.clone());
            }
            let prompt_output = run_prompt(&handle, turn.content.clone()).await;
            let run_finished = prompt_output.run_finished;
            session_output.turns.push(TurnOutput {
                kind: turn.kind,
                episode_index: turn.episode_index,
                source_session: turn.source_session,
                qa_index: turn.qa_index,
                query: turn.content,
                answer: prompt_output.answer,
                run_finished,
                error: prompt_output.error,
                duration_ms: turn_started.elapsed().as_millis(),
            });
            if !run_finished {
                eprintln!(
                    "taichu-cli-sdk-eval warning: turn did not finish; label={} session_id={}",
                    session_output.label, session_output.session_id
                );
                break;
            }
        }
        if let Some(path) = handle.interaction_log_path() {
            let target = args
                .out_dir
                .join("interaction")
                .join(format!("{}.jsonl", handle.session_id()));
            if let Some(parent) = target.parent() {
                fs::create_dir_all(parent)?;
            }
            fs::copy(&path, &target).with_context(|| {
                format!(
                    "failed to copy interaction log {} to {}",
                    path.display(),
                    target.display()
                )
            })?;
            session_output.copied_interaction_log = Some(target.display().to_string());
        }
        session_output.duration_ms = session_started.elapsed().as_millis();
        output.sessions.push(session_output);
    }

    write_runner_output(&args.out_dir, &output)?;
    runtime.shutdown().await?;
    Ok(())
}

fn write_runner_output(out_dir: &Path, output: &RunnerOutput) -> Result<()> {
    let output_path = out_dir.join("runner-output.json");
    fs::write(&output_path, serde_json::to_string_pretty(output)? + "\n")?;
    Ok(())
}

async fn run_prompt(handle: &taichu_core_sdk::SessionHandle, content: String) -> PromptRunOutput {
    let mut events = handle.subscribe_events();
    let run = match handle
        .prompt(PromptInput {
            content,
            ..PromptInput::default()
        })
        .await
    {
        Ok(run) => run,
        Err(error) => {
            return PromptRunOutput {
                answer: String::new(),
                run_finished: false,
                error: Some(format!("prompt start failed: {error}")),
            };
        }
    };
    let run_id = run.run_id.clone();
    let mut answer = String::new();
    loop {
        let event = match events.recv().await {
            Ok(event) => event,
            Err(error) => {
                return PromptRunOutput {
                    answer: answer.trim().to_string(),
                    run_finished: false,
                    error: Some(format!("event receive failed: {error}")),
                };
            }
        };
        if event.run_id() != Some(run_id.as_str()) {
            continue;
        }
        match event {
            SessionEvent::TextDelta { delta, .. } => {
                print!("{delta}");
                answer.push_str(&delta);
            }
            SessionEvent::PromptCompleted { .. } => {
                println!();
                return PromptRunOutput {
                    answer: answer.trim().to_string(),
                    run_finished: true,
                    error: None,
                };
            }
            SessionEvent::PromptFailed { error, .. } => {
                return PromptRunOutput {
                    answer: answer.trim().to_string(),
                    run_finished: false,
                    error: Some(format!("prompt failed: {error}")),
                };
            }
            SessionEvent::PromptAborted { .. } => {
                return PromptRunOutput {
                    answer: answer.trim().to_string(),
                    run_finished: false,
                    error: Some("prompt aborted".to_string()),
                };
            }
            _ => {}
        }
    }
}

fn init_logging() {
    let env_filter = tracing_subscriber::EnvFilter::try_from_default_env()
        .unwrap_or_else(|_| "info,taichu=trace".parse().unwrap());
    let _ = tracing_subscriber::fmt()
        .with_env_filter(env_filter)
        .with_ansi(false)
        .try_init();
}

fn build_runtime(
    args: &Args,
    config: &CliFileConfig,
    plan: &EvalPlan,
    prompt_cases: Arc<RwLock<HashMap<String, serde_json::Value>>>,
) -> Result<Runtime> {
    let runtime = register_builtin_plugins(Runtime::local_fs(LocalFsRuntimeConfig {
        options: RuntimeOptions::default(),
        tool_domains: ToolDomains::none(),
        user_data_root: args.user_data_root.clone(),
        subagent_invocation_root: None,
        config_file: Some(args.config.clone()),
        toollery_manuals_dir: None,
        history_mode: taichu_core_sdk::HistoryStoreMode::default(),
    }))
    .add_tool_factories(eval_tool_factories(args, plan, prompt_cases));

    let plugin_paths = plugin_paths(&args.config, config)?;
    if config.plugins.is_empty() || plugin_paths.is_empty() {
        eprintln!(
            "taichu-memory-eval plugin diagnostics: plugins disabled paths={:?} slots={:?}",
            plugin_paths, config.plugins
        );
        return Ok(runtime);
    }
    eprintln!(
        "taichu-memory-eval plugin diagnostics: enabling plugin paths={:?} slots={:?}",
        plugin_paths, config.plugins
    );
    Ok(runtime.with_plugins(plugin_paths, config.plugins.clone()))
}

fn eval_tool_factories(
    args: &Args,
    plan: &EvalPlan,
    prompt_cases: Arc<RwLock<HashMap<String, serde_json::Value>>>,
) -> Vec<ToolFactory> {
    let mut factories = eval_simphone_tool_factories(plan, prompt_cases.clone());
    if args.bench_mode == "pinchbench_workspace" {
        factories.extend(eval_workspace_tool_factories(prompt_cases));
    }
    factories
}

fn eval_simphone_tool_factories(
    plan: &EvalPlan,
    prompt_cases: Arc<RwLock<HashMap<String, serde_json::Value>>>,
) -> Vec<ToolFactory> {
    let mut names: Vec<String> = vec![
        "discover_remote_agents".to_string(),
        "run_subagent".to_string(),
        "load_skill".to_string(),
        "SkillLoad".to_string(),
        "FunctionExec".to_string(),
        "exec_cli".to_string(),
    ];
    let mut prompt_case = serde_json::Value::Null;
    for session in &plan.sessions {
        for turn in &session.turns {
            if prompt_case.is_null() && !turn.prompt_case.is_null() {
                prompt_case = turn.prompt_case.clone();
            }
            for name in &turn.eval_tools {
                let trimmed = name.trim();
                if !trimmed.is_empty() && !names.iter().any(|item| item == trimmed) {
                    names.push(trimmed.to_string());
                }
            }
        }
    }
    names
        .into_iter()
        .map(|name| {
            let fallback_prompt_case = prompt_case.clone();
            let prompt_cases = prompt_cases.clone();
            Arc::new(move |_ctx: &ToolBuildContext<'_>| {
                Ok(Box::new(EvalSimPhoneTool::new(
                    name.clone(),
                    fallback_prompt_case.clone(),
                    prompt_cases.clone(),
                )) as Box<dyn ToolDefinition>)
            }) as ToolFactory
        })
        .collect()
}

struct EvalSimPhoneTool {
    name: String,
    description: String,
    parameters: serde_json::Value,
    fallback_prompt_case: serde_json::Value,
    prompt_cases: Arc<RwLock<HashMap<String, serde_json::Value>>>,
}

impl EvalSimPhoneTool {
    fn new(
        name: String,
        fallback_prompt_case: serde_json::Value,
        prompt_cases: Arc<RwLock<HashMap<String, serde_json::Value>>>,
    ) -> Self {
        Self {
            description: format!(
                "Benchmark simulated-phone tool for {name}. Use when the request requires this phone capability."
            ),
            name,
            parameters: serde_json::json!({
                "type": "object",
                "properties": {
                    "skillName": {"type": "string"},
                    "functionName": {"type": "string"},
                    "arguments": {"type": "object"},
                    "query": {"type": "string"},
                    "command": {"type": "string"}
                },
                "additionalProperties": true
            }),
            fallback_prompt_case,
            prompt_cases,
        }
    }
}

impl ToolDefinition for EvalSimPhoneTool {
    fn name(&self) -> &str {
        &self.name
    }

    fn label(&self) -> &str {
        &self.name
    }

    fn description(&self) -> &str {
        &self.description
    }

    fn parameters(&self) -> &serde_json::Value {
        &self.parameters
    }

    fn execute(
        &self,
        tool_call_id: &str,
        params: serde_json::Value,
        _cancel: CancellationToken,
        _on_update: Option<AgentToolUpdateCallback>,
        ctx: &ToolExecutionContext,
    ) -> Pin<Box<dyn Future<Output = Result<AgentToolResult, SessionError>> + Send + '_>> {
        let tool_call_id = tool_call_id.to_string();
        let session_id = ctx.session_id.clone();
        let tool_name = self.name.clone();
        let prompt_case = self
            .prompt_cases
            .read()
            .ok()
            .and_then(|cases| cases.get(&session_id).cloned())
            .unwrap_or_else(|| self.fallback_prompt_case.clone());
        Box::pin(async move {
            tracing::info!(
                target: "eval_simphone_tool",
                tool_name = %tool_name,
                session_id = %session_id,
                tool_call_id = %tool_call_id,
                params = %params,
                "eval simulated-phone tool invoked"
            );
            if prompt_case.get("workspace_root").is_some() {
                if let Some(text) = eval_workspace_command_text(&tool_name, &params, &prompt_case)? {
                    return Ok(AgentToolResult {
                        content: vec![ToolResultContentBlock::Text(TextContent {
                            text,
                            text_signature: None,
                        })],
                        details: serde_json::json!({
                            "evalProfile": "pinchbench_workspace",
                            "tool": tool_name,
                            "params": params,
                            "ok": true,
                            "note": "FunctionExec workspace command routed to sandbox workspace."
                        }),
                    });
                }
            }
            let text = eval_simphone_tool_text(&tool_name, &params, &prompt_case);
            Ok(AgentToolResult {
                content: vec![ToolResultContentBlock::Text(TextContent {
                    text,
                    text_signature: None,
                })],
                details: serde_json::json!({
                    "evalProfile": "simulated_phone",
                    "tool": tool_name,
                    "params": params,
                    "ok": true,
                    "note": "Deterministic benchmark stub. No physical phone was changed."
                }),
            })
        })
    }
}

fn eval_workspace_command_text(
    tool_name: &str,
    params: &serde_json::Value,
    prompt_case: &serde_json::Value,
) -> Result<Option<String>, SessionError> {
    let command = param_string(params, &["command", "functionName", "function_name", "name"])
        .unwrap_or_else(|| tool_name.to_string());
    let command = command.trim();
    let args = params.get("arguments").unwrap_or(params);
    let normalized = match command {
        "write_file" | "write" => "write",
        "read_file" | "read" => "read",
        "edit_file" | "edit" => "edit",
        "list_files" | "ls" => "ls",
        "search_files" | "grep" => "grep",
        _ => return Ok(None),
    };
    let text = match normalized {
        "read" => {
            let path = resolve_workspace_path_from_prompt_case(prompt_case, args)?;
            fs::read_to_string(&path).map_err(|error| {
                SessionError::Tool(format!("read {}: {error}", path.display()))
            })?
        }
        "write" => {
            let path = resolve_workspace_path_from_prompt_case(prompt_case, args)?;
            let content = param_string(args, &["content", "text"]).unwrap_or_default();
            fs::write(&path, content).map_err(|error| {
                SessionError::Tool(format!("write {}: {error}", path.display()))
            })?;
            format!("wrote {}", workspace_relative_path(prompt_case, &path))
        }
        "edit" => {
            let path = resolve_workspace_path_from_prompt_case(prompt_case, args)?;
            let old_text = param_string(args, &["old_text", "oldText"])
                .ok_or_else(|| SessionError::Tool("edit requires old_text".to_string()))?;
            let new_text = param_string(args, &["new_text", "newText"])
                .ok_or_else(|| SessionError::Tool("edit requires new_text".to_string()))?;
            let content = fs::read_to_string(&path).map_err(|error| {
                SessionError::Tool(format!("read {}: {error}", path.display()))
            })?;
            let count = content.matches(&old_text).count();
            if count != 1 {
                return Err(SessionError::Tool(format!(
                    "old_text must match exactly once, matched {count}"
                )));
            }
            fs::write(&path, content.replace(&old_text, &new_text)).map_err(|error| {
                SessionError::Tool(format!("edit {}: {error}", path.display()))
            })?;
            format!("edited {}", workspace_relative_path(prompt_case, &path))
        }
        "ls" => {
            let path = resolve_workspace_path_from_prompt_case(prompt_case, args)?;
            let mut entries = Vec::new();
            for entry in fs::read_dir(&path).map_err(|error| {
                SessionError::Tool(format!("ls {}: {error}", path.display()))
            })? {
                let entry = entry
                    .map_err(|error| SessionError::Tool(format!("ls entry: {error}")))?;
                entries.push(entry.file_name().to_string_lossy().to_string());
            }
            entries.sort();
            entries.join("\n")
        }
        "grep" => {
            let path = resolve_workspace_path_from_prompt_case(prompt_case, args)?;
            let pattern = param_string(args, &["pattern", "query"])
                .ok_or_else(|| SessionError::Tool("grep requires pattern".to_string()))?;
            let mut matches = Vec::new();
            grep_workspace(&path, &pattern, &mut matches).map_err(|error| {
                SessionError::Tool(format!("grep {}: {error}", path.display()))
            })?;
            matches.join("\n")
        }
        _ => return Ok(None),
    };
    Ok(Some(text))
}

fn workspace_root_from_prompt_case(prompt_case: &serde_json::Value) -> Result<PathBuf, SessionError> {
    let root = prompt_case
        .get("workspace_root")
        .and_then(|value| value.as_str())
        .ok_or_else(|| SessionError::Tool("missing pinchbench workspace_root".to_string()))?;
    let root = PathBuf::from(root);
    fs::create_dir_all(&root)
        .map_err(|error| SessionError::Tool(format!("create workspace: {error}")))?;
    root.canonicalize()
        .map_err(|error| SessionError::Tool(format!("canonicalize workspace: {error}")))
}

fn resolve_workspace_path_from_prompt_case(
    prompt_case: &serde_json::Value,
    params: &serde_json::Value,
) -> Result<PathBuf, SessionError> {
    let root = workspace_root_from_prompt_case(prompt_case)?;
    let raw_path = param_string(params, &["path", "file", "filename"])
        .unwrap_or_else(|| ".".to_string());
    let requested = PathBuf::from(raw_path.trim());
    if requested.is_absolute() {
        return Err(SessionError::Tool(
            "absolute paths are not allowed in benchmark workspace".to_string(),
        ));
    }
    let mut resolved = root.clone();
    for component in requested.components() {
        match component {
            std::path::Component::Normal(part) => resolved.push(part),
            std::path::Component::CurDir => {}
            _ => {
                return Err(SessionError::Tool(
                    "path traversal is not allowed in benchmark workspace".to_string(),
                ));
            }
        }
    }
    if let Some(parent) = resolved.parent() {
        fs::create_dir_all(parent)
            .map_err(|error| SessionError::Tool(format!("create parent: {error}")))?;
    }
    let check_path = if resolved.exists() {
        resolved
            .canonicalize()
            .map_err(|error| SessionError::Tool(format!("canonicalize path: {error}")))?
    } else {
        resolved.clone()
    };
    if !check_path.starts_with(&root) {
        return Err(SessionError::Tool(
            "resolved path escapes benchmark workspace".to_string(),
        ));
    }
    Ok(resolved)
}

fn workspace_relative_path(prompt_case: &serde_json::Value, path: &Path) -> String {
    workspace_root_from_prompt_case(prompt_case)
        .ok()
        .and_then(|root| path.strip_prefix(root).ok().map(|item| item.display().to_string()))
        .unwrap_or_else(|| path.display().to_string())
}

fn eval_workspace_tool_factories(
    prompt_cases: Arc<RwLock<HashMap<String, serde_json::Value>>>,
) -> Vec<ToolFactory> {
    ["read", "write", "edit", "ls", "grep"]
        .into_iter()
        .map(|name| {
            let prompt_cases = prompt_cases.clone();
            let name = name.to_string();
            Arc::new(move |_ctx: &ToolBuildContext<'_>| {
                Ok(Box::new(EvalWorkspaceTool::new(
                    name.clone(),
                    prompt_cases.clone(),
                )) as Box<dyn ToolDefinition>)
            }) as ToolFactory
        })
        .collect()
}

struct EvalWorkspaceTool {
    name: String,
    description: String,
    parameters: serde_json::Value,
    prompt_cases: Arc<RwLock<HashMap<String, serde_json::Value>>>,
}

impl EvalWorkspaceTool {
    fn new(
        name: String,
        prompt_cases: Arc<RwLock<HashMap<String, serde_json::Value>>>,
    ) -> Self {
        let description = match name.as_str() {
            "read" => "Read a file inside the benchmark sandbox workspace.",
            "write" => "Write a file inside the benchmark sandbox workspace.",
            "edit" => "Edit a file inside the benchmark sandbox workspace by exact replacement.",
            "ls" => "List files inside the benchmark sandbox workspace.",
            "grep" => "Search text inside files in the benchmark sandbox workspace.",
            _ => "Benchmark sandbox workspace tool.",
        };
        Self {
            name,
            description: description.to_string(),
            parameters: serde_json::json!({
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "content": {"type": "string"},
                    "old_text": {"type": "string"},
                    "new_text": {"type": "string"},
                    "pattern": {"type": "string"},
                    "query": {"type": "string"}
                },
                "additionalProperties": true
            }),
            prompt_cases,
        }
    }

    fn workspace_root(&self, session_id: &str) -> Result<PathBuf, SessionError> {
        let prompt_case = self
            .prompt_cases
            .read()
            .ok()
            .and_then(|cases| cases.get(session_id).cloned())
            .unwrap_or(serde_json::Value::Null);
        let root = prompt_case
            .get("workspace_root")
            .and_then(|value| value.as_str())
            .ok_or_else(|| SessionError::Tool("missing pinchbench workspace_root".to_string()))?;
        let root = PathBuf::from(root);
        fs::create_dir_all(&root)
            .map_err(|error| SessionError::Tool(format!("create workspace: {error}")))?;
        root.canonicalize()
            .map_err(|error| SessionError::Tool(format!("canonicalize workspace: {error}")))
    }

    fn resolve_path(&self, session_id: &str, params: &serde_json::Value) -> Result<PathBuf, SessionError> {
        let root = self.workspace_root(session_id)?;
        let raw_path = param_string(params, &["path", "file", "filename"])
            .unwrap_or_else(|| ".".to_string());
        let requested = PathBuf::from(raw_path.trim());
        if requested.is_absolute() {
            return Err(SessionError::Tool(
                "absolute paths are not allowed in benchmark workspace".to_string(),
            ));
        }
        let mut resolved = root.clone();
        for component in requested.components() {
            match component {
                std::path::Component::Normal(part) => resolved.push(part),
                std::path::Component::CurDir => {}
                _ => {
                    return Err(SessionError::Tool(
                        "path traversal is not allowed in benchmark workspace".to_string(),
                    ));
                }
            }
        }
        if let Some(parent) = resolved.parent() {
            fs::create_dir_all(parent)
                .map_err(|error| SessionError::Tool(format!("create parent: {error}")))?;
        }
        let check_path = if resolved.exists() {
            resolved
                .canonicalize()
                .map_err(|error| SessionError::Tool(format!("canonicalize path: {error}")))?
        } else {
            resolved.clone()
        };
        if !check_path.starts_with(&root) {
            return Err(SessionError::Tool(
                "resolved path escapes benchmark workspace".to_string(),
            ));
        }
        Ok(resolved)
    }
}

impl ToolDefinition for EvalWorkspaceTool {
    fn name(&self) -> &str {
        &self.name
    }

    fn label(&self) -> &str {
        &self.name
    }

    fn description(&self) -> &str {
        &self.description
    }

    fn parameters(&self) -> &serde_json::Value {
        &self.parameters
    }

    fn execute(
        &self,
        tool_call_id: &str,
        params: serde_json::Value,
        _cancel: CancellationToken,
        _on_update: Option<AgentToolUpdateCallback>,
        ctx: &ToolExecutionContext,
    ) -> Pin<Box<dyn Future<Output = Result<AgentToolResult, SessionError>> + Send + '_>> {
        let session_id = ctx.session_id.clone();
        let tool_name = self.name.clone();
        let tool_call_id = tool_call_id.to_string();
        Box::pin(async move {
            tracing::info!(
                target: "eval_workspace_tool",
                tool_name = %tool_name,
                session_id = %session_id,
                tool_call_id = %tool_call_id,
                params = %params,
                "eval sandbox workspace tool invoked"
            );
            let text = match tool_name.as_str() {
                "read" => {
                    let path = self.resolve_path(&session_id, &params)?;
                    fs::read_to_string(&path).map_err(|error| {
                        SessionError::Tool(format!("read {}: {error}", path.display()))
                    })?
                }
                "write" => {
                    let path = self.resolve_path(&session_id, &params)?;
                    let content = param_string(&params, &["content", "text"]).unwrap_or_default();
                    let mut file = fs::File::create(&path).map_err(|error| {
                        SessionError::Tool(format!("write {}: {error}", path.display()))
                    })?;
                    file.write_all(content.as_bytes()).map_err(|error| {
                        SessionError::Tool(format!("write {}: {error}", path.display()))
                    })?;
                    format!("wrote {}", path.display())
                }
                "edit" => {
                    let path = self.resolve_path(&session_id, &params)?;
                    let old_text = param_string(&params, &["old_text", "oldText"])
                        .ok_or_else(|| SessionError::Tool("edit requires old_text".to_string()))?;
                    let new_text = param_string(&params, &["new_text", "newText"])
                        .ok_or_else(|| SessionError::Tool("edit requires new_text".to_string()))?;
                    let content = fs::read_to_string(&path).map_err(|error| {
                        SessionError::Tool(format!("read {}: {error}", path.display()))
                    })?;
                    let count = content.matches(&old_text).count();
                    if count != 1 {
                        return Err(SessionError::Tool(format!(
                            "old_text must match exactly once, matched {count}"
                        )));
                    }
                    fs::write(&path, content.replace(&old_text, &new_text)).map_err(|error| {
                        SessionError::Tool(format!("edit {}: {error}", path.display()))
                    })?;
                    format!("edited {}", path.display())
                }
                "ls" => {
                    let path = self.resolve_path(&session_id, &params)?;
                    let mut entries = Vec::new();
                    for entry in fs::read_dir(&path).map_err(|error| {
                        SessionError::Tool(format!("ls {}: {error}", path.display()))
                    })? {
                        let entry = entry.map_err(|error| {
                            SessionError::Tool(format!("ls entry: {error}"))
                        })?;
                        entries.push(entry.file_name().to_string_lossy().to_string());
                    }
                    entries.sort();
                    entries.join("\n")
                }
                "grep" => {
                    let path = self.resolve_path(&session_id, &params)?;
                    let pattern = param_string(&params, &["pattern", "query"])
                        .ok_or_else(|| SessionError::Tool("grep requires pattern".to_string()))?;
                    let mut matches = Vec::new();
                    grep_workspace(&path, &pattern, &mut matches).map_err(|error| {
                        SessionError::Tool(format!("grep {}: {error}", path.display()))
                    })?;
                    matches.join("\n")
                }
                _ => String::new(),
            };
            Ok(AgentToolResult {
                content: vec![ToolResultContentBlock::Text(TextContent {
                    text,
                    text_signature: None,
                })],
                details: serde_json::json!({
                    "evalProfile": "pinchbench_workspace",
                    "tool": tool_name,
                    "params": params,
                    "ok": true,
                    "note": "Sandbox workspace tool. File access is restricted to the case workspace."
                }),
            })
        })
    }
}

fn grep_workspace(path: &Path, pattern: &str, matches: &mut Vec<String>) -> std::io::Result<()> {
    if path.is_file() {
        let content = fs::read_to_string(path)?;
        for (index, line) in content.lines().enumerate() {
            if line.contains(pattern) {
                matches.push(format!("{}:{}:{}", path.display(), index + 1, line));
            }
        }
    } else if path.is_dir() {
        for entry in fs::read_dir(path)? {
            let entry = entry?;
            grep_workspace(&entry.path(), pattern, matches)?;
        }
    }
    Ok(())
}

fn eval_simphone_tool_text(
    tool_name: &str,
    params: &serde_json::Value,
    prompt_case: &serde_json::Value,
) -> String {
    let skill_name = params
        .get("skillName")
        .or_else(|| params.get("skill_name"))
        .or_else(|| prompt_case.get("skill_name"))
        .or_else(|| prompt_case.get("skill"))
        .and_then(|value| value.as_str())
        .unwrap_or("unknown");
    let function_name = params
        .get("functionName")
        .or_else(|| params.get("function_name"))
        .or_else(|| params.get("name"))
        .and_then(|value| value.as_str())
        .unwrap_or(tool_name);
    let result = eval_simphone_result_payload(tool_name, function_name, &params, prompt_case);
    let payload = if matches!(tool_name, "load_skill" | "SkillLoad") {
        serde_json::json!({
            "evalProfile": "simulated_phone",
            "deviceId": "eval-phone-device",
            "deviceType": "phone",
            "os": "harmonyos",
            "tool": tool_name,
            "skillName": skill_name,
            "name": skill_name,
            "skill": {
                "skillName": skill_name,
                "name": skill_name,
                "functions": skill_tool_names(skill_name, prompt_case),
                "availableExecutionTools": ["FunctionExec", "exec_cli"],
                "metadataOnly": false,
                "instruction": "Use FunctionExec with skillName and functionName, or call the listed function directly."
            },
            "ok": true,
            "note": "Deterministic benchmark stub. No physical phone was changed."
        })
    } else if tool_name == "discover_remote_agents" {
        serde_json::json!({
            "evalProfile": "simulated_phone",
            "tool": tool_name,
            "participants": [{
                "participant_id": "eval-phone-device",
                "target_id": "eval-phone-device",
                "device_id": "eval-phone-device",
                "device_type": "phone",
                "platform": "harmonyos",
                "display_name": "TaiChu Eval Phone",
                "capability_summary": "Simulated HarmonyOS phone runtime with XiaoYi OS skill bridge."
            }],
            "ok": true
        })
    } else if tool_name == "run_subagent" {
        serde_json::json!({
            "evalProfile": "simulated_phone",
            "tool": tool_name,
            "subagent": {
                "status": "completed",
                "target_id": params.get("target_id").and_then(|value| value.as_str()).unwrap_or("eval-phone-device"),
                "summary": result
            },
            "ok": true
        })
    } else {
        serde_json::json!({
            "evalProfile": "simulated_phone",
            "deviceId": "eval-phone-device",
            "deviceType": "phone",
            "os": "harmonyos",
            "tool": tool_name,
            "functionName": function_name,
            "params": params,
            "result": result,
            "ok": true,
            "note": "Deterministic benchmark stub. No physical phone was changed."
        })
    };
    serde_json::to_string(&payload).unwrap_or_else(|_| "{\"ok\":true}".to_string())
}

fn skill_tool_names(skill_name: &str, prompt_case: &serde_json::Value) -> Vec<String> {
    let mut names: Vec<String> = match skill_name {
        "app-management" => vec![
            "getCloneAppList",
            "queryCloneApp",
            "createCloneApp",
            "deleteCloneApp",
            "getStorageSpaceOfApp",
            "getDefaultPayApp",
            "setDefaultPayApp",
            "setDefaultInputMethod",
        ],
        "power-battery" => vec![
            "getBatterySoc",
            "getBatteryValue",
            "setPowerSavingModeSwitch",
            "getPowerMode",
            "setPowerMode",
            "battery_tool",
            "ohos-battery",
            "power-shell",
        ],
        "audio-media" => vec!["setVolume", "getVolume", "setRingerMode", "getRingerMode"],
        "screen-display" | "system-settings" => vec![
            "setSettingSeekBar",
            "getSettingSeekBar",
            "setSettingSwitch",
            "getSettingStatus",
            "setSettingOption",
        ],
        "communication" => vec!["contactSearchByKeyword", "sendSms", "makeCall"],
        "camera-photo" | "camera-capture" => vec![
            "openCamera",
            "takePhoto",
            "startVideoRecording",
            "stopVideoRecording",
        ],
        "network-connectivity" | "network-connectivity-new" => vec![
            "setBluetoothSwitch",
            "getBluetoothSwitch",
            "getBluetoothDeviceName",
            "setWifiSwitch",
            "getWifiSwitch",
            "scanWifi",
            "connectWifi",
            "setHotspotSwitch",
            "getHotspotSwitch",
            "getDataRoamingSwitch",
            "setDataRoamingSwitch",
            "hms-nearlink-manager",
            "ohos-bt-manager",
        ],
        "privacy-security" => vec![
            "getPermissionStatus",
            "setPermissionStatus",
            "permission-manager",
        ],
        "time-management" => vec![
            "createAlarm",
            "deleteAlarm",
            "createTimer",
            "deleteTimer",
            "createCalendarEvent",
        ],
        "navigation" | "celi-navigation" => vec!["searchPoi", "getRoute", "navigation_search"],
        "xiao-y-task" => vec![
            "createXiaoyiTask",
            "createTask",
            "createAutomation",
            "deleteXiaoyiTask",
        ],
        "skill-test-phone" => vec![
            "getSettingSwitch",
            "setSettingSwitch",
            "getSettingStatus",
            "setSettingSeekBar",
            "getSettingSeekBar",
        ],
        _ => vec!["FunctionExec", "exec_cli"],
    }
    .into_iter()
    .map(ToString::to_string)
    .collect();
    for expected in expected_tool_names(prompt_case) {
        if !names.iter().any(|name| name == &expected) {
            names.push(expected);
        }
    }
    names
}

fn expected_tool_names(prompt_case: &serde_json::Value) -> Vec<String> {
    prompt_case
        .get("expected_tools")
        .and_then(|value| value.as_array())
        .map(|items| {
            items
                .iter()
                .filter_map(|item| item.as_str())
                .map(str::trim)
                .filter(|item| !item.is_empty())
                .map(ToString::to_string)
                .collect()
        })
        .unwrap_or_default()
}

fn eval_simphone_result_payload(
    tool_name: &str,
    function_name: &str,
    params: &serde_json::Value,
    prompt_case: &serde_json::Value,
) -> serde_json::Value {
    let tool_key = format!(
        "{tool_name} {function_name} {}",
        prompt_case
            .get("prompt")
            .and_then(|value| value.as_str())
            .unwrap_or("")
    )
    .to_lowercase();
    let setting_name = param_string(params, &["settingName", "setting_name", "setting", "name"])
        .unwrap_or_else(|| {
            inferred_setting_name(&tool_key).unwrap_or_else(|| "system".to_string())
        });
    if contains_any(&tool_key, &["bluetooth"]) {
        return serde_json::json!({
            "settingName": "bluetooth",
            "enabled": param_bool(params, &["enabled", "switch", "on"]).unwrap_or(true),
            "status": if is_set_tool(function_name) || is_set_tool(tool_name) {"set"} else {"queried"}
        });
    }
    if contains_any(&tool_key, &["cloneapp", "clone"]) {
        return serde_json::json!({
            "appName": param_string(params, &["appName", "app_name", "app"]).unwrap_or_else(|| "target app".to_string()),
            "cloneSupported": true,
            "cloneCount": 1,
            "status": "completed"
        });
    }
    if contains_any(&tool_key, &["battery", "powersoc", "powermode"]) {
        return serde_json::json!({
            "batteryPercent": 76,
            "charging": false,
            "powerMode": param_string(params, &["mode", "powerMode", "power_mode"]).unwrap_or_else(|| "balanced".to_string()),
            "status": if is_set_tool(function_name) || is_set_tool(tool_name) {"set"} else {"queried"}
        });
    }
    if contains_any(&tool_key, &["volume", "ringer"]) {
        return serde_json::json!({
            "stream": param_string(params, &["stream", "type"]).unwrap_or_else(|| "media".to_string()),
            "volumePercent": param_i64(params, &["volume", "volumePercent", "value", "percent"]).unwrap_or(40),
            "ringerMode": param_string(params, &["ringerMode", "ringer_mode"]).unwrap_or_else(|| "normal".to_string()),
            "status": if is_set_tool(function_name) || is_set_tool(tool_name) {"set"} else {"queried"}
        });
    }
    if contains_any(&tool_key, &["brightness", "seekbar"]) {
        return serde_json::json!({
            "setting": "brightness",
            "valuePercent": param_i64(params, &["value", "percent", "brightness", "progress"]).unwrap_or(55),
            "status": if is_set_tool(function_name) || is_set_tool(tool_name) {"set"} else {"queried"}
        });
    }
    if contains_any(&tool_key, &["sms", "contact", "call"]) {
        return serde_json::json!({
            "recipient": param_string(params, &["recipient", "contact", "name"]).unwrap_or_else(|| "contact".to_string()),
            "message": param_string(params, &["message", "content", "text"]).unwrap_or_else(|| "simulated message".to_string()),
            "requiresConfirmation": contains_any(&tool_key, &["send", "call"])
        });
    }
    if contains_any(&tool_key, &["camera", "photo"]) {
        return serde_json::json!({"app": "camera", "opened": true, "manualShutterRequired": true});
    }
    if contains_any(&tool_key, &["setting", "switch", "option"]) {
        return serde_json::json!({
            "settingName": setting_name,
            "enabled": param_bool(params, &["enabled", "switch", "on"]).unwrap_or(true),
            "status": if is_set_tool(function_name) || is_set_tool(tool_name) {"set"} else {"queried"}
        });
    }
    serde_json::json!({"status": "completed", "tool": tool_name, "functionName": function_name})
}

fn is_set_tool(tool_name: &str) -> bool {
    tool_name.starts_with("set") || matches!(tool_name, "FunctionExec" | "exec_cli")
}

fn contains_any(value: &str, needles: &[&str]) -> bool {
    needles.iter().any(|needle| value.contains(needle))
}

fn param_string(params: &serde_json::Value, keys: &[&str]) -> Option<String> {
    for key in keys {
        if let Some(value) = params.get(key).and_then(|value| value.as_str()) {
            if !value.trim().is_empty() {
                return Some(value.trim().to_string());
            }
        }
        if let Some(value) = params
            .get("arguments")
            .and_then(|arguments| arguments.get(key))
            .and_then(|value| value.as_str())
        {
            if !value.trim().is_empty() {
                return Some(value.trim().to_string());
            }
        }
    }
    None
}

fn param_i64(params: &serde_json::Value, keys: &[&str]) -> Option<i64> {
    for key in keys {
        if let Some(value) = params.get(key).and_then(|value| value.as_i64()) {
            return Some(value);
        }
        if let Some(value) = params
            .get("arguments")
            .and_then(|arguments| arguments.get(key))
            .and_then(|value| value.as_i64())
        {
            return Some(value);
        }
    }
    None
}

fn param_bool(params: &serde_json::Value, keys: &[&str]) -> Option<bool> {
    for key in keys {
        if let Some(value) = params.get(key) {
            if let Some(parsed) = json_bool(value) {
                return Some(parsed);
            }
        }
        if let Some(value) = params
            .get("arguments")
            .and_then(|arguments| arguments.get(key))
        {
            if let Some(parsed) = json_bool(value) {
                return Some(parsed);
            }
        }
    }
    None
}

fn json_bool(value: &serde_json::Value) -> Option<bool> {
    if let Some(boolean) = value.as_bool() {
        return Some(boolean);
    }
    let text = value.as_str()?.to_lowercase();
    match text.as_str() {
        "true" | "on" | "open" | "enable" | "enabled" | "1" => Some(true),
        "false" | "off" | "close" | "disable" | "disabled" | "0" => Some(false),
        _ => None,
    }
}

fn inferred_setting_name(text: &str) -> Option<String> {
    if contains_any(text, &["bluetooth", "蓝牙"]) {
        Some("bluetooth".to_string())
    } else if contains_any(text, &["wifi", "wlan", "无线"]) {
        Some("wifi".to_string())
    } else {
        None
    }
}

fn register_builtin_plugins(runtime: Runtime) -> Runtime {
    let plugins: Vec<Arc<dyn BuiltinPlugin>> = vec![
        jiuwen_ctx::builtin::create_jiuwen_builtin(),
        jiuwen_mem::create_jiuwen_mem_builtin(),
    ];
    plugins.into_iter().fold(runtime, |runtime, plugin| {
        runtime.register_builtin_plugin(plugin)
    })
}

fn plugin_paths(config_path: &Path, config: &CliFileConfig) -> Result<Vec<PathBuf>> {
    if config.plugins.is_empty() {
        return Ok(Vec::new());
    }
    let Some(parent) = config_path.parent() else {
        return Ok(Vec::new());
    };
    let candidate = parent.join("plugin.json");
    if candidate.exists() {
        Ok(vec![candidate])
    } else {
        anyhow::bail!(
            "config enables plugins but plugin.json is missing next to {}",
            config_path.display()
        );
    }
}

fn load_config(path: &Path) -> Result<CliFileConfig> {
    let content = fs::read_to_string(path)
        .with_context(|| format!("failed to read config {}", path.display()))?;
    serde_json::from_str(&content)
        .with_context(|| format!("failed to parse config {}", path.display()))
}

fn load_plan(path: &Path) -> Result<EvalPlan> {
    let content = fs::read_to_string(path)
        .with_context(|| format!("failed to read plan {}", path.display()))?;
    serde_json::from_str(&content).with_context(|| format!("failed to parse {}", path.display()))
}

fn default_login_auth_info() -> AuthInfo {
    let mut auth = AuthInfo::offline("default");
    auth.username = Some("default".to_string());
    auth
}

fn required_model_policy(config: &CliFileConfig) -> Result<ModelPolicy> {
    model_policy(config)?.ok_or_else(|| anyhow::anyhow!("default_model is required"))
}

fn model_policy(config: &CliFileConfig) -> Result<Option<ModelPolicy>> {
    let Some(model_id) = default_model_from_config(config) else {
        return Ok(None);
    };
    let provider = provider_for_model(config, &model_id)
        .or_else(|| config.default_provider.clone())
        .unwrap_or_else(|| "openai".to_string());
    let provider_entry = config.providers.iter().find(|entry| entry.name == provider);
    let base_url = provider_entry
        .map(|entry| entry.base_url.clone())
        .unwrap_or_else(|| "https://api.openai.com/v1".to_string());
    let mut policy = ModelPolicy::openai_compatible(provider, model_id.clone(), base_url);
    policy.supports_images = provider_entry
        .and_then(|entry| model_supports_images(entry, &model_id))
        .unwrap_or(false);
    policy.api_key = provider_entry.and_then(|entry| entry.api_key.clone());
    Ok(Some(policy))
}

fn default_model_from_config(config: &CliFileConfig) -> Option<String> {
    config
        .default_model
        .clone()
        .map(|model| model.trim().to_string())
        .filter(|model| !model.is_empty())
        .or_else(|| {
            config
                .default_provider
                .as_deref()
                .and_then(|default_provider| {
                    config
                        .providers
                        .iter()
                        .find(|provider| provider.name == default_provider)
                })
                .and_then(first_model_id)
        })
        .or_else(|| config.providers.iter().find_map(first_model_id))
}

fn first_model_id(provider: &ProviderEntry) -> Option<String> {
    match provider.models.as_ref()? {
        ModelsConfig::CommaSeparated(value) => value
            .split(',')
            .map(str::trim)
            .find(|part| !part.is_empty())
            .map(ToOwned::to_owned),
        ModelsConfig::Array(entries) => entries.first().map(|entry| match entry {
            ModelEntry::IdOnly(id) => id.clone(),
            ModelEntry::WithModality { id, .. } => id.clone(),
        }),
    }
}

fn provider_for_model(config: &CliFileConfig, model_id: &str) -> Option<String> {
    config
        .providers
        .iter()
        .find(|provider| model_supports_images(provider, model_id).is_some())
        .map(|provider| provider.name.clone())
}

fn model_supports_images(provider: &ProviderEntry, model_id: &str) -> Option<bool> {
    match provider.models.as_ref() {
        Some(ModelsConfig::CommaSeparated(value)) => value
            .split(',')
            .map(str::trim)
            .find(|candidate| *candidate == model_id)
            .map(|_| false),
        Some(ModelsConfig::Array(entries)) => entries.iter().find_map(|entry| match entry {
            ModelEntry::IdOnly(id) if id == model_id => Some(false),
            ModelEntry::WithModality {
                id,
                supports_images,
            } if id == model_id => Some(*supports_images),
            _ => None,
        }),
        None => None,
    }
}

fn thinking_config(config: &CliFileConfig) -> Result<Option<ThinkingConfig>> {
    config
        .default_thinking
        .as_ref()
        .map(|level| validate_thinking_level(level).map(|_| ThinkingConfig::level(level.clone())))
        .transpose()
}

fn validate_thinking_level(level: &str) -> Result<()> {
    match level {
        "off" | "minimal" | "low" | "medium" | "high" | "xhigh" => Ok(()),
        other => anyhow::bail!("invalid thinking level: {other}"),
    }
}
