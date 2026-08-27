# FishCLI Python

[English](README.en.md) | [简体中文](README.md)

![Python](https://img.shields.io/badge/Python-3.11%2B-f5b84b?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-8fbf6f?style=flat-square)
![CLI](https://img.shields.io/badge/CLI-Terminal%20AI%20Agent-ff9e64?style=flat-square)
![LLM](https://img.shields.io/badge/LLM-DeepSeek%20%7C%20GLM%20%7C%20OpenAI-eda1c0?style=flat-square)
![MCP](https://img.shields.io/badge/MCP-Client%20%2B%20Server-f2c94c?style=flat-square)

FishCLI Python is a terminal-based AI Agent CLI for real project development: reading and writing files, searching code, running commands, web search, calling MCP tools, saving memory, taking snapshots, restoring state, and exposing threads, turns, events, and background tasks through the Runtime API.

It is not a hollow demo — it is built as a real CLI product: core paths are covered by tests, and it has been validated through local smoke tests and real terminal runs. The project targets parity with Claude Code and provides three Agent execution paths: ReAct, Plan-and-Execute, and Multi-Agent.

## Features

- Interactive terminal Agent rendered with Rich and prompt-toolkit, warm-breeze color theme
- Single-prompt mode for scripts, pipelines, and automation
- OpenAI-compatible streaming LLM client, configured for DeepSeek by default
- Provider-specific API keys such as `DEEPSEEK_API_KEY`
- ReAct tool-calling loop with thinking, tool call, tool result, final output, and usage events
- Plan-and-Execute mode: a dedicated Planner builds a DAG, tasks run in dependency batches with parallelism
- Multi-Agent collaboration: Planner, Worker, Reviewer, dependency scheduling, parallel workers, review retry, and sub-Agents that can switch to standalone Plan-and-Execute
- Built-in tools: file, Shell, grep, glob, memory, web search, web fetch, code search
- HITL confirmation, command/path safety policies, and JSONL audit logs
- MCP client supporting stdio and Streamable HTTP MCP servers
- Skill system with builtin/user/project layers, input Top-K matching, `load_skill` lazy loading in the current turn, and a HITL-confirmed `save_skill` flow
- Chrome DevTools MCP configuration helper
- FishCLI itself can be exposed as an MCP server with its built-in tools
- Runtime API: threads with history, turns, event logs, and durable background tasks with atomic claiming, lease recovery, cancellation protection, project isolation, and `react|plan|team` modes
- Static project memory + SQLite dynamic long-term memory with metadata, dedup, TTL, capacity governance, and relevance recall
- Context budget and compression: past turns are compressed at 80% of the usable input budget, keeping recent messages and full tool-call pairs
- Full usage, cache hit/miss tokens, reasoning tokens, and configurable cost estimation
- Automatic snapshots before/after each Agent run, with state restoration
- Local and remote image input with automatic fallback based on model capability

## Architecture

The three Agent execution paths (ReAct, Plan-and-Execute, Multi-Agent) share the same tools, policies, memory, skills, and snapshots. The entry layer exposes them through the CLI/REPL, SDK, MCP Server, and Runtime API:

```mermaid
flowchart TB
    subgraph Entry["Entry Layer"]
        CLI["CLI / REPL"]
        SDK["Python SDK"]
        MCP["MCP Server"]
        API["Runtime API"]
    end
    subgraph Agent["Agent Layer"]
        React["ReAct"]
        Plan["Plan-and-Execute"]
        Team["Multi-Agent Orchestration"]
    end
    subgraph Shared["Shared Capabilities"]
        Tools["Tools<br/>file / Shell / grep / web / memory / skill"]
        Policy["Policy & Security<br/>PathGuard / CommandGuard / HITL / AuditLog"]
        Memory["Memory<br/>short-term / static / SQLite dynamic"]
        Ctx["Context Budget & Compression"]
        Snapshot["Snapshots & Restore"]
    end
    subgraph LLM["LLM Layer"]
        Client["OpenAI-compatible Client"]
        Pricing["usage / cost tracking"]
    end
    subgraph Ext["External World"]
        Prov["DeepSeek / GLM / OpenAI"]
        MCPS["Remote MCP Servers"]
        Web["Web Search / Fetch"]
    end
    Entry --> Agent
    Agent --> Shared
    Shared --> LLM
    LLM --> Ext
```

```text
src/fishcli/
├── agent/       ReAct, Plan-and-Execute, Multi-Agent orchestration
├── entrypoints/ Typer CLI and prompt-toolkit REPL
├── llm/         Model abstraction, OpenAI-compatible client, usage/cost
├── tools/       Tool definitions, executor, file and command operations
├── policy/      PathGuard, CommandGuard, AuditLog
├── prompt/      Static prompts and per-request dynamic context
├── context/     Context budget and compression
├── memory/      SQLite long-term memory, recall and governance
├── skill/       builtin/user/project skill discovery and injection
├── plan/        Plans, tasks, and DAG
├── mcp/         MCP client, server, and dynamic tool registration
├── runtime/     Thread/Turn API and durable task queue
├── render/      Rich (warm theme) / plain-text terminal rendering
├── snapshot/    Pre/post-turn snapshots and restore
└── rag/         Local code indexing and search
```

## Requirements

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/) (recommended; plain pip + `python -m fishcli` also works)
- Optional: `rg` for faster local search
- Optional: Chrome DevTools MCP needs Node.js 20.19.0 LTS or newer, npm/npx, and Chrome

## Quick Start

```bash
git clone https://github.com/yujiejunyu/Fish-Cli.git
cd FishCLI-Python
uv sync --extra dev
uv run fishcli --help
```

Start interactive mode:

```bash
uv run fishcli
```

Single prompt:

```bash
uv run fishcli -p "Summarize this project"
```

Choose a run mode and emit machine-readable usage/cost:

```bash
uv run fishcli --mode plan -p "Read the README, then verify the project" --json
uv run fishcli --mode team --worker-mode plan -p "Audit the core modules in parallel" --json
```

Inspect the environment:

```bash
uv run fishcli doctor --cwd .
```

> Without uv: `pip install -r requirements.txt && pip install -e .`, then run the same
> commands with `python -m fishcli`.

## Configuration

Config precedence:

1. Built-in defaults
2. `~/.fishcli/config.json`
3. Project-level `.fishcli/config.json`
4. Project-level `.env`
5. CLI arguments
6. Process environment variables

Put a DeepSeek key in the project `.env`:

```dotenv
FISHCLI_PROVIDER=deepseek
FISHCLI_MODEL=deepseek-v4-flash
DEEPSEEK_API_KEY=your_key_here
```

Or use the FishCLI generic key:

```dotenv
FISHCLI_PROVIDER=deepseek
FISHCLI_MODEL=deepseek-v4-flash
FISHCLI_API_KEY=your_key_here
```

Supported provider-specific API keys:

- `DEEPSEEK_API_KEY`
- `ZAI_API_KEY` (official GLM recommendation)
- `GLM_API_KEY`
- `STEP_API_KEY`
- `KIMI_API_KEY`

Override provider/model from the CLI:

```bash
uv run fishcli --provider deepseek --model deepseek-v4-flash
```

Connect a local OpenAI-compatible service:

```bash
FISHCLI_PROVIDER=openai-compatible \
FISHCLI_BASE_URL=http://127.0.0.1:11434/v1 \
FISHCLI_MODEL=qwen2.5-coder \
uv run fishcli -p "Explain this repository"
```

## Commands

### Global options

```text
-p, --prompt <text>     Single prompt (non-interactive mode)
-m, --model <name>      Override LLM model name
    --provider <name>   Override LLM provider (e.g. deepseek, glm)
    --base-url <url>    Override LLM API base URL
    --api-key <key>     LLM API key (overrides env/config)
    --mode <mode>       Agent mode: react, plan, or team
    --worker-mode <m>   Sub-Agent worker mode in team runs: react or plan
    --json              Emit result/usage/cost as JSON (single-prompt only)
    --plain             Plain-text rendering (no rich formatting)
    --cwd <path>        Working directory (default: current dir)
    --version           Show version
```

### Subcommands

```text
fishcli doctor                 Inspect Python, uv, Node, API key, and config
fishcli serve --http --port 8080            Serve Runtime API over HTTP
fishcli worker --workers 2 --cwd .          Start background task queue consumer
fishcli mcp serve --transport stdio         Expose FishCLI as an MCP server
fishcli mcp serve --transport http --port 3000
fishcli mcp init-chrome --scope project     Init Chrome DevTools MCP config
fishcli mcp list                            List configured MCP servers
```

### Slash commands (interactive mode)

```text
/help
/exit
/clear
/context
/memory
/memory search <query>
/memory stats
/memory delete <id>
/memory clear
/save <fact>
/config
/tools
/hitl default|auto
/policy
/audit [N]
/index [path]
/search <query>
/plan <task>
/team <task>
/team --plan <task>
/model
/model <model-id>
/model <provider> <model-id>
/usage
/skill
/skill list
/skill show <name>
/skill on <name>
/skill off <name>
/skill reload
/mcp
/task
/task add [--mode react|plan|team] <task>
/task cancel <task_id>
/task log <task_id>
/snapshot
/snapshot clean
/restore <snapshot-id-or-index>
```

`/model` opens the interactive model picker: `Tab` or the left/right arrow keys switch
between `Default` and `Custom`, up/down selects a model, `Enter` switches the current Agent
immediately. In `Custom` you can pick a saved BYOK model, create a new
DeepSeek/GLM/OpenAI-compatible config, or press `d` to delete one. Custom configs are stored
in `~/.fishcli/models.json` with `0600` permissions; it is recommended to store API key
environment variable names, keys are only written to the file when explicitly entered.

Press `Shift+Tab` in interactive mode to toggle between two session permission modes:

- `Default`: uses the startup HITL, workspace path, and command safety policies.
- `Auto (full access)`: no approval prompts and path/command guards are disabled for this
  session; pressing `Shift+Tab` again restores the startup default policy.

## Built-in Tools

- `read_file`
- `write_file`
- `list_dir`
- `glob` / `glob_files`
- `grep` / `grep_code`
- `bash` / `execute_command`
- `web_search`
- `web_fetch`
- `save_memory`
- `search_memory`
- `load_skill`
- `save_skill`
- `search_code`
- `revert_turn`

Dangerous actions — writing files, running commands, remote MCP write operations, restoring
snapshots — go through policy, HITL, and audit. `save_skill` also requires HITL; the model can
propose a skill but never silently changes future behavior.

## Skill Matching & Persisting

Skills load in `builtin -> user -> project` order; later layers override earlier ones on name
collision:

- builtin: product defaults
- user: `~/.fishcli/skills/*/SKILL.md`, reusable across projects
- project: `.fishcli/skills/*/SKILL.md`, closest to the current repo with highest priority

Each user input first runs Chinese/English lexical and character n-gram Top-K matching over
name, description, and tags; the candidates are handed to the model, which decides whether to
call `load_skill`. Skill bodies only enter the next model turn of the current ReAct loop after
actually being loaded; every concurrent sub-Agent has an isolated skill buffer.

When a successful flow has stable inputs, clear steps, and a reusable boundary, the model may
call `save_skill` to propose persisting it to the project or user layer. The tool refuses to
overwrite existing skills by default and forces human confirmation.

## Memory, Dynamic Prompt & Context Compression

Memory is layered in three tiers:

- Short-term: raw messages, tool calls, and tool results of the current thread/session
- Static long-term: `AGENTS.md`, `FISH.md`, `.fishcli/FISH.md`, and custom prompt files;
  human-maintained and version-controlled
- Dynamic long-term: SQLite records isolated per project scope, with kind, source,
  importance, confidence, TTL, access count, and content hash

Dynamic memory recalls Top-K per request based on the current question and injects the results
into the dynamic prompt as explicitly marked untrusted data; if candidates look insufficient,
the model can call `search_memory` for deeper search. Writes reject empty/over-long values,
deduplicate via normalized hashes, and evict low-value records by project capacity.

Prompts split into a cacheable static prefix and a per-request dynamic suffix. The static
prefix carries identity, rules, and project instructions; the dynamic suffix carries current
time, cwd, model, tools, and question-relevant memory.

The usable input budget is `context_window - max_output_tokens - reserve_tokens`. Compression
triggers at 80% of that budget by default and compresses down to ~55%, leaving headroom for
output, tool results, and tokenizer-free estimation error. Compression summaries are short-term
session state only and never auto-promote to long-term memory.

## Models, Tokens & Cost

The default provider/model is `deepseek/deepseek-v4-flash`. Built-in profiles for DeepSeek V4
Flash/Pro use a 1M context window with official per-million-token prices as of 2026-07-17;
prices change, so `llm.context_window` and `llm.prices` can override them, and unknown
OpenAI-compatible models should be configured explicitly.

Streaming requests enable `stream_options.include_usage` and parse `choices=[]` usage-only
blocks, cache hit/miss, and reasoning tokens. The REPL shows the last plain ReAct via
`/usage`; single-prompt CLI runs use `--json` for full usage/cost. Costs are based on the
actual tokens returned by the provider, never estimated from "lines of code".

## Web Tools

`web_search` uses DuckDuckGo HTML search and returns titles, URLs, and snippets.

`web_fetch` fetches public HTTP/HTTPS pages and does basic body extraction. It rejects
`file://`, loopback, private network, and intranet addresses to reduce SSRF risk.

For authenticated sessions, browser state, or JS-rendered pages, use the Chrome DevTools MCP.

## MCP

FishCLI can connect to MCP servers and register remote tools dynamically as:

```text
mcp__<server-name>__<tool-name>
```

Initialize project-level Chrome DevTools MCP config:

```bash
uv run fishcli mcp init-chrome --scope project
```

This writes `.fishcli/mcp.json`:

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "type": "stdio",
      "command": "npx",
      "args": [
        "-y",
        "chrome-devtools-mcp@latest",
        "--no-usage-statistics"
      ]
    }
  }
}
```

Connect to an existing remote-debugging Chrome:

```bash
uv run fishcli mcp init-chrome \
  --scope project \
  --browser-url http://127.0.0.1:9222
