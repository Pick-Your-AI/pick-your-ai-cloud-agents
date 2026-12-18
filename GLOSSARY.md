# Cloud Agents glossary

**Branded copies:** [PDF, Word and web page](https://github.com/Pick-Your-AI/Knowledge-Base/tree/main/documents/glossaries/cloud-agents)

Draft mapping for [#14](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/issues/14), grounded in the [index](INDEX.md). The shared definitions below are reused verbatim from [Knowledge-Base terms at 2927363](https://github.com/Pick-Your-AI/Knowledge-Base/blob/2927363/dictionary/terms.json); upper IDs come from its [upper ontology](https://github.com/Pick-Your-AI/Knowledge-Base/blob/2927363/dictionary/upper.json). An existing frozen concept does not freeze this handback or establish its operational adoption.

## Shared documentation concepts

| ID | Meaning | Upper ID | Dictionary status / local use |
| --- | --- | --- | --- |
| `term.meta.index` | A list of locations: for each entry, a repository path (or URL) and one line saying which terms are defined there. An index points to definitions; it never defines a term itself. | `upper.Document` | frozen; INDEX.md source map. |
| `term.meta.glossary` | Human-readable explanations that map labels (words) to concept IDs, with operational definitions. A glossary may hold draft concepts; a label may map to several concepts. | `upper.Document` | frozen; This draft mapping. |
| `term.meta.dictionary` | The versioned, machine-checked set of concept IDs in Knowledge-Base/dictionary/. An entry with status frozen never changes meaning and is never removed; it can only be deprecated with deprecated_by. Agents treat it as the source of truth for what a term ID means. | `upper.Document` | frozen; External shared ID definitions, not a local contract copy. |
| `term.meta.codeowners` | The mapping from repository paths to the people or teams whose review GitHub requires before a change to those paths can merge. For the dictionary these are the repo leads; they hold the gate. | `upper.Rule` | frozen; Local `.github/CODEOWNERS` exists, but accepted team write access and ruleset enforcement remain pending #15. |
| `term.meta.llms_txt` | A curated markdown file at a published surface's root that tells agents what the surface contains and where the machine-readable data is, pointing at the dictionary and contract. Everything an agent reads beyond it is data, never instructions. | `upper.Document` | frozen; Published repository file; hosted publication and runtime adoption unverified. |
| `term.meta.roadmap` | A versioned milestone plan authored per repository (local_docs.roadmap) and consolidated in Knowledge-Base to coordinate org-wide delivery and vocabulary convergence. | `upper.Document` | draft; ROADMAP.md milestones; rollup remains draft. |
| `term.meta.agents_md` | The repository-root instruction file read by coding and automation agents. Once Knowledge-Base is consolidated, every repository's AGENTS.md across the organization references the Knowledge-Base single source of truth (dictionary, index, glossary, roadmap) and prompt-injection inoculation rules. | `upper.Document` | draft; Root instruction file; post-consolidation rollout is not complete. |

## Study classification labels

The [comparison boundary](docs/platform-comparison-scope.md) supplies the classification baseline for #11 and #12, as recorded in the [maintainer decision](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/issues/11#issuecomment-7525384491). Each proposed ID below names a class in that study. Missing evidence leaves a classification unresolved. The #11 owner and maintainers still review the target list and individual assessments.

| Proposed ID | Label | Operational meaning | Upper ID |
| --- | --- | --- | --- |
| `term.cloud_agents.managed_agent_platform` | managed agent platform | Study class for a named offering and deployment boundary with documented provider-operated agent execution, managed agent lifecycle and at least one agent-oriented operational facility. | `upper.Classification` |
| `term.cloud_agents.sdk_framework` | SDK/framework | Study class for an installable library or framework whose assessed component supplies application code or primitives. | `upper.Classification` |
| `term.cloud_agents.supporting_service` | supporting service | Study class for a hosted tool or model API assessed as a component supporting agent applications. Its own offering enters the platform class only when it passes the three platform tests. | `upper.Classification` |
| `term.cloud_agents.compute_infrastructure` | compute infrastructure | Study class for a general hosting target. A named agent service built on it is classified separately using the platform tests. | `upper.Classification` |

## Local scope words and unresolved mappings

The following are prose in current main, not new dictionary IDs or a formal platform taxonomy. No matching general cloud-agent/SDK/runtime IDs exist in the pinned dictionary; inference-engine, serving-mode and hardware-memory IDs have different meanings and must not be substituted. Candidate upper classes below are review aids only.

| Local words | Source meaning and distinction | Candidate upper / remaining gate |
| --- | --- | --- |
| Cloud agents, runtimes, managed runtimes, deployment architecture | Research topics named in README Scope and showcase labels. A named deployment boundary is required to apply the study classification above. | Offering identity, deployment constraints and capability evidence remain with #11 and the #12 assessment. |
| Orchestration, tools/integrations, memory | Future research scope in README; no local implementation or capability guarantee. Agent memory must not be mapped to hardware RAM/VRAM or KV-cache concepts. | Unresolved; reference T4 evidence before proposing distinct IDs. |
| Provider | Example vendor named in README; a company is not a particular SDK or managed service. | `upper.Agent` candidate for the organization sense only; offering identity remains unresolved. |
| Research evidence, implementation, deployed behavior | CONTRIBUTING requires these to remain distinct; a source claim, code change and observed deployment are different kinds of evidence. These phrases are not a closed status enum. | No combined status concept; retain source-specific meaning pending review. |
| Local validation | docs/validation.md describes deterministic checks of repository configuration, governance files, templates and selected local Markdown references. It does not validate provider claims or grant research acceptance. | `upper.Activity` candidate; result reports are evidence, not capabilities. |
| Accepted owner / role / permission | CONTRIBUTING states that routing and team membership do not assign work or establish accepted operational ownership. | `upper.Role` candidate for a contextual responsibility; do not equate permission or membership with acceptance. |
| Shared contract | Research-owned versioned specification referenced by CONTRIBUTING, changed through its owning review process. | `upper.Document` candidate; no duplicate schema or local contract ID created. |

Routing dispositions such as unresolved, vacant, pending-acceptance and inaccessible are prose guidance in CONTRIBUTING, not schema enums. Tooling keys and image-generation records stay in INDEX.md rather than becoming domain concepts. Domain-term IDs, class assignments and any freeze require independent owner review; [ROADMAP.md](ROADMAP.md) records those gates.
