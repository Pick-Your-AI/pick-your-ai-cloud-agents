# Phase B Integration Strategy (Deferred)

**Status:** DEFERRED — Awaiting PR #6 schema stabilization and maintainer confirmation
**Prepared:** 2026-12-06
**Dependencies:** PR #6 author/maintainer confirmation on schema version, branch strategy, integration approach

---

## Prerequisites for Phase B

| Prerequisite | Owner | Status |
|--------------|-------|--------|
| PR #6 schema version confirmed | @CompleteDotTech / @oxfern | PENDING |
| Branch strategy decided (extend PR #6 vs new) | @CompleteDotTech / @oxfern | PENDING |
| Integration approach (handoff/fixtures vs new location) | @CompleteDotTech / @AIalliAI | PENDING |
| Schema decisions resolved: `managed_runtime` mapping | T2/T6 owners | PENDING |
| Schema decisions resolved: `hosted_tool` mapping | T4 tools/MCP owners | PENDING |
| Schema decisions resolved: `model_offering` acceptance | T1 owners | PENDING |
| Multi-runtime platform handling | T2/T6 owners | PENDING |
| Legacy vs current platform distinction | All | PENDING |

---

## Proposed Phase B Work Plan

### Step 1: Schema Confirmation (0.5h)
- Confirm target schema version (`cloud-agents-agent-platform-draft-0.0.1` or successor)
- Confirm target branch (`contrib/completedottech/catalog-handoff-shape-53` or new)
- Confirm fixture location (`handoff/fixtures/` or new)

### Step 2: Schema Decision Resolution (1.5h)
- Engage T2/T6 for `managed_runtime` → `hosting_platform` vs `deployment_target`
- Engage T4 tools/MCP for `hosted_tool` → `tool` vs `mcp_server`
- Engage T1 for `model_offering` acceptance criteria
- Resolve multi-runtime platform handling (AgentCore: Harness + Runtime; Azure: Foundry + Container Apps + Functions)
- Resolve legacy vs current platform distinction (Bedrock Classic vs AgentCore)
- Document decisions in `docs/platform-schema-decisions.md`

### Step 3: Platform Record Creation (6h)
| Platform | Estimated Effort | Notes |
|----------|------------------|-------|
| Agents for Amazon Bedrock (Classic) | 0.75h | Legacy platform; maintenance mode |
| Amazon Bedrock AgentCore | 1.5h | Most complete docs; 2 managed runtimes (Harness, Runtime) |
| OpenAI Agents SDK | 0.5h | Existing PR #6 fixture — validate/update |
| Google ADK (Framework) | 0.5h | Existing PR #6 fixture — validate/update |
| Vertex AI Agent Runtime / Cloud Run / GKE | 0.75h | Managed runtime; GA status unclear |
| Anthropic | 0.75h | No managed_runtime; hosted_tool = server tools (beta) |
| Microsoft Agent Framework (MAF) | 0.5h | Existing T4 proposal; SDK only |
| Azure AI Foundry / Container Apps / Functions | 1.0h | Multiple managed runtimes; complex mapping |

### Step 4: Validation & Crosswalk (2h)
- Validate all 8 records against schema: `python scripts/validate_handoff.py handoff/fixtures/*.json`
- Verify crosswalk to builder v1 kinds (catalog-pipeline `CA-*` rules)
- Update capability matrix with any schema-driven changes
- Document validation results in `docs/platform-schema-compliance.md`

### Step 5: PR Preparation (1h)
- Create PR targeting `main` (or PR #6 branch if extending)
- Include evidence register, capability matrix, gap analysis
- Request review from @CompleteDotTech, @AIalliAI, @oxfern

---

## Record Structure Template (Per Platform)

```json
{
  "schema_version": "cloud-agents-agent-platform-draft-0.0.1",
  "decision_status": "provisional",
  "synthetic": false,
  "publication_state": "withheld",
  "record_id": "agent_platform.<vendor-slug>",
  "platform_vendor": {
    "id": "vendor.<vendor-slug>",
    "name": "<Vendor Name>"
  },
  "research_basis": {
    "repository": "Pick-Your-AI/pick-your-ai-research",
    "commit": "<pinned-commit-sha>",
    "path": "research/T4-agents-integrations/agent-framework.md",
    "sha256": "<file-sha256>"
  },
  "elements": [
    {
      "element_id": "<vendor>.<role>.<slug>",
      "role": "vendor_platform|sdk_framework|managed_runtime|hosted_tool|session_store|telemetry_service|model_offering",
      "name": "<Human-readable name>",
      "version": "<version or null>",
      "operator": "provider|application|unknown",
      "status": "evidenced|unknown",
      "unknown_reason": "<required if status=unknown>",
      "evidence": [
        {
          "basis": "research_register|research_catalog_provenance",
          "register_id": "<T4-register-ID>",
          "source_uri": "<primary-doc-url>"
        }
      ],
      "research_catalog_ref": {
        "path": "catalog/proposals/t4a-<slug>.json",
        "id": "<catalog-id>",
        "kind": "agent_framework|tool|mcp_server|memory_store",
        "sha256": "<proposal-sha256>"
      }
    }
  ],
  "known_unknowns": ["<gap1>", "<gap2>"],
  "limitations": ["<limitation1>", "<limitation2>"]
}
```

---

## Crosswalk Validation Checklist

| Builder v1 Kind | Source T4 Proposals | Platform Coverage |
|-----------------|---------------------|-------------------|
| `agent_framework` | `t4a-openai-agents-python`, `t4a-google-adk-python`, `t4a-microsoft-agent-framework-python`, `t4a-crewai`, `t4a-langgraph`, `t4a-pydantic-ai`, `t4a-smolagents`, `t4a-strands-agents-python`, `t4a-mastra` | ✅ 8/8 platforms (via frameworks) |
| `tool` | `t4b-anthropic-web-search`, `t4b-anthropic-web-fetch`, `t4b-brave-web-search`, `t4b-e2b-sandbox`, `t4b-github-*`, `t4b-gmail-*`, `t4b-n8n-webhook`, `t4b-stripe-*` | ⚠️ Partial — provider-hosted tools not in T4 |
| `mcp_server` | `t4c-atlassian-remote`, `t4c-dbhub`, `t4c-github-*`, `t4c-playwright`, `t4c-reference-*`, `t4c-sentry-remote`, `t4c-stripe-remote` | ⚠️ Provider-hosted MCP not in T4 |
| `memory_store` | `t4d-adk-*`, `t4d-langgraph-*`, `t4d-mem0-oss`, `t4d-openai-agents-sqlalchemy-session` | ⚠️ Platform session services not in T4 |

---

## Evidence Traceability Requirements

Every platform record element MUST include:
1. `evidence.basis` = `research_register` (T4 register ID + URL) OR `research_catalog_provenance` (proposal path + sha256)
2. `source_uri` = primary documentation URL with access date
3. `research_catalog_ref` = T4 proposal path, id, kind, sha256 (when applicable)
4. `unknown_reason` = explicit reason for `status: unknown` elements

---

## Risk Mitigation

| Risk | Mitigation |
|------|------------|
| Schema changes after record creation | Target frozen schema version; document version in record |
| Schema decisions unresolved | Mark affected elements `status: unknown` with explicit reason |
| Crosswalk rejects records | Pre-validate with catalog-pipeline team before PR |
| Maintainer rejects schema | Keep records `provisional`/`withheld`; no production claims |
| Multi-runtime complexity | Create separate `managed_runtime` elements per runtime |
| Legacy vs current confusion | Explicit `legacy: true` flag or separate `vendor_platform` records |

---

## Effort Estimate for Phase B

| Activity | Hours |
|----------|-------|
| Schema confirmation & decisions | 2.0 |
| 8 platform records | 6.0 |
| Validation & crosswalk | 2.0 |
| PR preparation | 1.0 |
| **Total** | **11.0** |

**Exceeds 10-hour budget.** Phase B scope expanded to 8 assessed offerings. Recommend a smaller first implementation or budget adjustment.

---

## Go/No-Go Criteria for Phase B Start

**GO if ALL:**
- [ ] PR #6 schema version confirmed by author/maintainer
- [ ] Branch strategy confirmed
- [ ] `managed_runtime` mapping decision documented
- [ ] `hosted_tool` mapping decision documented
- [ ] Multi-runtime handling decision documented
- [ ] Legacy vs current platform distinction documented
- [ ] Target branch accessible

**NO-GO if ANY:**
- [ ] Schema still in flux
- [ ] No maintainer bandwidth for review
- [ ] Fundamental schema disagreement unresolved

---

## Files to Produce in Phase B

| File | Location | Description |
|------|----------|-------------|
| `agent_platform.bedrock-classic.provisional.json` | `handoff/fixtures/` | Bedrock Classic record |
| `agent_platform.bedrock-agentcore.provisional.json` | `handoff/fixtures/` | AgentCore record |
| `agent_platform.openai-agents.provisional.json` | `handoff/fixtures/` | OpenAI record (update PR #6) |
| `agent_platform.google-adk.provisional.json` | `handoff/fixtures/` | Google ADK record (update PR #6) |
| `agent_platform.vertex-ai-agent-runtime.provisional.json` | `handoff/fixtures/` | Vertex AI Runtime record |
| `agent_platform.anthropic.provisional.json` | `handoff/fixtures/` | Anthropic record |
| `agent_platform.microsoft-agent-framework.provisional.json` | `handoff/fixtures/` | MAF record |
| `agent_platform.azure-ai-foundry.provisional.json` | `handoff/fixtures/` | Azure Foundry record |
| `platform-schema-decisions.md` | `docs/` | Schema mapping decisions |
| `platform-schema-compliance.md` | `docs/` | Validation results |

---

**Phase B remains DEFERRED until prerequisites satisfied.** Phase A research complete and ready for integration.