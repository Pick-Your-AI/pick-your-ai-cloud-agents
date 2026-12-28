# Evidence Gap and Uncertainty Analysis

**Assessment Date:** 2026-12-06
**Scope:** 9 assessed offerings (5 managed agent platforms + 4 SDK/frameworks) × 10 dimensions; managed platforms, SDKs, compute infrastructure, and hosted-tool services classified separately per `docs/platform-comparison-scope.md`.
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
| Session/State | Session management page (agents-session.html) returns 404 | Unverified | Inferred from AWS-01 |
| Orchestration | Orchestration page (agents-orchestration.html) returns 404 | Unverified | Inferred from AWS-01 |
| MCP Transport Details | stdio/HTTP/SSE not specified | Unknown | Preview docs lack transport specifics |
| MCP Protocol Version | Version negotiation not documented | Unknown | Assumes 2026-07-28 but not confirmed |
| Code Interpreter Sandbox | Resource limits, timeout, packages | Unknown | Not publicly documented |
| Cross-Region Invocation | Not supported per docs | Confirmed limitation | Single-region only |
| Long-Term Memory | No native integration | Not Applicable | Requires external store |
| Maintenance Status | Now in maintenance mode (Classic) | Confirmed | No new signups; successor is AgentCore |

### Amazon Bedrock AgentCore (Runtime)

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Harness Multi-Agent Details | Multi-agent patterns not fully documented | Unknown | "Multi-agent via tools" only; Harness is context service |
| Runtime Cold Start Latency | Not documented | Unknown | "Fast cold starts" claimed but no numbers |
| Memory Service Limits | Storage limits, retention max | Unknown | Not publicly documented |
| Gateway Rate Limits | API rate limits for Gateway | Unknown | Not documented |
| Policy Service Maturity | Dogwood/Cedar integration maturity | Unknown | New service |
| Registry Governance Workflow | Publishing/review process details | Unknown | Not documented |
| Payments Protocol Support | x402/MPP adoption status | Unknown | New feature |
| A2A Protocol Implementation | Agent-to-agent via A2A details | Unknown | Referenced but not detailed |
| Service Preview Status | Some services in preview | Partial | Not all services GA |
| Specific Region Availability | Not listed in overview | Unknown | Multi-region claimed, specifics not listed |

### Vertex AI Agent Runtime

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Agent Runtime GA Status | Not confirmed GA for Agent Runtime specifically | Unknown | Deploy docs list it but no GA badge |
| Agent Runtime SLA | Not documented | Unknown | Not in agent-specific docs |
| Cross-Region Deployment | Not specified | Unknown | Vertex AI is regional |
| Agent Runtime Pricing | Not separated from Vertex AI | Unknown | Bundled pricing |
| MCP Protocol Version | Targets 2026-07-28 | Partial | Not explicit about negotiation |

### Azure AI Foundry Agent Service

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Foundry Agent GA | Some features preview | Unknown | Not separated in docs |
| Foundry Agent Pricing | Not separated | Unknown | Bundled with AI services |
| Foundry Agent SLA | Not documented | Unknown | Not in agent-specific docs |
| Cross-Runtime State | Not documented | Unknown | No shared state across runtimes |
| Foundry MCP Support | Not explicitly documented | Unknown | Assumes MAF MCP |
| MCP Protocol Version | Not specified | Unknown | Assumes 2026-07-28 |

### Anthropic Claude Managed Agents (beta)

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Managed Agents GA Timeline | Beta — no timeline | Unknown | Beta status stated |
| Session/State Details | Retention, limits not documented | Unknown | Not in overview |
| MCP Connector Protocol | Version not specified | Unknown | Remote HTTP/SSE only |
| Server Tools Isolation | Guarantees not documented | Unknown | Sandbox details not public |
| ZDR Eligibility | Not eligible except self-hosted | Confirmed | Per Managed Agents overview |
| Fine-Grained IAM | Not available | Unverified | Workspace-level only; ANT-06 admin page 404 |
| OTel/Tracing Export | Not documented | Unknown | Not in overview |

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
| Sessions Page | Sessions page returns 404 | Unverified | Inferred from README |

