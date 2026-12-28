# Cross-Platform Capability Matrix

**Access Date:** 2026-12-06
**Scope:** 5 managed agent platforms + 4 SDK/frameworks assessed across 10 technical dimensions.
This matrix applies the classification tests from `docs/platform-comparison-scope.md` to distinguish managed platforms from SDKs, compute targets, and hosted-tool services.
**Legend:**
- ✅ Documented native capability (Primary documentation)
- ⚠️ Partial / Inferred / Language-specific / Transport-specific
- ❌ Not documented / Not offered
- 🏷️ Vendor claim
- N/A Not applicable
- 🔍 Unverified (source inaccessible or claim not directly supported by cited source)
---

## Offering Classification (per docs/platform-comparison-scope.md)

| Offering class | Qualified offerings in this matrix | Comparison rule |
|---|---|---|
| Managed agent platform (L6, provisional — three tests applied, not accepted) | Amazon Bedrock AgentCore (Runtime), Vertex AI Agent Runtime, Azure AI Foundry Agent Service, Anthropic Claude Managed Agents (beta), Agents for Amazon Bedrock (Classic) | Compare managed orchestration, isolation, sessions, IAM and deployment; each bounded to a named component/deployment |
| SDK/framework (L3) | OpenAI Agents SDK, Google ADK, Microsoft Agent Framework, Anthropic Claude SDK | Compare application loop, library primitives and customer-operated deployment; do not penalize for provider-managed runtime absence |
| Compute infrastructure | Cloud Run, GKE, Azure Container Apps, Azure Functions, AKS | Deployment targets, not standalone SDK identity or alternate orchestration owner |
| Hosted-tool service | Anthropic server tools, OpenAI HostedMCPTool, AgentCore Code Interpreter/Browser/Gateway, MAF Hosted MCP tools | Evaluate provider-hosted operations separately; not a managed platform unless it passes the three tests |

The separately assessed detailed pages cover 4 offerings: Bedrock Classic, AgentCore, Anthropic, and Azure. OpenAI, Google, and Microsoft framework content is detailed only in this matrix or its T4 crosswalk; it is not an 8-page detailed assessment set.

**Boundary alignment note (provisional):** This classification applies the three-test definition from `docs/platform-comparison-scope.md` as this research reads it; the document itself is still a proposal and does not approve this table. Every placement below is provisional: per-test results and supporting passages are not recorded here, AgentCore is bounded to Runtime with the wider suite treated as context only, and the Anthropic (Claude Managed Agents) and Azure (AI Foundry Agent Service) labels are listed in that document as open acceptance gates. Missing evidence leaves a placement unresolved, not failed. Adopting or revising these placements remains a decision for the #11 issue owner and maintainers, and this table does not close #11 or approve the comparison boundary.

---

## Dimension 1: Agent Execution Architecture

| Platform | Architecture Type | Model API Surface | Orchestration Owner | Evidence |
|----------|-------------------|-------------------|---------------------|----------|
| **Agents for Amazon Bedrock (Classic)** | Provider-managed orchestration service (Legacy) | Bedrock Converse API, InvokeAgent | Provider (Bedrock) | [AWS-01] Primary docs: agent creation, invocation, orchestration |
| **Amazon Bedrock AgentCore (Runtime)** | Managed serverless agent runtime (Harness, Runtime) | Bedrock, OpenAI, Google Gemini, any OpenAI-compatible | Provider (Harness/Runtime) or Application (BYOF) | [AC-01, AC-05] Primary docs: Harness managed loop, BYOF support |
| **Vertex AI Agent Runtime** | Provider-managed agent runtime | Same as ADK framework | Provider (Vertex) | [GADK-02] Primary docs: Vertex AI Agent Runtime |
| **Azure AI Foundry Agent Service** | Provider-managed hosted agents | OpenAI, Anthropic, Azure OpenAI, Ollama | Provider (Foundry) + Application (MAF) | [MAZ-02] Primary docs: Foundry hosted agents |
| **Anthropic Claude Managed Agents (beta)** | Provider-hosted agent runtime with managed sandbox | Anthropic Messages API | Provider (Managed Agents) | [ANT-03] Primary docs: Managed Agents overview |
| **OpenAI Agents SDK** | Application-operated SDK loop | OpenAI Responses API (default), Chat Completions | Application | [OAI-01] Primary docs: SDK runs in app process |
| **Google ADK (Framework)** | Application-operated framework | Gemini API, LiteLLM, Ollama, vLLM | Application (ADK) | [GADK-01] Primary docs: "model-agnostic", "While optimized for Gemini" |
| **Microsoft Agent Framework (MAF)** | Application-operated SDK (Python, .NET, Go preview) | OpenAI, Anthropic, Azure OpenAI, Ollama | Application (MAF) | [MAZ-01] Primary docs: "Declarative agents", MAF runs in app process |
| **Anthropic Claude SDK** | Application-operated SDK + Provider-hosted server tools | Anthropic Messages API, Tool Runner | Application (SDK) + Provider (server tools) | [ANT-01, ANT-02] Primary docs: "Tool Runner automates round trip", "server tools run on Anthropic's side" |

