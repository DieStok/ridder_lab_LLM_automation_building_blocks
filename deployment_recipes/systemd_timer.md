# systemd timer

> **Status: placeholder.** Will be filled in when the lab stands up a small VM that hosts a long-running listener.

## When this recipe applies

A tool that:

- Runs a long-lived foreground process (Slack Socket Mode listener, HTTP server, scheduler).
- Periodically wakes up and does small work (`run_once`).
- Has tight enough bounds on memory/CPU that a small always-on VM is cheaper than burning HPC slots.

## Sketch

Two systemd units per tool:

- `<tool>.service` — `Type=simple`, runs `uv run python -m <tool>.serve`.
- `<tool>.timer` — `OnCalendar=*:0/10` (every 10 min), triggers a oneshot service that runs `uv run python -m <tool>.run_once`.

Both read `LAB_AI_DATA_DIR` and `LAB_AI_LOG_DIR` from the unit's `Environment=` lines. Logs go to the systemd journal (`journalctl -u <tool>.service -f`).

## TODO

- [ ] Pick a target VM (Google Cloud, Sprite, on-prem, ...).
- [ ] Decide per-user vs. shared install model.
- [ ] Decide whether `uv`-managed `.venv/` lives under `/opt/lab_ai/<tool>/` or under the running user's home.
- [ ] Add a worked example with concrete unit files.
