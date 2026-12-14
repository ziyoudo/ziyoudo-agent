# Ziyoudo Agent

[简体中文](README.zh-CN.md) · [Project charter](docs/PROJECT_CHARTER.md) · [Status](docs/progress/STATUS.md)

An open-source, platform-agnostic engineering framework for AI agent collaboration, project bootstrapping, workflow orchestration, governance, and independent auditing.

**Phase 0 · design under review preparation.** Start with a written task, a bounded change and a review tied to one commit. The only executable here checks this repository for publication. There is no agent runtime or installer.

## Walk through a real task

1. Read the [Phase 0 plan](docs/progress/plans/ZA-INIT-001-plan.md). Identify who may write, what is out of scope and how to verify each package.
2. Compare the [handoff](docs/progress/handoffs/ZA-INIT-001-handoff.md) with the commit on GitHub. Use the exact SHA on the review request.
3. In a fresh checkout of that SHA, run the checks below from the root. A clean local check leaves the independent verdict and human sign-off open.

```sh
python3 -B tests/test_public.py -v
python3 scripts/check_public.py
```

The second command reads Git's index. Reviewers should also check the entire outgoing history using the baseline in the plan. Keep private material out of this checkout.

## License

The initial commit includes the [Apache License 2.0](LICENSE). Phase 0 adds original material only. No source project or platform component is distributed here.
