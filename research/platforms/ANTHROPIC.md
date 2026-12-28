# Anthropic Agent Infrastructure — Technical Assessment

**Platform:** Anthropic (Claude SDK + Server Tools + MCP Connector + Managed Agents)
**Assessment Date:** 2026-12-06
**Primary Sources:** Anthropic Platform Docs, GitHub SDKs (accessed 2026-12-06)
**Evidence Grade:** Primary documentation / Vendor claim / Unverified

---

## 1. Agent Execution Architecture

**Type:** Application-operated SDK + Provider-hosted server tools + Provider-hosted managed runtime (beta)

**Architecture:**
- **Primary (SDK):** Application runs orchestration loop using Anthropic SDK (`anthropic` Python, `@anthropic-ai/sdk` JS)
- **Model API:** Anthropic Messages API (`/v1/messages`)
- **Tool Use:** Model returns `tool_use` blocks → application executes → sends `tool_result`
- **Tool Runner (SDK Helper):** Automates the round-trip (model → tool → model)
- **Server Tools (Provider-Hosted):** Anthropic-defined tools execute on Anthropic's infrastructure. Customer does not supply implementation. The tool pages carry no beta label and require no beta header (checked 2026-12-18). Examples include web_search, web_fetch, code_execution, tool_search.
- **MCP Connector:** Connects to remote external MCP servers over Streamable HTTP or SSE; local stdio is not supported.
- **Claude Managed Agents (Beta):** Provider-hosted agent runtime with a managed sandbox and server-side session history. Separate offering from the SDK loop.

**Model API Surface:**
- Anthropic Messages API (primary)
- Tool use via `tools` parameter, `tool_choice` control
- `disable_parallel_tool_use` for sequential execution
- Streaming tool calls supported

**Orchestration Owner:** **Application** (SDK loop); **Provider** for server tools and Managed Agents runtime

**Evidence:** [ANT-01] https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

---

## 2. Runtime Isolation

**Application-Process (SDK):**
- Runs in customer's application process
- Customer responsible for network, data isolation
- No provider-managed runtime for the SDK loop

**Claude Managed Agents (Beta):**
- Provider-hosted agent runtime
- Managed sandbox
- Server-side session history
- Separate hosted offering from the SDK loop

**Server Tools (Provider-Hosted):**
- Tools execute on Anthropic's infrastructure
- Anthropic manages runtime, scaling, isolation
- Customer provides tool schema; Anthropic executes
- ZDR eligibility varies by feature (see ANT-11)

**MCP Connector:**
- Connects to remote external MCP servers
- Supports Streamable HTTP and SSE
- Local stdio is not supported
- Isolation depends on the remote server and hosted runtime

**Evidence:** [ANT-02] https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

---

## 3. Session and State Persistence

**Native Session Service:** **Claude Managed Agents (beta)**

**Available Options:**
- **Claude Managed Agents:** Provider-managed server-side session history
- **Application-Managed:** Claude SDK customers may store conversation history and context themselves
- **SDK Helpers:** Message history management in the SDK
- **Not established:** Conversations API support for a general agent session store (not found in the sources read)

**Evidence:** [ANT-03] https://platform.claude.com/docs/en/managed-agents/overview

---

## 4. Tool Execution

**Custom Functions (Application-Executed):**
- Application defines JSON schema
- Model returns `tool_use` → app executes → sends `tool_result`
- Full application control over execution, auth, errors

**Server Tools (Provider-Hosted):**
- Anthropic executes its server-defined tools on Anthropic infrastructure
- Customer does not supply a server-tool implementation
- Examples include web_search, web_fetch, code_execution, tool_search
- Customer-facing availability and beta status should be taken only from the live service documentation
- ZDR eligibility varies by feature (see ANT-11)

**Tool Runner (SDK Helper):**
- Automates model → tool → model loop
- Handles streaming, parallel tool use
- Configurable via `disable_parallel_tool_use`
- Runs in the application process via the SDK; not a hosted tool service

**MCP Connector:**
- Connects to remote external MCP servers
- Supports Streamable HTTP and SSE
- Local stdio is not supported
- Tool definitions are fetched from the remote server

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

Detailed workspace roles, OAuth, cross-organization access and resource-level authorization remain unverified.

**Evidence:** [ANT-06] https://platform.claude.com/docs/en/admin-api/organizations (Unverified: page returns 404)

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

**Managed Runtime for SDK Loop:** **None**

**Managed Runtime (Separate Offering):** **Claude Managed Agents (beta)** — provider-hosted agent runtime with managed sandbox and server-side session history

**Self-Hosted Options:**
- Any infrastructure (Docker, K8s, serverless, VMs)
- Application runs SDK loop

**Regions:** Global API endpoints (US, EU)