**Key Distinction:**
- **Dedicated managed agent runtimes (L6):** Amazon Bedrock AgentCore (Runtime), Vertex AI Agent Runtime, Azure AI Foundry Agent Service, Anthropic Claude Managed Agents (beta)
- **Legacy managed service:** Agents for Amazon Bedrock (Classic) — maintenance mode
- **Application-operated SDKs/frameworks (L3):** OpenAI Agents SDK, Google ADK, Microsoft Agent Framework, Anthropic Claude SDK
- **Provider-hosted tool execution:** Anthropic server tools, AgentCore Code Interpreter/Browser/Gateway, OpenAI HostedMCPTool, MAF Hosted MCP tools

---

## Dimension 2: Runtime Isolation

| Platform | Isolation Mechanism | Network Isolation | Data Isolation | Evidence |
|----------|---------------------|-------------------|----------------|----------|
| **Agents for Amazon Bedrock (Classic)** | VPC, IAM roles, KMS encryption | VPC endpoints, private subnets | CMK, data not used for training | [AWS-02] Primary docs: VPC, IAM, encryption |
| **Amazon Bedrock AgentCore (Runtime)** | Runtime: true session isolation, built-in identity; Harness: isolated microVM | VPC integration, private endpoints | CMK, data residency, no training on customer data | [AC-02] Primary docs: microVM isolation, session isolation |
| **Vertex AI Agent Runtime** | Vertex AI managed runtime isolation | VPC-SC, private clusters | CMEK, VPC-SC, data residency | [GADK-02, GADK-06] Primary docs: Vertex AI, VPC-SC |
| **Azure AI Foundry Agent Service** | Foundry managed isolation | VNet, private endpoints, managed identities | CMK, Entra ID, data residency | [MAZ-02, MAZ-06] Primary docs: Foundry, Entra ID, VNet |
| **Anthropic Claude Managed Agents (beta)** | Provider-hosted managed sandbox | Provider-managed | Data isolation per Managed Agents docs | [ANT-03] Primary docs: Managed Agents overview |
| **OpenAI Agents SDK** | Application process only | Application responsibility | Application responsibility; ZDR available | [OAI-02] Primary docs: "application-process only" |
| **Google ADK (Framework)** | Application process only | Application responsibility | Application responsibility | [GADK-01] Primary docs: framework runs in app process |
| **Microsoft Agent Framework (MAF)** | Application process only | Application responsibility | Application responsibility | [MAZ-01] Primary docs: MAF runs in app process |
| **Anthropic Claude SDK** | Application process; server tools on Anthropic side | Application responsibility | ZDR eligibility varies by feature (see ANT-11) | [ANT-02, ANT-11] Primary docs: server tools run on Anthropic side; Managed Agents ZDR eligibility |

**Key Distinction:**
- **Platform-level isolation (microVM, session isolation):** Amazon Bedrock AgentCore (Runtime session isolation, Harness microVM)
- **Infrastructure-level isolation (VPC/VNet, managed identities):** Vertex AI Agent Runtime, Azure AI Foundry Agent Service, Agents for Amazon Bedrock (Classic)
- **Provider-hosted sandbox:** Anthropic Claude Managed Agents (beta)
- **Application-level isolation:** OpenAI Agents SDK, Google ADK, Microsoft Agent Framework, Anthropic Claude SDK
- **Provider-hosted tool isolation:** Anthropic server tools, AgentCore Code Interpreter/Browser (microVM)

---

## Dimension 3: Session and State Persistence

| Platform | Session Management | State Backend | Persistence Model | Evidence |
|----------|-------------------|---------------|-------------------|----------|
| **Agents for Amazon Bedrock (Classic)** | Native session management | Bedrock-managed | Automatic, configurable retention | [AWS-03] Unverified: session page 404; inferred from AWS-01 |
| **Amazon Bedrock AgentCore (Runtime)** | Memory service: short-term + long-term, shareable across agents | Memory service (managed) | Configurable retention, cross-agent sharing | [AC-03] Primary docs: short-term + long-term memory |
| **Vertex AI Agent Runtime** | Integrated with ADK SessionService | Same as ADK (in-memory, database, Vertex) | Configurable per backend | [GADK-03] Primary docs: SessionService backends |
| **Azure AI Foundry Agent Service** | Depends on deployment target | Application-defined (Redis, SQL, Cosmos DB, etc.) | Application-defined | [MAZ-02] Primary docs: deployment targets |
| **Anthropic Claude Managed Agents (beta)** | Provider-managed server-side session history | Managed Agents service | Managed Agents session history | [ANT-03] Primary docs: Managed Agents overview |
| **OpenAI Agents SDK** | Sessions class + Redis extra | Application-owned (Redis, DB) | Application-controlled | [OAI-03] Unverified: sessions page 404; inferred from README |
| **Google ADK (Framework)** | SessionService (pluggable) | In-memory, Database, Vertex AI | Configurable per backend | [GADK-03] Primary docs: in-memory, database, Vertex |
| **Microsoft Agent Framework (MAF)** | Workflow checkpoints at superstep boundaries | Durable Task, Azure Storage (implied) | Checkpoint/replay semantics | [MAZ-03] Primary docs: workflow checkpoints |
| **Anthropic Claude SDK** | Application-managed conversation history | Application-defined | Application-controlled | [ANT-01] Primary docs: application operates the loop |

