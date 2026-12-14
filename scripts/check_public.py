"""Check the Git index or every outgoing snapshot. Run from the repository root."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys

PHASE_0 = set("""
.gitignore AGENTS.md CONTRIBUTING.md LICENSE README.md README.zh-CN.md SECURITY.md
docs/PROJECT_CHARTER.md docs/ARCHITECTURE.md docs/ROADMAP.md
docs/governance/OPEN_SOURCE_BOUNDARY.md docs/governance/ROLE_AND_PERMISSION_MODEL.md
docs/governance/PROCESS.md docs/research/EXTRACTION_INVENTORY.md
docs/progress/STATUS.md docs/progress/plans/ZA-INIT-001-plan.md
docs/progress/plans/ZA-BOOTSTRAP-001-plan.md docs/progress/handoffs/ZA-INIT-001-handoff.md
scripts/check_public.py tests/test_public.py
""".split())
PHASE_1 = set("""
templates/bootstrap/README.md.tmpl templates/bootstrap/AGENTS.md.tmpl
templates/bootstrap/docs/STATUS.md.tmpl templates/bootstrap/docs/TASK.md.tmpl
examples/library.json scripts/bootstrap.py tests/test_bootstrap.py
""".split())
PHASE_2 = {"docs/product/WORKSHEET.md", "examples/product-discovery.md"}
ALLOWED = PHASE_0 | PHASE_1 | PHASE_2
RULES = {
    "key": r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----",
    "credential": r"(?:gh[pousr]_|github_pat_|mp[ic]_|sk-|xox[baprs]-|AKIA|ASIA)[\w-]{12,}",
    "assignment": (
        r"""(?:api[_-]?key|token|password|passwd|secret)["']?[ \t]*[:=][ \t]*"""
        # Skip blank lines without treating the next top-level YAML key as a value.
        r"(?:(?:[|>][-+]?[ \t]*)?\r?\n(?:[ \t]*\r?\n)*(?![\w.-]+:(?:\s|$))[ \t]*)?"
        r"""(?:"[^"\r\n]+"|'[^'\r\n]+'|[^\s"'<>]{4,})"""
    ),
    "authorization": (
        r"""authorization["']?\s*[:=]\s*["']?(?:basic|bearer|token)\s+[\w./+=-]{4,}"""
        r"|bearer[ \t]+(?!authentication(?:\s|$)|credentials[ \t]+(?:are|must|should|can)\b)"
        r"[\w./+=-]{8,}|://[^/\s]+:[^/\s]+@"
    ),
    "local path": r"(?:/(?:Users|Volumes|home|private/var)/|[a-z]:[\\/]Users[\\/])",
    "private network": r"\b(?:(?:10|127)\.\d+|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d+\.\d+\b",
    "email": r"[\w.+-]+@([\w.+-]+\.[\w+-]+)",
}


def git(*args):
    return subprocess.check_output(["git", "--no-replace-objects", *args],
                                   stderr=subprocess.PIPE)


def scan(label, data, report=sys.exit):
    if b"\0" in data:
        report(f"{label}: binary content")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return report(f"{label}: invalid UTF-8")
    for kind, rule in RULES.items():
        for match in re.finditer(rule, text, re.I):
            if kind == "email" and match[1].lower() == "users.noreply.github.com":
                continue
            number = text.count("\n", 0, match.start()) + 1
            report(f"{label}:{number}: {kind} (value withheld)")
            break


def check_commit(tree, report=sys.exit):
    # Lowercase Git placeholders read the recorded addresses without mailmap rewriting.
    fields = git("show", "-s", "--no-show-signature", "--format=%ae%x00%ce%x00%an%n%cn", tree)
    author, committer, names = fields.split(b"\0", 2)
    for role, email in (("author", author), ("committer", committer)):
        if not re.fullmatch(rb"(?:[0-9]+\+)?[a-z0-9]+(?:[-_][a-z0-9]+)*(?:\[bot\])?"
                            rb"@users\.noreply\.github\.com", email, re.I):
            report(f"{tree}: invalid {role} email (value withheld)")
    # Pretty formats can stop at a NUL. Check the original message bytes.
    headers, _, message = git("cat-file", "commit", tree).partition(b"\n\n")
    if b"\0" in headers:
        report(f"{tree}: binary content in headers")
    scan(tree, names + message, report)


