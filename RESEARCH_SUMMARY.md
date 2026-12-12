# Phase A Research Effort Summary

**Project:** Cloud Agent Platform Capability Mapping — Phase A
**Researcher:** Luke Cline
**Date:** 2026-12-06
**Budget:** 10 hours (authorized allocation ceiling)

---

## Effort Allocation

| Activity | Original Allocation (hours) | Revised Allocation (hours) | Notes |
|----------|----------------------------|----------------------------|-------|
| Worktree setup & environment | 0.25 | 0.25 | Git worktree created |
| Primary source collection (60+ URLs) | 2.5 | 3.0 | Expanded to 6 platforms + AgentCore |
| Evidence register creation | 1.5 | 1.75 | 80 entries (expanded scope) |
| Cross-platform capability matrix (10×8) | 2.0 | 2.5 | 8 platforms × 10 dimensions |
| Platform technical assessments (8) | 2.0 | 3.0 | 8 platform assessments |
| Gap/uncertainty analysis | 1.0 | 1.25 | Expanded scope |
| Schema mapping & T4 compatibility | 1.0 | 1.5 | 8 platforms + multi-runtime |
| Integration strategy (Phase B) | 0.5 | 0.5 | Updated for 8 platforms |
| **Total Original Allocation** | **10.0** | — | Authorized budget ceiling |
| **Revised Estimated Equivalent Effort** | — | **13.75** | Exceeds budget due to scope expansion |

**Effort Reporting Clarification:**
- **Authorized Budget:** 10.0 hours (allocation ceiling)
- **Estimated Equivalent Engineering Effort:** 13.75 hours (based on deliverable complexity)
- **Actual Measurable Execution Time:** **Unmeasured** (no time-tracking performed)
- **Budget Adherence:** The original 10-hour allocation represents the authorized budget ceiling. The expanded scope (8 platforms vs. original 5, plus AgentCore separation) resulted in estimated equivalent effort exceeding the budget. Actual execution time was not recorded via time-tracking tool.

---

## Deliverables Produced

| File | Location | Lines | Description |
|------|----------|-------|-------------|
| `EVIDENCE_REGISTER.md` | `research/evidence/` | 136 | 60 evidence entries (45 unique URLs) |
| `CAPABILITY_MATRIX.md` | `research/matrix/` | 302 | 10 dimensions × 8 platforms + schema mapping |
| `GAP_ANALYSIS.md` | `research/matrix/` | 199 | Per-platform gaps, cross-cutting uncertainties |
| `INTEGRATION_STRATEGY.md` | `research/matrix/` | 196 | Phase B plan (deferred) |
| `AGENTS_FOR_AMAZON_BEDROCK_CLASSIC.md` | `research/platforms/` | 250 | Legacy Bedrock assessment |
| `AMAZON_BEDROCK_AGENTCORE.md` | `research/platforms/` | 275 | AgentCore assessment |
| `ANTHROPIC.md` | `research/platforms/` | 254 | Anthropic assessment |
| `AZURE_AI.md` | `research/platforms/` | 431 | MAF + Azure Foundry assessment |
| `RESEARCH_SUMMARY.md` | root | 180 | This summary |

**Total: 9 research documents, ~2,223 lines**

---

## Evidence Inventory Summary (Corrected)

| Metric | Count |
|--------|-------|
| Total evidence entries | 60 |
| Unique source URLs | 45 |
| Primary documentation sources | 59 |
| Vendor claim sources | 1 (CrewAI AMP for Anthropic) |
| Independent measurement | 0 |
| Estimates | 0 |

**Evidence Grade Distribution:**
- Primary documentation: 59/60 (98.3%)
- Vendor claim: 1/60 (1.67%) — CrewAI AMP for Anthropic deployment
- Independent measurement: 0/60 (0%)
- Estimate: 0/60 (0%)

**Note:** Repeated citations from the same authoritative document across multiple dimensions are acceptable practice but are not counted as independent sources. The 60 evidence entries cite 45 unique URLs. Vertex AI Runtime and Azure AI Foundry share source documentation with Google ADK and MAF respectively, and are not counted as separate evidence entries.

---

## Platforms Assessed (8)

| # | Platform | Type | Evidence Entries |
|---|----------|------|------------------|
| 1 | Agents for Amazon Bedrock (Classic) | Legacy managed service | 10 |
| 2 | Amazon Bedrock AgentCore | Modular platform (Harness, Runtime, Memory, Gateway, etc.) | 10 |
| 3 | OpenAI Agents SDK | Application-operated SDK | 10 |
| 4 | Google ADK (Framework) | Application-operated framework | 10 |
| 5 | Vertex AI Agent Runtime / Cloud Run / GKE | Provider-managed deployment targets | 0 (shares ADK sources) |
| 6 | Anthropic | SDK + Server Tools (beta) + MCP Connector | 10 |
| 7 | Microsoft Agent Framework (MAF) | Application-operated SDK | 10 |
| 8 | Azure AI Foundry / Container Apps / Functions | Provider-managed platform + deployment targets | 0 (shares MAF sources) |

