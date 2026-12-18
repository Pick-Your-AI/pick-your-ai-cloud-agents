# Microsoft Azure AI Agent Platform — Technical Assessment

**Platform:** Microsoft Azure AI Agent Platform (comprising Microsoft Agent Framework + Azure AI Foundry Agent Service + Container Apps + Functions)
**Assessment Date:** 2026-12-06
**Primary Sources:** Microsoft Learn, GitHub MAF repo, Azure docs (accessed 2026-12-06)
**Evidence Grade:** Primary documentation / Unverified

---

## Platform Composition

This assessment covers **three distinct architectural layers**:

| Layer | Component | Type | Primary Sources |
|-------|-----------|------|-----------------|
| **Application-Operated SDK** | Microsoft Agent Framework (MAF) | Framework/SDK | [MAZ-01, MAZ-03, MAZ-04, MAZ-05, MAZ-07, MAZ-09, MAZ-10] |
| **Managed Agent Platform (L6)** | Azure AI Foundry Agent Service | Dedicated managed agent platform | [MAZ-02, MAZ-06, MAZ-08] |
| **Compute Infrastructure** | Azure Container Apps, Azure Functions, AKS | Deployment targets | [MAZ-02, MAZ-08] |

**Assessment Date:** 2026-12-06
**Primary Sources:** Microsoft Learn, GitHub MAF repo, Azure docs (accessed 2026-12-06)
**Evidence Grade:** Primary documentation

---

## 1. Agent Execution Architecture

### Microsoft Agent Framework (MAF) — Application-Operated SDK

**Type:** Application-operated SDK (Python, .NET, Go preview)

**Architecture:**
- Declarative agents with RAG, CodeAct capabilities
- Application runs orchestration loop using MAF SDK
- Model provider abstraction: OpenAI, Anthropic, Azure OpenAI, Ollama
- Extensible via provider abstraction

**Model API Surface:**
- OpenAI (Azure OpenAI, public OpenAI)
- Anthropic (via Azure Marketplace)
- Azure OpenAI (primary)
- Ollama (local)

**Orchestration Owner:** Application (MAF runs in app process)

**Evidence:** [MAZ-01] https://github.com/microsoft/agent-framework/blob/main/README.md, [MAZ-02] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

### Azure AI Foundry Agent Service — Managed Agent Platform (L6)

**Type:** Provider-managed hosted agent service

**Architecture:**
- Hosted agent deployment and management
- Model management and deployment targets
- Integrated with MAF orchestration patterns
- Provider-managed agent lifecycle

**Orchestration Owner:** Hybrid — Application (MAF SDK) + Provider (Foundry Agent Service)

**Evidence:** [MAZ-02] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview, [MAZ-08] https://learn.microsoft.com/en-us/azure/ai-foundry/

### Azure Container Apps / Functions / AKS — Compute Infrastructure

**Type:** General-purpose managed compute (deployment targets)

**Architecture Layers:**
- **Azure Container Apps:** Serverless containers, scale-to-zero
- **Azure Functions:** Serverless, event-driven, Durable Task
- **AKS:** Full Kubernetes control

**Orchestration Owner:** Application (MAF) — deployment target does not change orchestration ownership

**Evidence:** [MAZ-02] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview, [MAZ-08] https://learn.microsoft.com/en-us/azure/ai-foundry/

---

## 2. Runtime Isolation

### Microsoft Agent Framework (MAF) — Application-Operated

**Mechanisms:**
- Runs in customer's application process
- Customer responsible for network, data isolation
- No provider-managed runtime

**Evidence:** [MAZ-01] https://github.com/microsoft/agent-framework/blob/main/README.md

### Azure AI Foundry Agent Service — Managed Platform

**Mechanisms:**
- Managed VNet, private endpoints, managed identities
- CMK, data residency, no training on customer data
- Entra ID: Identity-based access, RBAC, conditional access

**Evidence:** [MAZ-02] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview, [MAZ-06] https://learn.microsoft.com/en-us/azure/ai-services/authentication, [MAZ-08] https://learn.microsoft.com/en-us/azure/ai-foundry/

### Azure Container Apps / Functions / AKS — Compute Infrastructure

