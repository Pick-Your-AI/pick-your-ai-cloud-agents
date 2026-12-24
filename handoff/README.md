# Provisional agent-platform catalog handoff

**Status: provisional and unaccepted.** This is a bounded producer-side proposal. It shows how
existing, public T4 research could reach the catalog pipeline as *agent-platform* records. It does
not start an application, live provider integration, deployment or paid call. It adds no new
capability, price or measurement claim. No producer owner, receiving owner or
[research #40](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/40) decision has
accepted it.

## Why a platform record

T4 research already catalogs frameworks, memory stores, tools and MCP servers one component at a
time. It also separates *application-operated orchestration*, *provider-operated orchestration*
and *provider-hosted tools/MCP*
([agent-framework.md, execution arrangements](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/01608126652bd67bafd61763039a2e2d9ffaf8e1/research/T4-agents-integrations/agent-framework.md)).
A vendor "agent platform" bundles several of these. This record keeps each part as a separately
typed element, so no part inherits another part's kind, operator or evidence.

| Role | Meaning | Operator |
| --- | --- | --- |
| `sdk_framework` | A library the application runs in its own process | application |
| `managed_runtime` | A provider-operated place the agent runs (a documented deployment target) | provider |
| `compute_infrastructure` | A general hosting target, not an interchangeable managed agent platform peer | provider |
| `hosted_tool` | Tool execution the provider performs, such as hosted MCP | provider |
| `session_store` | Session or memory persistence offered by the SDK | as evidenced |
| `telemetry_service` | Vendor-operated trace or telemetry export | provider |
| `model_offering` | A model the platform uses; normally `unknown` here, because T1 records own models | as evidenced |

## Files

- [`agent-platform-record.schema.json`](agent-platform-record.schema.json) defines
  `cloud-agents-agent-platform-draft-0.0.1`. Every record has `decision_status: provisional` and
  `publication_state: withheld`.
- [`fixtures/openai-agents.provisional.json`](fixtures/openai-agents.provisional.json) and
  [`fixtures/google-adk.provisional.json`](fixtures/google-adk.provisional.json) restate rows from the
  T4 register (A34–A48) and catalog proposals at research commit `01608126652bd67bafd61763039a2e2d9ffaf8e1`.
  Each element cites one of two kinds of evidence:
  - a register ID plus a URL from that register row;
  - a URL from the provenance of the referenced proposal, pinned by sha256.

  An element with `status: unknown` must give a reason and carries no catalog reference.
- [`../scripts/validate_handoff.py`](../scripts/validate_handoff.py) runs the schema and identity
  checks. With `--research <checkout>` it also checks the basis document hash, each register ID and
  URL, and each proposal's id, kind and hash against the pinned commit. For an SDK with a
  catalog reference, a named release must match the proposal's version exactly. A null version
  stays unspecified. Hosted services do not inherit SDK release numbering. These checks read
  local Git objects only.

## Example-to-builder mapping

The catalog pipeline crosswalk (`catalog-pipeline` `src/directory/crosswalk.json`, rules `CA-*`)
receives these records. By default it **quarantines** every record whose producer status is
provisional. The preview below applies only when a caller explicitly opts in.

| Fixture element | Role | Builder v1 kind | Disposition |
| --- | --- | --- | --- |
| `openai.agents-sdk-python`, `openai.agents-sdk-js`, `google.adk-python` | sdk_framework | `agent_framework` | **Already represented.** Links to the existing research proposals `agent_framework.openai-agents-python`, `agent_framework.openai-agents-js` and `agent_framework.google-adk-python`. No second item is created. |
| `openai.agents-sdk-python.sqlalchemy-session`, `google.adk-python.*-session-service` | session_store | `memory_store` | **Already represented.** Links to the existing `memory_store.*` research proposals. |
| `google.agent-runtime` | managed_runtime | `hosting_platform` or `deployment_target` | **Ambiguous.** A deployment target is not yet a qualified managed agent platform peer. Plans, regions and prices are not captured. |
| `google.cloud-run`, `google.gke` | compute_infrastructure | `hosting_platform` or `deployment_target` | **Rejected as platform peers.** These are general compute targets; a named agent service built on them requires a separate managed-runtime boundary and classification. |
| `openai.hosted-mcp-tool` | hosted_tool | `tool` or `mcp_server` | **Ambiguous.** Hosted MCP makes the provider the MCP client. The remote servers it reaches are separate `mcp_server` items. |
| `openai.agents-tracing` | telemetry_service | `monitoring_stack` | **Candidate.** The required spec facts are not in the record. |
| `openai.default-model`, `google.gemini-models` | model_offering | `model` | **Rejected while unknown.** No model is named. A model needs a T1 identity. |

## Decisions still required

1. Producer ownership of this record type, and whether agent platforms belong in this repository
   or stay as research T4 notes.
2. Whether `managed_runtime` maps to `hosting_platform`, `deployment_target` or a v1-successor kind
   (research #40, with the T2/T6 owners).
3. How a provider-hosted tool projects into a builder kind (T4 tools and MCP owners).
4. Receiving-owner acceptance in the catalog pipeline before its default quarantine is lifted.

Run `python scripts/validate_handoff.py [--research <checkout>]` and
`python -m unittest discover -s tests -v`. Set `PYA_RESEARCH_CHECKOUT` to include the pinned research
checks. Both need `jsonschema` (see `requirements-validation.txt`).
