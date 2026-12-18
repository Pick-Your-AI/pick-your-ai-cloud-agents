# Agents for Amazon Bedrock (Classic) — Technical Assessment

**Platform:** Agents for Amazon Bedrock (Classic)
**Assessment Date:** 2026-12-06
**Primary Sources:** AWS Bedrock User Guide (accessed 2026-12-06)
**Evidence Grade:** Primary documentation
**Status:** Maintenance mode (no new signups; successor is Amazon Bedrock AgentCore)

---

## 1. Agent Execution Architecture

**Type:** Provider-managed orchestration service (Legacy/Classic)

**Architecture:**
- Agent creation via `CreateAgent` API with foundation model, instruction, action groups
- Invocation via `InvokeAgent` with session management
- Provider handles model inference, tool execution, orchestration loop
- Supports both **Bedrock Converse API** and **InvokeAgent** patterns
- **Maintenance Mode Notice:** "You can no longer sign up for Amazon Bedrock Agents (now Amazon Bedrock Agents Classic). If you already use Agents Classic, you can continue to use it."

**Model API Surface:**
- Bedrock Converse API (unified across models)
- Foundation model selection via model ID (Claude, Titan, Llama, etc.)
- Guardrails integration via `guardrailIdentifier`

**Orchestration Owner:** Provider (Bedrock service)

**Evidence:** [AWS-01] https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html

---

## 2. Runtime Isolation

**Mechanisms:**
- **VPC Integration:** Agents can run in customer VPC via VPC endpoints
- **IAM Execution Roles:** Service role with least-privilege permissions
- **Encryption:** KMS customer-managed keys (CMK) for data at rest
- **Network Isolation:** Private subnets, VPC endpoints, no public internet required
- **Data Isolation:** Customer data not used for model training

**Evidence:** [AWS-02] https://docs.aws.amazon.com/bedrock/latest/userguide/security.html

---

## 3. Session and State Persistence

**Session Management:**
- Native session IDs managed by Bedrock
- `sessionId` parameter in `InvokeAgent` for continuity
- Automatic session state management (conversation history, context)

**Memory:**
- Short-term: Conversation history within session
- Long-term: Not natively integrated; requires external store (DynamoDB, OpenSearch)
- Session attributes for custom state

**Evidence:** [AWS-03] https://docs.aws.amazon.com/bedrock/latest/userguide/agents-session.html (Unverified: page returns 404; inferred from AWS-01)

---

## 4. Tool Execution

**Action Groups (Primary Tool Mechanism):**
- **Lambda Functions:** Custom business logic, external API calls
- **OpenAPI Schemas:** Direct HTTP API integration
- **Knowledge Bases:** RAG via Bedrock Knowledge Bases
- **Code Interpreter:** Built-in Python execution environment (sandboxed)

**Execution Model:**
- Provider executes tools on behalf of agent
- Synchronous and asynchronous patterns
- Tool results fed back into orchestration loop

**Evidence:** [AWS-04] https://docs.aws.amazon.com/bedrock/latest/userguide/agents-action-groups.html

---

## 5. Agent Orchestration

**Multi-Agent:**
- Supervisor/agent hierarchy via agent aliases
- `InvokeAgent` can route to specialized agents
- Collaboration via shared session context

**Orchestration Strategies:**
- Sequential, parallel, conditional routing
- Custom orchestration via Lambda action groups
- Guardrails for output validation

**Human-in-the-Loop:**
- Action group confirmation prompts
- Custom approval workflows via Lambda

**Evidence:** [AWS-05] https://docs.aws.amazon.com/bedrock/latest/userguide/agents-orchestration.html (Unverified: page returns 404; inferred from AWS-01)

---

## 6. Identity and Access Management

**Authentication:**
- AWS SigV4 via IAM credentials
- Cross-account via resource policies
- Service roles for agent execution

**Authorization Granularity:**
- Action-level: `bedrock:InvokeAgent`, `bedrock:CreateAgent`, etc.
- Resource-level: Agent ARN, agent alias ARN
- Condition keys for context-aware policies

**Cross-Account:**
- Resource-based policies on agent
- IAM roles for cross-account invocation

**Evidence:** [AWS-06] https://docs.aws.amazon.com/bedrock/latest/userguide/security_iam.html

