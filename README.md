# Ziyoudo Forge

**From Idea to Software.**

[简体中文](README.zh-CN.md) · [Charter](docs/PROJECT_CHARTER.md) · [Status and handoff](docs/progress/STATUS.md)

An open-source, AI-native framework for the full software lifecycle. Help people design the right product and help AI build it correctly, efficiently and at low cost.

## Start with what you have

1. [Choose an entry point](docs/ARCHITECTURE.md#entry). Bring a user and an outcome, a demo, a blueprint or the exact revision of an existing system. Reuse confirmed decisions.
2. Write one [work item](docs/governance/PROCESS.md) with the desired change, exclusions, grant, an acceptance example and the next decision maker. Check [readiness](docs/ARCHITECTURE.md#readiness) for this change.
3. Use the [four-file trial plan](docs/ROADMAP.md) to test a fresh handoff. The lifecycle extensions are proposals. Only this repository's publication checker runs today. Bootstrap and agent scheduling remain future work.

## Walk through a real task

1. Read the [Phase 0 plan](docs/progress/plans/ZA-INIT-001-plan.md). Identify who may write, what is out of scope and how to verify each package.
2. Compare the [handoff](docs/progress/handoffs/ZA-INIT-001-handoff.md) with the commit on GitHub. Use the exact SHA on the review request.
3. In a fresh checkout of that SHA, run the checks below from the root. A clean local check leaves the independent verdict and human sign-off open.

```sh
python3 -B tests/test_public.py -v
python3 scripts/check_public.py
```

The second command reads Git's index. Reviewers should also check the entire outgoing history using the baseline in the plan. Keep private material out of this checkout.

## Find a decision

| Question | Where to look |
| --- | --- |
| How do the parts fit together? | [Architecture](docs/ARCHITECTURE.md) and [roadmap](docs/ROADMAP.md) |
| Who can assign, review or approve a task? | [Permissions](docs/governance/ROLE_AND_PERMISSION_MODEL.md) and [record forms](docs/governance/PROCESS.md) |
| What is supported by evidence? | [Practice inventory](docs/research/EXTRACTION_INVENTORY.md) and [Phase 0 review request](https://github.com/ziyoudo/ziyoudo-forge/pull/1) |
| What might come next? | [Phase 1 proposal](docs/progress/plans/ZA-BOOTSTRAP-001-plan.md) |
| How can I contribute safely? | [Contributing](CONTRIBUTING.md), [public boundary](docs/governance/OPEN_SOURCE_BOUNDARY.md) and [security reporting](SECURITY.md) |

## License

The initial commit includes the [Apache License 2.0](LICENSE). Phase 0 adds original material only. No source project or platform component is distributed here.
