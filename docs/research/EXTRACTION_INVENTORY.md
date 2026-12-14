# Engineering practice inventory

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
