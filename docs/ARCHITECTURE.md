# Ziyoudo Forge · Architecture v0.2 · Proposed

[Entry](#entry) · [Roadmap](ROADMAP.md)

Sections 1–12 retain the Phase 0 contracts. The lifecycle proposal below adds entry points, evidence and task-level tailoring. All examples are synthetic.

**Decision requested** · Start with portable specifications and test them on this repository. Add a local bootstrap tool only after owner approval. Revisit the need for a runtime after demonstrating a concrete gap that existing tools cannot fill.

[Charter](PROJECT_CHARTER.md) sets the constraints. [Research](research/EXTRACTION_INVENTORY.md) records the limits of the observations. Only the publication checker runs today. The contracts below are design proposals.

## 1. What ships first?

A small set of records lets a team conduct a complete review by hand. The first adoption test is a fresh reader finding the authority, candidate and next action. A later CLI can create the same files and report conflicts. A long-running coordinator would add identity, crash recovery and operations costs before their value is known.

## 2. How can platforms change?

Use project-owned identifiers and a fixed revision for every decision. An adapter translates external identifiers, available actions, permission scopes and result references at the boundary. It reports unavailable capabilities explicitly. A missing capability stops the affected step or routes it to a human. Manual operation remains possible without a platform account.

## 3. How can models change?

A role describes duties and required capabilities. An instance binds a specific actor and a fresh context to a task. A model profile describes available capabilities and constraints. An operator matches these separately. Model choice never grants access. On replacement, record the new binding, recheck permissions and hand off verified facts. Reusing the same model in a distinct session is compatible with independence. Changing models in a shared context is insufficient.

## 4. What crosses a boundary?

| Record | Minimum content | Constraint |
| --- | --- | --- |
| Role | ID, duties, allowable actions, prohibited actions, peers | No vendor settings |
| Assignment | Task revision, role, instance and context references, capability profile, effective grant | One accountable writer per shared asset |
| Task | ID, revision, owner, goal, base, allowed changes, exclusions, risk, dependencies, tests | Revised scope needs a new grant |
| Workflow | Steps, authorized actor, prerequisites, transition, failure route | No circular dispatch or silent skipped gate |
| Evidence | Task, candidate SHA, method, environment class, result, limits, safe reference | Distinguish failed, untested and simulated checks |
| Review | Reviewer and context references, candidate, findings, evidence, verdict, time | Replaced candidates require fresh review |
| Decision | Authority, action, scope, revision, conditions, time, superseded decision | Starting, accepting and releasing are distinct decisions |

A task revision tracks approved scope. A commit identifies one implementation of it. A correction within scope still changes the candidate SHA. Keep private identity mappings and model settings outside public records.

## 5. How much process is enough?

Apply the first matching row, top to bottom. Reassess at scope change, before publication and on unexpected access. If the risk is unclear, stop and ask the owner.

| Trigger | Proposed route | Exit |
| --- | --- | --- |
| High · public disclosure, permissions, destructive actions, migrations or licensing | Explicit owner authorization and paired review by default. Direct dispatch requires a recorded owner exception. | Always require independent review of the fixed candidate and owner approval for acceptance. Stop on unclear rights or exposure. |
| Low · isolated manual trial using only synthetic inputs in disposable local space, with no repository change, external effect, automation or shared contract change | Direct even for multiple trial files | Module Controller verifies the result separately and records the limits of the trial. |
| Standard · multiple changed files, behavior change or shared contract | One Internal Reviewer paired with one Executor | Reviewer reports directly to the Module Controller for acceptance. |
| Low · reversible local wording in a single file | Direct | Module Controller verifies in a separate context and records evidence. |

Count files across the task, even if split across commits. Creating four mock documents by hand in the isolated trial is Low. Adding those files to a repository is at least Standard. Publishing them is High. See [dispatch and exception authority](governance/ROLE_AND_PERMISSION_MODEL.md).

For every formal phase, independent review and owner approval apply even when all underlying tasks were low risk. The present mandate permits screened publication to a work branch before that review. It does not authorize a merge or release.

## 6. What proves independence?

Record distinct context references and separate grants. Give reviewers the task, immutable candidate, acceptance tests and sanitized handoff. Withhold the executor's live workspace, credential access and private conversation. Reviewers compare the pinned change, run checks in isolated disposable space if safe, add a counterexample and report outside the candidate. Unclear identity, mutable-only references or shared write authority block acceptance. Written policy cannot enforce operating system isolation.

## 7. How is state resumed?

Commit the approved plan, decision history, handoff and a short status index. Keep each fact in one authoritative record. The index links to it. Bind the exact candidate and verdict in the external review record. A successor reads these, checks the remote revision and repeats the outstanding step in its own context. If references disagree, freeze that step and reconcile with the owner. A late result remains evidence for its own revision only.

## 8. How does a human retain control?

The effective grant is the intersection of owner authorization, role limits, task scope and platform permissions. Deny unspecified writes. Require a recorded decision for material scope, rights, release or destructive changes. On pause, stop new dispatch, identify pending effects and verify actual termination before reporting a stop. Resume only with confirmed authority, a checked revision and an explicit list of unfinished operations.

## 9. What is the cheapest bootstrap?

Use a few human-readable files in an empty directory. A later local command can preview paths and fill in project, owner and initial task fields. Refuse conflicting targets and test repeat runs without network, model calls or a daemon. Measure the result by handing the directory to a new reader. A full project skeleton adds maintenance for unused features.

## 10. How would Multica fit?

Begin with an invented issue record and map its reference and revision by hand. Review the target version, rights and read permissions. In a separately approved sandbox compare a read-only CLI or API response against the manual mapping. Verify host identity, context separation, denied access and stale reads before considering dispatch. A later write experiment would need explicit scope, duplicate detection and a receipt. Ambiguous outcomes require reconciliation before retry. No source import, session takeover or service operation is part of Phase 0.

## 11. Who owns what?

These are conceptual responsibilities. The left side of each dependency uses the right side. No folders or services are implied.

| Area | Depends on | Keep in the framework | Delegate |
| --- | --- | --- | --- |
| Core | Nothing platform-specific | Terms, IDs, revisions, record meaning | Serialization tools when needed |
| Organization + Governance | Core | Roles, grants, separation and escalation | Identity, account administration and access enforcement |
| Workflows | Core and governance rules | Step order, risk selection, transitions | Queues, execution and scheduling infrastructure |
| Audit + Knowledge | Core | Evidence, decisions, handoffs and review criteria | Git, artifact storage and signed receipts |
| Templates + Skills | Relevant records and rules | Initial documents and repeatable procedures | Editors and existing task tools |
| Operations | Governance and evidence rules | Recovery expectations and ownership | Storage, backup engines and host supervision |
| Adapters + Tools | Public contracts they consume | Translation and verification | Vendor clients and platform APIs |
| Examples | Selected published contracts | Synthetic demonstrations | Disposable test environments |

Governance describes who may act. Workflows decide when to ask. Audit evaluates the result independently. Knowledge retains the decision. Core never imports a client, model, business schema or example.

## 12. Which choices can wait?

| Proposal | Alternative | Main cost or risk | Reconsider when |
| --- | --- | --- | --- |
| Markdown and Git for human records | Typed schema and service | Ambiguous fields, stale links | Two readers repeatedly disagree on the same field |
| Lightweight local checks using existing Git and Python standard library | Third-party scanner or hosted checks | Heuristics miss context and novel formats | Measured misses justify a reviewed additional control |
| On-demand local initialization | Always-on coordinator | Manual handoffs can lose updates | Concurrent tasks demonstrate missed transitions |
| File references and external review records | Central event database | Weak cross-project queries and tamper guarantees | A concrete audit cannot be reconstructed reliably |
| Optional boundary adapter | Embedded platform | Version drift and incomplete capabilities | A versioned, authorized sandbox trial shows a stable mapping |

Do not lock a product language, database, schema engine or orchestration framework here. Before adding a component, document the failure it addresses, the smallest alternative, its owner, a repeatable test and the cost of removing it.

**中文摘要**　建议先用规范和人工流程验证接手、复验与签批，再决定初始化工具和运行时。角色、实例、模型配置、工作流和平台适配各自独立。授权只取各层允许范围的交集。高风险操作须明确授权，正式阶段都要独立复验和人工签批。技术栈尚未冻结。

## Entry

### 从一个可观察的结果开始

**Ziyoudo Forge · From Idea to Software.**　先写一句“谁在什么条件下能做成什么”，再给一个必须拒绝的例子。选最接近的入口，在同一工作单记录已有资产的位置、版本、责任人、批准范围和反证。缺版本的资产可以辅助提问，不能作为已批准基线。多种状态并存时按模块选择，先保护运行系统。

| 现有起点 | 能沿用什么 | 首先核实的缺口 | 下一步和停止条件 |
| --- | --- | --- | --- |
| 一个想法 | 用户描述、目标、明确禁区 | 谁受益，何以判断成功，失败有何代价 | 访谈并写一对正反例。目标冲突交产品负责人 |
| 初步 Demo | 可操作路径、截图、反馈 | 区分真实行为、模拟数据和仅供展示的按钮 | 对关键一步补状态和失败路径。未确认的交互保留为候选 |
| 成熟蓝图 | 已签决策、术语、字段和页面 | 沿一个场景反查缺字段、冲突和不可测断言 | 只问差异，补开发对照行。无缺口可直达就绪核验 |
| 已做工程准备 | 架构、契约、依赖、环境、测试 | 当前版本能否复现，谁能改，预算是否生效 | 验证最小切片和授权，再派发。技术通过不自动开工 |
| 正在开发 | 现有工作单、分支、测试和未结评审 | 实际 HEAD、工作树、并行所有者和未交付差异 | 增量接管一个任务，保留已有文件与审批。冲突只锁重叠写入 |
| 暂停后恢复 | 冻结版本、最后回执、未完义务 | 授权是否过期，环境、外部效果或依赖是否漂移 | 先只读对账，只补失效证据。不可确认的写入不得重发 |
| 运行中维护 | 部署标识、监控、事故记录、恢复点 | 运行版本与源码差距、影响面、回退演练和变更窗口 | 先只读诊断，生产动作另核授权。回退不可信时暂停变更 |

### 四大体系共用一个工作单

| 体系 | 主责与输入 | 最小产物 | 如何知道可以交棒 |
| --- | --- | --- | --- |
| A · Product Engineering 产品工程 | 人主导，产品设计助理核对用户目标、现状和示例 | 蓝图中的术语、边界、决策、页面或接口行为、数据关系、正反例 | 产品负责人确认语义和核心设计，可指出每个未决项影响什么 |
| B · Engineering Readiness 开发准备 | 工程总控把已确认的场景与技术基线对照 | 对照行、技术取舍、数据和接口契约、依赖树、工具链、测试及恢复要求 | 每个适用检查有证据、责任人和版本，能判明允许的第一个动作 |
| C · Autonomous Engineering 自主开发 | 模块总控按风险及授权指定执行、内审与独立审核 | 任务差异、自检、固定候选、审核发现及整改复验记录 | 可从验收反查需求和授权，集成与发布分别核权，回读实际版本 |
| D · Operations & Resource Governance 运营及资源治理 | 维护者从立项即管知识、模型、成本、文件和运行状态 | 预算与实际观测、交接索引、恢复点、维护记录 | 下一人能复原版本与未完事项，运行偏差可返回 A 或 B 重新判断 |

四个体系共享前文的 Core、Organization、Governance、Workflows、Audit、Knowledge、Templates、Skills、Operations、Adapters、Tools 和 Examples。它们是责任划分。一个人可兼任产品负责人和协调者，执行与对同一成果的验收仍须分离。

### 一条能双向核对的需求

虚构的社区图书角要让读者预约书册。产品负责人在示例决策 D1 中把“预约”限定为保留取书资格，借出另办。为便于演示，假设同一本实体书同时只能有一个有效预约，取消后立即释放。以下均为设计样例，无真实批准或测试结果。

| 蓝图及决策 | 页面 Brief 和字段 | 数据、API 与不变量 | 开发任务与依赖 | 验收与证据位置 |
| --- | --- | --- | --- | --- |
| R1 / D1　可用时预约 | P1 详情页。点击后等待，成功显示“已预约” | F1 可用状态由服务端依实体书和有效预约推导。创建请求按操作标识去重 | T1 定义状态和唯一约束 → T2 实现创建 → T3 接入界面 | A1 同一操作重试只产生一条记录。看服务返回及持久状态 |
| R1 / D1　最后一本被抢先 | P1 冲突时刷新，保留返回入口 | F1 已被他人保留时返回冲突，不泄露他人信息 | T1、T2 → T3，测试夹具可在契约冻结后并行准备 | A2 两名读者同时请求，只能一个成功。另一个看到冲突，刷新后不可预约 |
| R2 / D1　本人取消 | P2 清单取消后 P1 可再预约 | F2 预约状态从有效到取消。本人校验与释放同一事务 | T1 → T4 取消及授权验证 → T5 跨页回归 | A3 本人取消可重约。越权请求拒绝且原记录不变 |

工作单就地关联“需求 ID → 决策版本 → 行为和字段 → 契约 → 任务 → 验收 → 证据 → 候选 → 结论”。反向从失败的 A2 找 T2 的并发约束、F1 的权威来源和 D1。若改成允许排队，先重开 D1，再复核受影响的两页、状态枚举、约束、接口、测试和迁移。旧版通过记录保留原指向。

页面交接要能还原用户动作。标注入口、角色、可见条件、正常、空、加载、失败、重试和无权状态，链接 Demo 版本，明确哪些为模拟。数据项注明定义、单位、空值、枚举变迁、唯一写入方、消费者和失效行为。由设计向实现检查所有动作，再从实现反查多出的字段或隐含权限。无界面项目以调用者、请求、结果及失败契约替代页面。只有高保真能够改变决策时才追加视觉细化。
