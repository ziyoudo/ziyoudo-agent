"""Isolated tests for the offline command, using only the synthetic brief."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "scripts/bootstrap.py"
BRIEF = ROOT / "examples/library.json"
# SHA-256 of the four hand-written documents, frozen before automation.
MANUAL = {
    "README.md": "84c8471b0b31509a3e16d561f69137c5420a8491628476b66dfe54f37362e29a",
    "AGENTS.md": "8d8292b25e4078ec3b4b5197306971d26abfc8789bb22cabf10055d65f8523dd",
    "docs/STATUS.md": "4428fd1367b31501605a13e2d8fd2efaeb825f0ac924d42e630d841603676f2b",
    "docs/TASK.md": "6e96d55b9879d59388c113c37d82c8a04c49804d9937e3863a2247eb8981fa5f",
}


# Deny network access and process launches. Optionally forbid even a write-open.
AUDIT = """
import os, runpy, sys
def audit(event, args):
    forbidden = {"socket.__new__", "subprocess.Popen", "os.system", "os.exec", "os.posix_spawn"}
    if readonly:
        forbidden.update({"os.mkdir", "os.remove", "os.rename", "os.utime", "os.chmod",
                          "os.link", "os.symlink", "os.truncate", "os.rmdir"})
        if event == "open" and args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC):
            raise AssertionError("write open")
    if event in forbidden:
        raise AssertionError(event)
sys.addaudithook(audit)
sys.argv.pop(0)
runpy.run_path(sys.argv[0], run_name="__main__")
"""
READ_ONLY = "readonly = True\n" + AUDIT
OFFLINE = "readonly = False\n" + AUDIT


class BootstrapTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.target = self.root / "书角 Reading Corner"
        self.brief = BRIEF

    def cli(self, *args, code=0, target=None, harness=None):
        command = [sys.executable, "-B"]
        if harness:
            command += ["-c", harness]
        command += [str(TOOL), args[0], str(self.brief),
                    str(self.target if target is None else target), *args[1:]]
        r = subprocess.run(command, cwd=self.root, capture_output=True,
                           encoding="utf-8", timeout=10)
        output = r.stdout + r.stderr
        self.assertNotIn("Traceback", output)
        self.assertEqual(r.returncode, code, output)
        return output

    def snapshot(self):
        return {p.relative_to(self.root): (p.lstat().st_mtime_ns, p.lstat().st_ino,
                                           p.read_bytes() if p.is_file() else None)
                for p in self.root.rglob("*")}

    def test_preview_and_confirmation(self):
        output = self.cli("preview", target=self.target.name, harness=READ_ONLY)
        for name in MANUAL:
            self.assertIn(name, output)
        self.cli("apply", code=2)
        for flag in ("--c", "--con", "--confir"):
            with self.subTest(flag=flag):
                self.cli("apply", flag, code=2, harness=READ_ONLY)
        self.cli("preview", "--confirm", code=2)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_new_and_empty_match_manual(self):
        empty = self.root / "Empty"
        empty.mkdir()
        for target in (empty, self.target):
            self.cli("apply", "--confirm", target=target, harness=OFFLINE)
            paths = {str(p.relative_to(target)) for p in target.rglob("*")}
            self.assertEqual(paths, set(MANUAL) | {"docs"})
            for name, digest in MANUAL.items():
                data = (target / name).read_bytes()
                self.assertEqual(hashlib.sha256(data).hexdigest(), digest)
                for link in re.findall(r"\]\(([^)]+)\)", data.decode("utf-8")):
                    self.assertIn(str(((target / name).parent / link).resolve().relative_to(target)),
                                  MANUAL)

    def test_repeat_never_writes(self):
        self.cli("apply", "--confirm")
        before = self.snapshot()
        for args in [("preview",), ("apply", "--confirm")]:
            self.assertIn("Unchanged", self.cli(*args, harness=READ_ONLY))
            self.assertEqual(self.snapshot(), before)

    def test_text_is_literal(self):
        data = json.loads(BRIEF.read_text(encoding="utf-8"))
        data.pop("asset_ref")
        data["project_name"] = "项目 C++ / Books & Co. $task #1 <a> (β)"
        data["task_id"] = "A" + ".-_" * 21
        data["task"] = "Approved? $(touch surprise) `command`"
        self.brief = self.root / "example.json"
        self.brief.write_text(json.dumps(data), encoding="utf-8")
        self.cli("apply", "--confirm", harness=OFFLINE)
        readme = (self.target / "README.md").read_text(encoding="utf-8")
        self.assertIn("    " + data["project_name"], readme)
        self.assertIn("未提供", readme)
        self.assertIn("    " + data["task"], (self.target / "docs/TASK.md").read_text(encoding="utf-8"))
        self.assertEqual(hashlib.sha256((self.target / "AGENTS.md").read_bytes()).hexdigest(),
                         MANUAL["AGENTS.md"])

    def test_non_regular_brief(self):
        self.brief = self.root / "pipe"
        os.mkfifo(self.brief)
        self.cli("preview", code=1, harness=READ_ONLY)
        self.assertFalse(self.target.exists())

    def test_creation_requires_write_access(self):
        self.target.mkdir(mode=0o555)
        self.addCleanup(self.target.chmod, 0o700)
        if os.access(self.target, os.W_OK):
            self.skipTest("this identity can write to mode 0555")
        self.reject(self.target)
        self.reject(self.target / "child")

    def test_invalid_briefs(self):
        data = json.loads(BRIEF.read_text(encoding="utf-8"))
        invalid = [b"\xff", b"{", b"[]", b"null",
                   (json.dumps(data)[:-1] + ', "task": "duplicate"}').encode()]
        for field in set(data) - {"asset_ref"}:
            invalid.append(json.dumps({k: v for k, v in data.items() if k != field}).encode())
        for key, values in [("task_id", ["x" * 65, "-1", "﹟", "A/B", "A 1", "a\n"]),
                            ("goal", [None, False, 1, {}, [], "  ", "\0", "x\r", "x\u2028", "x\u202e"]),
                            ("asset_ref", ["", 5]), ("approval", ["yes"])]:
            invalid.extend(json.dumps({**data, key: v}).encode() for v in values)
        self.brief = self.root / "invalid.json"
        for i, raw in enumerate(invalid):
            with self.subTest(i=i):
                self.brief.write_bytes(raw)
                self.cli("apply", "--confirm", code=2, harness=READ_ONLY)
                self.assertFalse(self.target.exists())

    def reject(self, target, code=1, path=None):
        before = self.snapshot()
        for args in [("preview",), ("apply", "--confirm")]:
            output = self.cli(*args, target=target, code=code, harness=READ_ONLY)
            if path:
                self.assertIn(path, output)
            self.assertNotIn("keep-original", output)
            self.assertEqual(self.snapshot(), before)

    def test_conflict_and_partial(self):
        self.cli("apply", "--confirm")
        task = self.target / "docs/TASK.md"
        task.write_text("keep-original")
        self.reject(self.target, path="docs/TASK.md")
        task.unlink()
        self.reject(self.target, path="docs/TASK.md")
        for name in ["extra", "docs/other"]:
            folder = self.root / name.replace("/", "-")
            self.cli("apply", "--confirm", target=folder)
            (folder / name).write_text("keep-original")
            self.reject(folder, path=name)

    def test_invalid_paths_and_ancestor_links(self):
        for target in ["", "/", "//", ".", "./a", "a/./b", "a/../b", "..", "../x", "a\nb"]:
            self.reject(target, code=2)
        outside = self.root / "outside"
        outside.mkdir()
        (outside / "sentinel").write_text("keep-original")
        self.target.symlink_to(outside)
        for target in [self.target, self.target / "child", self.root / "absent/child",
                       outside / "sentinel"]:
            self.reject(target)
        self.assertEqual(list(outside.iterdir()), [outside / "sentinel"])

    def test_links_special_files_and_directories(self):
        for kind in ["symlink", "dangling", "hardlink", "fifo", "directory", "docs"]:
            with self.subTest(kind=kind):
                dest = self.root / kind
                self.cli("apply", "--confirm", target=dest)
                name = "docs" if kind == "docs" else "README.md"
                original = self.root / ("original-" + kind)
                path = dest / name
                path.rename(original)
                if kind == "hardlink":
                    os.link(original, path)
                elif kind == "fifo":
                    os.mkfifo(path)
                elif kind == "directory":
                    path.mkdir()
                else:
                    path.symlink_to(original if kind != "dangling" else self.root / "absent")
                self.reject(dest, path=name)

    def test_interrupted_write_and_io_failure(self):
        inject = """
