# Instructions for work in Ziyoudo Agent

1. Start with [status](docs/progress/STATUS.md), the linked plan and handoff, and the [charter](docs/PROJECT_CHARTER.md). Read the approved scope and verify the remote base and task branch. State assumptions, changed paths and how success will be tested. Resolve material ambiguity before acting.
2. Follow [role limits](docs/governance/ROLE_AND_PERMISSION_MODEL.md). Only the assigned writer edits the specified files. Preserve unrelated changes. Keep the implementation small. A review assignment is read-only and requires a separate context. No task expansion by an agent.
3. Apply the [public boundary](docs/governance/OPEN_SOURCE_BOUNDARY.md) to every file, commit, log and discussion. Use original or synthetic examples. Source projects remain read-only. Never include raw evidence or private context.
4. Follow the [delivery process](docs/governance/PROCESS.md) and [checklist](CONTRIBUTING.md) for every package. Reproduce failures before fixing them. Stage named files only. Scan the index and every outgoing commit. Stop on a failed check, missing grant, unsafe disclosure or unexpected remote change.
5. Publish only to the authorized branch. Read back its SHA. Record actual results, failed checks, limitations and open decisions separately. Request independent review of a fixed SHA. Never sign for another role.

ZA-INIT-001 authorizes Phase 0 work on `work/ZA-INIT-001` only. The Phase 1 plan is a proposal. No merge, release, service change, source project modification or bootstrap implementation is authorized.
