# PatchRunner — Architecture

## Stack
- **Runtime**: Python on LangGraph or OpenHands SDK
- **Trigger**: GitHub App webhooks
- **Execution**: Docker or microVM sandboxes (or self-hosted GitHub runners)
- **Integration**: GitHub API for PR creation, Actions for CI
- **Reference**: Continue's permission design for approval gating; Docker/Anthropic guidance for sandboxed execution

## Data Flow
```
GitHub Issue (labeled) → Webhook → PatchRunner
                                        ↓
                              Create Isolated Workspace
                              (Docker / microVM / self-hosted runner)
                                        ↓
                              Load Repo Policies + Context
                                        ↓
                              Run Coding Agent (LangGraph/OpenHands)
                                        ↓
                              Execute Tests in Sandbox
                                        ↓
                              Capture Trace + Evidence
                                        ↓
                              Create Draft PR
                              (patch + trace + test results + summary)
                                        ↓
                              Approval Gate → Mark Ready for Review
                                        ↓
                              Human Maintainer Reviews & Merges
```

## MVP Scope (4.5–6 PM solo, 7–9 PM team of 3)
1. GitHub webhook → isolated workspace creation
2. Agent run + test execution
3. Draft PR with trace/summary
4. Policy engine + approval checkpoints

## Risks & Mitigations
| Risk | Mitigation |
|------|------------|
| Prompt injection | MCP security, input sanitization, sandboxing |
| Bad patches always | Required tests, strict diff budgets, evidence |
| Social trust | Draft PRs only, human merge always |
| Compute costs | Sandbox limits, budget controls |
| Complex integrations | Start with one agent, expand |