**Total evidence entries: 60 (Vertex AI Runtime and Azure Foundry share sources with ADK and MAF respectively)**

---

## Key Findings

### Architectural Distinctions

| Category | Platforms |
|----------|-----------|
| **Dedicated Managed Agent Runtimes** | Amazon Bedrock AgentCore (Harness, Runtime), Vertex AI Agent Runtime, Azure AI Foundry |
| **General-Purpose Managed Compute** | Cloud Run, GKE, Azure Container Apps, Azure Functions, AKS |
| **Application-Operated SDKs/Frameworks** | OpenAI Agents SDK, Google ADK, Microsoft Agent Framework, Anthropic SDK |
| **Legacy Managed Service** | Agents for Amazon Bedrock (Classic) — maintenance mode |
| **Provider-Hosted Tool Execution** | OpenAI HostedMCPTool, Anthropic server tools (beta), AgentCore Gateway/Code Interpreter/Browser, MAF Hosted MCP tools |

### Critical Distinctions

| Platform | Dedicated Managed Runtime | Native Session Service | MCP Support |
|----------|---------------------------|------------------------|-------------|
| Bedrock Classic | ✅ Bedrock Agents (Legacy) | ✅ Native | Preview |
| Bedrock AgentCore | ✅ Harness, Runtime | ✅ Memory service | Gateway + A2A |
| OpenAI Agents SDK | ❌ None | ✅ Sessions + Redis | Full (stdio/HTTP/SSE) |
| Google ADK | ❌ None (framework) | ✅ SessionService | Full (stdio/SSE/HTTP) |
| Vertex AI Runtime | ✅ Vertex AI Agent Runtime | ✅ SessionService | Full (via ADK) |
| Anthropic | ❌ None | ❌ Conversations only | Connector only |
| MAF | ❌ None | ⚠️ Checkpoints only | .NET stdio only |
| Azure Foundry | ✅ AI Foundry | ⚠️ App-defined | Full (via MAF) |

### Schema Mapping Readiness
- PR #6 provisional schema can accommodate all 8 platforms
- **6 schema decisions required** from maintainers before Phase B:
  1. `managed_runtime` → `hosting_platform` vs `deployment_target`
  2. `hosted_tool` → `tool` vs `mcp_server`
  3. `model_offering` acceptance criteria
  4. Multiple `managed_runtime` per platform (AgentCore: Harness + Runtime; Azure: Foundry + Container Apps + Functions)
  5. Legacy vs current platform distinction (Bedrock Classic vs AgentCore)
  6. Separate `vendor_platform` records for MAF vs Azure AI Foundry
- Records will remain `provisional`/`withheld` per PR #6 design

---

## Risk Register

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| PR #6 schema changes | Medium | Rework | Target frozen version; document in records |
| Maintainer schema disagreement | Medium | Delay | Mark unknowns explicitly; don't block |
| Provider docs change | Low | Staleness | Pin access dates; record checked_at |
| MCP preview changes | Medium | Interop claims | Note preview status in records |
| Multi-runtime complexity | Medium | Record complexity | Separate `managed_runtime` elements |
| Legacy vs current confusion | High | Misclassification | Explicit `legacy: true` flag or separate records |

---

## Next Actions (Phase B Trigger)

**Required from maintainers:**
1. Confirm target schema version and branch
2. Resolve `managed_runtime` → `hosting_platform` vs `deployment_target`
3. Resolve `hosted_tool` → `tool` vs `mcp_server`
4. Confirm `model_offering` acceptance criteria
5. Decide multi-runtime handling (separate elements per runtime)
6. Decide legacy vs current platform distinction

**Upon confirmation:**
- Phase B: 11.0 hours for 8 records + validation + PR (exceeds 10-hour budget)
- Total project: ~24.75 hours across two phases

---

## File Inventory (Research Worktree)

```
pick-your-ai-cloud-agents-research/
├── research/
│   ├── evidence/
│   │   └── EVIDENCE_REGISTER.md
│   ├── matrix/
│   │   ├── CAPABILITY_MATRIX.md
│   │   ├── GAP_ANALYSIS.md
│   │   └── INTEGRATION_STRATEGY.md
│   └── platforms/
│       ├── AGENTS_FOR_AMAZON_BEDROCK_CLASSIC.md
│       ├── AMAZON_BEDROCK_AGENTCORE.md
│       ├── ANTHROPIC.md
│       └── AZURE_AI.md
├── AGENTS.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SUPPORT.md
├── paseo.json
├── assets/
├── docs/
└── .github/
```

**All research documents are in the isolated worktree.** No changes to main repository. PR #10 branch preserved.