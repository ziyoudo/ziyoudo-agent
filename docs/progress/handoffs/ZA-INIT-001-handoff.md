# ZA-INIT-001 · Phase 0 handoff

[Plan, branch and baseline](../plans/ZA-INIT-001-plan.md) · [Current status](../STATUS.md)

**WAIT_REVIEW** · Ziyoudo Agent · ZA-INIT-001 v1.0 · [Repository](https://github.com/ziyoudo/ziyoudo-agent) · `work/ZA-INIT-001`

The [review request in PR #1](https://github.com/ziyoudo/ziyoudo-agent/pull/1) completes this handoff with the full WP-05 candidate SHA, readback and final results. Compare the explicit candidate with the PR head. Disregard any synthetic merge commit. Base main is `fecff840c9234925f5b8b031f6bbff16cf8ad80b`. The reviewer must stop if the candidate cannot be verified.

## WP-01 · Repository

GitHub reported a public repository and a single initial commit on main containing README and LICENSE. Direct clone, dedicated Git directory and one worktree confirmed. Retained the existing Apache-2.0 file. The local check uses only Git and Python. Synthetic tests exercise an unexpected file, staged content, incomplete delivery, removed content and commit metadata.

The work branch is the only publication target. No external verdict or merge is recorded. The next package documents the evidence boundary.

Remote readback · `afb2c46ccaa946467464998852f81bad02646d11`.

## WP-02 · Research

[Inventory](../../research/EXTRACTION_INVENTORY.md) separates source use, trials, simulation and proposals. Source material was read in place. Public references point only to upstream documentation. No platform operations, integration, code import or live retest.

Remote readback · `fd8ab2a7659e52fcc488f88caf182d0bb2746a8c`.

## WP-03 · Design

[Architecture](../../ARCHITECTURE.md) records twelve decisions for consideration, five trade-offs and a dependency map covering the twelve candidate areas. [Roadmap](../../ROADMAP.md) preserves all phase boundaries. No product stack, implementation or live integration is approved.

Remote readback · `78695f1687c80e9c455c08b9da222709cdc44919`.

## WP-04 · Governance and publication

[Process and forms](../../governance/PROCESS.md) cover both routes, review and decisions. [Permissions](../../governance/ROLE_AND_PERMISSION_MODEL.md) and [publication rules](../../governance/OPEN_SOURCE_BOUNDARY.md) constrain the two types of work. Manual walkthroughs kept review independent in both routes. They do not demonstrate platform enforcement.

Dogfooding finding ZA-INIT-001/F1 · The initial scanner accepted two unlabeled synthetic credential shapes from the proposed adapter's published contract. Both negative cases failed before the change. We extended the credential pattern and retained the two cases in one regression test. All six tests then passed and the revised checker rescanned the three earlier package commits. This is a general need to review credential formats when evaluating integrations. Novel formats still require manual review.

Remote readback · `9d8dbda595d48630cc9715636378ab0c17356ae9`.

## WP-05 · Next implementation plan

The [Phase 1 proposal](../plans/ZA-BOOTSTRAP-001-plan.md) specifies a manual handoff first, four outputs, offline initialization, five dependent packages and eight acceptance cases. No template or product tool was implemented.

## Changed files against main

```text
  .gitignore
  AGENTS.md
  CONTRIBUTING.md
  README.md
  README.zh-CN.md
  SECURITY.md
  docs/ARCHITECTURE.md
  docs/PROJECT_CHARTER.md
  docs/ROADMAP.md
  docs/governance/OPEN_SOURCE_BOUNDARY.md
  docs/governance/PROCESS.md
  docs/governance/ROLE_AND_PERMISSION_MODEL.md
  docs/progress/STATUS.md
  docs/progress/handoffs/ZA-INIT-001-handoff.md
  docs/progress/plans/ZA-BOOTSTRAP-001-plan.md
  docs/progress/plans/ZA-INIT-001-plan.md
  docs/research/EXTRACTION_INVENTORY.md
  scripts/check_public.py
  tests/test_public.py
```

The existing LICENSE is unchanged. Phase 0 used original material, synthetic tests and links to upstream terms. No private evidence, source project implementation or third-party dependency is included.

## Reproduction and limits

Inspect the checker and tests. Use a clean, isolated checkout at the explicit SHA in the review request. Run from the repository root.

```sh
git rev-parse HEAD
git diff --name-status fecff840c9234925f5b8b031f6bbff16cf8ad80b HEAD
git diff --check fecff840c9234925f5b8b031f6bbff16cf8ad80b HEAD
python3 -B tests/test_public.py -v
python3 scripts/check_public.py --complete
python3 scripts/check_public.py fecff840c9234925f5b8b031f6bbff16cf8ad80b --complete
```

The executor ran on macOS with Git 2.50.1 and Python 3.14.2. Six synthetic tests passed after the correction. Expected final results are 19 changed files, 20 tracked files including LICENSE, no whitespace errors and successful scanning of each outgoing snapshot. Actual final observations are attached to PR #1. The checker is heuristic. Neither broad credential coverage, access enforcement, a live adapter nor other operating systems were tested.

## Independent review requested

Review the fixed SHA in a separate read-only context. Verify the public boundary and unchanged license, challenge the data and rights claims, test an intermediate change, trace both assignment routes and check that the proposal cannot authorize Phase 1. Return findings with locations and reproduction steps, evidence limits and one verdict from the [process](../../governance/PROCESS.md).

No independent verdict or owner acceptance is recorded here. The owner should decide on the proposed architecture and licensing boundary after review. If accepted, consider authorizing the smallest manual bootstrap trial separately. Keep main and Phase 1 closed until those decisions.

**中文交接**　最终 SHA 与实测结果以 PR #1 记录为准。请在独立上下文只读复验，重点核对公开边界、角色权限、证据分级与下一阶段授权。未签收，未合并。
