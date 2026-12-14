# Ziyoudo Forge · Status and handoff

**WAIT_REVIEW** · ZF-EVOLUTION-001-R1 v1.0 · 2026-12-14 · [PR #2](https://github.com/ziyoudo/ziyoudo-forge/pull/2) · `work/ZF-EVOLUTION-001`

[Charter](../PROJECT_CHARTER.md) · [Inventory](../research/EXTRACTION_INVENTORY.md) · [Architecture](../ARCHITECTURE.md) · [Roadmap](../ROADMAP.md) · [Review procedure](../governance/PROCESS.md)

## Decisions and baseline

- **Phase 0 closed.** ZA-INIT-001-R2-IR-03 returned PASS for `191c383b11a1d0059ddd68b6ca401ce839e866c5`. The Product Owner separately accepted that exact SHA and authorized the merge of [PR #1](https://github.com/ziyoudo/ziyoudo-forge/pull/1). Its [original plan](plans/ZA-INIT-001-plan.md) and [handoff](handoffs/ZA-INIT-001-handoff.md) preserve the record as it stood at submission.
- **Verified main and evolution base** · `efd4dd68fa2ab27ae52e6a4052b1d14259a93535`. Its parents are original main `fecff840c9234925f5b8b031f6bbff16cf8ad80b` and the accepted candidate, in that order. Identical tree to R2. The historical work branch remains at R2.
- **Owner grant** · Rename the existing project, read source materials without modifying them, propose the full lifecycle and submit documentation for review. The designated Codex controller writes. The designated ChatGPT coordinator reviews separately. High risk for public disclosure. No approval to merge this branch, start Phase 1, change the allowlist, operate services or install skills.

## Package record

The repository was renamed in place from `ziyoudo/ziyoudo-agent` to `ziyoudo/ziyoudo-forge`. The before/after comparison preceded the separate Phase 0 merge. ID 1496019649, public visibility, default main, PR #1 identity, both branch tips, all eight original commit IDs, LICENSE blob `261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64`, observed permissions and checked repository settings matched. The public description and origin now use the new name. One local checkout remains. The new name resolves through a compatibility link because the active workspace requires its original physical root. Physical migration remains open. Local bindings stay private.

Use ZF for new assignments. The existing [Phase 1 proposal](plans/ZA-BOOTSTRAP-001-plan.md) retains its historical ID. This task supplies design documents only.

## R1 · ZF-IR-01 targeted review

ZF-EVOLUTION-001-IR-01 returned REWORK for `1a9743698769695131a7702ccd39807b32579ba0`. Only WP-05 is reopened. WP-01–04 and WP-06–07 passed their original review. R1 covers risk classification, affected references and this handoff. The original seven commits remain intact.

Previously a single-file change to a critical financial control could match Standard under §5 and Strict under Economy. [§5](../ARCHITECTURE.md#5-how-much-process-is-enough) now assigns the risk, profile and default route. [G6](../ARCHITECTURE.md#readiness), [Economy](../ARCHITECTURE.md#economy) and [dispatch](../governance/ROLE_AND_PERMISSION_MODEL.md#dispatch-rules) refer to that decision. Verify the twelve cases from all four entry points and challenge a High route exception. The PR records the exact R1 SHA, case results and checks. Return a verdict for this correction only.

### Deferred items from IR-01

Non-blocking suggestions only. No implementation or start approval.

- ZF-INFO-01 · Physical directory and workspace migration when safe rebinding is supported.
- ZF-INFO-02 · Model, reasoning effort and resource budget fields in the task form.
- ZF-INFO-03 · Complete synthetic Grill-me requirements interview.
- ZF-INFO-04 · Separate exploratory Demo permission from formal development authority.
- ZF-INFO-05 · English coverage of the added lifecycle guidance.
- ZF-INFO-06 · Measure actual cost and quality of selective versus full reading.

## Original evolution handoff · historical scope

The seven receipts and original scope below refer to the [pre-R1 candidate](https://github.com/ziyoudo/ziyoudo-forge/tree/1a9743698769695131a7702ccd39807b32579ba0).

| Package | Evidence and proposed transfer | Remote readback before the next package |
| --- | --- | --- |
| WP-01 | Identity, scope and preserved candidate | `e58ded8758aa3296b3e88f410c010fbc75cc2d96` |
| WP-02 | [34 transfer decisions](../research/EXTRACTION_INVENTORY.md#transfer) | `c3351d1e4cdb244da3911dae3dad704d052ee7b4` |
| WP-03 | [Four systems, seven entries and trace example](../ARCHITECTURE.md#entry) | `b885ab6caece9bd5032c06664a2c193f63450bed` |
| WP-04 | [Interview, advisory role and eight skills](../ARCHITECTURE.md#discovery) | `ce0c09d4b29472eeeb340f041401b8f698868a5e` |
| WP-05 | [Risk and resource limits](../ARCHITECTURE.md#economy) | `8f0a5669ec67fcdc77a3dc5a9dee02aa2e21e193` |
| WP-06 | [Readiness and authority](../ARCHITECTURE.md#readiness) | `5510dc8db7957e4565b11234b472e7570ea3148f` |
| WP-07 | [Roadmap and B1–B5](../ROADMAP.md) · Four output files retained. No templates or product code. | `1a9743698769695131a7702ccd39807b32579ba0` |

**Scope** · Eight existing files only. Both READMEs, AGENTS, charter, inventory, architecture, roadmap and this status record. Earlier plans, handoff, governance files, tests, checker, paths and license retained. Original abstractions and invented examples only. No private source content or new dependencies. No integration test, runtime, installation, product trial or claimed savings.

## Reproduction

Verify the fixed PR head against the remote. Stop on a mismatch. Inspect the four R1 paths against the pre-R1 candidate and run the [publication checks](../../CONTRIBUTING.md) across the entire branch from main.

```sh
git diff --name-status 1a9743698769695131a7702ccd39807b32579ba0 HEAD
git diff --check efd4dd68fa2ab27ae52e6a4052b1d14259a93535 HEAD
git diff --name-status efd4dd68fa2ab27ae52e6a4052b1d14259a93535 HEAD
python3 -B tests/test_public.py -v
python3 -B scripts/check_public.py --complete
python3 -B scripts/check_public.py efd4dd68fa2ab27ae52e6a4052b1d14259a93535 --complete
git fsck --full
```

During WP-01 the first test run inherited the intended commit identity, overriding synthetic identities. Ten assertions failed. Publication stopped. Running tests before setting the commit identity restored all twelve passes without changing the checker or tests. Review links, privacy, provenance, permissions and licensing separately. Heuristics cannot establish rights or complete coverage.

**中文交接**　本次只复验 ZF-IR-01 风险分类、引用与反例。六条建议仅登记。未授权合并 PR #2 或启动 Phase 1。
