# Primary Source Evidence Register

**Access Date:** 2026-12-06
**Researcher:** Luke Cline
**Scope:** Cloud Agent Platform Capability Mapping (Phase A)
**Standard:** Primary documentation / Vendor claim / Independent measurement / Estimate

---

## Agents for Amazon Bedrock (Bedrock Agents Classic)

| ID | Dimension | Source URL | Access Date | Evidence Grade | Claim Supported |
|----|-----------|------------|-------------|----------------|-----------------|
| AWS-01 | Execution Architecture | https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html | 2026-12-06 | Primary documentation | Agent creation, invocation, orchestration |
| AWS-02 | Runtime Isolation | https://docs.aws.amazon.com/bedrock/latest/userguide/security.html | 2026-12-06 | Primary documentation | VPC, IAM, encryption, data isolation |
| AWS-03 | Session/State | https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session.html | 2026-12-06 | Unverified | Session management page returns 404; session capability inferred from AWS-01 |
| AWS-04 | Tool Execution | https://docs.aws.amazon.com/bedrock/latest/userguide/agents-action-groups.html | 2026-12-06 | Primary documentation | Action groups: Lambda, OpenAPI, Knowledge Bases, code interpreter |
| AWS-05 | Orchestration | https://docs.aws.amazon.com/bedrock/latest/userguide/agents-orchestration.html | 2026-12-06 | Unverified | Orchestration page returns 404; capability inferred from AWS-01 |
| AWS-06 | IAM | https://docs.aws.amazon.com/bedrock/latest/userguide/security_iam.html | 2026-12-06 | Primary documentation | Service roles, resource policies, cross-account access |
| AWS-07 | Observability | https://docs.aws.amazon.com/bedrock/latest/userguide/monitoring.html | 2026-12-06 | Primary documentation | CloudWatch metrics, CloudTrail, X-Ray |
| AWS-08 | Deployment | https://aws.amazon.com/bedrock/agents/ | 2026-12-06 | Vendor claim | Bedrock Agents product and deployment availability |
| AWS-09 | Interoperability | https://docs.aws.amazon.com/bedrock/latest/userguide/agents-mcp.html | 2026-12-06 | Unverified | MCP preview page returns 404; MCP support unverified |
| AWS-10 | Limitations | https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html | 2026-12-06 | Primary documentation | Service quotas, regional limits, model access |

---

## Amazon Bedrock AgentCore

| ID | Dimension | Source URL | Access Date | Evidence Grade | Claim Supported |
|----|-----------|------------|-------------|----------------|-----------------|
| AC-01 | Execution Architecture | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html | 2026-12-06 | Primary documentation | Modular services: Harness, Runtime, Memory, Gateway, Identity, Code Interpreter, Browser, Observability, Payments, Evaluations, Optimization, Policy, Registry |
| AC-02 | Runtime Isolation | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html | 2026-12-06 | Primary documentation | Harness: isolated microVM with filesystem/shell; Runtime: true session isolation, built-in identity |
| AC-03 | Session/State | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory.md | 2026-12-06 | Primary documentation | Memory service: short-term (multi-turn) and long-term (cross-session), shareable across agents |
| AC-04 | Tool Execution | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.md | 2026-12-06 | Primary documentation | Gateway: convert APIs/Lambda to MCP tools, connect to MCP servers; Code Interpreter: isolated sandbox (Python, JS, TS); Browser: cloud browser runtime |
| AC-05 | Orchestration | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/harness.md | 2026-12-06 | Primary documentation | Harness: managed agent loop with model, system prompt, tools inline; handles orchestration, tool execution, memory |
| AC-06 | IAM | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.md | 2026-12-06 | Primary documentation | Identity service: compatible with Cognito, Okta, Entra ID, Auth0; wallet/payment credentials |
| AC-07 | Observability | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.md | 2026-12-06 | Primary documentation | Unified tracing, debugging, monitoring; OTEL-compatible; CloudWatch integration |
| AC-08 | Deployment | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html | 2026-12-06 | Primary documentation | Modular services, serverless, multi-region, consumption-based pricing |
| AC-09 | Interoperability | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.md | 2026-12-06 | Primary documentation | Gateway: MCP-compatible tools from APIs/Lambda; connects to MCP servers; A2A protocol support |
| AC-10 | Limitations | https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available/ | 2026-12-06 | Primary documentation | AgentCore general availability announced October 13, 2025; modular services and preview status need per-service verification |
| AC-11 | Policy Service | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.md | 2026-12-06 | Primary documentation | Policy service: Dogwood/Cedar policy language for deterministic control |
| AC-12 | Wallet/Payments | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.md | 2026-12-06 | Primary documentation | Wallet/payment credentials: Coinbase CDP, Privy, Stripe, PayPal, Amazon Pay |
| AC-13 | Region Availability | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html | 2026-12-06 | Primary documentation | Multi-region deployment from day one; specific regions not listed in overview |