**Mechanisms:**
- **Container Apps:** VNet integration, custom VNet, managed identities
- **Azure Functions:** VNet integration, private endpoints
- **AKS:** Full VNet control, network policies
- **Entra ID:** Identity-based access, RBAC, conditional access
- **Data Isolation:** CMK, data residency, no training on customer data

**Evidence:** [MAZ-02] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview, [MAZ-06] https://learn.microsoft.com/en-us/azure/ai-services/authentication

---

## 3. Session and State Persistence

### Microsoft Agent Framework (MAF)

**Workflow Checkpoints:**
- Checkpoints at superstep boundaries
- Backend not explicitly documented (Durable Task / Azure Storage implied)
- State serialization via workflow runtime

**Evidence:** [MAZ-03] https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/

### Azure AI Foundry Agent Service

**Session/State Model:**
- Depends on deployment target (Foundry-managed or application-defined)
- No unified session service documented for Foundry Agent Service specifically
- Application-defined backends (Redis, SQL, Cosmos DB, etc.) when using MAF on Foundry

**Evidence:** [MAZ-02] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview, [MAZ-08] https://learn.microsoft.com/en-us/azure/ai-foundry/

### Azure Container Apps / Functions / AKS — Compute Infrastructure

**Durable Task Framework (Functions):**
- Azure Storage (Table, Blob, Queue) for entity state, orchestration history
- Checkpoint/replay semantics at superstep boundaries

**Container Apps / AKS:**
- Application-defined (Redis, SQL, Cosmos DB, etc.)

**No Unified Session Service:** Each runtime has own state model

**Evidence:** [MAZ-03] https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/

---

## 4. Tool Execution

### Microsoft Agent Framework (MAF)

**Hosted MCP Tools:**
- `MCPStdioTool` (stdio transport)
- `MCPStreamableHTTPTool` (Streamable HTTP)
- `MCPWebsocketTool` (WebSocket) — **Python only; .NET stdio only**
- **Approval Modes:** Built-in approval for hosted MCP tools

**Custom Tools:**
- Function tools (application-defined)
- .NET: `FunctionTool`, Python: `function_tool`

**MCP Client:**
- Multiple transports: stdio, Streamable HTTP, WebSocket
- Per-tool transport selection

**Evidence:** [MAZ-04] https://learn.microsoft.com/en-us/agent-framework/agents/tools/hosted-mcp-tools, https://learn.microsoft.com/en-us/agent-framework/agents/tools/local-mcp-tools

### Azure AI Foundry Agent Service

**Tool Execution:**
- Hosted MCP tools via MAF SDK
- Custom tool execution via application code
- Azure Functions for serverless tool execution (when deployed to Functions)

**Evidence:** [MAZ-04] https://learn.microsoft.com/en-us/agent-framework/agents/tools/hosted-mcp-tools

### Azure Container Apps / Functions / AKS — Compute Infrastructure

**Custom Tool Execution:**
- Application-defined code execution
- Azure Functions for serverless tool execution
- Container Apps for containerized tools

**Evidence:** [MAZ-04] https://learn.microsoft.com/en-us/agent-framework/agents/tools/hosted-mcp-tools, https://learn.microsoft.com/en-us/agent-framework/agents/tools/local-mcp-tools

---

## 5. Agent Orchestration

### Microsoft Agent Framework (MAF)

**Multi-Agent Patterns:**
- **Graph Workflows:** Declarative graph (`.then()`, `.branch()`, `.parallel()`)
- **Functional Workflows:** Sequential, concurrent, handoff, group
- **Agents-as-Tools:** Agent as callable tool
- **Handoff Patterns:** Explicit handoff between agents

**Human-in-the-Loop:**
- `RequestInfoExecutor` / `ctx.request_info()` for approval
- Hosted MCP tool approval modes
- Custom approval via workflow activities

**Workflow Runtime:**
- Checkpoints at superstep boundaries
- Durable Task for reliable execution
- Replay, retry, compensation support

**Evidence:** [MAZ-05] https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/, https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

### Azure AI Foundry Agent Service

**Orchestration:** Same patterns as MAF — deployment target does not change orchestration capabilities

**Evidence:** [MAZ-05] https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/, https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