### Google ADK (Framework)

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Session Restore + MCP | Connections not re-established | Confirmed | Docs explicitly state |
| Ollama Support | Requires `ollama_chat` not `ollama` | Confirmed | Infinite loop risk with plain `ollama` |
| MCP Protocol Version | Targets 2026-07-28 | Partial | Not explicit about negotiation |
| Vertex AI Agent Runtime GA | Not confirmed GA for Agent Runtime specifically | Unknown | Deploy docs don't specify GA status |
| Go/Java/Kotlin SDK Parity | Separate repos, not assessed | Unknown | Python primary |
| Orchestration Page | Workflow page returns 404 | Unverified | Inferred from README |

### Microsoft Agent Framework (MAF)

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| MAF GA/LTS Term | Referenced but not qualified | Unknown | "GA/LTS statement" per docs but no link |
| .NET MCP Transports | stdio only | Confirmed | HTTP/WebSocket not documented |
| Go Preview Timeline | "Public preview" — no dates | Unknown | Transports not documented |
| Checkpoint Backend Details | Not stated | Unknown | "Backends not stated on page" per docs |
| MCP Protocol Version | Not specified | Unknown | Assumes 2026-07-28 |
| Cross-Runtime State | Not documented | Unknown | No shared state across runtimes |

### Anthropic Claude SDK

| Dimension | Gap | Classification | Notes |
|-----------|-----|----------------|-------|
| Managed Runtime | None for SDK loop | Confirmed | Self-hosted only (Managed Agents separate) |
| Native Session Service | Managed Agents only (separate offering) | Confirmed | SDK state remains application-managed |
| Server Tools status | No beta label or beta header on the web_search, web_fetch, code_execution or tool_search pages (checked 2026-12-18) | Documented | Not Python-only; Anthropic-run |
| Server Tools Isolation | Guarantees not documented | Unknown | Sandbox details not public |
| MCP Connector Protocol | Version not specified | Unknown | Remote HTTP/SSE only; no local stdio |
| ZDR + Server Tools | Feature-specific eligibility | Documented | ANT-11 |
| Fine-Grained IAM | Not available | Unverified | Workspace-level only; ANT-06 admin page 404 |
| OTel/Tracing Export | Not documented | Unknown | SDK hooks only |
| Admin API Page | Organizations page returns 404 | Unverified | IAM details remain unverified |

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
| Managed Runtime SLA | AgentCore, Vertex AI, Azure Foundry, Anthropic Managed Agents | Not in agent-specific docs |
| AgentCore Service Maturity | Some services in preview | Production readiness varies |
| Legacy vs Current Platform Confusion | AWS (Classic vs AgentCore) | Documentation ambiguity |
| Classification Boundary Acceptance | Anthropic Managed Agents, Azure Foundry | Boundary gates still open per `docs/platform-comparison-scope.md` |

---

## Evidence Quality Assessment (Corrected)

| Platform | Primary Docs | Vendor Claims | Unverified | Total Entries | Unique URLs |
|----------|--------------|---------------|------------|---------------|-------------|
| Agents for Amazon Bedrock (Classic) | 4/10 | 1/10 | 5/10 | 10 | 9 |
| Amazon Bedrock AgentCore | 13/13 | 0/13 | 0/13 | 13 | 8 |
| OpenAI Agents SDK | 9/10 | 0/10 | 1/10 | 10 | 7 |
| Google ADK (Framework) | 9/10 | 0/10 | 1/10 | 10 | 7 |
| Anthropic (SDK + Managed Agents + Server Tools) | 10/11 | 0/11 | 1/11 | 11 | 6 |
| Microsoft Agent Framework (MAF) / Azure | 10/10 | 0/10 | 0/10 | 10 | 7 |
| **Total** | **55/64** | **1/64** | **8/64** | **64** | **44** |