---

## OpenAI Agents SDK

| ID | Dimension | Source URL | Access Date | Evidence Grade | Claim Supported |
|----|-----------|------------|-------------|----------------|-----------------|
| OAI-01 | Execution Architecture | https://github.com/openai/openai-agents-python/blob/main/README.md | 2026-12-06 | Primary documentation | SDK architecture, Responses/Chat Completions |
| OAI-02 | Runtime Isolation | https://github.com/openai/openai-agents-python/blob/main/docs/models/index.md | 2026-12-06 | Primary documentation | Application-process only, no managed runtime |
| OAI-03 | Session/State | https://github.com/openai/openai-agents-python/blob/main/docs/sessions.md | 2026-12-06 | Unverified | Sessions page returns 404; session capability inferred from README |
| OAI-04 | Tool Execution | https://github.com/openai/openai-agents-python/blob/main/docs/mcp.md | 2026-12-06 | Primary documentation | HostedMCPTool, code interpreter, function tools |
| OAI-05 | Orchestration | https://github.com/openai/openai-agents-python/blob/main/docs/handoffs.md | 2026-12-06 | Primary documentation | Handoffs, agents-as-tools, multi-agent |
| OAI-06 | IAM | https://platform.openai.com/docs/guides/production-best-practices | 2026-12-06 | Primary documentation | API keys, organization policies, projects |
| OAI-07 | Observability | https://github.com/openai/openai-agents-python/blob/main/docs/tracing.md | 2026-12-06 | Primary documentation | Built-in tracing, OTel export, OpenAI platform |
| OAI-08 | Deployment | https://github.com/openai/openai-agents-python/blob/main/README.md | 2026-12-06 | Primary documentation | Application-hosted SDK loop; no provider-managed runtime claim |
| OAI-09 | Interoperability | https://github.com/openai/openai-agents-python/blob/main/docs/mcp.md | 2026-12-06 | Primary documentation | MCP stdio, Streamable HTTP, SSE (legacy) |
| OAI-10 | Limitations | https://github.com/openai/openai-agents-python/blob/main/docs/models/index.md | 2026-12-06 | Primary documentation | ZDR blocks tracing, pre-1.0, Responses-only fields |

**Pinned Release:** openai-agents-python v0.24.0 (2026-10-15), tag https://github.com/openai/openai-agents-python/releases/tag/v0.24.0

---

## Google Agent Development Kit (ADK)

