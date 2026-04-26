# automation_building_blocks

A library of reference patterns and deployment recipes for the lab's AI automation tools. **Read-and-copy, not import.** Each block is a small, self-contained example with its own mini-README explaining what it does, what to change when copying, and which tool (if any) it was extracted from.

This is **not a Python package**. There is no top-level `pyproject.toml`. You don't `pip install` this; you read the relevant block and copy what you need into your tool.

## Why "read-and-copy" rather than a shared package

Most reusable patterns at this level are short, opinionated scaffolds rather than algorithms. A shared package locks every consumer to one author's choices and forces a release-management overhead that doesn't pay off when the patterns are 30–80 lines each. Copying is honest: you take responsibility for your version, you can adapt freely, and the original stays untouched as a reference.

When a block grows large enough or stable enough that the duplication cost outweighs the freedom cost, lift it into its own real package. That hasn't happened yet.

## When to extract a new block

Add a block here when **all three** are true:

1. Two or more tools need the pattern (or are about to).
2. The pattern is non-trivial (>~50 lines, or subtle enough that someone would reasonably get it wrong from scratch).
3. It encodes a lab convention worth stabilizing (e.g. how we configure Ollama endpoints, how we wire a Slack listener to an `sbatch` dispatch).

If only one tool needs it, leave it inlined.

## Layout

```
automation_building_blocks/
├── README.md                  # this file
├── INDEX.md                   # one-line catalogue of all blocks
│
├── slack_app_skeleton/        # minimal Slack Bolt app with Socket Mode
│   ├── README.md
│   ├── app.py
│   ├── pyproject.toml
│   └── .env.example
│
└── deployment_recipes/        # how to run a tool on each platform
    ├── README.md
    ├── local_dev.md
    ├── hpc_cron_sbatch.md
    ├── systemd_timer.md
    └── cloud_vm.md
```

## How to use a block

1. Open the block's `README.md` and read the "what to change when copying" section.
2. Copy the block's files into your tool. Keep file names that are referenced from `pyproject.toml` (`app.py` etc.); rename freely otherwise.
3. Leave a one-line attribution comment at the top of any file you took: `# Adapted from automation_building_blocks/<block_name>/`. This is for human readers; nothing depends on it programmatically.
4. Adapt freely. Your copy is yours.

## Non-goals

- Not a package. No `pyproject.toml` at this level.
- Not installed. Not imported. Not on `sys.path`.
- Not stable as ABI. Each block is allowed to drift over time as conventions evolve. Consumers are not expected to track changes.