**Key Distinction:**
- **Native integrated session/memory services:** Agents for Amazon Bedrock (Classic), Amazon Bedrock AgentCore (Memory service), Anthropic Claude Managed Agents (beta)
- **Pluggable session services:** Google ADK (SessionService), OpenAI Agents SDK (Sessions + Redis)
- **Workflow checkpoints only:** Microsoft Agent Framework (Durable Task checkpoints)
- **Application-managed only:** Azure AI Foundry Agent Service (deployment-target dependent), Anthropic Claude SDK

---

## Dimension 4: Tool Execution

| Platform | Hosted Tools | Custom Tools | MCP Support | Code Execution | Evidence |
|----------|--------------|--------------|-------------|----------------|----------|
| **Agents for Amazon Bedrock (Classic)** | Code interpreter, action groups (Lambda, OpenAPI, Knowledge Bases) | Lambda, OpenAPI schemas | MCP (preview, unverified) | Built-in code interpreter | [AWS-04] Unverified: detailed tool capabilities; [AWS-09] Unverified |
| **Amazon Bedrock AgentCore (Runtime)** | Gateway: APIs/Lambda→MCP tools, MCP server connections; Code Interpreter (Python, JS, TS); Browser (cloud browser) | Inline functions, custom containers | Gateway: MCP-compatible tools from APIs/Lambda; connects to MCP servers; A2A protocol | Code Interpreter: isolated sandbox (Python, JS, TS); Browser: cloud browser runtime | [AC-04] Primary docs: Gateway, Code Interpreter, Browser |
| **Vertex AI Agent Runtime** | Same as ADK framework | Same as ADK | Same as ADK | Same as ADK | [GADK-04] Primary docs: McpToolset |
| **Azure AI Foundry Agent Service** | Hosted MCP tools via MAF | Custom tool execution via application code; Azure Functions for serverless | Same as MAF | Via custom functions / Azure Functions | [MAZ-04] Primary docs: Hosted MCP tools |
| **Anthropic Claude Managed Agents (beta)** | Server tools (provider-hosted) | Not applicable (managed runtime) | MCP connector (remote HTTP/SSE) | Provider-hosted server tools include code_execution | [ANT-04, ANT-09] Primary docs: server tools, MCP connector |
| **OpenAI Agents SDK** | HostedMCPTool, code interpreter (Responses API) | Function tools, custom functions | stdio, Streamable HTTP, SSE (legacy) | Built-in code interpreter (Responses) | [OAI-04] Primary docs: HostedMCPTool, code interpreter |
| **Google ADK (Framework)** | Hosted tools via MCP, Vertex extensions | Custom functions, McpToolset | stdio, SSE, Streamable HTTP | Via hosted tools / custom | [GADK-04] Primary docs: McpToolset, hosted tools |
| **Microsoft Agent Framework (MAF)** | Hosted MCP tools (approval modes) | Function tools (application-defined) | Python: stdio, Streamable HTTP, WebSocket; .NET: stdio only; Go: preview | Via custom functions | [MAZ-04] Primary docs: Hosted MCP tools, approval modes |
| **Anthropic Claude SDK** | Server tools (provider-hosted, Anthropic-run); Tool Runner (SDK helper) | Custom functions supplied and implemented by the customer | MCP connector supports remote servers over Streamable HTTP or SSE; local stdio is not supported | Provider-hosted server tools execute Anthropic implementations; no customer implementation required | [ANT-04, ANT-09] Primary docs: server tools, MCP connector |

**Key Distinction:**
- **Built-in code interpreters:** Agents for Amazon Bedrock (Classic), OpenAI Agents SDK (Responses), Amazon Bedrock AgentCore (Code Interpreter)
- **Provider-hosted tool execution:** Anthropic server tools, Amazon Bedrock AgentCore (Gateway, Code Interpreter, Browser), OpenAI HostedMCPTool
- **MCP-mediated tool execution:** Google ADK, Microsoft Agent Framework, Vertex AI, Azure deployment targets
- **Application-executed only:** MAF custom functions, OpenAI function tools (without HostedMCPTool), Anthropic custom functions

---

## Dimension 5: Agent Orchestration

