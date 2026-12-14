"""Preview or create the four-file project handoff in a trusted local directory."""
import argparse
from contextlib import ExitStack
import json
import os
from pathlib import Path
import re
import stat
from string import Template
import sys
import unicodedata

TEMPLATES = Path(__file__).resolve().parents[1] / "templates/bootstrap"
FILES = ("README.md", "AGENTS.md", "docs/STATUS.md", "docs/TASK.md")
REQUIRED = {"project_name", "goal", "non_goal", "owner_role", "task_id", "task", "acceptance"}


def unique_fields(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError
    return dict(pairs)


def plain(value):
    return (isinstance(value, str) and value.strip()
            and not any(unicodedata.category(c) in {"Cc", "Cf", "Cs", "Zl", "Zp"} for c in value))


def render(brief):
    if not stat.S_ISREG(os.stat(brief).st_mode):
        raise OSError
    fd = os.open(brief, os.O_RDONLY | os.O_NONBLOCK)
    with os.fdopen(fd, encoding="utf-8") as stream:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise OSError
        fields = json.load(stream, object_pairs_hook=unique_fields)
    if (not isinstance(fields, dict) or not REQUIRED <= fields.keys() <= REQUIRED | {"asset_ref"}
            or not all(map(plain, fields.values()))
            or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]{0,63}", fields["task_id"])):
        raise ValueError
    fields.setdefault("asset_ref", "未提供 / None provided")
    result = {}
    for name in FILES:
        template = Template((TEMPLATES / (name + ".tmpl")).read_text(encoding="utf-8"))
        result[name] = template.substitute(fields).encode("utf-8")
    return result


def directory(stack, parent, name):
    fd = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent)
    stack.callback(os.close, fd)
    return fd


def matches(folder, name, expected):
    info = os.stat(name, dir_fd=folder, follow_symlinks=False)
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size != len(expected):
        return False
    fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=folder)
    with os.fdopen(fd, "rb") as stream:
        current = os.fstat(fd)
        return (os.path.samestat(info, current) and current.st_nlink == 1
                and stream.read(len(expected) + 1) == expected)


def conflicts(root, files):
    """Check an occupied directory. Never descend into unexpected entries."""
    problems = []
    with ExitStack() as stack:
        for prefix, names in [("", {"README.md", "AGENTS.md", "docs"}),
                              ("docs/", {"STATUS.md", "TASK.md"})]:
            try:
                folder = directory(stack, root, "docs") if prefix else root
                actual = set(os.listdir(folder))
            except OSError:
                problems.append(prefix or ".")
                continue
            problems.extend(prefix + name for name in sorted(names ^ actual))
            for name in sorted((names & actual) - {"docs"}):
                path = prefix + name
                try:
                    if matches(folder, name, files[path]):
                        continue
                except OSError:
                    pass
                problems.append(path)
            if "docs" not in actual:
                break
    return problems


def create_file(folder, name, data):
    fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                 0o644, dir_fd=folder)
    with os.fdopen(fd, "wb") as stream:
        stream.write(data)


def apply(stack, parent, leaf, root, files):
    created = []
    pending = None
    try:
        if root is None:
            pending = "./"
            os.mkdir(leaf, dir_fd=parent)
            created.append(pending)
            pending = None
            root = directory(stack, parent, leaf)
        pending = "docs/"
        os.mkdir("docs", dir_fd=root)
        created.append(pending)
        pending = None
        docs = directory(stack, root, "docs")
        for path, data in files.items():
            pending = path
            folder, _, name = path.rpartition("/")
            create_file(docs if folder else root, name, data)
            created.append(path)
            pending = None
    except (OSError, KeyboardInterrupt) as error:
        if isinstance(error, FileExistsError):
            pending = None
        untouched = [p for p in files if p not in created and p != pending]
        print("Stopped. Inspect the destination before retrying.", file=sys.stderr)
        for label, paths in [("Created", created), ("Possibly incomplete", [pending] if pending else []),
                             ("Not written", untouched)]:
            print(label + ": " + (", ".join(paths) or "-"), file=sys.stderr)
        return 1
    print("Created four files.")
    return 0


def run(target, files, preview):
    for path in files:
        print(path)
    # Walk from a stable anchor. Do not resolve or normalize away input links or dot segments.
    parts = Path(target).parts
    with ExitStack() as stack:
        parent = directory(stack, None, "/" if os.path.isabs(target) else ".")
        for part in parts[:-1]:
            if part not in ("/", "//"):
                parent = directory(stack, parent, part)
        leaf = parts[-1]
        try:
            root = directory(stack, parent, leaf)
        except FileNotFoundError:
            root = None
        if root is not None and os.listdir(root):
            problems = conflicts(root, files)
            if problems:
                for path in problems:
                    print("Conflict:", ascii(path), file=sys.stderr)
                return 1
            print("Unchanged.")
            return 0
        destination = parent if root is None else root
        if not os.access(".", os.W_OK | os.X_OK, dir_fd=destination):
            print("Conflict: destination is not writable.", file=sys.stderr)
            return 1
        if preview:
            print("Ready to create four files.")
            return 0
        return apply(stack, parent, leaf, root, files)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("action", choices=("preview", "apply"))
    parser.add_argument("brief", help="UTF-8 JSON file")
    parser.add_argument("target", help="new or empty local folder, or an identical result")
    parser.add_argument("--confirm", action="store_true", help="required only for apply")
    args = parser.parse_args()
    if args.confirm != (args.action == "apply"):
        parser.error("apply requires --confirm and preview forbids it")
    if (not plain(args.target) or not args.target.strip("/")
            or {".", ".."}.intersection(args.target.split("/"))):
        parser.error("unsafe target")
    try:
        files = render(args.brief)
    except (ValueError, RecursionError):
        parser.error("invalid UTF-8 JSON brief, fields or task ID")
    except OSError:
        sys.exit("Cannot read the brief or templates.")
    try:
        return run(args.target, files, args.action == "preview")
    except (OSError, KeyboardInterrupt):
        sys.exit("Conflict or interrupted access. Inspect the target and its parents.")


if __name__ == "__main__":
    sys.exit(main())