```

List configured MCP servers:

```bash
uv run fishcli mcp list
```

Expose FishCLI itself as an MCP server:

```bash
uv run fishcli mcp serve --transport stdio
uv run fishcli mcp serve --transport http --port 3000
```

HTTP smoke test:

```bash
curl -sS -X POST http://127.0.0.1:3000 \
  -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

> Note: Chrome DevTools MCP exposes browser pages and DevTools state to the Agent. Never
> authorize a Chrome session containing personal accounts, sensitive data, or production
> backends.

## Runtime API

FishCLI ships a lightweight Runtime API for external systems to use threads, turns, events,
and background tasks.

Start the server:

```bash
FISHCLI_RUNTIME_API_KEY=dev-key \
uv run fishcli serve --http --port 8080
```

Create a thread:

```bash
curl -sS -X POST http://127.0.0.1:8080/v1/threads \
  -H 'x-api-key: dev-key'
```

Send a turn:

```bash
curl -sS -X POST http://127.0.0.1:8080/v1/threads/<thread_id>/turns \
  -H 'content-type: application/json' \
  -H 'x-api-key: dev-key' \
  -d '{"message":"Summarize this project"}'
```

Read events:

```bash
curl -sS http://127.0.0.1:8080/v1/threads/<thread_id>/events \
  -H 'x-api-key: dev-key'
```

