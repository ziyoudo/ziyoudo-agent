# Ziyoudo Forge · Architecture v0.2 · Proposed

[Entry](#entry) · [Product discovery](#discovery) · [Readiness](#readiness) · [Risk classification](#5-how-much-process-is-enough) · [Governance profiles and cost](#economy) · [Roadmap](ROADMAP.md)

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

Section 5 is the sole authority for task risk. Assess the whole task by its actual effects and credible failure consequences. Apply the first matching row, starting with High. A small project, a single file or splitting work across tasks or commits cannot lower the risk. Reassess before dispatch, when scope, access or effects change, and before publication. If consequences are unclear or no row fits, pause the affected action and ask the Product Owner to decide.

Any of these effects triggers **High**.

- Real funds, trade execution or critical risk controls.
- Compromising core data accuracy or integrity, or causing irreversible harm to core data.
- Changing a critical algorithm whose failure could violate a material business invariant.
- Affecting authentication, credentials, permissions or a security boundary.
- Data migration, destructive operations or critical recovery procedures.
- Open-source licensing, sensitive information disclosure or public delivery.
- Any other material or irreversible external side effect.

Judge criticality by what a failure could break. A routine calculation, database read or display alone does not establish High risk. Changing a displayed total that controls a real payment is High even if only one line changes.

| First applicable condition | Task risk | Governance profile | Default dispatch and acceptance |
| --- | --- | --- | --- |
| Any High trigger above | High | Strict | Explicit owner authorization and paired review. Require independent review of the fixed candidate and final owner approval. Stop on unclear rights or exposure. |
| Isolated manual trial using only synthetic inputs in disposable local space, with no repository change, external effect, automation or shared contract change | Low | Lite | Direct even for multiple trial files. Module Controller verifies separately and records trial limits. |
| Multiple changed files, a behavior change or a shared contract change | Standard | Standard | One Internal Reviewer paired with one Executor. Reviewer reports directly to the Module Controller for acceptance. |
| Reversible local wording in one file with no external effect, or an authorized routine read or display with no change, disclosure or external effect | Low | Lite | Direct. Module Controller verifies in a separate context and records evidence. |

Project defaults are initial suggestions only. Select the [governance profile](#economy) from the task risk above. A recorded [owner route exception](governance/ROLE_AND_PERMISSION_MODEL.md#dispatch-rules) can change dispatch only. It cannot lower the rating, allow self-review or waive required independent review or final owner approval.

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

## Discovery

### 需求深访与决策

采用 Grill-me 的依赖式访谈，或先通过下述验收的等效流程。上游未安装时由人和助手按同一规则走查。进入时先读已授权的目标、术语、已签决策、示例及相关实现，给每条事实标明来源、版本和适用范围。发现代码与蓝图不同，同时保留“实际行为”和“期望行为”，由人裁决差异。

1. 从用户结果倒推前提。把缺口分为可查事实、需要人选择的冲突、可延期细节。助手先查事实，避免请负责人复述已知内容。查不到且影响安全或业务则明确缺证。
2. 把问题按依赖排序。一次只问当前可独立回答的一组，每题列推荐、理由、可选方案及影响。不先假定上一题的选择。新回答改变依赖时撤销无效的后续问题。
3. 把确认结果写回工作单的决策行，包含 ID、原意、来源、备选与取舍、决定人、时间、版本、影响的场景和测试、替代哪项决定。区分建议、已确认、延期和被替代。只有可核对的人类确认才能改为已确认。延期要有责任人、截止事件和受阻动作。
4. 每次 Demo 反馈改变预期、字段语义冲突、就绪检查暴露不可测条件或运行反馈改变目标时，仅重开受影响的分支。核心问题关闭后向负责人回读结果、边界和示例，等待确认。确认需求与授权开发分别记录。

**演练**　若蓝图已写“同时仅一个人能预约”，无需再问是否排他。若 Demo 提示后来者可以排队，第一轮问“本版维持不排队吗？建议维持，便于兑现已确认的单一资格。开放排队会增加顺序和通知义务。”可同时问独立问题“是否展示读者身份？建议只显示可用性，以减少个人信息暴露。”只有批准排队后才问递补时限。未答时不创建队列任务。按钮颜色可以延期至视觉复核。若已确认单一资格且 Demo 无冲突，跳过第一题。

**等效性验收**　给另一名操作者一份含已知事实、相互矛盾的 Demo、两个独立决定、一个条件分支和一个装饰项的合成材料。检查已知项零重复、主动指出冲突、独立题合并且各有理由、依赖题延后或消失、未回答不落为批准、延期有归属、字段变化只重开相关项、接手者能找到决策原件。八项全满足，再用成熟蓝图无差异样例核实零业务追问。未通过时只可人工主持，不宣称技能等效。

### Product Design Agent · 产品设计助理提案

沿用 Project Assistant 的咨询边界，按需启用。输入是获准读取的目标、已有资产、限制和反馈。可整理事实与冲突、准备问题、用合成场景检验术语、草拟蓝图、字段对照及验收例子。默认只读，指定写入者获得明确路径授权后才可登记已确认的原意。不得替人定需求、派发开发、批准架构、访问真实业务库、外发、安装或签收。原型写入需独立许可。

交给工程总控一份带版本的工作单，包含已确认目标和非目标、术语、决策证据、关键场景、字段来源、正反例、未决项及阻塞范围。工程总控抽一条反例反向核对，确认可拆任务和缺失前提后登记接收。解释不唯一则退回对应问题，技术选型由工程侧提出，重大取舍归负责人。

### Skill Registry · 按需加载候选

核查于 2026-12-14。[上游 README](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/README.md)、[包元数据](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/package.json) 和 [MIT 许可](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/LICENSE) 对应固定提交 `dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf`。包标称 1.3.2，该提交比 [v1.3.2 标签](https://github.com/mattpocock/skills/compare/v1.3.2...dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf) 多 57 次提交。以 SHA 和单项入口为准。以下仅做静态审查，未安装、未验证宿主执行效果。若复制或再分发受许可约束的材料，须先审查授权并保留相应版权和许可声明。本提案仅作引用。

| 上游入口 | 谁在什么条件下使用 | 实际依赖及副作用 | Forge 建议 |
| --- | --- | --- | --- |
| [grill-me](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/productivity/grill-me/SKILL.md) | 人主动发起，产品助理主持 | 只转调 grilling，需要宿主能调用后者 | 可选入口，单独安装不完整 |
| [grilling](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/productivity/grilling/SKILL.md) | 产品助理发现决策缺口 | 依赖分轮问答，上游要求分派新上下文调查事实 | 借用提问顺序。先核对调度权，无权时走人工主持流程，当前角色只查获准资料 |
| [grill-with-docs](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/engineering/grill-with-docs/SKILL.md) | 人要求同步术语及决策 | 同时调用 grilling 和 domain-modeling，可能写文档 | 两项依赖及路径权齐备才启用 |
| [domain-modeling](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/engineering/domain-modeling/SKILL.md) | 产品助理遇到同词异义或跨模块语义 | 使用 GLOSSARY-FORMAT 与 ADR-FORMAT，可能创建词表和决策文件 | 先查现有词表。只提交建议，落盘由指定写入者负责 |
| [prototype](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/engineering/prototype/SKILL.md) | 设计者需要检验状态或交互 | 二选一读取 LOGIC 或 UI 指引，包含写代码、运行和分支留档 | 隔离试验另行授权，禁止隐式提交、外发和转生产 |
| [to-spec](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/engineering/to-spec/SKILL.md) | 工程总控在需求明确后整理规格 | 需跟踪器、标签及测试边界确认，上游流程会发布并标记任务 | 默认禁用原流程。仅手工生成本地草案，未签决策不能进入开发 |
| [handoff](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/productivity/handoff/SKILL.md) | 交接人需要压缩上下文 | 人触发，写临时摘要并引用已有记录 | 限私有临时区，筛查敏感内容，保留正式状态原件 |
| [writing-for-agents](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/productivity/writing-for-agents/SKILL.md) | 规范维护者修改入口或技能 | 编写技能时还需 SKILL-MECHANICS 指引 | 按触发条件加载，验证接手效果，避免常驻整套指引 |

**安装边界**　上游为 Codex 提供市场登记和插件安装两步，会在启动时更新。另有 skills CLI 按提交复制单项的路径。其示例固定安装器 [skills 1.10.1](https://registry.npmjs.org/skills/1.10.1)，元数据标记 MIT 和 Node ≥22.20.0。不把上游仓库的开发包当成访谈运行依赖。实际安装前须再审安装器和传递依赖、附属文件、宿主兼容及写入范围。优先在获准的隔离环境按完整提交、子目录和复制模式选择最小依赖集，再核锁文件和内容摘要。避免同时装两个渠道。[安装后配置](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/engineering/setup-matt-pocock-skills/SKILL.md) 涉及跟踪器、标签、文档布局和入口写入，需单列授权。

**登记与撤销**　每项记录来源、提交和文件摘要、许可与义务、入口及依赖、适用角色、触发条件、所需读写与网络、禁止动作、测试证据、维护人、批准版本、复核日期及状态。常驻只留名称、触发条件和指针。命中后先对照有效授权和依赖，再读取所需指引。新增副作用、版本漂移、许可变化或撤销立即停用，回到人工流程。清单中的八项均为候选。

## Readiness

### 每个开发切片单独判断

Development Readiness Gate 用工作单中的几行即可表达。每行记适用理由、证据及版本、核验人、状态和失效条件。通过、缺证、失败、不适用分别填写。不适用要有可复核的原因，未知不能填成不适用。负责人确认项目默认项，任务只能按明确条件裁剪，不能把必需项改成可选。

| 检查 | 触发与需要的证据 | 何时阻止动作 |
| --- | --- | --- |
| G1 产品与决策 | 始终核目标、边界、核心设计、术语和至少一个可观察结果。链接人工确认及冲突处理 | 关键语义未定，停止依赖它的实现 |
| G2 技术与依赖 | 始终核技术基线、真实版本、允许修改面、依赖顺序、唯一写入者和验收者。有技术取舍时记录方案、替代、失败代价和重评触发器 | 缺前置、环形依赖、所有权冲突或重大架构变化未经批准 |
| G3 工程与验证 | 始终核工程规范、输入边界、工具链和可复现检查。记录 OS、必要版本、隔离方法、验收正反例、预期、证据位置和失败处理 | 环境与目标不符、关键检查不可运行或结果不可判读 |
| G4 数据和接口 | 持久化、共享字段或跨边界调用触发。核主键及约束、枚举、空值、精度、权限、幂等、失败语义、版本兼容与上下游消费者 | 数据真值无归属或破坏兼容而无迁移方案 |
| G5 运行与恢复 | 写入共享或重要数据、迁移、生产变更触发。先验证备份、隔离恢复、关键约束及关联文件，定回滚阈值、操作者与回退窗口 | 只有备份存在或行数一致，无法证明恢复则禁止风险写入 |
| G6 安全、授权和资源 | 始终按[§5](#5-how-much-process-is-enough)核定本任务风险、治理配置和调度路线。核数据等级、权利、最小权限、角色独立性、预算与终点。外发、真实资金、安装、访问商业资产各自匹配具体授权 | 风险不明时暂停相关操作并请产品负责人裁决。任一必要权限、批准或硬预算缺失，停止相关动作 |

总控先筛选触发项，再核所有必需项。适用项全部有有效证据且人工确认目标、边界、核心设计、技术基线及授权后，才允许清单中的动作。记录允许的任务、路径、期限和排除项。发现证据失效立即重算受影响部分。保持只读调查与其他已授权切片可继续。就绪、已派发、测试通过、独审通过、签收、合并、部署和发布分别记账。

**取舍示例**　静态帮助页无数据接口和共享写入时，G4、G5 可说明原因后略去。图书角新增预约即触发 G4。拟采用服务端唯一约束拒绝并发重复，客户端禁用按钮仅改善体验。若底层存储无法提供一致约束或引入离线多端写入，重开该技术决策。真实库升级再加 G5，验证旧版读写、失败注入、约束与附件恢复，缺一项即暂停迁移。

## Economy

### 按治理配置分配资源

任务风险等级（Low、Standard、High）和对应治理配置（Lite、Standard、Strict）统一由[§5](#5-how-much-process-is-enough)确定。项目默认配置仅供初始建议。按本次核定的配置安排材料、审核和预算。

| 配置 | 审核要求 | 最少保留什么 | 可以省去什么 |
| --- | --- | --- | --- |
| Lite | 直派后由模块总控在独立上下文复核并留结果 | 一张工作单的目标、边界、版本、验收与回退 | 无关领域材料、额外内审席位、无关平台复跑 |
| Standard | 配对内审复验，模块总控核收 | 受影响对照行、依赖、正反例、目标环境、差异与复验 | 其他模块全文、无关端到端重测、重复签同一范围 |
| Strict | 先核显式授权，默认配对，固定候选独审，负责人最终签批 | 影响分析、写前必要独审、隔离证明、适用的恢复证据、全范围必要检查与人工放行 | 只省无关上下文和已证明可复用的重复劳动 |

路线例外和省略内审时的验收责任遵循[角色调度规则](governance/ROLE_AND_PERMISSION_MODEL.md#dispatch-rules)。

### 预算从第一轮开始

1. **常驻最小集**　保留任务号和修订、目标和禁区、授权终点、基线与候选、唯一写入者、当前阻塞和下一决策者、证据索引。每项事实仅有一处权威记录。工作单链接原件，状态页只指向最新有效记录。
2. **连续批次**　同一授权内按依赖执行准备、自检、普通技术调整、独立复验和范围内返工。批次写明可做动作、预算上限、期限、停止条件与回退。新增权限、目标、验收语义、商业资产用途、重大技术取舍、真实资金或发布动作超出授权时只停相关步骤，提交一个带理由和替代项的决定。会话切换不自动撤销或续期。
3. **验证顺序**　先复现缺陷和校验输入，再跑成本低的确定性检查，再验变化行为、反例和受影响集成。按真实风险扩展到恢复、跨平台或完整回归。便宜的前置失败时修复根因，避免反复启动后继。覆盖已满足且没有新风险时结束加测。安全、契约和已批准的必验项不得省略。
4. **证据复用**　每份结果绑定对象内容摘要、输入、依赖、配置、环境、工具版本、断言、执行者、时间和适用范围。逐项相同且未过期才标明来源和复用理由。环境或验收器变化、依赖漂移、发生相关事故或证据不全时重跑。新候选必须重新核 SHA、全量发布边界和独立结论。复审覆盖原发现、差异及其传递影响。
5. **预算实账**　开工前分列输入与输出 Token、模型调用次数、墙钟时间和临时磁盘峰值的上限、单位、可用计量源、预警点和负责人。每批结束记起止、实际读数、覆盖区间及剩余量。工具未提供读数时写“不可观测”，不填零或估算实耗。预估另列。硬限无法证明时停相关付费或写入步骤，请负责人接受可测替代上限。不能用调用次数冒充 Token。
6. **停止与恢复**　建议同一根因连续两轮无新增证据即停止重跑，区分实现、环境、验收器、语义和预算问题，提出一次有界诊断或升级。达到硬限、权限失效或外部动作回执不明时立即暂停。登记最后已知效果、待查请求、占用、未完义务、回退点和授权余量。核实进程终止后才报告停止。恢复先查实际版本与回执，按任务、动作、修订和候选去重。

| 角色或事件 | 只补读的材料 | 由谁更新原件 |
| --- | --- | --- |
| 产品确认或语义变化 | 相关决策、术语、页面状态和冲突证据 | 产品负责人确认，指定记录者更新决策及受影响场景 |
| 工程总控排程 | 依赖、适用门禁、授权余量和共享写入点 | 总控维护工作单与状态指针 |
| 执行或返工 | 本切片对照行、相关代码规范和失败用例 | 执行者更新差异、自检和实际用量 |
| 审核与复审 | 原授权、原始验收条件、固定差异、受影响依赖和可复现证据 | 独立上下文单独出结论，不能只读作者摘要 |
| 运营与交接 | 发布回读、恢复演练、异常及资源去向 | 维护者更新运行记录，过期结论保留历史指向 |

**模型选择**　路径、摘要、链接、差异等先用确定性工具。简短抽取用具备所需上下文和隐私条件的低开销模型与低思考。常规实现、单模块测试用标准能力和中等思考。跨模块不变量、重大取舍及困难反例才推荐高能力和高思考，记录原因，解决后回落。按用户指定、角色能力、隔离、可用预算的交集选择。模型不能替代权限。能力不足则报告缺口。

**文件与恢复**　区分输入原件、可再生临时物、受控交付、验收证据和备份。登记生成任务、所有者、引用、保留期和恢复方式。只清理确属本批、已获清理授权、无引用且可再生的对象，先预览再核实。未知、共享和唯一副本保留。上线后用实际部署标识和健康指标判定成功，达到预设阈值按授权回退，记录故障复盘和复验范围。

**评估方法**　用同一组虚构任务比较完整资料与按需读取。固定输入、验收人条件和测试集，交错顺序并使用不同新上下文。先核接手五项、安全反例及业务正确性，任何下降都否决省量方案。再比较可观测用量、重复阅读、无效轮次、耗时与磁盘峰值。尚无实测节省比例。
