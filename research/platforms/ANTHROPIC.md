# Anthropic Agent Infrastructure — Technical Assessment

**Platform:** Anthropic (Claude SDK + Server Tools + MCP Connector)
**Assessment Date:** 2026-12-06
**Primary Sources:** Anthropic Platform Docs, GitHub SDKs (accessed 2026-12-06)
**Evidence Grade:** Primary documentation / Vendor claim

---

## 1. Agent Execution Architecture

**Type:** Application-operated SDK + Provider-hosted server tools

**Architecture:**
- **Primary:** Application runs orchestration loop using Anthropic SDK (`anthropic` Python, `@anthropic-ai/sdk` JS)
- **Model API:** Anthropic Messages API (`/v1/messages`)
- **Tool Use:** Model returns `tool_use` blocks → application executes → sends `tool_result`
- **Tool Runner (SDK Helper):** Automates the round-trip (model → tool → model)
- **Server Tools (Provider-Hosted):** Tools execute on Anthropic's infrastructure (beta)
- **MCP Connector:** Connects to external MCP servers (stdio/SSE)

**Model API Surface:**
- Anthropic Messages API (primary)
- Tool use via `tools` parameter, `tool_choice` control
- `disable_parallel_tool_use` for sequential execution
- Streaming tool calls supported

**Orchestration Owner:** **Application** (SDK loop); Provider for server tools

**Evidence:** [ANT-01] https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

---

## 2. Runtime Isolation

**Application-Process (SDK):**
- Runs in customer's application process
- Customer responsible for network, data isolation
- No provider-managed runtime

**Server Tools (Provider-Hosted):**
- Tools execute on Anthropic's infrastructure
- Anthropic manages runtime, scaling, isolation
- Customer provides tool schema; Anthropic executes

**MCP Connector:**
- Connects to external MCP servers (customer-managed)
- stdio (local process) or SSE (remote)
- Isolation depends on deployment model

**Evidence:** [ANT-02] https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

---

## 3. Session and State Persistence

**Native Session Service:** **None**

**Available Options:**
- **Conversations API:** Thread-level message history (`/v1/conversations`)
- **Application-Managed:** Customer stores conversation history, context
- **SDK Helpers:** Message history management in SDK
- **No Native Agent Session Service:** No built-in session ID, state persistence, or recovery

**Evidence:** [ANT-03] https://platform.claude.com/docs/en/api/conversations

---

## 4. Tool Execution

**Custom Functions (Application-Executed):**
- Application defines JSON schema
- Model returns `tool_use` → app executes → sends `tool_result`
- Full application control over execution, auth, errors

**Server Tools (Provider-Hosted, Beta):**
- Anthropic executes tool on their infrastructure
- Customer provides tool schema + implementation (Python)
- Anthropic handles sandbox, execution, results
- Reduces application complexity

**Tool Runner (SDK Helper):**
- Automates model → tool → model loop
- Handles streaming, parallel tool use
- Configurable via `disable_parallel_tool_use`

**MCP Connector:**
- Connects to external MCP servers
- stdio (local) or SSE (remote)
- Tool definitions fetched from server

**Evidence:** [ANT-04] https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

---

## 5. Agent Orchestration

**Multi-Agent:** Application-defined (no native primitives)

**Handoff/Delegation:** Application-defined

**Workflow/Graph:** Application-defined (no native workflow engine)

**Human-in-the-Loop:** Application-defined (no native approval workflow)

**Tool Runner:** Automates single-agent tool loop only

**Evidence:** [ANT-05] https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

---

## 6. Identity and Access Management

**Authentication:**
- API keys (per workspace)
- OAuth for enterprise (admin API)

**Authorization:**
- Workspace-level roles (admin, member, billing)
- Organization admin API for user management
- No fine-grained resource-level authorization for agents

**Cross-Org:** Organization admin only

**Evidence:** [ANT-06] https://platform.claude.com/docs/en/admin-api/organizations

---

## 7. Observability and Tracing

**Native Tracing:** SDK hooks for request/response logging

**OTel Export:** Not documented

**Logs/Metrics:**
- Message Batches API for batch processing
- Usage tracking via admin API
- Streaming response events

