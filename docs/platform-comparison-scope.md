# Proposal: cloud agent platform comparison boundary

Status: proposed for the owner of [#11](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/issues/11) and maintainer review; not an accepted taxonomy or completed assessment. Sources checked 2026-12-08.

## Decision to make first

Compare named managed agent offerings at the platform layer, then compare their SDKs in a separate layer. This addresses Warfront1's requests to [define a platform before selecting peers](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/issues/11#issuecomment-7500622676) and [justify dimensions before extending the research](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/pull/12#issuecomment-7500348019).

At review time, main (`f6e9314`) has no comparison methodology. [PR #12 at `4c8669b`](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/blob/4c8669bb577f228e24b5953c3489024281f1cd18/research/matrix/CAPABILITY_MATRIX.md) labels architectural differences but still places SDKs, a vendor and grouped deployment targets alongside managed offerings. This note supplies a proposed prerequisite, not a replacement matrix or a correction of that author's assessments. Issue ownership remains with luke-cline. [T4](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/24), [coverage audit #509](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509) and the [provisional handoff in #6](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/pull/6) retain their existing scope.

## Proposed classification test

Use one **named offering plus an explicit component/deployment boundary** as the comparison unit. A company name, package name or bundle of unrelated hosting targets cannot substitute for that unit. For this study, a **managed agent platform** must satisfy all three tests with primary documentation:

1. **Managed execution:** the provider operates an agent-specific execution service that hosts deployed agent applications or operates their agent loop. A model inference endpoint alone does not qualify.
2. **Managed lifecycle:** the service documents deployment/creation, invocation and ongoing operation of agents as service resources. A library's local runner or a generic container deployment recipe alone does not qualify.
3. **Agent operations:** the offering documents at least one agent-oriented operational facility beyond inference, such as session state, agent identity, tool execution or tracing. Name the component supplying it and whether it is built in, optional or separately configured.

A failed test excludes the unit from the platform peer set; missing evidence leaves classification **unresolved**, not failed. Record the exact product/component, deployment mode, documented maturity, region applicability, source URL, access date and passage supporting each decision. Classification establishes comparability of operational responsibility, not feature parity, security assurance or quality.

Classify an installable library/framework separately as **SDK/framework** when the assessed unit supplies application code/primitives rather than a provider-operated deployment service. A hosted tool or model API is a **supporting service** unless its own offering passes the three tests. A general hosting target is **compute infrastructure** unless the named agent service built on it passes. Composite products can appear at multiple layers with distinct boundaries; never inherit one component's guarantee across the bundle.

## Worked boundary examples

These are documentation-based classification examples, not a provider capability matrix. None was runtime-tested; documented availability is not a claim about access in every account or region.

- **Amazon Bedrock AgentCore, bounded to AgentCore Runtime's managed serverless microVM deployment.** Proposed platform inclusion: AWS documents hosting and running agent code, cloud deployment and managed sessions (tests 1–2), plus agent identity and tracing (test 3). The [Runtime guide](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agents-tools-runtime.html) also describes a distinct Instances mode; do not transfer its behavior or limits into this boundary. The broader AgentCore suite is context, not an assertion that every component is included in every runtime deployment.
- **Google's Gemini Enterprise Agent Platform, bounded to its managed Agent Runtime.** Proposed platform inclusion: the current [Scale your agents guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale) documents managed agent deployment and operation (tests 1–2), with access management and observability (test 3). The page currently uses “Gemini platform”; retain the exact cited title and component when names change. Sessions and Memory Bank are separately identified services, not implied properties of every SDK invocation. This runtime is a comparable managed execution boundary to AgentCore Runtime; the comparison does not include Cloud Run or GKE as interchangeable peers.

Separate SDK examples:

- **OpenAI Agents SDK (Python package):** the [SDK introduction](https://openai.github.io/openai-agents-python/) documents installation, a Python runner, handoffs, function tools and sessions. The package alone does not meet the provider-operated service/lifecycle tests. Hosted APIs, tracing destinations and sandbox providers used with it need their own boundaries; this is not a claim that OpenAI has no managed services.
- **Google ADK (framework):** the [ADK documentation](https://adk.dev/) describes an open-source development framework and package installation. ADK alone is not the managed Agent Runtime service described above. Deploying an ADK application to that service creates a platform-plus-framework configuration; it does not turn all ADK deployments into managed-platform deployments.

## Dimension boundaries

Retain #11's ten questions as nested fields rather than ten independent scores. These six groups answer distinct operational questions; evidence belongs to the component and layer that supplies the behavior.

| Proposed group | Question and boundary | Mapping to #11 |
| --- | --- | --- |
| Execution and deployment | Who runs the agent loop and workload, and how is it deployed/updated? Treat runtime isolation as a subfield specifying process/session/tenant and network boundaries; an IAM feature alone is not isolation evidence. | Execution architecture; runtime isolation; deployment architecture |
| State lifecycle | What persists across turns, restarts and sessions; who stores it; what are retention/deletion boundaries? Distinguish conversation history, runtime filesystem, checkpoints and long-term memory. | Session and state persistence |
| Tool execution | Who implements and executes an ordinary custom function/API tool, a provider-defined hosted tool and an MCP tool? Record dispatch, credentials, approvals and failure responsibility separately. MCP support does not imply custom-tool execution support. | Tool execution |
| Orchestration and interoperability | Who supplies control flow, delegation and approval/resume semantics? Separately record model, SDK and protocol interchange boundaries. Library orchestration is not a managed-service guarantee. | Agent orchestration; interoperability |
| Access control | Which principal can invoke an agent, reach tools or access state, and where is authorization enforced? Keep identity evidence separate from execution isolation. | Identity and access management |
| Observability | Which events/traces are emitted, stored and exportable, and by whom? Distinguish SDK instrumentation from the hosted collection service. | Observability and tracing |

Attach **operational limitations** (the tenth original dimension) to every applicable group: region, maturity, quota, retention, deployment-mode and configuration constraints. Do not score undocumented limits as absent. SDK comparisons may reuse the questions but must report SDK primitives and application responsibilities in a separate section; never rank them against managed-service guarantees.

## Proposed issue acceptance gates

These boxes are intentionally open. Approval of this proposal would settle methodology only; it would not close #11 or approve #12.

- [ ] The existing issue owner and maintainers accept or revise the definition, deployment boundaries and dimension grouping on #11 before further matrix work.
- [ ] They approve exact named offerings for all five original provider areas, explicitly resolving the SDK-only OpenAI/Google targets and ambiguous Anthropic/Azure labels. The two examples above do not establish five-provider coverage; unresolved candidates stay unresolved until sourced. Any reduction or substitution requires an explicit scope decision.
- [ ] Every admitted platform has a primary-source passage for each classification test. Each later capability claim names its responsible component, layer and configuration; external APIs and optional integrations are not reported as native by implication.
- [ ] Every approved target covers all ten original questions through the grouping above. Record documented capability, documented non-support, unknown/unverified, or not applicable **with a reason**. Missing/failed sources mean unverified, never non-support. Documentation-based claims remain distinct from independently tested behavior.
- [ ] Reuse accepted T4 findings by reference, reconcile boundaries with #509, and keep any #6 crosswalk provisional and independently reviewable. Existing research owners review reuse; this proposal neither changes contracts nor creates catalog records.
- [ ] The owner revises the existing assessment work after scope agreement. Its detailed assessments, evidence register and gap analysis still need their own source and maintainer review. This note adds no version checks, provider integration, runtime experiment or deployment.
