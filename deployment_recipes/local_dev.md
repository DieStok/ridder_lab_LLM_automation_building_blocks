# Local dev

The simplest way to run any tool in this monorepo. Works on Linux, macOS, and on an HPC interactive session (`srun`).

## Once per machine

Install `uv` (https://docs.astral.sh/uv/getting-started/installation/):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Make sure `~/.local/bin` is in your `PATH`.

## Once per tool

```bash
cd <tool>
cp .env.example .env       # then edit .env with your tokens
uv sync                    # creates .venv/ and installs deps from pyproject.toml + uv.lock
```

## Running the tool

Most tools expose either a module entry point or a script via `pyproject.toml`. Read the tool's README. Common shapes:

```bash
uv run python -m <tool>.run_once
# or
uv run <tool-script-name>
# or
uv run python app.py        # for the slack_app_skeleton
```

## Conventions you can rely on

- `.venv/` lives inside the tool's own directory; it never leaks across tools.
- Secrets are in `.env`. `.env` is gitignored. `.env.example` is the schema.
- The tool reads `LAB_AI_DATA_DIR` (default `./data`) and `LAB_AI_LOG_DIR` (default `./logs`). Override either if you want them in `~/Documents/lab_ai/` or wherever.
- Logs go to stdout by default. If you need a file, set `LAB_AI_LOG_DIR` and use `tee` or your shell's redirection.

## Stopping

`Ctrl-C` for foreground processes. For something you'd rather not block your terminal:

```bash
nohup uv run python -m <tool>.run_once > run.log 2>&1 &
```

But if you find yourself reaching for `nohup` regularly, you've outgrown local dev — graduate to `systemd_timer.md` or `cloud_vm.md`.