**Vendor Platform:** Anthropic Console (usage, costs, logs)

**Evidence:** [ANT-07] https://platform.claude.com/docs/en/api/messages

---

## 8. Deployment Architecture

**Managed Runtime:** **None**

**Self-Hosted Options:**
- Any infrastructure (Docker, K8s, serverless, VMs)
- Application runs SDK loop

**Partner Offering:** CrewAI AMP (on-premise/cloud) — external partnership

**Regions:** Global API endpoints (US, EU)

**Evidence:** [ANT-08] https://github.com/crewAIInc/crewAI/blob/main/README.md (CrewAI AMP)

---

## 9. Interoperability

**MCP Support:**
- MCP Connector (connects to external MCP servers)
- stdio (local process) and SSE (remote)
- Not an MCP server itself

**Agent-to-Agent:** Application-defined

**External Systems:** Via custom functions or MCP connector

**Evidence:** [ANT-09] https://platform.claude.com/docs/en/agents-and-tools/mcp

---

## 10. Operational Limitations

**No Managed Runtime:** Customer must host orchestration loop

**No Native Session Service:** Only Conversations API (thread-level)

**Server Tools:** Beta — limited availability, Python only

**ZDR (Zero Data Retention):** Unclear for server tools / MCP connector

**Parallel Tool Use:** Supported but can be disabled

**Model Support:** Claude models only (no multi-provider routing in SDK)

**Evidence:** [ANT-10] https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

---

## Confirmed Capabilities Summary

| Dimension | Status | Evidence Grade |
|-----------|--------|----------------|
| Execution Architecture | ✅ Confirmed | Primary documentation |
| Runtime Isolation | ⚠️ App + server | Primary documentation |
| Session/State | ⚠️ Conversations only | Primary documentation |
| Tool Execution | ✅ Confirmed | Primary documentation |
| Orchestration | ❌ App-only | Primary documentation |
| IAM | ⚠️ Workspace-level | Primary documentation |
| Observability | ⚠️ SDK hooks only | Primary documentation |
| Deployment | ❌ Self-hosted | Primary documentation / Vendor claim |
| Interoperability | ⚠️ Connector only | Primary documentation |
| Limitations | ✅ Documented | Primary documentation |

---

## Unknowns / Gaps

| Gap | Reason |
|-----|--------|
| Server tools GA timeline | Beta — no public timeline |
| Server tools language support | Python only currently |
| MCP connector protocol versions | Not specified |
| Server tools isolation guarantees | Not documented |
| ZDR applicability to server tools | Not documented |
| MCP server hosting by Anthropic | Not offered |
| Fine-grained IAM for agent actions | Not available |
| OTel/native tracing export | Not documented |

---

## Compatibility with T4 Research

| T4 Component | Alignment |
|--------------|-----------|
| Agent Framework | Not a framework — SDK + server tools |
| Tools | Server tools = provider-hosted tool; custom functions = custom tools |
| MCP Servers | MCP connector (client) — not a server |
| Agent Memory | Conversations API only — no session/memory kinds |

**Conclusion:** Anthropic provides **SDK + server tools + MCP connector** — not an integrated agent platform with managed runtime. Complementary to T4.

---

## Mapping to PR #6 Provisional Schema

| Schema Role | Anthropic Mapping | Status |
|-------------|-------------------|--------|
| `vendor_platform` | Anthropic Agent Platform | ✅ Clear |
| `sdk_framework` | `anthropic` (Python), `@anthropic-ai/sdk` (JS) | ✅ T4 proposal exists |
| `managed_runtime` | **None** | ✅ Absent |
| `hosted_tool` | Server tools, Tool Runner | ⚠️ Schema decision pending |
| `session_store` | Conversations API | ⚠️ Not a session store kind |
| `telemetry_service` | SDK hooks, message batches | ⚠️ Not a monitoring_stack |
| `model_offering` | Claude models (T1: `t1-model-sonnet55-anthropic.json`) | ✅ T1 exists |

**Schema Decisions Needed:**
- `hosted_tool` for server tools → maps to `tool` or `mcp_server`?
- `session_store` for Conversations API → not a `memory_store` kind
