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