**Evidence Grade Distribution:**
- Primary documentation: 55/64 (85.9%)
- Vendor claim: 1/64 (1.6%)
- Unverified: 8/64 (12.5%)
- Independent measurement: 0/64 (0.0%)
- Estimate: 0/64 (0.0%)

**Unique Source URLs:** 44

**Note:** Repeated citations from the same authoritative document across multiple dimensions are acceptable practice but must not be represented as independent sources. The 64 evidence entries cite 44 unique URLs. Vertex AI Runtime and Azure AI Foundry share source documentation with Google ADK and MAF respectively, and are not counted as separate evidence entries.

---

## Schema Mapping Uncertainties (PR #6)

| Schema Element | Uncertainty | Platforms Affected |
|----------------|-------------|-------------------|
| `managed_runtime` → `hosting_platform` vs `deployment_target` | T2/T6 owners must decide | AgentCore (Runtime), Vertex AI, Azure Foundry Agent Service, Anthropic Managed Agents |
| `hosted_tool` → `tool` vs `mcp_server` | T4 tools/MCP owners must decide | OpenAI (HostedMCPTool), ADK (McpToolset), Vertex AI, Azure (Hosted MCP), Anthropic (Server Tools), AgentCore (Gateway, Code Interpreter, Browser) |
| `model_offering` acceptance | Needs T1 identity | All (rejected while unknown per PR #6) |
| `session_store` kind mapping | Not a `memory_store` | All (different models per platform) |
| Multiple `managed_runtime` per platform | AgentCore has Harness + Runtime; Azure has Foundry + Container Apps + Functions | AgentCore, Azure |
| Legacy vs current platform distinction | Bedrock Classic vs AgentCore | AWS only |

---

## Research Completeness Assessment

| Dimension | Coverage | Confidence |
|-----------|----------|------------|
| Execution Architecture | 9/9 complete | High |
| Runtime Isolation | 9/9 complete | High |
| Session/State | 9/9 complete | Medium (some Unverified) |
| Tool Execution | 9/9 complete | Medium (Bedrock Classic Unverified) |
| Orchestration | 9/9 complete | Medium (some Unverified) |
| IAM | 9/9 complete | Medium (Anthropic and Bedrock Classic Unverified) |
| Observability | 9/9 complete | Medium (Anthropic, Managed Agents limited) |
| Deployment | 9/9 complete | High |
| Interoperability | 9/9 complete | Medium (MCP details gaps, protocol versions) |
| Limitations | 9/9 complete | High |

**Overall Confidence:** High for confirmed capabilities; Medium for any dimension resting on an Unverified register row (Bedrock Classic session, orchestration, tool execution and IAM; Anthropic IAM), MCP details, AgentCore service maturity, schema mapping decisions, and classification boundary acceptance.

---

## Recommendations for Phase B

1. **Defer record creation** until PR #6 schema decisions resolved
2. **Prioritize AgentCore Runtime, Vertex AI Agent Runtime, Azure AI Foundry Agent Service, Anthropic Managed Agents** — most complete documentation among managed runtimes
3. **Anthropic SDK + MAF** — require schema decisions for `managed_runtime` (none for SDK) and `hosted_tool`
4. **Engage T2/T6 owners** for `managed_runtime` mapping (especially multi-runtime platforms)
5. **Engage T4 tools/MCP owners** for `hosted_tool` mapping
6. **Maintain evidence traceability** — every claim must link to EVIDENCE_REGISTER.md
7. **Clarify legacy vs current** — Bedrock Classic vs AgentCore distinction must be preserved in records
8. **Resolve classification boundary** — Apply `docs/platform-comparison-scope.md` tests to all managed platform candidates; mark unresolved where evidence missing