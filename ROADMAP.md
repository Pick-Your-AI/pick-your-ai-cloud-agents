# Cloud Agents vocabulary roadmap

**Branded copies:** [PDF, Word and web page](https://github.com/Pick-Your-AI/Knowledge-Base/tree/main/documents/roadmaps/cloud-agents)

Review draft for [#13–17](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/issues/13), as of 2026-12-12. Status describes this documentation work only; it does not assign an owner, accept research or authorize provider calls.

| Milestone | Status | Evidence and next step |
| --- | --- | --- |
| Publish local index, glossary and roadmap | done | INDEX.md, GLOSSARY.md and ROADMAP.md are published on main. [Knowledge-Base #32](https://github.com/Pick-Your-AI/Knowledge-Base/pull/32) tracks the receiving handback. |
| Resolve domain definitions and comparison scope | in_progress | Merged #19 supplies the [comparison boundary](docs/platform-comparison-scope.md) per the [maintainer decision](https://github.com/Pick-Your-AI/pick-your-ai-cloud-agents/issues/11#issuecomment-7525384491). The #11 owner and maintainers still need to settle target boundaries and review the #12 assessment. T4/#509 coordination stays with research owners. |
| Confirm vocabulary review gate | planned | The scoped local CODEOWNERS file names `@Pick-Your-AI/lead-maintainers-cloud-agents` and includes the `/.brand-check.yml` rule. Confirm accepted owner, team write access in both repos and effective required-review settings (#15). |
| Converge vocabulary and select freezes | planned | Independent glossary review, resolved IDs, accepted owner/gate and receiving Knowledge-Base review before handback ready. No new freeze requested (#16). |
| Verify agent entry-point adoption | planned | The local llms.txt and AGENTS.md are published. Verify which agent consumes the rule and exercise synthetic external-text fixtures before claiming workflow-wide adoption (#17). |

Knowledge-Base currently has a machine-checked dictionary with some frozen meta concepts; its upper ontology and other terms still include drafts. Reuse exact meanings and per-entry status, not an assumption that the whole dictionary is frozen. Consolidation and org-wide rollout remain tracked in [Knowledge-Base #10](https://github.com/Pick-Your-AI/Knowledge-Base/issues/10). The proposed `vocab/pick-your-ai-cloud-agents.yaml` remains `handback: draft` with `freeze_request: []`.

A scoped [.github/CODEOWNERS](.github/CODEOWNERS) file names `@Pick-Your-AI/lead-maintainers-cloud-agents` for the vocabulary foundation and brand-check exception. The README and issue #15 name the proposed lead team, and Knowledge-Base already has a matching path rule; these facts do not by themselves establish accepted operational ownership or team write access. The active ruleset also does not yet require code-owner review. Preserve existing assignments and the [routing process](CONTRIBUTING.md#routing-decisions). No recipient selection or access change is made by this roadmap.

The local [AGENTS.md](AGENTS.md) rule adapts [data-quality #9](https://github.com/Pick-Your-AI/pick-your-ai-data-quality/issues/9) to repository research text. The manual [Pullfrog workflow](.github/workflows/pullfrog.yml) accepts prompt text; no assertion is made that its remote runtime reads AGENTS.md. Candidate fixture surfaces are synthetic issue/PR bodies and comments, vendor-document excerpts and copied research notes. They are future test inputs, not fixtures or runtime tests delivered here. This repo has no catalog records or deployed llms endpoint to claim as tested.