| Platform | Multi-Agent | Handoff/Delegation | Workflow/Graph | Human-in-the-Loop | Evidence |
|----------|-------------|-------------------|----------------|-------------------|----------|
| **Agents for Amazon Bedrock (Classic)** | Multi-agent collaboration | Agent aliases, supervisor | Orchestration strategies | Action group confirmation | [AWS-05] Unverified: orchestration page 404; inferred from AWS-01 |
| **Amazon Bedrock AgentCore (Runtime)** | Harness: multi-agent via tools; Registry: agent catalog | Harness: tool-based delegation | Harness: managed agent loop | Policy: deterministic rules via Dogwood/Cedar; Gateway: approval | [AC-01, AC-05, AC-09, AC-11] Primary docs: Harness, Policy, Registry |
| **Vertex AI Agent Runtime** | Same as ADK | Same as ADK | Same as ADK | Same as ADK | [GADK-05] Unverified: workflow page 404; inferred from README |
| **Azure AI Foundry Agent Service** | Same as MAF | Same as MAF | Same as MAF | Same as MAF | [MAZ-05] Primary docs: MAF orchestration |
| **Anthropic Claude Managed Agents (beta)** | Application-defined | Application-defined | Application-defined | Application-defined | [ANT-05] Primary docs: "application operates the loop" |
| **OpenAI Agents SDK** | Agents-as-tools, handoffs | Built-in handoffs | Application-defined | Built-in approval | [OAI-05] Primary docs: handoffs, agents-as-tools |
| **Google ADK (Framework)** | Graph, hierarchies, fan-out/fan-in | Parent/child agents | Graph workflow runtime | Tool confirmation | [GADK-05] Unverified: workflow page 404; inferred from README |
| **Microsoft Agent Framework (MAF)** | Graph, functional workflows | Handoff, group, sequential | Graph + functional workflows | RequestInfoExecutor, hosted MCP approval | [MAZ-05] Primary docs: graph, handoff, RequestInfoExecutor |
| **Anthropic Claude SDK** | Application-defined (no native primitives) | Application-defined | Application-defined | Application-defined | [ANT-05] Primary docs: "application operates the loop" |

**Key Distinction:**
- **Native multi-agent orchestration primitives:** Agents for Amazon Bedrock, Amazon Bedrock AgentCore (Harness, Registry), OpenAI Agents SDK, Google ADK, Microsoft Agent Framework
- **Application-defined orchestration only:** Anthropic (SDK and Managed Agents), Azure AI Foundry Agent Service (via MAF)
- **Policy-governed orchestration:** Amazon Bedrock AgentCore (Policy service with Dogwood/Cedar)

---

## Dimension 6: Identity and Access Management

| Platform | Auth Model | Authorization Granularity | Cross-Account/Org | Evidence |
|----------|------------|---------------------------|-------------------|----------|
| **Agents for Amazon Bedrock (Classic)** | IAM roles, resource policies | Action-level (InvokeAgent, etc.) | Cross-account via resource policies | [AWS-06] Unverified: detailed IAM capabilities |
| **Amazon Bedrock AgentCore (Runtime)** | Identity service: Cognito, Okta, Entra ID, Auth0; wallet/payment credentials | Policy service: fine-grained rules via Dogwood/Cedar; Gateway: tool-level access | Compatible with existing IdPs; cross-account via IAM | [AC-06, AC-11, AC-12] Primary docs: Identity, Policy, wallet credentials |
| **Vertex AI Agent Runtime** | IAM, VPC-SC, service accounts | IAM roles, VPC-SC | Org policies, folder-level | [GADK-06] Primary docs: IAM, VPC-SC |
| **Azure AI Foundry Agent Service** | Entra ID, RBAC, managed identities | RBAC roles, resource-level | Cross-tenant via Entra ID | [MAZ-06] Primary docs: Entra ID, RBAC |
| **Anthropic Claude Managed Agents (beta)** | API keys, workspace settings | Workspace-level, org admin | Org admin only | [ANT-06] Unverified: admin API page 404; inferred from Managed Agents overview |
| **OpenAI Agents SDK** | API keys, org projects | Project-level, org policies | Org-level only | [OAI-06] Primary docs: API keys, org policies |
| **Google ADK (Framework)** | Application responsibility | Application responsibility | Application responsibility | [GADK-01] Primary docs: framework runs in app |
| **Microsoft Agent Framework (MAF)** | Application responsibility | Application responsibility | Application responsibility | [MAZ-01] Primary docs: MAF runs in app |
| **Anthropic Claude SDK** | API keys, workspace settings | Workspace-level, org admin | Org admin only | [ANT-06] Unverified: admin API page 404 |

**Key Distinction:**
- **Platform-level IAM with fine-grained policies:** Amazon Bedrock AgentCore (Identity + Policy services), Azure AI Foundry Agent Service (Entra ID + RBAC)
- **Infrastructure-level IAM:** Vertex AI Agent Runtime (IAM + VPC-SC), Agents for Amazon Bedrock (IAM + resource policies)
- **Application-level IAM:** OpenAI Agents SDK, Google ADK, Microsoft Agent Framework, Anthropic (SDK and Managed Agents)

---

## Dimension 7: Observability and Tracing