import os, runpy, sys
real = os.fdopen
def interrupt(fd, mode="r", **kwargs):
    if mode == "wb" and os.fstat(fd).st_size == 0:
        interrupt.calls += 1
        if interrupt.calls == 2:
            with real(fd, mode) as stream:
                stream.write(b"partial")
            raise FAILURE
    return real(fd, mode, **kwargs)
interrupt.calls = 0
os.fdopen = interrupt
sys.argv.pop(0)
runpy.run_path(sys.argv[0], run_name="__main__")
"""
        for failure in ("KeyboardInterrupt", "OSError"):
            dest = self.root / failure
            output = self.cli("apply", "--confirm", target=dest, code=1,
                              harness=inject.replace("FAILURE", failure))
            self.assertIn("Created: ./, docs/, README.md", output)
            self.assertIn("Possibly incomplete: AGENTS.md", output)
            self.assertIn("Not written: docs/STATUS.md, docs/TASK.md", output)
            self.assertEqual((dest / "AGENTS.md").read_bytes(), b"partial")
            self.assertEqual(list((dest / "docs").iterdir()), [])
            self.reject(dest)

    def test_exclusive_creation(self):
        inject = """
import os, runpy, sys
real = os.open
def reserve(name, flags, *args, **kwargs):
    if name == "AGENTS.md" and flags & os.O_CREAT:
        with os.fdopen(real(name, os.O_CREAT | os.O_EXCL | os.O_WRONLY, **kwargs), "wb") as stream:
            stream.write(b"keep-original")
    return real(name, flags, *args, **kwargs)
os.open = reserve
sys.argv.pop(0)
runpy.run_path(sys.argv[0], run_name="__main__")
"""
        output = self.cli("apply", "--confirm", code=1, harness=inject)
        self.assertIn("Not written: AGENTS.md, docs/STATUS.md, docs/TASK.md", output)
        self.assertEqual((self.target / "AGENTS.md").read_bytes(), b"keep-original")
        self.reject(self.target)

    def test_mkdir_failure(self):
        inject = """
import os, runpy, sys
real = os.mkdir
def fail(name, *args, **kwargs):
    if name == "docs":
        raise PermissionError
    return real(name, *args, **kwargs)
os.mkdir = fail
sys.argv.pop(0)
runpy.run_path(sys.argv[0], run_name="__main__")
"""
        output = self.cli("apply", "--confirm", code=1, harness=inject)
        self.assertIn("Created: ./", output)
        self.assertIn("Not written: " + ", ".join(MANUAL), output)
        self.assertEqual(list(self.target.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
