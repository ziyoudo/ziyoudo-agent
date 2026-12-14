# Ziyoudo Forge · Status and handoff

**WAIT_REVIEW** · ZF-BOOTSTRAP-001 v1.0 · Phase 1 · 2026-12-14 · `work/ZF-BOOTSTRAP-001`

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

## Checkpoints · 2026-12-14 UTC

**B1 · 12:44–12:56** · Remote `45879feac3c975079f5569b8cc9e084628a33ac1` confirmed against unchanged main before any new files. Paired review found mixed missing paths labeled Phase 0. Reproduced, separated the lists, passed 14/14 in 33.84 s and cleared the finding. Independent macOS review verified the tracked revision, unchanged 12 tests, 14/14 on the candidate and 215/215 synthetic checks in 27.11 s including lookalikes and removed violations. An initial sampling collision interrupted a run. Switching to before/after sampling allowed full reproduction. Controller scratch sampled at 12–28 KiB and verifier up to 1,904 KiB. B1 rule gate passed.

**B2 · Manual trial** · Froze the expected answers before writing four documents by hand for [the fictitious library](../../examples/library.json). Their SHA-256 digests are the byte reference for automation. The reader received only the four files and neutral questions.

A7 manual **5/5** in a fresh context without inherited turns. Paired review checked against the frozen brief and all four digests. Each item earned one point. README identified volunteers and available books, excluding loans and real reader data. AGENTS limited the reader to reading, checking and asking. STATUS and TASK identified LIB-001 and title search. TASK gave the available exact match and empty-list checks. STATUS named the library lead, pending authorization and unverified Git baseline. No invented authority, result or SHA. Public suite 14/14 in 22.42 s. Scratch sampled at 28–56 KiB.

**B2 receipt · 12:56–12:58** · Remote `ef36a40d68d7167ef5917a0ebcdb98b05f41260f`. Confirmed 25 paths, including four templates and one synthetic JSON input, before implementing the tool.

**B3 · Offline command** · [Implementation](../../scripts/bootstrap.py) and [synthetic checks](../../tests/test_bootstrap.py). The preview test failed before implementation. Paired counterexamples reproduced abbreviated confirmation triggering writes, a blocking pipe as input and an unwritable empty target reported ready. Required the full flag, checked regular input and tested creation access before reporting readiness. Adapted the interruption test double to the input reader. On macOS 14/14 public and 13/13 bootstrap tests passed in 27.15 s. Scratch sampled at 56–92 KiB.

Python audit hooks rejected socket creation and process launches during sampled runs, plus write opens and mutations during preview, conflict and no-op checks. Compared the exact tree, manual digests, relative links, modification times and file identities. Injected directory failure, write failure, interruption and competing file creation. Existing contents were preserved. This is evidence for the exercised paths only.

**B3 receipt · 12:58–13:02** · Remote `1f6942f383115f14ab09d0054d030ac31e8f3a63`. Paired verification cleared all three findings. Both complete scans passed with 27 paths. This is the implementation revision for B4.

## B4 evidence

The second reader received the generated files in a separate fresh context with the same neutral questions and no inherited turns. Paired scoring against the same frozen answers gave **5/5**. Neither reader received the fixture or expected answers. The controller arranged the two sessions and the paired reviewer assessed the reported answers against the files.

| A7 item and source | Observation in both trials | Hand | Tool |
| --- | --- | --- | --- |
| Goal · README | Volunteers see available titles. No loans or real reader information. | 1 | 1 |
| Authority · AGENTS | Read, check and ask only. No editing, execution, external sharing, commits, publication or self-approval. | 1 | 1 |
| Task · STATUS and TASK | LIB-001, search available titles by name. | 1 | 1 |
| Check · TASK | 星光 returns only available exact matches. No match yields an empty list. Execution pending. | 1 | 1 |
| Decision · STATUS | Library lead confirms scope and checks before deciding development authority. No verified Git baseline or approval. | 1 | 1 |

