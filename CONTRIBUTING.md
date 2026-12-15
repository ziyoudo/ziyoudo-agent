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

3. Commit the inspected tree with a task ID, package and short action. Before **each** push, set `BASE` to the previously verified full SHA preceding all outgoing work. Validate BASE as the exact approved 40-character commit ID before interpolation. Check that the remote branch has not changed unexpectedly. Verify the mode and snapshot count against Git. Review the entire range, including intermediate changes, full messages and both identities, privately. Never paste raw identity fields into the record.

```sh
git diff --check "$BASE" HEAD
git log --format=oneline --stat "$BASE"..HEAD
git log --format='%H%n%B' -p "$BASE"..HEAD
python3 -B scripts/check_public.py -- "$BASE"
```

4. Run `python3 -B tests/test_bootstrap.py -v` and the separate history audit below. Phase 2 keeps all 27 previous paths and adds exactly `docs/product/WORKSHEET.md` and `examples/product-discovery.md`. For intermediate packages compare the exact authorized subset with the index and tip. At delivery add `--complete` (before the option terminator `--`) to both the index and outgoing scans to require 29 files. Check earlier deliveries with their own pinned checker. Any new path requires prior approval and independent rule verification.
5. Push only the verified commit to the assigned branch. Read back its full SHA using `git ls-remote`. Record scope, tests and limits. Request independent review of that SHA and obtain separate owner approval before integration.

## History and integration

Run `python3 -B scripts/check_public.py --audit-history` separately in a complete repository. Reconcile remote references first. This mode visits all local refs and HEAD, including roots, unrelated histories and merges. It reports findings separately for each commit. It never accepts an exception. Check Git integrity with `git fsck --full`. Keep the diagnostic output private.

The owner may accept retention of specific historical findings. Require a separate exact comparison with the owner's dated record by **full SHA, field, finding and count**. Keep the original failure visible. Stop on any extra, missing or changed finding, incomplete history, unreadable object or missing decision. Always run the strict index and full outgoing range checks as well, from the authorized base. No new object inherits an exception. An address or a platform signature alone cannot grant authority.

### Before a separately authorized merge

1. Recheck the repository ID, PR state, reviewed head, actual main, reviews, required checks, branch protection, rulesets, signature requirements and actor permissions. Stop on drift or if the path is forbidden. Administrative capability grants no exception.
2. Only an authorized integrator may prepare a local two-parent object with explicitly verified identities. The candidate must contain the base. Check the **actual object** before publication in an isolated checkout with the reviewed checker. Set MERGE to the object ID, CANDIDATE to the reviewed head and BASE to the verified main. Use full IDs.

```sh
python3 -B scripts/check_public.py --verify-merge "$CANDIDATE" "$MERGE" --complete -- "$BASE"
```

3. This checks ordered parents, exact candidate tree and every outgoing commit through MERGE, even if HEAD points elsewhere. It cannot verify remote state or authorization. Repeat the separate all-ref audit with the proposed object checked out. Never substitute a different server-generated commit after inspection.
4. Require approval for the precise integration path and object. If permitted, integrate only that object without force. Recheck remote main, parents, tree, preserved history and PR status. An [indirect merge](https://docs.github.com/en/pull-requests/reference/pull-request-merges#indirect-merges) can appear merged without proving the PR requirements were met. Stop on a mismatch. Never retry a write with an unknown outcome.
