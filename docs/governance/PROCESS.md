# Task, review and decision records

Use the smallest set of records that lets someone else repeat the work. The project status index links to the active task and handoff. Its designated writer updates it when scope, version, evidence or disposition changes. Keep signed originals and restricted evidence outside public Git.

## Start and change control

1. Record the task using the form below. Check the base, authority and dependencies. The owner decides major scope, rights, release and start permissions. Label unapproved designs Proposed and trials Experimental.
2. Determine task risk and governance profile using [§5](../ARCHITECTURE.md#5-how-much-process-is-enough). Follow the [dispatch rules](ROLE_AND_PERMISSION_MODEL.md#dispatch-rules). Name one writer per shared record. Record sender, recipient and grant before dispatch.
3. Work in bounded packages. Preserve a failing case, make the smallest correction and rerun it alongside previous checks. Follow the [publication procedure](../../CONTRIBUTING.md). Record the remote SHA after each push.
4. For each phase request read-only review at a fixed GitHub SHA. Attach the final SHA and PR URL to the review request after publication. A file cannot record the hash of the commit that first contains that same file.
5. Record owner disposition separately. Merge or close only with complete deliverables, successful self-checks, readable remote candidate, independent PASS and explicit owner authority. Starting the next phase requires its own authorization.

## Reusable task form

```text
Project / task ID / revision / phase / status
Requester / approving authority / dated grant / expiry or stop condition
Goal / problem / alternatives considered / assumptions
Repository / branch / full base SHA / dependencies
Allowed paths and operations / explicit exclusions / data boundary
Risk and reason / workflow / actor and context references / communication route
Packages in dependency order / owner of each / rollback or safe stop
Acceptance criteria / tests and counterexamples / environment / expected evidence
Review target / open decisions / out-of-scope requests
```

## Manual workflow

先选一个可验收的结果。沿用上面的任务表，引用[产品工作单](../product/WORKSHEET.md#blueprint)中的需求 R、决定 D、任务 T 和验收 A。先从失败例反查 A → T → R → D，再从决定顺查受影响的任务。核对[分配](../product/WORKSHEET.md#roles)和[就绪证据](../product/WORKSHEET.md#readiness)的版本。G1、G2、G3、G6 必查，分别判定 G4、G5 是否适用，未触发时写理由。缺证或失败就停相应动作。将技术就绪、授权和本次放行分别记录。按[架构 §8](../ARCHITECTURE.md#8-how-does-a-human-retain-control)取负责人授权、角色上限、任务范围和平台权限的交集。任一方未允许就拒绝对应动作。

派发前、影响变化和公开前都按[架构 §5](../ARCHITECTURE.md#5-how-much-process-is-enough)判断整个任务。按[调度规则](ROLE_AND_PERMISSION_MODEL.md#dispatch-rules)核实际角色和隔离证明。风险不明先请产品负责人裁决。

| §5 的结果 | 谁交给谁 | 谁核收 |
| --- | --- | --- |
| Low / Lite | 模块总控直派执行者，执行者直接交回 | 模块总控在与执行隔离的上下文重验，留证或退回。无法隔离则阻断验收 |
| Standard / Standard | 模块总控经一名内审派给唯一配对的执行者 | 执行者原路交回，内审只读复验并直报模块总控，由模块总控核收 |
| High / Strict | 核显式授权和必要的写前独审，触发 G5 时查恢复实证，默认配对 | 另须固定候选独审和产品负责人最终签批 |

例外须由产品负责人事前限时、限范围批准。不得降级、自审、免除高风险独审、正式阶段独审或最终签批。小任务可将适用字段合写在原单一行。由指定记录者核对上次版本，按发生顺序登记，其他人只交回证据。

### 1　从前置任务排出第一批

```text
T 与修订 / 前置版本和核收证据 / 批次 / 目标与唯一写入者 / 分配号及回报对象
允许动作与禁区 / 授权起止及撤销条件 / 验收人 / 预算余量与预警 / 回退点
```

1. 画出“前置 → 消费者”，标出要求的版本。副本上逐层划去无前置的节点。若有剩余，沿前置回溯，圈出自环或循环和受影响的后继，记录环路并拒派。请有权者裁决依赖，不能默删一条边。缺前置、同号异义或版本不符也要标明阻断点。
2. 划去只用于查环。实际排批时，只选前置已经按指定版本核收、就绪证据有效且授权齐全的任务。同一实际目标（含别名和共享记录）只准一名写入者。即使同一人负责，两项写入也要错批。记录并核对占用开始与实际归还时间，权属不明就停相关写入。下一批重新核对，不预授写权。
3. 派发、接棒、恢复及每次写入或外部动作前，重查权限交集，核对版本、期限、撤销和[预算](../ARCHITECTURE.md#economy)。到截止时刻即失效。换人先确认原执行停止、核清在途效果及占用、结束旧分配，再登记新授权。执行者不可转派。

### 2　暂停后怎样确认可以交棒

```text
范围与有权发令人 / 时间、负责人和最后版本 / 最后确认的效果 / 在途、占用、回退点和未完义务
实际停止证明 / 待核请求 / 可继续项 / 解除条件与决策人 / 恢复授权与剩余动作
```

| 时点 | 模块总控要做的事 | 放行条件 |
| --- | --- | --- |
| 收到暂停 | 立即冻结范围内新派发和新写入，通知在途执行者在已授权的安全点收束。项目级暂停覆盖所有任务 | 先记 BLOCKED 和“停止待证”。记录每个在途动作。收悉、断联、超时或授权到期都不能证明停止 |
| 核实停止 | 逐项核对执行者的最后动作、执行端终止记录或可观察的会话结束证据、产物快照和请求状态。对照暂停期间的派发与写入记录 | 证据齐全才报告相应执行已停。范围内新增派发和未授权写入必须均为零。外部效果未知须单列，未核清不得报告整体停止或转交写权。观察有缺口就标缺证 |
| 准备恢复 | 先只读比对真实基线、候选、未提交差异、依赖与环境。逐项对账回执、占用和未完操作，重核门禁、写入者、剩余预算、原授权及负责人恢复决定 | 失效项先补证或续权，未知项仍阻断。列明剩余动作、唯一写入者及下一检查点，只续派未完成且已放行的部分 |

业务假设改变时，从 D 顺查 R、字段、T、A、下游和对应就绪项。暂停受影响及尚未界定的部分，保留旧决定并撤回失效的放行。另列不共享受阻前置、写入点或失效证据的任务，确认未被暂停且授权仍有效即可继续。请负责人裁决业务语义，链接替代决定，再复验受影响部分。

## Reusable handoff and review request

```text
Project / task ID and revision / phase / current status
Repository URL / branch / base SHA / full candidate SHA / PR URL if any
Planned scope / actual work / changed files / deviations
Commands / environment / observed results / failures / skipped checks
Privacy, credentials, path, provenance and licensing review / limitations
Evidence references / known issues / unfinished work / owner decisions needed
Independent review focus / verdict if received / owner acceptance if received
Suggested next phase / next actor and action / CONTINUE, WAIT_REVIEW or BLOCKED
```

Use CONTINUE only for authorized work remaining, WAIT_REVIEW for a submitted candidate awaiting disposition and BLOCKED for missing authority, evidence or a safety prerequisite. Distinguish planned work, delivered work, self-checks, independent verdict and human approval even when they share one page.

## Independent review and corrections

Read the grant and pinned remote revision in a context independent of execution. Compare the base and candidate. Inspect the test code before running safe checks with synthetic inputs in isolation. Exercise at least one counterexample and state what could not be verified. Keep the review report separate from the target. A moving branch, unavailable candidate or unproven independence blocks acceptance.

For this project the owner designated one continuing ChatGPT conversation for architecture guidance, task issuance, review coordination and course correction, and one continuing Codex conversation for development, testing, corrections and Git delivery. Guidance cannot expand a grant. Codex cannot accept its own work or change the designated reviewer. Use an additional independent context only for an identified need, such as a conflict of duties, with owner authorization. The owner retains major architecture decisions and final approval. Keep conversation identifiers and binding details private and outside Git.

| Verdict | Required response |
| --- | --- |
| PASS | Record scope and limitations. Await the owner's decision. |
| CONDITIONAL PASS | Record each condition, owner and proof needed. Resolve and request confirmation before closure. |
| REWORK | Return each finding with a reproducible case. Correct within scope and request review of the new SHA. |
| BLOCKED | Stop the affected step. Identify the missing authority, isolation or evidence and who can restore it. |

```text
Review ID / task / base and candidate SHAs / reviewer / distinct context reference
Read-only boundary / date / checks repeated / new counterexample / evidence gaps
Finding ID / severity / location / expected and actual result / reproduction
Verdict / conditions / responsible actor / linked prior review and retest outcome
```

Never carry a verdict to a changed SHA. Link corrections to findings, rerun the old and new cases and preserve the earlier report. An independent reviewer requests changes through the accountable controller.

## Decisions and learning

Keep a dated decision entry with the task, issue, alternatives, rationale, impact, authority, exact scope, revision, conditions and the decision it replaces. Preserve superseded entries. Record a new entry when approval changes. A proposal does not grant authority.

| ID and date | Decision or proposal | Authority and effect | Alternative and reason |
| --- | --- | --- | --- |
| D01 · 2026-12-14 | Phase 0 only, work branch, independent phase review | Owner mandate ZA-INIT-001 v1.0. Active until superseded or closed. | Direct integration would bypass review. |
| D02 · 2026-12-14 | Specifications first, optional local tooling later | Proposed by executor. Owner decision pending. No stack commitment. | A service now adds operational overhead before manual handoffs are tested. |
| D03 · 2026-12-14 | Continue with the designated pair for corrections and review coordination | Owner mandate ZA-INIT-001-R1 v1.0. Phase 0 corrections and a limited communication trial only. | Replacing the coordinator on each revision loses continuity. Independent review and owner approval remain required. |

When using these rules reveals a defect, record the observed failure and its scope, propose the smallest general fix, obtain the necessary task authority, verify a regression case and update the affected rule. Keep project-specific workarounds outside the common rules.

**中文摘要**　开工、交付、自检、独立审核、人工签批分别记录。正式签收须固定远端版本、独立 PASS 和负责人批准。整改换 SHA 后必须复验，不能沿用旧结论。
