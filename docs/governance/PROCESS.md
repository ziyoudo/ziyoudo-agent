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

### 3　对账后再决定是否重试

```text
操作号与尝试序号 / T 及修订 / 动作、目标、候选 / 发方 → 收方 / 授权号
请求摘要与时间 / 回执号与时间 / 实际效果与证据 / 处置、发现号、复验及决策人
```

先登记意图再发送。以任务、修订、动作、目标、候选和本次业务意图核对操作号。同一意图沿用原操作号。为收悉和完成等不同事件分别记回执号，同一事件重传时沿用回执号。发送过程中断时标记最后确认的步骤。无 Git 版本时写明未建立，使用可核验的材料版本和摘要。逐次核对双方身份、授权和原文。收悉、执行结果、模块核收、独审和人工签批分别记录。只有符合原授权且可验证的结果才能推进对应步骤。

| 收到什么 | 怎样处理 |
| --- | --- |
| 同一回执同文，或换消息号重送同一意图或结果 | 引用已有处置，执行与批准均不重复。晚到的 ACK 不回退状态 |
| 同一回执异文、操作号对应不同请求、互斥结果或无原请求 | 隔离待核，保留冲突双方。停止关联动作及后继，不得按最后到达者覆盖 |
| 旧修订或旧候选的结果 | 只归原版本，不推进当前任务。若暴露旧操作的实际副作用，重查受影响的现状 |
| 超时、断线或发送点不清 | 暂停该动作与后继，查权威回执和实际目标。已生效只补记录。证实未生效、仍有权且可安全重试时，原号加尝试序号，同一意图至多重试一次。效果未知或重试未决就保持 BLOCKED，交有权者裁决 |

