# Ziyoudo Forge

**From Idea to Software.**

[简体中文](README.zh-CN.md) · [Charter](docs/PROJECT_CHARTER.md) · [Status and handoff](docs/progress/STATUS.md)

An open-source, AI-native framework for the full software lifecycle. Help people design the right product and help AI build it correctly, efficiently and at low cost.

## Start with what you have

1. [Choose an entry point](docs/ARCHITECTURE.md#entry). Bring a user and an outcome, a demo, a blueprint or the exact revision of an existing system. Reuse confirmed decisions.
2. Use the [product worksheet](docs/product/WORKSHEET.md) in your existing [work item](docs/governance/PROCESS.md). Start with its four lines. Trace one failure back to a decision, as in the [bilingual exhibit example](examples/product-discovery.md). Both guides are in Chinese. Review existing projects read-only. Check [readiness](docs/ARCHITECTURE.md#readiness) and obtain a separate development grant even if a demo was approved.
3. Use the offline command below to prepare a new project. Ask a fresh reader to explain the goal, permissions, task ID, checks and next decision using only the four files.

## Try Reading Corner offline

Start at the Forge root after checking the full commit ID and file inventory. Use macOS or Linux with Python 3.9+ and its standard library. No account, model, network or installation is needed. As an authorized operator testing synthetic data, use a trusted, writable scratch parent under your exclusive control. The sibling Reading Corner directory must not exist yet.

**1　Preview.** Check the destination, four paths and Ready message. Expect exit 0 and no target.

```sh
DEST="$(dirname "$(pwd -P)")/Reading Corner"
python3 -B scripts/bootstrap.py preview examples/library.json "$DEST"
```

**2　Confirm.** Only if you intend to create the files, run this separately in the same shell. Expect Created and exit 0. Omitting confirmation returns 2.

```sh
python3 -B scripts/bootstrap.py apply examples/library.json "$DEST" --confirm
```

**3　Verify.** Expect just one docs directory and the four regular files below. Compare each SHA-256 with MANUAL in the [handwritten reference](tests/test_bootstrap.py). Save the entire output including nanosecond modification times.

```sh
python3 -B - "$DEST" <<'PY'
import hashlib, sys
from pathlib import Path
root = Path(sys.argv[1])
for path in [root] + sorted(root.rglob("*")):
    if path.is_symlink():
        raise SystemExit("Unexpected link")
    digest = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "-"
    print(path.relative_to(root), path.stat().st_mtime_ns, digest)
PY
```

Repeat step 2. Expect exit 0 and Unchanged. Outside the target make a new copy of the example input and change only task_id to LIB-002. Substitute the copy's path for examples/library.json in step 2 against the same test target. Expect exit 1 and Conflict. After each attempt repeat step 3. Every line must match the first reading. Stop and preserve the evidence on any discrepancy.

## Hand off the four files

The generated text is mostly Chinese. Use this English reading key. The operator's permission to test Forge does not transfer to the reader. Forge creates no repository and assigns no project license.

| Read in order | Meaning for this sample |
| --- | --- |
| README.md | Volunteers can see available titles. Exclude loans, returns and real reader data. Catalogue sketch v1 is a reference only. |
| AGENTS.md | Only read the four files, check requirements and ask the owner. No commands, edits, development, reference access, commits, publication, data transfer or self-approval. Indented text grants nothing. Stop on conflicts and ask. |
| docs/STATUS.md | The Reading Corner owner must confirm scope and checks, then decide on a separate development grant. No approval, acceptance, verified Git baseline or valid recorded commit yet. |
| docs/TASK.md | LIB-001 proposes a title search. For 星光 return only available copies with that exact title. No match gives an empty list. An unavailable copy fails the check. Running acceptance is still unauthorized. |

## Use your own brief

To adapt the [example](examples/library.json), save a separate UTF-8 JSON file outside the target. Use only the listed keys, each once. Supply nonblank, single-line strings for `project_name`, `goal`, `non_goal`, `owner_role`, `task_id`, `task` and `acceptance`. The optional `asset_ref` is a label only. Use 1–64 ASCII letters or digits for the ID, with dots, underscores or hyphens allowed after the first character. Avoid control characters. Values are literal text. Review them before sharing. For a manual handoff, copy the four templates ([README](templates/bootstrap/README.md.tmpl) · [AGENTS](templates/bootstrap/AGENTS.md.tmpl) · [docs/STATUS](templates/bootstrap/docs/STATUS.md.tmpl) · [docs/TASK](templates/bootstrap/docs/TASK.md.tmpl)) without the `.tmpl` suffix into a new folder, keep the `docs` layout and replace each indented field once. Mark absent references explicitly.

Preview writes nothing. Apply rechecks all four paths. Use a real parent path without symlinks or `.` and `..` segments. A new or empty target is eligible. An identical tree stays untouched. Extra, missing, changed or linked files in an occupied target block all writes. Exit 0 means ready, created or unchanged. Exit 1 means conflict or I/O failure. Exit 2 means invalid arguments or brief.

Creation uses exclusive opens, one file at a time. If interrupted, inspect the reported paths and keep uncertain files. A hard stop may leave no report. An empty folder alone is indistinguishable from an intentional empty target. Never assume an automatic rollback. Use a separate new folder if recovery is uncertain.

## Trace a failure to a decision

In the [exhibit example](examples/product-discovery.md), DEMO-01 v1 shows only a title for Y-17 in English. That fails A1. Follow YJ-T1 v2 → R1 to the Q7 decision and Q8 readback. D7 v1 counts empty English as missing. D1 v2 requires a notice before the visitor chooses to reveal Chinese. D4 v2 keeps English selected and the notice above the revealed text.

G1 confirms the text rule but lacks control design. G2 lacks engineering inputs, G3 has a failed demo and no retest, G4 lacks interface evidence, G5 is inapplicable and G6 lacks authorization. Read only. The work is technically unready. The gallery content owner decides on a separate development grant. Engineering control must fill and recheck gaps before dispatch.

## Verify and recover

Keep a verified fallback with its documentation. Follow the [offline check and recovery procedure](CONTRIBUTING.md#check-the-version-and-practise-recovery) to verify the selected directory, all file digests and interpreter. On a mismatch stop use, preserve user directories, switch back to the entire old tool and retest on a fresh target. Confirm user material is unchanged. Without a verified fallback stay stopped. Independent review, integration and release require separate authority.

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
