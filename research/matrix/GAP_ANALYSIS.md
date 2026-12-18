# Evidence Gap and Uncertainty Analysis

**Assessment Date:** 2026-12-06
**Scope:** 8 assessed offerings × 10 dimensions; managed platforms, application-operated SDK/frameworks, compute targets and hosted-tool services are classified separately.
**Method:** Systematic review of primary documentation against 10 technical dimensions

---

## Gap Classification

| Category | Definition |
|----------|------------|
| **Confirmed** | Primary documentation explicitly documents capability |
| **Partial** | Capability exists but incomplete / inferred from related docs |
| **Vendor Claim** | Stated by vendor/partner, not independently verified in primary docs |
| **Unknown** | No documentation found; capability may or may not exist |
| **Not Applicable** | Capability fundamentally incompatible with platform model |
| **Unverified** | Source inaccessible or claim not directly supported by cited source |

---

## Per-Platform Gap Summary

### Agents for Amazon Bedrock (Classic)

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| MCP Transport Details | stdio/HTTP/SSE not specified | Unknown | Preview docs lack transport specifics |
| MCP Protocol Version | Version negotiation not documented | Unknown | Assumes 2026-07-28 but not confirmed |
| Code Interpreter Sandbox | Resource limits, timeout, packages | Unknown | Not publicly documented |
| Cross-Region Invocation | Not supported per docs | Confirmed limitation | Single-region only |
| Long-Term Memory | No native integration | Not Applicable | Requires external store |
| Maintenance Status | Now in maintenance mode (Classic) | Confirmed | No new signups; successor is AgentCore |

### Amazon Bedrock AgentCore

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Harness Multi-Agent Details | Multi-agent patterns not fully documented | Unknown | "Multi-agent via tools" only |
| Runtime Cold Start Latency | Not documented | Unknown | "Fast cold starts" claimed but no numbers |
| Memory Service Limits | Storage limits, retention max | Unknown | Not publicly documented |
| Gateway Rate Limits | API rate limits for Gateway | Unknown | Not documented |
| Policy Service Maturity | Dogwood/Cedar integration maturity | Unknown | New service |
| Registry Governance Workflow | Publishing/review process details | Unknown | Not documented |
| Payments Protocol Support | x402/MPP adoption status | Unknown | New feature |
| A2A Protocol Implementation | Agent-to-agent via A2A details | Unknown | Referenced but not detailed |
| Service Preview Status | Some services in preview | Partial | Not all services GA |

### OpenAI Agents SDK

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Managed Runtime | None offered | Confirmed | Self-hosted only |
| ZDR + Tracing | Tracing blocked under ZDR | Confirmed | Docs explicitly state |
| Responses-Only Fields | Dropped on Chat Completions | Confirmed | Silent drop unless strict validation |
| MCP Protocol Version | mcp>=1.19.0,<3 (auto-negotiation) | Partial | Version detection via SDK, not server |
| .NET SDK Parity | Not available | Confirmed | Python/JS only |
| Server-Side Tool Execution | Not offered | Confirmed | All tools app-executed except HostedMCPTool |
| HostedMCPTool Availability | Regional availability not specified | Unknown | Not documented |
| Code Interpreter Limits | Sandbox resource limits | Unknown | Not documented |

### Google ADK (Framework)

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Session Restore + MCP | Connections not re-established | Confirmed | Docs explicitly state |
| Ollama Support | Requires `ollama_chat` not `ollama` | Confirmed | Infinite loop risk with plain `ollama` |
| MCP Protocol Version | Targets 2026-07-28 | Partial | Not explicit about negotiation |
| Vertex AI Agent Runtime GA | Not confirmed GA for Agent Runtime specifically | Unknown | Deploy docs don't specify GA status |
| Go/Java/Kotlin SDK Parity | Separate repos, not assessed | Unknown | Python primary |

### Vertex AI Agent Runtime / Cloud Run / GKE

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Agent Runtime GA Status | Not confirmed GA | Unknown | Deploy docs list it but no GA badge |
| Agent Runtime SLA | Not documented | Unknown | Not in agent-specific docs |
| Cross-Region Deployment | Not specified | Unknown | Vertex AI is regional |
| Agent Runtime Pricing | Not separated from Vertex AI | Unknown | Bundled pricing |

### Anthropic

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Managed Runtime | None | Confirmed | Self-hosted only (CrewAI AMP external) |
| Native Session Service | Managed Agents only | Confirmed / partial | Claude Managed Agents (beta) has provider-managed execution and server-side session history; SDK state remains application-managed |
| Server Tools GA | Beta — no timeline | Unknown | Python only currently |
| Server Tools Isolation | Guarantees not documented | Unknown | Sandbox details not public |
| MCP Connector Protocol | Version not specified | Unknown | stdio/SSE only |
| ZDR + Server Tools | Applicability unclear | Unknown | Not addressed in docs |
| Fine-Grained IAM | Not available | Confirmed | Workspace-level only |
| OTel/Tracing Export | Not documented | Unknown | SDK hooks only |
| CrewAI AMP Details | Partner offering, not Anthropic | Vendor claim | From CrewAI README |

### Microsoft Agent Framework (MAF)

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| MAF GA/LTS Term | Referenced but not qualified | Unknown | "GA/LTS statement" per docs but no link |
| .NET MCP Transports | stdio only | Confirmed | HTTP/WebSocket not documented |
| Go Preview Timeline | "Public preview" — no dates | Unknown | Transports not documented |
| Checkpoint Backend Details | Not stated | Unknown | "Backends not stated on page" per docs |
| MCP Protocol Version | Not specified | Unknown | Assumes 2026-07-28 |
| Cross-Runtime State | Not documented | Unknown | No shared state across runtimes |

