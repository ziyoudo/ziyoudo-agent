# ZA-BOOTSTRAP-001 · Phase 1 implementation proposal v0.1

**Proposed · no start authorization.** Start only after Phase 0 independent PASS, owner acceptance and an explicit Phase 1 grant naming the baseline, allowed paths, decision authority and assigned actors. The eventual task must record the actual post-merge base SHA. Do not assume the review candidate will equal that base.

## Smallest useful outcome

A maintainer can prepare a project offline from a reviewed template and hand it to a fresh reader. The reader can explain the objective, who can change what, the first task, the test and the next decision. Prove this manually before automating.

Proposed inputs are a target directory, display name, owner role, task ID, goal and first acceptance check. Use invented values for testing. The minimum output is four UTF-8 Markdown files with relative links.

| File | Information that must survive handoff |
| --- | --- |
| `README.md` | Project identity, purpose and starting point |
| `AGENTS.md` | Allowed work, exclusions, authority and reading order |
| `docs/STATUS.md` | Current task, owner, open decisions and next step |
| `docs/TASK.md` | ID, goal, scope, acceptance check and unapproved start state |

A new project may have no commit. Record that explicitly and require a real baseline before authorized development. Never invent a SHA, license, review verdict or approval. The generated project does not inherit Ziyoudo's license automatically.

## Proposed behavior

Use a local command with a preview step and an explicit apply action. Preview lists paths and conflicts without writing. Apply validates the entire plan first. Target only a new directory, an empty one or an exact previous result. Treat user inputs as text. Reject invalid IDs, unsafe destinations, links that escape the target and unexpected contents. A repeat with identical inputs must make no writes. On an interrupted write, report partial paths, preserve existing files and stop for inspection. Do not automatically remove uncertain files.

No repository creation, remote publishing, package download, model call, service, platform adapter, database, recursive cleanup, plugin system or workflow engine. A template and a small local tool are the entire proposed implementation.

## Work sequence

| Package | Dependency and actor | Deliverable and exit test |
| --- | --- | --- |
| B1 · Contract | Start grant, Module Controller and owner | Agree on fields, safe target rules, allowed repository paths and synthetic acceptance cases. Review language options against portability, dependencies and maintenance. |
| B2 · Manual template | B1, Executor | Write four original files and one synthetic input. A fresh reader answers the five handoff questions without chat context. |
| B3 · Local tool | B2 and approved implementation choice, Executor | Render those files with preview, apply and conflict handling. Prove identical output to the accepted manual example. |
| B4 · Verification | B3, separate reviewer | Run the matrix below in disposable locations, record host-specific gaps, check the publication allowlist changes and prepare fixed-SHA review. |
| B5 · Decision | B4, Independent Reviewer and owner | Review the published candidate. Record independent verdict and human disposition separately. |

The Module Controller owns the scope. Use the direct route for a small manual trial. Reassess permissions and risk before adding filesystem writes. Require separate authorization for any expansion. No task starts on a failed dependency.

## Acceptance matrix

| Case | Required observation |
| --- | --- |
| A1 · Offline preview | New destination remains absent. All four proposed paths are shown. No network or writes. |
| A2 · Fresh apply | Exactly the four files exist, UTF-8 links resolve, inputs including spaces and Chinese text survive, no private paths or assumed approvals appear. |
| A3 · Repeat | Same inputs yield the same bytes and unchanged file modification times. |
| A4 · Conflict | Alter one file or add an unrelated one. Preview identifies the conflict. Apply returns failure with no changes to any file. |
| A5 · Unsafe input | Missing required fields, traversal attempts or a destination linked outside the sandbox fail before any write. Outside sentinels remain intact. |
| A6 · Failure | Inject a write interruption. Report incomplete output and do not delete user files or claim success. |
| A7 · Independent use | A new context finds all five answers using only the output. Compare against the input and reject invented authority. |
| A8 · Portability | Repeat on two approved operating systems such as macOS and Linux. Name untested systems explicitly. No universal compatibility claim. |

For each run retain tool version, synthetic input, expected and observed path set, before and after hashes, exit result and any discrepancy. Exclude private absolute paths. A failed case prevents acceptance. Reproduce it on a new candidate after correction.

## Decisions for the owner

Confirm the four-file scope, test hosts and acceptable dependency budget before start. Compare a small standard-library script with a compiled standalone tool at B1. A script needs an installed interpreter. A binary increases build and release work. Keep the manual version usable in either case. Phase 2 can extend assignment records only after the owner accepts this handoff test.

**中文摘要**　拟先验证四份最小文档能否让新会话独立接手，再提供离线预览与创建。重复执行不改文件，遇冲突整体拒绝，写入中断如实报告。当前未开工，未决定语言，未生成模板或工具。
