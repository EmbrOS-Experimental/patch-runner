<div align="center">

# 🛠️ PatchRunner

**Maintainer-Grade Orchestration for Autonomous Issue Solving**

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-brightgreen.svg)](https://python.org)
[![Ops](https://img.shields.io/badge/ops-autonomous-blue.svg)](https://patchrunner.io)

*From Label to PR in 12 minutes — Safely.*

[Features](#features) • [Quick Start](#quick-start) • [How it Works](#how-it-works) • [Sandbox Safety](#sandbox-safety) • [Evidence & Trace](#evidence--trace)

</div>

---

## The Problem

Autonomous agents (OpenHands, SWE-agent) can solve real-world GitHub issues. But for a maintainer, they are a **black box**.
- How do you know the agent didn't just delete a security check?
- What tests did it run? Did it add new ones?
- How can you see its "thought process" without reading thousands of lines of logs?
- Is it safe to run agent code on your host machine?

Maintaining an autonomous pipeline requires **Ops**, not just an agent.

## The Solution

PatchRunner is the **maintainer's orchestration layer** for autonomous coding. It handles the "dirty work" of sandboxing, policy enforcement, test verification, and evidence collection. It turns a black-box agent run into a **transparent, reviewable Draft PR**.

```bash
# Label an issue 'agent-fix'
# PatchRunner:
# 1. Spins up isolated Docker sandbox
# 2. Injects repo policies and context
# 3. Runs coding agent (OpenHands / SWE-agent)
# 4. Verifies fix with new & existing tests
# 5. Opens Draft PR with full reasoning trace & evidence
```

## Features

| Feature | Description |
|---------|-------------|
| 🏗️ **Isolated Sandboxing** | Runs all agent code in ephemeral Docker or MicroVM environments |
| 📋 **Policy Enforcement** | Repo-specific rules: forbidden files, diff budgets, style guides |
| 🕵️ **Full Traceability** | Every agent action and thought is captured in a structured timeline |
| 🧪 **Evidence Capture** | Automated test results and coverage delta attached to the PR |
| 🛡️ **Human Approval Gate** | No auto-merges. Human review of the "Evidence Report" is mandatory |
| 🔌 **Agent Agnostic** | Supports OpenHands SDK, LangGraph, and custom agent wrappers |

## Quick Start

### 1. Install

```bash
pip install patch-runner
```

### 2. Configure your Repo

Create a `patchrunner.yaml` in your repo:

```yaml
sandbox:
  image: python:3.11-slim
  timeout: 15m
policies:
  diff_budget: 200 lines
  forbidden_files: [".github/workflows/*", "LICENSE"]
  required_tests: ["tests/smoke_test.py"]
```

### 3. Start the Orchestrator

```bash
patchrunner serve
```

## How it Works

1. **Trigger**: Responds to a GitHub label (e.g., `agent-fix`) or CLI command.
2. **Setup**: Clones the repo into a fresh, isolated Docker container.
3. **Execution**: Hands over control to the coding agent, monitoring for policy violations.
4. **Verification**: Once the agent is done, PatchRunner runs the test suite and generates a coverage report.
5. **Delivery**: Formats the agent's internal "thought trace" into a readable PR description and opens the PR.

## Sandbox Safety

PatchRunner's primary goal is **Safety**. It uses an ephemeral sandbox for every run. The agent never has access to your host environment, and networking is strictly controlled to prevent data exfiltration.

## Evidence & Trace

A PatchRunner PR isn't just a diff. It includes:
- **The Trace**: A step-by-step log of what the agent thought and did.
- **The Evidence**: A summary of which tests passed, which failed, and how code coverage changed.
- **The Reasoning**: A human-readable summary of *why* the agent made the changes it did.

## Built By

PatchRunner is part of the [EmbrOS](https://embros.xyz) toolkit for AI developers.

---

<div align="center">

**Scale your maintenance with trust. ⭐**

[🌐 embros.xyz](https://embros.xyz)

</div>

---

🐦 Follow on X: [@probert_mihai](https://x.com/probert_mihai)
