# Ziyoudo Forge

**From Idea to Software.**

[简体中文](README.zh-CN.md) · [Charter](docs/PROJECT_CHARTER.md) · [Status and handoff](docs/progress/STATUS.md)

An open-source, AI-native framework for the full software lifecycle. Help people design the right product and help AI build it correctly, efficiently and at low cost.

## Start with what you have

1. [Choose an entry point](docs/ARCHITECTURE.md#entry). Bring a user and an outcome, a demo, a blueprint or the exact revision of an existing system. Reuse confirmed decisions.
2. Use the [product worksheet](docs/product/WORKSHEET.md) in your existing [work item](docs/governance/PROCESS.md). Start with its four lines. Trace one failure back to a decision, as in the [bilingual exhibit example](examples/product-discovery.md). Both guides are in Chinese. Review existing projects read-only. Check [readiness](docs/ARCHITECTURE.md#readiness) and obtain a separate development grant even if a demo was approved.
3. Use the offline command below to prepare a new project. Ask a fresh reader to explain the goal, permissions, task ID, checks and next decision using only the four files.

## Start a project offline

From the Forge root, use Python 3.9+ with its standard library on macOS or Linux. See [tested versions and limits](docs/progress/STATUS.md). This example previews a fictional library in a sibling folder. Choose a trusted, writable parent you control and keep it free of concurrent changes.

```sh
DEST="$(dirname "$(pwd -P)")/Reading Corner"
python3 -B scripts/bootstrap.py preview examples/library.json "$DEST"
```

Check the destination and four paths. To write, run this separately in the same shell.

```sh
python3 -B scripts/bootstrap.py apply examples/library.json "$DEST" --confirm
```

Read `README.md`, `AGENTS.md`, `docs/STATUS.md` and `docs/TASK.md` in that order. The handoff permits reading, checking and asking questions. Before development, confirm a real Git baseline and obtain explicit approval. The command creates no repository, assigns no license, installs nothing and calls no model or service.

To adapt the [example](examples/library.json), save a separate UTF-8 JSON file outside the target. Use only the listed keys, each once. Supply nonblank, single-line strings for `project_name`, `goal`, `non_goal`, `owner_role`, `task_id`, `task` and `acceptance`. The optional `asset_ref` is a label only. Use 1–64 ASCII letters or digits for the ID, with dots, underscores or hyphens allowed after the first character. Avoid control characters. Values are literal text. Review them before sharing. For a manual handoff, copy the four templates ([README](templates/bootstrap/README.md.tmpl) · [AGENTS](templates/bootstrap/AGENTS.md.tmpl) · [docs/STATUS](templates/bootstrap/docs/STATUS.md.tmpl) · [docs/TASK](templates/bootstrap/docs/TASK.md.tmpl)) without the `.tmpl` suffix into a new folder, keep the `docs` layout and replace each indented field once. Mark absent references explicitly.

Preview writes nothing. Apply rechecks all four paths. Use a real parent path without symlinks or `.` and `..` segments. A new or empty target is eligible. An identical tree stays untouched. Extra, missing, changed or linked files in an occupied target block all writes. Exit 0 means ready, created or unchanged. Exit 1 means conflict or I/O failure. Exit 2 means invalid arguments or brief.

Creation uses exclusive opens, one file at a time. If interrupted, inspect the reported paths and keep uncertain files. A hard stop may leave no report. An empty folder alone is indistinguishable from an intentional empty target. Never assume an automatic rollback. Use a separate new folder if recovery is uncertain.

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
| How was the tool verified? | [Phase 1 checks](docs/progress/plans/ZA-BOOTSTRAP-001-plan.md) and [results](docs/progress/STATUS.md) |
| How can I contribute safely? | [Contributing](CONTRIBUTING.md), [public boundary](docs/governance/OPEN_SOURCE_BOUNDARY.md) and [security reporting](SECURITY.md) |

## License

The initial commit includes the [Apache License 2.0](LICENSE). Phase 0 adds original material only. No source project or platform component is distributed here.
