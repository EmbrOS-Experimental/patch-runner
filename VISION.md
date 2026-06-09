# PatchRunner — Vision

## Elevator Pitch
**Label an issue, launch a sandboxed worker, and get back a draft PR** with tests, trace, and approval gates.

## The Problem
OpenHands and SWE-agent prove autonomous issue solving is feasible. The white space is the **maintainer-grade orchestration layer**: policy, test evidence, traceability, approvals, and merge-readiness as first-class artifacts — not a black-box "AI fixed it."

## User Stories
1. Maintainer adds label `agent-fix` or `good-first-bot`
2. PatchRunner creates isolated workspace, loads repo policies + context
3. Runs coding agent, executes tests
4. Returns: draft PR with patch, reasoning trace, evidence, "what changed / what remains risky" summary

## Core Features
- GitHub App webhook triggers (label-based)
- Isolated workspace (Docker / microVM sandbox)
- Policy loading: repo-specific rules, diff budgets, forbidden files
- Agent execution (LangGraph or OpenHands SDK)
- Test execution + evidence capture
- Draft PR generation with full trace
- Approval gate before marking as "ready to review"
- Merge remains human-gated always

## What Makes It Different
- **Ops product, not just an agent**: policy, evidence, traceability are first-class
- **Sandbox-first**: never runs agent code on host
- **Draft PRs only**: never auto-merges
- **Approval gates**: human must approve before PR is reviewable

## Virality Hooks
- "Watch the bot solve a real issue live"
- "Label-to-PR in 12 minutes"
- "AI fixed a good-first issue safely"
- Live demo: label issue, watch agent work, review PR

## License
Apache-2.0

## Monetization
Hosted runners, premium sandbox images, policy packs, enterprise governance, private-repo usage
