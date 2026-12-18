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
| Primary source collection (74 URLs) | 2.5 | 3.0 | Expanded to 9 assessed offerings |
| Evidence register creation | 1.5 | 1.75 | 64 source records |
| Cross-platform capability matrix (10×9) | 2.0 | 2.5 | 9 assessed offerings × 10 dimensions |
| Platform technical assessments (4) | 2.0 | 3.0 | 4 detailed assessments; remaining offerings are matrix-only |
| Gap/uncertainty analysis | 1.0 | 1.25 | Expanded scope |
| Schema mapping & T4 compatibility | 1.0 | 1.5 | 9 assessed offerings + multi-runtime |
| Integration strategy (Phase B) | 0.5 | 0.5 | Updated for 9 assessed offerings |
| **Total Original Allocation** | **10.0** | — | Authorized budget ceiling |
| **Revised Estimated Equivalent Effort** | — | **13.75** | Exceeds budget due to scope expansion |

**Effort Reporting Clarification:**
- **Authorized Budget:** 10.0 hours (allocation ceiling)
- **Estimated Equivalent Engineering Effort:** 13.75 hours (based on deliverable complexity)
- **Actual Measurable Execution Time:** **Unmeasured** (no time-tracking performed)
- **Budget Adherence:** The original 10-hour allocation represents the authorized budget ceiling. The expanded scope (9 assessed offerings vs. the original 5, plus AgentCore separation) resulted in estimated equivalent effort exceeding the budget. Actual execution time was not recorded via time-tracking tool.

---

## Deliverables Produced

| File | Location | Lines | Description |
|------|----------|-------|-------------|
| `EVIDENCE_REGISTER.md` | `research/evidence/` | 170 | 64 evidence entries (48 unique URLs) |
| `CAPABILITY_MATRIX.md` | `research/matrix/` | 420 | 10 dimensions × 9 offerings + schema mapping |
| `GAP_ANALYSIS.md` | `research/matrix/` | 240 | Per-platform gaps, cross-cutting uncertainties |
| `INTEGRATION_STRATEGY.md` | `research/matrix/` | 210 | Phase B plan (deferred) |
| `AGENTS_FOR_AMAZON_BEDROCK_CLASSIC.md` | `research/platforms/` | 251 | Legacy Bedrock assessment |
| `AMAZON_BEDROCK_AGENTCORE.md` | `research/platforms/` | 278 | AgentCore assessment (bounded to Runtime) |
| `ANTHROPIC.md` | `research/platforms/` | 280 | Anthropic assessment (SDK + Managed Agents + Server Tools) |
| `AZURE_AI.md` | `research/platforms/` | 450 | MAF + Azure Foundry Agent Service assessment |
| `RESEARCH_SUMMARY.md` | `research/` | 180 | This summary |

**Total: 9 research documents, ~2,479 lines**

---

## Evidence Inventory Summary (Corrected)

| Metric | Count |
|--------|-------|
| Total evidence entries | 64 |
| Unique source URLs | 48 |
| Primary documentation sources | 55 |
| Vendor claim sources | 1 (AWS-08 Bedrock Agents product page) |
| Unverified sources | 8 (dead/404 pages marked explicitly) |
| Independent measurement | 0 |
| Estimates | 0 |

**Evidence Grade Distribution:**
- Primary documentation: 55/64 (85.9%)
- Vendor claim: 1/64 (1.6%) — AWS-08 Bedrock Agents product page
- Unverified: 8/64 (12.5%) — dead/404 pages marked explicitly
- Independent measurement: 0/64 (0%)
- Estimate: 0/64 (0%)

**Note:** Repeated citations from the same authoritative document across multiple dimensions are acceptable practice but are not counted as independent sources. The 64 evidence entries cite 48 unique URLs. Vertex AI Runtime and Azure AI Foundry share source documentation with Google ADK and MAF respectively, and are not counted as separate evidence entries.

---

## Platforms Assessed (9)