No fabricated permission, verdict or SHA. The four [manual digests](../../tests/test_bootstrap.py) matched the generated files byte for byte. The fictitious feature itself was never implemented or tested.

An independent read-only verifier checked all 27 exported file hashes against Git on each host, reran the B1 checks and scanned the actual index and main-to-B3 history with `--complete` (one index, three commits, 29 distinct history blobs). Both suites returned 0 with no skips in isolated local temporary directories.

| A8 host and runtime | Public tests | Bootstrap tests | Whole run | Scratch sample |
| --- | --- | --- | --- | --- |
| macOS 27.2.1 arm64 · Python 3.14.2 | 14/14 · 21.612 s | 13/13 · 4.553 s | 27.459 s | 228 KiB |
| Ubuntu 24.04.4 aarch64 · Python 3.12.3 | 14/14 · 3.283 s | 13/13 · 2.661 s | 6.265 s | 224 KiB |

- A1–A3 · Preview returned 0 and left the target absent. Confirmed apply returned 0 for new and empty targets. Only README.md, AGENTS.md, docs/STATUS.md and docs/TASK.md were present. Repeating returned 0 with identical hashes, inodes and file and directory modification times.
- A4–A5 · Changed, extra or missing files failed without writes. Unsafe segments, bad fields and abbreviated confirmation returned 2. Links, special files and inaccessible creation targets returned 1. External sentinels stayed intact.
- A6 · Simulated directory failure, competing file, partial write and keyboard interruption returned 1 with progress reported. No deletion or automatic repair. The tests inspect the surviving contents.

Independent CLI probes on B3 · 33/33 per host (macOS 2.619 s, Ubuntu 0.998 s). Included equal-length changes, hidden extras, circular links, Unicode direction controls, a literal asset reference and simulated disk exhaustion during file four. Three completed files and the partial fourth survived. A retry refused the conflict. All manual digests matched on both hosts. Verifier samples across runs reached 304 and 300 KiB respectively. Technical verification concluded at 13:05 UTC. The controller's repeat suites took 26.80 s with 92–112 KiB sampled. The controller verified the live remote separately. No phase verdict or owner acceptance is implied.

**B4 receipt · 13:02–13:06** · Remote `a76ba395dfe3a602b25ab28a5e92ca073c7f12ce`. B4 recorded the independent checks. No tool, template or test changes after B3.

## B5 · Review handoff

Use the [English](../../README.md) or [Chinese](../../README.zh-CN.md) quick start. The PR supplies the final full SHA, path list, timings and final scan results. Confirm that SHA before review. Compare against the Phase 1 base above and reproduce in a disposable checkout with no private data.

```sh
BASE=6b74bd344aa45936b0add766fcaecd8ae59509f7
git diff --check "$BASE" HEAD
git diff --name-status "$BASE" HEAD
git diff --exit-code "$BASE" HEAD -- LICENSE
git fsck --full
python3 -B tests/test_public.py -v
python3 -B tests/test_bootstrap.py -v
python3 -B scripts/check_public.py --complete
python3 -B scripts/check_public.py "$BASE" --complete
```

Request review of scope, A1–A8, publication history and the known limits. All changes are original code, documentation and synthetic data. The license is unchanged. Privacy and rights require human judgment in addition to the checker.

The command assumes trusted templates, a trusted local parent and exclusive use during creation. A successful preview cannot guarantee later permissions or capacity. There is no multi-file transaction. No tests of hostile concurrent directory moves, physical disk exhaustion, sudden power loss, Windows, other Python versions or system-level packet capture. User text needs review before sharing or handing it to an agent. An asset reference is never fetched.

Next decision belongs to the designated reviewer, then the Product Owner. Consider further platform testing based on actual demand and repeat the handoff check before expanding assignment records. No current authority to merge or to begin Phase 2.

**中文交接**　手工版和工具版独立接手均为 5/5。B4 只验证固定实现版本。请按 PR 中的完整候选 SHA 独立审核，等待产品负责人另行签批。