Create and list background tasks:

```bash
curl -sS -X POST http://127.0.0.1:8080/v1/tasks \
  -H 'content-type: application/json' \
  -H 'x-api-key: dev-key' \
  -d '{"message":"Summarize this repo in the background","mode":"plan"}'

curl -sS http://127.0.0.1:8080/v1/tasks \
  -H 'x-api-key: dev-key'
```

Or run only the queue consumer without HTTP:

```bash
uv run fishcli worker --workers 2 --cwd .
```

The task queue is isolated per project directory; workers claim tasks with SQLite atomic
transactions and recover crashed tasks via lease/heartbeat. Cancelling a running task prevents
workers from overwriting the result with a late completion.

## Image Input

Reference images in prompts:

```text
Analyze this screenshot @image:./screenshots/page.png
```

Absolute paths and remote images also work:

```text
Explain this diagram @image:/Users/me/Desktop/diagram.png
Look at this image @image:https://example.com/image.png
```

Local images are compressed, resized, and given a white background when needed, then converted
to a data URL. If the current provider/model does not support multimodal input, FishCLI falls
back to textual metadata and never sends unsupported image payloads to the model.

## Snapshots

Every Agent run creates project snapshots when possible:

- `pre-turn`
- `post-turn`

Snapshots live in `~/.fishcli/snapshots/` and never enter the project `.git`.