| # | Platform | Type | Evidence Entries |
|---|----------|------|------------------|
| 1 | Agents for Amazon Bedrock (Classic) | Legacy managed service | 10 |
| 2 | Amazon Bedrock AgentCore (Runtime) | Managed agent platform (L6) | 13 |
| 3 | Vertex AI Agent Runtime | Managed agent platform (L6) | 0 (shares ADK sources) |
| 4 | Azure AI Foundry Agent Service | Managed agent platform (L6) | 0 (shares MAF sources) |
| 5 | Anthropic Claude Managed Agents (beta) | Managed agent platform (L6) | 11 (combined with SDK) |
| 6 | OpenAI Agents SDK | Application-operated SDK (L3) | 10 |
| 7 | Google ADK (Framework) | Application-operated framework (L3) | 10 |
| 8 | Microsoft Agent Framework (MAF) | Application-operated SDK (L3) | 10 |
| 9 | Anthropic Claude SDK | Application-operated SDK (L3) | 11 (combined with Managed Agents) |

**Total evidence entries: 64 (Vertex AI Runtime, Azure Foundry, and Anthropic Managed Agents share sources with ADK, MAF, and Anthropic SDK respectively)**

---

## Key Findings

### Architectural Distinctions

| Category | Platforms |
|----------|-----------|
| **Dedicated Managed Agent Runtimes (L6)** | Amazon Bedrock AgentCore (Runtime), Vertex AI Agent Runtime, Azure AI Foundry Agent Service, Anthropic Claude Managed Agents (beta) |
| **Legacy Managed Service** | Agents for Amazon Bedrock (Classic) — maintenance mode |
| **General-Purpose Managed Compute** | Cloud Run, GKE, Azure Container Apps, Azure Functions, AKS |
| **Application-Operated SDKs/Frameworks (L3)** | OpenAI Agents SDK, Google ADK, Microsoft Agent Framework, Anthropic Claude SDK |
| **Provider-Hosted Tool Execution** | OpenAI HostedMCPTool, Anthropic server tools (beta), AgentCore Gateway/Code Interpreter/Browser, MAF Hosted MCP tools |

### Critical Distinctions

| Platform | Dedicated Managed Runtime | Native Session Service | MCP Support |
|----------|---------------------------|------------------------|-------------|
| Bedrock Classic | ✅ Bedrock Agents (Legacy) | ✅ Native | Preview (unverified) |
| Bedrock AgentCore (Runtime) | ✅ Runtime | ✅ Memory service | Gateway + A2A |
| Vertex AI Agent Runtime | ✅ Vertex AI Agent Runtime | ✅ SessionService | Full (via ADK) |
| Azure AI Foundry Agent Service | ✅ AI Foundry Agent Service | ⚠️ App-defined | Full (via MAF) |
| Anthropic Managed Agents (beta) | ✅ Managed Agents (beta) | ✅ Managed sessions | Connector only |
| OpenAI Agents SDK | ❌ None | ✅ Sessions + Redis | Full (stdio/HTTP/SSE) |
| Google ADK | ❌ None (framework) | ✅ SessionService | Full (stdio/SSE/HTTP) |
| MAF | ❌ None | ⚠️ Checkpoints only | .NET stdio only |
| Anthropic SDK | ❌ None | ❌ App-managed | Connector only (remote) |

### Schema Mapping Readiness
- PR #6 provisional schema can accommodate all 9 platforms
- **6 schema decisions required** from maintainers before Phase B:
  1. `managed_runtime` → `hosting_platform` vs `deployment_target`
  2. `hosted_tool` → `tool` vs `mcp_server`
  3. `model_offering` acceptance criteria
  4. Multiple `managed_runtime` per platform (AgentCore: Runtime; Azure: Foundry Agent Service + Container Apps + Functions)
  5. Legacy vs current platform distinction (Bedrock Classic vs AgentCore)
  5. Separate `vendor_platform` records for MAF vs Azure AI Foundry Agent Service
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
| Classification boundary acceptance | Medium | Scope disputes | Apply `docs/platform-comparison-scope.md` tests; mark unresolved |

---

## Next Actions (Phase B Trigger)

**Required from maintainers:**
1. Confirm target schema version and branch
2. Resolve `managed_runtime` → `hosting_platform` vs `deployment_target`
3. Resolve `hosted_tool` → `tool` vs `mcp_server`
4. Confirm `model_offering` acceptance criteria
5. Decide multi-runtime handling (separate elements per runtime)
6. Decide legacy vs current platform distinction
7. Apply `docs/platform-comparison-scope.md` classification tests to all candidates

**Upon confirmation:**
- Phase B: 11.0 hours for 8 records + validation + PR (exceeds 10-hour budget)
- Total project: ~24.75 hours across two phases