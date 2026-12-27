<!-- showcase:banner:start -->
<p align="center">
  <img src="docs/images/banner.png" alt="pick-your-ai-cloud-agents by Pick Your AI" width="100%">
</p>
<!-- showcase:banner:end -->

<!-- showcase:nav:start -->
**Pick Your AI** · [All repositories](https://github.com/Pick-Your-AI) · [Docs](docs/) · [Contributing](CONTRIBUTING.md) · [Security](https://github.com/Pick-Your-AI/.github/blob/main/SECURITY.md)
<!-- showcase:nav:end -->

<div align="center">

# Pick Your AI — Cloud Agents

<!-- showcase:badges:start -->
![Language Python](https://img.shields.io/badge/language-Python-115E59)
![Type Workspace](https://img.shields.io/badge/type-Workspace-0F766E)
![License MIT](https://img.shields.io/badge/license-MIT-115E59)
[![CI](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/actions/workflows/ci.yml/badge.svg)](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/actions/workflows/ci.yml)
<!-- showcase:badges:end -->

<!-- showcase:tagline:start -->
**Track early research on cloud agent platforms, SDKs, runtimes and architecture across AWS, OpenAI, Anthropic and others.**
<!-- showcase:tagline:end -->

</div>

---

## About

Research and planning workspace for cloud agent platforms, SDKs, runtimes, and deployment architecture across AWS, OpenAI, Anthropic, and other providers.

A provisional, unaccepted [catalog handoff proposal](handoff/README.md) shows how existing T4 research could reach the catalog pipeline as agent-platform records. It adds no new claims and is not an implementation, provider evaluation or accepted contract.

> [!NOTE]
> **Status: early research collaboration shell (no accepted provider capability catalog yet).** This repository establishes scope boundaries, a proposed platform-comparison classification test, a local vocabulary foundation, and an offline repository validator. Provider evaluations and delivery backlogs remain in review.

- **GitHub Project:** [Pick Your AI — Research — Cloud Agents (#12)](https://github.com/orgs/Pick-Your-AI/projects/12)
- **Teams:** [Cloud Agents](https://github.com/orgs/Pick-Your-AI/teams/cloud-agents) · [Lead Maintainers — Cloud Agents](https://github.com/orgs/Pick-Your-AI/teams/lead-maintainers-cloud-agents)
- **Initial delegated team maintainer:** [@oxfern](https://github.com/oxfern) (live GitHub membership and issue assignments are authoritative)

## Install

Clone the repository and install the pinned validation dependencies (Python 3.11+, PyYAML, Mistune, jsonschema):

```bash
git clone https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents.git
cd pick-your-ai-cloud-agents
python -m pip install -r requirements-repository-validation.txt -r requirements-validation.txt
```

## Quick Start

Install the pinned validation dependencies (Python 3.11+, PyYAML, Mistune, jsonschema) and run the offline repository conformance validator and unit tests:

```bash
python -m pip install -r requirements-repository-validation.txt -r requirements-validation.txt
python scripts/validate_repository.py
python scripts/validate_handoff.py
python -m unittest discover -s tests -v
```

Use `python scripts/validate_repository.py --json` for machine-readable output. Local validation checks governance files, `.github/showcase.yml` and `paseo.json` integrity, `INDEX.md` tracked-file coverage, `llms.txt` prompt-injection inoculation guards, whitespace hygiene, and local Markdown links; it requires no provider credentials or network access, and passing checks does not establish research acceptance.

## Usage

### Repository Map

| Path | Contents |
| --- | --- |
| [docs/platform-comparison-scope.md](docs/platform-comparison-scope.md) | Proposed three-test classification boundary separating **managed agent platforms** (managed execution, managed lifecycle, agent operations) from SDKs/frameworks, supporting services, and compute infrastructure |
| [docs/validation.md](docs/validation.md) | Specification and exit codes for `scripts/validate_repository.py` |
| [INDEX.md](INDEX.md), [GLOSSARY.md](GLOSSARY.md), [ROADMAP.md](ROADMAP.md) | Vocabulary source index, draft glossary mapped to shared Knowledge-Base meta concepts, and local documentation roadmap |
| [llms.txt](llms.txt) & [AGENTS.md](AGENTS.md) | Static agent entry point, prompt-injection inoculation rules, and Pick Your AI brand guidelines |
| `scripts/` & `tests/` | Offline conformance validator (`scripts/validate_repository.py`) and test suites (`test_repository_validation.py`, `test_vocab_index.py`, `test_llms_inoculation.py`) |

## Notes

### Scope and Upstream Coordination

Future research covers agent frameworks, managed runtimes, orchestration, tools and integrations, memory, deployment architecture, and provider-specific constraints. Record primary documentation, access dates, and explicit limitations before presenting any capability as supported.

Existing research remains in [pick-your-ai-research](https://github.com/Pick-Your-AI/pick-your-ai-research), including [T4: Agents & Integrations](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/24) and [the coverage and routing audit (#509)](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509). Coordinate with those owners rather than duplicating or relocating accepted findings. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SUPPORT.md](SUPPORT.md) before proposing work.

### Contributor routing

For a blocked decision, use [the repository routing procedure](CONTRIBUTING.md#routing-decisions).
Start with the existing issue and its accepted owner; preserve its scope and evidence requirements.

## License

Original scripts and documentation are licensed under the [MIT License](LICENSE).