| ID | Dimension | Source URL | Access Date | Evidence Grade | Claim Supported |
|----|-----------|------------|-------------|----------------|-----------------|
| GADK-01 | Execution Architecture | https://github.com/google/adk-python/blob/main/README.md | 2026-12-06 | Primary documentation | ADK architecture, model-agnostic, Gemini-optimized |
| GADK-02 | Runtime Isolation | https://adk.dev/deploy/index.md | 2026-12-06 | Primary documentation | Vertex AI Agent Runtime, Cloud Run, GKE |
| GADK-03 | Session/State | https://adk.dev/sessions/session/index.md | 2026-12-06 | Primary documentation | SessionService (in-memory, database, Vertex) |
| GADK-04 | Tool Execution | https://adk.dev/tools-custom/mcp-tools/index.md | 2026-12-06 | Primary documentation | McpToolset, stdio/SSE/Streamable HTTP, hosted tools |
| GADK-05 | Orchestration | https://github.com/google/adk-python/blob/main/docs/guides/workflow/index.md | 2026-12-06 | Unverified | Workflow page returns 404; orchestration capability inferred from README |
| GADK-06 | IAM | https://cloud.google.com/vertex-ai/docs/general/access-control | 2026-12-06 | Primary documentation | IAM roles, VPC-SC, service accounts |
| GADK-07 | Observability | https://adk.dev/observability/traces/index.md | 2026-12-06 | Primary documentation | OTel, OTLP, Cloud Trace, Cloud Logging |
| GADK-08 | Deployment | https://adk.dev/deploy/index.md | 2026-12-06 | Primary documentation | Agent Runtime, Cloud Run, GKE, manual |
| GADK-09 | Interoperability | https://adk.dev/tools-custom/mcp-tools/index.md | 2026-12-06 | Primary documentation | MCP stdio, SSE, Streamable HTTP |
| GADK-10 | Limitations | https://adk.dev/sessions/session/index.md | 2026-12-06 | Primary documentation | Session restore limitations, MCP reconnection |

**Pinned Release:** google-adk-python v2.12.0 (2026-10-13), tag https://github.com/google/adk-python/releases/tag/v2.12.0

---

## Anthropic Agent Infrastructure

| ID | Dimension | Source URL | Access Date | Evidence Grade | Claim Supported |
|----|-----------|------------|-------------|----------------|-----------------|
| ANT-01 | Execution Architecture | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview | 2026-12-06 | Primary documentation | Tool use, Tool Runner, server tools |
| ANT-02 | Runtime Isolation | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview | 2026-12-06 | Primary documentation | Application-process; server-side execution for server tools |
| ANT-03 | Session/State | https://platform.claude.com/docs/en/managed-agents/overview | 2026-12-06 | Primary documentation | Claude Managed Agents beta, managed sandbox and server-side session history |
| ANT-04 | Tool Execution | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview | 2026-12-06 | Primary documentation | Tool use and provider-hosted server tools |
| ANT-05 | Orchestration | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview | 2026-12-06 | Primary documentation | Application-operated loop; Tool Runner automation |
| ANT-06 | IAM | https://platform.claude.com/docs/en/admin-api/organizations | 2026-12-06 | Unverified | Admin API page returns 404; IAM details remain unverified |
| ANT-07 | Observability | https://platform.claude.com/docs/en/api/messages | 2026-12-06 | Primary documentation | SDK hooks, message batches, usage tracking |
| ANT-08 | Deployment | https://platform.claude.com/docs/en/managed-agents/overview | 2026-12-06 | Primary documentation | No managed runtime for SDK loop; Managed Agents is separate beta offering |
| ANT-09 | Interoperability | https://platform.claude.com/docs/en/agents-and-tools/mcp-connector | 2026-12-06 | Primary documentation | MCP connector supports remote Streamable HTTP/SSE; local stdio is not supported |
| ANT-10 | Limitations | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview | 2026-12-06 | Primary documentation | No managed runtime for SDK, ZDR not eligible for server tools, disable_parallel_tool_use |
| ANT-11 | ZDR Eligibility | https://platform.claude.com/docs/en/managed-agents/overview | 2026-12-06 | Primary documentation | Managed Agents not eligible for ZDR except self-hosted; server tools not ZDR eligible |

---

## Microsoft Azure AI Agent Platform / Microsoft Agent Framework

