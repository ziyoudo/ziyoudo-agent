# Contributing

Start with a small reproducible problem or a documentation correction. Describe the expected outcome, constraints and a synthetic test. Use the [task form](docs/governance/PROCESS.md) for planned changes. Check [status](docs/progress/STATUS.md) before starting a new feature. Use [private reporting guidance](SECURITY.md) for security concerns.

## One package per commit

Create `work/<task-id>` from a verified base in the authorized repository or your fork. Record the full base SHA and the exact paths. Use a public-safe author identity. Never include private context in branch names, messages or reviews. Keep main unchanged. Avoid bulk staging, rewriting published history and force pushes.

Run the following at the repository root using Git and Python 3.9+ with a writable temporary directory. First inspect the checker and tests if supplied by someone else. Run unfamiliar code only in a disposable, isolated environment without credentials.

1. Read `git status --short` and `git diff`. Stage only named paths using `git add -- <paths>`. Compare the full staged change to the task, including deletions and file modes.
2. Run the pre-commit checks below. Inspect the staged paths and text privately. Perform the [manual privacy and licensing checks](docs/governance/OPEN_SOURCE_BOUNDARY.md). A passing script cannot determine ownership or sensitivity.

```sh
git diff --cached --name-status
git diff --cached
git diff --cached --check
python3 -B tests/test_public.py -v
python3 scripts/check_public.py
```

3. Commit the inspected tree with a task ID, package and short action. Before **each** push, set `BASE` to the previously verified full SHA preceding all outgoing work. Check that the remote branch has not changed unexpectedly. Review the entire range, including intermediate changes and identities, locally.

```sh
git diff --check "$BASE" HEAD
git log --format=fuller --stat "$BASE"..HEAD
git log -p "$BASE"..HEAD
python3 scripts/check_public.py "$BASE"
```

4. For Phase 1, B1 and B2 use the ordinary scans above and a separate comparison with each package's exact paths. From B3 onward also run `python3 -B tests/test_bootstrap.py -v` and add `--complete` to **both** scans. This requires exactly the original 20 paths plus the seven approved additions at the index or final tip. Intermediate snapshots still get all safety checks. Use the corresponding historical checker for a frozen delivery. New paths require explicit approval and independent rule verification before staging. Stop on failure and keep raw output private.
5. Push the checked SHA to the assigned branch only. Compare `git rev-parse HEAD` with `git ls-remote origin refs/heads/<branch>`. Record the SHA, tests, limits and pending decisions in a handoff. Open a PR with the exact base and head, changed paths and review questions. A reviewer must work in a separate context. A passing check never authorizes merging.