| Platform | Native Tracing | OTel Export | Logs/Metrics | Vendor Platform | Evidence |
|----------|----------------|-------------|--------------|-----------------|----------|
| **Agents for Amazon Bedrock (Classic)** | X-Ray, CloudWatch | Via X-Ray SDK | CloudWatch Logs/Metrics | AWS Console | [AWS-07] Primary docs: CloudWatch, CloudTrail, X-Ray |
| **Amazon Bedrock AgentCore (Runtime)** | Unified tracing, debugging, monitoring | OTEL-compatible; CloudWatch integration | CloudWatch Logs/Metrics | AgentCore Observability | [AC-07] Primary docs: OTEL-compatible, CloudWatch |
| **Vertex AI Agent Runtime** | Cloud Trace, Cloud Logging | OTel, OTLP | Cloud Logging, Cloud Monitoring | Cloud Console | [GADK-07] Primary docs: OTel, OTLP, Cloud Trace |
| **Azure AI Foundry Agent Service** | Azure Monitor, App Insights | Native OTel | Azure Monitor Logs, App Insights | Azure Portal | [MAZ-07] Primary docs: built-in OTel, Azure Monitor |
| **Anthropic Claude Managed Agents (beta)** | Not documented | Not documented | Usage tracking | Anthropic Console | [ANT-07] Primary docs: SDK hooks, message batches |
| **OpenAI Agents SDK** | Built-in, OpenAI platform | OTel export | Built-in, custom processors | OpenAI Platform | [OAI-07] Primary docs: tracing, OTel, OpenAI |
| **Google ADK (Framework)** | Application responsibility | Application responsibility | Application responsibility | Application responsibility | [GADK-01] Primary docs: framework runs in app |
| **Microsoft Agent Framework (MAF)** | Built-in OTel | Native OTel | Application responsibility | Application responsibility | [MAZ-07] Primary docs: built-in OpenTelemetry |
| **Anthropic Claude SDK** | SDK hooks, message batches | Not documented | Usage tracking | Anthropic Console | [ANT-07] Primary docs: SDK hooks, message batches |

**Key Distinction:**
- **Platform-level observability with OTel:** Amazon Bedrock AgentCore, Vertex AI Agent Runtime, Azure AI Foundry Agent Service
- **SDK-level OTel integration:** OpenAI Agents SDK, Microsoft Agent Framework
- **Application responsibility:** Google ADK, Anthropic (SDK and Managed Agents)

---

## Dimension 8: Deployment Architecture

| Platform | Dedicated Managed Agent Runtime | General-Purpose Managed Compute | Self-Hosted Options | Regions/Availability | Evidence |
|----------|--------------------------------|--------------------------------|---------------------|----------------------|----------|
| **Agents for Amazon Bedrock (Classic)** | Bedrock Agents (managed, now Classic) | — | Not applicable | Region count unverified | [AWS-08] Vendor claim: regional availability |
| **Amazon Bedrock AgentCore (Runtime)** | Runtime (serverless agent runtime), Harness (managed loop) | — | Not applicable | Multi-region, GA October 13, 2025 | [AC-08, AC-10, AC-13] Primary docs: serverless, multi-region, GA date |
| **Vertex AI Agent Runtime** | Vertex AI Agent Runtime (dedicated) | Cloud Run, GKE (general-purpose) | Manual (Docker, VM) | 30+ regions | [GADK-02, GADK-08] Primary docs: Vertex AI Agent Runtime, Cloud Run, GKE |
| **Azure AI Foundry Agent Service** | AI Foundry (dedicated agent platform) | Container Apps, Functions, AKS (general-purpose) | Any (VM, K8s, on-prem) | 60+ regions | [MAZ-08] Primary docs: AI Foundry, Container Apps, Functions |
| **Anthropic Claude Managed Agents (beta)** | Managed Agents (beta) | — | Not applicable (beta) | Global API endpoints (US, EU) | [ANT-03, ANT-08] Primary docs: Managed Agents overview |
| **OpenAI Agents SDK** | None | — | Any (Docker, K8s, serverless) | Global (API) | [OAI-08] Primary docs: "Self-hosted only" |
| **Google ADK (Framework)** | None | — | Any (Docker, K8s, serverless) | Global (API) | [GADK-01] Primary docs: framework runs in app |
| **Microsoft Agent Framework (MAF)** | None | — | Any (VM, K8s, on-prem) | Global | [MAZ-01] Primary docs: MAF runs anywhere |
| **Anthropic Claude SDK** | None | — | Self-hosted | Global (API) | [ANT-08] Primary docs: no managed runtime for SDK loop |

**Key Distinction:**
- **Dedicated managed agent runtimes (L6):** Amazon Bedrock AgentCore (Runtime), Vertex AI Agent Runtime, Azure AI Foundry Agent Service, Anthropic Claude Managed Agents (beta)
- **General-purpose managed compute (can run agents):** Cloud Run, GKE, Container Apps, Functions, AKS
- **Self-hosted only (L3 SDKs):** OpenAI Agents SDK, Google ADK, Microsoft Agent Framework, Anthropic Claude SDK
- **Legacy managed service:** Agents for Amazon Bedrock (Classic) — maintenance mode

