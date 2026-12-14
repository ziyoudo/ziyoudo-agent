# Architecture v0.1 · Proposed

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
