# Ziyoudo Forge · Status and handoff

**WAIT_REVIEW** · ZF-EVOLUTION-001 v1.0 · 2026-12-14 · [Repository](https://github.com/ziyoudo/ziyoudo-forge) · `work/ZF-EVOLUTION-001`

[Charter](../PROJECT_CHARTER.md) · [Inventory](../research/EXTRACTION_INVENTORY.md) · [Architecture](../ARCHITECTURE.md) · [Roadmap](../ROADMAP.md) · [Review procedure](../governance/PROCESS.md)

## Decisions and baseline

- **Phase 0 closed.** ZA-INIT-001-R2-IR-03 returned PASS for `191c383b11a1d0059ddd68b6ca401ce839e866c5`. The Product Owner separately accepted that exact SHA and authorized the merge of [PR #1](https://github.com/ziyoudo/ziyoudo-forge/pull/1). Its [original plan](plans/ZA-INIT-001-plan.md) and [handoff](handoffs/ZA-INIT-001-handoff.md) preserve the record as it stood at submission.
- **Verified main and evolution base** · `efd4dd68fa2ab27ae52e6a4052b1d14259a93535`. Its parents are original main `fecff840c9234925f5b8b031f6bbff16cf8ad80b` and the accepted candidate, in that order. Identical tree to R2. The historical work branch remains at R2.
- **Owner grant** · Rename the existing project, read source materials without modifying them, propose the full lifecycle and submit documentation for review. The designated Codex controller writes. The designated ChatGPT coordinator reviews separately. High risk for public disclosure. No approval to merge this branch, start Phase 1, change the allowlist, operate services or install skills.

## Package record

The repository was renamed in place from `ziyoudo/ziyoudo-agent` to `ziyoudo/ziyoudo-forge`. The before/after comparison preceded the separate Phase 0 merge. ID 1496019649, public visibility, default main, PR #1 identity, both branch tips, all eight original commit IDs, LICENSE blob `261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64`, observed permissions and checked repository settings matched. The public description and origin now use the new name. One local checkout remains. The new name resolves through a compatibility link because the active workspace requires its original physical root. Physical migration remains open. Local bindings stay private.

Use ZF for new assignments. The existing [Phase 1 proposal](plans/ZA-BOOTSTRAP-001-plan.md) retains its historical ID. This task supplies design documents only.

## Handoff for independent review

Read the fixed full head SHA and package receipts in the [evolution pull request](https://github.com/ziyoudo/ziyoudo-forge/pulls?q=is%3Apr+head%3Awork%2FZF-EVOLUTION-001). Confirm both the base above and the exact head before review. Stop on a mismatch. The candidate cannot embed its own commit ID.

| Package | Evidence and proposed transfer | Remote readback before the next package |
| --- | --- | --- |
| WP-01 | Identity, scope and preserved candidate | `e58ded8758aa3296b3e88f410c010fbc75cc2d96` |
| WP-02 | [34 transfer decisions](../research/EXTRACTION_INVENTORY.md#transfer) | `c3351d1e4cdb244da3911dae3dad704d052ee7b4` |
| WP-03 | [Four systems, seven entries and trace example](../ARCHITECTURE.md#entry) | `b885ab6caece9bd5032c06664a2c193f63450bed` |
| WP-04 | [Interview, advisory role and eight skills](../ARCHITECTURE.md#discovery) | `ce0c09d4b29472eeeb340f041401b8f698868a5e` |
| WP-05 | [Risk and resource limits](../ARCHITECTURE.md#economy) | `8f0a5669ec67fcdc77a3dc5a9dee02aa2e21e193` |
| WP-06 | [Readiness and authority](../ARCHITECTURE.md#readiness) | `5510dc8db7957e4565b11234b472e7570ea3148f` |
| WP-07 | [Roadmap and B1–B5](../ROADMAP.md) · Four output files retained. No templates or product code. | Final SHA and checks in the PR |

**Scope** · Eight existing files only. Both READMEs, AGENTS, charter, inventory, architecture, roadmap and this status record. Earlier plans, handoff, governance files, tests, checker, paths and license retained. Original abstractions and invented examples only. No private source content or new dependencies. No integration test, runtime, installation, product trial or claimed savings.

**Reproduction** · From a clean checkout of the head, compare the eight paths, inspect the diff and verify the candidate against the remote. Use the [publication procedure](../../CONTRIBUTING.md) and run the following.

```sh
git diff --check efd4dd68fa2ab27ae52e6a4052b1d14259a93535 HEAD
git diff --name-status efd4dd68fa2ab27ae52e6a4052b1d14259a93535 HEAD
python3 -B tests/test_public.py -v
python3 -B scripts/check_public.py --complete
python3 -B scripts/check_public.py efd4dd68fa2ab27ae52e6a4052b1d14259a93535 --complete
git fsck --full
```

During WP-01 the first test run inherited the intended commit identity, overriding synthetic identities. Ten assertions failed. Publication stopped. Running tests before setting the commit identity restored all twelve passes without changing the checker or tests. Review links, privacy, provenance, permissions and licensing separately. Heuristics cannot establish rights or complete coverage.

**Review request** · Follow one user result to a failing test and back. Compare a mature blueprint with an unresolved demo. Challenge Lite on a public change, reuse of outdated evidence and a recovery without a valid grant. Check skill dependencies against their pinned entries and preserve the original B1 and A7 gates. Report the task, full SHA, evidence, limitations and independent verdict separately. The Product Owner decides acceptance and any next authorization.

**中文交接**　前一阶段已签收并合并。本次仅送审更名、经验提炼、四体系、需求确认、治理裁剪和下一阶段方案。宿主工作区仍需旧实体路径。保留兼容入口，待宿主可安全重绑后再迁移。新方案尚未签收，未授权合并演进分支或启动 Phase 1。
