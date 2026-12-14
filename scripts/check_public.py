"""Check the Git index or every outgoing snapshot. Run from the repository root."""
import argparse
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
ALLOWED = PHASE_0 | set("""
templates/bootstrap/README.md.tmpl templates/bootstrap/AGENTS.md.tmpl
templates/bootstrap/docs/STATUS.md.tmpl templates/bootstrap/docs/TASK.md.tmpl
examples/library.json scripts/bootstrap.py tests/test_bootstrap.py
""".split())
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
    return subprocess.check_output(["git", *args])


def scan(label, data):
    if b"\0" in data:
        sys.exit(f"{label}: binary content")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        sys.exit(f"{label}: invalid UTF-8")
    for kind, rule in RULES.items():
        for match in re.finditer(rule, text, re.I):
            if kind == "email" and match[1].lower() == "users.noreply.github.com":
                continue
            number = text.count("\n", 0, match.start()) + 1
            sys.exit(f"{label}:{number}: {kind} (value withheld)")


def check_commit(tree):
    # Lowercase Git placeholders read the recorded addresses without mailmap rewriting.
    fields = git("show", "-s", "--no-show-signature", "--format=%ae%x00%ce%x00%an%n%cn%n%B", tree)
    author, committer, text = fields.split(b"\0", 2)
    for role, email in (("author", author), ("committer", committer)):
        if not re.fullmatch(rb"(?:[0-9]+\+)?[a-z0-9]+(?:[-_][a-z0-9]+)*(?:\[bot\])?"
                            rb"@users\.noreply\.github\.com", email, re.I):
            sys.exit(f"{tree}: invalid {role} email (value withheld)")
    scan(tree, text)


def check(tree, seen):
    entries = git("ls-tree", "-rz", tree) if tree else git("ls-files", "-sz")
    paths = set()
    for entry in entries.split(b"\0")[:-1]:
        info, path = entry.split(b"\t", 1)
        mode, middle, last = info.decode().split()
        name = path.decode("utf-8", errors="replace")
        if name not in ALLOWED or mode != "100644" or (not tree and last != "0"):
            sys.exit("Unexpected path, file mode or unresolved index entry (name withheld)")
        paths.add(name)
        oid = last if tree else middle
        if oid not in seen:
            scan(f"{tree or 'index'} {name}", git("cat-file", "blob", oid))
            seen.add(oid)
    if not {"LICENSE", "README.md", "scripts/check_public.py"} <= paths:
        sys.exit("Missing repository baseline")
    return paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", nargs="?", help="previously verified full commit SHA, exclusive")
    parser.add_argument("--complete", action="store_true", help="require all 27 Phase 1 files at tip")
    args = parser.parse_args()
    trees = [None]
    if args.base:
        if not re.fullmatch("[0-9a-f]{40}", args.base):
            parser.error("supply the full baseline SHA")
        git("merge-base", "--is-ancestor", args.base, "HEAD")
        trees = git("rev-list", "--reverse", args.base + "..HEAD").decode().splitlines()
        if not trees:
            sys.exit("No outgoing commits")
    seen = set()
    for tree in trees:
        if tree:
            check_commit(tree)
        paths = check(tree, seen)
    if args.complete and paths != ALLOWED:
        missing = ALLOWED - paths
        groups = (missing & PHASE_0, missing - PHASE_0)
        sys.exit("\n".join(f"Missing Phase {phase} files: " + ", ".join(sorted(group))
                           for phase, group in enumerate(groups) if group))
    print(f"PASS: {len(trees)} snapshot(s), {len(seen)} blobs, {len(paths)} files at tip")


if __name__ == "__main__":
    main()