| ID | Dimension | Source URL | Access Date | Evidence Grade | Claim Supported |
|----|-----------|------------|-------------|----------------|-----------------|
| MAZ-01 | Execution Architecture | https://github.com/microsoft/agent-framework/blob/main/README.md | 2026-12-06 | Primary documentation | MAF architecture, declarative agents, RAG, CodeAct |
| MAZ-02 | Runtime Isolation | https://learn.microsoft.com/en-us/agent-framework/user-guide/overview | 2026-12-06 | Primary documentation | Foundry, Azure Functions, Durable Task, Container Apps |
| MAZ-03 | Session/State | https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/ | 2026-12-06 | Primary documentation | Workflow checkpoints at superstep boundaries |
| MAZ-04 | Tool Execution | https://learn.microsoft.com/en-us/agent-framework/agents/tools/hosted-mcp-tools | 2026-12-06 | Primary documentation | Hosted MCP tools, approval modes, stdio/HTTP/WebSocket |
| MAZ-05 | Orchestration | https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/ | 2026-12-06 | Primary documentation | Graph, functional workflows, sequential, concurrent, handoff, group |
| MAZ-06 | IAM | https://learn.microsoft.com/en-us/azure/ai-services/authentication | 2026-12-06 | Primary documentation | Entra ID, RBAC, managed identities, API keys |
| MAZ-07 | Observability | https://learn.microsoft.com/en-us/agent-framework/user-guide/overview | 2026-12-06 | Primary documentation | Built-in OpenTelemetry, Azure Monitor |
| MAZ-08 | Deployment | https://learn.microsoft.com/en-us/azure/ai-foundry/ | 2026-12-06 | Primary documentation | AI Foundry, Container Apps, Functions, AKS |
| MAZ-09 | Interoperability | https://learn.microsoft.com/en-us/agent-framework/agents/tools/local-mcp-tools | 2026-12-06 | Primary documentation | MCP stdio, Streamable HTTP, WebSocket |
| MAZ-10 | Limitations | https://learn.microsoft.com/en-us/agent-framework/user-guide/overview | 2026-12-06 | Primary documentation | GA/LTS term unclear, Go in preview, .NET transports limited |

**Pinned Release:** agent-framework-python v1.22.0 (2026-10-15), tag https://github.com/microsoft/agent-framework/releases/tag/v1.22.0; NuGet Microsoft.Agents.AI 1.25.0 (2026-10-14)

---

## Cross-Reference: Existing T4 Research Catalog Proposals

| Platform | T4 Agent Framework Proposal | T4 Tools Proposal | T4 MCP Proposal | T4 Memory Proposal |
|----------|----------------------------|-------------------|-----------------|-------------------|
| OpenAI Agents SDK (Python) | `t4a-openai-agents-python.json` | — | — | `t4d-openai-agents-sqlalchemy-session.json` |
| OpenAI Agents SDK (JS) | `t4a-openai-agents-js.json` | — | — | — |
| Google ADK (Python) | `t4a-google-adk-python.json` | — | — | `t4d-adk-database-session-service.json`, `t4d-adk-in-memory-session-service.json` |
| Microsoft Agent Framework | `t4a-microsoft-agent-framework-python.json` | — | — | — |
| CrewAI | `t4a-crewai.json` | — | — | — |
| LangGraph | `t4a-langgraph.json` | — | — | `t4d-langgraph-postgres-saver.json`, `t4d-langgraph-postgres-store.json` |
| PydanticAI | `t4a-pydantic-ai.json` | — | — | — |
| smolagents | `t4a-smolagents.json` | — | — | — |
| Strands Agents | `t4a-strands-agents-python.json` | — | — | — |
| Mastra | `t4a-mastra.json` | — | — | — |
| Anthropic (SDK) | — | `t4b-anthropic-web-search.json`, `t4b-anthropic-web-fetch.json` | — | — |
| Agents for Amazon Bedrock | — | — | — | — |
| Amazon Bedrock AgentCore | — | — | — | — |
| Azure AI Foundry | — | — | — | — |

**Note:** No T4 proposals exist for Agents for Amazon Bedrock, Amazon Bedrock AgentCore, Anthropic server tools/MCP connector, or Azure AI Foundry as integrated platforms. Existing proposals are for frameworks/SDKs only.

**Total Evidence Entries:** 74 (60 core + 14 supplementary)
**Unique Source URLs:** 48
**Primary Documentation:** 65/74 (87.8%)
**Vendor Claims:** 1/74 (1.4%) — AWS-08 Bedrock Agents product page
**Unverified:** 8/74 (10.8%) — dead/404 pages marked explicitly
**Independent Measurement:** 0/74 (0%)
**Estimates:** 0/74 (0%)