### Azure Container Apps / Functions / AKS — Compute Infrastructure

**Orchestration:** Same patterns as MAF — deployment target does not change orchestration capabilities

**Evidence:** [MAZ-05] https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/, https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

---

## 6. Identity and Access Management

### Microsoft Agent Framework (MAF)

**Application Responsibility:**
- No provider-managed IAM for the SDK itself
- Application implements auth/authorization

**Evidence:** [MAZ-01] https://github.com/microsoft/agent-framework/blob/main/README.md

### Azure AI Foundry Agent Service

**Authentication:**
- Entra ID (Azure AD) — primary
- Managed Identities (system/user-assigned)
- API Keys (for Azure AI services)
- Service Principals

**Authorization:**
- **RBAC:** Built-in roles (AI Developer, AI Admin, etc.)
- **Resource-Level:** Scoped to resource groups, resources
- **Conditional Access:** Entra ID policies
- **Managed Identities:** For cross-service auth

**Cross-Tenant:** Entra ID B2B, multi-tenant apps

**Evidence:** [MAZ-06] https://learn.microsoft.com/en-us/azure/ai-services/authentication, [MAZ-08] https://learn.microsoft.com/en-us/azure/ai-foundry/

### Azure Container Apps / Functions / AKS — Compute Infrastructure

**Authentication/Authorization:** Same as Azure AI Foundry Agent Service (platform-level IAM)

**Evidence:** [MAZ-06] https://learn.microsoft.com/en-us/azure/ai-services/authentication

---

## 7. Observability and Tracing

### Microsoft Agent Framework (MAF)

**Native Tracing:**
- Built-in OpenTelemetry in MAF
- Azure Monitor integration (when deployed to Azure)
- Application Insights for Functions/Container Apps

**OTel Export:**
- Native OTel in MAF
- Azure Monitor OTel exporter
- Custom exporters supported

**Logs/Metrics:**
- Application responsibility (unless deployed to Azure services)

**Evidence:** [MAZ-07] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

### Azure AI Foundry Agent Service

**Native Tracing:**
- Azure Monitor integration
- Application Insights for Functions/Container Apps
- AI Foundry portal observability

**OTel Export:**
- Azure Monitor OTel exporter
- Custom exporters supported

**Logs/Metrics:**
- Azure Monitor Logs / Log Analytics
- Application Insights (live metrics, sampling)
- Container Apps built-in logging
- AI Foundry portal

**Evidence:** [MAZ-07] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

### Azure Container Apps / Functions / AKS — Compute Infrastructure

**Observability:** Same as Azure AI Foundry Agent Service (platform-level observability)

**Evidence:** [MAZ-07] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

---

## 8. Deployment Architecture

### Microsoft Agent Framework (MAF) — Application-Operated SDK

**Managed Runtime:** **None**

**Self-Hosted Options:**
- Any infrastructure (VM, K8s, on-prem)
- MAF SDK runs anywhere Python/.NET/Go runs

**Evidence:** [MAZ-01] https://github.com/microsoft/agent-framework/blob/main/README.md

### Azure AI Foundry Agent Service — Managed Agent Platform (L6)

**Dedicated Managed Agent Platform:**
- **Azure AI Foundry Agent Service:** Hosted agent deployment, model management, agent development lifecycle

**Evidence:** [MAZ-08] https://learn.microsoft.com/en-us/azure/ai-foundry/, https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

### Azure Container Apps / Functions / AKS — Compute Infrastructure

**General-Purpose Managed Compute (can run agents):**
- **Azure Container Apps:** Serverless containers, scale-to-zero
- **Azure Functions:** Serverless, event-driven, Durable Task
- **AKS:** Full Kubernetes control

**Self-Hosted Options:**
- Any infrastructure (VM, K8s, on-prem)
- MAF SDK runs anywhere Python/.NET/Go runs

**Regions:** 60+ Azure regions

**Infrastructure Control:** Full (IaC via Bicep, Terraform, ARM)

**Evidence:** [MAZ-08] https://learn.microsoft.com/en-us/azure/ai-foundry/, https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

---

## 9. Interoperability

### Microsoft Agent Framework (MAF)

