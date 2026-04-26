# Cloud VM

> **Status: placeholder.** Will be filled in once a target VM is chosen.

## Candidate hosts

- **Google Cloud Compute Engine** — pay-per-second, generous free tier on small `e2-micro` instances; institutional billing already exists.
- **Sprite** (https://sprites.dev/) — a simpler cloud aimed at hobby / lab-scale projects.
- **On-prem** — would the lab IT consider hosting a dedicated VM?

## What goes here

When a host is chosen, this file should answer:

- Provisioning steps (Terraform/CLI/UI clicks).
- OS image and minimum size.
- How `uv` and Python get installed.
- How the tool gets onto the VM (`git clone --recurse-submodules` of the monorepo? a Docker image? `rsync`?).
- How secrets land on the VM without ever entering git.
- How to reach Ollama: a separate GPU VM? A remote endpoint? A swap to a remote-API LLM?

## Open questions

- Static IP vs. dynamic — does the tool need ingress?
- Cost ceiling per month?
- Backup / disaster-recovery model — what's the RPO/RTO if the VM dies?
- Who has SSH access?