---

## 7. Observability and Tracing

**Metrics (CloudWatch):**
- Invocation count, latency, token usage, error rates
- Custom metrics via Lambda action groups

**Logging (CloudWatch Logs):**
- Invocation logs, tool execution traces
- Configurable log levels

**Tracing (X-Ray):**
- Distributed tracing across agent invocations
- Tool execution spans
- Integration with AWS X-Ray console

**Audit (CloudTrail):**
- All API calls logged
- Data events for invocation tracking

**Evidence:** [AWS-07] https://docs.aws.amazon.com/bedrock/latest/userguide/monitoring.html

---

## 8. Deployment Architecture

**Managed Service (Legacy):**
- Fully managed by AWS
- No infrastructure provisioning
- Regional endpoints
- **No new signups accepted** — maintenance mode

**Regional Availability:**
- 15+ AWS regions (US East/West, EU, Asia Pacific)
- Region-specific model availability

**Endpoints:**
- Regional REST endpoints
- VPC endpoints for private access

**Evidence:** [AWS-08] https://aws.amazon.com/bedrock/agents/ (Vendor claim: regional availability)

---

## 9. Interoperability

**MCP Support:**
- Preview support for Model Context Protocol
- Can act as MCP client to external servers
- Agent aliases for multi-agent routing

**Agent-to-Agent:**
- Supervisor agent pattern via aliases
- Shared session context for collaboration

**External Systems:**
- Lambda for arbitrary integration
- OpenAPI for HTTP APIs
- Knowledge Bases for RAG

**Evidence:** [AWS-09] https://docs.aws.amazon.com/bedrock/latest/userguide/agents-mcp.html (Unverified: page returns 404; MCP support unverified)

---

## 10. Operational Limitations

**Service Quotas:**
- Agents per account: 1,000 (adjustable)
- Action groups per agent: 10
- Concurrent invocations: 50 (adjustable)
- Session duration: 24 hours max

**Regional Limits:**
- Model availability varies by region
- Not all features in all regions
- Cross-region invocation not supported

**Model Access:**
- Requires model access request for some models
- Foundation model versions managed by AWS

**Pricing:**
- Pay-per-invocation + token usage
- No free tier for Agents

**Maintenance Status:**
- **No new signups** — "You can no longer sign up for Amazon Bedrock Agents (now Amazon Bedrock Agents Classic)"
- Successor: Amazon Bedrock AgentCore
- Existing users can continue using Classic

**Evidence:** [AWS-10] https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html; [AWS-01] Classic notice

---

## Confirmed Capabilities Summary

| Dimension | Status | Evidence Grade |
|-----------|--------|----------------|
| Execution Architecture | ✅ Confirmed | Primary documentation |
| Runtime Isolation | ✅ Confirmed | Primary documentation |
| Session/State | 🔍 Unverified | Unverified (page 404) |
| Tool Execution | ✅ Confirmed | Primary documentation |
| Orchestration | 🔍 Unverified | Unverified (page 404) |
| IAM | ✅ Confirmed | Primary documentation |
| Observability | ✅ Confirmed | Primary documentation |
| Deployment | ✅ Managed (Legacy/Classic) | Vendor claim |
| Interoperability | 🔍 Unverified | Unverified (page 404) |
| Limitations | ✅ Documented | Primary documentation |

---

## Unknowns / Gaps

| Gap | Reason |
|-----|--------|
| MCP client transport details | Preview docs don't specify stdio/HTTP/SSE |
| MCP protocol version support | Not documented in preview |
| Code interpreter sandbox limits | Not publicly documented |
| Cross-region agent collaboration | Not supported per docs |
| Long-term memory integration | Requires external store (not native) |
| Future maintenance timeline | Not specified |

---

## Compatibility with T4 Research

| T4 Component | Alignment |
|--------------|-----------|
| Agent Framework | Not a framework — provider-managed service (legacy) |
| Tools | Action groups map to `tool` kind; code interpreter = hosted tool |
| MCP Servers | MCP client (preview) — not a server |
| Agent Memory | Session management only; no long-term memory kind |

**Conclusion:** Bedrock Agents (Classic) is a **legacy managed agent service** in maintenance mode. Distinct from Amazon Bedrock AgentCore. Complementary to T4 component research.