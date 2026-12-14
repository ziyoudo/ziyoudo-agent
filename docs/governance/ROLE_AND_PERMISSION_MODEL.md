# Roles and permissions

A role is a responsibility. An assignment names the actual actor, independent context, task revision, time or completion limit and allowed actions. A model profile describes capabilities. A workflow selects assignments and their order. An adapter maps permitted actions to a platform. None can increase the owner's grant.

## Minimum grants

| Role | Inputs | Duties and authority | Output and direct counterparts |
| --- | --- | --- | --- |
| Product Owner | Proposal, risks, evidence and verdict | Decide scope, major changes, start, acceptance, release and revocation | Recorded decision to Project Controller and independent reviewer |
| Project Controller | Owner grant and project status | Coordinate modules, reconcile shared status and request review. No unilateral expansion. | Module brief to Module Controller, review request to Independent Reviewer, escalation to owner |
| Module Controller | Module brief, dependencies and grants | Select route, assign within the module, accept module results. Check work directly when omitting internal review. | Assignment and disposition to Internal Reviewer or directly to Executor, status to Project Controller |
| Internal Reviewer | One assignment and candidate evidence | Dispatch to one paired Executor, inspect read-only, request bounded corrections. No implementation edits. | Instructions and findings to paired Executor, report directly to Module Controller |
| Executor | Approved task, base, paths and tests | Edit assigned files and self-check. Commit or publish only when granted. No dispatch or final review. | Candidate and handoff to paired Internal Reviewer or directly to Module Controller |
| Independent Reviewer | Fixed remote SHA, scope and sanitized evidence | Reproduce in an independent read-only context. No implementation, dispatch, merge or release. | Findings and verdict to requester and Product Owner |
| Project Assistant | Approved materials and question | Summarize and identify gaps. No code write, dispatch or approval by default. | Brief to requester |
| Technical Mentor | Technical question and safe constraints | Advise on alternatives and risks. No code write, dispatch or approval by default. | Recommendation to requester |

## Dispatch rules

Use the first matching row in the [risk table](../ARCHITECTURE.md#5-how-much-process-is-enough). A small project may let the owner perform coordination. Name the person responsible for module acceptance. Do not combine execution with reviewing that same work.

- **Paired route** · Module Controller → Internal Reviewer → Executor. Within a task each internal reviewer and executor has exactly one counterpart. Report back along the same route. The reviewer communicates directly with module control. No parallel supervisor or bypass.
- **Direct route** · Module Controller → Executor. Without an Internal Reviewer, the Module Controller receives the result directly, checks scope and revision, repeats acceptance checks in a separate context, records gaps and either accepts the module result or returns findings to the Executor. If no separate acceptance context exists, block acceptance.
- **Phase review** · The Independent Reviewer reports a verdict for one SHA. The Product Owner retains final decision authority. This is separate from either module route.

Only the Product Owner may approve a different route before dispatch. Record the task, revision, reason, limited scope, acceptance actor and expiry. An exception cannot waive separation, high-risk independent review, formal phase review or owner sign-off. A small team or a deadline alone grants no exception.

Record task, revision, sender, recipient, action, grant, handoff reference and result. Reject cycles, unrecorded delegation, conflicting writers and duplicate pairings. End an old assignment before a recorded replacement. A correction returns through the same chain with a finding reference. A change to the candidate invalidates its earlier verdict for the new version.

## Independence test

Check that reviewer and executor use distinct sessions or isolated run contexts with separate permission boundaries. A new prompt, alias, role label or window title is insufficient. A reviewer may inspect the pinned snapshot and produce a separate report. No edits to the target, repository settings or live systems are allowed. If separation cannot be established, mark the review BLOCKED.

**中文摘要**　同一任务的内审与执行一对一。内审直达模块总控。省略内审时，模块总控直连执行并承担验收。外部独立审核另行进行。咨询默认无写入和调度权，执行者不能签收自己的成果。
