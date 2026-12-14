# Ziyoudo Forge · Status and handoff

**CONTINUE** · ZF-BOOTSTRAP-001 v1.0 · Phase 1 · 2026-12-14 · `work/ZF-BOOTSTRAP-001`

[Charter](../PROJECT_CHARTER.md) · [Original plan and A1–A8](plans/ZA-BOOTSTRAP-001-plan.md) · [Architecture](../ARCHITECTURE.md) · [Procedure](../governance/PROCESS.md) · [Checks](../../CONTRIBUTING.md)

## Decision and assignment

- The owner accepted ZF-EVOLUTION-001-R1-IR-02 PASS at `f0e02b776d785a43c59c876c9d447f985b6f5c79` and approved the [PR #2](https://github.com/ziyoudo/ziyoudo-forge/pull/2) merge. Verified main and Phase 1 base for repository 1496019649 is `6b74bd344aa45936b0add766fcaecd8ae59509f7`. [Previous handoff, receipts and deferred items](https://github.com/ziyoudo/ziyoudo-forge/blob/6b74bd344aa45936b0add766fcaecd8ae59509f7/docs/progress/STATUS.md) remain historical.
- On 2026-12-14 the owner granted Phase 1 and approved B1's exact paths, rules, contract, budget, verification and sequential branch delivery. This supersedes the proposal's pending start. Only the [seven named additions](../../scripts/check_public.py) in mode 100644 and six existing files are in scope. Existing edits are the checker, its tests, this record, CONTRIBUTING and both READMEs. No other projects, service changes, installations, merge, release or Phase 2.
- [High / Strict](../ARCHITECTURE.md#5-how-much-process-is-enough) for permissions and publication. The designated Codex controller coordinates delivery and is the sole writer. A separate paired internal reviewer briefs that writer and reports findings back to module control. Separate read-only B1/B4 validation and two fresh A7 readers are authorized until submission. Only synthetic trials in disposable space. The designated ChatGPT coordinator receives the fixed PR for phase review. The owner alone decides acceptance and merge.
- Stop the affected operation on changed authority, branch drift, exposure, failed checks or insufficient evidence. Preserve partial output for inspection and correct by new commits. Record publication receipts in the following checkpoint or PR.

## Implementation agreement

Prove a handoff manually before automation. Python's standard library uses the existing interpreter without binary builds, distribution or added dependencies. A compiled tool would need platform builds. Keep the manual alternative for users without Python.

Use UTF-8 JSON strings for project_name, goal, non_goal, owner_role, task_id, task and acceptance. Optional asset_ref is text only. The separate local target must be new, empty or an exact match. Preview reads only. Explicitly confirmed apply preflights all paths, creates exclusively and never deletes. Stop on conflicts or unsafe paths. Report partial failures. The four linked Markdown files convey requirements, read-only limits and pending decisions. No assumed Git baseline, license or development grant.

## Verification and resources

- B1 · Old checker rejected the new tool in an isolated index and considered 20 files complete. Require 27 at final delivery, keep partial snapshots checkable. Verify each addition, near misses, modes, unresolved entries, removed violations, missing final paths and all 12 prior checks before B2.
- B2 · Manual handoff, synthetic brief and first A7. B3 · Preview and apply, byte comparison and failure tests. B4 · Independently repeat A1–A8 on macOS and Linux including a second fresh reader. B5 · Bilingual instructions and fixed review submission. Require both A7 scores of 5/5 with no invented approval, authority or SHA.
- ZF-INFO-02 · Recommended Astra 6.3 with XHigh for B1 and High for routine work. Actual development model settings, token counts, calls and attributed spend are unobserved. No inference from subscription limits. Zero added dependencies or paid services. Limit each verification run to 10 minutes and sampled task scratch to 100 MiB per host. Warn at 80%. Diagnose after two attempts without progress. Samples are not continuous peaks.
- Base · macOS 27.2.1 arm64, Python 3.14.2, Git 2.50.1 and Ubuntu 24.04.4 aarch64, Python 3.12.3, Git 2.43.0. Original 12 tests passed on both in 16.12 s and 2.31 s respectively. These establish the baseline only.
