# Deployment recipes

A tool's source code never knows how it's deployed. The same `python -m mybot.run_once` is invoked by HPC cron+sbatch, by a systemd timer on a VM, by Docker, or by a developer at the terminal. The tool reads its config from env, writes its state under `LAB_AI_DATA_DIR`, and logs to stdout. Everything else is the deployer's choice.

This directory holds the deployer's playbook — one recipe per platform. Each is a Markdown file that explains the pattern, gives copy-paste-ready snippets, and links to anything specific to the lab's environment.

## Catalogue

- **`local_dev.md`** — the simplest path. Run a tool from the terminal with `uv` and `.env`. Hackathon participants and contributors use this.
- **`hpc_cron_sbatch.md`** — when the work is batch and CPU/GPU heavy. A tiny cron entry on the submit node dispatches `sbatch` for the actual job. **Not for long-running internet-facing listeners** — those don't belong on HPC.
- **`systemd_timer.md`** *(placeholder)* — for a small VM that hosts a long-running listener with periodic tasks. Will be filled in once a VM target is chosen.
- **`cloud_vm.md`** *(placeholder)* — Google Cloud, Sprite, or similar. Notes go here as decisions are made.

## When to write a new recipe

Add one when a new platform comes into play (Docker, Kubernetes, Cloudflare Workers, anything else) AND when at least one tool actually targets it. Don't pre-write recipes for hypothetical platforms.

## Style

Each recipe is short. Pattern → snippet → caveats. No more. If a tool needs more depth, that depth lives in the tool's own README, not here.