def check(tree, seen, report=sys.exit):
    entries = git("ls-tree", "-rz", tree) if tree else git("ls-files", "-sz")
    paths = set()
    label = tree or "index"
    for entry in entries.split(b"\0")[:-1]:
        info, path = entry.split(b"\t", 1)
        mode, middle, last = info.decode().split()
        name = path.decode("utf-8", errors="replace")
        if name not in ALLOWED or mode != "100644" or (not tree and last != "0"):
            report(f"{label}: Unexpected path, file mode or unresolved index entry (name withheld)")
        paths.add(name)
        oid = last if tree else middle
        if oid not in seen and mode != "160000":
            # Attribute a repeated unsafe blob to every affected snapshot.
            problems = []
            safe_name = name if name in ALLOWED else "(name withheld)"
            scan(f"{label} {safe_name}", git("cat-file", "blob", oid), problems.append)
            for problem in problems:
                report(problem)
            if not problems:
                seen.add(oid)
    for name in sorted({"LICENSE", "README.md", "scripts/check_public.py"} - paths):
        report(f"{label}: Missing repository baseline: {name}")
    return paths


def require_commit(oid):
    if not re.fullmatch("[0-9a-f]{40}", oid) or git("cat-file", "-t", oid) != b"commit\n":
        sys.exit("Supply a full commit SHA")


def verify_merge(base, candidate, merge):
    require_commit(candidate)
    require_commit(merge)
    parents = git("show", "-s", "--format=%P", merge).decode().split()
    if parents != [base, candidate] or base == candidate:
        sys.exit("Merge parents do not match the verified base and candidate")
    if git("rev-parse", merge + "^{tree}") != git("rev-parse", candidate + "^{tree}"):
        sys.exit("Merge tree differs from the candidate")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("base", nargs="?", help="previously verified full commit SHA, exclusive")
    parser.add_argument("--complete", action="store_true", help="require all 29 Phase 2 files at tip")
    parser.add_argument("--audit-history", action="store_true", help="audit all refs and HEAD, including roots")
    parser.add_argument("--verify-merge", nargs=2, action="append", metavar=("CANDIDATE", "MERGE"),
                        help="check the proposed object and its range from base")
    args = parser.parse_args()
    if args.base is not None:
        require_commit(args.base)
    if args.audit_history and (args.base or args.complete or args.verify_merge):
        parser.error("--audit-history must run separately")
    if args.verify_merge and not args.base:
        parser.error("--verify-merge requires the verified base")
    if args.verify_merge and len(args.verify_merge) != 1:
        sys.exit("Check exactly one proposed merge")
    trees = [None]
    if args.base or args.audit_history:
        grafts = Path(os.getenv("GIT_GRAFT_FILE") or os.fsdecode(
            git("rev-parse", "--git-path", "info/grafts").rstrip(b"\n")))
        if (git("rev-parse", "--is-shallow-repository").strip() != b"false"
                or git("replace", "-l").strip() or grafts.exists()):
            sys.exit("Require complete, unmodified history")
    if args.audit_history:
        trees = git("rev-list", "--reverse", "--all", "HEAD").decode().splitlines()
    elif args.base:
        tip = candidate = "HEAD"
        if args.verify_merge:
            candidate, tip = args.verify_merge[0]
            verify_merge(args.base, candidate, tip)
        try:
            git("merge-base", "--is-ancestor", args.base, candidate)
        except subprocess.CalledProcessError as error:
            if error.returncode == 1:
                sys.exit("Base must be an ancestor of the candidate")
            raise
        trees = git("rev-list", "--reverse", args.base + ".." + tip).decode().splitlines()
    if not trees:
        sys.exit("No outgoing commits")
    findings = []
    report = findings.append if args.audit_history else sys.exit
    seen = set()
    for tree in trees:
        if tree:
            check_commit(tree, report)
        paths = check(tree, seen, report)
    if findings:
        print("\n".join(findings), file=sys.stderr)
        sys.exit(f"FAIL: {len(trees)} snapshots, {len(findings)} findings")
    if args.complete and paths != ALLOWED:
        missing = ALLOWED - paths
        groups = (missing & PHASE_0, missing & PHASE_1, missing & PHASE_2)
        sys.exit("\n".join(f"Missing Phase {phase} files: " + ", ".join(sorted(group))
                           for phase, group in enumerate(groups) if group))
    print(f"PASS: {len(trees)} snapshot(s), {len(seen)} blobs, {len(paths)} files at tip")


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError):
        sys.exit("Git history or object unavailable, check incomplete")
