# PatchRunner — Roadmap

## Priority Score: 82/100
Impact: 5.0 | Novelty: 4.0 | Virality: 5.0

> **Note:** This is the highest-risk, highest-demonstrate-value build. Only start AFTER you have AgentScope (replay), ContextForge (context), and RepoEval (evaluation) — otherwise it looks exciting but is hard to trust.

### Prerequisites
- [ ] AgentScope: replay + trace layer
- [ ] ContextForge: repo-aware context packs
- [ ] MCP Shield: security gateway
- [ ] RepoEval: evaluation baseline

### Month 1–3: Foundation
- [ ] GitHub App + webhook handler
- [ ] Isolated workspace creation (Docker)
- [ ] Integration with one agent (OpenHands SDK)
- [ ] Basic policy engine (diff budget, forbidden files)

### Month 3–5: PR Pipeline
- [ ] Draft PR generation with full trace
- [ ] Test execution harness
- [ ] Approval gate before "ready for review"
- [ ] Summary generation (what changed, what's risky)

### Month 5–6: Safety & Governance
- [ ] MCP Shield integration
- [ ] Audit log for all agent actions
- [ ] Hosted runner option

## Effort
- Solo MVP: 4.5–6 PM
- Team of 3: 7–9 PM (~9–12 weeks elapsed)

## Demo Plan
1. Find a `good-first-issue` in a real repo
2. Label it → PatchRunner starts
3. Screen recording: agent working in sandbox
4. Draft PR appears with evidence, trace, tests passing
5. Maintainer reviews → merges
6. Post: "Full label-to-merge pipeline, safely"
