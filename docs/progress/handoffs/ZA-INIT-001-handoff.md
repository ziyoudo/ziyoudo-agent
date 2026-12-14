# ZA-INIT-001 · Phase 0 handoff

[Plan, branch and baseline](../plans/ZA-INIT-001-plan.md) · [Current status](../STATUS.md)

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
