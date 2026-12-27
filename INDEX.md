# Cloud Agents vocabulary index

Source map for [#13](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/issues/13), checked against main `25eb045` and guarded by `tests/test_vocab_index.py`. Read the [glossary](GLOSSARY.md) for meanings and gaps and the [roadmap](ROADMAP.md) for pending decisions. This repository is a research collaboration shell with a repository validator; it has no domain schema, database, formal domain enum or accepted provider capability catalog.

| Source | What it establishes |
| --- | --- |
| [README.md](README.md) | Research scope words, related T4 research and coverage audit; named providers are examples, not assessed platform identities. |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Ownership, evidence/implementation/deployment distinction, contract ownership, review and routing rules. |
| [AGENTS.md](AGENTS.md) | Contributor-agent boundaries and treatment of external source text. |
| [SUPPORT.md](SUPPORT.md) | Public intake, sanitized evidence and private-reporting boundaries. |
| [PR template](.github/PULL_REQUEST_TEMPLATE.md) / [issue template](.github/ISSUE_TEMPLATE/question.md) | Change, validation and routing-context fields; these are document fields, not domain enums. |
| [Validation guide](docs/validation.md), [validator](scripts/validate_repository.py), [tests](tests/test_repository_validation.py) | Local repository conformance checks, exit codes and supported validation scope; a passing check is not research acceptance. |
| [Showcase config](.github/showcase.yml) / [render metadata](docs/images/.showcase.json) | Tooling labels and rendering metadata; not platform capabilities or a domain taxonomy. |
| [paseo.json](paseo.json) | Worktree setup/teardown and diff-check command vocabulary. |
| [Pullfrog workflow](.github/workflows/pullfrog.yml) | Manual workflow-dispatch agent entry point accepting a caller prompt; ingestion and prompt-rule enforcement are not verified. |
| [Targeted review workflow](.github/workflows/pullfrog-routine.yml) | Runs targeted reviews of pull request changes and publishes code findings. |
| [Final review workflow](.github/workflows/pullfrog-final.yml) | Runs independent reviews of the merge candidate and reports the final verdict. |
| [Review context reader](.github/scripts/pullfrog_context.py) | Collects the candidate diff and its related source, issue, and CI evidence. |
| [Targeted review controller](.github/scripts/pullfrog_routine.py) | Prepares a targeted review and publishes verified findings on changed lines. |
| [Final review controller](.github/scripts/pullfrog_final.py) | Verifies specialist results and records the verdict for the reviewed revision. |
| [CODEOWNERS](.github/CODEOWNERS) | Scoped review ownership for vocabulary foundation files and brand-check exceptions; branch-protection enforcement remains separate. |
| [Image prompt record](assets/PROMPTS.md) | Historical icon-generation provenance, not an active external-text reader. |
| [comparison boundary](docs/platform-comparison-scope.md) | Study-specific classification tests for managed platforms, SDKs/frameworks, supporting services and compute infrastructure. |
| [Research summary](research/RESEARCH_SUMMARY.md) | Phase A research effort summary and deliverable inventory. |
| [Evidence register](research/evidence/EVIDENCE_REGISTER.md) | Dated source URLs, evidence grades and supported claims for the platform assessment. |
| [Capability matrix](research/matrix/CAPABILITY_MATRIX.md) | Cross-offering capability comparison across execution, isolation, state, tools, orchestration and operations. |
| [Gap analysis](research/matrix/GAP_ANALYSIS.md) | Unresolved claims, evidence gaps and cross-cutting uncertainty findings. |
| [Integration strategy](research/matrix/INTEGRATION_STRATEGY.md) | Provisional crosswalk and deferred integration decisions for T4 and handoff consumers. |
| [Bedrock Classic assessment](research/platforms/AGENTS_FOR_AMAZON_BEDROCK_CLASSIC.md) | Detailed assessment of the legacy managed Bedrock Agents service. |
| [AgentCore assessment](research/platforms/AMAZON_BEDROCK_AGENTCORE.md) | Detailed assessment of the modular Bedrock AgentCore platform. |
| [Anthropic assessment](research/platforms/ANTHROPIC.md) | Detailed assessment of Claude SDK, server tools and Managed Agents. |
| [Azure AI assessment](research/platforms/AZURE_AI.md) | Detailed assessment of Azure AI Foundry and deployment targets. |
| [Glossary](GLOSSARY.md) | Draft repository terms, upper-ontology mappings, and unresolved meanings (`#14`). |
| [Roadmap](ROADMAP.md) | Repository-local milestone rollup and remaining governance/vocabulary gates. |
| [llms.txt](llms.txt) | Published repository-file entry point for agents. |
| [CI workflows](.github/workflows/ci.yml), [brand check](.github/workflows/brand-check.yml), [.brand-check.yml](.brand-check.yml) | Repository CI validation, brand-check workflow, and brand-check exceptions; automation config, not domain vocabulary. |
| [Validation dependencies](requirements-repository-validation.txt) | Pinned Python dependencies for `scripts/validate_repository.py`; tooling config, not domain terms. |
| [License](LICENSE), [.gitignore](.gitignore) | Repository MIT license and Git ignore rules; metadata only, not domain vocabulary. |

The [extracted report](https://github.com/Pick-Your-AI/Knowledge-Base/issues/5#issuecomment-7499795391) is a lead, not an authoritative schema: it predates the validator, omits some instruction/validation sources and suggests non-existent upper IDs such as `Software` and `Process`. Its prose status lists are not enums.

The [maintainer decision](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/issues/11#issuecomment-7525384491) identifies merged [#19](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/pull/19) as the classification baseline for the [#11](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/issues/11) study. The [#12 assessment](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/pull/12) and [#6 producer handoff](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/pull/6) remain proposals. Research-owned [T4](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/24), [#509](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509) and [Contract v1](https://github.com/Pick-Your-AI/pick-your-ai-research/tree/main/contracts/v1) retain their ownership.