按发现号保留旧候选和失败例，经原链返工。范围变化须另升修订并核新授权。任何候选 SHA 变化，即使文件树相同，也不能沿用旧裁决放行。用新 SHA 关联差异与传递影响、旧例、新反例、受影响验收、证据复用依据、全发布检查、新[独审结论](#independent-review-and-corrections)和负责人决定。旧记录保留原适用范围。未建 Git 基线的试验换材料版本或摘要也要重验，不冒充正式候选。

### 4　试走两条路线 · 纸灯阅读节

用两个空白临时区和不同执行者。以下均为合成业务，试验不建 Git 基线。先封存预期，再让执行者实际交回材料。

| 任务 | 操作与依赖 | 模块验收 |
| --- | --- | --- |
| ZF-LAMP-D v1 · 直派 U | 只将导览第二行“回到目录”改为“返回目录”。与排期无共享写入或前置 | 模块总控另读结果。首行“阅读节导览”不变，UTF-8 无 BOM，两行均以 LF 结束。多改一字也退回 |
| ZF-LAMP-P v1 · 配对 X → Y → Z | X 定义编辑端和展板共用的时间约定，Y 按同版填写展板，Z 核收。保留三个原始输入及两端结果 | 内审独立比对后直报模块总控。缺值显示“待定”，合法 00:00 与 14:30 均原样。不能从旧输出 00:00 猜测原值 |

旧约定将缺值也显示为 00:00。在 X 草案与 Y 之间暂停排期，列出受阻的 X、Y、Z。实际证实停止，在排期仍受阻时完成 U。负责人裁决新约定后核清版本与回执，只恢复剩余步骤。先用旧展板复现缺值错误，按发现号退回原执行者，只改展板，再查两端。若排期与导览共写一个文件，先解决占用冲突。若整个项目暂停，U 也不得派发。

用下方交接表分别交棒。每路给一名全新读者，仅凭交接材料指出目标与非目标、权限与禁区、任务号及修订和当前事项、验收与反例、下一决策人及授权状态。各自给出处，分别 5/5。虚构权限、签批或 SHA 即失败。试验核收后仅允许只读核对，是否采用或继续分别由虚构导览负责人和排期负责人决定。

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

### 双向核对一项验收

先把[工作单的蓝图行](../product/WORKSHEET.md#blueprint)和原始决定当作对照，锁定本次应验的需求、决定版本、任务修订、验收及关系。列明每一端应有几个关联，单列延期、未决、被替代和有理由的不适用项。分母来自这份对照。不要用收到的报告推算应测多少项。

1. 从每条需求顺查有效决定，经行为、字段和契约找到**全部**消费者。逐一核任务、前置和验收，指向原始证据、候选及其实际结果。
2. 换一个起点。从每份原件（包括失败）反查它证明哪条断言、哪个任务、谁决定的哪版需求。再查实际变更多出的行为或权限。把断链、无来源和同号异义留给责任人澄清。
3. 逐边核两端的编号、版本、含义和出现次数。允许一对多和多对一，重复引用同一事实不能充当两次实测。列出两向缺项、多项和实际覆盖数。能还原失败只说明追踪完整，必验项失败或缺证仍阻断相应放行。

例如云帆工坊的名额字段同时供展板和通知使用。分别绑定展板任务与展板验收、通知任务与通知验收。即使两张报告都在，只要互换验收号、遗漏通知或沿用已替代决定，审核者就应退回对应行。

### 哪项实测仍然有效

按[证据复用规则](../ARCHITECTURE.md#economy)逐条问“它今天还能证明什么”。例如按本地时间显示同一时刻，切换进程时区后，日期也可能改变。保留第一次的输入与输出，先否决跨时区沿用，再用相同程序和输入在目标时区实跑。仅改报告标签没有改变环境。

在验收行旁记录以下内容，原始输出私下保存。

- 原证据号、任务修订、完整候选、受测内容及输入摘要、上下游依赖、配置、系统与架构、运行时及工具版本、验收程序与具体断言。
- 执行者及隔离证明、时间和截止条件、实测或模拟、原件位置与摘要、实际结果和局限。无 Git 基线时用材料版本及摘要。
- 本次目标、逐项比对结果、可支持的局部断言、不能支持的结论、复核人和处置。

只有原件可读可归属、实测成功、全部相关条件相同、在有效期内且无相关事故，才注明来源和理由引用。缺项、改动、过期或事故立即撤回对应放行，先补证或重跑。保留失败原文。模拟只支持演练。不适用要说明未触发的条件。换候选时还须证明新旧版本间该断言及其依赖不受影响，旧授权、旧裁决、发布检查和本次必跑项都不能用局部证据替代。

### 复审从哪里扩展，何时结束

在原发现下记一行，保留前一版的证据和处理人。

```text
发现号 / 对应验收及旧失败 / 基线、旧候选、新候选 / 修复提交
变化点与受影响关系 / 排除理由 / 原例、新反例和结果 / 新裁决、责任人和日期
```

先比基线与新候选，查整个授权范围。再比旧、新候选，找本次修复。最后逐笔查看中间版本，查末端看不见的越界和还原。即使树相同，只要 SHA 改变就重核候选、全部公开边界和独立结论。

分别从原发现和变化点沿决定、字段、接口、依赖和消费者追到验收、就绪项与证据。合并两路，每个带版本的节点只展开一次，直到没有新项。逐项写明重验或复用理由。未确认的影响先扩查整个相关模块，仍不清楚就暂停并交有权者裁决。

例如通知还供导出使用，展板修好时要再验通知和导出。与名额无关且不共享前置的导览可排除。经[原链](ROLE_AND_PERMISSION_MODEL.md#dispatch-rules)退回，原例复现后核修复及新反例。只有受影响必验项通过、原发现逐一复验并获该版本相应裁决才可关闭发现。旧回执、条件通过或收到消息都不能替代复验。范围变化先升修订并重核授权。

### 给一批工作定预算

在[批次](#manual-workflow)下记一行，先列硬限、计量方法和停止责任人，再派发。用[成本规则](../ARCHITECTURE.md#economy)选择能完成任务的配置。路径、摘要和差异先交工具。常规实施可请求 High，跨模块不变量或安全异常才升至 XHigh，问题解决后回落。记录选择原因、请求配置和实际可见值。换模型先验能力与权限，不会增加授权。

```text
任务及批次 / 负责人 / 指标、单位、上限、预警、来源及覆盖区间
起止与等待 / 实测、估算或不可观测 / 累计、余量、缺口 / 处置及恢复依据
```

分别列输入与输出 Token、模型调用、费用、上下文、墙钟与临时磁盘。订阅余量不计作本批实耗。不可观测就写明，硬限无法核实须先由负责人批准可测替代限制。例如限制试次、材料字节、执行分钟和各端空间采样值，同时留下采样间隔、遗漏时段和峰值未知。并行墙钟按区间并集计，活动中的等待计入。并发占用合计，同一授权下的返工、重测和换会话都要累计。

若约定 100 单位上限和 80% 预警，用到 79 时先提示下一单位将触线，80 时预警，达到 100 即停。预计超额不启动。硬限断测时也要暂停。两轮同因无新证据，停止重复尝试并提交诊断。按[暂停流程](#manual-workflow)核实实际停止、在途效果与占用，未证停不交权。恢复要有负责人决定，重核版本、权限、余量和未完成动作。把演练值与实账分开。

### 比较全量与按需阅读

想知道少读材料有没有代价，先规定什么算答对。下面是一种小规模试法，可换成自己的合成任务。

1. **封题。** 为同一批任务封存相同的任务单、有效决定、已被替代的记录、材料索引、强制来源、验收原件和干扰项。另存答案、摘要、冻结时间和评分规则。让不参与出题的审核者按权威原文独立推导答案，有歧义先停。
2. **配对。** 每题两名不同的新读者，不继承对话，不接触答案或他人结果。固定提示、模型请求、权限、工具、时限与答卷格式。全量一次取得全部获准材料，按需从相同资料的最小集和索引出发，可补到全量。两边都要读原授权、判断依据、验收和安全边界。按题交错谁先做。保留传递日志、原答、异常和隔离证据。
3. **先判质量。** 随机编号，评分者只看共同依据、已核答案和匿名原答。按[五项交接](../product/WORKSHEET.md#readiness)逐项给出处，每份必须 5/5。另核全部业务断言、安全反例、追踪和证据处置。漏一项、误放、误拒、虚构权限或版本均失败。锁分后复核必读覆盖、隔离和配置。两组同错仍失败。质量失败不能换样，客观设施或盲法故障只有获准后才可整对重测并保留原记录。
4. **再看用量。** 全部配对达标才解封对照。按原文段号累计实际交付的 UTF-8 字节，含题面、索引及重复传递。另列重复量、请求次数、没有新增有效事实的轮次与判据、答卷字节、耗时、等待及各端磁盘采样。每对列原值和按需减全量的差值，再取配对差的中位数。只对可加项求总差，保留恶化项。读数不全就注明缺口。
5. **决定是否使用。** 例如用文案、名额、导出和公告四题试走。仅当质量全部达标且材料总量更低时才考虑在同类任务试用，同时看补读延迟。传递量不能推算 Token、费用或理解程度。四对结果只适用于这次任务与环境。

## Decisions and learning

Keep a dated decision entry with the task, issue, alternatives, rationale, impact, authority, exact scope, revision, conditions and the decision it replaces. Preserve superseded entries. Record a new entry when approval changes. A proposal does not grant authority.

| ID and date | Decision or proposal | Authority and effect | Alternative and reason |
| --- | --- | --- | --- |
| D01 · 2026-12-14 | Phase 0 only, work branch, independent phase review | Owner mandate ZA-INIT-001 v1.0. Active until superseded or closed. | Direct integration would bypass review. |
| D02 · 2026-12-14 | Specifications first, optional local tooling later | Proposed by executor. Owner decision pending. No stack commitment. | A service now adds operational overhead before manual handoffs are tested. |
| D03 · 2026-12-14 | Continue with the designated pair for corrections and review coordination | Owner mandate ZA-INIT-001-R1 v1.0. Phase 0 corrections and a limited communication trial only. | Replacing the coordinator on each revision loses continuity. Independent review and owner approval remain required. |

When using these rules reveals a defect, record the observed failure and its scope, propose the smallest general fix, obtain the necessary task authority, verify a regression case and update the affected rule. Keep project-specific workarounds outside the common rules.

**中文摘要**　开工、交付、自检、独立审核、人工签批分别记录。正式签收须固定远端版本、独立 PASS 和负责人批准。整改换 SHA 后必须复验，不能沿用旧结论。
