# Contributor and agent instructions

Read README.md and CONTRIBUTING.md before making changes.

This repository starts as a collaboration shell. Do not interpret its creation as authorization to build an application, populate the Project, deploy infrastructure, or make paid provider calls.

Preserve existing work and live issue ownership. Coordinate related research with Pick-Your-AI/pick-your-ai-research, especially T4 and issue #509. Keep incomplete findings as notes and do not invent measurements, sources, prices, or capability claims.

Use pull requests and the live repository rules. Record validation actually performed and any remaining limitations.

## Decisions and escalation

For unresolved decisions, follow [CONTRIBUTING.md#routing-decisions](CONTRIBUTING.md#routing-decisions)
and the [canonical escalation guide](https://github.com/Pick-Your-AI/.github/blob/main/docs/governance/ESCALATION.md).
Refresh private routing evidence before choosing a recipient. Report unresolved
roles and failed or stale lookups explicitly; do not infer accepted ownership from
membership or access. Preserve the existing assignee, local gates and private-reporting
boundaries. Central links depend on the governance change merging; no automatic
routing, permission change or recurring job is enabled by these instructions.

## Automated PR review

Two automated reviewers post on pull requests, both as `pullfrog[bot]`:

- **Pullfrog default review** (`.github/workflows/pullfrog.yml`).
- **Coral Bricks DeepSeek review** (`.github/workflows/pullfrog-deepseek.yml`). Its review body starts with the hidden marker `<!-- pullfrog-ds -->`. It runs once per PR, when the PR is opened, reopened or marked ready for review. Add the `no-review` label to skip it.

Both are advisory. Neither blocks merging; the repository's existing review rules decide that.

When findings land:

1. Judge each finding: fix it if it is real and in scope, or decline it with a reason (out of scope, wrong, or already handled).
2. Commit and push the fix.
3. Reply on the thread naming the fix (for example "fixed in `<sha>`") or the reason for declining, then resolve the thread.
4. Advisory threads may be resolved without a reply.
