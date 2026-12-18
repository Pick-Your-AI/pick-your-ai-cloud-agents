# Amazon Bedrock AgentCore — Technical Assessment

**Platform:** Amazon Bedrock AgentCore (bounded to AgentCore Runtime's managed serverless microVM deployment)
**Assessment Date:** 2026-12-06
**Primary Sources:** AWS Bedrock AgentCore Developer Guide (accessed 2026-12-06)
**Evidence Grade:** Primary documentation
**Status:** General availability announced October 13, 2025 (individual services may remain in preview)
**Boundary Note:** Per `docs/platform-comparison-scope.md`, this assessment bounds AgentCore to the AgentCore Runtime managed serverless microVM deployment. The broader AgentCore suite (Harness, Gateway, Memory, etc.) is context, not an assertion that every component is included in every runtime deployment.

---

## 1. Agent Execution Architecture

**Type:** Modular agentic platform with dedicated managed runtime (bounded to Runtime)

**Architecture:**
- **Runtime:** Secure, serverless runtime for deploying/scaling dynamic AI agents and tools. Fast cold starts, extended runtime for async agents, true session isolation, built-in identity, multi-modal/multi-agent support.
- **Harness:** Managed agent loop — define model, system prompt, tools inline; handles orchestration, tool execution, memory management, response generation. Each session runs in isolated microVM with filesystem and shell access. (Context: separate managed loop service)
- **Gateway:** Convert APIs/Lambda to MCP-compatible tools; connect to pre-existing MCP servers. (Context: platform service)
- **Memory:** Short-term (multi-turn) + long-term (cross-session) memory, shareable across agents. (Context: platform service)
- **Identity:** Agent identity, access, authentication management; compatible with Cognito, Okta, Entra ID, Auth0. (Context: platform service)
- **Code Interpreter:** Isolated sandbox (Python, JavaScript, TypeScript). (Context: hosted tool)
- **Browser:** Cloud-based browser runtime for web interaction. (Context: hosted tool)
- **Observability:** Unified tracing, debugging, monitoring; OTEL-compatible. (Context: platform service)
- **Payments:** Agent payments via x402/MPP protocols. (Context: platform service)
- **Evaluations:** Automated agent assessment on sessions/traces/spans. (Context: platform service)
- **Optimization:** AI-generated recommendations, A/B testing via Gateway traffic splitting. (Context: platform service)
- **Policy:** Deterministic control via Dogwood/Cedar policy language; intercepts tool calls via Gateway. (Context: platform service)
- **Registry:** Centralized catalog for agents, MCP servers, tools, skills. (Context: platform service)

**Model API Surface:**
- Amazon Bedrock, OpenAI, Google Gemini, any OpenAI-compatible provider
- Any foundation model in or outside Bedrock (OpenAI, Gemini, Claude, Nova, Llama, Mistral)
- Popular protocols: MCP, A2A

**Orchestration Owner:**
- **Runtime:** Application (deploy own agents) or Provider (managed)
- **Harness:** Provider (managed loop) — context service
- **Gateway/Registry:** Platform-level services — context services

**Evidence:** [AC-01, AC-05] https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/harness.md

---

## 2. Runtime Isolation

**Mechanisms:**
- **Harness:** Each session runs in isolated microVM with filesystem and shell access. Bring your own container image for custom environments.
- **Runtime:** True session isolation, built-in identity, secure serverless runtime. Fast cold starts for real-time interactions, extended runtime for async agents.
- **Gateway:** Secure tool conversion; access control at platform layer.
- **Identity:** Compatible with Cognito, Okta, Entra ID, Auth0; wallet/payment credentials.
- **Policy:** Deterministic control via Dogwood/Cedar; intercepts tool calls via Gateway.
- **Network:** VPC integration, private endpoints.
- **Encryption:** Customer-managed keys (CMK), data not used for training.

**Evidence:** [AC-02] https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.md

---

## 3. Session and State Persistence

**Memory Service:**
- **Short-term memory:** Multi-turn conversation context within session
- **Long-term memory:** Persists across sessions, shareable across agents
- **Learning:** Agents can learn from experiences
- **Control:** Complete control over what agent remembers and learns
- **Integration:** Works with LangGraph, LangChain, Strands, LlamaIndex

**Evidence:** [AC-03] https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory.md

---

## 4. Tool Execution

**Gateway:**
- Convert APIs, Lambda functions, existing services into MCP-compatible tools
- Connect to pre-existing MCP servers
- Available to agents through Gateway endpoints
- Integrations: Salesforce, Zoom, JIRA, Slack, etc.

**Code Interpreter:**
- Isolated sandbox environment (microVM)
- Languages: Python, JavaScript, TypeScript
- Enhances accuracy for complex tasks (code generation, data analysis, deep research)

**Browser Tool:**
- Fast, secure cloud-based browser runtime
- Interact with web applications, fill forms, navigate, extract information
- Frameworks: Playwright, BrowserUse

**Harness Tool Support:**
- Remote MCP servers
- Inline functions
- Custom container environments

**Evidence:** [AC-04] https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.md, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-tool.md, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/browser-tool.md

---

## 5. Agent Orchestration

**Harness:**
- Managed agent loop: specify model, system prompt, tools inline
- Handles orchestration, tool execution, memory management, response generation
- Multi-agent via tool-based delegation

**Registry:**
- Centralized catalog for discovering/managing agents, MCP servers, tools, skills
- Governed workflow for publishing, reviewing, approving resources
- Hybrid semantic and keyword search

**Policy:**
- Deterministic control via Dogwood (Cedar-compatible) policy language
- Fine-grained rules: which tools, what actions, under what conditions
- Integrates with Gateway to intercept tool calls before execution

**Gateway (for orchestration):**
- Traffic splitting for A/B testing (Optimization service)

**Evidence:** [AC-01, AC-05, AC-09] https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/harness.md, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.md

---

## 6. Identity and Access Management

**Identity Service:**
- Compatible with: Cognito, Okta, Entra ID, Auth0
- Eliminates user migration or rebuilding auth flows
- Wallet/payment credentials: Coinbase CDP, Privy, Stripe, PayPal, Amazon Pay

**Policy Service:**
- Deterministic control via Dogwood (Cedar-compatible)
- Fine-grained rules: which tools agents can access, actions, conditions
- Integrates with Gateway to intercept every tool call before execution

**Gateway Access Control:**
- Authorization at platform layer
- Verified by automated reasoning (same tech as IAM/S3)

**Evidence:** [AC-06] https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.md, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.md

---

## 7. Observability and Tracing

**Observability Service:**
- Unified view: trace, debug, monitor agent performance in production
- Detailed visualizations of each step in agent workflow
- Inspect execution path, audit intermediate outputs, debug bottlenecks
- OTEL-compatible format
- Integrates with any monitoring stack using OTEL

**CloudWatch Integration:**
- AgentCore Observability powered by Amazon CloudWatch
- Unified monitoring across all AgentCore services

**Evaluations Service:**
- Automated assessment on sessions, traces, spans
- Supports Strands Agent, LangGraph, OTEL/OpenInference instrumented agents
- Results integrated into Observability

**Evidence:** [AC-07] https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.md

---

## 8. Deployment Architecture

**Bounded Component:** AgentCore Runtime (managed serverless agent runtime)

**Runtime Infrastructure:**
- Serverless, no infrastructure management
- Multi-region deployment from day one
- Bring your own container image for custom environments
- Consumption-based pricing, no upfront commitments

**Context Services (not part of the bounded runtime deployment):**
- **Harness:** Managed agent loop API
- **Memory, Gateway, Identity, Code Interpreter, Browser, Observability, Payments, Evaluations, Optimization, Policy, Registry**

**Regions:** Multi-region (specific regions not listed in overview)

**Evidence:** [AC-08] https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html, https://aws.amazon.com/bedrock/agentcore/pricing/, [AC-13] https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html

---

## 9. Interoperability

**Gateway:**
- Convert APIs/Lambda to MCP-compatible tools
- Connect to pre-existing MCP servers
- Endpoints available to agents

**A2A Protocol:**
- Agent-to-agent communication via A2A protocol (referenced)

**Registry:**
- Discover/manage agents, MCP servers, tools, skills, custom resources
- Hybrid semantic and keyword search
- Works with any MCP Server, Agent, Skill, Custom Resource on AWS, On-Prem, or other clouds

**Protocol Support:**
- MCP, A2A protocols
- Any foundation model or OpenAI-compatible provider

**Evidence:** [AC-09] https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.md, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html

---

## 10. Operational Limitations

**Service Maturity:**
- GA announced October 13, 2025; some services remain in preview
- Service maturity varies across 14+ services
- Production readiness varies by service

**Pricing:**
- Consumption-based, no upfront commitments
- Per-service pricing (see AWS pricing page)

**Service Coverage:**
- 14+ modular services — not all GA
- Some services in preview (specific services not enumerated in overview)

**Documentation Gaps:**
- Specific region availability not listed in overview
- Service-specific SLA not documented
- Rate limits for Gateway not documented
- Memory service storage limits not documented

**Evidence:** [AC-10] https://aws.amazon.com/bedrock/agentcore/pricing/, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html

---

## Confirmed Capabilities Summary

| Dimension | Status | Evidence Grade |
|-----------|--------|----------------|
| Execution Architecture | ✅ Confirmed | Primary documentation |
| Runtime Isolation | ✅ Confirmed | Primary documentation |
| Session/State | ✅ Confirmed | Primary documentation |
| Tool Execution | ✅ Confirmed | Primary documentation |
| Orchestration | ✅ Confirmed | Primary documentation |
| IAM | ✅ Confirmed | Primary documentation |
| Observability | ✅ Confirmed | Primary documentation |
| Deployment | ✅ Dedicated managed runtime | Primary documentation |
| Interoperability | ✅ Gateway + A2A | Primary documentation |
| Limitations | ✅ Documented | Primary documentation |

---

## Unknowns / Gaps

| Gap | Reason |
|-----|--------|
| Harness multi-agent patterns | "Multi-agent via tools" only — patterns not detailed |
| Runtime cold start latency | "Fast cold starts" claimed but no numbers |
| Memory service limits | Storage limits, retention max not documented |
| Gateway rate limits | Not documented |
| Policy service maturity | Dogwood/Cedar integration maturity unknown |
| Registry governance workflow | Publishing/review process not detailed |
| Payments protocol adoption | x402/MPP adoption status unknown |
| A2A protocol implementation | Referenced but not detailed |
| Service preview status | Some services in preview — which ones? |
| Specific region availability | Not listed in overview |
| Service-specific SLAs | Not documented |

---

## Compatibility with T4 Research

| T4 Component | Alignment |
|--------------|-----------|
| Agent Framework | Not a framework — modular platform with managed runtime (Runtime) |
| Tools | Gateway = provider-hosted tool platform; Code Interpreter/Browser = hosted tools |
| MCP Servers | Gateway connects to MCP servers; Registry catalogs them |
| Agent Memory | Memory service provides short-term + long-term memory |

**Conclusion:** Amazon Bedrock AgentCore (bounded to Runtime) is a **managed agent platform** with a dedicated managed runtime and platform services (Memory, Gateway, Identity, etc.). Distinct from Agents for Amazon Bedrock (Classic). Not covered by T4 component research.

---

## Mapping to PR #6 Provisional Schema

| Schema Role | AgentCore (bounded to Runtime) | Status |
|-------------|--------------------------------|--------|
| `vendor_platform` | Amazon Bedrock AgentCore | ✅ Clear |
| `sdk_framework` | AgentCore SDKs (Strands, LangGraph, etc.) | ✅ Clear |
| `managed_runtime` | Runtime | ✅ Present |
| `hosted_tool` | Gateway, Code Interpreter, Browser | ⚠️ Schema decision pending |
| `session_store` | Memory service | ⚠️ Schema decision pending |
| `telemetry_service` | Observability (OTEL) | ⚠️ Not a monitoring_stack |
| `model_offering` | Bedrock, OpenAI, Gemini, etc. (T1) | ✅ T1 exists |

**Schema Decisions Needed:**
- `hosted_tool` for Gateway/Code Interpreter/Browser → maps to `tool` or `mcp_server`?
- `managed_runtime` → maps to `hosting_platform` or `deployment_target`?
- Multiple `managed_runtime` per platform (Harness is a separate managed loop service)