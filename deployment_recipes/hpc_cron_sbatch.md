# HPC cron + sbatch

For periodic batch work on the UMC Utrecht cluster. **Marked as one option, not the default.** Long-running internet-facing listeners (Slack apps, web servers) do **not** belong on submit nodes — the cluster maintainer is uncomfortable with them and they're a poor fit for HPC anyway.

This recipe applies when:

- The work is bursty / scheduled, not continuous.
- Heavy CPU or GPU is genuinely useful.
- The tool already supports a one-shot `run_once` entry point.

If your tool has a Slack listener that needs to be online 24/7, see `systemd_timer.md` or `cloud_vm.md` for the listener; HPC then only handles the heavy compute via dispatched `sbatch` jobs.

## Pattern

```
submit node: cron */N * * * *  →  dispatcher.py  ──flock──▶  detect work
                                                              │
                                                              └── sbatch  ──▶  compute node: run_once.py
                                                                                                │
                                                                                                └── exits
```

The submit-node side is intentionally tiny: check whether there's anything to do, and if so, hand it off via `sbatch`. The compute-node side is the real tool.

## Cron entry

```cron
*/10 * * * * cd /path/to/tool && /path/to/tool/.venv/bin/python /path/to/tool/dispatcher.py >> /path/to/tool/logs/cron.log 2>&1 # <tag-name>
```

The trailing `# <tag-name>` makes the line easy to find later (e.g. `crontab -l | grep <tag-name>`) and gives `set_cron_job.sh`-style helpers a stable rewrite anchor.

## Minimal `dispatcher.py`

```python
import fcntl
import subprocess
import sys
from pathlib import Path

LOCK = Path(__file__).parent / "data" / "dispatcher.lock"
LOCK.parent.mkdir(exist_ok=True)

# Best-effort, single-flight: bail if a previous dispatcher is still running.
try:
    fh = open(LOCK, "w")
    fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError:
    sys.exit(0)

# ... determine if there is work to do ...
work_to_do = check_for_pending_work()
if not work_to_do:
    sys.exit(0)

# Submit one sbatch job per unit of work.
for item in work_to_do:
    subprocess.run(
        ["sbatch", "--parsable", "/path/to/tool/scripts/sbatch_run_once.sh", item.id],
        check=True,
    )
```

## Minimal `sbatch_run_once.sh`

```bash
#!/bin/bash
#SBATCH --job-name=<tool>_run_once
#SBATCH --account=compgen
#SBATCH --time=01:00:00
#SBATCH --mem=10G
#SBATCH --cpus-per-task=1
#SBATCH --output=logs/%x_%j.out
#SBATCH --error=logs/%x_%j.err

set -euo pipefail
cd /path/to/tool
.venv/bin/python -m <tool>.run_once --item-id "$1"
```

GPU? Add:

```bash
#SBATCH --partition=gpu
#SBATCH --gpus-per-node=1
```

## Caveats

- Cron's `PATH` is minimal. Use absolute paths in the cron entry and inside scripts.
- `cd` first. SLURM logs go to `logs/%x_%j.{out,err}` relative to the working dir at submission time.
- The tool's source code does NOT know it's on HPC. It reads `LAB_AI_DATA_DIR` and writes there; the deployer (you) sets that env var to wherever data should land.
- When you move the tool to a different path, re-install the cron entry; cron lines hardcode absolute paths.
- `seff <jobid>` after a run gives memory/time efficiency; tune `--mem` and `--time` accordingly.

## Reference implementation

The current `slack_paperbot_ridder_lab/` uses a more elaborate version of this pattern (sbatch-per-message dispatching plus an Ollama-on-GPU sub-job). Once that bot is refactored for portability, the relevant pieces will be lifted into this recipe or into a new building block.