**MCP Support:**
- **Python:** stdio (`MCPStdioTool`), Streamable HTTP (`MCPStreamableHTTPTool`), WebSocket (`MCPWebsocketTool`)
- **.NET:** stdio only (WebSocket, HTTP not documented)
- **Go Preview:** Transports not documented
- **Protocol Versions:** Not explicitly documented (assumes 2026-07-28)

**Agent-to-Agent:**
- Handoff patterns
- Group workflows
- Agents-as-tools

**External Systems:**
- Azure services (Storage, Cosmos DB, Service Bus, Event Grid)
- HTTP APIs via custom tools
- On-prem via hybrid connectivity

**Evidence:** [MAZ-09] https://learn.microsoft.com/en-us/agent-framework/agents/tools/local-mcp-tools, https://learn.microsoft.com/en-us/agent-framework/agents/tools/hosted-mcp-tools

### Azure AI Foundry Agent Service

**MCP Capabilities:** Same as MAF — deployment target does not change MCP capabilities

**Evidence:** [MAZ-09] https://learn.microsoft.com/en-us/agent-framework/agents/tools/local-mcp-tools, https://learn.microsoft.com/en-us/agent-framework/agents/tools/hosted-mcp-tools

### Azure Container Apps / Functions / AKS — Compute Infrastructure

**MCP Capabilities:** Same as MAF — deployment target does not change MCP capabilities

**Evidence:** [MAZ-09] https://learn.microsoft.com/en-us/agent-framework/agents/tools/local-mcp-tools, https://learn.microsoft.com/en-us/agent-framework/agents/tools/hosted-mcp-tools

---

## 10. Operational Limitations

### Microsoft Agent Framework (MAF)

**GA/LTS Commitment:** Unclear — "GA/LTS statement" referenced but exact term not qualified

**Language Support:**
- Python: Full (all transports)
- .NET: stdio only for MCP
- Go: Public preview (transports not documented)

**Evidence:** [MAZ-10] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

### Azure AI Foundry Agent Service

**Foundry Integration:** Some features in preview
**Foundry Agent Pricing:** Not separated from AI services
**Foundry Agent SLA:** Not documented
**Foundry MCP Support:** Not explicitly documented (assumes MAF)
**Cross-Runtime State:** Not documented

**Evidence:** [MAZ-10] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

### Azure Container Apps / Functions / AKS

**Durable Task:** Separate extension for Azure Functions
**Pricing:** Consumption-based (Functions, Container Apps) + AI service costs
**Cross-Runtime State:** Not documented

**Evidence:** [MAZ-10] https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

---

## Confirmed Capabilities Summary

### Microsoft Agent Framework (MAF)

| Dimension | Status | Evidence Grade |
|-----------|--------|----------------|
| Execution Architecture | ✅ Confirmed | Primary documentation |
| Runtime Isolation | ❌ App-only | Primary documentation |
| Session/State | ⚠️ Checkpoints only | Primary documentation |
| Tool Execution | ✅ Confirmed | Primary documentation |
| Orchestration | ✅ Confirmed | Primary documentation |
| IAM | ❌ App-level | Primary documentation |
| Observability | ✅ OTel (SDK-level) | Primary documentation |
| Deployment | ❌ Self-hosted | Primary documentation |
| Interoperability | ⚠️ .NET stdio only | Primary documentation |
| Limitations | ✅ Documented | Primary documentation |

### Azure AI Foundry Agent Service

| Dimension | Status | Evidence Grade |
|-----------|--------|----------------|
| Execution Architecture | ✅ Provider-managed | Primary documentation |
| Runtime Isolation | ✅ VNet/Entra ID | Primary documentation |
| Session/State | ⚠️ App-defined / Unverified | Primary documentation / Unverified |
| Tool Execution | ✅ Hosted MCP | Primary documentation |
| Orchestration | ✅ Via MAF | Primary documentation |
| IAM | ✅ Entra ID/RBAC | Primary documentation |
| Observability | ✅ Azure Monitor/OTel | Primary documentation |
| Deployment | ✅ Dedicated platform | Primary documentation |
| Interoperability | ⚠️ Same as MAF | Primary documentation |
| Limitations | ⚠️ Preview features | Primary documentation |