**Evidence:** [ANT-08] https://platform.claude.com/docs/en/managed-agents/overview

---

## 9. Interoperability

**MCP Support:**
- MCP Connector (connects to external MCP servers)
- Remote Streamable HTTP and SSE only
- Local stdio is not supported
- Not an MCP server itself

**Agent-to-Agent:** Application-defined

**External Systems:** Via custom functions or MCP connector

**Evidence:** [ANT-09] https://platform.claude.com/docs/en/agents-and-tools/mcp-connector

---

## 10. Operational Limitations

**No Managed Runtime for the SDK Loop:** Customer must host SDK orchestration; Claude Managed Agents is a separate beta hosted runtime

**Managed Sessions:** Claude Managed Agents provides server-side session history; SDK application state remains customer-managed

**Server Tools:** Anthropic-defined tools execute on Anthropic infrastructure; customer implementation is not required; ZDR eligibility varies by feature (see ANT-11)

**ZDR (Zero Data Retention):** Managed Agents not eligible for ZDR except self-hosted; server-tool eligibility varies by feature (see ANT-11)

**Parallel Tool Use:** Supported but can be disabled via `disable_parallel_tool_use`

**Model Support:** Claude models only (no multi-provider routing in SDK)

- **Evidence:** [ANT-10] https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview; [ANT-11] https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#feature-eligibility

---

## Confirmed Capabilities Summary

| Dimension | Status | Evidence Grade |
|-----------|--------|----------------|
| Execution Architecture | ✅ Confirmed | Primary documentation |
| Runtime Isolation | ⚠️ App + server + managed (beta) | Primary documentation |
| Session/State | ⚠️ Managed Agents only | Primary documentation |
| Tool Execution | ✅ Confirmed | Primary documentation |
| Orchestration | ❌ App-only | Primary documentation |
| IAM | 🔍 Unverified (admin API 404) | Unverified |
| Observability | ⚠️ SDK hooks only | Primary documentation |
| Deployment | ❌ Self-hosted (SDK); ✅ Managed (beta, separate) | Primary documentation |
| Interoperability | ⚠️ Connector only (remote HTTP/SSE) | Primary documentation |
| Limitations | ✅ Documented | Primary documentation |

---

## Unknowns / Gaps

| Gap | Reason |
|-----|--------|
| Managed Agents beta / GA timeline | Beta status stated; no unqualified GA claim |
| Server tools implementation scope | Anthropic-defined; customer implementation not required |
| MCP connector protocol versions | Not specified |
| Server tools isolation guarantees | Not documented |
| ZDR applicability to server tools | Feature-specific; see ANT-11 |
| MCP server hosting by Anthropic | Not offered |
| Fine-grained IAM for agent actions | Not available |
| OTel/native tracing export | Not documented |

---

## Compatibility with T4 Research

| T4 Component | Alignment |
|--------------|-----------|
| Agent Framework | Not a framework — SDK + server tools + managed runtime (beta) |
| Tools | Server tools = provider-hosted tool; custom functions = custom tools |
| MCP Servers | MCP connector (client) — not a server |
| Agent Memory | Managed Agents server-side session history; SDK state is application-managed |

**Conclusion:** Anthropic provides **SDK + server tools + MCP connector + Managed Agents (beta)** — not an integrated agent platform with managed runtime for the SDK loop. The Managed Agents beta is a separate provider-hosted runtime. Complementary to T4.

---

## Mapping to PR #6 Provisional Schema

| Schema Role | Anthropic Mapping | Status |
|-------------|-------------------|--------|
| `vendor_platform` | Claude API | ✅ Clear |
| `sdk_framework` | `anthropic` (Python), `@anthropic-ai/sdk` (JS) | ✅ T4 proposal exists |
| `managed_runtime` | Managed Agents (beta) | ✅ Present (beta) |
| `hosted_tool` | Server tools (Tool Runner runs in the application process, not provider-hosted) | ⚠️ Schema decision pending |
| `session_store` | Managed Agents session history / application-managed SDK state | ⚠️ Treat SDK and hosted runtime state separately |
| `telemetry_service` | SDK hooks, message batches | ⚠️ Not a monitoring_stack |
| `model_offering` | Claude models (T1: `t1-model-sonnet55-anthropic.json`) | ✅ T1 exists |

**Schema Decisions Needed:**
- `hosted_tool` for server tools → maps to `tool` or `mcp_server`?
- `session_store` for Managed Agents or SDK state → do not collapse into a single kind
**ZDR evidence:** [ANT-11] https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#feature-eligibility — web search, web fetch and tool search are eligible subject to feature conditions; code execution, MCP connector and Managed Agents are not eligible. Web search/fetch versions `_20260209` and later require dynamic filtering disabled for eligibility.