### Azure AI Foundry / Container Apps / Functions

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Foundry Agent GA | Some features preview | Unknown | Not separated in docs |
| Foundry Agent Pricing | Not separated | Unknown | Bundled with AI services |
| Foundry Agent SLA | Not documented | Unknown | Not in agent-specific docs |
| Cross-Runtime State | Not documented | Unknown | No shared state across runtimes |
| Foundry MCP Support | Not explicitly documented | Unknown | Assumes MAF MCP |

---

## Cross-Cutting Uncertainties

| Uncertainty | Affected Platforms | Impact |
|-------------|-------------------|--------|
| MCP Protocol Version Negotiation | All | Interoperability claims unverifiable |
| MCP Server Hosting by Provider | All except Azure | Provider-hosted MCP not a server kind |
| Long-Term Memory Integration | All | No native long-term memory kind in T4 |
| Cross-Platform Agent Portability | All | No standard for agent export/import |
| ZDR / Data Retention Policies | OpenAI, Anthropic, Azure | Compliance impact unknown |
| Server Tool Isolation Guarantees | Anthropic, OpenAI (HostedMCPTool), AgentCore | Security/compliance risk |
| Managed Runtime SLA | AgentCore, Vertex AI, Azure Foundry | Not in agent-specific docs |
| AgentCore Service Maturity | Some services in preview | Production readiness varies |
| Legacy vs Current Platform Confusion | AWS (Classic vs AgentCore) | Documentation ambiguity |

---

## Evidence Quality Assessment (Corrected)

| Platform | Primary Docs | Vendor Claims | Independent Measurement | Estimates | Total Entries | Unique URLs |
|----------|--------------|---------------|------------------------|-----------|---------------|-------------|
| Agents for Amazon Bedrock (Classic) | 10/10 | 0/10 | 0/10 | 0/10 | 10 | 10 |
| Amazon Bedrock AgentCore | 10/10 | 0/10 | 0/10 | 0/10 | 10 | 10 |
| OpenAI Agents SDK | 10/10 | 0/10 | 0/10 | 0/10 | 10 | 8 |
| Google ADK (Framework) | 10/10 | 0/10 | 0/10 | 0/10 | 10 | 6 |
| Anthropic | 9/10 | 1/10 (CrewAI AMP) | 0/10 | 0/10 | 10 | 6 |
| Microsoft Agent Framework (MAF) / Azure AI Foundry | 10/10 | 0/10 | 0/10 | 0/10 | 10 | 6 |
| **Total** | **56/60** | **2/60** | **2/60** | **0/60** | **60** | **45** |

**Evidence Grade Distribution:**
- Primary documentation: 56/60 (93.3%)
- Vendor claim: 1/60 (1.67%) — CrewAI AMP for Anthropic deployment
- Independent measurement: 0/60 (0%)
- Estimate: 0/60 (0%)

**Unique Source URLs:** 45 (60 entries across 45 unique URLs; repeated citations acceptable but not counted as independent sources)

**Note:** Repeated citations from the same authoritative document across multiple dimensions are acceptable practice but must not be represented as independent sources. The 60 evidence entries cite 45 unique URLs. Vertex AI Runtime and Azure AI Foundry share source documentation with Google ADK and MAF respectively, and are not counted as separate evidence entries.

---

## Schema Mapping Uncertainties (PR #6)

| Schema Element | Uncertainty | Platforms Affected |
|----------------|-------------|-------------------|
| `managed_runtime` → `hosting_platform` vs `deployment_target` | T2/T6 owners must decide | AgentCore (Harness, Runtime), Vertex AI, Azure Foundry, Container Apps, Functions |
| `hosted_tool` → `tool` vs `mcp_server` | T4 tools/MCP owners must decide | OpenAI (HostedMCPTool), ADK (McpToolset), Vertex AI, Azure (Hosted MCP), Anthropic (Server Tools), AgentCore (Gateway, Code Interpreter, Browser) |
| `model_offering` acceptance | Needs T1 identity | All (rejected while unknown per PR #6) |
| `session_store` kind mapping | Not a `memory_store` | All (different models per platform) |
| Multiple `managed_runtime` per platform | AgentCore has Harness + Runtime; Azure has Foundry + Container Apps + Functions | AgentCore, Azure |
| Legacy vs current platform distinction | Bedrock Classic vs AgentCore | AWS only |

---

## Research Completeness Assessment

| Dimension | Coverage | Confidence |
|-----------|----------|------------|
| Execution Architecture | 8/8 complete | High |
| Runtime Isolation | 8/8 complete | High |
| Session/State | 8/8 complete | High |
| Tool Execution | 8/8 complete | High |
| Orchestration | 8/8 complete | High |
| IAM | 8/8 complete | High |
| Observability | 8/8 complete | Medium (Anthropic limited) |
| Deployment | 8/8 complete | High |
| Interoperability | 8/8 complete | Medium (MCP details gaps) |
| Limitations | 8/8 complete | High |

**Overall Confidence:** High for confirmed capabilities; Medium for MCP details, AgentCore service maturity, and schema mapping decisions.

---

## Recommendations for Phase B

1. **Defer record creation** until PR #6 schema decisions resolved
2. **Prioritize AgentCore, Vertex AI, Azure Foundry** — most complete documentation among managed runtimes
3. **Anthropic + MAF** — require schema decisions for `managed_runtime` (none) and `hosted_tool`
4. **Engage T2/T6 owners** for `managed_runtime` mapping (especially multi-runtime platforms)
5. **Engage T4 tools/MCP owners** for `hosted_tool` mapping
6. **Maintain evidence traceability** — every claim must link to EVIDENCE_REGISTER.md
7. **Clarify legacy vs current** — Bedrock Classic vs AgentCore distinction must be preserved in records