In the REPL:

```text
/snapshot
/restore 1
/snapshot clean
```

## SDK

```python
from fishcli.sdk import create_default_engine

engine = create_default_engine(cwd=".")
result = engine.ask_complete("Explain this project")
print(result.text)

plan_result = engine.plan_complete("Read the README first, then summarize the structure")
team_result = engine.team_complete("Have multiple Agents audit the core modules in parallel")
```

## Directory Layout

```text
.
├── pyproject.toml            # Project metadata, deps, CLI entry, packaging
├── uv.lock                   # uv lockfile
├── requirements.txt          # pip dependency list
├── README.md                 # This document
├── FISH.md                   # Project-level long-term context (read first)
├── AGENTS.md                 # Agent working conventions
├── docs/
│   └── parity.md             # Capability parity with Java/TypeScript versions
├── src/fishcli/              # Main package
│   ├── __main__.py           # python -m fishcli entry
│   ├── __init__.py           # Version
│   ├── bootstrap.py          # Startup assembly (tool registry, etc.)
│   ├── config.py             # Config loading (env/.env/config.json precedence)
│   ├── sdk.py                # Python SDK (create_default_engine)
│   ├── types.py              # Shared types: Message, Usage
│   ├── agent/                # ReAct, Plan-and-Execute, Multi-Agent orchestration
│   ├── entrypoints/          # Typer CLI, REPL, interactive model picker
│   ├── llm/                  # Model abstraction, OpenAI-compatible client, usage/cost
│   ├── tools/                # Tool definitions, executor, file & command ops
│   ├── policy/               # PathGuard, CommandGuard, AuditLog
│   ├── prompt/               # Static prompts & dynamic per-request context
│   ├── context/              # Context budget and compression
│   ├── memory/               # SQLite long-term memory, recall & governance
│   ├── skill/                # builtin/user/project skill discovery & injection
│   ├── plan/                 # Plans, tasks, DAG
│   ├── mcp/                  # MCP client, server, dynamic tool registration
│   ├── runtime/              # Thread/Turn API & durable task queue
│   ├── render/               # Rich (warm theme) / plain-text rendering
│   ├── snapshot/             # Pre/post-turn snapshots & restore
│   ├── rag/                  # Local code indexing & search
│   ├── image/                # Image input processing (compress, resize, fallback)
│   ├── web/                  # Web search & fetch
│   ├── lsp/                  # LSP diagnostics
│   └── builtin_skills/       # Built-in skills (e.g. web-access)
└── tests/                    # pytest tests (config, render, tools, policy, ...)
```

## Development

Install dev dependencies:

```bash
uv sync --extra dev
```

Run checks:

```bash
uv run python -m ruff check .
uv run python -m ruff format --check .
uv run python -m pytest
uv build
```

Common smoke tests:

```bash
uv run fishcli --version
uv run fishcli --help
uv run fishcli doctor --cwd .
uv run fishcli --plain -p hello
```

## Relationship to the Java / TypeScript Versions

The Python version covers the main public, open-protocol Agent CLI capabilities of the Java /
TypeScript versions: CLI, REPL, ReAct, Plan-and-Execute, Multi-Agent, Skills, SDK, tool calls,
MCP, Runtime API, memory, snapshots, web tools, and image input.

The Java version also has a private WeChat iLink channel. The Python repo does not ship this
private channel because it depends on accounts, QR-code login, and protocol credentials — it
should not be faked with a stub implementation.

See [docs/parity.md](docs/parity.md) for a detailed capability alignment.

## License

MIT. See [LICENSE](LICENSE).
