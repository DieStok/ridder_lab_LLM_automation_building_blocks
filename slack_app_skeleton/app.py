"""Minimal Slack Bolt app with Socket Mode.

Adapted from automation_building_blocks/slack_app_skeleton/.
Copy as the starting point for new lab Slack bots.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler


load_dotenv()

DATA_DIR = Path(os.environ.get("LAB_AI_DATA_DIR", "./data")).resolve()
LOG_DIR = Path(os.environ.get("LAB_AI_LOG_DIR", "./logs")).resolve()
DATA_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)

app = App(token=os.environ["SLACK_BOT_TOKEN"])


@app.command("/hello")
def hello_handler(ack, respond, command):
    ack()
    user = command.get("user_name", "friend")
    respond(f"Hello, {user} — from the lab AI skeleton 👋")


def main() -> None:
    handler = SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"])
    print(f"[slack_app_skeleton] data_dir={DATA_DIR} log_dir={LOG_DIR}")
    print("[slack_app_skeleton] starting Socket Mode handler — Ctrl-C to stop.")
    handler.start()


if __name__ == "__main__":
    main()