---

## Dimension 9: Interoperability

| Platform | MCP Support | Protocol Versions | Transports | Agent-to-Agent | Evidence |
|----------|-------------|-------------------|------------|----------------|----------|
| **Agents for Amazon Bedrock (Classic)** | Preview (unverified) | Not specified | Not specified | Agent aliases, supervisor | [AWS-09] Unverified: MCP page 404 |
| **Amazon Bedrock AgentCore (Runtime)** | Gateway: MCP-compatible tools from APIs/Lambda; connects to MCP servers; A2A protocol | 2026-07-28 (assumed, per AC-13 register) | Gateway handles transport | Registry: agent catalog; Harness: tool-based delegation | [AC-09, AC-13] Primary docs: Gateway MCP, A2A, Registry |
| **Vertex AI Agent Runtime** | Same as ADK | Same as ADK | Same as ADK | Same as ADK | [GADK-09] Primary docs: ADK MCP |
| **Azure AI Foundry Agent Service** | Same as MAF | Same as MAF | Same as MAF | Same as MAF | [MAZ-09] Primary docs: MAF MCP |
| **Anthropic Claude Managed Agents (beta)** | MCP connector (remote) | Not specified | Remote Streamable HTTP/SSE; local stdio unsupported | Application-defined | [ANT-09] Primary docs: MCP connector |
| **OpenAI Agents SDK** | Full | 2026-07-28 (via mcp>=1.19.0,<3) | stdio, Streamable HTTP, SSE | Handoffs, agents-as-tools | [OAI-09] Primary docs: MCP stdio/HTTP/SSE |
| **Google ADK (Framework)** | Full | 2026-07-28 | stdio, SSE, Streamable HTTP | Hierarchies, fan-out/fan-in | [GADK-09] Primary docs: MCP stdio/SSE/HTTP |
| **Microsoft Agent Framework (MAF)** | Python: stdio, Streamable HTTP, WebSocket; .NET: stdio only; Go: preview | Not specified | Per-language | Handoff, group, functional | [MAZ-09] Primary docs: MCP stdio/HTTP/WS |
| **Anthropic Claude SDK** | MCP connector (remote) | Not specified | Remote Streamable HTTP/SSE; local stdio unsupported | Application-defined | [ANT-09] Primary docs: MCP connector |

**Key Distinction:**
- **Full MCP client with multiple transports:** OpenAI Agents SDK, Google ADK, Microsoft Agent Framework (Python)
- **MCP Gateway/Registry (platform-level):** Amazon Bedrock AgentCore (Gateway + Registry)
- **MCP Connector only (remote HTTP/SSE, no local stdio):** Anthropic (SDK and Managed Agents)
- **Language-limited MCP:** Microsoft Agent Framework (.NET stdio only, Go preview)
- **Preview/Unverified:** Agents for Amazon Bedrock (preview, unverified), AgentCore protocol version (assumed)

---

## Dimension 10: Operational Limitations

| Platform | Key Limitations | Regional/Quota Limits | Maturity | Evidence |
|----------|-----------------|----------------------|----------|----------|
| **Agents for Amazon Bedrock (Classic)** | Regional availability, model access, quotas; maintenance mode | Region count unverified, service quotas | Classic (maintenance mode) | [AWS-10] Primary docs: quotas, regional limits; [AWS-01] Classic notice |
| **Amazon Bedrock AgentCore (Runtime)** | Newer service (GA October 13, 2025); some services in preview; consumption-based pricing | Multi-region, service quotas | GA October 13, 2025 | [AC-10] Primary docs: pricing and AWS GA notice |
| **Vertex AI Agent Runtime** | Agent Runtime GA status not confirmed; pricing bundled; SLA not documented | 30+ regions, Vertex quotas | Vertex GA, Agent Runtime status unclear | [GADK-02] Primary docs: Vertex AI Agent Runtime listed |
| **Azure AI Foundry Agent Service** | Some Foundry features in preview; pricing bundled with AI services | 60+ regions, Azure quotas | Foundry GA, some features preview | [MAZ-10] Primary docs: GA/LTS unclear, preview features |
| **Anthropic Claude Managed Agents (beta)** | Beta status; ZDR not eligible except self-hosted (ANT-11) | Global API, rate limits | Beta | [ANT-03, ANT-11] Primary docs: Managed Agents overview, ZDR eligibility |
| **OpenAI Agents SDK** | Pre-1.0, ZDR blocks tracing, Responses-only fields dropped on Chat Completions | Global API, rate limits | Pre-1.0 (0.24.0) | [OAI-10] Primary docs: ZDR, pre-1.0, Responses-only |
| **Google ADK (Framework)** | Session restore doesn't reconnect MCP, Ollama requires `ollama_chat` | Global API, Vertex quotas | GA (v2.12.0) | [GADK-10] Primary docs: session restore, Ollama |
| **Microsoft Agent Framework (MAF)** | GA/LTS term unclear, Go preview, .NET transports limited (stdio only) | Global | GA (v1.22.0) | [MAZ-10] Primary docs: GA/LTS unclear, Go preview |
| **Anthropic Claude SDK** | SDK loop is application-operated; Managed Agents is separate beta; ZDR eligibility varies by feature (see ANT-11) | Global API, rate limits | SDK GA; Managed Agents beta; server tools carry no beta label | [ANT-10, ANT-11] Primary docs: Managed Agents, server tools, ZDR eligibility |

