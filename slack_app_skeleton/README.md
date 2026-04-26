# slack_app_skeleton

A 50-line Slack Bolt app with Socket Mode and a `/hello` slash command. Copy this as the starting point for any new Slack bot in the lab. Designed to run unchanged on a laptop, a VM, or an HPC interactive session — Socket Mode means no public URL is needed.

## What this is

```
slack_app_skeleton/
├── README.md
├── app.py            # the bot
├── pyproject.toml    # uv-managed dependencies
└── .env.example      # tokens go in .env (gitignored)
```

`app.py` boots a Slack Bolt app in Socket Mode and registers one slash-command handler that responds with `"Hello from the lab AI skeleton 👋"`. It honors `LAB_AI_DATA_DIR` and `LAB_AI_LOG_DIR` if set, with defaults of `./data` and `./logs` (created on demand).

## When to copy this

You're building a new tool that needs to listen on Slack. You want a minimal, working starting point that already follows lab conventions (Socket Mode, env-var config, `uv` venv, secrets in `.env`).

## What to change when you copy

1. Pick a new tool name. Update `pyproject.toml` (`name`, `description`).
2. Replace the `/hello` handler with your tool's actual command. Search for `def hello_handler` in `app.py`.
3. Add any tool-specific dependencies to `pyproject.toml`'s `dependencies` array.
4. Extend `.env.example` with any new keys your tool reads, and document them in your tool's README.
5. Decide where heavy work goes: directly in the handler (small synchronous tasks) or dispatched to a worker (anything LLM-heavy or PDF-heavy). The handler should always `say("started, will follow up...")` within a few seconds — Slack times out at 3s.

## Run it locally

```bash
cd slack_app_skeleton
cp .env.example .env       # then fill in SLACK_BOT_TOKEN and SLACK_APP_TOKEN
uv sync                    # creates .venv/
uv run python app.py
```

In Slack, type `/hello` in any channel where the app is installed. You should see "Hello from the lab AI skeleton 👋".

## Slack app setup (one time)

1. Visit https://api.slack.com/apps and create a new app from manifest, or "from scratch."
2. Enable **Socket Mode** under Settings → Socket Mode.
3. Generate an **App-Level Token** with the `connections:write` scope. This is your `SLACK_APP_TOKEN` (starts with `xapp-`).
4. Under **OAuth & Permissions**, add bot scopes: `commands`, `chat:write`, `chat:write.public`. Install the app to your workspace.
5. The Bot User OAuth Token (`xoxb-...`) is your `SLACK_BOT_TOKEN`.
6. Under **Slash Commands**, add `/hello` (description: "Say hi from the skeleton").
7. Reinstall the app after any scope or command change.

## Conventions this block embodies

- **Socket Mode by default.** No ingress, no public URL, runs anywhere with outbound HTTPS.
- **`.env` for secrets.** `python-dotenv` loads them. `.env` is gitignored; `.env.example` is the schema.
- **Env var indirection for paths.** `LAB_AI_DATA_DIR` and `LAB_AI_LOG_DIR` honored, with `./data` and `./logs` defaults. Keeps the tool runnable in any directory layout.
- **`uv` for everything.** No `pip install`, no `requirements.txt`, no system Python. `uv sync` is the only setup step.

## Provenance

Written fresh for `automation_building_blocks/`. Not extracted from the existing `slack_paperbot_ridder_lab` — that bot is HPC-coupled and will be refactored separately. This skeleton is intentionally cleaner so it can serve as the canonical starting point for new bots.
