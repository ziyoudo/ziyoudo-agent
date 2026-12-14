# Engineering practice inventory

[Lifecycle extraction and disposition](#transfer) · [Architecture](../ARCHITECTURE.md)

ZA-INIT-001 · WP-02 · Sanitized findings · 2026-12-14

We inspected a private engineering repository's committed entry instructions, rules, plans and successive review and recovery handoffs (E). We also read Multica interface documentation and local multi-host delivery and simulation reports (M). We did not run source tools, inspect conversations, open business databases, change services or reproduce those trials. Private records and source identifiers stay outside this repository.

**Evidence key** · Used means a real work product demonstrates use. Trial means a source report describes a bounded test. Simulation means only synthetic evidence exists. Documented means a rule or interface exists. None establishes a successful Ziyoudo runtime or independent acceptance. Each proposed transfer below must pass its own test.

## E · Project engineering

| Original problem and observed response | Evidence and limits | Portable proposal and destination | Disclosure or rights risk | Independent test with invented data |
| --- | --- | --- | --- | --- |
| E1 New sessions lost their starting point. A root guide points to a plan, status and latest handoff. | Used. A review recorded a fresh navigation exercise. | Templates · Link responsibilities and a reading order using relative paths. | Private trees and instructions. Redesign both. | Give a fresh reader just a checkout. Ask for the current baseline, next step and forbidden action. |
| E2 Parallel writers collided. Modules have named writers and a single maintainer for shared status. | Used in plans and history. Enforcement unproven. | Organization · Assign one writer per shared record per revision. | Remove staff identities and internal module names. | Submit two overlapping assignments. Require an explicit transfer before the second edit. |
| E3 A technical proposal could be mistaken for start permission. Separate versioned plans identify scope and approval. | Used. Review records kept approval open after design review. | Governance · Bind task ID, rationale, allowed work and start decision to a revision. | No signatures or internal task text. | Approve a design alone. Execution must stay blocked. |
| E4 A moving branch obscured what was reviewed. Reviewers named a commit and reported fixes by finding. | Used across several rounds. Some defects survived retest. | Audit · Link finding, old SHA, correction and new verdict. | Keep private diffs and evidence links out. | Move the branch after a review. A previous verdict must not approve the tip. |
| E5 Local checks passed with untracked prerequisites. A clean checkout exposed a missing input. | Trial with differing local and clean results. | Tools · Check from tracked inputs and isolated scratch space. | No source fixtures or proprietary dependencies. | Omit an input and verify that a fresh run reports the gap. |
| E6 Progress reports confused candidates and accepted work. Handoffs distinguished test scope and pending decisions. | Used. Stale links surfaced in review. | Knowledge · Use one status index with evidence references and a named next owner. | No internal dashboard, raw logs or cloud locations. | Remove a referenced record. A second reader must flag incomplete evidence. |
| E7 Cleanup could erase the only result. Inventory and ownership checks precede deletion. | Trial for inventory. Universal safe deletion unverified. | Operations · Classify temporary, retained and unknown files. Preview by default. | Retention periods and paths are private policy. | Mark a synthetic output as referenced and another as unknown. Preserve both. |
| E8 Matching counts hid migration errors. Fault tests compared schema, keys and data on recovery. | Trial found counterexamples. No blanket recovery claim. | Operations · Specify rollback invariants independent of database vendor. | Exclude schemas, records and queries. | Change a key constraint without changing row counts. Require rejection and intact backup. |
| E9 A backup could depend on its source. An isolated restore checked integrity and cross-file references. | Trial with source access denied. Physical loss and site recovery unproved. | Operations · Separate copy verification from a restore exercise. | Exclude archives, locations and manifests. | Restore invented records in a clean location. Detect a missing attachment and altered bytes. |

## M · Collaboration

| Original problem and observed response | Evidence and limits | Portable proposal and destination | Disclosure or rights risk | Independent test with invented data |
| --- | --- | --- | --- | --- |
| M1 A role label could disguise shared state. A prototype separated role, session and execution node. | Simulation. Native window isolation unverified. | Organization · Require distinct context references and effective permissions. | No transcripts, real session IDs or model settings. | Relabel the same context as reviewer. Reject the review. |
| M2 Unclear dispatch allowed skipped review. A prototype paired an internal reviewer with one executor and routed results to module control. | Simulation. Concurrent reassignment unproved. | Workflows · Record one direct route per task and revision. | Rewrite interaction rules from first principles. | Try a second executor and a bypass. Reject both. Test the explicit no-reviewer route separately. |
| M3 Two hosts could disagree on task state. A Mac and a Linux VM read the same issue using the CLI. | Trial for reads only. Discovering tools did not prove execution or isolation. | Adapters · Identify task and revision separately from the host. | Omit addresses, mounts, accounts and diagnostics. | Compare synthetic reads on two hosts. Refuse dispatch if revisions differ. |
| M4 Paused work could receive stale results. A simulation recorded checkpoints and rejected obsolete replies. | Simulation. Live stop, resume and cross-model continuity unverified. | Knowledge · Hand over only scope, evidence, open work and the current revision. | Never export private chat history. | Resume from a summary. Inject a late result and ensure it cannot change status. |
| M5 Teams need an integration point. The versioned CLI and API describe issue reads. | Documented. Local API permissions and write safety untested. | Adapters · Map the smallest read response to an external reference. | Review upstream terms before integration. No SDK or code copied. | Compare a hand-authored sample with the public contract. Missing scope must halt the read. |

For M5 see the v0.15.0 [CLI guide](https://github.com/multica-ai/multica/blob/v0.15.0/CLI_AND_DAEMON.md), [API description](https://github.com/multica-ai/multica/blob/v0.15.0/server/pkg/publicapi/v1/openapi.yaml) and [license](https://github.com/multica-ai/multica/blob/v0.15.0/LICENSE). Additional conditions and separate component terms require a fresh rights check for any proposed use. These references support interface discovery only.

## Disposition

- **Retain as observed practice** · E1–E6 provide starting points for documents and review. Reproduce them before claiming general effectiveness.
- **Pending validation** · E7–E9 and M1–M5 need isolated tests appropriate to the claim. No agent or storage service is required now.
- **Keep private** · Original reports, source histories, operational details, personal communications, business files, identifiers and live evidence.
- **Exclude from the core** · Domain algorithms, vendor-specific routes, fixed headcounts, capacity limits and local retention schedules. No investigation of unrelated business systems was necessary.
- **Owner decisions** · Confirm the next template trial, any future public case study, and the deployment and licensing boundary before a live adapter experiment.

**中文摘要**　真实使用、局部实测、模拟和接口文档分别记录。可先借鉴接手顺序、权限分工和固定版本复验。双端能读同一任务，无法据此确认真实调度、停止、接管或跨模型续接。原始记录留在公开仓库之外。

## Transfer

### 跨项目工程资产提炼 · ZF-EVOLUTION-001

只读抽查产品与工程规划材料（P）、模块交付及运营记录（D）、协作平台接口及隔离试验记录（M）。只提炼能改变决定或验证结果的做法。原件、内部标识、业务内容和原始证据均不随附。前文 E1–E9、M1–M5 保留早期观察，本表补充流程瘦身和近期验证边界。

- **证据**　“用过”表示看到实际产物，“实测”表示来源记录了对应验证，“模拟”仅覆盖合成场景，“规范”只有书面要求。均为二手核查，未在源系统重新执行。可迁移性不等于已验证效果。
- **取舍**　每行的“边界”说明过度设计风险。通用表示可作为默认判断，条件表示命中时才用，专属表示仅保留问题意识。成本列依次为相对 Token 和维护影响，属于设计判断，无用量实测。
- **等级与归属**　L、S、H 对应 Low、Standard、High，列出典型适用面。实际动作从高风险优先判断。A 产品、B 准备、C 执行、D 运营。模块名沿用[架构](../ARCHITECTURE.md)。
- **权利边界**　P、D 无源资产再分发授权，限原创抽象。M 仅引公开合同，适配、复制和再分发须另审版本及附加条款。末列进一步限定每项不公开的内容。

| 项 | 实际问题 → 来源做法 | 证据 | 通用性与处置 | 过度设计边界 | Token / 维护 | 风险 · 体系与模块 | 隔离内容 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | 同词多义 → 从用户目标写概念蓝图和禁区 | 用过 | 通用·保留 | 首轮只覆盖一条主链 | 先增后降 / 低 | L–H · A Knowledge | 原始产品定义 |
| P02 | 功能缺上游 → 列功能、输入、产出、消费者和写入者 | 用过 | 条件·简化 | 只画变化的链，免全量重画 | 降 / 中 | S–H · A Core | 业务算法 |
| P03 | 页面猜数据 → 页面映射到字段来源和真实可用度 | 用过 | 条件·保留 | 无 UI 时用请求映射 | 平 / 中 | S–H · A Templates | 字段与路由表 |
| P04 | 静图掩盖失败 → 高保真 Demo 按场景和边界态对照 | 用过 | 条件·可选 | 仅在交互影响决策时做高保真 | 增 / 高 | L–H · A Examples | 设计稿、品牌 |
| P05 | 页面交接漏状态 → Brief 双向核对及跨页走查 | 用过 | 条件·简化 | 共用规则只引用一次 | 降 / 中 | S–H · A Templates | 原始素材及文案 |
| P06 | 设计文档互相冲突 → 开发对照表指明每个问题的权威来源 | 用过 | 通用·保留 | 用引用代替多份副本 | 降 / 低 | L–H · B Knowledge | 来源索引 |
| P07 | 枚举含义漂移 → 词表记录定义、合法变化及消费者 | 用过 | 条件·保留 | 只收易误解或跨边界的词 | 平 / 中 | S–H · A Core | 专属枚举和值域 |
| P08 | 数据变更不可退 → 分离目标模型和迁移输入，设约束及回退 | 规范 | 条件·保留 | 禁止套用某种库的实现细节 | 增 / 中 | H · B Operations | 表结构与迁移代码 |
| P09 | 架构惯性 → 记录取舍、替代项和重评条件 | 用过 | 通用·简化 | 可逆局部细节免独立决策文档 | 降 / 低 | S–H · B Governance | 内部拓扑 |
| P10 | 排程靠页序 → 依赖树关联共享前置、缺口和可并行切片 | 用过 | 通用·简化 | 小任务只列直接前驱 | 降 / 中 | S–H · B Workflows | 原始路线和里程碑 |
| P11 | 一项环境失败拖停全线 → 按前置和目标平台分别判就绪 | 用过 | 通用·保留 | 跨切片共享风险仍阻塞相关项 | 降 / 中 | L–H · B Governance | 工具链实物与环境 |
| P12 | 规范过宽或失守 → 按变更触发接口、质量和安全红线 | 规范 | 通用·简化 | 不把单一行业要求设为通则 | 降 / 中 | L–H · B Governance | 内部保护策略 |
| P13 | 每轮读遍历史 → 角色阅读矩阵和事件更新矩阵分工 | 用过 | 通用·保留 | 入口只驻留触发器和责任人 | 降 / 低 | L–H · D Knowledge | 私有路径和人员 |
| P14 | 初期交接不全 → 分步规格、计划、任务、验证及独审 | 规范 | 条件·简化 | 把重复字段合并进一张工作单 | 降 / 低 | S–H · C Templates | 原表单及审批文本 |
| P15 | 旧流程反复停顿 → 以职责、批次、终点承接连续授权 | 用过 | 通用·保留 | 到期、超权或目标变化即停 | 降 / 中 | L–H · C Workflows | 授权原件和会话 |
| P16 | 重跑昂贵且无增益 → 前置失败先定位，按风险选最小充分验证 | 用过 | 通用·保留 | 硬性验收不可削减 | 降 / 中 | L–H · C Audit | 内部测试夹具 |
| P17 | 整改触发全量复读 → 差异复审，核对依赖和旧证据适用域 | 实测 | 通用·保留 | 新版本不继承旧裁决 | 降 / 中 | S–H · C Audit | 原始运行记录 |
| P18 | 预算和临时制品失控 → 分开估算、实际读数、清理和交接 | 实测限局部 | 通用·简化 | 不要求中央计费服务 | 平 / 中 | L–H · D Operations | 账户、配额及磁盘布局 |
| P19 | 多平台适配变成固定席位 → 按模型、编号和文件套数硬绑定 | 规范对照 | 专属·淘汰 | 保留职责，去掉固定编制 | 降 / 降 | L–H · C Organization | 原模型映射与配置 |
| D01 | 新人问路 → 入口、唯一状态、任务和最近交接串联 | 用过 | 通用·保留 | 入口不承载所有历史 | 降 / 低 | L–H · D Knowledge | 私有目录 |
| D02 | 演示被当成交付 → 标注真实、模拟、待接入并绑定需求 | 用过 | 通用·保留 | 一份差异表即可 | 平 / 低 | L–H · A Examples | 界面与客户例子 |
| D03 | 多模块互相覆盖 → 模块契约、独立写入范围、共享记录单一维护人 | 用过 | 条件·保留 | 无并发时免多工作树 | 平 / 中 | S–H · C Organization | 组织和业务模块名 |
| D04 | 技术完成混同签批 → 正式任务、授权、交接、验收分别留状态 | 用过 | 通用·简化 | 统一表内引用独立回执 | 降 / 低 | L–H · C Governance | 签名、原件 |
| D05 | 自检通过仍有缺陷 → 干净环境独审，逐条反例追到修订版本 | 实测 | 通用·保留 | 复验跟随影响范围 | 平 / 中 | S–H · C Audit | 缺陷载荷和诊断 |
| D06 | 生成文件未必可用 → 打开成品，核对渲染、关键内容及目标环境 | 实测限部分环境 | 条件·保留 | 只对实际交付格式验收 | 增 / 中 | S–H · C Audit | 原始文件和截图 |
| D07 | 临时物挤占空间或误删 → 分类、预览、检查引用和唯一副本 | 实测限局部 | 条件·保留 | 默认不定时删除 | 平 / 中 | S–H · D Operations | 路径与留存周期 |
| D08 | 备份恢复缺关联物 → 隔离恢复并核对关联和结构 | 实测限局部 | 条件·保留 | 不从副本存在推断容灾成功 | 增 / 中 | H · D Operations | 备份与清单 |
| D09 | 本地结果冒充远端交付 → 逐项回读远端标识和摘要 | 实测 | 条件·保留 | 离线只登记待同步 | 平 / 中 | S–H · C Adapters | 存储标识与回执 |
| M06 | 身份与执行环境混淆 → 分离角色、会话、运行节点和权限 | 模拟 | 通用·保留 | 绑定失效重核，禁凭标题接管 | 平 / 中 | S–H · C Organization | 真实映射 |
| M07 | 双重指挥 → 每项任务内审和执行一对一，按原路退回 | 模拟 | 条件·保留 | 低风险直派另设验收人 | 平 / 低 | S–H · C Workflows | 通信原文 |
| M08 | 同一工作区自审 → 固定快照只读，独立证据区，正反权限对照 | 实测限隔离试验 | 通用·保留 | 沙箱实测不能证明平台全链路 | 增 / 中 | S–H · C Audit | 沙箱清单、机器身份 |
| M09 | 乱序和重复消息 → 以任务、动作、修订、对象核回执及失效 | 模拟 | 条件·简化 | 人工交接先用一条可核记录 | 降 / 中 | S–H · C Adapters | 消息、地址和凭据 |
| M10 | 共用平台语义被高估 → 先手工对照再试只读接口 | 实测限读取 | 条件·可选 | 写回和运行控制另设授权试验 | 增 / 中 | S–H · C Adapters | 平台源码及私有配置 |
| M11 | 把工具可见当作可接管 → 曾评估原生会话自动衔接 | 未证实 | 专属·淘汰 | 不承诺无损接管或自动唤醒 | 降 / 降 | H · C Adapters | 私人会话和平台内部接口 |

### 从重流程到可验证的小批次

早期分步审核保护了原意和实施前验证，但相同范围在规格、任务和交接之间反复搬运。后期实践把必要字段留在一处，把按角色读取、连续授权、差异复验和资源核收放在真正发生变化的节点。应保留早期的反例、独立性与签批，把文档数、模型数和重复审批从成功标准中移除。若无法解释某项证据如何改变放行决定，先取消重复副本。遇到新的数据风险、依赖漂移或验收标准变化，再扩大验证。

**迁移验收建议**　给两名新读者同一个冻结样例，分别从需求和失败测试出发，要求定位同一责任人、授权边界、原决策和下一步。再插入一个已过期环境回执与一个重复派发，要求拒绝复用和重复执行。记录分歧与实际成本。此为拟议试验，未在原系统运行。