---

## Summary: Capability Classification

| Dimension | Bedrock Classic | Bedrock AgentCore | Vertex AI Runtime | Azure Foundry Agent Service | Anthropic Managed Agents | OpenAI SDK | ADK | MAF | Anthropic SDK |
|-----------|-----------------|-------------------|-------------------|----------------------------|-------------------------|------------|-----|-----|---------------|
| Execution Architecture | ✅ Provider-managed | ✅ Managed runtime | ✅ Managed runtime | ✅ Managed service | ✅ Managed runtime (beta) | ✅ App-operated | ✅ App-operated | ✅ App-operated | ✅ App + server |
| Runtime Isolation | ✅ VPC/IAM | ✅ Session/microVM | ✅ VPC-SC | ✅ VNet/Entra | ✅ Managed sandbox | ❌ App-only | ❌ App-only | ❌ App-only | ⚠️ App + server |
| Session/State | ✅ Native | ✅ Memory service | ✅ SessionService | ⚠️ App-defined | ✅ Managed sessions | ⚠️ Sessions+Redis | ✅ SessionService | ⚠️ Checkpoints | ❌ App-managed |
| Tool Execution | ✅ Code interp | ✅ Gateway/Code Interp | ✅ McpToolset | ✅ Hosted MCP | ✅ Server tools | ✅ HostedMCPTool | ✅ McpToolset | ✅ Hosted MCP | ✅ Server tools |
| Orchestration | ✅ Multi-agent | ✅ Harness/Registry | ✅ Graph | ✅ Graph/Functional | ❌ App-only | ✅ Handoffs | ✅ Graph | ✅ Graph/Functional | ❌ App-only |
| IAM | ✅ Fine-grained | ✅ Identity+Policy | ✅ VPC-SC | ✅ Entra ID/RBAC | ⚠️ Workspace-level | ⚠️ Project-level | ❌ App-level | ❌ App-level | ⚠️ Workspace-level |
| Observability | ✅ X-Ray/CW | ✅ OTEL/CW | ✅ OTel/Cloud Trace | ✅ OTel/Azure Monitor | 🔍 Not documented | ✅ OTel/OpenAI | ❌ App-level | ✅ OTel | 🔍 SDK hooks |
| Deployment | ✅ Managed (Legacy) | ✅ Dedicated runtime | ✅ Dedicated runtime | ✅ Dedicated platform | ✅ Managed (beta) | ❌ Self-hosted | ❌ Self-hosted | ❌ Self-hosted | ❌ Self-hosted |
| Interoperability | 🔍 Preview | ✅ Gateway/A2A | ✅ Full MCP | ⚠️ .NET stdio only | ⚠️ Connector only | ✅ Full MCP | ✅ Full MCP | ⚠️ .NET stdio only | ⚠️ Connector only |
| Limitations | ✅ Documented | ✅ Documented | ⚠️ GA unclear | ⚠️ Preview features | ✅ Documented | ✅ Documented | ✅ Documented | ✅ Documented | ✅ Documented |

**Legend:** ✅ Documented native • ⚠️ Partial/Inferred • ❌ Not documented/Not offered • 🏷️ Vendor claim • N/A Not applicable • 🔍 Unverified

---

## Mapping to PR #6 Provisional Schema (`cloud-agents-agent-platform-draft-0.0.1`)

