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

## Offline candidate check

Use a **single local push** to test one reviewed integration. This is an isolated Linux exercise. There is no hosted job. The post-receive hook checks an event after Git updates the disposable reference. Even a failed check can leave the new ref in place.

1. An independent reviewer first verifies the complete old and new commit IDs, ancestry, permitted diff and exact executable inputs including tests, Git configuration and hook bytes. Pin the SHA-256 of the block below including its final LF from that trusted review. Never install code from an incoming change on trust. The hook checks its own digest only as a second check.
2. Use an empty disposable sandbox with a private process namespace, network denied (prove it with a negative control), no credentials, no inherited Git settings or hooks and writes confined to scratch. Use trusted system Git and Python 3.9+ at the paths below. Give the operator exclusive access. Bring in complete reviewed objects via a clean local repository. Use a synthetic process-local identity for temporary reflogs only. Do not export identity overrides to the tests.
3. Reserve one fresh directory per approved attempt. Do not reuse an event or arm another receiver for the same intent. Inside that directory create a bare receiver with `git init --bare --initial-branch=check sink`. Seed only the reviewed base from the local source, e.g. `git -C sink fetch --no-tags "$SOURCE" "$BASE:refs/heads/check"` with an absolute local source path. Verify the ref before arming. Keep all other hooks disabled.
4. Write one line to `approval` in the reserved directory with space-separated base, candidate, hook digest and total command deadline in seconds (normally 120). Require full lowercase hex IDs. Copy the reviewed block to `sink/hooks/post-receive`, verify its digest **before enabling execution**, then make it executable only by the operator. Never change working repositories or global settings.

```python
#!/usr/bin/python3 -I
import hashlib, os, re, signal, subprocess, sys, time
from pathlib import Path

repo = Path.cwd()
slot = repo.parent
out = slot / "result"
try:
    out.mkdir()
except FileExistsError:
    (slot / "invalid").touch()
    sys.exit("Repeated event")
event = sys.stdin.buffer.read()
(out / "event").write_bytes(event)
old, new, digest, seconds = (slot / "approval").read_text().split()
if (not all(re.fullmatch("[a-f0-9]{40}", x) for x in (old, new))
        or old == new or event != f"{old} {new} refs/heads/check\n".encode()
        or hashlib.sha256(Path(__file__).read_bytes()).hexdigest() != digest
        or not 1 <= int(seconds) <= 300):
    sys.exit("Unapproved event or entry")
deadline = time.monotonic() + int(seconds)
work = slot / "work"
home = slot / "home"
home.mkdir()
env = dict(PATH="/usr/bin:/bin", HOME=str(home), TMPDIR=str(home), LANG="C.UTF-8",
           GIT_CONFIG_NOSYSTEM="1", GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0")

def run(*cmd, cwd=work):
    log = out / cmd[0]
    with log.open("ab") as f:
        f.write((repr(cmd) + "\n").encode())
    p = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
    try:
        data = p.communicate(timeout=max(0, deadline - time.monotonic()))[0]
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        data = p.communicate()[0]
        with log.open("ab") as f:
            f.write(data + f"timeout group {p.pid} exit {p.returncode}\n".encode())
        sys.exit("Timeout")
    with log.open("ab") as f:
        f.write(data + f"exit {p.returncode}\n".encode())
    if p.returncode or time.monotonic() >= deadline:
        sys.exit("Failed or late")
    return data

local = ["git", "-c", "user.name=Fixture", "-c", "user.email=local.invalid"]
run(*local, "clone", "--local", "--no-hardlinks", "-qn", str(repo), str(work), cwd=slot)
run(*local, "checkout", "-q", "--detach", new)
if run("git", "rev-parse", "HEAD") != new.encode() + b"\n":
    sys.exit("Wrong revision")
run("git", "diff", "--check", old, new)
run("python3", "-B", "scripts/check_public.py", "--complete")
run("python3", "-B", "scripts/check_public.py", "--complete", "--", old)
for suite, count in [("public", 20), ("bootstrap", 13)]:
    report = run("python3", "-B", f"tests/test_{suite}.py", "-v")
    if f"Ran {count} tests in ".encode() not in report or not report.endswith(b"\nOK\n"):
        sys.exit("Incomplete tests")
if run("git", "status", "--porcelain") or (slot / "invalid").exists():
    sys.exit("Dirty or repeated")
(out / "complete").write_bytes(event)
```

From the reserved directory run `git -C "$SOURCE" push "$PWD/sink" "$CANDIDATE:refs/heads/check"` once. Keep the push status, both ref readings, approval, input manifest, exact event and private logs. Have an independent verifier compare all of these with the registered intent. Require one successful update, exactly one invocation, no `invalid`, the exact new ref and identical single lines in `result/event` and `result/complete` (old, new, full ref, LF). Verify detached HEAD, the complete 29-file index, expected range count, clean diff check and 20 + 13 tests without skips, all exits zero within budget. Recheck the tree and inputs. Run the separate full history and human checks above. A completion file alone grants nothing.

First rehearse a successful synthetic event, a reviewed failing test input, wrong target, duplicate and timeout. Reject missing, stale, mismatched or ambiguous evidence. After a timeout or interruption stop the isolated run, verify that no associated processes remain and preserve the site and records. Reconcile actual effects before deciding on a separately authorized new attempt. Never retry automatically.

## Check the version and practise recovery

- **Before use** the delivery maintainer records the responsible people, review window, trusted source, full commit, tree ID and archive SHA-256 for both the candidate and a known good version. From each verified local commit use `git archive --format=tar "$ID"` with output to a fresh private file. Check `git get-tar-commit-id` on stdin and the archive digest. Inspect names and types before extracting separately. Compare every relative path, type, executable bit and file digest to the trusted Git tree. Reject extras, links and mixed versions. Keep a separate inventory of user material including modification times.
- **Prove the selection** by recording the actual absolute tool root, interpreter and version, script, templates, version-specific documentation, input, outputs and exits. Repeat the [Reading Corner check](README.md) on a fresh target. Practise a wrong-directory selection with matching script bytes. The full manifest must catch it before use.
- **On mismatch or failed checks** the module controller stops distribution and use, notifies affected users through the agreed channel and accounts for partial results. Preserve uncertain files. Switch the entire tool path back to the verified old directory. A separate verifier checks its full manifest, reruns the example in another empty location and compares user material to the original inventory. With no verified fallback or operator, stay stopped. Do not revert user projects.
- **Before any release** record the exact artifact, changes, Apache 2.0 license, tested systems and limits, withdrawal triggers, contacts, feedback route and an accountable on-call owner. Report sensitive issues [privately](SECURITY.md). Require independent review and separate owner decisions for integration, release and production recovery. A local drill establishes no production readiness.
