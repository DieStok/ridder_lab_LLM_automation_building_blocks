# Building blocks index

One-line descriptions of everything in this directory. Open the block's own `README.md` for details.

## Skeletons (copy as a starting point)

- **`slack_app_skeleton/`** — minimal Slack Bolt app with Socket Mode and a `/hello` slash command. Copy this as the starting point for any new Slack bot in the lab.

## Deployment recipes (how to run a tool)

- **`deployment_recipes/local_dev.md`** — run any tool on a developer machine with `uv` and a `.env`. Simplest path. Hackathon participants use this.
- **`deployment_recipes/hpc_cron_sbatch.md`** — pattern for running batch work on HPC: a tiny submit-node cron entry dispatches `sbatch` for the heavy compute. Marked as one option, not the default.
- **`deployment_recipes/systemd_timer.md`** — placeholder. Will be filled in when we stand up a VM for a long-running listener.
- **`deployment_recipes/cloud_vm.md`** — placeholder. Will be filled in when a target VM (Google Cloud, Sprite, etc.) is chosen.

## Adding a block

See `README.md` in this directory for the "when to extract" heuristic. Update this index in the same commit that adds the block.
