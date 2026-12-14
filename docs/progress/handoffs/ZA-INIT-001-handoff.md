# ZA-INIT-001 · Phase 0 handoff

[Plan, branch and baseline](../plans/ZA-INIT-001-plan.md) · [Current status](../STATUS.md)

**WAIT_REVIEW** · Ziyoudo Agent · ZA-INIT-001-R1 v1.0 · [Repository](https://github.com/ziyoudo/ziyoudo-agent) · `work/ZA-INIT-001`

The [review request in PR #1](https://github.com/ziyoudo/ziyoudo-agent/pull/1) completes this handoff with the full R1 candidate SHA, line references, readback and final results. Compare the explicit candidate with the PR head. Disregard any synthetic merge commit. Base main is `fecff840c9234925f5b8b031f6bbff16cf8ad80b`. The reviewer must stop if the candidate cannot be verified.

## R1 · Corrections after ZA-INIT-001-IR-01

The original WP-05 candidate `748c5fd11a7d8216dbe71fda5d10ce1aed20abf4` received REWORK. Retest the changes below against that SHA. Use the original main base for the full history scan. The WP entries below describe the earlier delivery.

| Finding | Change and executor check |
| --- | --- |
| IR-01 | Scan quoted assignments, next-line values, block indicators and authentication headers. Seven synthetic shapes tested in both the index and an intermediate commit removed at the tip. Check that output withholds values. |
| IR-02 | Compare the captured email domain in full, ignoring case. Seven domain variants tested in the index, committed file, author, committer and message. Ordinary technical prose and valid identities passed. |
| IR-03 | B1 must approve, validate and record the exact rule change before template commits. B4 rechecks it. The Phase 0 allowlist is unchanged. |
| IR-04 | The isolated four-file manual trial is Low and direct. A four-file repository change is at least Standard. Public delivery is High. Only the owner can approve a route exception. Request a separate reader's classification on retest. |
| IR-05 | Require five correct answers from output alone. Fabricated permissions, approvals or revisions fail immediately. These are proposed Phase 1 tests, not executed trials. |

### ZA-COMM-SPIKE-001 · Limited feasibility check

- **Observed** · The original request used the signed-in ChatGPT web interface through browser automation. For R1, desktop thread listing and reading identified the existing designated conversation by project, task and prior revision. One authorized, non-sensitive probe sent there received a matching reply. The browser showed it before the desktop read returned the new turn. The original Codex context continued work. No new review conversation, credential export or permission change was needed.
- **Documented** · This deployment exposes thread listing, reading, targeted sending with explicit permission and status checks. The [OpenAI conversation state guide](https://developers.openai.com/api/docs/guides/conversation-state) describes API conversation objects. It does not establish a bridge to this desktop pair. [GitHub PR comments](https://docs.github.com/en/rest/issues/comments) provide a separate permission-controlled record.
- **Proposed** · Reconfirm the pair privately on each handoff. Key each public request by task, action and full SHA. Check for an existing request and acknowledgement before sending. On timeout, reread before any authorized retry. On ambiguity, cancellation or changed authority, stop new sends and ask the owner to reconcile. If the direct route fails, keep the sanitized request in PR #1 for owner relay. Acknowledgement never constitutes approval.
- **Unavailable or unverified here** · No verified unsolicited ChatGPT wake-up of a specific Codex session, durable automatic binding, exactly-once delivery, automatic retry or remote cancellation guarantee. No background relay was installed.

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

The executor ran on macOS with Git 2.50.1 and Python 3.14.2. The original six tests passed before correction. The expanded suite exposed 28 failures on the original scanner (12 credential cases, 15 email cases and one documentation false positive). All nine tests passed after correction. Expected results are 19 changed files against main, 20 tracked files including LICENSE, no whitespace errors and successful scanning of each outgoing snapshot. Actual final observations are attached to PR #1. The checker is heuristic and requires manual review. Broad credential coverage, access enforcement, a live adapter and other operating systems remain unverified.

## Independent review requested

Review the fixed SHA in a separate read-only context. Verify the public boundary and unchanged license, challenge the data and rights claims, test an intermediate change, trace both assignment routes and check that the proposal cannot authorize Phase 1. Return findings with locations and reproduction steps, evidence limits and one verdict from the [process](../../governance/PROCESS.md).

The R1 verdict and owner acceptance remain pending. The owner should decide on the proposed architecture and licensing boundary after review. If accepted, consider authorizing the smallest manual bootstrap trial separately. Keep main and Phase 1 closed until those decisions.

**中文交接**　最终 SHA 与实测结果以 PR #1 记录为准。请在独立上下文只读复验，重点核对公开边界、角色权限、证据分级与下一阶段授权。未签收，未合并。