### Azure Container Apps / Functions / AKS

| Dimension | Status | Evidence Grade |
|-----------|--------|----------------|
| Execution Architecture | ✅ Provider-managed compute | Primary documentation |
| Runtime Isolation | ✅ VNet/Entra ID | Primary documentation |
| Session/State | ⚠️ App-defined | Primary documentation |
| Tool Execution | ✅ Via application code | Primary documentation |
| Orchestration | ✅ Via MAF | Primary documentation |
| IAM | ✅ Entra ID/RBAC | Primary documentation |
| Observability | ✅ Azure Monitor/OTel | Primary documentation |
| Deployment | ✅ General-purpose compute | Primary documentation |
| Interoperability | ⚠️ Same as MAF | Primary documentation |
| Limitations | ⚠️ Not agent-specific | Primary documentation |

---

## Unknowns / Gaps

### Microsoft Agent Framework (MAF)

| Gap | Reason |
|-----|--------|
| MAF GA/LTS exact term | Referenced but not qualified |
| .NET MCP transport roadmap | stdio only currently |
| Go preview timeline | "Public preview" — no dates |
| Checkpoint backend details | "Not stated on page" per docs |
| MCP protocol version | Not explicitly documented |

### Azure AI Foundry Agent Service

| Gap | Reason |
|-----|--------|
| Foundry Agent GA | Some features preview |
| Foundry Agent Pricing | Not separated from AI services |
| Foundry Agent SLA | Not documented |
| Foundry Agent GA Status | Some features preview |
| Cross-Runtime State | Not documented |
| Foundry MCP Support | Not explicitly documented (assumes MAF) |
| MCP Protocol Version | Not explicitly documented |

### Azure Container Apps / Functions / AKS

| Gap | Reason |
|-----|--------|
| Foundry Agent GA | Some features preview |
| Foundry Agent Pricing | Not separated from AI services |
| Foundry Agent SLA | Not documented |
| Cross-Runtime State | Not documented |
| Foundry MCP Support | Not explicitly documented (assumes MAF) |

---

## Compatibility with T4 Research

| T4 Component | Alignment |
|--------------|-----------|
| Agent Framework | MAF = `t4a-microsoft-agent-framework-python.json` (exists) |
| Tools | Hosted MCP tools, function tools — partial overlap |
| MCP Servers | MCP client — not server |
| Agent Memory | Workflow checkpoints — not a memory_store kind |

**Note:** Semantic Kernel is marked superseded in T4 research. MAF is the current framework.

**Conclusion:** MAF is **covered in T4** as `agent_framework`. Azure AI Foundry Agent Service as a **managed agent platform (L6)** is **not** in T4. Container Apps/Functions as compute infrastructure are also not in T4. This mapping adds the platform layer.

---

## Mapping to PR #6 Provisional Schema

| Schema Role | MAF (SDK) | Azure AI Foundry Agent Service | Container Apps / Functions / AKS |
|-------------|-----------|--------------------------------|----------------------------------|
| `vendor_platform` | Microsoft Agent Framework | Azure AI Foundry | — |
| `sdk_framework` | `agent-framework` (Python/.NET/Go) | Same as MAF | — |
| `managed_runtime` | **None** | AI Foundry Agent Service | Container Apps, Functions, AKS (compute infra) |
| `hosted_tool` | Hosted MCP tools, approval modes | Hosted MCP tools, approval modes | — |
| `session_store` | Workflow checkpoints (Durable Task) | App-defined (Redis, SQL, Cosmos DB, etc.) | App-defined |
| `telemetry_service` | Built-in OTel, Azure Monitor | Built-in OTel, Azure Monitor | Azure Monitor, App Insights |
| `model_offering` | Azure OpenAI, OpenAI, Anthropic, Ollama (T1) | Same as MAF | Same as MAF |

**Schema Decisions Needed:**
- `managed_runtime` → multiple runtimes per platform (Foundry Agent Service, Container Apps, Functions, Durable Task)
- `hosted_tool` for hosted MCP tools → `tool` or `mcp_server`?
- Multiple `sdk_framework` per platform (Python, .NET, Go)
- Separate `vendor_platform` records for MAF vs Azure AI Foundry Agent Service