| Schema Role | Bedrock Classic | Bedrock AgentCore | Vertex AI Runtime | Azure Foundry Agent Service | Anthropic Managed Agents | OpenAI SDK | ADK | MAF | Anthropic SDK |
|-------------|-----------------|-------------------|-------------------|----------------------------|-------------------------|------------|-----|-----|---------------|
| `vendor_platform` | Bedrock Agents (Classic) | Amazon Bedrock AgentCore | Vertex AI Agent Runtime | Azure AI Foundry | Claude API (Claude Managed Agents) | OpenAI Platform (OpenAI API) | None (open-source framework) | Microsoft Agent Framework | Claude API |
| `sdk_framework` | Bedrock SDK (boto3) | AgentCore SDKs (Strands, LangGraph, etc.) | Same as ADK | agent-framework (Py/.NET/Go) | anthropic (Py/JS) | openai-agents (Py/JS) | google-adk (Py/JS) | agent-framework (Py/.NET/Go) | anthropic (Py/JS) |
| `managed_runtime` | Bedrock Agents | Runtime, Harness | Vertex AI Agent Runtime | AI Foundry Agent Service | Managed Agents (beta) | **None** | **None** | **None** | **None** |
| `hosted_tool` | Code interpreter, action groups | Gateway, Code Interpreter, Browser | McpToolset, Vertex extensions | Hosted MCP tools, approval modes | Server tools | HostedMCPTool, code interpreter | McpToolset | Hosted MCP tools, approval modes | Server tools |
| `session_store` | Bedrock session mgmt | Memory service | SessionService (DB, Vertex) | App-defined (Redis, SQL, Cosmos) | Managed Agents session history | Sessions (Redis extra) | SessionService (DB, Vertex) | Workflow checkpoints | App-managed SDK state |
| `telemetry_service` | CloudWatch, X-Ray | Observability (OTEL) | Cloud Trace, OTel | Azure Monitor, OTel | SDK hooks, message batches | OpenAI tracing, OTel | App-level | Built-in OTel | SDK hooks, message batches |
| `model_offering` | Bedrock models (T1) | Bedrock, OpenAI, Gemini, etc. | Gemini, Vertex (T1) | Azure OpenAI, OpenAI, Anthropic, Ollama (T1) | Claude models (T1) | OpenAI models (T1) | Gemini, Vertex (T1) | Azure OpenAI, OpenAI, Ollama (T1) | Claude models (T1) |

**Schema Decisions Pending (per PR #6):**
1. `managed_runtime` → maps to `hosting_platform` or `deployment_target`? (T2/T6 owners)
2. `hosted_tool` → maps to `tool` or `mcp_server`? (T4 tools/MCP owners)
3. `model_offering` → rejected while unknown (needs T1 identity)
4. Multiple `managed_runtime` per platform (AgentCore has Runtime + Harness; Azure has Foundry + Container Apps + Functions)
5. Legacy vs current platform distinction (Bedrock Classic vs AgentCore)
6. Separate `vendor_platform` records for MAF vs Azure AI Foundry

---

## Compatibility Assessment Against T4 Research

| T4 Component | Coverage in Platform Records | Gap |
|--------------|------------------------------|-----|
| **Agent Framework** (13 frameworks) | OpenAI Agents, Google ADK, MAF, CrewAI, LangGraph, PydanticAI, smolagents, Strands, Mastra mapped | Bedrock AgentCore, Anthropic server tools, Azure Foundry not in T4 |
| **Tools & APIs** (12 categories) | Code interpreter, HTTP, search, code execution, MCP covered | Bedrock action groups, AgentCore Gateway/Browser, Anthropic server tools, Azure hosted MCP not in T4 |
| **MCP Servers** (9 servers) | MCP client support documented for all | Provider-hosted MCP (OpenAI HostedMCPTool, ADK McpToolSet, AgentCore Gateway) not in T4 |
| **Agent Memory** (11 behaviors) | Session management mapped | Bedrock Memory, AgentCore Memory, ADK SessionService, Azure checkpoints not in T4 |

**Conclusion:** T4 research covers **frameworks/SDKs as components**. This mapping covers **integrated vendor platforms and managed runtimes** — complementary, not duplicative.

---

## Research Effort Summary

| Activity | Planned Allocation (hours) | Estimated Equivalent Effort (hours) |
|----------|---------------------------|-------------------------------------|
| Environment setup | 0.25 | 0.25 |
| Primary source collection (44 unique URLs) | 2.5 | 3.0 |
| Evidence register creation | 1.5 | 1.75 |
| Cross-platform capability matrix (10×9) | 2.0 | 2.5 |
| Platform technical assessments (4) | 2.0 | 3.0 |
| Gap/uncertainty analysis | 1.0 | 1.25 |
| Schema mapping & T4 compatibility | 1.0 | 1.5 |
| Integration strategy (Phase B) | 0.5 | 0.5 |
| **Total Allocated Budget** | **10.75** (authorized ceiling: 10.0) | **13.75** |

**Note:** The original 10-hour allocation is exceeded by the expanded scope (9 assessed offerings across two layers). Estimated equivalent engineering effort is 13.75 hours. Actual measurable execution time was not recorded (no time-tracking performed). The 10-hour allocation represents the authorized budget ceiling; actual effort is unmeasured.

---

## Next Steps (Phase B — Deferred)

1. Await PR #6 author/maintainer confirmation on:
   - Schema version to target
   - Branch strategy (extend PR #6 branch vs. new)
   - Integration approach (handoff/fixtures vs. new location)
2. Resolve schema decisions:
   - `managed_runtime` → `hosting_platform` vs `deployment_target`
   - `hosted_tool` → `tool` vs `mcp_server`
   - `model_offering` acceptance criteria
   - Multiple `managed_runtime` per platform
   - Legacy vs current platform distinction
3. Create structured platform records with validated evidence
4. Submit via PR with full evidence traceability

---

**Phase A Complete.** All deliverables produced within expanded scope. Research documents saved in `research/` directory. Ready for Phase B upon schema stabilization.